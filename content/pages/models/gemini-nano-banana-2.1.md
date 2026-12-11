---
title: Gemini Nano Banana 2.1
description: 高效的图像生成与对话式编辑模型，在视觉质量、文本渲染和多图融合方面显著升级。
updated: 2026-12-11
---

**Gemini Nano Banana 2.1**（`gemini-nano-banana-2.1`）是一款高效的图像生成与对话式编辑模型。作为 Nano Banana 2（[Gemini 3.1 Flash Image](/docs/models/gemini-3.1-flash-image)）的更新版本，它在保持 Flash 级速度与成本效率的同时，在视觉质量、提示词遵循度、多轮角色一致性和文本渲染方面实现了显著提升。它是 [Gemini 3 Pro Image](/docs/models/gemini-3-pro-image)（Nano Banana Pro）更高效的对应版本。对于需要原生 alpha 透明度、图层分解或对象分割的新项目，请使用 [Gemini Nano Banana 3](/docs/models/gemini-nano-banana-3)（`gemini-nano-banana-3`）。

**主要更新：**

*   在 `1K`、`2K` 和 `4K` 输出分辨率（默认 `1K`）下提升视觉质量与真实感
*   修复了宽幅和全景宽高比（`1:4`、`4:1`、`1:8`、`8:1`）在 `2K` 和 `4K` 分辨率下的平铺伪影
*   增强文本渲染和信息图布局准确性
*   多图融合，最多支持 14 张参考图像（最多 4 个角色的角色一致性和最多 10 个物体的保真度）
*   使用 Google 网页与图像搜索进行接地
*   可配置的思考级别（`minimal`、默认 `medium` 和 `high`）

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-nano-banana-2.1)


:::note
使用你的编码智能体迁移到 Gemini Nano Banana 2.1：

```prompt
Migrate this project's image generation code to gemini-nano-banana-2.1 using https://aistudio.google.com/docs/models/gemini-nano-banana-2.1 and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


## 文档

访问[图像生成](/docs/image-generation)页面，了解功能与能力的完整说明。

## gemini-nano-banana-2.1


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-nano-banana-2.1` |
| 支持的数据类型 | **输入** 文本、图像、视频和 PDF **输出** 图像和文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 32,768 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 消费选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**Priority 推理**](/docs/priority-inference) 不支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-nano-banana-2.1` |
| 最新更新 | 2026 年 10 月 |
| 价格 | 见下方[价格](/docs/models/gemini-nano-banana-2.1#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $1.50（文本/图像/视频） |
| 输出价格 | 不可用 | $7.50（文本与思考）$30.00（图像）相当于每张 1K 图像 $0.0336、每张 2K 图像 $0.0504、每张 4K 图像 $0.113*。 |
| 使用 Google 网页与图像搜索接地** | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后基于文本与图像的接地每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.75（文本/图像/视频） |
| 输出价格 | 不可用 | $3.75（文本与思考）$15.00（图像）相当于每张 1K 图像 $0.0168、每张 2K 图像 $0.0252、每张 4K 图像 $0.0567*。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 图像输出按每 1,000,000 token $30（Standard）和每 1,000,000 token $15（Batch）计价。1K（1024x1024px）的输出图像消耗 1120 token，相当于每张图像 $0.0336。2K（2048x2048px）的输出图像消耗 1680 token，相当于每张图像 $0.0504。4K（4096x4096px）的输出图像消耗 3780 token，相当于每张图像 $0.113。

** 客户提交给 Gemini 的请求可能会产生一个或多个 Google 搜索查询。你将按实际执行的每次搜索查询付费。由 Google 搜索接地提供的检索上下文（文本或图像）不计为输入 token。
