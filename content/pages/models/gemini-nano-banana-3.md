---
title: Gemini Nano Banana 3
description: 支持原生 alpha 透明度、图层分解与对象分割的图像生成和编辑模型，最高可输出 8K。
updated: 2026-12-11
---

Gemini Nano Banana 3（`gemini-nano-banana-3`）是 Google 的图像生成与编辑模型，具备原生 alpha 透明度、图层分解和对象分割能力。该模型在 [Interactions API](/docs/interactions-overview)和 `generateContent` API 上支持 `1K`、`2K`、`4K` 和 `8K` 输出。

**主要更新：**

* 原生 alpha 透明度：可生成 RGBA PNG，并通过 Interactions API 中的 `response_format.background` 字段（`"auto"`、`"opaque"` 或 `"transparent"`）或 `generateContent` API 中的 `imageConfig.background` 字段执行保留 alpha 的编辑
* 图层分解：可在单次请求中将图像拆分为 3 到 6 个全画布栅格图层
* 对象分割：可将单对象、多对象和视觉标记抠图输出到透明背景上
* 可提示的密集视觉感知：输出像素对齐的 RGB 映射，包括密集实例分割、可操纵的单目度量深度以及相机空间中的 3D 表面法线
* 直接上采样：通过 Interactions API 中的 `generation_config.image_config.task: "upscale"` 或 `generateContent` API 中的 `imageConfig.task: "UPSCALE"`，在保持构图与宽高比的同时直接上采样到 `2K`、`4K` 或 `8K`
* 分层 SVG 生成：通过 Interactions API 中的 `generation_config.image_config.task: "svg_layering"` 或 `generateContent` API 中的 `imageConfig.task: "SVG_LAYERING"`，返回自包含、可编辑的 `image/svg+xml`（含实时 `<text>` 和 `<g>` 分组）以及扁平化的 PNG 预览
* 基于硬遮罩的编辑：使用二进制 PNG 遮罩和 `ImageMetadata`（Interactions API 中的 `reference_type: "base_image"` 和 `"mask"`，或 `generateContent` API 中的 `Part.image_metadata.reference_type: "BASE_IMAGE"` 和 `"MASK"`）保留未遮罩的像素
* `1K`（默认）、`2K`、`4K` 和 `8K` 输出分辨率
* 使用 Google 网页与图像搜索进行接地
* 可配置的思考级别（`minimal`、默认 `medium` 和 `high`）

[在 Google AI Studio 中试用](https://aistudio.google.com/prompts/new_chat?model=gemini-nano-banana-3)

## 文档

访问[图像生成](/docs/image-generation)页面，了解功能与能力的完整说明。

## gemini-nano-banana-3


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-nano-banana-3` |
| 支持的数据类型 | **输入** 文本、图像和视频 **输出** 图像和文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 消费选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**Priority 推理**](/docs/priority-inference) 不支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-nano-banana-3` |
| 最新更新 | 2026 年 12 月 |
| 价格 | 见[价格](/docs/models/gemini-nano-banana-3#pricing)章节。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $1.50（文本/图像/视频） |
| 输出价格 | 不可用 | $7.50（文本与思考）$30.00（图像）相当于每张 1K 图像 $0.0336、每张 2K 图像 $0.0504、每张 4K 图像 $0.113、每张 8K 图像 $0.3402。 |
| 使用 Google 网页与图像搜索接地** | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后基于文本与图像的接地每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.75（文本/图像/视频） |
| 输出价格 | 不可用 | $3.75（文本与思考）$15.00（图像）相当于每张 1K 图像 $0.0168、每张 2K 图像 $0.0252、每张 4K 图像 $0.0567、每张 8K 图像 $0.1701。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 图像输出按每 1,000,000 token $30（Standard）和每 1,000,000 token $15（Batch）计价。1K（1024x1024px）的输出图像消耗 1,120 token（Standard 每张 $0.0336，Batch 为 $0.0168）。2K（2048x2048px）的输出图像消耗 1,680 token（Standard 每张 $0.0504，Batch 为 $0.0252）。4K（4096x4096px）的输出图像消耗 3,780 token（Standard 每张 $0.113，Batch 为 $0.0567）。8K（8192x8192px）的输出图像消耗 11,340 token（Standard 每张 $0.3402，Batch 为 $0.1701）。分层 SVG 输出（`svg_layering` / `SVG_LAYERING`）采用标准文本（$7.50 / 1M Standard，$3.75 / 1M Batch）和图像（$30.00 / 1M Standard，$15.00 / 1M Batch）输出 token 费率，而不是单独的定价层级。

** 客户提交给 Gemini 的请求可能会产生一个或多个 Google 搜索查询。你将按实际执行的每次搜索查询付费。由 Google 搜索接地提供的检索上下文（文本或图像）不计为输入 token。
