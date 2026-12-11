---
title: API 故障排查
description: 诊断并解决调用 Gemini API 时的常见问题：错误码、重试策略、安全过滤与密钥封禁。
updated: 2026-12-11
---

本指南帮助你诊断并解决调用 Gemini API 时出现的常见问题。问题可能来自 Gemini API 后端服务，也可能来自客户端 SDK。我们的客户端 SDK 已在以下仓库中开源：

* [python-genai](https://github.com/googleapis/python-genai)
* [js-genai](https://github.com/googleapis/js-genai)
* [go-genai](https://github.com/googleapis/go-genai)

如果你遇到 API 密钥相关问题，请按 [API 密钥设置指南](/docs/api-key)确认你已正确设置 API 密钥。

## 错误码

关于所有错误码的完整参考，包括 HTTP 状态码、生成被阻止的代码和内容错误码，请参阅 [API 错误](/docs/api-errors)页面。

## 工具检索错误

使用[工具检索](/docs/tool-retrieval)的请求在以下情况下会返回 `400`：

*   某个工具设置了 `defer_loading: true`，但请求中没有服务端的 `{"type": "tool_search"}` 工具。请添加一个，或移除 `defer_loading`。`defer_loading` 不能与客户端 `tool_search` 一起使用。在后续请求中，请再次发送完整的 `tools` 数组，包括 `tool_search`。
*   `tools` 数组声明了多于一个 `tool_search`。请只声明一个。
*   客户端 `tool_search` 缺少必需的 `name` 或 `description` 字段，或服务端 `tool_search` 设置了 `name`、`description` 或 `parameters`。
*   某个函数设置了 `short_description`，但没有设置 `defer_loading: true`。
*   模型不支持延迟加载。请参阅[受支持的模型](/docs/tool-retrieval#supported-models)。
*   在无状态请求（`store=false`）中，历史记录缺少延迟加载工具的 `tool_search_call` 和 `tool_search_result` 步骤。该错误会在你发送 `function_result` 之后的第二次调用时出现。请原样回传每个检索步骤，包括其 `signature`。请参阅[无状态对话](/docs/tool-retrieval#stateless)。
*   在无状态请求中，某个 `tool_search_call` 或 `tool_search_result` 步骤缺少其 `signature` 字段（`Tool call part is missing thought_signature.` 或 `Tool response part is missing thought_signature.`）。请连同其 `signature` 值一起原样回传这些步骤。
*   模型调用了一个没有任何检索加载的延迟工具，而你回传了它的 `function_result`。这通常发生在该函数名出现在你的系统指令或另一个工具的输出中时。不要延迟加载你按名称提到的工具。请参阅[最佳实践](/docs/tool-retrieval#best-practices)。

示例错误消息与修复方法请参阅[常见错误](/docs/tool-retrieval#errors)。

有些问题不会返回错误。在多轮对话中，模型可能不再找到延迟加载的工具、只反复调用它在之前轮次用过的工具、调用请求中未声明的函数，或者返回名称以 `retriever:` 开头的内部调用步骤。在每种情况下，都请检查每个请求是否发送了完整的 `tools` 数组，包括使用 `previous_interaction_id` 的链式请求。API 不会在请求之间存储工具声明。请参阅[在每个请求中发送完整的 tools 数组](/docs/tool-retrieval#resend-tools)。

## 重试策略

如果你收到的错误提示应当重试请求（例如 `429 RESOURCE_EXHAUSTED` 或 `503 UNAVAILABLE`），我们建议实现指数退避策略。这意味着在首次重试前等待一小段时间，然后逐步增加后续重试之间的等待时间。

Gemini API 的官方客户端 SDK（例如 [Python SDK](https://github.com/googleapis/python-genai)）默认包含带指数退避的自动重试逻辑，用于处理超时、网络问题和速率限制（`429` 和 `5xx` 状态码）等瞬时错误。例如，Python SDK 会自动重试瞬时错误最多四次，初始延迟约为 1 秒，最大延迟为 60 秒。

如果你直接发起 REST API 请求或自定义重试逻辑，请遵循以下最佳实践，以提高请求成功的可能性，并避免使服务过载：

* **使用指数退避：**在首次重试前等待一小段时间（例如 1 秒），然后以指数方式增加延迟（例如 2 秒、4 秒、8 秒）。
* **加入抖动：**在延迟中加入随机的"抖动"，以帮助避免所有客户端在同一时刻重试。
* **仅对特定错误重试：**只对瞬时错误（如 `429`、`408` 或 `5xx`）重试。不要对客户端错误（如 `400`、`402` 或 `403`）重试，因为它们表示诸如 API 密钥无效、预付额度耗尽或语法错误等问题。
* **设置最大重试次数：**定义最大重试次数，以防止无限循环。

## 检查你的 API 调用是否存在模型参数错误

确认你的模型参数在以下取值范围内：

| **模型参数** | **取值（范围）** |
| :--- | :--- |
| Candidate count | 1-8（整数，Gemini 3 和 4 不支持） |
| Temperature | 0.0-1.0（在 Gemini 3.6+ 和 4 上被忽略；在较早的 Gemini 3 模型上保持默认值） |
| Max output tokens | 使用[模型页面](/docs/models)确定你所用模型的最大 token 数。 |
| TopP | 0.0-1.0（在 Gemini 3.6+ 和 4 上被忽略；在较早的 Gemini 3 模型上保持默认值） |

除了检查参数取值，还要确认你使用的是正确的 [API 版本](/api-reference/api-versions)（例如 `/v1` 或 `/v1beta`），以及支持你所需功能的模型。例如，如果某项功能处于 Beta 发布阶段，它仅在 `/v1beta` API 版本中可用。

## 检查模型是否选择正确

确认你使用的是[模型页面](/docs/models)上列出的受支持模型。

## 使用思考模型时延迟更高或 token 用量更大

延迟更高或 token 用量更大，通常是因为 Gemini 3.x 模型默认启用了思考。已弃用的 Gemini 2.5 模型也使用默认思考。

思考模型会生成内部推理 token 以提升质量。这一推理过程同时增加了响应延迟和总 token 消耗。

如果你优先考虑更低的延迟，或需要尽量降低成本，可以降低思考级别或关闭思考。

有关配置细节和代码示例，请参阅[思考指南](/docs/thinking#thinking-levels)。

## 安全问题

如果你看到某个提示词因 API 调用中的安全设置而被阻止，请对照你在 API 调用中设置的过滤器检查该提示词。

如果你看到 `BlockedReason.OTHER`，说明查询或响应可能违反了[服务条款](/docs/terms)，或属于其他不受支持的情况。

## 复述（Recitation）问题

如果你看到模型因 RECITATION 原因停止生成输出，这意味着模型输出可能与某些数据相似。要解决这个问题，请尽量让提示词/上下文独一无二。对于支持采样参数的较早模型，你还可以使用更高的 temperature。


:::note
`temperature`、`top_p` 和 `top_k` 参数控制较早模型生成响应的方式。Gemini 4 和 Gemini 3.6+ 模型会忽略 `temperature`、`top_p` 和 `top_k` 的自定义值，并返回弃用警告响应头（在未来版本中将返回 `400` 错误）。请从你的请求配置中移除 `temperature`、`top_p` 和 `top_k`。对于较早的 Gemini 3 模型，请将这些参数保持默认值，以避免推理性能下降。
:::


## 重复 token 问题

如果你看到输出的 token 重复，请尝试以下建议来减少或消除它们。temperature 调整仅适用于支持采样参数的较早模型；对于 Gemini 3 和 Gemini 4 模型，请改用提示词和系统指令方面的变通方法。

| 说明 | 原因 | 建议的变通方法 |
| :--- | :--- | :--- |
| Markdown 表格中重复的连字符 | 当表格内容较长时，模型会尝试创建视觉上对齐的 Markdown 表格，从而出现这种情况。不过，Markdown 中的对齐并非正确渲染所必需。 | 在提示词中添加说明，为模型提供生成 Markdown 表格的具体准则。提供遵循这些准则的示例。对于支持采样参数的较早模型，你也可以尝试调整 temperature（>= 0.8）。以下是你可以添加到提示词中的一组示例准则，用于防止该问题：# Markdown Table Format * Separator line: Markdown 表格必须在表头行下方包含分隔行。分隔行每列只能使用 3 个连字符，例如：\|---\|---\|---\|。使用更多连字符如 ----、-----、------ 可能导致错误。在这些分隔字符串中，请始终使用 \|:---\|、\|---:\| 或 \|---\|。例如：\| Date \| Description \| Attendees \| \|---\|---\|---\| \| 2024-10-26 \| Annual Conference \| 500 \| \| 2025-01-15 \| Q1 Planning Session \| 25 \| * Alignment: 不要对齐列。始终使用 \|---\|。三列时，使用 \|---\|---\|---\| 作为分隔行。四列时使用 \|---\|---\|---\|---\|，依此类推。* Conciseness: 保持单元格内容简短、切中要点。* Never pad column headers or other cells with lots of spaces to match with width of other content. Only a single space on each side is needed. For example, always do "\| column name \|" instead of "\| column name \|". Extra spaces are wasteful. A markdown renderer will automatically take care displaying the content in a visually appealing form. |
| Markdown 表格中重复的 token | 与重复的连字符类似，当模型尝试在视觉上对齐表格内容时会出现这种情况。Markdown 中的对齐并非正确渲染所必需。 | 尝试在你的系统提示词中添加类似下面的说明：FOR TABLE HEADINGS, IMMEDIATELY ADD ' \|' AFTER THE TABLE HEADING。对于支持采样参数的较早模型，请尝试更高的 temperature（>= 0.8）以减少输出中的重复。 |
| 结构化输出中重复的换行符（`\n`） | 当模型输入包含 unicode 或诸如 `\u`、`\t` 之类的转义序列时，可能导致换行符重复。 | 检查并替换提示词中不允许的转义序列，改用 UTF-8 字符。例如，JSON 示例中的 `\u` 转义序列可能导致模型在其输出中也使用它们。请向模型说明允许的转义。添加如下系统指令：In quoted strings, the only allowed escape sequences are \\, \n, and \". Instead of \u escapes, use UTF-8. |
| 使用结构化输出时出现重复文本 | 当模型输出的字段顺序与定义的结构化 schema 不一致时，可能导致文本重复。 | 不要在提示词中指定字段顺序。将所有输出字段都设为必填。 |
| 重复的工具调用 | 当模型失去先前思考的上下文，和/或被强制调用一个不可用的端点时，可能出现这种情况。 | 指示模型在其思考过程中保持状态。将以下内容添加到系统指令末尾：When thinking silently: ALWAYS start the thought with a brief (one sentence) recap of the current progress on the task. In particular, consider whether the task is already done. |
| 不属于结构化输出的重复文本 | 当模型卡在某个无法解决的请求上时，可能出现这种情况。 | 如果开启了思考，请避免在指令中显式规定如何思考问题。只需索要最终输出。对于支持采样参数的较早模型，请尝试更高的 temperature >= 0.8。添加诸如"Be concise"、"Don't repeat yourself"或"Provide the answer once"之类的说明。 |

## 项目受限或不可用

你的 API 请求可能返回 `403 PERMISSION_DENIED`（"Your project has been denied access"）。你在 [Google AI Studio](https://aistudio.google.com/) 中的项目状态也可能显示 **Verification needed**、**Restricted**、**Free tier unavailable**、**Billing issue** 或 **Unavailable**。以下各节介绍如何针对每种类型进行排查。请参阅适用于你项目的那一节：

### 需要项目或账号验证

如果你的项目显示 **Verification needed**，或返回带 `FREE_TIER_VERIFICATION_REQUIRED` 的 `403 PERMISSION_DENIED`，又或者 Google AI Studio 在出现异常活动后要求你验证账号，请执行以下操作之一：

*   按照[项目与账号验证](/docs/verification)的说明，在 Google AI Studio 中使用移动设备完成验证。
*   [设置结算](/docs/billing#setup-billing)，以便在不验证设备的情况下使用付费层级。

### Gemini API 免费层级不可用

并非所有 Google Cloud 项目或账号都符合 Gemini API 免费层级的条件。如果你的项目被限制使用免费层级：

*   **在同一项目中创建新的 API 密钥不会解决该错误。**Google 在 Google Cloud 项目层面评估资格。
*   **要在此项目中使用 Gemini API，你必须升级到付费层级**，方法是关联一个有效的 [Cloud Billing 账号](https://aistudio.google.com/billing)。
*   注意：将项目升级到付费层级并不会解锁免费层级配额。Google 会按 [Gemini API 定价](/docs/pricing)对付费层级用量计费，或从符合条件的 Google Cloud 赠金中扣减。

### Cloud Billing 账号付款或验证问题

如果你的项目已关联 Cloud Billing 账号并显示 **Billing issue**（或返回 `403 PERMISSION_DENIED` 且提及付款或验证问题）：

*   请访问 [AI Studio 结算页面](https://aistudio.google.com/billing)或 [Google Cloud Billing 控制台](https://console.cloud.google.com/billing)，查看任何验证提示、更新支付方式，或处理逾期余额。
*   一旦你的结算账号恢复正常状态，你的项目会自动恢复 API 访问权限。

### 泄露或被阻止的 API 密钥

如果 `403 PERMISSION_DENIED` 错误指出你的 API 密钥被举报为泄露或被阻止：

*   前往 [AI Studio API 密钥页面](https://aistudio.google.com/apikeys)生成新的 API 密钥，并更新你的应用凭据。
*   切勿将 API 密钥直接嵌入客户端代码或公共仓库中。

### 项目或结算账号因政策被暂停

如果 Google 因政策违规暂停了你的 Google Cloud 项目或 Cloud Billing 账号，请检查关联的电子邮件地址。访问 [Google Cloud 控制台](https://console.cloud.google.com/)查看任何暂停通知，并遵循[项目暂停准则](https://cloud.google.com/resource-manager/docs/project-suspension-guidelines)。


:::note
诸如 `models.list`（`GET /v1beta/models`）之类的只读元数据端点仅校验你的 API 密钥是否存在，不会检查项目层级资格或结算状态。`models.list` 返回 `200 OK` 并不能保证你的项目已启用推理调用（`generateContent`、`streamGenerateContent` 或 `interactions`）。
:::


## 被阻止或无法使用的 API 密钥

本节介绍如何检查你的 Gemini API 密钥是否被阻止，以及该如何处理。

### 了解密钥被阻止的原因

我们发现了一个漏洞，某些 API 密钥可能已被公开暴露。为保护你的数据并防止未经授权的访问，我们已主动阻止这些已知泄露的密钥访问 Gemini API。

### 确认你的密钥是否受影响

如果你的密钥已知被泄露，你将无法再使用该密钥调用 Gemini API。你可以使用 [Google AI Studio](/docs/api-key)查看你的任何 API 密钥是否被阻止调用 Gemini API，并生成新密钥。尝试使用这些密钥时，你还可能看到以下错误：

```none
Your API key was reported as leaked. Please use another API key.
```

### 对被阻止 API 密钥的处理

你应当使用 [Google AI Studio](/docs/api-key)为你的 Gemini API 集成生成新的 API 密钥。我们强烈建议审查你的 API 密钥管理实践，确保新密钥得到安全保管且未被公开暴露。

### 因漏洞导致的意外费用

请[提交结算支持案例](https://console.cloud.google.com/support/chat)。我们的结算团队正在处理此事，我们会尽快通报进展。

### Google 针对泄露密钥的安全措施

**如果我的 API 密钥泄露，Google 将如何帮助保护我的账号免受费用超支和滥用？**

- 我们正在转向这样的方式：当你通过 [Google AI Studio](/docs/api-key)请求新密钥时，签发的 API 密钥默认仅限用于 Google AI Studio，不会接受来自其他服务的调用。这有助于防止任何意外的跨密钥使用。
- 我们默认阻止已泄露并用于 Gemini API 的 API 密钥，以帮助防止费用和你的应用数据被滥用。
- 你将能够在 [Google AI Studio](/docs/api-key)中查看你的 API 密钥状态；当我们发现你的 API 密钥泄露时，我们会努力主动通知你以便立即处理。

## 改善模型输出

如需更高质量的模型输出，可以尝试编写更具结构化的提示词。[提示词工程指南](/docs/prompting-strategies)页面介绍了一些基本概念、策略和最佳实践，供你入门。

## 理解 token 限制

阅读我们的 [token 指南](/docs/tokens)，更好地理解如何统计 token 及其限制。

## 已知问题

* API 仅支持有限的一些语言。提交不支持语言的提示词可能产生意外响应，甚至是被阻止的响应。请参阅[模型详情页面](/docs/models)以获取更新。

## 提交缺陷

如有疑问，请加入 [Google AI 开发者论坛](https://discuss.ai.google.dev)的讨论。
