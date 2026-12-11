---
title: Gemini 2.5 Flash-Lite
description: Gemini 2.5 Flash-Lite（`gemini-2.5-flash-lite`）模型规格：数据类型、token 上限、能力支持与价格说明。
updated: 2026-12-11
---

:::note
为确保所有用户都能获得可靠的性能，我们正在限制过去曾积极使用 2.5 系列模型的用户对 2.5 模型的访问。`gemini-2.5-flash-lite` 并未弃用，在另行通知之前将继续通过 API 提供服务。对于任何新项目，请使用我们的最新模型：Gemini 4 Hydrogen 或 3.5 Flash-Lite。这有助于我们为既有的旧版工作流和新应用都保留足够容量。
:::


​我们最具成本效益的多模态模型，为高频、轻量任务提供最快的性能。Gemini 2.5 Flash-Lite 最适合大批量分类、简单的数据提取，以及预算和速度为首要约束的极低延迟应用。

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-2.5-flash-lite)

## gemini-2.5-flash-lite


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-2.5-flash-lite` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频、PDF **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 1,048,576 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**优先推理**](/docs/priority-inference) 支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-2.5-flash-lite` * 已关停：[gemini-2.5-flash-lite-preview-09-2025](/docs/models/gemini-2.5-flash-lite-preview-09-2025) |
| 最新更新 | 2025 年 7 月 |
| 知识截止日期 | 2025 年 1 月 |
| 价格 | 见下方[价格](/docs/models/gemini-2.5-flash-lite#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格（文本、图像、视频） | 免费 | $0.10（文本 / 图像 / 视频） $0.30（音频） |
| 输出价格（含思考 token） | 免费 | $0.40 |
| 上下文缓存价格 | 不可用 | $0.01（文本 / 图像 / 视频） $0.03（音频） 每小时 $1.00 / 1,000,000 tokens（存储价格） |
| Google 搜索接地 | 免费，最多 500 RPD（与 Flash RPD 共享限额） | 1,500 RPD（免费，与 Flash RPD 共享限额），之后每 1,000 次接地提示 $35 |
| Google 地图接地 | 500 RPD | 1,500 RPD（免费），之后每 1,000 次接地提示 $25 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格（文本、图像、视频） | 不可用 | $0.05（文本 / 图像 / 视频） $0.15（音频） |
| 输出价格（含思考 token） | 不可用 | $0.20 |
| 上下文缓存价格 | 不可用 | $0.01（文本 / 图像 / 视频） $0.03（音频） 每小时 $1.00 / 1,000,000 tokens（存储价格） |
| Google 搜索接地 | 不可用 | 1,500 RPD（免费，与 Flash RPD 共享限额），之后每 1,000 次接地提示 $35 |
| Google 地图接地 | 不可用 | 不可用 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格（文本、图像、视频） | 不可用 | $0.05（文本 / 图像 / 视频） $0.15（音频） |
| 输出价格（含思考 token） | 不可用 | $0.20 |
| 上下文缓存价格 | 不可用 | $0.01（文本 / 图像 / 视频） $0.03（音频） 每小时 $1.00 / 1,000,000 tokens（存储价格） |
| Google 搜索接地 | 不可用 | 1,500 RPD（免费，与 Flash RPD 共享限额），之后每 1,000 次接地提示 $35 |
| Google 地图接地 | 不可用 | 不可用 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格（文本、图像、视频） | 免费 | $0.18（文本 / 图像 / 视频） $0.54（音频） |
| 输出价格（含思考 token） | 免费 | $0.72 |
| 上下文缓存价格 | 不可用 | $0.018（文本 / 图像 / 视频） $0.054（音频） 每小时 $1.80 / 1,000,000 tokens（存储价格） |
| Google 搜索接地 | 免费，最多 500 RPD（与 Flash RPD 共享限额） | 1,500 RPD（免费，与 Flash RPD 共享限额），之后每 1,000 次接地提示 $35 |
| Google 地图接地 | 500 RPD | 1,500 RPD（免费），之后每 1,000 次接地提示 $25 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::
