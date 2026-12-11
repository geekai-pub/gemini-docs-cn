---
title: Gemini 3.1 Flash Lite image
description: Gemini 3.1 Flash Lite Image（Nano Banana 2 Lite，`gemini-3.1-flash-lite-image`）模型规格：数据类型、token 上限、能力支持与价格。
updated: 2026-12-11
---

**Nano Banana 2 Lite** 被设计为图像生成家族中的效率专家，提供超低延迟、高性价比的图像生成与编辑。该模型以亚 2 秒延迟和显著降低的 TPU 计算成本为目标，可支撑大批量交互式开发者用例与实时消费级应用。

**关键能力：**

*   **端到端延迟低于 2 秒**
*   **交错的生成与编辑**，原生支持 文本 -> 文本 + 图像，以及 图像 + 文本 -> 文本 + 图像。
*   **针对更低分辨率**（1K，即 1024x1024px）**进行了优化**。
*   支持一组离散的 **14 种宽高比**，包含标准格式。
*   **快速的多轮局部编辑**（替换颜色、制作贴纸、调整背景）。
*   保持与原版 Nano Banana 标准一致的高角色一致性。
*   新增 `1:1`、`3:2`、`2:3`、`3:4`、`4:3`、`4:5`、`5:4`、`9:16`、`16:9`、`21:9` 宽高比。
*   支持的 `image_size` 值：`1024px`（1K）。*（注意：不支持 2K 和 4K）。*
*   **SynthID 水印（始终开启）+ C2PA**。

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-3.1-flash-lite-image)

## 文档

有关功能与能力的完整介绍，请访问[图像生成](/docs/image-generation)页面。

## gemini-3.1-flash-lite-image


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.1-flash-lite-image` |
| 支持的数据类型 | **输入** 文本、图像、视频和 PDF **输出** 图像和文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 65,536 **输出 token 上限** 4,096 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 不支持 [**图像生成**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持（支持 minimal 和 high） [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-3.1-flash-lite-image` |
| 最新更新 | 2026 年 6 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-1-flash-lite-image/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.1-flash-lite-image#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.25（文本 / 图像 / 视频） |
| 输出价格 | 不可用 | $1.50（文本与思考） $30.00（图像） 相当于每张 1K 分辨率图像 $0.0336* |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.125（文本 / 图像 / 视频） |
| 输出价格 | 不可用 | $0.75（文本与思考） $15.00（图像） 相当于每张 1K 分辨率图像 $0.0168* |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 图像输出按每 1,000,000 tokens $30 计费。1K（1024x1024px）的输出图像会消耗 1120 tokens，相当于每张图像 $0.0336。
