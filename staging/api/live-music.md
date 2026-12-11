---
title: Live Music API 概览
description: 
updated: 2026-12-11
---

:::warning
The Live Music API (`BidiGenerateMusic` endpoint) and its only model,
[`lyria-realtime-exp`](/docs/models/lyria-realtime-exp), are
[deprecated](/docs/deprecations#lyria-preview-models) and will shut down on
December 15, 2026. Starting on that date, Live Music API sessions will fail with
WebSocket close errors. The API won't automatically reroute requests.

Remove or disable Live Music API and Google GenAI SDK `live.music.connect` calls
before December 15, 2026. There is no drop-in real-time streaming replacement.

For non-real-time music generation, use the
[`lyria-3.5`](/docs/models/lyria-3.5) or
[`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) models. See
[Generate music with Lyria 3.5](/docs/music-generation).
:::


Lyria RealTime music generation uses a persistent, bidirectional,
low-latency streaming connection using
[WebSockets](https://en.wikipedia.org/wiki/WebSocket). In this section,
you'll find additional details regarding the WebSockets API.

## Methods  


| Method | Endpoint |
| --- | --- |
| [Starting a Live Music session](/api-reference/live-music/bidi-generate-music) | `WSS``/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateMusic` Opens a WebSocket session that streams music generated in real time from your prompts and playback controls. |


## Data Models  

### AudioChunk  

Representation of an audio chunk.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `content` | `Union type` | 否 | Union field `content` can be only one of the following: |
| `content.data` | `string` | 否 | Raw bytes of the audio chunk. |
| `mimeType` | `string` | 否 | The MIME type of the content of the audio chunk, such as "audio/wav". |
| `sourceMetadata` | [`SourceMetadata`](/api-reference/live-music#SourceMetadata) | 否 | Output only. Prompts and config used for generating this audio chunk. |


### BidiGenerateMusicClientContent  

User input to start or steer the music.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `weightedPrompts` | [`WeightedPrompt`](/api-reference/live-music#WeightedPrompt) `array` | 是 | Weighted prompts as the model input. |


### BidiGenerateMusicClientMessage  

Messages sent by the client in the BidiGenerateMusic call.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `messageType` | `Union type` | 否 | Union field `messageType` can be only one of the following: |
| `messageType.setup` | [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) | 否 | Optional. Session configuration sent in the first and only first client message. |
| `messageType.clientContent` | [`BidiGenerateMusicClientContent`](/api-reference/live-music#BidiGenerateMusicClientContent) | 否 | Optional. Weighted prompts and music generation configs as the input of music generation. |
| `messageType.musicGenerationConfig` | [`BidiGenerateMusicGenerationConfig`](/api-reference/live-music#BidiGenerateMusicGenerationConfig) | 否 | Optional. Configuration for music generation. |
| `messageType.playbackControl` | [`BidiGenerateMusicPlaybackControl`](/api-reference/live-music#BidiGenerateMusicPlaybackControl) | 否 | Optional. Playback control signal for the music generation. 可选值： `PLAYBACK_CONTROL_UNSPECIFIED`: This value is unused. `PLAY`: Start generating the music. `PAUSE`: Hold the music generation. Use PLAY to resume from the current position. `STOP`: Stop the music generation and reset the context (prompts retained). Use PLAY to restart the music generation. `RESET_CONTEXT`: Reset the context (prompts retained) without stopping the music generation. |


### BidiGenerateMusicFilteredPrompt  

Filtered prompt with reason.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `prompt` | `Union type` | 否 | The prompt that was filtered. Union field `prompt` can be only one of the following: |
| `prompt.text` | `string` | 否 | Optional. Text prompt. |
| `filteredReason` | `string` | 否 | Output only. The reason why the prompt was filtered. |


### BidiGenerateMusicGenerationConfig  

Configuration for music generation.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `temperature` | `number` | 否 | Optional. Controls the variance in audio generation. Higher values produce higher variance. Range is [0.0, 3.0]. Default is 1.1. |
| `topK` | `integer` | 否 | Optional. Controls how the model selects tokens for output. Samples the topK tokens with the highest probabilities. Range is [1, 1000]. Default is 40. |
| `seed` | `integer` | 否 | Optional. Seeds audio generation. If not set, the request uses a randomly generated seed. |
| `guidance` | `number` | 否 | Optional. Controls how closely the model follows prompts. Higher guidance follows more closely, but will make transitions more abrupt. Range is [0.0, 6.0]. Default is 4.0. |
| `bpm` | `integer` | 否 | Optional. Beats per minute. Range is [60, 200]. |
| `density` | `number` | 否 | Optional. Density of sounds. Range is [0.0, 1.0]. |
| `brightness` | `number` | 否 | Optional. Higher value produces brighter audio. Range is [0.0, 1.0]. |
| `scale` | `string enum` | 否 | Optional. Scale of the generated music. 可选值： `SCALE_UNSPECIFIED`: Default value. This value is unused. `C_MAJOR_A_MINOR`: C major or A minor `D_FLAT_MAJOR_B_FLAT_MINOR`: D flat major or B flat minor `D_MAJOR_B_MINOR`: D major or B minor `E_FLAT_MAJOR_C_MINOR`: E flat major or C minor `E_MAJOR_D_FLAT_MINOR`: E major or D flat minor `F_MAJOR_D_MINOR`: F major or D minor `G_FLAT_MAJOR_E_FLAT_MINOR`: G flat major or E flat minor `G_MAJOR_E_MINOR`: G major or E minor `A_FLAT_MAJOR_F_MINOR`: A flat major or F minor `A_MAJOR_G_FLAT_MINOR`: A major or G flat minor `B_FLAT_MAJOR_G_MINOR`: B flat major or G minor `B_MAJOR_A_FLAT_MINOR`: B major or A flat minor |
| `muteBass` | `boolean` | 否 | Optional. The audio output should not contain bass. |
| `muteDrums` | `boolean` | 否 | Optional. The audio output should not contain drums. |
| `onlyBassAndDrums` | `boolean` | 否 | Optional. The audio output should only contain bass and drums. |
| `musicGenerationMode` | `string enum` | 否 | Optional. The mode of music generation. Default is QUALITY. 可选值： `MUSIC_GENERATION_MODE_UNSPECIFIED`: This value is unused. `QUALITY`: This mode steers text prompts to regions of latent space with higher quality music. `DIVERSITY`: This mode steers text prompts to regions of latent space with a larger diversity of music. `VOCALIZATION`: This mode steers text prompts to regions of latent space more likely to generate vocal music. |


### BidiGenerateMusicPlaybackControl  

**Possible values:**

- `PLAYBACK_CONTROL_UNSPECIFIED`: This value is unused.
- `PLAY`: Start generating the music.
- `PAUSE`: Hold the music generation. Use PLAY to resume from the current position.
- `STOP`: Stop the music generation and reset the context (prompts retained). Use PLAY to restart the music generation.
- `RESET_CONTEXT`: Reset the context (prompts retained) without stopping the music generation.

### BidiGenerateMusicServerContent  

Incremental server update generated by the model in response to client
messages.

Content is generated as quickly as possible, and not in real time. Clients
may choose to buffer and play it out in real time.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `audioChunks` | [`AudioChunk`](/api-reference/live-music#AudioChunk) `array` | 否 | Output only. Audio chunks that the model has generated. |


### BidiGenerateMusicServerMessage  

Response message for the BidiGenerateMusic call.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `messageType` | `Union type` | 否 | The type of the message. Union field `messageType` can be only one of the following: |
| `messageType.setupComplete` | [`BidiGenerateMusicSetupComplete`](/api-reference/live-music#BidiGenerateMusicSetupComplete) | 否 | Output only. Sent in response to a [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) message from the client when setup is complete. |
| `messageType.serverContent` | [`BidiGenerateMusicServerContent`](/api-reference/live-music#BidiGenerateMusicServerContent) | 否 | Output only. Content generated by the model in response to client messages. |
| `messageType.filteredPrompt` | [`BidiGenerateMusicFilteredPrompt`](/api-reference/live-music#BidiGenerateMusicFilteredPrompt) | 否 | Output only. Filtered prompt with reason. |
| `messageType.warning` | `string` | 否 | Output only. The warning message from the server. Warnings won't terminate the stream. |


### BidiGenerateMusicSetup  

Message to be sent in the first (and only in the first)
[`BidiGenerateMusicClientMessage`](/api-reference/live-music#BidiGenerateMusicClientMessage).

Clients should wait for a [`BidiGenerateMusicSetupComplete`](/api-reference/live-music#BidiGenerateMusicSetupComplete) message before
sending any additional messages.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | The model's resource name. This serves as an ID for the model to use. Format: `models/{model}` |


### BidiGenerateMusicSetupComplete  

Sent in response to a [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) message from the client.

### SourceMetadata  

Metadata about the input source used for generating this audio chunk.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `clientContent` | [`BidiGenerateMusicClientContent`](/api-reference/live-music#BidiGenerateMusicClientContent) | 否 | Weighted prompts for generating this audio chunk. |
| `musicGenerationConfig` | [`BidiGenerateMusicGenerationConfig`](/api-reference/live-music#BidiGenerateMusicGenerationConfig) | 否 | Music generation config for generating this audio chunk. |


### WeightedPrompt  

Weighted prompt as the model input.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `prompt` | `Union type` | 否 | Union field `prompt` can be only one of the following: |
| `prompt.text` | `string` | 否 | Text prompt. |
| `weight` | `number` | 是 | Weight of the prompt. The weight is used to control the relative importance of the prompt. Higher weights are more important than lower weights. Weights of all weighted_prompts in this BidiGenerateMusicClientContent must not be all 0. Weights of all weighted_prompts in this BidiGenerateMusicClientContent message will be normalized. |


## More information on types  

For more information on the types used by the API, see the
[Python SDK](https://github.com/googleapis/python-genai/blob/main/google/genai/types.py).
