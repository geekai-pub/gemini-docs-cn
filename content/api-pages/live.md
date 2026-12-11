---
title: Live API 概览
description: Live API 是一种使用 WebSockets 的有状态 API，本节介绍其 WebSockets API 的更多细节。
updated: 2026-12-11
---

:::note
**预览：** Live API 目前处于预览阶段。
:::


Live API 是一种使用
[WebSockets](https://en.wikipedia.org/wiki/WebSocket) 的有状态 API。在本节中，
你将找到有关 WebSockets API 的更多细节。

## 方法


| 方法 | 端点 |
| --- | --- |
| [启动 Live 会话](/api-reference/live/bidi-generate-content) | `WSS``/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent` 打开一个有状态的 WebSocket 会话，用于与模型交换文本、音频和视频。 |
| [创建临时 auth token](/api-reference/generate-content/create-token) | `POST``/v1beta/auth_tokens` 创建一个 token，可用于约束 BidiGenerateContent 会话的行为。 |


## 数据模型

### ActivityEnd

标记用户活动的结束。

### ActivityHandling

**可能的值：**

- `ACTIVITY_HANDLING_UNSPECIFIED`：如果未指定，默认行为为 `START_OF_ACTIVITY_INTERRUPTS`。
- `START_OF_ACTIVITY_INTERRUPTS`：如果为 true，活动开始将中断模型的响应（也称为“插话”）。在中断的那一刻，模型当前的响应将被截断。这是默认行为。
- `NO_INTERRUPTION`：模型的响应将不会被中断。

### ActivityStart

标记用户活动的开始。

### AudioTranscriptionConfig

音频转写配置。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中出现的语言。如果省略或为空，则默认使用自动语言检测。 |
| `customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名称、专有名词、行话）。 |
| `wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳的生成。 |
| `diarization` | `boolean` | 否 | 可选。配置说话人分离。 |
| `sourceText` | `string` | 否 | 可选。要通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会将音频输入与该文本进行评估，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `mode` | `string enum` | 否 | 可选。配置转写模式。支持的取值：`VERBATIM`、`SMART`。如果未指定，默认使用 `VERBATIM` 转写。在 `SMART` 模式下，模型会执行不流畅内容移除（消除填充词、重复和未说完的开头）、轻度语法清理、自动格式化（段落、项目符号、编号列表）以及少量用户编辑（内联自我更正）。时间戳和说话人分离与 `SMART` 模式不兼容。可选值： `MODE_UNSPECIFIED`：未指定的转写模式。 `VERBATIM`：逐字转写模式。 `SMART`：智能转写模式。 |


### AutomaticActivityDetection

配置活动的自动检测。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `disabled` | `boolean` | 否 | 可选。如果启用（默认），检测到的语音和文本输入将计为活动。如果禁用，客户端必须发送活动信号。 |
| `startOfSpeechSensitivity` | `string enum` | 否 | 可选。确定检测到语音的可能性。可选值： `START_SENSITIVITY_UNSPECIFIED`：默认为 START_SENSITIVITY_HIGH。 `START_SENSITIVITY_HIGH`：自动检测会更频繁地检测到语音开始。 `START_SENSITIVITY_LOW`：自动检测会更少地检测到语音开始。 |
| `prefixPaddingMs` | `integer` | 否 | 可选。在检测到语音之前要包含的音频时长（毫秒）。这种回溯可确保模型捕获完整语音起始部分（包括第一个音节），该音节可能在语音活动检测触发之前就已开始。值过小可能导致词的开头被截断。 |
| `endOfSpeechSensitivity` | `string enum` | 否 | 可选。确定检测到的语音结束的可能性。可选值： `END_SENSITIVITY_UNSPECIFIED`：默认为 END_SENSITIVITY_HIGH。 `END_SENSITIVITY_HIGH`：自动检测会更频繁地结束语音。 `END_SENSITIVITY_LOW`：自动检测会更少地结束语音。 |
| `silenceDurationMs` | `integer` | 否 | 可选。在确定语音结束之前，需要检测到的非语音（例如静音）持续时长。该值越大，语音间隔在不中断用户活动的情况下可以越长，但会增加模型的延迟。 |


### BidiGenerateContentClientContent

由客户端发送的当前对话的增量更新。
此处的所有内容都会无条件地追加到对话
历史记录中，并作为模型生成内容所用 prompt 的一部分。

此处的消息将中断任何正在进行的模型生成。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `turns` | [`Content`](/api-reference/generate-content#Resource:Content) `array` | 否 | 可选。追加到与模型当前对话中的内容。对于单轮查询，这是单个实例。对于多轮查询，这是一个重复字段，包含对话历史和最新请求。 |
| `turnComplete` | `boolean` | 否 | 可选。如果为 true，表示服务器应使用当前已累积的 prompt 开始生成内容。否则，服务器会等待更多消息后才开始生成。 |


### BidiGenerateContentRealtimeInput

实时发送的用户输入。

不同模态（音频、视频和文本）会作为并发流处理。
这些流之间的顺序无法保证。

它与 BidiGenerateContentClientContent 在以下几个方面不同：

*   可以连续发送，而不会中断模型的生成。

*   如果需要在 BidiGenerateContentClientContent 与
    BidiGenerateContentRealtimeInput 之间交错混合数据，
    服务器会尝试优化以获得最佳响应，但并不作任何保证。

*   轮次结束不会被显式指定，而是根据用户活动
    （例如语音结束）推断得出。

*   即使在轮次结束之前，数据也会被增量处理，
    以优化模型响应的快速启动。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `mediaChunks` | [`Blob`](/api-reference/generate-content) `array` | 否 | 可选。媒体输入的内联字节数据。不支持多个 `mediaChunks`，除第一个外的其余项都会被忽略。已弃用：请改用 `audio`、`video` 或 `text` 之一。 |
| `audio` | [`Blob`](/api-reference/generate-content) | 否 | 可选。这些数据构成实时音频输入流。 |
| `audioStreamEnd` | `boolean` | 否 | 可选。表示音频流已结束，例如因为麦克风被关闭。仅当启用了自动活动检测（这是默认设置）时才应发送。客户端可以通过发送音频消息重新打开该流。 |
| `video` | [`Blob`](/api-reference/generate-content) | 否 | 可选。这些数据构成实时视频输入流。 |
| `text` | `string` | 否 | 可选。这些数据构成实时文本输入流。 |
| `activityStart` | [`ActivityStart`](/api-reference/live#ActivityStart) | 否 | 可选。标记用户活动的开始。仅当禁用了自动（即服务器端）活动检测时才能发送。 |
| `activityEnd` | [`ActivityEnd`](/api-reference/live#ActivityEnd) | 否 | 可选。标记用户活动的结束。仅当禁用了自动（即服务器端）活动检测时才能发送。 |
| `mediaResolution` | [`MediaResolution`](/api-reference/generate-content) | 否 | 可选。要使用的媒体分辨率。如果未指定，则使用 `setup.generationConfig.mediaResolution`；如果未提供 setup，则使用默认值。 |


### BidiGenerateContentServerContent

模型响应客户端消息而生成的增量服务器更新。

内容会尽快生成，而不是实时生成。客户端可选择
缓冲内容并实时播放。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `modelTurn` | [`Content`](/api-reference/generate-content#Resource:Content) | 否 | 仅用于输出。模型在与用户的当前对话中生成的内容。 |
| `generationComplete` | `boolean` | 否 | 仅用于输出。如果为 true，表示模型已完成生成。当模型在生成过程中被中断时，被中断的轮次中不会有 'generation_complete' 消息，而是依次经过 'interrupted > turn_complete'。当模型假设实时播放时，generation_complete 与 turn_complete 之间会有延迟，这是由于模型在等待播放完成。 |
| `turnComplete` | `boolean` | 否 | 仅用于输出。如果为 true，表示模型已完成其轮次。只有在收到其他客户端消息时生成才会开始。注意：当启用播放状态报告时，仅当播放状态表明播放已完成时才会发出此字段。同一生成的后续播放状态将被忽略。 |
| `interrupted` | `boolean` | 否 | 仅用于输出。如果为 true，表示某条客户端消息已中断当前的模型生成。如果客户端正在实时播放内容，这是停止并清空当前播放队列的良好信号。 |
| `groundingMetadata` | [`GroundingMetadata`](/api-reference/generate-content) | 否 | 仅用于输出。所生成内容的 grounding 元数据。 |
| `inputTranscription` | [`BidiGenerateContentTranscription`](/api-reference/live#BidiGenerateContentTranscription) | 否 | 仅用于输出。输入音频转写。该转写与其他服务器消息独立发送，且无法保证顺序。 |
| `interimInputTranscription` | [`BidiGenerateContentTranscription`](/api-reference/live#BidiGenerateContentTranscription) | 否 | 仅用于输出。用户说话过程中更新的低延迟转写。此字段会频繁更新。 |
| `outputTranscription` | [`BidiGenerateContentTranscription`](/api-reference/live#BidiGenerateContentTranscription) | 否 | 仅用于输出。输出音频转写。这些转写是服务器生成输出的一部分。本轮的最后一个输出转写会在 `generationComplete` 或 `interrupted` 之前发送，而这二者又会在 `turnComplete` 之前发送。转写与其他 `modelTurn` 输出之间的确切顺序无法保证，但服务器会尽量使转写紧邻对应的音频输出。 |
| `urlContextMetadata` | [`UrlContextMetadata`](/api-reference/live#UrlContextMetadata) | 否 | — |
| `waitingForInput` | `boolean` | 否 | 仅用于输出。如果为 true，表示模型没有在生成内容，因为它正在等待用户提供更多输入，例如它期望用户继续说话。 |
| `interactionStatus` | `string enum` | 否 | 仅用于输出。live 会话的当前活动状态。始终与 `turnComplete` 一起发送。可选值： `INTERACTION_STATUS_UNSPECIFIED`：未指定的交互状态。 `IN_PROGRESS`：服务器仍在积极处理用户输入或运行后台推理。可能还会有更多模型输出。 `IDLE`：服务器已完成所有处理和后台推理。 |


### BidiGenerateContentServerMessage

BidiGenerateContent 调用的响应消息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `messageType` | `Union type` | 否 | 消息的类型。Union 字段 `messageType` 只能是以下之一： |
| `messageType.setupComplete` | [`BidiGenerateContentSetupComplete`](/api-reference/live#BidiGenerateContentSetupComplete) | 否 | 仅用于输出。当 setup 完成时，响应客户端的 [`BidiGenerateContentSetup`](/api-reference/live#BidiGenerateContentSetup) 消息而发送。 |
| `messageType.serverContent` | [`BidiGenerateContentServerContent`](/api-reference/live#BidiGenerateContentServerContent) | 否 | 仅用于输出。模型响应客户端消息而生成的内容。 |
| `messageType.toolCall` | [`BidiGenerateContentToolCall`](/api-reference/live#BidiGenerateContentToolCall) | 否 | 仅用于输出。请求客户端执行 `functionCalls`，并返回带有匹配 `id` 的响应。 |
| `messageType.toolCallCancellation` | [`BidiGenerateContentToolCallCancellation`](/api-reference/live#BidiGenerateContentToolCallCancellation) | 否 | 仅用于输出。通知客户端：之前发出的、带有指定 `id` 的 `ToolCallMessage` 应被取消。 |
| `messageType.goAway` | [`GoAway`](/api-reference/live#GoAway) | 否 | 仅用于输出。关于服务器即将断开连接的通知。 |
| `messageType.sessionResumptionUpdate` | [`SessionResumptionUpdate`](/api-reference/live#SessionResumptionUpdate) | 否 | 仅用于输出。会话恢复状态的更新。 |
| `usageMetadata` | [`LiveUsageMetadata`](/api-reference/live#LiveUsageMetadata) | 否 | 仅用于输出。关于响应的用量元数据。 |
| `voiceActivity` | [`VoiceActivity`](/api-reference/live#VoiceActivity) | 否 | 仅用于输出。在音频流中检测到的语音活动。 |


### BidiGenerateContentSetup

要在第一条（且仅限第一条）
`BidiGenerateContentClientMessage` 中发送的消息。包含在流式 RPC
持续期间生效的配置。

客户端应等待 [`BidiGenerateContentSetupComplete`](/api-reference/live#BidiGenerateContentSetupComplete) 消息后再发送
任何其他消息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型的资源名称。它用作要使用的 Model 的 ID。格式：`models/{model}` |
| `generationConfig` | [`GenerationConfig`](/api-reference/generate-content) | 否 | 可选。生成配置。不支持以下字段：`responseLogprobs` `responseMimeType` `logprobs` `responseSchema` `responseJsonSchema` `stopSequence` `skipResponseCache` `routingConfig` `audioTimestamp` |
| `systemInstruction` | [`Content`](/api-reference/generate-content#Resource:Content) | 否 | 可选。用户为模型提供的系统指令。注意：各部分中应仅使用文本，每个部分中的内容将成为一个单独的段落。 |
| `tools` | [`Tool`](/api-reference/generate-content#Resource:Tool) `array` | 否 | 可选。模型可用于生成下一个响应的 `Tools` 列表。[`Tool`](/api-reference/generate-content#Resource:Tool) 是一段代码，使系统能够与外部系统交互，以执行模型知识和范围之外的一个或多个操作。 |
| `realtimeInputConfig` | [`RealtimeInputConfig`](/api-reference/live#RealtimeInputConfig) | 否 | 可选。配置实时输入的处理方式。 |
| `sessionResumption` | [`SessionResumptionConfig`](/api-reference/live#SessionResumptionConfig) | 否 | 可选。配置会话恢复机制。如果包含，服务器将发送 [`SessionResumptionUpdate`](/api-reference/live#SessionResumptionUpdate) 消息。 |
| `contextWindowCompression` | [`ContextWindowCompressionConfig`](/api-reference/live#ContextWindowCompressionConfig) | 否 | 可选。配置上下文窗口压缩机制。如果包含，当上下文超出配置的长度时，服务器将自动缩小上下文的大小。 |
| `inputAudioTranscription` | [`AudioTranscriptionConfig`](/api-reference/live#AudioTranscriptionConfig) | 否 | 可选。如果设置，则启用语音输入的转写。如果已配置，转写将与输入音频的语言保持一致。 |
| `outputAudioTranscription` | [`AudioTranscriptionConfig`](/api-reference/live#AudioTranscriptionConfig) | 否 | 可选。如果设置，则启用模型音频输出的转写。如果已配置，转写将与为输出音频指定的语言代码保持一致。 |
| `proactivity` | [`ProactivityConfig`](/api-reference/live#ProactivityConfig) | 否 | 可选。配置模型的主动性。这允许模型主动响应输入，并忽略无关输入。 |
| `historyConfig` | [`HistoryConfig`](/api-reference/live#HistoryConfig) | 否 | 可选。配置客户端与服务器之间的历史记录交换。 |
| `labels` | `object` | 否 | 可选。带有用户定义元数据的标签。可选。标签必须遵循标准统一 Cloud 标签要求： - 标签键必须以字母开头。 - 标签键和值的长度不能超过 63 个字符（Unicode 码点），并且只能包含小写字母、数字字符、下划线和短横线。 - 允许使用国际字符。用法： - 来自聚合器的安全标识符：使用键 `safety_identifier`（例如 `{"safety_identifier": "user_session_123"}`） |


### BidiGenerateContentSetupComplete

响应客户端的 [`BidiGenerateContentSetup`](/api-reference/live#BidiGenerateContentSetup) 消息而发送。

### BidiGenerateContentToolCall

请求客户端执行 `functionCalls`，并返回
带有匹配 `id` 的响应。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionCalls` | [`FunctionCall`](/api-reference/generate-content) `array` | 否 | 仅用于输出。要执行的函数调用。 |


### BidiGenerateContentToolCallCancellation

通知客户端：之前发出的、带有指定 `id` 的 `ToolCallMessage`
不应被执行，应予以取消。如果这些工具调用
产生了副作用，客户端可以尝试撤销这些工具调用。此消息仅在客户端
中断服务器轮次的情况下出现。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `ids` | `string array` | 否 | 仅用于输出。要取消的工具调用的 id。 |


### BidiGenerateContentToolResponse

客户端对从服务器收到的 `ToolCall` 生成的响应。
各个 [`FunctionResponse`](/api-reference/generate-content) 对象通过 `id` 字段与相应的
[`FunctionCall`](/api-reference/generate-content) 对象匹配。

注意：在一元和服务器流式 GenerateContent API 中，函数调用
通过交换 [`Content`](/api-reference/generate-content#Resource:Content) 各部分来实现；而在双向
GenerateContent API 中，函数调用通过这组专用消息
进行。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionResponses` | [`FunctionResponse`](/api-reference/generate-content) `array` | 否 | 可选。对函数调用的响应。 |


### BidiGenerateContentTranscription

音频（输入或输出）的转写。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `text` | `string` | 否 | 转写文本。 |
| `languageCode` | `string` | 否 | 转写的 BCP-47 语言代码。 |
| `startOffset` | `string` | 否 | 可选。转写相对于音频起点的起始时间偏移量。 |
| `endOffset` | `string` | 否 | 可选。转写相对于音频起点的结束时间偏移量。 |


### ContextWindowCompressionConfig

启用上下文窗口压缩——一种用于管理模型上下文窗口
使其不超过给定长度的机制。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `compressionMechanism` | `Union type` | 否 | 所使用的上下文窗口压缩机制。Union 字段 `compressionMechanism` 只能是以下之一： |
| `compressionMechanism.slidingWindow` | [`SlidingWindow`](/api-reference/live#SlidingWindow) | 否 | 一种滑动窗口机制。 |
| `triggerTokens` | `string` | 否 | 触发上下文窗口压缩所需的 token 数（在运行轮次之前）。这可用于在质量与延迟之间取得平衡，因为较短的上下文窗口可能带来更快的模型响应。然而，任何压缩操作都会导致临时延迟增加，因此不应频繁触发。如果未设置，默认为模型上下文窗口上限的 80%。这为下一个用户请求/模型响应留下 20% 的空间。 |


### GoAway

关于服务器即将断开连接的通知。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `timeLeft` | `string` | 否 | 在连接因 ABORTED 而被终止之前的剩余时间。该时长绝不会小于模型特定的最小值，该最小值会与模型的速率限制一起说明。 |


### HistoryConfig

历史记录配置。

此消息作为 `BidiGenerateContentSetup.historyConfig` 包含在会话配置中。
配置历史记录消息的交换。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `initialHistoryInClientContent` | `boolean` | 否 | 可选。如果为 true，在发送 `setupComplete` 之后，服务器将等待并首先处理 `clientContent` 消息，直到 `turnComplete` 为 `true`。这段初始历史不会触发模型调用，并且可以以 `MODEL` 角色结束。当 `turnComplete` 为 `true` 后，客户端可以通过 `realtimeInput` 开始实时对话。 |


### LiveUsageMetadata

关于响应的用量元数据。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `promptTokenCount` | `integer` | 否 | 仅用于输出。prompt 中的 token 数。当设置了 `cachedContent` 时，这仍然是有效的 prompt 总大小，即包含缓存内容中的 token 数。 |
| `cachedContentTokenCount` | `integer` | 否 | prompt 中被缓存部分（缓存内容）的 token 数 |
| `responseTokenCount` | `integer` | 否 | 仅用于输出。所有已生成响应候选的 token 总数。 |
| `toolUsePromptTokenCount` | `integer` | 否 | 仅用于输出。工具调用 prompt 中出现的 token 数。 |
| `thoughtsTokenCount` | `integer` | 否 | 仅用于输出。思考型模型的 thoughts token 数。 |
| `totalTokenCount` | `integer` | 否 | 仅用于输出。生成请求的 token 总数（prompt + 响应候选）。 |
| `promptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅用于输出。在请求输入中处理过的模态列表。 |
| `cacheTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅用于输出。请求输入中缓存内容的模态列表。 |
| `responseTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅用于输出。在响应中返回的模态列表。 |
| `toolUsePromptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅用于输出。为工具调用请求输入处理过的模态列表。 |


### ProactivityConfig

主动性功能的配置。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `proactiveAudio` | `boolean` | 否 | 可选。如果启用，模型可以拒绝响应上一个 prompt。例如，这允许模型忽略与上下文无关的语音，或者在用户尚未提出请求时保持静默。 |
| `proactiveVideo` | `boolean` | 否 | 可选。如果启用，系统可能会在每收到一张图像时触发一次生成。这要求启用 `proactiveAudio`。生成速率取决于传入图像的速率，可能导致成本显著增加。 |


### RealtimeInputConfig

配置 `BidiGenerateContent` 中的实时输入行为。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `automaticActivityDetection` | [`AutomaticActivityDetection`](/api-reference/live#AutomaticActivityDetection) | 否 | 可选。如果未设置，默认启用自动活动检测。如果禁用了自动语音检测，客户端必须发送活动信号。 |
| `activityHandling` | [`ActivityHandling`](/api-reference/live#ActivityHandling) | 否 | 可选。定义活动会产生什么影响。可选值： `ACTIVITY_HANDLING_UNSPECIFIED`：如果未指定，默认行为为 `START_OF_ACTIVITY_INTERRUPTS`。 `START_OF_ACTIVITY_INTERRUPTS`：如果为 true，活动开始将中断模型的响应（也称为“插话”）。在中断的那一刻，模型当前的响应将被截断。这是默认行为。 `NO_INTERRUPTION`：模型的响应将不会被中断。 |
| `turnCoverage` | `string enum` | 否 | 可选。定义用户轮次中包含哪些输入。可选值： `TURN_COVERAGE_UNSPECIFIED`：如果未指定，将根据模型选择默认行为。例如，对于 Gemini 2.5，默认为 `TURN_INCLUDES_ONLY_ACTIVITY`；而对于 Gemini 3.1 及之后版本，默认为 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`。 `TURN_INCLUDES_ONLY_ACTIVITY`：包含自上一轮以来的活动，不包括无活动（例如音频流上的静音）。 `TURN_INCLUDES_ALL_INPUT`：包含自上一轮以来的所有实时输入，包括无活动（例如音频流上的静音）。 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`：包含自上一轮以来的音频活动和所有视频。在自动活动检测下，音频活动指语音，不包括静音。 |
| `interimTranscriptTimestampEnabled` | `boolean` | 否 | 可选。配置临时转写时间戳。 |


### SessionResumptionConfig

会话恢复配置。

此消息作为 `BidiGenerateContentSetup.sessionResumption` 包含在会话配置中。
如果进行了配置，服务器将发送 [`SessionResumptionUpdate`](/api-reference/live#SessionResumptionUpdate)
消息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `handle` | `string` | 否 | 之前会话的句柄。如果不存在，则创建新会话。会话句柄来自之前连接中的 `SessionResumptionUpdate.token` 值。 |


### SessionResumptionUpdate

会话恢复状态的更新。

仅在设置了 `BidiGenerateContentSetup.sessionResumption` 时发送。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `newHandle` | `string` | 否 | 表示可恢复状态的新句柄。如果 `resumable`=false，则为空。 |
| `resumable` | `boolean` | 否 | 如果当前会话此时可以恢复，则为 true。在会话的某些时点无法恢复，例如当模型正在执行函数调用或生成内容时。在此类状态下恢复会话（使用之前的会话 token）会导致部分数据丢失。在这些情况下，`newHandle` 将为空，`resumable` 将为 false。 |


### SlidingWindow

SlidingWindow 方法通过丢弃上下文窗口开头的内容来运作。
结果上下文将始终以
USER 角色轮次的开始为起点。系统指令以及任何
`BidiGenerateContentSetup.prefixTurns` 将始终保留在
结果的起始处。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `targetTokens` | `string` | 否 | 要保留的目标 token 数。默认值为 trigger_tokens/2。丢弃上下文窗口的某些部分会导致临时延迟增加，因此应校准该值以避免频繁的压缩操作。 |


### TranslationConfig

实时语音到语音翻译的配置。

仅由 Live API（基于 WebSockets 的 `BidiGenerateContent` /
`BidiGenerateContentConstrained`）配合 Live Translate 模型
（例如 `gemini-4-live-translate`）支持。一元 `generateContent`、
`streamGenerateContent` 或 Batch API 均不支持。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `echoTargetLanguage` | `boolean` | 否 | 可选。如果为 true，当使用目标语言说话时，模型将生成音频，本质上是复述输入。如果为 false，我们不会为目标语言生成音频。 |
| `targetLanguageCode` | `string` | 是 | 翻译的目标语言。支持的取值为 BCP-47 语言代码（例如 "en"、"es"、"fr"）。 |


### UrlContextMetadata

与 url context 检索工具相关的元数据。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `urlMetadata` | [`UrlMetadata`](/api-reference/generate-content) `array` | 否 | url context 列表。 |


### VoiceActivity

在音频流中检测到的语音活动。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `string enum` | 否 | 仅用于输出。VAD（语音活动检测）信号的类型。可选值： `TYPE_UNSPECIFIED`：默认为 UNSPECIFIED。 `ACTIVITY_START`：句子开始信号。 `ACTIVITY_END`：句子结束信号。 |
| `audioOffset` | `string` | 否 | 仅用于输出。检测到语音活动的时间（音频时间），相对于音频流的起点。 |


## 临时身份验证 token

可以通过调用
`AuthTokenService.CreateToken` 获取临时身份验证 token，然后将其与
`GenerativeService.BidiGenerateContentConstrained` 配合使用：既可以通过
`access_token` 查询参数传递该 token，也可以放在 HTTP `Authorization`
标头中并在其前面加上 "`Token `" 前缀。

有关请求，请参阅[创建临时 auth token](/api-reference/generate-content/create-token)；
有关 token 的字段，请参阅 [`AuthToken`](/api-reference/generate-content#Resource:AuthToken)。

## WebSocket 关闭代码和非活动超时

Live API 将后端 HTTP/gRPC 状态映射为标准 RFC 6455 WebSocket
关闭代码。

| 关闭代码 | 名称 | 映射的 HTTP / gRPC 状态 | 常见原因 |
| :--- | :--- | :--- | :--- |
| `1000` | 正常关闭 | `200 OK`、`499 CANCELLED` | 客户端正常关闭（`session.close()`、`websocket.close(1000)`）或服务器正常结束。 |
| `1006` | 异常关闭 | 传输断开（无关闭帧） | 网络中断、代理超时，或在没有关闭握手的情况下 TCP 突然关闭。 |
| `1007` | 帧负载数据无效 | `400 INVALID_ARGUMENT`、`400 FAILED_PRECONDITION` | JSON 格式错误、setup 参数不受支持、BCP-47 语言代码无效、voice ID 不受支持，或在仅支持音频的模型（例如 `gemini-4-live-translate`）上发送文本输入。 |
| `1008` | 违反策略 | `401`、`403`、`404`、`409 ABORTED`、`409 ALREADY_EXISTS`、`412 Precondition Failed`、`501` | **120 秒客户端非活动超时**（`"Session closed due to client inactivity."`、`409 ABORTED`，且没有 [`GoAway`](/api-reference/live#GoAway)）、在 `gemini-4-live-translate` 和 `gemini-3.1-flash-live-preview` 等模型上无视 `GoAway` 超过排空截止时间（`409 ABORTED`）、凭证无效或已过期、模型/区域不受支持，或同一恢复句柄上存在重复会话（`409 ALREADY_EXISTS`）。 |
| `1011` | 内部错误 | `429 RESOURCE_EXHAUSTED`、`500 INTERNAL`、`503 UNAVAILABLE`、`504 DEADLINE_EXCEEDED` | 会话超过最长时长，或在 `gemini-4-live` 等模型上无视 `GoAway` 超过排空截止时间（`504 DEADLINE_EXCEEDED`）、超出速率/配额限制，或出现临时服务器错误。 |


:::note
**120 秒客户端非活动超时：** 如果在 120 秒内没有 setup 之后的客户端消息
（或客户端输入之后没有活跃的模型轮次输出），
服务器将以代码 `1008`（`409 ABORTED`）关闭 WebSocket，并且**不会**发送
`GoAway` 消息。协议级 WebSocket Ping/Pong 帧不会重置
此计时器。请在暂停期间干净地关闭空闲会话，并按需重新连接。
有关会话生命周期限制（包括 `gemini-4-live-translate` 的
60 分钟连续会话限制），请参阅
[会话管理](/docs/live-api/session-management)和
[API 错误](/docs/api-errors?generate-content=true)。
:::


## 常见类型的更多信息

有关常用 API 资源类型 `Blob`、
`Content`、`FunctionCall`、`FunctionResponse`、`GenerationConfig`、
`GroundingMetadata`、`ModalityTokenCount` 和 `Tool` 的更多信息，请参阅
[生成内容](/api-reference/generate-content)。
