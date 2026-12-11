---
title: 流式生成内容
description: 给定输入内容后从 Gemini 模型生成流式响应，支持多模态输入、工具调用与结构化输出。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:streamGenerateContent`

根据输入 [`GenerateContentRequest`](/api-reference/generate-content/stream-generate-content#request-body)，从模型生成[流式响应](/docs/text-generation#streaming-responses)。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型 ID，例如 `gemini-2.5-flash`。构成资源名称 `models/{model}`。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 用于生成补全的 `Model` 名称。格式：`models/{model}`。 |
| `contents` | [`Content`](/api-reference/generate-content/stream-generate-content#Resource:Content) `array` | 是 | 与模型当前对话的内容。对于单轮查询，这是单个实例。对于[聊天](/docs/text-generation#multi-turn-conversations)等多轮查询，这是一个重复字段，包含对话历史和最新的请求。 |
| `systemInstruction` | [`Content`](/api-reference/generate-content/stream-generate-content#Resource:Content) | 否 | 可选。开发者设置的[系统指令](/docs/text-generation#system-instructions)。目前仅支持文本。 |
| `tools` | [`Tool`](/api-reference/generate-content/stream-generate-content#Resource:Tool) `array` | 否 | 可选。`Model` 可用于生成下一个响应的 `Tools` 列表。[`Tool`](/api-reference/generate-content/stream-generate-content#Resource:Tool) 是一段代码，使系统能够与外部系统交互，以执行超出 `Model` 知识与范围的单个或多个操作。支持的 [`Tool`](/api-reference/generate-content/stream-generate-content#Resource:Tool) 包括 `Function` 和 `code_execution`。请参阅[函数调用](/docs/function-calling)和[代码执行](/docs/code-execution)指南了解更多信息。 |
| `toolConfig` | `ToolConfig` | 否 | 可选。为请求中指定的任何 [`Tool`](/api-reference/generate-content/stream-generate-content#Resource:Tool) 提供的工具配置。使用示例请参阅[函数调用指南](/docs/function-calling#function_calling_modes)。 |
| `toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | 可选。函数调用配置。 |
| `toolConfig.functionCallingConfig.mode` | `string enum` | 否 | 可选。指定函数调用的执行模式。如果未指定，默认值将设为 AUTO。 可选值： `MODE_UNSPECIFIED`：未指定函数调用模式。不应使用此值。 `AUTO`：默认模型行为，模型决定预测函数调用还是自然语言响应。 `ANY`：模型被约束为始终只预测函数调用。如果设置了 "allowed_function_names"，预测的函数调用将限制为 "allowed_function_names" 中的任意一个；否则预测的函数调用将是所提供的 "function_declarations" 中的任意一个。 `NONE`：模型不会预测任何函数调用。模型行为与不传递任何函数声明时相同。 `VALIDATED`：模型决定预测函数调用还是自然语言响应，但会通过约束解码来校验函数调用。如果设置了 "allowed_function_names"，预测的函数调用将限制为 "allowed_function_names" 中的任意一个；否则预测的函数调用将是所提供的 "function_declarations" 中的任意一个。 |
| `toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | 可选。一组函数名称，提供后将限制模型可调用的函数。仅当 Mode 为 ANY 或 VALIDATED 时才应设置。函数名称应与 [FunctionDeclaration.name] 匹配。设置后，模型将仅从允许的函数名称中预测函数调用。 |
| `toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | 可选。检索配置。 |
| `toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | 可选。用户的位置。 |
| `toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | 纬度（度）。必须在 [-90.0, +90.0] 范围内。 |
| `toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | 经度（度）。必须在 [-180.0, +180.0] 范围内。 |
| `toolConfig.retrievalConfig.languageCode` | `string` | 否 | 可选。用户的语言代码。内容语言代码。使用 [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 定义的语言标签。 |
| `toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | 可选。如果为 true，API 响应将在 [`Content`](/api-reference/generate-content/stream-generate-content#Resource:Content) 消息中包含服务器端的工具调用和响应。这使客户端可以观察服务器的工具交互。 |
| `safetySettings` | [`SafetySetting`](/api-reference/generate-content/stream-generate-content#Resource:SafetySetting) `array` | 否 | 可选。用于屏蔽不安全内容的唯一 [`SafetySetting`](/api-reference/generate-content/stream-generate-content#Resource:SafetySetting) 实例列表。此设置将应用于 `GenerateContentRequest.contents` 和 `GenerateContentResponse.candidates`。每个 `SafetyCategory` 类型最多只能有一个设置。API 将屏蔽任何不符合这些设置所设阈值的内容和响应。此列表会覆盖 safety_settings 中为每个 `SafetyCategory` 指定的默认设置。如果列表中未为给定的 `SafetyCategory` 提供 [`SafetySetting`](/api-reference/generate-content/stream-generate-content#Resource:SafetySetting)，API 将使用该类别的默认安全设置。支持的有害类别包括 HARM_CATEGORY_HATE_SPEECH、HARM_CATEGORY_SEXUALLY_EXPLICIT、HARM_CATEGORY_DANGEROUS_CONTENT、HARM_CATEGORY_HARASSMENT、HARM_CATEGORY_CIVIC_INTEGRITY、HARM_CATEGORY_JAILBREAK。有关可用安全设置的详细信息，请参阅[指南](/docs/safety-settings)。另请参阅[安全指南](/docs/safety-guidance)，了解如何在 AI 应用中纳入安全方面的考虑。 |
| `generationConfig` | `GenerationConfig` | 否 | 可选。模型生成和输出的配置选项。 |
| `generationConfig.candidateCount` | `integer` | 否 | 可选。要返回的生成响应数量。如果未设置，默认为 1。请注意，这不适用于上一代模型（Gemini 1.0 系列）。 |
| `generationConfig.stopSequences` | `string array` | 否 | 可选。将停止输出生成的字符序列集合（最多 5 个）。如果指定，API 将在 `stop_sequence` 首次出现时停止。停止序列不会包含在响应中。 |
| `generationConfig.maxOutputTokens` | `integer` | 否 | 可选。响应候选中包含的最大 token 数。注意：默认值因模型而异，请参阅 `getModel` 函数返回的 `Model` 的 `Model.output_token_limit` 属性。 |
| `generationConfig.temperature` | `number` | 否 | 可选。控制输出的随机性。注意：默认值因模型而异，请参阅 `getModel` 函数返回的 `Model` 的 `Model.temperature` 属性。取值范围为 [0.0, 2.0]。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `generationConfig.topP` | `number` | 否 | 可选。采样时考虑 token 的最大累积概率。模型使用 Top-k 与 Top-p（核）采样相结合的方式。Token 按其分配的概率排序，因此只考虑最可能的 token。Top-k 采样直接限制要考虑的最大 token 数，而核采样则根据累积概率限制 token 数。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model.top_p` 属性指定。空的 `top_k` 属性表示该模型不应用 top-k 采样，也不允许在请求中设置 `top_k`。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `generationConfig.topK` | `integer` | 否 | 可选。采样时考虑的最大 token 数。Gemini 模型使用 Top-p（核）采样或 Top-k 与核采样相结合的方式。Top-k 采样考虑 `top_k` 个最可能的 token 集合。使用核采样的模型不允许设置 top_k。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model.top_p` 属性指定。空的 `top_k` 属性表示该模型不应用 top-k 采样，也不允许在请求中设置 `top_k`。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `generationConfig.seed` | `integer` | 否 | 可选。解码中使用的种子。如果未设置，请求将使用随机生成的种子。 |
| `generationConfig.responseMimeType` | `string` | 否 | 可选。生成的候选文本的 MIME 类型。支持的 MIME 类型包括：`text/plain`：（默认）文本输出。`application/json`：响应候选中返回 JSON 响应。`text/x.enum`：响应候选中以字符串形式返回 ENUM。有关所有支持的文本 MIME 类型列表，请参阅[文档](/docs/file-input-methods#text-file-types)。 |
| `generationConfig.responseJsonSchema` | `object` | 否 | 可选。内部细节。请使用 `responseJsonSchema` 而不是此字段。 |
| `generationConfig.presencePenalty` | `number` | 否 | 可选。如果下一个 token 已在响应中出现过，则应用于其对数概率的存在惩罚。此惩罚是二元的（开/关），不依赖于 token 被使用的次数（首次之后）。如需随每次使用而增加的惩罚，请使用 frequency_penalty。正惩罚会抑制使用响应中已用过的 token，从而增加词汇多样性。负惩罚会鼓励使用响应中已用过的 token，从而减少词汇多样性。 |
| `generationConfig.frequencyPenalty` | `number` | 否 | 可选。应用于下一个 token 对数概率的频率惩罚，乘以每个 token 迄今为止在响应中出现的次数。正惩罚会抑制使用已用过的 token，且抑制程度与 token 被使用的次数成正比：token 被使用得越多，模型再次使用该 token 就越困难，从而增加响应的词汇多样性。注意：*负*惩罚会鼓励模型按 token 已使用的次数成比例地重复使用 token。较小的负值会减少响应的词汇多样性。较大的负值会导致模型开始重复某个常见 token，直到达到 max_output_tokens 限制。 |
| `generationConfig.responseLogprobs` | `boolean` | 否 | 可选。如果为 true，则在响应中导出对数概率结果。 |
| `generationConfig.logprobs` | `integer` | 否 | 可选。仅在 response_logprobs=True 时有效。此字段设置每个解码步骤在 Candidate.logprobs_result 中返回的顶部对数概率数量（包括所选候选）。该数字必须在 [0, 20] 范围内。 |
| `generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | 可选。启用增强的公民类回答。此功能可能并非对所有模型可用。 |
| `generationConfig.responseModalities` | `string enum array` | 否 | 可选。请求的响应模态。表示模型可以返回、且应出现在响应中的模态集合。这与响应的模态完全匹配。一个模型可能有多组受支持的模态组合。如果请求的模态与任何受支持的组合都不匹配，将返回错误。空列表等同于仅请求文本。 可选值： `MODALITY_UNSPECIFIED`：默认值。 `TEXT`：表示模型应返回文本。 `IMAGE`：表示模型应返回图像。 `AUDIO`：表示模型应返回音频。 |
| `generationConfig.speechConfig` | `SpeechConfig` | 否 | 可选。语音生成配置。 |
| `generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | 单语音输出时的配置。 |
| `generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话者配置。联合字段 `voiceConfig` 只能是以下之一： |
| `generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预构建语音的配置。 |
| `generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话者标识符。支持的格式： - 预构建语音的说话者名称（例如 `Orus` 或 `Kore`）。 - 存储语音的语音 ID（例如 `voice_xxx`）。 - 语音复刻密钥（例如 `voicekey_xxx`）。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | 可选。多说话者设置的配置。它与 voice_config 字段互斥。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | 所有启用的说话者语音。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | 要使用的说话者名称。应与提示中的名称相同。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | 要使用的语音配置。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话者配置。联合字段 `voiceConfig` 只能是以下之一： |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预构建语音的配置。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话者标识符。支持的格式： - 预构建语音的说话者名称（例如 `Orus` 或 `Kore`）。 - 存储语音的语音 ID（例如 `voice_xxx`）。 - 语音复刻密钥（例如 `voicekey_xxx`）。 |
| `generationConfig.speechConfig.languageCode` | `string` | 否 | 可选。用户为应用配置的 IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 语言代码。用于语音识别和合成。有效值包括：`de-DE`、`en-AU`、`en-GB`、`en-IN`、`en-US`、`es-US`、`fr-FR`、`hi-IN`、`pt-BR`、`ar-XA`、`es-ES`、`fr-CA`、`id-ID`、`it-IT`、`ja-JP`、`tr-TR`、`vi-VN`、`bn-IN`、`gu-IN`、`kn-IN`、`ml-IN`、`mr-IN`、`ta-IN`、`te-IN`、`nl-NL`、`ko-KR`、`cmn-CN`、`pl-PL`、`ru-RU` 和 `th-TH`。 |
| `generationConfig.speechConfig.textNormalization` | `string enum` | 否 | 可选。控制语音合成前的文本规范化。 可选值： `TEXT_NORMALIZATION_UNSPECIFIED`：未指定文本规范化模式。默认为 `AUTO`。 `AUTO`：根据模型和语音模式自动确定是否应用文本规范化。 `ENABLED`：为数字、货币、日期和单位启用文本规范化。 `DISABLED`：对已预规范化或音素形式的输入禁用文本规范化。 |
| `generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | 可选。思考功能的配置。如果为不支持思考的模型设置此字段，将返回错误。 |
| `generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | 指示是否在响应中包含思考内容。如果为 true，仅在思考内容可用时返回。 |
| `generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | 模型应生成的思考 token 数。 |
| `generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | 可选。控制模型在生成响应之前内部推理过程的最大深度。默认值取决于模型。详细信息请参阅[思考级别指南](/docs/thinking#thinking-levels)。建议用于 Gemini 3 或更高版本的模型。用于早期模型会导致错误。 可选值： `THINKING_LEVEL_UNSPECIFIED`：默认值。 `MINIMAL`：几乎不思考。 `LOW`：低思考级别。 `MEDIUM`：中思考级别。 `HIGH`：高思考级别。 `XHIGH`：极高思考级别。 |
| `generationConfig.imageConfig` | `ImageConfig` | 否 | 可选。图像生成的配置。如果为不支持这些配置选项的模型设置此字段，将返回错误。 |
| `generationConfig.imageConfig.aspectRatio` | `string` | 否 | 可选。要生成的图像的宽高比。支持的宽高比：`1:1`、`1:4`、`4:1`、`1:8`、`8:1`、`2:3`、`3:2`、`3:4`、`4:3`、`4:5`、`5:4`、`9:16`、`16:9` 或 `21:9`。如果未指定，模型将根据提供的任何参考图像选择默认宽高比。 |
| `generationConfig.imageConfig.imageSize` | `string` | 否 | 可选。指定生成图像的尺寸。支持的值为 `512`、`1K`、`2K`、`4K`。如果未指定，模型将使用默认值 `1K`。 |
| `generationConfig.imageConfig.background` | `string enum` | 否 | 可选。生成图像的背景透明模式。 可选值： `BACKGROUND_UNSPECIFIED`：默认值。视为 `AUTO`。 `AUTO`：模型根据提示自动决定背景是透明还是不透明。当输出 MIME 类型为 `image/png`、`image/jpeg` 或未设置时受支持（未设置时，透明图像返回为 `image/png`，不透明图像返回为 `image/jpeg`）。 `TRANSPARENT`：生成背景透明的图像。当输出 MIME 类型为 `image/png` 或未设置时受支持（未设置时返回 `image/png`）；当输出 MIME 类型为 `image/jpeg` 时失败并返回 `INVALID_ARGUMENT`。 `OPAQUE`：生成背景不透明的图像。 |
| `generationConfig.imageConfig.task` | `string enum` | 否 | 可选。可选的图像任务。如果未设置，模型会根据提示和输入图像决定要做什么。 可选值： `TASK_UNSPECIFIED`：模型根据提示和输入图像决定要做什么。 `UPSCALE`：将输入图像放大到 `image_size`，不改变其内容。按输入顺序为每张输入图像返回一张图像。 `SVG_LAYERING`：将图像生成为独立的 SVG 图层。 |
| `generationConfig.mediaResolution` | `string enum` | 否 | 可选。如果指定，将使用指定的媒体分辨率。 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低（64 个 token）。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中（256 个 token）。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高（放大重构，256 个 token）。 |
| `generationConfig.enableAffectiveDialog` | `boolean` | 否 | 可选。如果启用，模型将检测情绪并相应调整其响应。 |
| `generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | 可选。响应输出格式的配置。允许以扁平结构按模态（文本、音频、图像）指定输出配置。 |
| `generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | 可选。文本输出格式配置。 |
| `generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | 可选。文本输出的 MIME 类型。 可选值： `MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。 `APPLICATION_JSON`：JSON 输出格式。 `TEXT_PLAIN`：纯文本输出格式。 |
| `generationConfig.responseFormat.text.schema` | `object` | 否 | 可选。输出应遵循的 JSON 架构。仅在 mime_type 为 APPLICATION_JSON 时适用。 |
| `generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | 可选。音频输出格式配置。 |
| `generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | 可选。音频输出的 MIME 类型。 可选值： `MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。 `AUDIO_MP3`：MP3 音频格式。 `AUDIO_OGG_OPUS`：OGG Opus 音频格式。 `AUDIO_L16`：原始 PCM（L16）音频格式。 `AUDIO_WAV`：WAV 音频格式。 `AUDIO_ALAW`：A-law 音频格式。 `AUDIO_MULAW`：Mu-law 音频格式。 |
| `generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | 可选。音频输出的传递模式。 可选值： `DELIVERY_UNSPECIFIED`：默认值。此值未使用。 `INLINE`：音频数据在响应中内联返回。 `URI`：音频数据以 URI 形式返回。 |
| `generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | 可选。采样率（Hz）。 |
| `generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | 可选。比特率（比特/秒，bps）。仅适用于压缩格式（MP3、Opus）。 |
| `generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | 可选。图像输出格式配置。 |
| `generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | 可选。图像输出的 MIME 类型。 可选值： `MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。 `IMAGE_JPEG`：JPEG 图像格式。 `IMAGE_PNG`：PNG 图像格式。 |
| `generationConfig.responseFormat.image.delivery` | `string enum` | 否 | 可选。图像输出的传递模式。 可选值： `DELIVERY_UNSPECIFIED`：默认值。此值未使用。 `INLINE`：图像数据在响应中内联返回。 `URI`：图像数据以 URI 形式返回。 |
| `generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | 可选。图像输出的宽高比。 可选值： `ASPECT_RATIO_UNSPECIFIED`：默认值。此值未使用。 `ASPECT_RATIO_ONE_BY_ONE`：1:1 宽高比。 `ASPECT_RATIO_TWO_BY_THREE`：2:3 宽高比。 `ASPECT_RATIO_THREE_BY_TWO`：3:2 宽高比。 `ASPECT_RATIO_THREE_BY_FOUR`：3:4 宽高比。 `ASPECT_RATIO_FOUR_BY_THREE`：4:3 宽高比。 `ASPECT_RATIO_FOUR_BY_FIVE`：4:5 宽高比。 `ASPECT_RATIO_FIVE_BY_FOUR`：5:4 宽高比。 `ASPECT_RATIO_NINE_BY_SIXTEEN`：9:16 宽高比。 `ASPECT_RATIO_SIXTEEN_BY_NINE`：16:9 宽高比。 `ASPECT_RATIO_TWENTY_ONE_BY_NINE`：21:9 宽高比。 `ASPECT_RATIO_ONE_BY_EIGHT`：1:8 宽高比。 `ASPECT_RATIO_EIGHT_BY_ONE`：8:1 宽高比。 `ASPECT_RATIO_ONE_BY_FOUR`：1:4 宽高比。 `ASPECT_RATIO_FOUR_BY_ONE`：4:1 宽高比。 |
| `generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | 可选。图像输出的尺寸。 可选值： `IMAGE_SIZE_UNSPECIFIED`：默认值。此值未使用。 `IMAGE_SIZE_FIVE_TWELVE`：512px 图像尺寸。 `IMAGE_SIZE_ONE_K`：1K 图像尺寸。 `IMAGE_SIZE_TWO_K`：2K 图像尺寸。 `IMAGE_SIZE_FOUR_K`：4K 图像尺寸。 |
| `generationConfig.translationConfig` | `TranslationConfig` | 否 | 可选。实时语音到语音翻译的配置。仅由 Live API（通过 WebSocket 的 `BidiGenerateContent` / `BidiGenerateContentConstrained`）配合 Live Translate 模型（如 `gemini-4-live-translate`）支持。不支持一元 `generateContent`、`streamGenerateContent` 或 Batch API。 |
| `generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | 翻译的目标语言。支持的值为 BCP-47 语言代码（例如 "en"、"es"、"fr"）。 |
| `generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | 可选。如果为 true，当使用目标语言说话时，模型将生成音频，本质上是复述输入。如果为 false，我们不会为目标语言生成音频。 |
| `generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | 可选。音频转写（语音识别）的配置。 |
| `generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，提供音频中出现的语言的提示。如果省略或为空，默认为自动语言检测。 |
| `generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，使语音识别模型偏向识别特定术语（产品名称、专有名词、行话）。 |
| `generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳生成。 |
| `generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | 可选。配置说话者分离。 |
| `generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | 可选。要通过语音指令编辑或重写的源文本。在 `SMART` 模式下提供时，模型会对照此文本评估音频输入，并在候选响应中输出完整的替换文本，而不是追加到文本中。 |
| `generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | 可选。配置转写模式。支持的值为 `VERBATIM`、`SMART`。如果未指定，默认为 `VERBATIM` 转写。在 `SMART` 模式下，模型会消除不流畅（去除填充词、重复和错误开头）、进行轻度语法清理、自动格式化（段落、项目符号、编号列表）以及小幅用户编辑（行内自我纠正）。时间戳和说话者分离与 `SMART` 模式不兼容。 可选值： `MODE_UNSPECIFIED`：未指定转写模式。 `VERBATIM`：逐字转写模式。 `SMART`：智能转写模式。 |
| `cachedContent` | `string` | 否 | 可选。用作上下文来提供预测的[缓存](/docs/caching)内容名称。格式：`cachedContents/{cachedContent}` |
| `serviceTier` | [`ServiceTier`](/api-reference/generate-content/stream-generate-content#Resource:ServiceTier) | 否 | 可选。请求的服务层级。 可选值： `unspecified`：默认服务层级，即标准。 `standard`：标准服务层级。 `flex`：Flex 服务层级。 `priority`：优先服务层级。 |
| `store` | `boolean` | 否 | 可选。配置给定请求的日志记录行为。如果设置，将优先于项目级日志配置。 |
| `continuationToken` | `string` | 否 | 可选。不透明的继续令牌，用于从之前以 `finish_reason` 为 `CONTINUATION` 停止的 `GenerateContent` 或 `StreamGenerateContent` 响应继续生成。请注意，当请求中提供继续令牌时，`contents` 是必填的，并且必须与初始请求中的提示和对话历史完全一致。 |
| `labels` | `object` | 否 | 可选。带有用户定义元数据的请求标签。可选。标签必须遵循标准的统一 Cloud 标签要求： - 标签键必须以字母开头。 - 标签键和值的长度不得超过 63 个字符（Unicode 码点），且只能包含小写字母、数字字符、下划线和连字符。 - 允许使用国际字符。用法： - 来自聚合器的安全标识符：使用键 `safety_identifier`（例如 `{"safety_identifier": "user_session_123"}`） |
| `cacheControl` | `RequestCacheControl` | 否 | 可选。请求级前缀缓存控制。省略时应用项目或平台默认值。除非 `mode` 为 `OFF`，否则不能与 `cached_content` 组合使用（会返回 `INVALID_ARGUMENT`）。 |
| `cacheControl.mode` | `string enum` | 是 | 请求级前缀缓存模式。省略 `cache_control` 时应用项目或平台默认值。 可选值： `MODE_UNSPECIFIED`：未指定缓存模式。当请求中提供 `cache_control` 时，请显式设置 `mode`。 `OFF`：对此请求禁用所有缓存写入，但仍允许缓存读取查找。 |


**请求示例**


:::tabs

@tab 文本

:::tabs

@tab REST

```sh
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:streamGenerateContent?alt=sse&key=${GEMINI_API_KEY}" \
        -H 'Content-Type: application/json' \
        --no-buffer \
        -d '{ "contents":[{"parts":[{"text": "Write a story about a magic backpack."}]}]}'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.models.generate_content_stream(
    model="gemini-3.8-flash",
    contents="Write a story about a magic backpack.",
)
for chunk in response:
  print(chunk.text)
  print("_" * 80)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});

