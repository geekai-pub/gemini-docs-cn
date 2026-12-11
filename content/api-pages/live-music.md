---
title: Live Music API 概览
description: Live Music API 概览：弃用提示、方法索引与音频块、生成配置等数据模型字段的中文说明。
updated: 2026-12-11
---

:::warning
Live Music API（`BidiGenerateMusic` 端点）及其唯一模型 [`lyria-realtime-exp`](/docs/models/lyria-realtime-exp) 已被[弃用](/docs/deprecations#lyria-preview-models)，并将于 2026 年 12 月 15 日关停。自该日期起，Live Music API 会话将因 WebSocket 关闭错误而失败。该 API 不会自动重定向请求。

请在 2026 年 12 月 15 日之前移除或禁用 Live Music API 以及 Google GenAI SDK 的 `live.music.connect` 调用。目前没有可直接替换的实时流式方案。

对于非实时的音乐生成，请使用 [`lyria-3.5`](/docs/models/lyria-3.5) 或 [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) 模型。请参阅[使用 Lyria 3.5 生成音乐](/docs/music-generation)。
:::


**Lyria RealTime** 音乐生成使用基于 [WebSockets](https://en.wikipedia.org/wiki/WebSocket) 的持久化、双向、低延迟流式连接。本节将介绍 WebSockets API 的更多细节。

## 方法


| 方法 | 端点 |
| --- | --- |
| [启动 Live Music 会话](/api-reference/live-music/bidi-generate-music) | `WSS``/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateMusic` 打开一个 WebSocket 会话，根据你的 prompt 和播放控制实时流式生成音乐。 |


## 数据模型

### AudioChunk

音频块的表示。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `content` | `Union type` | 否 | 联合字段 `content` 只能是以下各项之一： |
| `content.data` | `string` | 否 | 音频块的原始字节。 |
| `mimeType` | `string` | 否 | 音频块内容的 MIME 类型，例如 "audio/wav"。 |
| `sourceMetadata` | [`SourceMetadata`](/api-reference/live-music#SourceMetadata) | 否 | 仅输出。用于生成该音频块的 prompt 与配置。 |


### BidiGenerateMusicClientContent

用于开始或引导音乐生成的用户输入。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `weightedPrompts` | [`WeightedPrompt`](/api-reference/live-music#WeightedPrompt) `array` | 是 | 作为模型输入的加权 prompt。 |


### BidiGenerateMusicClientMessage

客户端在 BidiGenerateMusic 调用中发送的消息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `messageType` | `Union type` | 否 | 联合字段 `messageType` 只能是以下各项之一： |
| `messageType.setup` | [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) | 否 | 可选。在第一条也是唯一一条客户端消息中发送的会话配置。 |
| `messageType.clientContent` | [`BidiGenerateMusicClientContent`](/api-reference/live-music#BidiGenerateMusicClientContent) | 否 | 可选。作为音乐生成输入的加权 prompt 与音乐生成配置。 |
| `messageType.musicGenerationConfig` | [`BidiGenerateMusicGenerationConfig`](/api-reference/live-music#BidiGenerateMusicGenerationConfig) | 否 | 可选。音乐生成的配置。 |
| `messageType.playbackControl` | [`BidiGenerateMusicPlaybackControl`](/api-reference/live-music#BidiGenerateMusicPlaybackControl) | 否 | 可选。音乐生成的播放控制信号。可选值： `PLAYBACK_CONTROL_UNSPECIFIED`：该值未使用。 `PLAY`：开始生成音乐。 `PAUSE`：暂停音乐生成。使用 PLAY 可从当前位置继续。 `STOP`：停止音乐生成并重置上下文（保留 prompt）。使用 PLAY 可重新开始音乐生成。 `RESET_CONTEXT`：重置上下文（保留 prompt），但不停止音乐生成。 |


### BidiGenerateMusicFilteredPrompt

被过滤的 prompt 及原因。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `prompt` | `Union type` | 否 | 被过滤的 prompt。联合字段 `prompt` 只能是以下各项之一： |
| `prompt.text` | `string` | 否 | 可选。文本 prompt。 |
| `filteredReason` | `string` | 否 | 仅输出。该 prompt 被过滤的原因。 |


### BidiGenerateMusicGenerationConfig

音乐生成的配置。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `temperature` | `number` | 否 | 可选。控制音频生成的变化幅度。值越高，变化越大。范围为 [0.0, 3.0]。默认值为 1.1。 |
| `topK` | `integer` | 否 | 可选。控制模型如何选择输出的 token。从概率最高的 topK 个 token 中采样。范围为 [1, 1000]。默认值为 40。 |
| `seed` | `integer` | 否 | 可选。音频生成的随机种子。如果未设置，请求会使用随机生成的种子。 |
| `guidance` | `number` | 否 | 可选。控制模型遵循 prompt 的紧密程度。guidance 越高，遵循得越紧密，但会让过渡更突兀。范围为 [0.0, 6.0]。默认值为 4.0。 |
| `bpm` | `integer` | 否 | 可选。每分钟节拍数（BPM）。范围为 [60, 200]。 |
| `density` | `number` | 否 | 可选。声音的密度。范围为 [0.0, 1.0]。 |
| `brightness` | `number` | 否 | 可选。值越高，音频越明亮。范围为 [0.0, 1.0]。 |
| `scale` | `string enum` | 否 | 可选。生成音乐的音阶。可选值： `SCALE_UNSPECIFIED`：默认值。该值未使用。 `C_MAJOR_A_MINOR`：C 大调或 A 小调 `D_FLAT_MAJOR_B_FLAT_MINOR`：降 D 大调或降 B 小调 `D_MAJOR_B_MINOR`：D 大调或 B 小调 `E_FLAT_MAJOR_C_MINOR`：降 E 大调或 C 小调 `E_MAJOR_D_FLAT_MINOR`：E 大调或降 D 小调 `F_MAJOR_D_MINOR`：F 大调或 D 小调 `G_FLAT_MAJOR_E_FLAT_MINOR`：降 G 大调或降 E 小调 `G_MAJOR_E_MINOR`：G 大调或 E 小调 `A_FLAT_MAJOR_F_MINOR`：降 A 大调或 F 小调 `A_MAJOR_G_FLAT_MINOR`：A 大调或降 G 小调 `B_FLAT_MAJOR_G_MINOR`：降 B 大调或 G 小调 `B_MAJOR_A_FLAT_MINOR`：B 大调或降 A 小调 |
| `muteBass` | `boolean` | 否 | 可选。音频输出中不应包含贝斯。 |
| `muteDrums` | `boolean` | 否 | 可选。音频输出中不应包含鼓。 |
| `onlyBassAndDrums` | `boolean` | 否 | 可选。音频输出中应只包含贝斯和鼓。 |
| `musicGenerationMode` | `string enum` | 否 | 可选。音乐生成模式。默认值为 QUALITY。可选值： `MUSIC_GENERATION_MODE_UNSPECIFIED`：该值未使用。 `QUALITY`：该模式将文本 prompt 引导到潜在空间中音乐质量更高的区域。 `DIVERSITY`：该模式将文本 prompt 引导到潜在空间中音乐多样性更大的区域。 `VOCALIZATION`：该模式将文本 prompt 引导到潜在空间中更可能生成带人声音乐的区域。 |


### BidiGenerateMusicPlaybackControl

**可选值：**

- `PLAYBACK_CONTROL_UNSPECIFIED`：该值未使用。
- `PLAY`：开始生成音乐。
- `PAUSE`：暂停音乐生成。使用 PLAY 可从当前位置继续。
- `STOP`：停止音乐生成并重置上下文（保留 prompt）。使用 PLAY 可重新开始音乐生成。
- `RESET_CONTEXT`：重置上下文（保留 prompt），但不停止音乐生成。

### BidiGenerateMusicServerContent

模型响应客户端消息而生成的增量服务器更新。

内容会尽可能快地生成，而非实时生成。客户端可以选择先缓冲，再实时播放。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `audioChunks` | [`AudioChunk`](/api-reference/live-music#AudioChunk) `array` | 否 | 仅输出。模型已生成的音频块。 |


### BidiGenerateMusicServerMessage

BidiGenerateMusic 调用的响应消息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `messageType` | `Union type` | 否 | 消息的类型。联合字段 `messageType` 只能是以下各项之一： |
| `messageType.setupComplete` | [`BidiGenerateMusicSetupComplete`](/api-reference/live-music#BidiGenerateMusicSetupComplete) | 否 | 仅输出。当设置完成时，响应客户端的 [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) 消息而发送。 |
| `messageType.serverContent` | [`BidiGenerateMusicServerContent`](/api-reference/live-music#BidiGenerateMusicServerContent) | 否 | 仅输出。模型响应客户端消息而生成的内容。 |
| `messageType.filteredPrompt` | [`BidiGenerateMusicFilteredPrompt`](/api-reference/live-music#BidiGenerateMusicFilteredPrompt) | 否 | 仅输出。被过滤的 prompt 及原因。 |
| `messageType.warning` | `string` | 否 | 仅输出。来自服务器的警告消息。警告不会终止该流。 |


### BidiGenerateMusicSetup

在第一条（且仅在第一条）[`BidiGenerateMusicClientMessage`](/api-reference/live-music#BidiGenerateMusicClientMessage) 中发送的消息。

客户端应等待收到 [`BidiGenerateMusicSetupComplete`](/api-reference/live-music#BidiGenerateMusicSetupComplete) 消息后，再发送其他消息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型的资源名。它充当要使用的模型的 ID。格式：`models/{model}` |


### BidiGenerateMusicSetupComplete

响应客户端的 [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) 消息而发送。

### SourceMetadata

关于用于生成该音频块的输入来源的元数据。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `clientContent` | [`BidiGenerateMusicClientContent`](/api-reference/live-music#BidiGenerateMusicClientContent) | 否 | 用于生成该音频块的加权 prompt。 |
| `musicGenerationConfig` | [`BidiGenerateMusicGenerationConfig`](/api-reference/live-music#BidiGenerateMusicGenerationConfig) | 否 | 用于生成该音频块的音乐生成配置。 |


### WeightedPrompt

作为模型输入的加权 prompt。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `prompt` | `Union type` | 否 | 联合字段 `prompt` 只能是以下各项之一： |
| `prompt.text` | `string` | 否 | 文本 prompt。 |
| `weight` | `number` | 是 | 该 prompt 的权重。权重用于控制该 prompt 的相对重要程度。权重越高越重要。该 BidiGenerateMusicClientContent 中所有 weighted_prompts 的权重不能全为 0。该 BidiGenerateMusicClientContent 消息中所有 weighted_prompts 的权重都会被归一化。 |


## 关于类型的更多信息

有关该 API 所用类型的更多信息，请参阅 [Python SDK](https://github.com/googleapis/python-genai/blob/main/google/genai/types.py)。
