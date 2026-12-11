---
title: Interactions 破坏性变更（2026-05）
description: 回顾 Interactions API 在 2026 年 5 月以 steps 取代 outputs、以 response_format 统一输出配置的破坏性变更及迁移方法。
updated: 2026-12-11
---

2026 年 5 月，Interactions API 对响应结构与输出配置做了两处不兼容调整，以支持对话中途干预（mid-flight steering）与异步工具调用等能力。2026 年 6 月 8 日，旧结构被正式移除，迁移已经完成。本页作为历史参考，帮助仍维护旧版集成的团队完成升级。

:::warning
旧的 `outputs` 结构已不可用。携带 `Api-Revision: 2026-05-07` 的 REST 请求，以及 Python / JavaScript SDK 2.0.0 之前的版本，都会收到 HTTP `400`（`invalid_request`）。新代码只应使用 `steps`。
:::

## 核心变化：outputs 改为 steps

- **旧结构**：响应返回扁平的 `outputs` 数组，只包含模型生成的内容。
- **新结构**：响应返回带类型判别字段的 `steps` 数组，按时间顺序描述整个交互。

两者的返回范围不同：`POST /interactions` 只返回输出步骤；`GET /interactions/{id}` 返回完整时间线，包括最初的 `user_input` 步骤。

```json
{
  "id": "int_123",
  "status": "completed",
  "steps": [
    {"type": "user_input", "content": [{"type": "text", "text": "Hello"}]},
    {"type": "model_output", "content": [{"type": "text", "text": "Hi!"}]}
  ]
}
```

| 步骤类型 | 说明 |
| --- | --- |
| `user_input` | 用户输入，仅在读取完整交互时出现 |
| `model_output` | 模型最终输出，可包含文本、图像、音频 |
| `function_call` | 模型请求调用自定义函数 |
| `function_result` | 开发者回填的函数执行结果 |
| `google_search_call` / `google_search_result` | 服务端搜索工具的执行与结果 |

## 函数调用与服务端工具

请求结构不变，但响应内容从 `outputs` 数组移到了 `steps` 数组。函数调用需要遍历查找 `function_call` 步骤；服务端工具则会出现工具专属的步骤类型（如 `google_search_call` 与 `google_search_result`），并附带搜索结果与建议。

## 流式事件

流式接口引入新的 SSE 事件类型：

- `interaction.created`
- `interaction.completed`
- `step.start`
- `step.delta`
- `step.stop`

`interaction.status_update` 保留不变，继续携带 `in_progress`、`requires_action` 等状态。每个事件在 JSON 的 `event_type` 字段中声明类型，与 SSE 的 `event:` 行一致。注意 `interaction.requires_action` 与 `interaction.failed` 是 [Webhooks](/docs/webhooks) 的事件名，SSE 流只通过 `interaction.status_update` 报告状态迁移。

旧的流式事件映射关系如下：

| 旧事件 | 新事件 |
| --- | --- |
| `interaction.start` | `interaction.created` |
| `content.start` | `step.start` |
| `content.delta` | `step.delta` |
| `content.stop` | `step.stop` |
| `interaction.complete` | `interaction.completed` |

流式函数调用时，`step.start` 给出函数名，`step.delta` 以 `arguments_delta` 分片推送参数片段。客户端必须累积这些片段再解析 JSON，而非流式调用会一次性返回完整对象。

## 无状态历史

如果你在客户端自行维护历史，续写方式也要跟着改：过去是把上一轮的 `outputs` 数组回填进 `input`，现在应把上一轮的 `steps` 数组传入下一轮的 `input`，并追加新的 `user_input` 步骤。

## 输出格式：response_format

新版把输出格式控制集中到顶层多态字段 `response_format`，`generation_config` 只负责模型行为（如 `temperature`、`top_p`、思考配置）：

- 移除 `response_mime_type`，MIME 类型改为写在每个格式条目内部。
- `response_format` 是带 `type` 判别字段的对象（`text`、`audio`、`image`），需要多种模态输出时传入数组。
- 图像设置 `image_config` 从 `generation_config` 移入 `{"type": "image", ...}` 条目。
- 语音输出不再使用 `response_modalities: ["audio"]`，改为 `{"type": "audio"}` 条目。

```python
# 结构化 JSON 输出
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Give me a recipe for chocolate chip cookies.",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": Recipe.model_json_schema(),
    },
)

# 同时请求文本与音频，语音音色仍由 generation_config 指定
response_format=[{"type": "text"}, {"type": "audio"}],
generation_config={"speech_config": [{"voice": "Kore"}]},
```

## 时间线

| 日期 | 阶段 | 说明 |
| --- | --- | --- |
| 2026-05-07 | 可选启用 | Python / JavaScript SDK 2.0.0 起支持 `steps`；REST 通过 `Api-Revision: 2026-05-20` 试验新结构 |
| 2026-05-26 | 默认切换 | 新结构成为默认，旧结构需通过 `Api-Revision: 2026-05-07` 显式请求 |
| 2026-06-08 | 停止支持 | 旧 SDK 与旧结构停用，相关请求返回 HTTP `400` |

## 迁移检查清单

:::important
- 从 `steps` 读取内容，不再访问 `outputs`。
- 同时处理 `user_input` 与 `model_output` 两类步骤。
- 函数调用改为查找 `function_call` 步骤，并用 `call_id` 关联结果。
- 服务端工具按 `google_search_call`、`google_search_result` 等类型分支处理。
- 无状态历史改为回传 `steps` 数组。
- 流式客户端改为监听 `interaction.created`、`step.start/delta/stop`、`interaction.completed`。
- 删除 `response_mime_type`，把 schema 包进 `{"type": "text", "schema": ...}`。
- 把 `image_config` 与音频模态声明迁入 `response_format`，多模态时改为数组。
:::