const response = await ai.models.generateContentStream({
  model: 'gemini-3.8-flash',
  contents: 'Write a story about a magic backpack.',
});
let text = '';
for await (const chunk of response) {
  console.log(chunk.text);
  text += chunk.text;
}
```

@tab Java

```java
Client client = new Client();

ResponseStream<GenerateContentResponse> responseStream =
    client.models.generateContentStream(
        "gemini-3.8-flash", "Write a story about a magic backpack.", null);

StringBuilder response = new StringBuilder();
for (GenerateContentResponse res : responseStream) {
  System.out.print(res.text());
  response.append(res.text());
}

responseStream.close();
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:  os.Getenv("GEMINI_API_KEY"),
    Backend: genai.BackendGeminiAPI,
})
if err != nil {
    log.Fatal(err)
}
contents := []*genai.Content{
    genai.NewContentFromText("Write a story about a magic backpack.", genai.RoleUser),
}
for response, err := range client.Models.GenerateContentStream(
    ctx,
    "gemini-3.8-flash",
    contents,
    nil,
) {
    if err != nil {
        log.Fatal(err)
    }
    fmt.Print(response.Candidates[0].Content.Parts[0].Text)
}
```

:::

@tab 图像

:::tabs

@tab REST

```sh
cat > "$TEMP_JSON" << EOF
{
  "contents": [{
    "parts":[
      {"text": "Tell me about this instrument"},
      {
        "inline_data": {
          "mime_type":"image/jpeg",
          "data": "$(cat "$TEMP_B64")"
        }
      }
    ]
  }]
}
EOF

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:streamGenerateContent?alt=sse&key=$GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -X POST \
    -d "@$TEMP_JSON" 2> /dev/null
