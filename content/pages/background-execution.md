---
title: 后台执行
description: 用 background=true 让长任务在服务端异步运行，并通过轮询、流式或断线续传取回结果。
updated: 2026-12-11
---

标准 HTTP 请求通常在约 60 秒后关闭连接。对于深度研究、复杂推理、多步智能体执行这类长任务，连接超时会把结果直接切断。[Interactions API](/docs/interactions-overview) 提供的**后台执行**把任务放到服务端异步跑完，客户端不必维持长连接。

创建时设置 `"background": true`，API 会立刻返回一个交互 ID，之后可轮询状态、流式接收进度，或在断线后重新接入原来的流。支持的模型包括标准 Gemini 模型（`gemini-4-carbon`、`gemini-4-argon`、`gemini-4-neon`、`gemini-4-hydrogen`、`gemini-3.8-flash`）与托管智能体（如 `antigravity-preview-09-2026`）。

## 发起后台交互

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Write a guide on space exploration.",
    background=True,
)
print(f"Created background interaction ID: {interaction.id}")
```

REST 等价写法是在 `POST /v1beta/interactions` 请求体中加入 `"background": true`，并带上 `Api-Revision: 2026-05-20` 与 `x-goog-api-key` 头；CLI 可用 `gemini-api agent run "..." -m gemini-4-hydrogen --background --stream=false` 直接取回 ID。

## 生命周期状态

| 状态 | 含义 |
| :--- | :--- |
| `in_progress` | 服务端正在执行（运行代码、检索资料等） |
| `requires_action` | 已暂停，等待客户端输入（确认工具执行、回答问题等） |
| `completed` | 成功完成，结果可读取 |
| `failed` | 执行中出错（工具失败、限流等） |
| `cancelled` | 被客户端请求终止 |

完整状态清单见 [Interactions API 参考](/api-reference/interactions-api)。

## 适用场景

- **智能体执行**：需要运行代码、浏览网页或编排子智能体的任务。
- **深度研究**：`deep-research-preview-04-2026` 等需要数分钟的长期运行。
- **长推理**：思考步骤远超普通 HTTP 连接时限的任务。
- **长输出（Gemini 4）**：生成超过 `65,536` token 的响应；配合[长解码](/docs/long-decode)可把 `max_output_tokens` 提到 `1,048,576`。

:::note
`background=False` 时，`gemini-4-neon` 与 `gemini-4-hydrogen` 的单次前台生成上限为 65,536 输出 token（流式与非流式相同）；`gemini-4-carbon` 与 `gemini-4-argon` 的非流式调用为 32,768。要突破该上限又不使用后台执行，需要改用客户端续写。
:::

## 存储与保留

后台执行依赖服务端保存中间状态，因此**必须** `store=True`（默认值即如此）；同时传 `background=True` 与 `store=False` 会返回 `400`。已存储的交互按层级保留：付费层级 **55 天**（可在 AI Studio 调整为 7 / 14 / 28 / 55 天），免费层级 **1 天**。取回结果后若不再需要，可主动删除交互提前清理。

## 错误与限流是异步的

创建后立即返回 `status: "in_progress"`，因此下游的模型错误与限流不会在 `create` 时以 `429` / `5xx` 抛出：

- **配额检查异步发生**：RPM / TPM 与免费层级的 RPD 仍在执行中校验。超限时 `create` 可能依旧返回 `200`，随后交互转为 `failed`，`interaction.errors` 中出现 `RESOURCE_EXHAUSTED`（SSE 流中可能是 `rate_limit_exceeded`、`quota_exceeded`、`too_many_requests`）。
- **轮询时看 `status` 与 `errors`**：`GET /interactions/{id}` 即使对失败的交互也可能返回 HTTP `200`，不要只判断状态码。
- **重试策略**：瞬时后端错误（`UNAVAILABLE`、`DEADLINE_EXCEEDED`、`INTERNAL`，或 SSE 中的 `service_unavailable`、`deadline_exceeded`、`api_error`）用带抖动的指数退避**新建**交互；配额错误需区分分钟级与每日级，RPD 在太平洋时间午夜重置。

:::important
不要在 `create` 返回 200 时就认为任务已成功启动。生产环境需要把「轮询到失败并重试」作为标准路径实现。
:::

## 取回结果：轮询

```python
import time

interaction = client.interactions.get(id="YOUR_INTERACTION_ID")
while interaction.status == "in_progress":
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)

print(interaction.output_text if interaction.status == "completed" else interaction.status)
```

:::note
`output_text` 只是 SDK 的便捷属性（Java 中为 `outputText()`，Go 中为 `OutputText`），REST 原始响应里没有该字段。直接轮询 REST 时，需要从 `steps` 末尾的 `model_output` 步骤中提取 `text` 内容项。
:::

## 取回结果：流式与断线续传

流式模式下每个增量事件都带唯一的 `event_id`。网络中断后把它作为 `last_event_id` 传回，即可从该事件之后继续：

```python
stream = client.interactions.get(id=interaction_id, stream=True, last_event_id=last_event_id)

for event in stream:
    if event.event_id:
        last_event_id = event.event_id          # 供下次重连使用
    if event.event_type == "step.delta" and event.delta.type == "text":
        print(event.delta.text, end="", flush=True)
    if event.event_type == "interaction.completed":
        break
```

两个容易忽略的细节：创建时把 `stream` 设为 `true`，返回的是 SSE 事件流而非 `Interaction` 对象，需从 `interaction.created` 事件里取交互 ID 才能重连；创建时未设置 `stream: true`，服务端会缓存事件并成批下发，晚开的流可能空等数分钟。托管智能体的流（如 `antigravity-preview-09-2026`）暂不下发 `event_id`，重连时会从 `interaction.created` 重放，客户端需自行去重。

## 多轮串联

用 `previous_interaction_id` 可以把后续交互接到后台会话上，但有两条约束：对 `in_progress` 的交互串联会返回 `400 Bad Request`，必须先等到 `completed`；为托管智能体串联时，请求必须同时带上 `previous_interaction_id` 与 `environment`（例如 `"environment": "remote"`）。

## 取消与删除

| 操作 | 接口 | 效果 |
| :--- | :--- | :--- |
| 取消 | `POST /interactions/{id}/cancel` | 停止运行中的任务，状态转为 `cancelled`；服务端清理可能略有延迟 |
| 删除 | `DELETE /interactions/{id}` | 移除记录，之后的 `GET` 返回 `404 Not Found` |

```python
client.interactions.cancel(id="YOUR_INTERACTION_ID")
client.interactions.delete(id="YOUR_INTERACTION_ID")
```

## 相关页面

- [Interactions API](/docs/interactions-overview)：会话与状态管理基础。
- [流式输出](/docs/streaming)：事件流的完整说明。
- [长解码](/docs/long-decode)：超长输出与客户端续写。
- [托管智能体快速开始](/docs/managed-agents-quickstart)：构建有状态的多轮智能体。
- [API 错误](/docs/api-errors)：错误码与重试建议。
