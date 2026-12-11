---
title: Gemini 4 Hydrogen
description: 兼具速度与效率的 Gemini 4 模型，面向日常编码与智能体工作流。
updated: 2026-12-11
---

Gemini 4 Hydrogen（`gemini-4-hydrogen`）将前沿智能带给所有人，为日常编码与智能体工作流提供速度与效率，并配备统一的 1M token 上下文窗口以及最高 1M token 的长解码。

[在 Google AI Studio 中试用](https://aistudio.google.com/prompts/new_chat?model=gemini-4-hydrogen)


:::note
使用你的编码智能体迁移到 Gemini 4 Hydrogen：

```prompt
Migrate this project to gemini-4-hydrogen using https://aistudio.google.com/docs/models/gemini-4-hydrogen and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


## 文档

访问 [Gemini 4 Hydrogen 的新变化](/docs/whats-new-gemini-4-hydrogen)页面，了解功能、相对 Gemini 3.8 Flash 的 API 变更与迁移指导的完整说明，或阅读[选择模型](/docs/choosing-a-model)，将 Hydrogen 与 Carbon、Neon 和 Flash-Lite 进行比较。

## gemini-4-hydrogen


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-4-hydrogen` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频和[文档](/docs/document-processing)（PDF、Office、OpenDocument） **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **上下文窗口（输入与输出合计的 token 上限）** 1,048,576 **最大输出** 65,536（默认同步）/ 最高 1,048,576（配合[长解码](/docs/long-decode)） |
| 能力 | [**智能体视频理解**](/docs/video-understanding#agentic-video-understanding) 支持 [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**计算机使用**](/docs/computer-use) 支持 [**上下文缓存**](/docs/caching) 支持 注意：不支持显式缓存。 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**工具检索**](/docs/tool-retrieval) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 消费选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**Priority 推理**](/docs/priority-inference) 支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-4-hydrogen` |
| 最新更新 | 2026 年 11 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-4-hydrogen/) |
| 价格 | 见下方[价格](/docs/models/gemini-4-hydrogen#pricing)。 |


## 价格


:::note
模型处理的每个 token 都会被计数并计费，包括思考 token，以及使用接地功能时的内部工具系统指令和函数声明。
:::


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $1.50 |
| 输出价格（含思考 token） | 免费 | $7.50 |
| 上下文缓存价格 | 免费 | $0.075 仅隐式缓存（不支持显式缓存）。 |
| 使用 Google 搜索接地* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 使用 Google 地图接地 | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


*客户提交给 Gemini 的请求可能会产生一个或多个 Google 搜索查询。你将按实际执行的每次单独搜索查询付费。

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.75 |
| 输出价格（含思考 token） | 不可用 | $3.75 |
| 上下文缓存价格 | 不可用 | $0.0375 仅隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.75 |
| 输出价格（含思考 token） | 不可用 | $3.75 |
| 上下文缓存价格 | 不可用 | $0.0375 仅隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $2.70 |
| 输出价格（含思考 token） | 免费 | $13.50 |
| 上下文缓存价格 | 免费 | $0.135 仅隐式缓存（不支持显式缓存）。 |
| 使用 Google 搜索接地* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 使用 Google 地图接地 | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


*客户提交给 Gemini 的请求可能会产生一个或多个 Google 搜索查询。你将按实际执行的每次单独搜索查询付费。

@tab 标签

:::note
Gemini API 贡献者层级以仅限邀请的私密预览版形式提供。速度与可靠性等同于 [Standard 层级推理](/docs/optimization)。符合条件的用户将通过电子邮件收到邀请，并在 AI Studio 中看到提示。
:::


| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元*） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.75 |
| 输出价格（含思考 token） | 免费 | $3.75 |
| 上下文缓存价格 | 免费 | $0.0375 仅隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [是](/docs/logs-policy#contributor-tier) |


*折扣与模型可用性可能会发生变化。

:::
