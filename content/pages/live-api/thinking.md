---
title: Live 思考
description: 为实时语音会话开启后台推理：thinking_level 选择、interaction_status 生命周期与异步工具调用。
updated: 2026-12-11
---

标准语音模型擅长即问即答：用户说话，模型马上开口。但遇到需要规划、分析或调用外部工具的任务时，直答模式就吃力了——要么不做推理直接回答，要么在等待工具返回时陷入沉默。

Live API 的「思考」能力在实时语音会话中引入后台推理。在 `gemini-4-live` 上，`thinking_level` 一个参数就切换两种模式：

- **快速默认模式**（省略或 `MINIMAL`）：最低延迟，适合即时对话。
- **后台推理模式**（`LOW`、`MEDIUM`、`HIGH`）：模型在后台规划、调用异步工具，同时用自然的口头进度更新维持对话。

后台推理带来两个行为变化：

1. **口头过渡**：模型会说出「正在查询航班选项」这类中间状态，而不是让用户干等。
2. **交互状态**：一次请求可能包含多段语音，服务端在推理期间推送 `interaction_status: "IN_PROGRESS"`，整体任务完成后才回到 `"IDLE"`。

:::note
旧模型 `gemini-3.8-live` 不支持 `thinking_level`；需要深度思考时改用 `gemini-3.8-live-extended-thinking`（`low`/`medium`/`high`）。`thinking_budget` 与 `XHIGH` 在 Gemini 4 Live 上不可用。
:::

## 如何选择思考级别

权衡三个因素：响应延迟、任务复杂度、客户端状态管理方式。

**适合快速默认模式的场景**：

- 客服分流、语言陪练、语音搜索、互动故事等对话型语音助手。
- 工具在毫秒级返回的流程，例如读取传感器、控制智能家居。
- 客户端的逻辑很简单，每轮只等一个响应，`turnComplete: true` 就能可靠表示空闲。

**适合深度思考的场景**：

- 技术支持需要在多份日志、错误码与配置之间排查问题。
- 旅行助手并行查询航班、酒店与价格并比较。
- 教学助手先验算公式、调试代码，再组织语言讲解。
- 工具耗时数秒，需要用语音填充等待时间。

## 两种模式的技术差异

| 维度 | 快速默认（`MINIMAL` 或省略） | 深度思考（`LOW`/`MEDIUM`/`HIGH`） |
| --- | --- | --- |
| 端点 | `gemini-4-live` | `gemini-4-live` |
| 推理配置 | 不设置或 `MINIMAL` | 设置级别；支持 `include_thoughts` |
| 轮次边界 | `turnComplete: true` 即回到空闲 | `turnComplete` 仅表示一句话说完，空闲由 `interaction_status` 决定 |
| 口头过渡 | 无 | 处理期间持续播报进度 |
| 工具执行 | 支持 `BLOCKING` 与 `NON_BLOCKING`，可做结果调度 | 仅允许 `NON_BLOCKING`，不支持结果调度 |

## 从旧模型迁移

已有的 `gemini-3.8-live` 或 `gemini-3.1-flash-live-preview` 应用，只需把模型名改为 `gemini-4-live` 并省略 `thinking_level`（或设为 `MINIMAL`），轮次生命周期与 `turnComplete` 语义保持不变：

```json
{
  "setup": {
    "model": "models/gemini-4-live"
  }
}
```

## 启用思考的三处改动

1. **用 `interaction_status` 驱动 UI**：深度模式下 `turnComplete` 不再等于会话空闲。收到 `server_content` 时检查状态，只有 `IDLE` 才回到「等待输入」。

```python
if message.server_content:
    status = message.server_content.interaction_status
    if status == types.InteractionStatus.IDLE:
        set_ui_state("listening")
    elif status == types.InteractionStatus.IN_PROGRESS:
        set_ui_state("thinking")
```

2. **函数声明改为非阻塞**：所有 `FunctionDeclaration` 都要设置 `"behavior": "NON_BLOCKING"`；深度模式下使用 `BLOCKING` 或结果调度（`SILENT`、`WHEN_IDLE`、`INTERRUPT`）会直接报错。

```python
search_flights = types.FunctionDeclaration(
    name="search_flights",
    description="查询可用航班。",
    behavior="NON_BLOCKING",
    parameters={
        "type": "OBJECT",
        "properties": {"destination": {"type": "STRING"}},
        "required": ["destination"],
    },
)
```

3. **设置推理深度**：在会话配置的 `thinking_config` 中指定 `thinking_level`（`LOW`/`MEDIUM`/`HIGH`），需要观察推理过程时再加 `include_thoughts: true`。

```python
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    thinking_config=types.ThinkingConfig(thinking_level="low"),
    tools=[types.Tool(function_declarations=[search_flights])],
)
```

## 协议层时序

深度模式下的一次完整任务大致如下：

1. 模型先播报过渡语（如「正在查询飞往西雅图的航班……」），同时给出 `turnComplete: true` 与 `interactionStatus: "IN_PROGRESS"`。
2. 服务端下发 `toolCall`，交互状态仍为 `IN_PROGRESS`。
3. 客户端执行函数并通过 `toolResponse` 回填结果。
4. 模型给出最终答复，`turnComplete: true` 且 `interactionStatus: "IDLE"`。

对应的消息片段：

```json
{ "serverContent": { "turnComplete": true, "interactionStatus": "IN_PROGRESS" } }
{ "toolCall": { "functionCalls": [{ "id": "call_123", "name": "searchFlights",
                                    "args": { "destination": "Seattle" } }] } }
{ "toolResponse": { "functionResponses": [{ "id": "call_123",
                                            "response": { "output": { "flight": "DL 145" } } }] } }
{ "serverContent": { "turnComplete": true, "interactionStatus": "IDLE" } }
```

## SDK 处理示例

```python
async with client.aio.live.connect(model="gemini-4-live", config=config) as session:
    async for message in session.receive():
        status = message.server_content.interaction_status if message.server_content else None

        if message.tool_call:
            for call in message.tool_call.function_calls:
                await session.send_tool_response(function_responses=[
                    types.FunctionResponse(id=call.id, name=call.name,
                                           response={"result": "DL 145，$145"})
                ])

        if status == types.InteractionStatus.IDLE:
            print("会话空闲，可以接受用户输入。")
```

:::important
不要把 `turnComplete` 当作「任务结束」的信号。深度模式下它只意味着某一句话说完，若据此关闭音频播放或恢复麦克风，会打断仍在进行的多步任务。
:::

## 相关页面

:::cards
- [Live 能力](/docs/live-api/capabilities) — 各代 Live 模型的能力差异。
- [Live 工具调用](/docs/live-api/tools) — 同步/异步函数与调度选项。
- [Live 会话管理](/docs/live-api/session-management) — 超时与续接。
- [思考](/docs/thinking) — 非实时场景的思考配置。
:::