```

@tab Python

```python
from google import genai
import PIL.Image

client = genai.Client()
organ = PIL.Image.open(media / "organ.jpg")
response = client.models.generate_content_stream(
    model="gemini-3.8-flash",
    contents=["Tell me about this instrument", organ],
)
for chunk in response:
  print(chunk.text)
  print("_" * 80)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});

const organ = await ai.files.upload({
  file: path.join(media, 'organ.jpg'),
});

const response = await ai.models.generateContentStream({
  model: 'gemini-3.8-flash',
  contents: [
    createUserContent([
      'Tell me about this instrument',
      createPartFromUri(organ.uri, organ.mimeType)
    ]),
  ],
});
let text = '';
for await (const chunk of response) {
  console.log(chunk.text);
  text += chunk.text;
}
```

@tab Java

```java
Client client = new Client();

String path = media_path + "organ.jpg";
byte[] imageData = Files.readAllBytes(Paths.get(path));

Content content =
    Content.fromParts(
        Part.fromText("Tell me about this instrument."),
        Part.fromBytes(imageData, "image/jpeg"));

ResponseStream<GenerateContentResponse> responseStream =
    client.models.generateContentStream("gemini-3.8-flash", content, null);

StringBuilder response = new StringBuilder();
for (GenerateContentResponse res : responseStream) {
  System.out.print(res.text());
  response.append(res.text());
}

responseStream.close();
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:  os.Getenv("GEMINI_API_KEY"),
    Backend: genai.BackendGeminiAPI,
})
if err != nil {
    log.Fatal(err)
}
file, err := client.Files.UploadFromPath(
    ctx,
    filepath.Join(getMedia(), "organ.jpg"),
    &genai.UploadFileConfig{
        MIMEType: "image/jpeg",
    },
)
if err != nil {
    log.Fatal(err)
}
parts := []*genai.Part{
    genai.NewPartFromText("Tell me about this instrument"),
    genai.NewPartFromURI(file.URI, file.MIMEType),
}
contents := []*genai.Content{
    genai.NewContentFromParts(parts, genai.RoleUser),
}
for response, err := range client.Models.GenerateContentStream(
    ctx,
    "gemini-3.8-flash",
    contents,
    nil,
) {
    if err != nil {
        log.Fatal(err)
    }
    fmt.Print(response.Candidates[0].Content.Parts[0].Text)
}
```

:::

@tab 音频

:::tabs

@tab REST

```sh
# Use File API to upload audio data to API request.
MIME_TYPE=$(file -b --mime-type "${AUDIO_PATH}")
NUM_BYTES=$(wc -c < "${AUDIO_PATH}")
DISPLAY_NAME=AUDIO

tmp_header_file=upload-header.tmp

# Initial resumable request defining metadata.
# The upload url is in the response headers dump them to a file.
curl "${BASE_URL}/upload/v1beta/files?key=${GEMINI_API_KEY}" \
  -D upload-header.tmp \
  -H "X-Goog-Upload-Protocol: resumable" \
  -H "X-Goog-Upload-Command: start" \
  -H "X-Goog-Upload-Header-Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Header-Content-Type: ${MIME_TYPE}" \
  -H "Content-Type: application/json" \
  -d "{'file': {'display_name': '${DISPLAY_NAME}'}}" 2> /dev/null

upload_url=$(grep -i "x-goog-upload-url: " "${tmp_header_file}" | cut -d" " -f2 | tr -d "\r")
rm "${tmp_header_file}"

# Upload the actual bytes.
curl "${upload_url}" \
  -H "Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Offset: 0" \
  -H "X-Goog-Upload-Command: upload, finalize" \
  --data-binary "@${AUDIO_PATH}" 2> /dev/null > file_info.json

file_uri=$(jq ".file.uri" file_info.json)
echo file_uri=$file_uri

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:streamGenerateContent?alt=sse&key=$GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [{
        "parts":[
          {"text": "Please describe this file."},
          {"file_data":{"mime_type": "audio/mpeg", "file_uri": '$file_uri'}}]
        }]
       }' 2> /dev/null > response.json

cat response.json
echo
```

@tab Python

```python
from google import genai

client = genai.Client()
sample_audio = client.files.upload(file=media / "sample.mp3")
response = client.models.generate_content_stream(
    model="gemini-3.8-flash",
    contents=["Give me a summary of this audio file.", sample_audio],
)
for chunk in response:
  print(chunk.text)
  print("_" * 80)
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:  os.Getenv("GEMINI_API_KEY"),
    Backend: genai.BackendGeminiAPI,
})
if err != nil {
    log.Fatal(err)
}

file, err := client.Files.UploadFromPath(
    ctx,
    filepath.Join(getMedia(), "sample.mp3"),
    &genai.UploadFileConfig{
        MIMEType: "audio/mpeg",
    },
)
if err != nil {
    log.Fatal(err)
}

parts := []*genai.Part{
    genai.NewPartFromText("Give me a summary of this audio file."),
    genai.NewPartFromURI(file.URI, file.MIMEType),
}

contents := []*genai.Content{
    genai.NewContentFromParts(parts, genai.RoleUser),
}

for result, err := range client.Models.GenerateContentStream(
    ctx,
    "gemini-3.8-flash",
    contents,
    nil,
) {
    if err != nil {
        log.Fatal(err)
    }
    fmt.Print(result.Candidates[0].Content.Parts[0].Text)
}
```

:::

@tab 视频

:::tabs

@tab REST

```sh
# Use File API to upload audio data to API request.
MIME_TYPE=$(file -b --mime-type "${VIDEO_PATH}")
NUM_BYTES=$(wc -c < "${VIDEO_PATH}")
DISPLAY_NAME=VIDEO_PATH

# Initial resumable request defining metadata.
# The upload url is in the response headers dump them to a file.
curl "${BASE_URL}/upload/v1beta/files?key=${GEMINI_API_KEY}" \
  -D upload-header.tmp \
  -H "X-Goog-Upload-Protocol: resumable" \
  -H "X-Goog-Upload-Command: start" \
  -H "X-Goog-Upload-Header-Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Header-Content-Type: ${MIME_TYPE}" \
  -H "Content-Type: application/json" \
  -d "{'file': {'display_name': '${DISPLAY_NAME}'}}" 2> /dev/null

