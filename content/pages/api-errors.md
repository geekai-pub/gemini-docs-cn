---
title: API 错误
description: Interactions API 错误码参考：标准错误码、生成拦截码、错误响应格式，以及错误在不同请求类型下的传递方式。
updated: 2026-12-11
---

本页提供 Interactions API 全部错误码的参考，说明错误响应的格式，并解释 API 针对不同请求类型如何传递错误。

## 标准 API 错误码

这些通用请求级错误码对应标准 HTTP 状态码。请在应用逻辑中使用 `code` 字段以编程方式处理错误。

| Code | HTTP 状态 | 说明 | 建议操作 |
| :--- | :--- | :--- | :--- |
| `invalid_request` | 400 Bad Request | 请求负载格式错误或包含无效参数。 | 对照 [API 参考](/api-reference/interactions-api) 检查请求语法与参数。 |
| `failed_precondition` | 400 Bad Request | 因前置条件未满足（例如计费被停用）而无法处理请求。 | 核实项目计费状态或账号前置条件。 |
| `out_of_range` | 416 Requested Range Not Satisfiable | 请求参数超出有效范围。 | 检查参数取值与限制。 |
| `parameter_unknown` | 400 Bad Request | 请求包含未知参数。 | 移除无法识别的参数后重试。 |
| `authentication` | 401 Unauthorized | API key 缺失、无效或已过期。 | 核实你的 [API key](/docs/api-key)。 |
| `payment_required` | 402 Payment Required | 你的预付费（Prepay）额度已用尽。 | 为计费账号 [添加额度](/docs/billing#buy-credits)，或开启 [自动充值](/docs/billing#auto-reload)。不要重试：在额度补充之前请求不会成功。 |
| `permission_denied` | 403 Forbidden | 你的 API key 对该资源没有权限，或项目受限、需要进行验证或调整计费。 | 检查 API key 权限、[验证状态](/docs/verification) 与计费状态。参见 [项目受限或不可用](/docs/troubleshooting#project-unavailable)。 |
| `not_found` | 404 Not Found | 未找到所请求的资源。 | 核实资源路径与参数。 |
| `model_not_found` | 404 Not Found | 未找到指定的模型。 | 核实模型名称，或改用其他模型。 |
| `already_exists` | 409 Conflict | 你尝试创建的实体已存在。 | 重新创建前先确认资源是否已存在。 |
| `aborted` | 409 Conflict | 操作因冲突、并发检查失败或 Live API 会话终止（例如 120 秒客户端无活动超时）而中止。 | 对于 REST 调用，在更高的应用层重试。对于 Live API 会话，参见 [Live API WebSocket 关闭码](/docs/api-errors#live-api-websocket-close-codes)。 |
| `rate_limit_exceeded` | 429 Too Many Requests | 你已超出每分钟或每秒的请求数或 token 上限。 | 等待后以指数退避重试。 |
| `quota_exceeded` | 429 Too Many Requests | 你已超出每日配额。 | 等待配额重置，或申请提高配额。 |
| `too_many_requests` | 429 Too Many Requests | 你在短时间内发出的请求过多。 | 等待后以指数退避重试。 |
| `cancelled` | 499 Client Closed Request | 客户端在请求完成前取消。 | 无需操作。这通常意味着客户端已断开连接。 |
| `api_error` | 500 Internal Server Error | 服务端发生意外错误。 | 重试请求。若持续出现，请联系支持团队。 |
| `unimplemented` | 501 Not Implemented | 该操作或功能尚未实现或不受支持。 | 检查 API 能力，或改用受支持的功能。 |
| `service_unavailable` | 503 Service Unavailable | 服务暂时过载或不可用。 | 等待后以指数退避重试。 |
| `deadline_exceeded` | 504 Gateway Timeout | 请求未在截止时间前完成。 | 移除或调大客户端的截止时间设置，以使用服务端默认值。 |


:::note
上文未列出的任何错误码都会回退为 HTTP 状态的 `snake_case` 形式。
:::


## 生成被拦截的错误码

这些错误码表示策略、安全或内容限制拦截了模型的输出。收到这些错误码时，请修改输入后重试。

| Code | 说明 |
| :--- | :--- |
| `safety` | 安全违规（有害内容）拦截了请求。 |
| `recitation` | 版权或复述（recitation）限制拦截了请求。 |
| `language` | 不支持的语言拦截了请求。 |
| `prohibited_content` | 禁止内容准则拦截了请求。 |
| `spii` | 敏感个人身份信息（SPII）限制拦截了请求。 |
| `blocklist` | 黑名单中的违禁词拦截了请求。 |
| `image_safety` | 安全违规拦截了图像生成。 |
| `image_prohibited_content` | 禁止内容准则拦截了图像生成。 |
| `image_recitation` | 版权或复述限制拦截了图像生成。 |
| `image_other` | 未说明的原因拦截了图像生成。 |
| `content_blocked` | 未说明的策略原因拦截了请求。 |

## 生成错误码

这些错误码表示模型生成的输出存在结构性问题（例如格式错误的函数调用或未声明的工具调用）。

| Code | 说明 |
| :--- | :--- |
| `malformed_function_call` | 模型产生的函数调用无法解析。 |
| `malformed_tool_call` | 模型产生的工具调用无法解析。 |
| `unexpected_tool_call` | 模型调用了请求中未声明的工具。 |
| `no_image` | 模型无法生成图像。 |
| `too_many_tool_calls` | 模型生成的工具调用数量超过允许值。 |
| `missing_thought_signature` | 响应缺少必需的 thought signature。 |

## 错误响应格式

Interactions API 的所有错误都会返回一个 `error` 对象，其中包含 `code` 与 `message`。例如，传入不受支持的工具类型会返回：

```json
{
  "error": {
    "code": "invalid_request",
    "message": "The value 'invalid_tool_type_xyz' is not supported for 'type' at 'tools[0]'. Supported values: 'function', 'code_execution', 'mcp_server', 'filesystem', 'google_maps', 'google_search', 'bash', 'computer_use', 'file_search', 'url_context'."
  }
}
```

| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| `code` | string | `snake_case` 形式的机器可读错误码。 |
| `message` | string | 对出错原因的人类可读描述。 |

## 错误的传递方式

API 传递错误的方式取决于你发起的是标准 HTTP 请求还是流式（SSE）请求。

### 标准 HTTP 请求

对于标准（非流式）请求，API 会设置 HTTP 响应状态码（例如 `400 Bad Request`、`401 Unauthorized` 或 `429 Too Many Requests`），并在 JSON 响应体中返回一个 `error` 对象：

```json
{
  "error": {
    "code": "invalid_request",
    "message": "The value 'invalid_tool_type_xyz' is not supported for 'type' at 'tools[0]'."
  }
}
```

### 流式（SSE）请求

对于流式请求（`stream: true`），API 会通过 Server-Sent Events（SSE）流发送 `event_type` 为 `"error"` 的错误事件。`error` 字段包含相同的 `code` 与 `message` 结构：

```json
{
  "event_type": "error",
  "error": {
    "code": "not_found",
    "message": "Failed to get completed interaction: Result not found."
  }
}
```

完整的 SSE 事件 schema 参见 [Interactions API 参考](/api-reference/interactions-api)。

## Live API WebSocket 关闭码

[Live API](/docs/live-api)（`BidiGenerateContent` / `BidiGenerateContentConstrained`）通过长连接 WebSocket 通信，并把后端的 HTTP/gRPC 状态映射为标准 RFC 6455 WebSocket 关闭码。请始终处理 `onclose` 与 `onerror` 回调（Python 中为 `APIError` 异常），并同时检查关闭的 `code` 与 `reason`。

| WebSocket 关闭码 | 名称 | 映射的 HTTP / gRPC 状态 | 常见 Live API 原因 | 建议操作 |
| :--- | :--- | :--- | :--- | :--- |
| `1000` | Normal Closure | `200 OK`、`499 CANCELLED` | 客户端发起的正常关闭（`session.close()`、`websocket.close(1000)`），或服务端流正常结束。 | 无错误。需要时重新开启一个会话。 |
| `1006` | Abnormal Closure | 传输层断开（无关闭帧） | 网络中断、中间代理断开，或未进行 WebSocket 关闭握手就突然关闭 TCP。 | 以指数退避重连。若启用了 [会话恢复](/docs/live-api/session-management#session-resumption)，请传入最新的恢复 token。 |
| `1007` | Invalid Frame Payload Data | `400 INVALID_ARGUMENT`、`400 FAILED_PRECONDITION` | JSON 格式错误，或 setup/运行时参数不受支持（例如无效的 BCP-47 `targetLanguageCode`、不支持的音色 ID，或向 `gemini-4-live-translate` 这类仅音频模型发送文本输入）。 | 重连前修正 setup 负载或输入模态。不要重复重试同一个无效请求。 |
| `1008` | Policy Violation | `401 UNAUTHENTICATED`、`403 PERMISSION_DENIED`、`404 NOT_FOUND`、`409 ABORTED`、`409 ALREADY_EXISTS`、`412 Precondition Failed`、`501 UNIMPLEMENTED` | **120 秒客户端无活动超时**（`"Session closed due to client inactivity."`，`409 ABORTED`）、在 `gemini-4-live-translate` 和 `gemini-3.1-flash-live-preview` 等模型上忽略 `GoAway` 而超过排空（drain）期限（`409 ABORTED`）、API key 或临时 token 无效/过期、模型/地区不受支持，或在同一恢复句柄上出现重复的并发会话（`409 ALREADY_EXISTS`）。 | 检查关闭的 `reason`。对于无活动超时，请在暂停期间关闭会话并按需重连（参见 [无活动超时指南](/docs/live-api/session-management#inactivity-timeout)）。对于认证/配置错误，请核实凭据与模型访问权限。 |
| `1011` | Internal Error | `429 RESOURCE_EXHAUSTED`、`500 INTERNAL`、`503 UNAVAILABLE`、`504 DEADLINE_EXCEEDED` | 会话超过最长时长，或在 `gemini-4-live` 等模型上忽略 `GoAway` 而超过排空期限（`504 DEADLINE_EXCEEDED`）、超出速率/配额限制，或出现临时性服务端错误。 | 等待后以指数退避重连；核实 [速率限制](/docs/rate-limits)，并在达到最长会话时长之前处理 [`GoAway`](/docs/live-api/session-management#goaway-message) 通知。 |

### Live API 的 `409`（`ABORTED` 与 `ALREADY_EXISTS`）情形

在 Live API 会话的 API 日志与遥测中，HTTP `409`（通过 WebSocket 以关闭码 `1008` 传递）会出现在以下主要场景中：

* **客户端无活动超时（120 秒，`409 ABORTED`）：** setup 之后 120 秒内没有收到任何客户端消息（或客户端输入之后没有活跃的模型输出）。此时会立即以 `1008`（`"Session closed due to client inactivity."`）关闭，且**不会发送 `GoAway` 消息**。协议层的 WebSocket Ping/Pong 帧不会重置该计时器。参见 [客户端无活动超时](/docs/live-api/session-management#inactivity-timeout)。
* **`GoAway` 之后的会话期限（`409 ABORTED` / `504 DEADLINE_EXCEEDED`）：** 在 [`GoAway`](/docs/live-api/session-management#goaway-message) 消息给出的 `timeLeft` 排空窗口之后仍保持连接，在 `gemini-4-live-translate` 和 `gemini-3.1-flash-live-preview` 等模型上会以 `409 ABORTED`（WebSocket `1008`）关闭，而在 `gemini-4-live` 等模型上会以 `504 DEADLINE_EXCEEDED`（WebSocket `1011`）关闭。
* **并发会话冲突（`409 ALREADY_EXISTS`）：** 在对话类 Live 模型上，第二个连接尝试挂接到一个已经活跃的会话恢复句柄。

## 下一步

* [API 问题排查](/docs/troubleshooting)：解决常见问题与错误场景。
* [速率限制](/docs/rate-limits)：了解请求限制与配额处理。
