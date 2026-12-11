---
title: 弃用
description: Gemini API 中稳定（GA）与预览版模型及托管智能体的弃用与关停时间表，以及推荐的替代模型。
updated: 2026-12-11
---

本页列出 [稳定（GA）](/docs/models#stable)和[预览版](/docs/models#preview)模型以及 Gemini API 中托管智能体的已知弃用时间表。所谓「**弃用（deprecation）**」，是指我们宣布不再为该模型提供支持，并将在不久之后将其「**关停（shut down）**」。一旦模型「**关停**」，它就会被完全停用，端点也不再可用。

弃用公告会发布在[发布说明](/docs/changelog)页面，所公布的最早关停日期则记录在本页。要为你的工作负载挑选升级目标，请参阅[选择模型](/docs/choosing-a-model#upgrade-paths)。已经关停的模型和智能体列在**已弃用模型**和**已弃用智能体**小节中。


:::note
注意：**表中列出的关停日期表示模型可能退役的*最早可能日期***。我们会提前通知用户确切的关停日期，以确保平稳过渡到替代模型。
:::


## Gemini 4 模型


:::warning
`gemini-4-argon` 已弃用。自 2026 年 12 月 15 日起，它将不再
能在 Google AI Studio 中选择。发往 `gemini-4-argon` 的 API 请求
将按
[Gemini 4 Carbon 价格](/docs/pricing#gemini-4-carbon)自动路由到 [`gemini-4-carbon`](/docs/models/gemini-4-carbon)。请将模型字符串
更新为 `gemini-4-carbon`，或使用 [`gemini-4-neon`](/docs/models/gemini-4-neon) 以获得
更快的响应。请在 2026 年 12 月 15 日之前查阅
[Gemini 4 Carbon 迁移指南](/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon)
或
[Gemini 4 Neon 迁移指南](/docs/whats-new-gemini-4-neon#migrate-from-gemini-4)。
:::


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-4-live` | 2026 年 12 月 2 日 | 未公布关停日期 |  |
| `gemini-4-live-translate` | 2026 年 12 月 2 日 | 未公布关停日期 |  |
| `gemini-4-neon` | 2026 年 11 月 18 日 | 未公布关停日期 |  |
| `gemini-4-hydrogen` | 2026 年 11 月 12 日 | 未公布关停日期 |  |
| `gemini-4-carbon` | 2026 年 11 月 10 日 | 未公布关停日期 |  |
| `gemini-4-argon` | 2026 年 10 月 13 日 | 2026 年 12 月 15 日 | `gemini-4-carbon`（`gemini-4-argon` 已弃用。自 2026 年 12 月 15 日起，API 请求将自动路由到 `gemini-4-carbon`。如需更快的响应，可考虑 `gemini-4-neon`。） |


## Gemini 3 模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-3.8-flash-tts` | 2026 年 9 月 22 日 | 未公布关停日期 |  |
| `gemini-3.8-flash-lite-tts` | 2026 年 9 月 22 日 | 未公布关停日期 |  |
| `gemini-3.8-live` | 2026 年 9 月 15 日 | 未公布关停日期 | `gemini-4-live` |
| `gemini-3.8-live-extended-thinking` | 2026 年 9 月 15 日 | 未公布关停日期 | `gemini-4-live` |
| `gemini-3.8-flash` | 2026 年 9 月 2 日 | 未公布关停日期 |  |
| `gemini-3.7-flash` | 2026 年 8 月 13 日 | 不适用 | `gemini-3.8-flash`（`gemini-3.7-flash` 已不再在 Google AI Studio 中提供；该端点并未关停，并会自动把 API 请求路由到 `gemini-3.8-flash`） |
| `gemini-3.6-flash` | 2026 年 7 月 21 日 | 未公布关停日期 |  |
| `gemini-3.5-flash-lite` | 2026 年 7 月 21 日 | 未公布关停日期 |  |
| `gemini-3.5-flash` | 2026 年 5 月 19 日 | 不适用 | `gemini-3.6-flash`（`gemini-3.5-flash` 已不再在 Google AI Studio 中提供；该端点并未关停，并会自动把 API 请求路由到 `gemini-3.6-flash`） |
| `gemini-3.1-flash-lite` | 2026 年 5 月 7 日 | 2027 年 5 月 7 日 | `gemini-3.5-flash-lite` |


### 预览版模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-3.1-flash-tts-preview` | 2026 年 2 月 26 日 | 2026 年 12 月 18 日 | `gemini-3.8-flash-tts` 或 `gemini-3.8-flash-lite-tts` |
| `gemini-3.1-pro-preview` | 2026 年 2 月 19 日 | 未公布关停日期 |  |
| `gemini-3-flash-preview` | 2025 年 12 月 17 日 | 未公布关停日期 | `gemini-3.6-flash` |


### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-3-pro-preview` | 2025 年 11 月 18 日 | 2026 年 3 月 9 日 | `gemini-3.1-pro-preview` |
| `gemini-3.1-flash-lite-preview` | 2026 年 3 月 3 日 | 2026 年 5 月 25 日 | `gemini-3.1-flash-lite` |


## Gemini 2.5 Pro 模型


:::warning
`gemini-2.5-pro` 已弃用，且不再能在 Google AI
Studio 中选择。发往 `gemini-2.5-pro` 的 API 请求会自动路由到替代模型
[`gemini-3.8-flash`](/docs/models/gemini-3.8-flash)，并按
[Gemini 3.8 Flash 价格](/docs/pricing#gemini-3.8-flash)计费。请将模型
字符串更新为 `gemini-3.8-flash`，并查阅
[Gemini 3.8 Flash 迁移指南](/docs/whats-new-gemini-3.8#migrate-to-gemini-3-8-flash)中的破坏性 API 变更。
:::


### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-2.5-pro` | 2025 年 6 月 17 日 | 2026 年 12 月 1 日 | `gemini-3.8-flash`（`gemini-2.5-pro` 已弃用，且不再在 Google AI Studio 中提供。自 2026 年 12 月 1 日起，该端点会自动把 API 请求路由到 `gemini-3.8-flash`。） |
| `gemini-2.5-computer-use-preview-10-2025` | 2025 年 10 月 7 日 | 2026 年 7 月 28 日 | `gemini-3.8-flash` |
| `gemini-2.5-pro-preview-03-25` | 2025 年 3 月 3 日 | 2025 年 12 月 2 日 | `gemini-3.8-flash` |
| `gemini-2.5-pro-preview-05-06` | 2025 年 5 月 6 日 | 2025 年 12 月 2 日 | `gemini-3.8-flash` |
| `gemini-2.5-pro-preview-06-05` | 2025 年 6 月 5 日 | 2025 年 12 月 2 日 | `gemini-3.8-flash` |


## Gemini 2.5 Flash 模型


:::warning
`gemini-2.5-flash` 已弃用，且不再能在 Google AI Studio
中选择。发往 `gemini-2.5-flash` 的 API 请求会自动路由到
替代模型 [`gemini-3.5-flash-lite`](/docs/models/gemini-3.5-flash-lite)，
并按 [Gemini 3.5 Flash-Lite 价格](/docs/pricing#gemini-3.5-flash-lite)计费。请将
模型字符串更新为 `gemini-3.5-flash-lite`，并查阅
[Gemini 3.5 Flash-Lite 迁移指南](/docs/whats-new-gemini-3.6#migrate-to-gemini-3-5-flash-lite)中的破坏性 API 变更。
访问 `gemini-2.5-flash-lite` 需要有 Gemini 2.5 模型的使用记录。
`gemini-2.5-flash-lite` 并未弃用，在另行通知前仍可通过 API
使用。
:::


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-2.5-flash-lite` | 2025 年 7 月 22 日 | 未公布关停日期 |  |


### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-2.5-flash` | 2025 年 6 月 17 日 | 2026 年 12 月 1 日 | `gemini-3.5-flash-lite`（`gemini-2.5-flash` 已弃用，且不再在 Google AI Studio 中提供。自 2026 年 12 月 1 日起，该端点会自动把 API 请求路由到 `gemini-3.5-flash-lite`。） |
| `gemini-2.5-flash-lite-preview-09-2025` | 2025 年 9 月 25 日 | 2026 年 3 月 31 日 | `gemini-3.1-flash-lite` |
| `gemini-2.5-flash-preview-05-20` | 2025 年 5 月 20 日 | 2025 年 11 月 18 日 | `gemini-3.6-flash` |
| `gemini-2.5-flash-preview-09-2025` | 2025 年 9 月 25 日 | 2026 年 2 月 17 日 | `gemini-3.5-flash-lite` |


## Gemini 2.0 模型

### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-2.0-flash` | 2025 年 2 月 5 日 | 2026 年 6 月 1 日 | `gemini-3.6-flash` |
| `gemini-2.0-flash-001` | 2025 年 2 月 5 日 | 2026 年 6 月 1 日 | `gemini-3.6-flash` |
| `gemini-2.0-flash-lite` | 2025 年 2 月 25 日 | 2026 年 6 月 1 日 | `gemini-3.1-flash-lite` |
| `gemini-2.0-flash-lite-001` | 2025 年 2 月 25 日 | 2026 年 6 月 1 日 | `gemini-3.1-flash-lite` |
| `gemini-2.0-flash-lite-preview` | 2025 年 2 月 5 日 | 2025 年 12 月 9 日 | `gemini-3.1-flash-lite` |
| `gemini-2.0-flash-lite-preview-02-05` | 2025 年 2 月 5 日 | 2025 年 12 月 9 日 | `gemini-3.1-flash-lite` |


## Live API 模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-transcribe-live-1` | 2026 年 12 月 10 日 | 未公布关停日期 |  |
| `gemini-4-live` | 2026 年 12 月 2 日 | 未公布关停日期 |  |
| `gemini-4-live-translate` | 2026 年 12 月 2 日 | 未公布关停日期 |  |
| `gemini-3.8-live` | 2026 年 9 月 15 日 | 未公布关停日期 | `gemini-4-live` |
| `gemini-3.8-live-extended-thinking` | 2026 年 9 月 15 日 | 未公布关停日期 | `gemini-4-live` |
| `gemini-3.5-transcribe-live` | 2026 年 8 月 | 未公布关停日期 | `gemini-transcribe-live-1` |


### 预览版模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-3.5-live-translate-preview` | 2026 年 6 月 | 未公布关停日期 | `gemini-4-live-translate` |
| `gemini-3.1-flash-live-preview` | 2026 年 3 月 11 日 | 未公布关停日期 | `gemini-4-live` |
| `gemini-2.5-flash-native-audio-preview-12-2025` | 2025 年 12 月 12 日 | 2027 年 3 月 31 日 | `gemini-4-live` |


### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-live-2.5-flash-preview` | 2025 年 6 月 17 日 | 2025 年 12 月 9 日 | `gemini-4-live` |
| `gemini-2.0-flash-live-001` | 2025 年 4 月 9 日 | 2025 年 12 月 9 日 | `gemini-4-live` |


## 音频模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-transcribe-1` | 2026 年 12 月 10 日 | 未公布关停日期 |  |
| `gemini-3.5-transcribe` | 2026 年 8 月 | 未公布关停日期 | `gemini-transcribe-1` |


### 预览版模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-2.5-flash-preview-tts` | 2025 年 5 月 20 日 | 2026 年 12 月 18 日 | `gemini-3.8-flash-tts` 或 `gemini-3.8-flash-lite-tts` |
| `gemini-2.5-pro-preview-tts` | 2025 年 5 月 20 日 | 2026 年 12 月 18 日 | `gemini-3.8-flash-tts` 或 `gemini-3.8-flash-lite-tts` |


## 嵌入模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-embedding-2` | 2026 年 4 月 22 日 | 未公布关停日期 |  |
| `gemini-embedding-001` | 2025 年 7 月 14 日 | 2028 年 5 月 14 日 | `gemini-embedding-2` |


### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-embedding-2-preview` | 2026 年 3 月 10 日 | 2026 年 11 月 6 日 | `gemini-embedding-2`（自 2026 年 11 月 6 日起，发往 `gemini-embedding-2-preview` 的 API 请求会路由到 `gemini-embedding-2`） |
| `text-embedding-004` | 2024 年 4 月 9 日 | 2026 年 1 月 14 日 | `gemini-embedding-2` |
| `embedding-001` | 2024 年 4 月 9 日 | 2025 年 10 月 30 日 | `gemini-embedding-2` |
| `embedding-gecko-001` |  | 2025 年 10 月 30 日 | `gemini-embedding-2` |
| `gemini-embedding-exp` |  | 2025 年 10 月 30 日 | `gemini-embedding-2` |
| `gemini-embedding-exp-03-07` |  | 2025 年 10 月 30 日 | `gemini-embedding-2` |


## Nano Banana 模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-nano-banana-3` | 2026 年 12 月 8 日 | 未公布关停日期 |  |
| `gemini-nano-banana-2.1` | 2026 年 10 月 6 日 | 未公布关停日期 |  |
| `gemini-3.1-flash-lite-image` | 2026 年 6 月 30 日 | 未公布关停日期 |  |
| `gemini-3.1-flash-image` | 2026 年 5 月 28 日 | 未公布关停日期 | `gemini-nano-banana-3` |
| `gemini-3-pro-image` | 2026 年 5 月 28 日 | 未公布关停日期 |  |
| `gemini-2.5-flash-image` | 2025 年 10 月 2 日 | 2027 年 3 月 15 日 | `gemini-3.1-flash-lite-image` |


### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-3.1-flash-image-preview` | 2026 年 2 月 26 日 | 2026 年 6 月 25 日 | `gemini-nano-banana-3` |
| `gemini-3-pro-image-preview` | 2025 年 11 月 20 日 | 2026 年 6 月 25 日 | `gemini-3-pro-image` |
| `gemini-2.5-flash-image-preview` | 2025 年 5 月 7 日 | 2026 年 1 月 15 日 | `gemini-nano-banana-3` |
| `gemini-2.0-flash-preview-image-generation` | 2025 年 5 月 7 日 | 2025 年 11 月 14 日 | `gemini-nano-banana-3` |


## Imagen 模型

### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `imagen-4.0-generate-001` | 2025 年 6 月 24 日 | 2026 年 8 月 17 日 | `gemini-nano-banana-3` |
| `imagen-4.0-ultra-generate-001` | 2025 年 6 月 24 日 | 2026 年 8 月 17 日 | `gemini-nano-banana-3` |
| `imagen-4.0-fast-generate-001` | 2025 年 6 月 24 日 | 2026 年 8 月 17 日 | `gemini-nano-banana-3` |
| `imagen-4.0-generate-preview-06-06` | 2025 年 6 月 24 日 | 2026 年 2 月 17 日 | `gemini-nano-banana-3` |
| `imagen-4.0-ultra-generate-preview-06-06` | 2025 年 6 月 24 日 | 2026 年 2 月 17 日 | `gemini-nano-banana-3` |
| `imagen-3.0-generate-002` | 2025 年 2 月 6 日 | 2025 年 11 月 10 日 | `gemini-nano-banana-3` |


## Veo 模型

### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `veo-3.1-lite-generate-preview` | 2026 年 3 月 31 日 | 2026 年 10 月 22 日 | `gemini-omni-1.2-flash` |
| `veo-3.1-generate-preview` | 2025 年 10 月 15 日 | 2026 年 10 月 22 日 | `gemini-omni-1.2-flash` |
| `veo-3.1-fast-generate-preview` | 2025 年 10 月 15 日 | 2026 年 10 月 22 日 | `gemini-omni-1.2-flash` |
| `veo-3.0-generate-001` | 2025 年 9 月 9 日 | 2026 年 6 月 30 日 | `gemini-omni-1.2-flash`，或 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) 上的 GA 模型 |
| `veo-3.0-fast-generate-001` | 2025 年 9 月 9 日 | 2026 年 6 月 30 日 | `gemini-omni-1.2-flash`，或 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) 上的 GA 模型 |
| `veo-2.0-generate-001` | 2025 年 4 月 9 日 | 2026 年 6 月 30 日 | `gemini-omni-1.2-flash`，或 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) 上的 GA 模型 |
| `veo-3.0-generate-preview` | 2025 年 7 月 31 日 | 2025 年 11 月 12 日 | `gemini-omni-1.2-flash` |
| `veo-3.0-fast-generate-preview` | 2025 年 7 月 31 日 | 2025 年 11 月 12 日 | `gemini-omni-1.2-flash` |


## Gemini Omni Flash 模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-omni-1.2-flash` | 2026 年 11 月 5 日 | 未公布关停日期 |  |


### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-omni-1.1-flash` | 2026 年 8 月 27 日 | 2026 年 12 月 10 日 | `gemini-omni-1.2-flash`（`gemini-omni-1.1-flash` 已不再在 Google AI Studio 中提供。自 2026 年 12 月 10 日起，发往 `gemini-omni-1.1-flash` 的 API 请求会路由到 `gemini-omni-1.2-flash`。） |
| `gemini-omni-flash-preview` | 2026 年 6 月 30 日 | 2026 年 10 月 22 日 | `gemini-omni-1.2-flash` |


## Genie 模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| [`genie-4`](/docs/models/genie-4) | 2026 年 11 月 19 日 | 未公布关停日期 |  |


## Lyria 模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `lyria-3.5` | 2026 年 9 月 3 日 | 未公布关停日期 |  |


### 预览版模型


:::warning
`lyria-realtime-exp` 已弃用，并将于 2026 年 12 月 15 日关停。
自该日期起，它将不再在 Gemini API 或
Google AI Studio 中提供。API 请求不会自动重路由。Live Music 会话
将因 WebSocket 关闭错误而失败，发往 `lyria-realtime-exp` 的 REST 调用
将返回 HTTP `4xx` 错误。

`lyria-realtime-exp` 是
[Live Music API](/api-reference/live-music)（`BidiGenerateMusic` 端点）上唯一的模型。
实时流式音乐生成以及 Google GenAI SDK 的
`live.music.connect` 方法将于同一日期退役。

请在 2026 年 12 月
15 日之前移除或停用 Live Music API 以及 `live.music.connect` 调用。对于非实时的音乐生成，请使用
[`lyria-3.5`](/docs/models/lyria-3.5) 或
[`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) 模型。参见
[使用 Lyria 3.5 生成音乐](/docs/music-generation)。
:::


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `lyria-3-clip-preview` | 2026 年 3 月 25 日 | 未公布关停日期 |  |
| `lyria-3-pro-preview` | 2026 年 3 月 25 日 | 未公布关停日期 | `lyria-3.5` |
| `lyria-realtime-exp` | 2025 年 5 月 20 日 | 2026 年 12 月 15 日 | 无（`lyria-realtime-exp` 与 Live Music API 的 `BidiGenerateMusic` 端点将于 2026 年 12 月 15 日关停，不会自动重路由。对于非实时音乐生成，参见 [`lyria-3.5`](/docs/models/lyria-3.5) 和 [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview)。） |


## 机器人模型

### 预览版模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-robotics-er-2-preview` | 2026 年 7 月 30 日 | 未公布关停日期 |  |
| `gemini-robotics-er-2-streaming-preview` | 2026 年 7 月 30 日 | 未公布关停日期 |  |


### 已弃用模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `gemini-robotics-er-1.6-preview` | 2026 年 4 月 14 日 | 2026 年 8 月 31 日 | `gemini-robotics-er-2-preview` |
| `gemini-robotics-er-1.5-preview` | 2025 年 9 月 25 日 | 2026 年 4 月 30 日 | `gemini-robotics-er-2-preview` |


## Gemini Decision 模型


| 模型 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| [`gemini-decision-1`](/docs/models/gemini-decision-1) | 2026 年 11 月 11 日 | 未公布关停日期 |  |


## 托管智能体

### 预览版智能体


| 智能体 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `antigravity-preview-09-2026` | 2026 年 9 月 17 日 | 未公布关停日期 |  |
| `deep-research-preview-04-2026` | 2026 年 4 月 21 日 | 未公布关停日期 |  |
| `deep-research-max-preview-04-2026` | 2026 年 4 月 21 日 | 未公布关停日期 |  |


### 已弃用智能体


| 智能体 | 发布日期 | 关停日期 | 推荐替代模型 |
| --- | --- | --- | --- |
| `deep-research-pro-preview-12-2025` | 2025 年 12 月 11 日 | 2026 年 10 月 23 日 | `deep-research-preview-04-2026` |
| `antigravity-preview-05-2026` | 2026 年 5 月 19 日 | 2026 年 10 月 5 日 | `antigravity-preview-09-2026` |
