---
title: Gemini Robotics ER 2
description: 面向机器人的视觉语言模型，支持空间推理、智能体代码执行与多机器人协同。
updated: 2026-12-11
---

Gemini Robotics ER 2 是面向机器人的视觉语言模型（VLM），接受文本、图像、视频和音频输入。它支持空间推理、视频理解、智能体代码执行、多步骤工具编排以及多机器人协同。

[在 Google AI Studio 中试用](https://aistudio.google.com/prompts/new_chat?model=gemini-robotics-er-2-preview)

## 文档

访问[机器人](/docs/robotics-overview)页面，了解功能与能力的完整说明。

## gemini-robotics-er-2-preview


:::tabs

@tab 标签

| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-robotics-er-2-preview` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频 **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**计算机使用**](/docs/computer-use) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 消费选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**Priority 推理**](/docs/priority-inference) 不支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。预览版：`gemini-robotics-er-2-preview` |
| 最新更新 | 2026 年 7 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-robotics-er-2/) |
| 价格 | 见本页的价格部分。 |

@tab 标签

| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-robotics-er-2-streaming-preview` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频 **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 不支持 [**计算机使用**](/docs/computer-use) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 消费选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**Priority 推理**](/docs/priority-inference) 不支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。预览版：`gemini-robotics-er-2-streaming-preview` |
| 最新更新 | 2026 年 7 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-robotics-er-2/) |
| 价格 | 见本页的价格部分。 |

@tab 标签

| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-robotics-er-1.6-preview` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频 **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**计算机使用**](/docs/computer-use) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 消费选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**Priority 推理**](/docs/priority-inference) 支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。已关停：`gemini-robotics-er-1.6-preview` |
| 最新更新 | 2025 年 12 月 |
| 知识截止时间 | 2025 年 1 月 |

:::


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $1.00（文本 / 图像 / 视频 / 音频），截至 2026 年 12 月 31 日。 \\ $2.00（文本 / 图像 / 视频 / 音频），自 2027 年 1 月 1 日起。 |
| 输出价格（含思考 token） | 免费 | $5.00，截至 2026 年 12 月 31 日。 \\ $10.00，自 2027 年 1 月 1 日起。 |
| 上下文缓存价格 | 不可用 | $0.10，截至 2026 年 12 月 31 日。 \\ $0.20，自 2027 年 1 月 1 日起。 \\ $0.50 / 每 1,000,000 token 每小时（存储价格），截至 2026 年 12 月 31 日。 \\ $1.00 / 每 1,000,000 token 每小时（存储价格），自 2027 年 1 月 1 日起。 |
| 使用 Google 搜索接地 | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.50（文本 / 图像 / 视频 / 音频），截至 2026 年 12 月 31 日。 \\ $1.00（文本 / 图像 / 视频 / 音频），自 2027 年 1 月 1 日起。 |
| 输出价格（含思考 token） | 不可用 | $2.50，截至 2026 年 12 月 31 日。 \\ $5.00，自 2027 年 1 月 1 日起。 |
| 上下文缓存价格 | 不可用 | $0.05，截至 2026 年 12 月 31 日。 \\ $0.10，自 2027 年 1 月 1 日起。 \\ $0.50 / 每 1,000,000 token 每小时（存储价格），截至 2026 年 12 月 31 日。 \\ $1.00 / 每 1,000,000 token 每小时（存储价格），自 2027 年 1 月 1 日起。 |
| 使用 Google 搜索接地 | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::
