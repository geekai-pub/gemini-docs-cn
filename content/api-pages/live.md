---
title: Live API 概览
description: Live API 概览：全部方法索引与数据模型字段的中文速查。
updated: 2026-12-11
---

本页汇总「Live API 概览」的方法索引与数据模型字段，内容按上游 API 定义整理；字段名与类型保持原样，未列出的嵌套结构请以上游定义为最终依据。

## 方法

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [建立 Live 会话](/api-reference/live/bidi-generate-content) | `WSS` | `/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent` |
| [创建临时令牌](/api-reference/generate-content/create-token) | `POST` | `/v1beta/auth_tokens` |

## 数据模型

### AudioTranscriptionConfig

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `languageCodes` | `string array` | 否 | — |
| `customVocabulary` | `string array` | 否 | — |
| `wordTimestamp` | `boolean` | 否 | — |
| `diarization` | `boolean` | 否 | — |
| `sourceText` | `string` | 否 | — |
| `mode` | `string enum` | 否 | — |

### AutomaticActivityDetection

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `disabled` | `boolean` | 否 | — |
| `startOfSpeechSensitivity` | `string enum` | 否 | — |
| `prefixPaddingMs` | `integer` | 否 | — |
| `endOfSpeechSensitivity` | `string enum` | 否 | — |
| `silenceDurationMs` | `integer` | 否 | — |

### BidiGenerateContentClientContent

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `turns` | `Content / array` | 否 | — |
| `turnComplete` | `boolean` | 否 | — |

### BidiGenerateContentRealtimeInput

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `mediaChunks` | `Blob / array` | 否 | — |
| `audio` | `Blob` | 否 | — |
| `audioStreamEnd` | `boolean` | 否 | — |
| `video` | `Blob` | 否 | — |
| `text` | `string` | 否 | 文本 |
| `activityStart` | `ActivityStart` | 否 | — |
| `activityEnd` | `ActivityEnd` | 否 | — |
| `mediaResolution` | `MediaResolution` | 否 | 媒体分辨率 |

### BidiGenerateContentServerContent

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `modelTurn` | `Content` | 否 | — |
| `generationComplete` | `boolean` | 否 | — |
| `turnComplete` | `boolean` | 否 | — |
| `interrupted` | `boolean` | 否 | — |
| `groundingMetadata` | `GroundingMetadata` | 否 | — |
| `inputTranscription` | `BidiGenerateContentTranscription` | 否 | — |
| `interimInputTranscription` | `BidiGenerateContentTranscription` | 否 | — |
| `outputTranscription` | `BidiGenerateContentTranscription` | 否 | — |
| `urlContextMetadata` | `UrlContextMetadata` | 否 | — |
| `waitingForInput` | `boolean` | 否 | — |
| `interactionStatus` | `string enum` | 否 | — |

### BidiGenerateContentServerMessage

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `messageType` | `Union type` | 否 | — |
| `usageMetadata` | `LiveUsageMetadata` | 否 | 用量元数据 |
| `voiceActivity` | `VoiceActivity` | 否 | — |

### BidiGenerateContentSetup

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |
| `generationConfig` | `GenerationConfig` | 否 | 生成配置 |
| `systemInstruction` | `Content` | 否 | 系统指令 |
| `tools` | `Tool / array` | 否 | 工具列表 |
| `realtimeInputConfig` | `RealtimeInputConfig` | 否 | — |
| `sessionResumption` | `SessionResumptionConfig` | 否 | — |
| `contextWindowCompression` | `ContextWindowCompressionConfig` | 否 | — |
| `inputAudioTranscription` | `AudioTranscriptionConfig` | 否 | — |
| `outputAudioTranscription` | `AudioTranscriptionConfig` | 否 | — |
| `proactivity` | `ProactivityConfig` | 否 | — |
| `historyConfig` | `HistoryConfig` | 否 | — |
| `labels` | `object` | 否 | 标签 |

### BidiGenerateContentToolCall

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionCalls` | `FunctionCall / array` | 否 | — |

### BidiGenerateContentToolCallCancellation

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `ids` | `string array` | 否 | — |

### BidiGenerateContentToolResponse

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionResponses` | `FunctionResponse / array` | 否 | — |

### BidiGenerateContentTranscription

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `text` | `string` | 否 | 文本 |
| `languageCode` | `string` | 否 | — |
| `startOffset` | `string` | 否 | — |
| `endOffset` | `string` | 否 | — |

### ContextWindowCompressionConfig

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `compressionMechanism` | `Union type` | 否 | — |
| `triggerTokens` | `string` | 否 | — |

### GoAway

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `timeLeft` | `string` | 否 | — |

### HistoryConfig

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `initialHistoryInClientContent` | `boolean` | 否 | — |

:::note
本页为便于阅读做了字段数量截取；未被截取的模型请参考上游参考页的完整定义。
:::

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