upload_url=$(grep -i "x-goog-upload-url: " "${tmp_header_file}" | cut -d" " -f2 | tr -d "\r")
rm "${tmp_header_file}"

# Upload the actual bytes.
curl "${upload_url}" \
  -H "Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Offset: 0" \
  -H "X-Goog-Upload-Command: upload, finalize" \
  --data-binary "@${VIDEO_PATH}" 2> /dev/null > file_info.json

file_uri=$(jq ".file.uri" file_info.json)
echo file_uri=$file_uri

state=$(jq ".file.state" file_info.json)
echo state=$state

while [[ "($state)" = *"PROCESSING"* ]];
do
  echo "Processing video..."
  sleep 5
  # Get the file of interest to check state
  curl https://generativelanguage.googleapis.com/v1beta/files/$name > file_info.json
  state=$(jq ".file.state" file_info.json)
done

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:streamGenerateContent?alt=sse&key=$GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [{
        "parts":[
          {"text": "Please describe this file."},
          {"file_data":{"mime_type": "video/mp4", "file_uri": '$file_uri'}}]
        }]
       }' 2> /dev/null > response.json

cat response.json
echo
```

@tab Python

```python
from google import genai
import time

client = genai.Client()
# Video clip (CC BY 3.0) from https://peach.blender.org/download/
myfile = client.files.upload(file=media / "Big_Buck_Bunny.mp4")
print(f"{myfile=}")

# Poll until the video file is completely processed (state becomes ACTIVE).
while not myfile.state or myfile.state.name != "ACTIVE":
  print("Processing video...")
  print("File state:", myfile.state)
  time.sleep(5)
  myfile = client.files.get(name=myfile.name)

response = client.models.generate_content_stream(
    model="gemini-3.8-flash", contents=[myfile, "Describe this video clip"]
)
for chunk in response:
  print(chunk.text)
  print("_" * 80)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});

let video = await ai.files.upload({
  file: path.join(media, 'Big_Buck_Bunny.mp4'),
});

// Poll until the video file is completely processed (state becomes ACTIVE).
while (!video.state || video.state.toString() !== 'ACTIVE') {
  console.log('Processing video...');
  console.log('File state: ', video.state);
  await sleep(5000);
  video = await ai.files.get({name: video.name});
}

const response = await ai.models.generateContentStream({
  model: 'gemini-3.8-flash',
  contents: [
    createUserContent([
      'Describe this video clip',
      createPartFromUri(video.uri, video.mimeType),
    ]),
  ],
});
let text = '';
for await (const chunk of response) {
  console.log(chunk.text);
  text += chunk.text;
}
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:  os.Getenv("GEMINI_API_KEY"),
    Backend: genai.BackendGeminiAPI,
})
if err != nil {
    log.Fatal(err)
}

file, err := client.Files.UploadFromPath(
    ctx,
    filepath.Join(getMedia(), "Big_Buck_Bunny.mp4"),
    &genai.UploadFileConfig{
        MIMEType: "video/mp4",
    },
)
if err != nil {
    log.Fatal(err)
}

// Poll until the video file is completely processed (state becomes ACTIVE).
for file.State == genai.FileStateUnspecified || file.State != genai.FileStateActive {
    fmt.Println("Processing video...")
    fmt.Println("File state:", file.State)
    time.Sleep(5 * time.Second)

    file, err = client.Files.Get(ctx, file.Name, nil)
    if err != nil {
        log.Fatal(err)
    }
}

parts := []*genai.Part{
    genai.NewPartFromText("Describe this video clip"),
    genai.NewPartFromURI(file.URI, file.MIMEType),
}

contents := []*genai.Content{
    genai.NewContentFromParts(parts, genai.RoleUser),
}

for result, err := range client.Models.GenerateContentStream(
    ctx,
    "gemini-3.8-flash",
    contents,
    nil,
) {
    if err != nil {
        log.Fatal(err)
    }
    fmt.Print(result.Candidates[0].Content.Parts[0].Text)
}
```

:::

@tab PDF

:::tabs

@tab REST

```sh
MIME_TYPE=$(file -b --mime-type "${PDF_PATH}")
NUM_BYTES=$(wc -c < "${PDF_PATH}")
DISPLAY_NAME=TEXT


echo $MIME_TYPE
tmp_header_file=upload-header.tmp

# Initial resumable request defining metadata.
# The upload url is in the response headers dump them to a file.
curl "${BASE_URL}/upload/v1beta/files?key=${GEMINI_API_KEY}" \
  -D upload-header.tmp \
  -H "X-Goog-Upload-Protocol: resumable" \
  -H "X-Goog-Upload-Command: start" \
  -H "X-Goog-Upload-Header-Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Header-Content-Type: ${MIME_TYPE}" \
  -H "Content-Type: application/json" \
  -d "{'file': {'display_name': '${DISPLAY_NAME}'}}" 2> /dev/null

upload_url=$(grep -i "x-goog-upload-url: " "${tmp_header_file}" | cut -d" " -f2 | tr -d "\r")
rm "${tmp_header_file}"

# Upload the actual bytes.
curl "${upload_url}" \
  -H "Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Offset: 0" \
  -H "X-Goog-Upload-Command: upload, finalize" \
  --data-binary "@${PDF_PATH}" 2> /dev/null > file_info.json

file_uri=$(jq ".file.uri" file_info.json)
echo file_uri=$file_uri

# Now generate content using that file
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:streamGenerateContent?alt=sse&key=$GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [{
        "parts":[
          {"text": "Can you add a few more lines to this poem?"},
          {"file_data":{"mime_type": "application/pdf", "file_uri": '$file_uri'}}]
        }]
       }' 2> /dev/null > response.json

cat response.json
echo
```

@tab Python

```python
from google import genai

client = genai.Client()
sample_pdf = client.files.upload(file=media / "test.pdf")
response = client.models.generate_content_stream(
    model="gemini-3.8-flash",
    contents=["Give me a summary of this document:", sample_pdf],
)

for chunk in response:
  print(chunk.text)
  print("_" * 80)
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:  os.Getenv("GEMINI_API_KEY"),
    Backend: genai.BackendGeminiAPI,
})
if err != nil {
    log.Fatal(err)
}

file, err := client.Files.UploadFromPath(
    ctx,
    filepath.Join(getMedia(), "test.pdf"),
    &genai.UploadFileConfig{
        MIMEType: "application/pdf",
    },
)
if err != nil {
    log.Fatal(err)
}

parts := []*genai.Part{
    genai.NewPartFromText("Give me a summary of this document:"),
    genai.NewPartFromURI(file.URI, file.MIMEType),
}

contents := []*genai.Content{
    genai.NewContentFromParts(parts, genai.RoleUser),
}

for result, err := range client.Models.GenerateContentStream(
    ctx,
    "gemini-3.8-flash",
    contents,
    nil,
) {
    if err != nil {
        log.Fatal(err)
    }
    fmt.Print(result.Candidates[0].Content.Parts[0].Text)
}
```

:::

@tab 对话

:::tabs

@tab REST

```sh
curl https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:streamGenerateContent?alt=sse&key=$GEMINI_API_KEY \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [
        {"role":"user",
         "parts":[{
           "text": "Hello"}]},
        {"role": "model",
         "parts":[{
           "text": "Great to meet you. What would you like to know?"}]},
        {"role":"user",
         "parts":[{
           "text": "I have two dogs in my house. How many paws are in my house?"}]},
      ]
    }' 2> /dev/null | grep "text"
```

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()
chat = client.chats.create(
    model="gemini-3.8-flash",
    history=[
        types.Content(role="user", parts=[types.Part(text="Hello")]),
        types.Content(
            role="model",
            parts=[
                types.Part(
                    text="Great to meet you. What would you like to know?"
                )
            ],
        ),
    ],
)
response = chat.send_message_stream(message="I have 2 dogs in my house.")
for chunk in response:
  print(chunk.text)
  print("_" * 80)
response = chat.send_message_stream(
    message="How many paws are in my house?"
)
for chunk in response:
  print(chunk.text)
  print("_" * 80)

print(chat.get_history())
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const chat = ai.chats.create({
  model: 'gemini-3.8-flash',
  history: [
    {
      role: 'user',
      parts: [{text: 'Hello'}],
    },
    {
      role: 'model',
      parts: [{text: 'Great to meet you. What would you like to know?'}],
    },
  ],
});

console.log('Streaming response for first message:');
const stream1 = await chat.sendMessageStream({
  message: 'I have 2 dogs in my house.',
});
for await (const chunk of stream1) {
  console.log(chunk.text);
  console.log('_'.repeat(80));
}

console.log('Streaming response for second message:');
const stream2 = await chat.sendMessageStream({
  message: 'How many paws are in my house?',
});
for await (const chunk of stream2) {
  console.log(chunk.text);
  console.log('_'.repeat(80));
}

console.log(chat.getHistory());
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:  os.Getenv("GEMINI_API_KEY"),
    Backend: genai.BackendGeminiAPI,
})
if err != nil {
    log.Fatal(err)
}

history := []*genai.Content{
    genai.NewContentFromText("Hello", genai.RoleUser),
    genai.NewContentFromText("Great to meet you. What would you like to know?", genai.RoleModel),
}
chat, err := client.Chats.Create(ctx, "gemini-3.8-flash", nil, history)
if err != nil {
    log.Fatal(err)
}

for chunk, err := range chat.SendMessageStream(ctx, genai.Part{Text: "I have 2 dogs in my house."}) {
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(chunk.Text())
    fmt.Println(strings.Repeat("_", 64))
}

for chunk, err := range chat.SendMessageStream(ctx, genai.Part{Text: "How many paws are in my house?"}) {
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(chunk.Text())
    fmt.Println(strings.Repeat("_", 64))
}

fmt.Println(chat.History(false))
```

:::

:::

## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `candidates` | [`Candidate`](/api-reference/generate-content/stream-generate-content#Resource:Candidate) `array` | 否 | 来自模型的候选响应。 |
| `promptFeedback` | `PromptFeedback` | 否 | 返回与内容过滤器相关的提示反馈。 |
| `promptFeedback.blockReason` | `string enum` | 否 | 可选。如果设置，表示提示已被屏蔽且不返回任何候选。请改写提示。 可选值： `BLOCK_REASON_UNSPECIFIED`：默认值。此值未使用。 `SAFETY`：提示因安全原因被屏蔽。请检查 `safety_ratings` 以了解是哪个安全类别将其屏蔽。 `OTHER`：提示因未知原因被屏蔽。 `BLOCKLIST`：提示因包含术语阻止列表中的术语而被屏蔽。 `PROHIBITED_CONTENT`：提示因包含禁止内容而被屏蔽。 `IMAGE_SAFETY`：候选因不安全的图像生成内容而被屏蔽。 |
| `promptFeedback.safetyRatings` | [`SafetyRating`](/api-reference/generate-content/stream-generate-content#Resource:SafetyRating) `array` | 否 | 提示的安全评分。每个类别最多只有一个评分。 |
| `usageMetadata` | `UsageMetadata` | 否 | 仅输出。生成请求 token 使用情况的元数据。 |
| `usageMetadata.promptTokenCount` | `integer` | 否 | 提示中的 token 数。设置 `cached_content` 时，这仍是有效提示总大小，即包含缓存内容中的 token 数。 |
| `usageMetadata.cachedContentTokenCount` | `integer` | 否 | 提示中缓存部分（缓存内容）的 token 数 |
| `usageMetadata.candidatesTokenCount` | `integer` | 否 | 所有生成的响应候选的 token 总数。 |
| `usageMetadata.toolUsePromptTokenCount` | `integer` | 否 | 仅输出。工具使用提示中的 token 数。 |
| `usageMetadata.thoughtsTokenCount` | `integer` | 否 | 仅输出。思考模型的思考 token 数。 |
| `usageMetadata.totalTokenCount` | `integer` | 否 | 生成请求的 token 总数（提示 + 工具使用提示 + 思考 + 响应候选）。 |
| `usageMetadata.promptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/stream-generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅输出。请求输入中已处理的模态列表。 |
| `usageMetadata.cacheTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/stream-generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅输出。请求输入中缓存内容的模态列表。 |
| `usageMetadata.candidatesTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/stream-generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅输出。响应中返回的模态列表。 |
| `usageMetadata.toolUsePromptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/stream-generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅输出。为工具使用请求输入处理的模态列表。 |
| `usageMetadata.serviceTier` | [`ServiceTier`](/api-reference/generate-content/stream-generate-content#Resource:ServiceTier) | 否 | 仅输出。请求的服务层级。 可选值： `unspecified`：默认服务层级，即标准。 `standard`：标准服务层级。 `flex`：Flex 服务层级。 `priority`：优先服务层级。 |
| `modelVersion` | `string` | 否 | 仅输出。用于生成响应的模型版本。 |
| `responseId` | `string` | 否 | 仅输出。response_id 用于标识每个响应。 |
| `modelStatus` | `ModelStatus` | 否 | 仅输出。此模型的当前模型状态。 |
| `modelStatus.modelStage` | `ModelStage` | 否 | 底层模型的阶段。 可选值： `MODEL_STAGE_UNSPECIFIED`：未指定模型阶段。 `EXPERIMENTAL`：此阶段的模型仅用于实验目的。 `PREVIEW`：此阶段的模型比实验性模型更成熟。 `STABLE`：此阶段的模型被视为稳定，可用于生产环境。 `LEGACY`：如果模型处于此阶段，意味着该模型将在不久的将来被弃用。仅现有客户可以使用此模型。 `RETIRED`：此阶段的模型已退役。这些模型无法使用。 |
| `modelStatus.retirementTime` | `string` | 否 | 模型将退役的时间。 |
| `modelStatus.message` | `string` | 否 | 解释模型状态的消息。 |


**响应示例**

流的最后一个数据块。每个数据块都是一个 GenerateContentResponse；使用 `alt=sse` 时，每个数据块都作为单独的 `data:` 事件到达。


:::tabs

@tab 文本

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": " At the bottom was a note in her own handwriting: \"Don't forget to bring it back.\""
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "7xH5aO2bKoGqz7IPv9fx-AQ",
  "usageMetadata": {
    "candidatesTokenCount": 62,
    "promptTokenCount": 8,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 8
      }
    ],
    "thoughtsTokenCount": 398,
    "totalTokenCount": 468
  }
}
```

@tab 图像

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": " The player uses one or more keyboards and a pedalboard, and selects ranks of pipes with stops."
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "lyH5aJ3eF6Ccz7IP0sKp-Qw",
  "usageMetadata": {
    "candidatesTokenCount": 41,
    "promptTokenCount": 1094,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 6
      },
      {
        "modality": "IMAGE",
        "tokenCount": 1088
      }
    ],
    "thoughtsTokenCount": 301,
    "totalTokenCount": 1436
  }
}
```

@tab 音频

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": " The speaker describes the challenges of the coming decade and calls for sending astronauts to the Moon."
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "2iH5aL6yNO2iz7IPjbaY6Q8",
  "usageMetadata": {
    "candidatesTokenCount": 36,
    "promptTokenCount": 7461,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 6
      },
      {
        "modality": "AUDIO",
        "tokenCount": 7455
      }
    ],
    "thoughtsTokenCount": 388,
    "totalTokenCount": 7885
  }
}
```

@tab 视频

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": " It then cuts to a squirrel climbing a tree and pans across a stream."
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "SyL5aPmBDtiiz7IPsr2g8Q0",
  "usageMetadata": {
    "candidatesTokenCount": 49,
    "promptTokenCount": 5220,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 6
      },
      {
        "modality": "VIDEO",
        "tokenCount": 4560
      },
      {
        "modality": "AUDIO",
        "tokenCount": 654
      }
    ],
    "thoughtsTokenCount": 344,
    "totalTokenCount": 5613
  }
}
```

@tab PDF

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "\nThe window keeps the cold at bay,\nUntil the dark gives way to day."
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "fCL5aIPZB9Gcz7IPrMi-6Ac",
  "usageMetadata": {
    "candidatesTokenCount": 41,
    "promptTokenCount": 1302,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 12
      },
      {
        "modality": "DOCUMENT",
        "tokenCount": 1290
      }
    ],
    "thoughtsTokenCount": 455,
    "totalTokenCount": 1798
  }
}
```

@tab 对话

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": " so there are 8 paws in your house."
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "oSL5aKGyLJ6az7IP6Lyt0QY",
  "usageMetadata": {
    "candidatesTokenCount": 18,
    "promptTokenCount": 31,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 31
      }
    ],
    "thoughtsTokenCount": 97,
    "totalTokenCount": 146
  }
}
```

:::


## 数据模型

### Candidate

