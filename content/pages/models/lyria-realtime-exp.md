---
title: Lyria RealTime experimental
description: 已弃用的实时流式音乐生成实验性模型，将于 2026 年 12 月 15 日关停。
updated: 2026-12-11
---

:::warning
Lyria RealTime（`lyria-realtime-exp`）已[弃用](/docs/deprecations#lyria-preview-models)，并将于 2026 年 12 月 15 日关停。自该日期起，它将不再在 Gemini API 或 Google AI Studio 中提供。API 请求不会自动重新路由。Live Music 会话将因 WebSocket 关闭错误而失败，对 `lyria-realtime-exp` 的 REST 调用将返回 HTTP `4xx` 错误。

[Live Music API](/api-reference/live-music)（`BidiGenerateMusic` 端点）仅支持 `lyria-realtime-exp` 模型。实时流式音乐生成将终止，Google GenAI SDK 的 `live.music.connect` 方法也将在同一天起不再可用。

请在 2026 年 12 月 15 日之前移除或停用对 `lyria-realtime-exp` 的调用。如需非实时音乐生成，请使用 [`lyria-3.5`](/docs/models/lyria-3.5)或 [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview)模型。请参阅[使用 Lyria 3.5 生成音乐](/docs/music-generation)。
:::


Lyria RealTime（`lyria-realtime-exp`）是一个已弃用的实验性模型，用于实时流式音乐生成。该模型将于 2026 年 12 月 15 日关停。它通过 WebSocket 以加权提示词操纵的方式流式输出 48 kHz 立体声 PCM 音频。它默认生成器乐音频，并支持可选的 `VOCALIZATION` 生成模式。

## 文档

在 2026 年 12 月 15 日关停之前，[使用 Lyria RealTime 进行实时音乐生成](/docs/realtime-music-generation)指南仍可供参考。如需使用 [`lyria-3.5`](/docs/models/lyria-3.5)和 [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview)模型的非实时音乐生成替代方案，请参阅[使用 Lyria 3.5 生成音乐](/docs/music-generation)。

## lyria-realtime-exp


| 属性 | 说明 |
| --- | --- |
| 模型代码 | **Gemini API** `lyria-realtime-exp` |
| 支持的数据类型 | **输入** 文本（加权提示词） **输出** 音频（原始 16 位 PCM） |
| 流式限制 | **采样率** 48kHz（立体声） **控制延迟** 最长 2 秒 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。已弃用（实验性）：`lyria-realtime-exp`（于 2026 年 12 月 15 日关停，无自动重新路由） |
| 最新更新 | 2025 年 5 月 |
