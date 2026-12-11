---
title: Gemini 3.1 Flash image
description: Gemini 3.1 Flash Image（Nano Banana 2，`gemini-3.1-flash-image`）模型规格：数据类型、token 上限、能力支持与价格。
updated: 2026-12-11
---

**Nano Banana 2** 以主流价位和低延迟提供高质量的图像生成与对话式编辑。它是 [Gemini 3 Pro Image](/docs/models/gemini-3-pro-image) 的高效率版本，针对速度与大批量开发者用例进行了优化。

**主要更新：**

* 新的输出分辨率选项：
  * 新增对 0.5K、2K 和 4K 的支持，默认 1K

* 新的图像搜索接地：
  * 融合文本与图像搜索结果，用实时网络数据辅助生成

  * 无论思考开启还是关闭均受支持


* 新增 1:4、4:1、1:8 和 8:1 宽高比
* 改进的宽高比遵循度
* 改进的图像质量与一致性
* 改进的国际化文本渲染

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-3.1-flash-image)

## 文档

有关功能与能力的完整介绍，请访问[图像生成](/docs/image-generation)页面。

## gemini-3.1-flash-image


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.1-flash-image` |
| 支持的数据类型 | **输入** 文本、图像、视频和 PDF **输出** 图像和文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 32,768 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-3.1-flash-image` |
| 最新更新 | 2026 年 2 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-1-flash-image/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.1-flash-image#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.50（文本 / 图像） |
| 输出价格 | 不可用 | $3（文本与思考） $60.00（图像） 相当于每张 0.5K 图像 $0.045、每张 1K 图像 $0.067、每张 2K 图像 $0.101、每张 4K 图像 $0.151。 |
| Google 网页与图像搜索接地** | 不可用*** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次基于文本与图像的接地请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 图像输出按每 1,000,000 tokens $60 计费。0.5K（512px）的输出图像会消耗 747 tokens，相当于每张图像 $0.045。1K（1024x1024px）的输出图像会消耗 1120 tokens，相当于每张图像 $0.067。2K（2048x2048px）的输出图像会消耗 1680 tokens，相当于每张图像 $0.101。4K（4096x4096px）的输出图像会消耗 2520 tokens，相当于每张图像 $0.151。

** 客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。Google 搜索接地所提供的检索上下文（文本或图像）不计为输入 token。

*** 可在 Google AI Studio 中测试。
