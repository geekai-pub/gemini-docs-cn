---
title: Gemini 3 Pro image
description: Gemini 3 Pro Image（Nano Banana Pro，`gemini-3-pro-image`）模型规格：数据类型、token 上限、能力支持与价格。
updated: 2026-12-11
---

**Nano Banana Pro** 是一款面向专业级图像编辑与生成的精密推理驱动引擎，提供录音棚级的精度与高级创意控制。Nano Banana Pro 最适合复杂平面设计、高保真产品效果图，以及需要准确文本渲染和通过 Google 搜索获取真实世界接地的事实性数据可视化。

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-3-pro-image)

## 文档

有关功能与能力的完整介绍，请访问[图像生成](/docs/image-generation)页面。

## gemini-3-pro-image


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3-pro-image` |
| 支持的数据类型 | **输入** 图像和文本 **输出** 图像和文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 65,536 **输出 token 上限** 32,768 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-3-pro-image` |
| 最新更新 | 2025 年 11 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-pro-image/) |
| 价格 | 见下方[价格](/docs/models/gemini-3-pro-image#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $2.00（文本 / 图像），相当于每张图像 $0.0011* |
| 输出价格 | 不可用 | $12.00（文本与思考） $120.00（图像） 相当于每张 1K/2K 图像 $0.134、每张 4K 图像 $0.24 |
| Google 搜索接地*** | 不可用**** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| 用于改进我们的产品 | N/A | [否](/docs/terms) |

:::


* 图像输入按每张图像 560 tokens 或 $0.0011 计。

** 图像输出按每 1,000,000 tokens $120 计费。从 1024x1024px（1K）到最大 2048x2048px（2K）的输出图像会消耗 1120 tokens，相当于每张图像 $0.134。最大 4096x4096px（4K）的输出图像会消耗 2000 tokens，相当于每张图像 $0.24。

*** 客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**** 可在 Google AI Studio 中测试。