由模型生成的响应候选。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 否 | 仅输出。候选在响应候选列表中的索引。 |
| `content` | [`Content`](/api-reference/generate-content/stream-generate-content#Resource:Content) | 否 | 仅输出。从模型返回的生成内容。 |
| `finishReason` | `string enum` | 否 | 可选。仅输出。模型停止生成 token 的原因。如果为空，表示模型尚未停止生成 token。 可选值： `FINISH_REASON_UNSPECIFIED`：默认值。此值未使用。 `STOP`：模型自然停止点或提供的停止序列。 `MAX_TOKENS`：达到了请求中指定的最大 token 数。 `SAFETY`：响应候选内容因安全原因被标记。 `RECITATION`：响应候选内容因背诵原因被标记。 `LANGUAGE`：响应候选内容因使用不支持的语言被标记。 `OTHER`：未知原因。 `BLOCKLIST`：token 生成停止，因为内容包含禁止的术语。 `PROHIBITED_CONTENT`：token 生成停止，因为内容可能包含禁止内容。 `SPII`：token 生成停止，因为内容可能包含敏感个人可识别信息（SPII）。 `MALFORMED_FUNCTION_CALL`：模型生成的函数调用无效。 `IMAGE_SAFETY`：token 生成停止，因为生成的图像包含安全违规。 `IMAGE_PROHIBITED_CONTENT`：图像生成停止，因为生成的图像包含其他禁止内容。 `IMAGE_OTHER`：图像生成因其他杂项问题停止。 `NO_IMAGE`：预期模型生成图像，但未生成任何图像。 `IMAGE_RECITATION`：图像生成因背诵而停止。 `UNEXPECTED_TOOL_CALL`：模型生成了工具调用，但请求中未启用任何工具。 `TOO_MANY_TOOL_CALLS`：模型连续调用工具过多，系统因此退出执行。 `MISSING_THOUGHT_SIGNATURE`：请求至少缺少一个思考签名。 `MALFORMED_RESPONSE`：由于响应格式错误而结束。 `ESCALATION`：请求被升级规则过滤。 `PUP_LIMITED_DISABLED`：表示 token 生成停止，因为用户账户因违反禁止使用政策（PUP）而受限或被禁用。 `CONTINUATION`：token 生成停止，因为响应达到了每个请求的 token 限制，但生成尚未完成。可以使用返回的 `continuation_token` 通过后续请求继续模型响应。注意，`max_output_tokens` 在多个继续跳之间是累积的，必须单调增加或省略。 |
| `finishMessage` | `string` | 否 | 可选。仅输出。详细说明模型停止生成 token 的原因。仅在设置了 `finish_reason` 时填充。 |
| `safetyRatings` | [`SafetyRating`](/api-reference/generate-content/stream-generate-content#Resource:SafetyRating) `array` | 否 | 响应候选的安全评分列表。每个类别最多只有一个评分。 |
| `citationMetadata` | [`CitationMetadata`](/api-reference/generate-content/stream-generate-content#Resource:CitationMetadata) | 否 | 仅输出。模型生成候选的引用信息。此字段可能会填充 `content` 中任何文本的背诵信息。这些是从基础 LLM 训练数据中的受版权保护材料中“背诵”的段落。 |
| `tokenCount` | `integer` | 否 | 仅输出。此候选的 token 数。 |
| `groundingAttributions` | `GroundingAttribution array` | 否 | 仅输出。为有依据的回答做出贡献的来源的归属信息。此字段在 `GenerateAnswer` 调用中填充。 |
| `groundingAttributions.sourceId` | `AttributionSourceId` | 否 | 仅输出。为此归属做出贡献的来源标识符。 |
| `groundingAttributions.sourceId.source` | `Union type` | 否 | 联合字段 `source` 只能是以下之一： |
| `groundingAttributions.sourceId.source.groundingPassage` | `GroundingPassageId` | 否 | 内联段落的标识符。 |
| `groundingAttributions.sourceId.source.groundingPassage.passageId` | `string` | 否 | 仅输出。与 `GenerateAnswerRequest` 的 `GroundingPassage.id` 匹配的段落 ID。 |
| `groundingAttributions.sourceId.source.groundingPassage.partIndex` | `integer` | 否 | 仅输出。该段落在 `GenerateAnswerRequest` 的 `GroundingPassage.content` 中的索引。 |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk` | `SemanticRetrieverChunk` | 否 | 通过 Semantic Retriever 获取的 `Chunk` 的标识符。 |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.source` | `string` | 否 | 仅输出。与请求的 `SemanticRetrieverConfig.source` 匹配的来源名称。示例：`corpora/123` 或 `corpora/123/documents/abc` |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.chunk` | `string` | 否 | 仅输出。包含归属文本的 `Chunk` 名称。示例：`corpora/123/documents/abc/chunks/xyz` |
| `groundingAttributions.content` | [`Content`](/api-reference/generate-content/stream-generate-content#Resource:Content) | 否 | 构成此归属的有依据来源内容。 |
| `groundingMetadata` | `GroundingMetadata` | 否 | 仅输出。候选的有依据元数据。此字段在 `GenerateContent` 调用中填充。 |
| `groundingMetadata.searchEntryPoint` | `SearchEntryPoint` | 否 | 可选。后续网络搜索的 Google 搜索入口。 |
| `groundingMetadata.searchEntryPoint.renderedContent` | `string` | 否 | 可选。可嵌入网页或应用 webview 的网络内容片段。 |
| `groundingMetadata.searchEntryPoint.sdkBlob` | `string` | 否 | 可选。Base64 编码的 JSON，表示由元组组成的数组。 |
| `groundingMetadata.groundingChunks` | `GroundingChunk array` | 否 | 从指定有依据来源检索到的支持引用列表。流式传输时，仅包含尚未包含在之前响应的有依据元数据中的有依据数据块。 |
| `groundingMetadata.groundingChunks.chunkType` | `Union type` | 否 | 数据块类型。联合字段 `chunkType` 只能是以下之一： |
| `groundingMetadata.groundingChunks.chunkType.web` | `Web` | 否 | 来自网络的有依据数据块。 |
| `groundingMetadata.groundingChunks.chunkType.web.uri` | `string` | 否 | 仅输出。数据块的 URI 引用。 |
| `groundingMetadata.groundingChunks.chunkType.web.title` | `string` | 否 | 仅输出。数据块的标题。 |
| `groundingMetadata.groundingChunks.chunkType.image` | `Image` | 否 | 可选。来自图像搜索的有依据数据块。 |
| `groundingMetadata.groundingChunks.chunkType.image.sourceUri` | `string` | 否 | 用于归属的网页 URI。 |
| `groundingMetadata.groundingChunks.chunkType.image.imageUri` | `string` | 否 | 图像资源 URL。 |
| `groundingMetadata.groundingChunks.chunkType.image.title` | `string` | 否 | 图像所在网页的标题。 |
| `groundingMetadata.groundingChunks.chunkType.image.domain` | `string` | 否 | 图像所在网页的根域，例如 "example.com"。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext` | `RetrievedContext` | 否 | 可选。来自文件搜索工具检索到的上下文的有依据数据块。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.uri` | `string` | 否 | 可选。语义检索文档的 URI 引用。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.title` | `string` | 否 | 可选。文档的标题。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.text` | `string` | 否 | 可选。数据块的文本。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.fileSearchStore` | `string` | 否 | 可选。包含该文档的 `FileSearchStore` 的名称。示例：`fileSearchStores/123` |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata` | `GroundingChunkCustomMetadata array` | 否 | 可选。用户提供的有关检索上下文的元数据。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value` | `Union type` | 否 | 元数据的值。可以是字符串、字符串列表或数字。联合字段 `value` 只能是以下之一： |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringValue` | `string` | 否 | 可选。元数据的字符串值。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue` | `GroundingChunkStringList` | 否 | 可选。元数据的字符串值列表。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue.values` | `string array` | 否 | 列表的字符串值。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.numericValue` | `number` | 否 | 可选。元数据的数值。此值的预期范围取决于所使用的具体 `key`。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.key` | `string` | 否 | 元数据的键。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.pageNumber` | `integer` | 否 | 可选。检索上下文的页码（如适用）。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.mediaId` | `string` | 否 | 可选。多模态文件搜索结果的媒体 blob 资源名称。格式：fileSearchStores/{file_search_store_id}/media/{blob_id} |
| `groundingMetadata.groundingChunks.chunkType.maps` | `Maps` | 否 | 可选。来自 Google 地图的有依据数据块。 |
| `groundingMetadata.groundingChunks.chunkType.maps.uri` | `string` | 否 | 地点的 URI 引用。 |
| `groundingMetadata.groundingChunks.chunkType.maps.title` | `string` | 否 | 地点的标题。 |
| `groundingMetadata.groundingChunks.chunkType.maps.text` | `string` | 否 | 地点回答的文本描述。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeId` | `string` | 否 | 地点 ID，格式为 `places/{place_id}`。用户可以使用此 ID 查找该地点。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources` | `PlaceAnswerSources` | 否 | 提供有关 Google 地图中特定地点功能回答的来源。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets` | `ReviewSnippet array` | 否 | 用于生成有关 Google 地图中特定地点功能回答的评论摘录。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.reviewId` | `string` | 否 | 评论摘录的 ID。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.googleMapsUri` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.title` | `string` | 否 | 评论的标题。 |
| `groundingMetadata.groundingSupports` | `GoogleAiGenerativelanguageV1betaGroundingSupport array` | 否 | 有依据支持列表。 |
| `groundingMetadata.groundingSupports.segment` | `GoogleAiGenerativelanguageV1betaSegment` | 否 | 此支持所属内容的片段。 |
| `groundingMetadata.groundingSupports.segment.partIndex` | `integer` | 否 | Part 对象在其父 Content 对象中的索引。 |
| `groundingMetadata.groundingSupports.segment.startIndex` | `integer` | 否 | 给定 Part 中的起始索引，以字节为单位。从 Part 的起始位置算起的偏移量，包含起始位置，从零开始。 |
| `groundingMetadata.groundingSupports.segment.endIndex` | `integer` | 否 | 给定 Part 中的结束索引，以字节为单位。从 Part 的起始位置算起的偏移量，不包含结束位置，从零开始。 |
| `groundingMetadata.groundingSupports.segment.text` | `string` | 否 | 与响应中该片段对应的文本。 |
| `groundingMetadata.groundingSupports.groundingChunkIndices` | `integer array` | 否 | 可选。索引列表（指向 `response.candidate.grounding_metadata` 中的 'grounding_chunk'），指定与该论断相关的引用。例如 [1,3,4] 表示 grounding_chunk[1]、grounding_chunk[3]、grounding_chunk[4] 是归因于该论断的检索内容。如果响应是流式的，grounding_chunk_indices 指的是跨所有响应的索引。客户端有责任累积所有响应中的有依据数据块（同时保持相同的顺序）。 |
| `groundingMetadata.groundingSupports.confidenceScores` | `number array` | 否 | 可选。支持引用的置信度分数。范围为 0 到 1。1 表示最可信。此列表的大小必须与 grounding_chunk_indices 相同。 |
| `groundingMetadata.groundingSupports.renderedParts` | `integer array` | 否 | 仅输出。候选内容 `parts` 字段中的索引。这些索引指定哪些渲染部分与此支持来源相关联。 |
| `groundingMetadata.retrievalMetadata` | `RetrievalMetadata` | 否 | 与有依据流程中检索相关的元数据。 |
| `groundingMetadata.retrievalMetadata.googleSearchDynamicRetrievalScore` | `number` | 否 | 可选。表示 Google 搜索信息有助于回答提示的可能性分数。分数范围为 [0, 1]，0 表示最不可能，1 表示最可能。仅当启用 Google 搜索有依据和动态检索时才会填充此分数。它将与阈值比较，以确定是否触发 Google 搜索。 |
| `groundingMetadata.webSearchQueries` | `string array` | 否 | 后续网络搜索的网络搜索查询。 |
| `groundingMetadata.imageSearchQueries` | `string array` | 否 | 用于有依据的图像搜索查询。 |
| `groundingMetadata.googleMapsWidgetContextToken` | `string` | 否 | 可选。Google 地图 widget 上下文令牌的资源名称，可与 PlacesContextElement widget 一起使用以渲染上下文数据。仅在启用 Google 地图有依据时填充。 |
| `avgLogprobs` | `number` | 否 | 仅输出。候选的平均对数概率分数。 |
| `logprobsResult` | `LogprobsResult` | 否 | 仅输出。响应 token 和顶部 token 的对数似然分数 |
| `logprobsResult.logProbabilitySum` | `number` | 否 | 所有 token 的对数概率之和。 |
| `logprobsResult.topCandidates` | `TopCandidates array` | 否 | 长度 = 解码步骤总数。 |
| `logprobsResult.topCandidates.candidates` | `LogprobsResultCandidate array` | 否 | 按对数概率降序排序。 |
| `logprobsResult.topCandidates.candidates.token` | `string` | 否 | 候选的 token 字符串值。 |
| `logprobsResult.topCandidates.candidates.tokenId` | `integer` | 否 | 候选的 token id 值。 |
| `logprobsResult.topCandidates.candidates.logProbability` | `number` | 否 | 候选的对数概率。 |
| `logprobsResult.chosenCandidates` | `LogprobsResultCandidate array` | 否 | 长度 = 解码步骤总数。所选候选可能不在 top_candidates 中。 |
| `logprobsResult.chosenCandidates.token` | `string` | 否 | 候选的 token 字符串值。 |
| `logprobsResult.chosenCandidates.tokenId` | `integer` | 否 | 候选的 token id 值。 |
| `logprobsResult.chosenCandidates.logProbability` | `number` | 否 | 候选的对数概率。 |
| `urlContextMetadata` | `UrlContextMetadata` | 否 | 仅输出。与 URL 上下文检索工具相关的元数据。 |
| `urlContextMetadata.urlMetadata` | `UrlMetadata array` | 否 | URL 上下文列表。 |
| `urlContextMetadata.urlMetadata.retrievedUrl` | `string` | 否 | 工具检索到的 URL。 |
| `urlContextMetadata.urlMetadata.urlRetrievalStatus` | `string enum` | 否 | URL 检索的状态。 可选值： `URL_RETRIEVAL_STATUS_UNSPECIFIED`：默认值。此值未使用。 `URL_RETRIEVAL_STATUS_SUCCESS`：URL 检索成功。 `URL_RETRIEVAL_STATUS_ERROR`：URL 检索因错误而失败。 `URL_RETRIEVAL_STATUS_PAYWALL`：URL 检索失败，因为内容位于付费墙之后。 `URL_RETRIEVAL_STATUS_UNSAFE`：URL 检索失败，因为内容不安全。 |
| `continuationToken` | `string` | 否 | 当 `finish_reason` 为 `CONTINUATION` 时返回的可选不透明继续令牌。客户端可以在后续的 [`GenerateContentRequest`](/api-reference/generate-content/stream-generate-content#request-body) 中传递此令牌以继续生成。 |


### CitationMetadata

一段内容的来源归属集合。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `citationSources` | `CitationSource array` | 否 | 特定响应的来源引用。 |
| `citationSources.startIndex` | `integer` | 否 | 可选。归因于该来源的响应片段的起点。索引表示片段的起点，以字节为单位。 |
| `citationSources.endIndex` | `integer` | 否 | 可选。被归属片段的终点，不包含该位置。 |
| `citationSources.uri` | `string` | 否 | 可选。被归属为部分文本来源的 URI。 |
| `citationSources.license` | `string` | 否 | 可选。被归属为片段来源的 GitHub 项目的许可证。代码引用需要提供许可证信息。 |


### HarmCategory

**可选值：**

- `HARM_CATEGORY_UNSPECIFIED`：未指定类别。
- `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。
- `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论和内容。
- `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情内容。
- `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。
- `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或破坏模型安全准则的提示（越狱尝试）。

### ModalityTokenCount

表示单个模态的 token 计数信息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `modality` | `GenerativeLanguageModality` | 否 | 与此 token 计数关联的模态。 可选值： `MODALITY_UNSPECIFIED`：未指定模态。 `TEXT`：纯文本。 `IMAGE`：图像。 `VIDEO`：视频。 `AUDIO`：音频。 `DOCUMENT`：文档，例如 PDF。 |
| `tokenCount` | `integer` | 否 | token 数。 |


### SafetyRating

一段内容的安全评分。

安全评分包含一段内容的有害类别以及该类别中的有害概率级别。内容会跨多个有害类别进行安全分类，此处包含有害分类的概率。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content/stream-generate-content#Resource:HarmCategory) | 是 | 此评分的类别。 可选值： `HARM_CATEGORY_UNSPECIFIED`：未指定类别。 `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论和内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或破坏模型安全准则的提示（越狱尝试）。 |
| `probability` | `string enum` | 是 | 此内容的有害概率。 可选值： `HARM_PROBABILITY_UNSPECIFIED`：未指定概率。 `NEGLIGIBLE`：内容不安全的可能性可忽略不计。 `LOW`：内容不安全的可能性低。 `MEDIUM`：内容不安全的可能性中等。 `HIGH`：内容不安全的可能性高。 |
| `blocked` | `boolean` | 否 | 此内容是否因此评分而被屏蔽？ |


### SafetySetting

安全设置，影响安全屏蔽行为。

为某个类别传递安全设置会更改内容被屏蔽的允许概率。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content/stream-generate-content#Resource:HarmCategory) | 是 | 此设置的类别。 可选值： `HARM_CATEGORY_UNSPECIFIED`：未指定类别。 `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论和内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或破坏模型安全准则的提示（越狱尝试）。 |
| `threshold` | `string enum` | 是 | 控制屏蔽有害内容的概率阈值。 可选值： `HARM_BLOCK_THRESHOLD_UNSPECIFIED`：未指定阈值。 `BLOCK_LOW_AND_ABOVE`：允许 NEGLIGIBLE 的内容。 `BLOCK_MEDIUM_AND_ABOVE`：允许 NEGLIGIBLE 和 LOW 的内容。 `BLOCK_ONLY_HIGH`：允许 NEGLIGIBLE、LOW 和 MEDIUM 的内容。 `BLOCK_NONE`：允许所有内容。 `OFF`：关闭安全过滤器。 |


### ServiceTier

**可选值：**

- `unspecified`：默认服务层级，即标准。
- `standard`：标准服务层级。
- `flex`：Flex 服务层级。
- `priority`：优先服务层级。

### Content

包含消息多部分内容的基础结构化数据类型。

[`Content`](/api-reference/generate-content/stream-generate-content#Resource:Content) 包含指定 [`Content`](/api-reference/generate-content/stream-generate-content#Resource:Content) 生产者的 `role` 字段，以及包含多部分数据的 `parts` 字段，该数据包含消息轮次的内容。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parts` | `Part array` | 否 | 构成单条消息的有序 `Part`。各部分可以具有不同的 MIME 类型。 |
| `parts.data` | `Union type` | 否 | 联合字段 `data` 只能是以下之一： |
| `parts.data.text` | `string` | 否 | 内联文本。 |
| `parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的示例类型：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 有关更多背景信息，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 Blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 Blob 引用标识符。 |
| `parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，包含表示 `FunctionDeclaration.name` 的字符串以及参数及其值。 |
| `parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。如果已填充，客户端应执行该 `function_call` 并返回具有匹配 `id` 的响应。 |
| `parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串以及包含函数任何输出的结构化 JSON 对象，用作模型的上下文。 |
| `parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别是，如果函数调用执行失败，响应可以包含 "error" 键，以便向模型返回错误详情。可以通过包含单个 "$ref" 键的子对象来包含多媒体内容，该键的值为承载多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。请参阅[多模态函数响应](/docs/function-calling#multimodal)。 |
| `parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Part`。各部分可以具有不同的 IANA MIME 类型。 |
| `parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能是以下之一： |
| `parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 如果提供了不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。Blob 的显示名称。用于提供标签或文件名以区分 Blob，并从 `FunctionResponse.response` 引用该 Blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。如果提供了不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置每个部分的静态媒体预处理。联合字段 `metadata` 只能是以下之一： |
| `parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转写文本。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始计数的起始页（含）。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始计数的结束页（含）。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。如果未设置 DocumentMetadata，则使用默认文档处理方式（例如对 PDF 使用页面图像）。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染的页面图像。 `PAGE_TEXT`：提取的页面文本。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的整个已占用区域。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始计数），按工作簿顺序排列。如果未设置，则提取所有工作表。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并和格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为此部分的媒体进行处理以理解内容。仅对视频部分（带有视频 MIME 的 `inline_data` 或 `file_data`）有意义。非视频部分会忽略此字段。 可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为特定于模型的处理方式。 `STATIC`：固定速率帧提取。所有帧均放置到上下文中。 `AGENTIC`：模型驱动的动态导航。建议在大多数用例中使用。 |
| `parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下之一： |
| `parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而将函数调用转变为生成器。仅适用于 NON_BLOCKING 函数调用，否则会被忽略。如果设为 false，则不会考虑后续响应。允许在 `will_continue=False` 时返回空 `response`，以表示函数调用已结束。这仍可能触发模型生成。为避免触发生成并结束函数调用，请额外将 `scheduling` 设为 `SILENT`。 |
| `parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应在对话中的调度方式。仅适用于 NON_BLOCKING 函数调用，否则会被忽略。默认为 WHEN_IDLE。 可选值： `SCHEDULING_UNSPECIFIED`：未使用此值。 `SILENT`：仅将结果添加到对话上下文，不中断或触发生成。 `WHEN_IDLE`：将结果添加到对话上下文，并在不中断正在进行的生成的情况下提示生成输出。 `INTERRUPT`：将结果添加到对话上下文，中断正在进行的生成并提示生成输出。 |
| `parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `parts.data.executableCode` | `ExecutableCode` | 否 | 模型生成的、需要执行的代码。 |
| `parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。 可选值： `LANGUAGE_UNSPECIFIED`：未指定语言。不应使用此值。 `PYTHON`：Python >= 3.10，提供 numpy 和 simpy。Python 是默认语言。 |
| `parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。 可选值： `OUTCOME_UNSPECIFIED`：未指定状态。不应使用此值。 `OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如果有）。 `OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如果有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在部分 `output`，也可能不存在。 |
| `parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所对应的 `ExecutableCode` 部分的标识符。仅当相应的 `ExecutableCode` 具有 ID 时才会填充。 |
| `parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测应执行服务端的工具调用时，会填充此字段。客户端应将该消息原样回传给 API。 |
| `parts.data.toolCall.toolType` | `ToolType` | 是 | 被调用工具的类型。 可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，映射到 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解（如 GOOGLE_UNDERSTANDING_VIDEO）的不可见工具。 |
| `parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `parts.data.toolCall.toolName` | `string` | 否 | 可选。被调用工具的名称。 |
| `parts.data.toolCall.args` | `object` | 否 | 可选。工具调用参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行的输出。客户端会使用执行相应 `ToolCall` 的结果填充此字段。 |
| `parts.data.toolResponse.toolType` | `ToolType` | 是 | 被调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 一致。 可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，映射到 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解（如 GOOGLE_UNDERSTANDING_VIDEO）的不可见工具。 |
| `parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所对应的工具调用的标识符。 |
| `parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置每个部分的静态媒体预处理。联合字段 `metadata` 只能是以下之一： |
| `parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转写文本。 |
| `parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始计数的起始页（含）。 |
| `parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始计数的结束页（含）。 |
| `parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。如果未设置 DocumentMetadata，则使用默认文档处理方式（例如对 PDF 使用页面图像）。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染的页面图像。 `PAGE_TEXT`：提取的页面文本。 |
| `parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的整个已占用区域。 |
| `parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始计数），按工作簿顺序排列。如果未设置，则提取所有工作表。 |
| `parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并和格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `parts.thought` | `boolean` | 否 | 可选。表示该部分是否来自模型的思考。 |
| `parts.thoughtSignature` | `string` | 否 | 可选。思考的不透明签名，以便在后续请求中复用。 |
| `parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪附加信息。例如，它可以是该 Part 的来源文件/源的名称，或者是多路复用多个 Part 流的方式。 |
| `parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下之一： |
| `parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为此部分的媒体进行处理以理解内容。仅对视频部分（带有视频 MIME 的 `inline_data` 或 `file_data`）有意义。非视频部分会忽略此字段。 可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为特定于模型的处理方式。 `STATIC`：固定速率帧提取。所有帧均放置到上下文中。 `AGENTIC`：模型驱动的动态导航。建议在大多数用例中使用。 |
| `parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转写。仅当此 Part 包含音频数据时才会设置。 |
| `parts.audioTranscription.text` | `string` | 是 | 此音频片段的转写文本。 |
| `parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。设置说话人分离时存在。 |
| `parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的词级转写和时间信息。设置 word_timestamp 时存在。 |
| `parts.audioTranscription.words.word` | `string` | 是 | 该词的转写。 |
| `parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始时间的时间起始偏移量。 |
| `parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始时间的时间结束偏移量。 |
| `parts.audioTranscription.languageCode` | `string` | 否 | 可选。表示此音频段检测到的语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `VERBATIM` 转写模式下自动填充。 |
| `parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分的元数据，用于自定义其朗读或合成方式，例如指定说话人身份或说话风格。 |
| `parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选指定说话人名称。 |
| `parts.speechMetadata.style` | `string` | 否 | 可选。语音合成的可选风格指令。 |
| `parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的部分有效。 |
| `parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用此图像。 可选值： `REFERENCE_TYPE_UNSPECIFIED`：默认值。未为图像分配掩码编辑角色。 `BASE_IMAGE`：要编辑的图像；掩码应用于该图像。每轮最多一个。如果未标记任何图像，模型会选择要编辑的图像。 `MASK`：基础图像上的掩码。白色像素标记要编辑的区域。每次掩码编辑必须恰好一个；必须与基础图像的尺寸匹配。 |
| `role` | `string` | 否 | 可选。内容的生成方。必须为 'user' 或 'model'。对于多轮对话建议设置，否则可以留空或不设置。 |


### Schema

[`Schema`](/api-reference/generate-content/stream-generate-content#Resource:Schema) 对象允许定义输入和输出数据类型。这些类型可以是对象，也可以是基本类型和数组。表示 [OpenAPI 3.0 schema 对象](https://spec.openapis.org/oas/v3.0.3#schema)的选定子集。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `Type` | 是 | 数据类型。 可选值： `TYPE_UNSPECIFIED`：未指定，不应使用。 `STRING`：字符串类型。 `NUMBER`：数字类型。 `INTEGER`：整数类型。 `BOOLEAN`：布尔类型。 `ARRAY`：数组类型。 `OBJECT`：对象类型。 `NULL`：空类型。 |
| `format` | `string` | 否 | 可选。数据格式。允许任何值，但大多数值不会触发任何特殊功能。 |
| `title` | `string` | 否 | 可选。schema 的标题。 |
| `description` | `string` | 否 | 可选。参数的简要描述。可以包含用法示例。参数描述可采用 Markdown 格式。 |
| `nullable` | `boolean` | 否 | 可选。表示值是否可以为 null。 |
| `enum` | `string array` | 否 | 可选。采用 enum 格式的 Type.STRING 元素的可能值。例如，我们可以将枚举 Direction 定义为：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `items` | [`Schema`](/api-reference/generate-content/stream-generate-content#Resource:Schema) | 否 | 可选。Type.ARRAY 元素的 Schema。 |
| `maxItems` | `string` | 否 | 可选。Type.ARRAY 的最大元素数量。 |
| `minItems` | `string` | 否 | 可选。Type.ARRAY 的最小元素数量。 |
| `properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `minProperties` | `string` | 否 | 可选。Type.OBJECT 的最小属性数量。 |
| `maxProperties` | `string` | 否 | 可选。Type.OBJECT 的最大属性数量。 |
| `minimum` | `number` | 否 | 可选。TYPE INTEGER 和 NUMBER 的 SCHEMA 字段 Type.INTEGER 和 Type.NUMBER 的最小值 |
| `maximum` | `number` | 否 | 可选。Type.INTEGER 和 Type.NUMBER 的最大值 |
| `minLength` | `string` | 否 | 可选。TYPE STRING 的 SCHEMA 字段 Type.STRING 的最小长度 |
| `maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于将字符串限制为正则表达式。 |
| `example` | `object` | 否 | 可选。对象的示例。仅当对象为根对象时才会填充。 |
| `anyOf` | [`Schema`](/api-reference/generate-content/stream-generate-content#Resource:Schema) `array` | 否 | 可选。该值应根据列表中的任意（一个或多个）子 schema 进行校验。 |
| `propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 OpenAPI 规范中的标准字段。用于确定响应中属性的顺序。 |
| `default` | `object` | 否 | 可选。字段的默认值。根据 JSON Schema，此字段面向文档生成器，不影响校验。因此此处包含但忽略它，以免发送带 `default` 字段的 schema 的开发者遇到未知字段错误。 |


### Tool

模型可用于生成响应的工具详情。

[`Tool`](/api-reference/generate-content/stream-generate-content#Resource:Tool) 是一段代码，使系统能够与外部系统交互，以执行超出模型知识与范围的单个或多个操作。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionDeclarations` | `FunctionDeclaration array` | 否 | 可选。模型可用的 `FunctionDeclaration` 列表，可用于函数调用。模型或系统不会执行该函数。相反，定义的函数可能作为带有参数的 FunctionCall 返回给客户端执行。模型可以通过在响应中填充 FunctionCall 来决定调用这些函数的一部分。下一轮对话可能包含带有 Content.role "function" 的 FunctionResponse，作为下一模型轮次的生成上下文。 |
| `functionDeclarations.name` | `string` | 是 | 函数名称。必须为 a-z、A-Z、0-9，或包含下划线、冒号、点和短横线，最大长度为 128。 |
| `functionDeclarations.description` | `string` | 是 | 函数的简要描述。 |
| `functionDeclarations.parameters` | [`Schema`](/api-reference/generate-content/stream-generate-content#Resource:Schema) | 否 | 可选。描述此函数的参数。对应 Open API 3.03 Parameter Object 字符串键：参数名称。参数名称区分大小写。Schema 值：定义参数所用类型的 Schema。 |
| `functionDeclarations.parametersJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述函数的参数。schema 必须描述一个对象，其属性即函数的参数。例如：`{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` 此字段与 `parameters` 互斥。 |
| `functionDeclarations.response` | [`Schema`](/api-reference/generate-content/stream-generate-content#Resource:Schema) | 否 | 可选。以 JSON Schema 格式描述此函数的输出。对应 Open API 3.03 Response Object。Schema 定义函数响应值所使用的类型。 |
| `functionDeclarations.responseJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述此函数的输出。schema 指定的值即函数的响应值。此字段与 `response` 互斥。 |
| `functionDeclarations.behavior` | `string enum` | 否 | 可选。指定函数行为。目前仅由 BidiGenerateContent 方法支持。 可选值： `UNSPECIFIED`：未使用此值。 `BLOCKING`：如果设置，系统将在继续对话之前等待接收函数响应。 `NON_BLOCKING`：如果设置，系统不会等待接收函数响应，而是在用户与模型之间的对话持续进行的同时，尝试处理可用的函数响应。 |
| `googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | 可选。由 Google 搜索提供支持的检索工具。 |
| `googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | 指定给定来源的动态检索配置。 |
| `googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | 动态检索中使用的预测器模式。 可选值： `MODE_UNSPECIFIED`：始终触发检索。 `MODE_DYNAMIC`：仅在系统认为必要时运行检索。 |
| `googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | 动态检索中使用的阈值。如果未设置，将使用系统默认值。 |
| `codeExecution` | `CodeExecution` | 否 | 可选。使模型能够在生成过程中执行代码。 |
| `googleSearch` | `GoogleSearch` | 否 | 可选。GoogleSearch 工具类型。用于在模型中支持 Google 搜索的工具。由 Google 提供支持。 |
| `googleSearch.timeRangeFilter` | `Interval` | 否 | 可选。将搜索结果过滤到特定时间范围。如果设置了开始时间，则必须设置结束时间（反之亦然）。 |
| `googleSearch.timeRangeFilter.startTime` | `string` | 否 | 可选。区间的起始（含）。如果指定，匹配此区间的时间戳必须等于或晚于起始时间。 |
| `googleSearch.timeRangeFilter.endTime` | `string` | 否 | 可选。区间的结束（不含）。如果指定，匹配此区间的时间戳必须早于结束时间。 |
| `googleSearch.searchTypes` | `SearchTypes` | 否 | 可选。要启用的搜索类型集合。如果未设置，默认启用 Web 搜索。 |
| `googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | 可选。启用 Web 搜索。仅返回文本结果。 |
| `googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | 可选。启用图片搜索。返回图片字节。 |
| `computerUse` | `ComputerUse` | 否 | 可选。支持模型直接与计算机交互的工具。如果启用，会自动填充计算机使用专用的 FunctionDeclaration。 |
| `computerUse.environment` | `string enum` | 是 | 操作所在的环境。 可选值： `ENVIRONMENT_UNSPECIFIED`：默认为浏览器。 `ENVIRONMENT_BROWSER`：在 Web 浏览器中操作。 `ENVIRONMENT_MOBILE`：在移动环境中操作。 `ENVIRONMENT_DESKTOP`：在桌面环境中操作。 |
| `computerUse.excludedPredefinedFunctions` | `string array` | 否 | 可选。默认情况下，预定义函数会包含在最终的模型调用中。其中一些可以显式排除，不被自动包含。这有两个用途：1. 使用更受限/不同的操作空间。2. 改进预定义函数的定义/说明。 |
| `computerUse.enablePromptInjectionDetection` | `boolean` | 否 | 可选。是否对计算机使用请求启用提示注入检测检查。 |
| `computerUse.disabledSafetyPolicies` | `string enum array` | 否 | 可选。计算机使用中被禁用的安全策略。 可选值： `SAFETY_POLICY_UNSPECIFIED`：未指定安全策略。 `FINANCIAL_TRANSACTIONS`：金融交易的安全策略。 `SENSITIVE_DATA_MODIFICATION`：敏感数据修改的安全策略。 `COMMUNICATION_TOOL`：通信工具（例如 Gmail、Chat、Meet）的安全策略。 `ACCOUNT_CREATION`：账户创建的安全策略。 `DATA_MODIFICATION`：数据修改的安全策略。 `USER_CONSENT_MANAGEMENT`：用户同意管理的安全策略。 `LEGAL_TERMS_AND_AGREEMENTS`：法律条款和协议的安全策略。 |
| `urlContext` | `UrlContext` | 否 | 可选。支持 URL 上下文检索的工具。 |
| `fileSearch` | `FileSearch` | 否 | 可选。FileSearch 工具类型。用于从语义检索语料库中检索知识的工具。 |
| `fileSearch.fileSearchStoreNames` | `string array` | 是 | 要从中检索的 file_search_stores 名称。示例：`fileSearchStores/my-file-search-store-123` |
| `fileSearch.topK` | `integer` | 否 | 可选。要检索的语义检索分块数量。 |
| `fileSearch.metadataFilter` | `string` | 否 | 可选。应用于语义检索文档和分块的元数据过滤器。 |
| `mcpServers` | `McpServer array` | 否 | 可选。要连接的 MCP 服务器。 |
| `mcpServers.transport` | `Union type` | 否 | 用于连接 MCPServer 的传输方式。联合字段 `transport` 只能是以下之一： |
| `mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | 可流式传输 HTTP 请求和响应的传输方式。 |
| `mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | 可选：如需使用，用于认证请求头、超时等设置的字段。 |
| `mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | 常规操作的 HTTP 超时时间。 |
| `mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | SSE 读取操作的超时时间。 |
| `mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | 传输关闭时是否关闭客户端会话。 |
| `mcpServers.name` | `string` | 否 | MCPServer 名称。 |
| `googleMaps` | `GoogleMaps` | 否 | 可选。允许使用与用户查询相关的地理空间上下文为依据来生成模型响应的工具。 |
| `googleMaps.enableWidget` | `boolean` | 否 | 可选。是否在响应的 GroundingMetadata 中返回微件上下文令牌。开发者可以使用该微件上下文令牌渲染 Google 地图微件，展示与模型在响应中引用的地点相关的地理空间上下文。 |
