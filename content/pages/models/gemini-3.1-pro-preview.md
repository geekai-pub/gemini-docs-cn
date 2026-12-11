---
title: Gemini 3.1 Pro preview
description: Gemini 3.1 Pro preview（`gemini-3.1-pro-preview`）模型规格：数据类型、token 上限、能力支持、价格与 customtools 端点说明。
updated: 2026-12-11
---

Gemini 3.1 Pro Preview 旨在完善 Gemini 3 Pro 系列的性能与可靠性，提供更好的思考能力、更高的 token 效率，以及更接地、更符合事实的体验。它针对软件工程行为与可用性进行了优化，也适用于需要精确工具调用和跨真实领域可靠多步执行的智能体工作流。

[在 Google AI Studio 中试用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-pro-preview)

## 文档

有关功能与能力的完整介绍，请访问 [Gemini 3 开发者指南](/docs/latest-model)页面。

## gemini-3.1-pro-preview


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.1-pro-preview` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频和 PDF **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 1,048,576 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**优先推理**](/docs/priority-inference) 支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 预览版：`gemini-3.1-pro-preview` * 预览版：[`gemini-3.1-pro-preview-customtools`](/docs/models/gemini-3.1-pro-preview#gemini-31-pro-preview-customtools) |
| 最新更新 | 2026 年 2 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-1-pro/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.1-pro-preview#pricing)。 |


### gemini-3.1-pro-preview-customtools

对于同时使用 bash 和自定义工具的开发者，Gemini 3.1 Pro Preview 提供了一个可通过 API 使用的独立端点 `gemini-3.1-pro-preview-customtools`。该端点更擅长优先处理你的自定义工具（例如 `view_file` 或 `search_code`）。

请注意，虽然 `gemini-3.1-pro-preview-customtools` 针对使用自定义工具和 bash 的智能体工作流进行了优化，但在某些无法从这类工具中获益的用例中，你可能会看到质量波动。

## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $2.00，提示词 <= 200k tokens $4.00，提示词 > 200k tokens |
| 输出价格（含思考 token） | 不可用 | $12.00，提示词 <= 200k tokens $18.00，提示词 > 200k |
| 上下文缓存价格 | 不可用 | $0.20，提示词 <= 200k tokens $0.40，提示词 > 200k 每小时 $4.50 / 1,000,000 tokens（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**可在 Google AI Studio 中测试。

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $1.00，提示词 <= 200k tokens $2.00，提示词 > 200k tokens |
| 输出价格（含思考 token） | 不可用 | $6.00，提示词 <= 200k tokens $9.00，提示词 > 200k |
| 上下文缓存价格 | 不可用 | *与标准层级相同* $0.20，提示词 <= 200k tokens $0.40，提示词 > 200k 每小时 $4.50 / 1,000,000 tokens（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**可在 Google AI Studio 中测试。

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $1.00，提示词 <= 200k tokens $2.00，提示词 > 200k tokens |
| 输出价格（含思考 token） | 不可用 | $6.00，提示词 <= 200k tokens $9.00，提示词 > 200k |
| 上下文缓存价格 | 不可用 | *与标准层级相同* $0.20，提示词 <= 200k tokens $0.40，提示词 > 200k 每小时 $4.50 / 1,000,000 tokens（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**可在 Google AI Studio 中测试。

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $3.60，提示词 <= 200k tokens $7.20，提示词 > 200k tokens |
| 输出价格（含思考 token） | 不可用 | $21.60，提示词 <= 200k tokens $32.40，提示词 > 200k |
| 上下文缓存价格 | 不可用 | $0.36，提示词 <= 200k tokens $0.72，提示词 > 200k 每小时 $8.10 / 1,000,000 tokens（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**可在 Google AI Studio 中测试。

:::
