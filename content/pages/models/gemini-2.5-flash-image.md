---
title: Gemini 2.5 Flash image (Nano Banana)
description: Gemini 2.5 Flash Image（Nano Banana，`gemini-2.5-flash-image`）模型规格：数据类型、token 上限、能力支持与价格。
updated: 2026-12-11
---

这是我们用于高速视觉创作的最佳引擎，具备顶尖的速度与效率。Gemini 2.5 Flash Image 又称 Nano Banana，最适合大批量生成、对话式图像编辑，以及需要原生多模态理解的低延迟创意工作流。

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-2.5-flash-image)

## 文档

有关功能与能力的完整介绍，请参阅[图像生成](/docs/image-generation)指南。

## gemini-2.5-flash-image


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-2.5-flash-image` |
| 支持的数据类型 | **输入** 图像和文本 **输出** 图像和文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 65,536 **输出 token 上限** 32,768 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 不支持 [**图像生成**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 不支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-2.5-flash-image` * 已弃用：`gemini-2.5-flash-image-preview` |
| 最新更新 | 2025 年 10 月 |
| 知识截止日期 | 2025 年 6 月 |
| 价格 | 见下方[价格](/docs/models/gemini-2.5-flash-image#pricing)。 |


## 价格

文本输出价格为每 100 万 tokens $2.50（Batch 和 Flex 为每 100 万 tokens $1.25，优先推理为每 100 万 tokens $4.50）。


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.30（文本 / 图像） |
| 输出价格 | 不可用 | 每张图像 $0.039* |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.15（文本 / 图像） |
| 输出价格 | 不可用 | 每张图像 $0.0195* |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.15（文本 / 图像） |
| 输出价格 | 不可用 | 每张图像 $0.0195* |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.54（文本 / 图像） |
| 输出价格 | 不可用 | 每张图像 $0.0702* |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 图像输出按每 1,000,000 tokens $30 计费。最大 1024x1024px 的输出图像会消耗 1290 tokens，相当于每张图像 $0.039。
