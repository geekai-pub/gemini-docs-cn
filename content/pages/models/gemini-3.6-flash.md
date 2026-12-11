---
title: Gemini 3.6 Flash
description: Gemini 3.6 Flash（`gemini-3.6-flash`）模型规格：数据类型、token 上限、能力支持与价格。
updated: 2026-12-11
---

:::note
Gemini 3.6 Flash（`gemini-3.6-flash`）是一款上一代 Flash 模型，仍可供生产使用。如需我们最新的 Flash 模型，请参见 [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash)。
:::


​Gemini 3.6 Flash 以更高的速度和更低的成本，为真实世界的任务提供持续的前沿级智能。它面向智能体时代而设计，擅长代码生成、智能体执行和空间推理。该模型对于涉及复杂编码循环与迭代的快速智能体循环尤为有效。

[在 Google AI Studio 中试用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.6-flash)

## 文档

有关功能与能力的完整介绍，请访问 [Gemini 3.6 Flash 与 3.5 Flash-Lite 新特性](/docs/whats-new-gemini-3.6)页面。

## gemini-3.6-flash


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.6-flash` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频和 PDF **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 1,048,576 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**计算机使用**](/docs/computer-use) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**工具检索**](/docs/tool-retrieval) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**优先推理**](/docs/priority-inference) 支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-3.6-flash` |
| 最新更新 | 2026 年 7 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-6-flash/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.6-flash#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 截至 2026 年 12 月 31 日 $0.75。自 2027 年 1 月 1 日起 $1.50。 |
| 输出价格（含思考 token） | 免费 | 截至 2026 年 12 月 31 日 $3.75。自 2027 年 1 月 1 日起 $7.50。 |
| 上下文缓存价格 | 免费 | 截至 2026 年 12 月 31 日 $0.075。自 2027 年 1 月 1 日起 $0.15。截至 2026 年 12 月 31 日每小时 $0.50 / 1,000,000 tokens（存储价格）。自 2027 年 1 月 1 日起每小时 $1.00 / 1,000,000 tokens（存储价格）。 |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | 截至 2026 年 12 月 31 日 $0.375。自 2027 年 1 月 1 日起 $0.75。 |
| 输出价格（含思考 token） | 不可用 | 截至 2026 年 12 月 31 日 $1.875。自 2027 年 1 月 1 日起 $3.75。 |
| 上下文缓存价格 | 不可用 | 截至 2026 年 12 月 31 日 $0.0375。自 2027 年 1 月 1 日起 $0.075。截至 2026 年 12 月 31 日每小时 $0.50 / 1,000,000 tokens（存储价格）。自 2027 年 1 月 1 日起每小时 $1.00 / 1,000,000 tokens（存储价格）。 |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | 截至 2026 年 12 月 31 日 $0.375。自 2027 年 1 月 1 日起 $0.75。 |
| 输出价格（含思考 token） | 不可用 | 截至 2026 年 12 月 31 日 $1.875。自 2027 年 1 月 1 日起 $3.75。 |
| 上下文缓存价格 | 不可用 | 截至 2026 年 12 月 31 日 $0.0375。自 2027 年 1 月 1 日起 $0.075。截至 2026 年 12 月 31 日每小时 $0.50 / 1,000,000 tokens（存储价格）。自 2027 年 1 月 1 日起每小时 $1.00 / 1,000,000 tokens（存储价格）。 |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 截至 2026 年 12 月 31 日 $1.35。自 2027 年 1 月 1 日起 $2.70。 |
| 输出价格（含思考 token） | 免费 | 截至 2026 年 12 月 31 日 $6.75。自 2027 年 1 月 1 日起 $13.50。 |
| 上下文缓存价格 | 免费 | 截至 2026 年 12 月 31 日 $0.135。自 2027 年 1 月 1 日起 $0.27。截至 2026 年 12 月 31 日每小时 $0.50 / 1,000,000 tokens（存储价格）。自 2027 年 1 月 1 日起每小时 $1.00 / 1,000,000 tokens（存储价格）。 |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**可在 Google AI Studio 中测试。
