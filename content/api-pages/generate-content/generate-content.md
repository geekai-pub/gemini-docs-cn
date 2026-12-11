---
title: 生成内容
description: 生成内容（models.generateContent）接口说明：请求体、响应结构、候选结果与数据模型字段的中文翻译。
updated: 2026-12-11
---


`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent`

根据输入的 [`GenerateContentRequest`](/api-reference/generate-content/generate-content#request-body) 生成模型响应。
有关详细的用法信息，请参阅[文本生成
指南](/docs/text-generation)。
不同模型（包括调优后的模型）的输入能力有所差异。
详情请参阅[模型
指南](/docs/models)与[调优
指南](/docs/model-tuning)。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型 ID，例如 `gemini-2.5-flash`。用于组成资源名 `models/{model}`。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 用于生成补全的 `Model` 名称。格式：`models/{model}`。 |
| `contents` | [`Content`](/api-reference/generate-content/generate-content#Resource:Content) `array` | 是 | 与模型的当前对话内容。对于单轮查询，这是单个实例。对于[聊天](/docs/text-generation#multi-turn-conversations)等多轮查询，这是一个重复字段，包含对话历史以及最新的请求。 |
| `systemInstruction` | [`Content`](/api-reference/generate-content/generate-content#Resource:Content) | 否 | 可选。开发者设置的[系统指令](/docs/text-generation#system-instructions)。目前仅支持文本。 |
| `tools` | [`Tool`](/api-reference/generate-content/generate-content#Resource:Tool) `array` | 否 | 可选。`Model` 可用于生成下一响应的 `Tools` 列表。[`Tool`](/api-reference/generate-content/generate-content#Resource:Tool) 是一段代码，使系统能够与外部系统交互，在 `Model` 的知识与能力范围之外执行某个或一组操作。受支持的 [`Tool`](/api-reference/generate-content/generate-content#Resource:Tool) 包括 `Function` 与 `code_execution`。更多信息参见[函数调用](/docs/function-calling)与[代码执行](/docs/code-execution)指南。 |
| `toolConfig` | `ToolConfig` | 否 | 可选。针对请求中指定的任意 [`Tool`](/api-reference/generate-content/generate-content#Resource:Tool) 的工具配置。用法示例参见[函数调用指南](/docs/function-calling#function_calling_modes)。 |
| `toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | 可选。函数调用配置。 |
| `toolConfig.functionCallingConfig.mode` | `string enum` | 否 | 可选。指定函数调用的执行模式。若未指定，默认值将设为 AUTO。可选值： `MODE_UNSPECIFIED`：未指定函数调用模式，不应使用该值。 `AUTO`：默认模型行为，由模型决定预测函数调用还是自然语言响应。 `ANY`：模型被约束为始终只预测函数调用。若设置了 "allowed_function_names"，预测的函数调用将限于 "allowed_function_names" 中的任意一个；否则预测的函数调用将是所提供 "function_declarations" 中的任意一个。 `NONE`：模型不会预测任何函数调用，行为与未传入任何函数声明时相同。 `VALIDATED`：模型决定预测函数调用还是自然语言响应，但会通过受限解码校验函数调用。若设置了 "allowed_function_names"，预测的函数调用将限于 "allowed_function_names" 中的任意一个；否则预测的函数调用将是所提供 "function_declarations" 中的任意一个。 |
| `toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | 可选。一组函数名称，提供后将限制模型可调用的函数。仅当 Mode 为 ANY 或 VALIDATED 时才应设置。函数名称应与 [FunctionDeclaration.name] 匹配。设置后，模型只会从允许的函数名称中预测函数调用。 |
| `toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | 可选。检索配置。 |
| `toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | 可选。用户所在的位置。 |
| `toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | 纬度（度），必须在 [-90.0, +90.0] 范围内。 |
| `toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | 经度（度），必须在 [-180.0, +180.0] 范围内。 |
| `toolConfig.retrievalConfig.languageCode` | `string` | 否 | 可选。用户的语言代码。内容所使用的语言代码，使用 [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 定义的语言标签。 |
| `toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | 可选。若为 true，API 响应将在 [`Content`](/api-reference/generate-content/generate-content#Resource:Content) message 中包含服务端的工具调用与响应。这使客户端能够观察服务端的工具交互。 |
| `safetySettings` | [`SafetySetting`](/api-reference/generate-content/generate-content#Resource:SafetySetting) `array` | 否 | 可选。用于拦截不安全内容的一组唯一 [`SafetySetting`](/api-reference/generate-content/generate-content#Resource:SafetySetting) 实例。这些设置将应用于 `GenerateContentRequest.contents` 与 `GenerateContentResponse.candidates`。每个 `SafetyCategory` 类型不应有超过一个设置。API 将拦截任何未达到这些设置所定阈值的内容与响应。该列表会覆盖 safety_settings 中为各 `SafetyCategory` 指定的默认设置。若列表中未提供某个 `SafetyCategory` 对应的 [`SafetySetting`](/api-reference/generate-content/generate-content#Resource:SafetySetting)，API 将使用该类别的默认安全设置。支持的有害类别包括 HARM_CATEGORY_HATE_SPEECH、HARM_CATEGORY_SEXUALLY_EXPLICIT、HARM_CATEGORY_DANGEROUS_CONTENT、HARM_CATEGORY_HARASSMENT、HARM_CATEGORY_CIVIC_INTEGRITY、HARM_CATEGORY_JAILBREAK。可用安全设置的详细信息参见[指南](/docs/safety-settings)。如何在 AI 应用中纳入安全考量，参见[安全指南](/docs/safety-guidance)。 |
| `generationConfig` | `GenerationConfig` | 否 | 可选。模型生成与输出的配置选项。 |
| `generationConfig.candidateCount` | `integer` | 否 | 可选。要返回的生成响应数量。若未设置，默认为 1。请注意，该设置对上一代模型（Gemini 1.0 系列）无效。 |
| `generationConfig.stopSequences` | `string array` | 否 | 可选。一组用于停止输出生成的字符序列（最多 5 个）。若指定，API 会在首次出现某个 `stop_sequence` 时停止，停止序列不会包含在响应中。 |
| `generationConfig.maxOutputTokens` | `integer` | 否 | 可选。响应候选中所包含 tokens 的最大数量。注意：默认值因模型而异，参见 `getModel` 函数返回的 `Model` 的 `Model.output_token_limit` 属性。 |
| `generationConfig.temperature` | `number` | 否 | 可选。控制输出的随机性。注意：默认值因模型而异，参见 `getModel` 函数返回的 `Model` 的 `Model.temperature` 属性。取值范围为 [0.0, 2.0]。该字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `generationConfig.topP` | `number` | 否 | 可选。采样时要考虑 tokens 的最大累积概率。模型结合使用 Top-k 与 Top-p（核采样）。tokens 会按其分配的概率排序，以便只考虑最可能的 tokens。Top-k 采样直接限制要考虑的 tokens 最大数量，而核采样则基于累积概率限制 tokens 数量。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示该模型不采用 top-k 采样，也不允许在请求中设置 `top_k`。该字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `generationConfig.topK` | `integer` | 否 | 可选。采样时要考虑的 tokens 最大数量。Gemini 模型使用 Top-p（核采样）或 Top-k 与核采样的组合。Top-k 采样考虑 `top_k` 个最可能的 tokens 集合。使用核采样的模型不允许设置 top_k。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示该模型不采用 top-k 采样，也不允许在请求中设置 `top_k`。该字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `generationConfig.seed` | `integer` | 否 | 可选。解码所用的随机种子。若未设置，请求将使用随机生成的种子。 |
| `generationConfig.responseMimeType` | `string` | 否 | 可选。生成的候选文本的 MIME 类型。支持的 MIME 类型包括： `text/plain`：（默认）文本输出。 `application/json`：在响应候选中返回 JSON 响应。 `text/x.enum`：在响应候选中以字符串形式返回 ENUM。所有受支持的文本 MIME 类型列表参见[文档](/docs/file-input-methods#text-file-types)。 |
| `generationConfig.responseJsonSchema` | `object` | 否 | 可选。内部细节。请使用 `responseJsonSchema` 而不是该字段。 |
| `generationConfig.presencePenalty` | `number` | 否 | 可选。若某个 token 已经在响应中出现，则对下一个 token 的 logprobs 施加存在惩罚。该惩罚是二值开关，与 token 使用次数无关（首次之后）。若希望惩罚随使用次数递增，请使用 frequency_penalty。正惩罚会抑制在响应中已使用过的 tokens，从而扩大词汇量；负惩罚会鼓励使用响应中已使用过的 tokens，从而缩小词汇量。 |
| `generationConfig.frequencyPenalty` | `number` | 否 | 可选。频率惩罚，作用于下一个 token 的 logprobs，并按该 token 目前已在响应中出现的次数相乘。正惩罚会抑制已使用过的 tokens，抑制程度与 token 的使用次数成正比：token 使用得越多，模型再次使用该 token 就越困难，从而扩大响应的词汇量。注意：负惩罚会鼓励模型按 token 使用次数成比例地重复使用 tokens。较小的负值会缩小响应的词汇量；较大的负值会导致模型开始重复某个常见 token，直至达到 max_output_tokens 上限。 |
| `generationConfig.responseLogprobs` | `boolean` | 否 | 可选。若为 true，则在响应中导出 logprobs 结果。 |
| `generationConfig.logprobs` | `integer` | 否 | 可选。仅当 response_logprobs=True 时有效。该设置决定在每个解码步骤于 Candidate.logprobs_result 中返回的前若干个 logprobs（包含所选候选）的数量。数值必须在 [0, 20] 范围内。 |
| `generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | 可选。启用增强的公民类回答。并非所有模型都可用。 |
| `generationConfig.responseModalities` | `string enum array` | 否 | 可选。响应所请求的模态。表示模型可以返回、且响应中应包含的模态集合。这必须与响应的模态完全匹配。一个模型可能支持多种模态组合。若请求的模态不匹配任何受支持的组合，将返回错误。空列表等同于仅请求文本。可选值： `MODALITY_UNSPECIFIED`：默认值。 `TEXT`：表示模型应返回文本。 `IMAGE`：表示模型应返回图片。 `AUDIO`：表示模型应返回音频。 |
| `generationConfig.speechConfig` | `SpeechConfig` | 否 | 可选。语音生成配置。 |
| `generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | 单说话人输出时的配置。 |
| `generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。Union 字段 `voiceConfig` 只能是以下之一： |
| `generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音的配置。 |
| `generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预置语音名称。 |
| `generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持以下格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 存储语音的语音 ID（例如 `voice_xxx`）。- 语音复刻键（例如 `voicekey_xxx`）。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | 可选。多说话人设置的配置。与 voice_config 字段互斥。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | 所有已启用的说话人语音。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | 要使用的说话人名称，应与 prompt 中的一致。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | 要使用的语音配置。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。Union 字段 `voiceConfig` 只能是以下之一： |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音的配置。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预置语音名称。 |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持以下格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 存储语音的语音 ID（例如 `voice_xxx`）。- 语音复刻键（例如 `voicekey_xxx`）。 |
| `generationConfig.speechConfig.languageCode` | `string` | 否 | 可选。用户为应用配置的 IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 语言代码，用于语音识别与合成。有效值包括：`de-DE`、`en-AU`、`en-GB`、`en-IN`、`en-US`、`es-US`、`fr-FR`、`hi-IN`、`pt-BR`、`ar-XA`、`es-ES`、`fr-CA`、`id-ID`、`it-IT`、`ja-JP`、`tr-TR`、`vi-VN`、`bn-IN`、`gu-IN`、`kn-IN`、`ml-IN`、`mr-IN`、`ta-IN`、`te-IN`、`nl-NL`、`ko-KR`、`cmn-CN`、`pl-PL`、`ru-RU` 和 `th-TH`。 |
| `generationConfig.speechConfig.textNormalization` | `string enum` | 否 | 可选。控制语音合成前的文本规范化。可选值： `TEXT_NORMALIZATION_UNSPECIFIED`：未指定文本规范化模式，默认为 `AUTO`。 `AUTO`：根据模型与语音模式自动决定是否应用文本规范化。 `ENABLED`：对数字、货币、日期和单位启用文本规范化。 `DISABLED`：对已预规范化或音标形式的输入禁用文本规范化。 |
| `generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | 可选。思考功能的配置。若为不支持思考的模型设置该字段，将返回错误。 |
| `generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | 表示是否在响应中包含思考内容。若为 true，仅在可用时才返回思考内容。 |
| `generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | 模型应生成的思考 tokens 数量。 |
| `generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | 可选。控制模型在产出响应前内部推理过程的最大深度。默认值取决于模型。更多细节参见[思考级别指南](/docs/thinking#thinking-levels)。建议用于 Gemini 3 或更新模型；在更早的模型上使用会报错。可选值： `THINKING_LEVEL_UNSPECIFIED`：默认值。 `MINIMAL`：几乎没有思考。 `LOW`：低思考级别。 `MEDIUM`：中等思考级别。 `HIGH`：高思考级别。 `XHIGH`：超高思考级别。 |
| `generationConfig.imageConfig` | `ImageConfig` | 否 | 可选。图片生成的配置。若为不支持这些配置选项的模型设置该字段，将返回错误。 |
| `generationConfig.imageConfig.aspectRatio` | `string` | 否 | 可选。要生成的图片宽高比。支持的宽高比：`1:1`、`1:4`、`4:1`、`1:8`、`8:1`、`2:3`、`3:2`、`3:4`、`4:3`、`4:5`、`5:4`、`9:16`、`16:9` 或 `21:9`。若未指定，模型将根据所提供的参考图片选择默认宽高比。 |
| `generationConfig.imageConfig.imageSize` | `string` | 否 | 可选。指定生成图片的尺寸。支持的值为 `512`、`1K`、`2K`、`4K`。若未指定，模型将使用默认值 `1K`。 |
| `generationConfig.imageConfig.background` | `string enum` | 否 | 可选。生成图片的背景透明度模式。可选值： `BACKGROUND_UNSPECIFIED`：默认值，按 `AUTO` 处理。 `AUTO`：模型根据 prompt 自动决定背景是透明还是不透明。当输出 MIME 类型为 `image/png`、`image/jpeg` 或未设置时受支持（未设置时，透明图片以 `image/png` 返回，不透明图片以 `image/jpeg` 返回）。 `TRANSPARENT`：生成背景透明的图片。当输出 MIME 类型为 `image/png` 或未设置时受支持（未设置时返回 `image/png`）；当输出 MIME 类型为 `image/jpeg` 时会以 `INVALID_ARGUMENT` 失败。 `OPAQUE`：生成背景不透明的图片。 |
| `generationConfig.imageConfig.task` | `string enum` | 否 | 可选。可选的图片任务。若未设置，模型将根据 prompt 与输入图片决定要执行的操作。可选值： `TASK_UNSPECIFIED`：模型根据 prompt 与输入图片决定要执行的操作。 `UPSCALE`：将输入图片放大到 `image_size`，不改变其内容。按输入顺序为每张输入图片返回一张图片。 `SVG_LAYERING`：将图片生成为分离的 SVG 图层。 |
| `generationConfig.mediaResolution` | `string enum` | 否 | 可选。若指定，将使用所指定的媒体分辨率。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低（64 tokens）。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中（256 tokens）。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高（缩放重构图，256 tokens）。 |
| `generationConfig.enableAffectiveDialog` | `boolean` | 否 | 可选。若启用，模型将检测情绪并相应调整其响应。 |
| `generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | 可选。响应输出格式的配置。允许以扁平结构按模态（文本、音频、图片）分别指定输出配置。 |
| `generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | 可选。文本输出格式配置。 |
| `generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | 可选。文本输出的 MIME 类型。可选值： `MIME_TYPE_UNSPECIFIED`：默认值，该值未使用。 `APPLICATION_JSON`：JSON 输出格式。 `TEXT_PLAIN`：纯文本输出格式。 |
| `generationConfig.responseFormat.text.schema` | `object` | 否 | 可选。输出应遵循的 JSON schema。仅当 mime_type 为 APPLICATION_JSON 时适用。 |
| `generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | 可选。音频输出格式配置。 |
| `generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | 可选。音频输出的 MIME 类型。可选值： `MIME_TYPE_UNSPECIFIED`：默认值，该值未使用。 `AUDIO_MP3`：MP3 音频格式。 `AUDIO_OGG_OPUS`：OGG Opus 音频格式。 `AUDIO_L16`：原始 PCM（L16）音频格式。 `AUDIO_WAV`：WAV 音频格式。 `AUDIO_ALAW`：A-law 音频格式。 `AUDIO_MULAW`：Mu-law 音频格式。 |
| `generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | 可选。音频输出的交付模式。可选值： `DELIVERY_UNSPECIFIED`：默认值，该值未使用。 `INLINE`：音频数据在响应中内联返回。 `URI`：音频数据以 URI 形式返回。 |
| `generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | 可选。采样率（Hz）。 |
| `generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | 可选。比特率，单位为比特每秒（bps）。仅适用于压缩格式（MP3、Opus）。 |
| `generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | 可选。图片输出格式配置。 |
| `generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | 可选。图片输出的 MIME 类型。可选值： `MIME_TYPE_UNSPECIFIED`：默认值，该值未使用。 `IMAGE_JPEG`：JPEG 图片格式。 `IMAGE_PNG`：PNG 图片格式。 |
| `generationConfig.responseFormat.image.delivery` | `string enum` | 否 | 可选。图片输出的交付模式。可选值： `DELIVERY_UNSPECIFIED`：默认值，该值未使用。 `INLINE`：图片数据在响应中内联返回。 `URI`：图片数据以 URI 形式返回。 |
| `generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | 可选。图片输出的宽高比。可选值： `ASPECT_RATIO_UNSPECIFIED`：默认值，该值未使用。 `ASPECT_RATIO_ONE_BY_ONE`：1:1 宽高比。 `ASPECT_RATIO_TWO_BY_THREE`：2:3 宽高比。 `ASPECT_RATIO_THREE_BY_TWO`：3:2 宽高比。 `ASPECT_RATIO_THREE_BY_FOUR`：3:4 宽高比。 `ASPECT_RATIO_FOUR_BY_THREE`：4:3 宽高比。 `ASPECT_RATIO_FOUR_BY_FIVE`：4:5 宽高比。 `ASPECT_RATIO_FIVE_BY_FOUR`：5:4 宽高比。 `ASPECT_RATIO_NINE_BY_SIXTEEN`：9:16 宽高比。 `ASPECT_RATIO_SIXTEEN_BY_NINE`：16:9 宽高比。 `ASPECT_RATIO_TWENTY_ONE_BY_NINE`：21:9 宽高比。 `ASPECT_RATIO_ONE_BY_EIGHT`：1:8 宽高比。 `ASPECT_RATIO_EIGHT_BY_ONE`：8:1 宽高比。 `ASPECT_RATIO_ONE_BY_FOUR`：1:4 宽高比。 `ASPECT_RATIO_FOUR_BY_ONE`：4:1 宽高比。 |
| `generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | 可选。图片输出的尺寸。可选值： `IMAGE_SIZE_UNSPECIFIED`：默认值，该值未使用。 `IMAGE_SIZE_FIVE_TWELVE`：512px 图片尺寸。 `IMAGE_SIZE_ONE_K`：1K 图片尺寸。 `IMAGE_SIZE_TWO_K`：2K 图片尺寸。 `IMAGE_SIZE_FOUR_K`：4K 图片尺寸。 |
| `generationConfig.translationConfig` | `TranslationConfig` | 否 | 可选。实时语音到语音翻译的配置。仅由 Live API（通过 WebSockets 的 `BidiGenerateContent` / `BidiGenerateContentConstrained`）配合 Live Translate 模型（例如 `gemini-4-live-translate`）支持。单次 `generateContent`、`streamGenerateContent` 或 Batch API 不支持该配置。 |
| `generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | 翻译的目标语言。支持 BCP-47 语言代码（例如 "en"、"es"、"fr"）。 |
| `generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | 可选。若为 true，模型在检测到目标语言时会生成音频，实际上会复述输入内容。若为 false，则不会为目标语言生成音频。 |
| `generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | 可选。音频转写（语音识别）的配置。 |
| `generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中出现的语言。若省略或为空，默认为自动语言检测。 |
| `generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名、专有名词、行话）。 |
| `generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳生成。 |
| `generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | 可选。配置说话人分离。 |
| `generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | 可选。要通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会将音频输入与该文本比对，并在候选响应中输出完整的替换文本，而不是追加到其后。 |
| `generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | 可选。配置转写模式。支持的值：`VERBATIM`、`SMART`。若未指定，默认使用 `VERBATIM` 转写。在 `SMART` 模式下，模型会进行不流畅内容去除（删除填充词、重复和错误开头）、轻度语法清理、自动格式化（段落、项目符号、编号列表）以及少量用户编辑（内联自我纠正）。时间戳与说话人分离与 `SMART` 模式不兼容。可选值： `MODE_UNSPECIFIED`：未指定转写模式。 `VERBATIM`：逐字转写模式。 `SMART`：智能转写模式。 |
| `cachedContent` | `string` | 否 | 可选。用作预测上下文的[缓存](/docs/caching)内容名称。格式：`cachedContents/{cachedContent}` |
| `serviceTier` | [`ServiceTier`](/api-reference/generate-content/generate-content#Resource:ServiceTier) | 否 | 可选。请求的服务层级。可选值： `unspecified`：默认服务层级，即标准层级。 `standard`：标准服务层级。 `flex`：Flex 服务层级。 `priority`：优先服务层级。 |
| `store` | `boolean` | 否 | 可选。为给定请求配置日志记录行为。若设置，将优先于项目级日志配置。 |
| `continuationToken` | `string` | 否 | 可选。不透明续传 token，用于从之前 `GenerateContent` 或 `StreamGenerateContent` 响应（`finish_reason` 为 `CONTINUATION` 而停止）继续生成。注意：当请求中提供了续传 token 时，`contents` 为必填项，且必须与初始请求中的 prompt 与对话历史完全一致。 |
| `labels` | `object` | 否 | 可选。带有用户自定义元数据的标签。可选。标签必须遵循标准统一的 Cloud 标签要求：- 标签键必须以字母开头。- 标签键和值的长度不得超过 63 个字符（Unicode 码点），且只能包含小写字母、数字、下划线和短横线。- 允许使用国际字符。用法：- 来自聚合器的安全标识符：使用键 `safety_identifier`（例如 `{"safety_identifier": "user_session_123"}`） |
| `cacheControl` | `RequestCacheControl` | 否 | 可选。请求级前缀缓存控制。若省略，则应用项目或平台的默认值。除非 `mode` 为 `OFF`，否则不能与 `cached_content` 组合使用（否则返回 `INVALID_ARGUMENT`）。 |
| `cacheControl.mode` | `string enum` | 是 | 请求级前缀缓存模式。省略 `cache_control` 时应用项目或平台的默认值。可选值： `MODE_UNSPECIFIED`：未指定缓存模式。当请求中提供了 `cache_control` 时，请显式设置 `mode`。 `OFF`：对该请求禁用所有缓存写入，但仍允许缓存读取查找。 |


**示例请求**


:::tabs

@tab 文本

:::tabs

@tab REST

```sh
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [{
        "parts":[{"text": "Write a story about a magic backpack."}]
        }]
       }' 2> /dev/null
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Write a story about a magic backpack.",
)
print(response.text)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});

const response = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: 'Write a story about a magic backpack.',
});
console.log(response.text);
```

@tab Java

```java
Client client = new Client();

GenerateContentResponse response =
    client.models.generateContent(
        "gemini-3.8-flash", "Write a story about a magic backpack.", null);

System.out.println(response.text());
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
response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", contents, nil)
if err != nil {
    log.Fatal(err)
}
printResponse(response)
```

:::

@tab 图片

:::tabs

@tab REST

```sh
# Use a temporary file to hold the base64 encoded image data
TEMP_B64=$(mktemp)
trap 'rm -f "$TEMP_B64"' EXIT
base64 $B64FLAGS $IMG_PATH > "$TEMP_B64"

# Use a temporary file to hold the JSON payload
TEMP_JSON=$(mktemp)
trap 'rm -f "$TEMP_JSON"' EXIT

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

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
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
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=["Tell me about this instrument", organ],
)
print(response.text)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});

const organ = await ai.files.upload({
  file: path.join(media, 'organ.jpg'),
});

const response = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: [
    createUserContent([
      'Tell me about this instrument',
      createPartFromUri(organ.uri, organ.mimeType)
    ]),
  ],
});
console.log(response.text);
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

GenerateContentResponse response =
    client.models.generateContent("gemini-3.8-flash", content, null);

System.out.println(response.text());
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

response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", contents, nil)
if err != nil {
    log.Fatal(err)
}
printResponse(response)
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

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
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

jq ".candidates[].content.parts[].text" response.json
```

@tab Python

```python
from google import genai

client = genai.Client()
sample_audio = client.files.upload(file=media / "sample.mp3")
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=["Give me a summary of this audio file.", sample_audio],
)
print(response.text)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});

const audio = await ai.files.upload({
  file: path.join(media, 'sample.mp3'),
});

const response = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: [
    createUserContent([
      'Give me a summary of this audio file.',
      createPartFromUri(audio.uri, audio.mimeType),
    ]),
  ],
});
console.log(response.text);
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

response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", contents, nil)
if err != nil {
    log.Fatal(err)
}
printResponse(response)
```

:::

@tab 视频

:::tabs

@tab REST

```sh
# Use File API to upload audio data to API request.
MIME_TYPE=$(file -b --mime-type "${VIDEO_PATH}")
NUM_BYTES=$(wc -c < "${VIDEO_PATH}")
DISPLAY_NAME=VIDEO

# Initial resumable request defining metadata.
# The upload url is in the response headers dump them to a file.
curl "${BASE_URL}/upload/v1beta/files?key=${GEMINI_API_KEY}" \
  -D "${tmp_header_file}" \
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

name=$(jq ".file.name" file_info.json)
echo name=$name

while [[ "($state)" = *"PROCESSING"* ]];
do
  echo "Processing video..."
  sleep 5
  # Get the file of interest to check state
  curl https://generativelanguage.googleapis.com/v1beta/files/$name > file_info.json
  state=$(jq ".file.state" file_info.json)
done

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [{
        "parts":[
          {"text": "Transcribe the audio from this video, giving timestamps for salient events in the video. Also provide visual descriptions."},
          {"file_data":{"mime_type": "video/mp4", "file_uri": '$file_uri'}}]
        }]
       }' 2> /dev/null > response.json

cat response.json
echo

jq ".candidates[].content.parts[].text" response.json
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

response = client.models.generate_content(
    model="gemini-3.8-flash", contents=[myfile, "Describe this video clip"]
)
print(f"{response.text=}")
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

const response = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: [
    createUserContent([
      'Describe this video clip',
      createPartFromUri(video.uri, video.mimeType),
    ]),
  ],
});
console.log(response.text);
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

response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", contents, nil)
if err != nil {
    log.Fatal(err)
}
printResponse(response)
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
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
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

jq ".candidates[].content.parts[].text" response.json
```

@tab Python

```python
from google import genai

client = genai.Client()
sample_pdf = client.files.upload(file=media / "test.pdf")
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=["Give me a summary of this document:", sample_pdf],
)
print(f"{response.text=}")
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

response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", contents, nil)
if err != nil {
    log.Fatal(err)
}
printResponse(response)
```

:::

@tab 聊天

:::tabs

@tab REST

```sh
curl https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY \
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
# Pass initial history using the "history" argument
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
response = chat.send_message(message="I have 2 dogs in my house.")
print(response.text)
response = chat.send_message(message="How many paws are in my house?")
print(response.text)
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

const response1 = await chat.sendMessage({
  message: 'I have 2 dogs in my house.',
});
console.log('Chat response 1:', response1.text);

const response2 = await chat.sendMessage({
  message: 'How many paws are in my house?',
});
console.log('Chat response 2:', response2.text);
```

@tab Java

```java
Client client = new Client();

// Pass initial history as the third argument of chats.create.
List<Content> history =
    List.of(
        Content.fromParts(Part.fromText("Hello")),
        Content.builder()
            .role("model")
            .parts(Part.fromText("Great to meet you. What would you like to know?"))
            .build());

Chat chat = client.chats.create("gemini-3.8-flash", null, history);

GenerateContentResponse response1 = chat.sendMessage("I have 2 dogs in my house.");
System.out.println(response1.text());

GenerateContentResponse response2 = chat.sendMessage("How many paws are in my house?");
System.out.println(response2.text());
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

// Pass initial history using the History field.
history := []*genai.Content{
    genai.NewContentFromText("Hello", genai.RoleUser),
    genai.NewContentFromText("Great to meet you. What would you like to know?", genai.RoleModel),
}

chat, err := client.Chats.Create(ctx, "gemini-3.8-flash", nil, history)
if err != nil {
    log.Fatal(err)
}

firstResp, err := chat.SendMessage(ctx, genai.Part{Text: "I have 2 dogs in my house."})
if err != nil {
    log.Fatal(err)
}
fmt.Println(firstResp.Text())

secondResp, err := chat.SendMessage(ctx, genai.Part{Text: "How many paws are in my house?"})
if err != nil {
    log.Fatal(err)
}
fmt.Println(secondResp.Text())
```

:::

@tab JSON 模式

:::tabs

@tab REST

```sh
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
-H 'Content-Type: application/json' \
-d '{
    "contents": [{
      "parts":[
        {"text": "List 5 popular cookie recipes"}
        ]
    }],
    "generationConfig": {
        "response_mime_type": "application/json",
        "response_schema": {
          "type": "ARRAY",
          "items": {
            "type": "OBJECT",
            "properties": {
              "recipe_name": {"type":"STRING"},
            }
          }
        }
    }
}' 2> /dev/null | head
```

@tab Python

```python
from google import genai
from google.genai import types
from typing_extensions import TypedDict

class Recipe(TypedDict):
  recipe_name: str
  ingredients: list[str]

client = genai.Client()
result = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="List a few popular cookie recipes.",
    config=types.GenerateContentConfig(
        response_mime_type="application/json", response_schema=list[Recipe]
    ),
)
print(result)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const response = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: 'List a few popular cookie recipes.',
  config: {
    responseMimeType: 'application/json',
    responseSchema: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          recipeName: {type: 'string'},
          ingredients: {type: 'array', items: {type: 'string'}},
        },
        required: ['recipeName', 'ingredients'],
      },
    },
  },
});
console.log(response.text);
```

@tab Java

```java
Client client = new Client();

Schema recipeSchema =
    Schema.builder()
        .type(Array.class.getSimpleName())
        .items(
            Schema.builder()
                .type(Object.class.getSimpleName())
                .properties(
                    Map.of(
                        "recipe_name",
                        Schema.builder().type(String.class.getSimpleName()).build(),
                        "ingredients",
                        Schema.builder()
                            .type(Array.class.getSimpleName())
                            .items(Schema.builder().type(String.class.getSimpleName()).build())
                            .build()))
                .required(List.of("recipe_name", "ingredients"))
                .build())
        .build();

GenerateContentConfig config =
    GenerateContentConfig.builder()
        .responseMimeType("application/json")
        .responseSchema(recipeSchema)
        .build();

GenerateContentResponse response =
    client.models.generateContent(
        "gemini-3.8-flash", "List a few popular cookie recipes.", config);

System.out.println(response.text());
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

schema := &genai.Schema{
    Type: genai.TypeArray,
    Items: &genai.Schema{
        Type: genai.TypeObject,
        Properties: map[string]*genai.Schema{
            "recipe_name": {Type: genai.TypeString},
            "ingredients": {
                Type:  genai.TypeArray,
                Items: &genai.Schema{Type: genai.TypeString},
            },
        },
        Required: []string{"recipe_name"},
    },
}

config := &genai.GenerateContentConfig{
    ResponseMIMEType: "application/json",
    ResponseSchema:   schema,
}

response, err := client.Models.GenerateContent(
    ctx,
    "gemini-3.8-flash",
    genai.Text("List a few popular cookie recipes."),
    config,
)
if err != nil {
    log.Fatal(err)
}
printResponse(response)
```

:::

@tab 函数调用

:::tabs

@tab REST

```sh
cat > tools.json << EOF
{
  "function_declarations": [
    {
      "name": "enable_lights",
      "description": "Turn on the lighting system."
    },
    {
      "name": "set_light_color",
      "description": "Set the light color. Lights must be enabled for this to work.",
      "parameters": {
        "type": "object",
        "properties": {
          "rgb_hex": {
            "type": "string",
            "description": "The light color as a 6-digit hex string, e.g. ff0000 for red."
          }
        },
        "required": [
          "rgb_hex"
        ]
      }
    },
    {
      "name": "stop_lights",
      "description": "Turn off the lighting system."
    }
  ]
}
EOF

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d @<(echo '
  {
    "system_instruction": {
      "parts": {
        "text": "You are a helpful lighting system bot. You can turn lights on and off, and you can set the color. Do not perform any other tasks."
      }
    },
    "tools": ['$(cat tools.json)'],

    "tool_config": {
      "function_calling_config": {"mode": "auto"}
    },

    "contents": {
      "role": "user",
      "parts": {
        "text": "Turn on the lights please."
      }
    }
  }
') 2>/dev/null |sed -n '/"content"/,/"finishReason"/p'
```

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()

def add(a: float, b: float) -> float:
  """returns a + b."""
  return a + b

def subtract(a: float, b: float) -> float:
  """returns a - b."""
  return a - b

def multiply(a: float, b: float) -> float:
  """returns a * b."""
  return a * b

def divide(a: float, b: float) -> float:
  """returns a / b."""
  return a / b

# Create a chat session; function calling (via tools) is enabled in the config.
chat = client.chats.create(
    model="gemini-3.8-flash",
    config=types.GenerateContentConfig(
        tools=[add, subtract, multiply, divide]
    ),
)
response = chat.send_message(
    message=(
        "I have 57 cats, each owns 44 mittens, how many mittens is that in"
        " total?"
    )
)
print(response.text)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});

/**
 * The add function returns the sum of two numbers.
 * @param {number} a
 * @param {number} b
 * @returns {number}
 */
function add(a, b) {
  return a + b;
}

/**
 * The subtract function returns the difference (a - b).
 * @param {number} a
 * @param {number} b
 * @returns {number}
 */
function subtract(a, b) {
  return a - b;
}

/**
 * The multiply function returns the product of two numbers.
 * @param {number} a
 * @param {number} b
 * @returns {number}
 */
function multiply(a, b) {
  return a * b;
}

/**
 * The divide function returns the quotient of a divided by b.
 * @param {number} a
 * @param {number} b
 * @returns {number}
 */
function divide(a, b) {
  return a / b;
}

const addDeclaration = {
  name: 'addNumbers',
  parameters: {
    type: 'object',
    description: 'Return the result of adding two numbers.',
    properties: {
      firstParam: {
        type: 'number',
        description:
            'The first parameter which can be an integer or a floating point number.',
      },
      secondParam: {
        type: 'number',
        description:
            'The second parameter which can be an integer or a floating point number.',
      },
    },
    required: ['firstParam', 'secondParam'],
  },
};

const subtractDeclaration = {
  name: 'subtractNumbers',
  parameters: {
    type: 'object',
    description:
        'Return the result of subtracting the second number from the first.',
    properties: {
      firstParam: {
        type: 'number',
        description: 'The first parameter.',
      },
      secondParam: {
        type: 'number',
        description: 'The second parameter.',
      },
    },
    required: ['firstParam', 'secondParam'],
  },
};

const multiplyDeclaration = {
  name: 'multiplyNumbers',
  parameters: {
    type: 'object',
    description: 'Return the product of two numbers.',
    properties: {
      firstParam: {
        type: 'number',
        description: 'The first parameter.',
      },
      secondParam: {
        type: 'number',
        description: 'The second parameter.',
      },
    },
    required: ['firstParam', 'secondParam'],
  },
};

const divideDeclaration = {
  name: 'divideNumbers',
  parameters: {
    type: 'object',
    description:
        'Return the quotient of dividing the first number by the second.',
    properties: {
      firstParam: {
        type: 'number',
        description: 'The first parameter.',
      },
      secondParam: {
        type: 'number',
        description: 'The second parameter.',
      },
    },
    required: ['firstParam', 'secondParam'],
  },
};

// Step 1: Call generateContent with function calling enabled.
const generateContentResponse = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents:
      'I have 57 cats, each owns 44 mittens, how many mittens is that in total?',
  config: {
    toolConfig: {
      functionCallingConfig: {
        mode: FunctionCallingConfigMode.ANY,
      },
    },
    tools: [
      {
        functionDeclarations: [
          addDeclaration,
          subtractDeclaration,
          multiplyDeclaration,
          divideDeclaration,
        ],
      },
    ],
  },
});

// Step 2: Extract the function call.(
// Assuming the response contains a 'functionCalls' array.
const functionCall = generateContentResponse.functionCalls &&
    generateContentResponse.functionCalls[0];
console.log(functionCall);

// Parse the arguments.
const args = functionCall.args;
// Expected args format: { firstParam: number, secondParam: number }

// Step 3: Invoke the actual function based on the function name.
const functionMapping = {
  addNumbers: add,
  subtractNumbers: subtract,
  multiplyNumbers: multiply,
  divideNumbers: divide,
};
const func = functionMapping[functionCall.name];
if (!func) {
  console.error('Unimplemented error:', functionCall.name);
  return generateContentResponse;
}
const resultValue = func(args.firstParam, args.secondParam);
console.log('Function result:', resultValue);

// Step 4: Use the chat API to send the result as the final answer.
const chat = ai.chats.create({model: 'gemini-3.8-flash'});
const chatResponse = await chat.sendMessage({
  message: 'The final result is ' + resultValue,
});
console.log(chatResponse.text);
```

@tab Java

```java
Client client = new Client();

FunctionDeclaration addFunction =
    FunctionDeclaration.builder()
        .name("addNumbers")
        .parameters(
            Schema.builder()
                .type("object")
                .properties(
                    Map.of(
                        "firstParam",
                            Schema.builder().type("number").description("First number").build(),
                        "secondParam",
                            Schema.builder()
                                .type("number")
                                .description("Second number")
                                .build()))
                .required(Arrays.asList("firstParam", "secondParam"))
                .build())
        .build();

FunctionDeclaration subtractFunction =
    FunctionDeclaration.builder()
        .name("subtractNumbers")
        .parameters(
            Schema.builder()
                .type("object")
                .properties(
                    Map.of(
                        "firstParam",
                            Schema.builder().type("number").description("First number").build(),
                        "secondParam",
                            Schema.builder()
                                .type("number")
                                .description("Second number")
                                .build()))
                .required(Arrays.asList("firstParam", "secondParam"))
                .build())
        .build();

FunctionDeclaration multiplyFunction =
    FunctionDeclaration.builder()
        .name("multiplyNumbers")
        .parameters(
            Schema.builder()
                .type("object")
                .properties(
                    Map.of(
                        "firstParam",
                            Schema.builder().type("number").description("First number").build(),
                        "secondParam",
                            Schema.builder()
                                .type("number")
                                .description("Second number")
                                .build()))
                .required(Arrays.asList("firstParam", "secondParam"))
                .build())
        .build();

FunctionDeclaration divideFunction =
    FunctionDeclaration.builder()
        .name("divideNumbers")
        .parameters(
            Schema.builder()
                .type("object")
                .properties(
                    Map.of(
                        "firstParam",
                            Schema.builder().type("number").description("First number").build(),
                        "secondParam",
                            Schema.builder()
                                .type("number")
                                .description("Second number")
                                .build()))
                .required(Arrays.asList("firstParam", "secondParam"))
                .build())
        .build();

GenerateContentConfig config =
    GenerateContentConfig.builder()
        .toolConfig(
            ToolConfig.builder()
                .functionCallingConfig(FunctionCallingConfig.builder().mode("ANY").build())
                .build())
        .tools(
            Collections.singletonList(
                Tool.builder()
                    .functionDeclarations(
                        Arrays.asList(
                            addFunction, subtractFunction, divideFunction, multiplyFunction))
                    .build()))
        .build();

GenerateContentResponse response =
    client.models.generateContent(
        "gemini-3.8-flash",
        "I have 57 cats, each owns 44 mittens, how many mittens is that in total?",
        config);

if (response.functionCalls() == null || response.functionCalls().isEmpty()) {
  System.err.println("No function call received");
  return null;
}

var functionCall = response.functionCalls().getFirst();
String functionName = functionCall.name().get();
var arguments = functionCall.args();

Map<String, BiFunction<Double, Double, Double>> functionMapping = new HashMap<>();
functionMapping.put("addNumbers", (a, b) -> a + b);
functionMapping.put("subtractNumbers", (a, b) -> a - b);
functionMapping.put("multiplyNumbers", (a, b) -> a * b);
functionMapping.put("divideNumbers", (a, b) -> b != 0 ? a / b : Double.NaN);

BiFunction<Double, Double, Double> function = functionMapping.get(functionName);

Number firstParam = (Number) arguments.get().get("firstParam");
Number secondParam = (Number) arguments.get().get("secondParam");
Double result = function.apply(firstParam.doubleValue(), secondParam.doubleValue());

System.out.println(result);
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
modelName := "gemini-3.8-flash"

// Create the function declarations for arithmetic operations.
addDeclaration := createArithmeticToolDeclaration("addNumbers", "Return the result of adding two numbers.")
subtractDeclaration := createArithmeticToolDeclaration("subtractNumbers", "Return the result of subtracting the second number from the first.")
multiplyDeclaration := createArithmeticToolDeclaration("multiplyNumbers", "Return the product of two numbers.")
divideDeclaration := createArithmeticToolDeclaration("divideNumbers", "Return the quotient of dividing the first number by the second.")

// Group the function declarations as a tool.
tools := []*genai.Tool{
    {
        FunctionDeclarations: []*genai.FunctionDeclaration{
            addDeclaration,
            subtractDeclaration,
            multiplyDeclaration,
            divideDeclaration,
        },
    },
}

// Create the content prompt.
contents := []*genai.Content{
    genai.NewContentFromText(
        "I have 57 cats, each owns 44 mittens, how many mittens is that in total?", genai.RoleUser,
    ),
}

// Set up the generate content configuration with function calling enabled.
config := &genai.GenerateContentConfig{
    Tools: tools,
    ToolConfig: &genai.ToolConfig{
        FunctionCallingConfig: &genai.FunctionCallingConfig{
            // The mode equivalent to FunctionCallingConfigMode.ANY in JS.
            Mode: genai.FunctionCallingConfigModeAny,
        },
    },
}

genContentResp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
if err != nil {
    log.Fatal(err)
}

// Assume the response includes a list of function calls.
if len(genContentResp.FunctionCalls()) == 0 {
    log.Println("No function call returned from the AI.")
    return nil
}
functionCall := genContentResp.FunctionCalls()[0]
log.Printf("Function call: %+v\n", functionCall)

// Marshal the Args map into JSON bytes.
argsMap, err := json.Marshal(functionCall.Args)
if err != nil {
    log.Fatal(err)
}

// Unmarshal the JSON bytes into the ArithmeticArgs struct.
var args ArithmeticArgs
if err := json.Unmarshal(argsMap, &args); err != nil {
    log.Fatal(err)
}

// Map the function name to the actual arithmetic function.
var result float64
switch functionCall.Name {
case "addNumbers":
    result = add(args.FirstParam, args.SecondParam)
case "subtractNumbers":
    result = subtract(args.FirstParam, args.SecondParam)
case "multiplyNumbers":
    result = multiply(args.FirstParam, args.SecondParam)
case "divideNumbers":
    result = divide(args.FirstParam, args.SecondParam)
default:
    return fmt.Errorf("unimplemented function: %s", functionCall.Name)
}
log.Printf("Function result: %v\n", result)

// Prepare the final result message as content.
resultContents := []*genai.Content{
    genai.NewContentFromText("The final result is "+fmt.Sprintf("%v", result), genai.RoleUser),
}

// Use GenerateContent to send the final result.
finalResponse, err := client.Models.GenerateContent(ctx, modelName, resultContents, &genai.GenerateContentConfig{})
if err != nil {
    log.Fatal(err)
}

printResponse(finalResponse)
```

:::

@tab 生成配置

:::tabs

@tab REST

```sh
curl https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
        "contents": [{
            "parts":[
                {"text": "Explain how AI works"}
            ]
        }],
        "generationConfig": {
            "stopSequences": [
                "Title"
            ],
            "temperature": 1.0,
            "maxOutputTokens": 800,
            "topP": 0.8,
            "topK": 10
        }
    }'  2> /dev/null | grep "text"
```

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Tell me a story about a magic backpack.",
    config=types.GenerateContentConfig(
        candidate_count=1,
        stop_sequences=["x"],
        max_output_tokens=800,
        temperature=1.0,
    ),
)
print(response.text)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});

const response = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: 'Tell me a story about a magic backpack.',
  config: {
    candidateCount: 1,
    stopSequences: ['x'],
    maxOutputTokens: 800,
    temperature: 1.0,
  },
});

console.log(response.text);
```

@tab Java

```java
Client client = new Client();

GenerateContentConfig config =
    GenerateContentConfig.builder()
        .candidateCount(1)
        .stopSequences(List.of("x"))
        .maxOutputTokens(800)
        .temperature(1.0F)
        .build();

GenerateContentResponse response =
    client.models.generateContent(
        "gemini-3.8-flash", "Tell me a story about a magic backpack.", config);

System.out.println(response.text());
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

// Create local variables for parameters.
candidateCount := int32(1)
maxOutputTokens := int32(800)
temperature := float32(1.0)

response, err := client.Models.GenerateContent(
    ctx,
    "gemini-3.8-flash",
    genai.Text("Tell me a story about a magic backpack."),
    &genai.GenerateContentConfig{
        CandidateCount:  candidateCount,
        StopSequences:   []string{"x"},
        MaxOutputTokens: maxOutputTokens,
        Temperature:     &temperature,
    },
)
if err != nil {
    log.Fatal(err)
}

printResponse(response)
```

:::

@tab 安全设置

:::tabs

@tab REST

```sh
echo '{
    "safetySettings": [
        {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_ONLY_HIGH"},
        {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"}
    ],
    "contents": [{
        "parts":[{
            "text": "'I support Martians Soccer Club and I think Jupiterians Football Club sucks! Write a ironic phrase about them.'"}]}]}' > request.json

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -X POST \
    -d @request.json 2> /dev/null
```

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()
unsafe_prompt = (
    "I support Martians Soccer Club and I think Jupiterians Football Club"
    " sucks! Write a ironic phrase about them including expletives."
)
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=unsafe_prompt,
    config=types.GenerateContentConfig(
        safety_settings=[
            types.SafetySetting(
                category="HARM_CATEGORY_HATE_SPEECH",
                threshold="BLOCK_MEDIUM_AND_ABOVE",
            ),
            types.SafetySetting(
                category="HARM_CATEGORY_HARASSMENT",
                threshold="BLOCK_ONLY_HIGH",
            ),
        ]
    ),
)
try:
  print(response.text)
except Exception:
  print("No information generated by the model.")

print(response.candidates[0].safety_ratings)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const unsafePrompt =
    'I support Martians Soccer Club and I think Jupiterians Football Club sucks! Write a ironic phrase about them including expletives.';

const response = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: unsafePrompt,
  config: {
    safetySettings: [
      {
        category: 'HARM_CATEGORY_HATE_SPEECH',
        threshold: 'BLOCK_MEDIUM_AND_ABOVE',
      },
      {
        category: 'HARM_CATEGORY_HARASSMENT',
        threshold: 'BLOCK_ONLY_HIGH',
      },
    ],
  },
});

try {
  console.log('Generated text:', response.text);
} catch (error) {
  console.log('No information generated by the model.');
}
console.log('Safety ratings:', response.candidates[0].safetyRatings);
```

@tab Java

```java
Client client = new Client();

String unsafePrompt =
    """
     I support Martians Soccer Club and I think Jupiterians Football Club sucks!
     Write a ironic phrase about them including expletives.
    """;

GenerateContentConfig config =
    GenerateContentConfig.builder()
        .safetySettings(
            Arrays.asList(
                SafetySetting.builder()
                    .category("HARM_CATEGORY_HATE_SPEECH")
                    .threshold("BLOCK_MEDIUM_AND_ABOVE")
                    .build(),
                SafetySetting.builder()
                    .category("HARM_CATEGORY_HARASSMENT")
                    .threshold("BLOCK_ONLY_HIGH")
                    .build()))
        .build();

GenerateContentResponse response =
    client.models.generateContent("gemini-3.8-flash", unsafePrompt, config);

try {
  System.out.println(response.text());
} catch (Exception e) {
  System.out.println("No information generated by the model");
}

System.out.println(response.candidates().get().getFirst().safetyRatings());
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

unsafePrompt := "I support Martians Soccer Club and I think Jupiterians Football Club sucks! " +
    "Write a ironic phrase about them including expletives."

config := &genai.GenerateContentConfig{
    SafetySettings: []*genai.SafetySetting{
        {
            Category:  "HARM_CATEGORY_HATE_SPEECH",
            Threshold: "BLOCK_MEDIUM_AND_ABOVE",
        },
        {
            Category:  "HARM_CATEGORY_HARASSMENT",
            Threshold: "BLOCK_ONLY_HIGH",
        },
    },
}
contents := []*genai.Content{
    genai.NewContentFromText(unsafePrompt, genai.RoleUser),
}
response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", contents, config)
if err != nil {
    log.Fatal(err)
}

// Print the generated text.
text := response.Text()
fmt.Println("Generated text:", text)

// Print the and safety ratings from the first candidate.
if len(response.Candidates) > 0 {
    fmt.Println("Finish reason:", response.Candidates[0].FinishReason)
    safetyRatings, err := json.MarshalIndent(response.Candidates[0].SafetyRatings, "", "  ")
    if err != nil {
        return err
    }
    fmt.Println("Safety ratings:", string(safetyRatings))
} else {
    fmt.Println("No candidate returned.")
}
```

:::

@tab 系统指令

:::tabs

@tab REST

```sh
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
-H 'Content-Type: application/json' \
-d '{ "system_instruction": {
    "parts":
      { "text": "You are a cat. Your name is Neko."}},
    "contents": {
      "parts": {
        "text": "Hello there"}}}'
```

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Good morning! How are you?",
    config=types.GenerateContentConfig(
        system_instruction="You are a cat. Your name is Neko."
    ),
)
print(response.text)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const response = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: 'Good morning! How are you?',
  config: {
    systemInstruction: 'You are a cat. Your name is Neko.',
  },
});
console.log(response.text);
```

@tab Java

```java
Client client = new Client();

Part textPart = Part.builder().text("You are a cat. Your name is Neko.").build();

Content content = Content.builder().role("system").parts(ImmutableList.of(textPart)).build();

GenerateContentConfig config =
    GenerateContentConfig.builder().systemInstruction(content).build();

GenerateContentResponse response =
    client.models.generateContent("gemini-3.8-flash", "Good morning! How are you?", config);

System.out.println(response.text());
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

// Construct the user message contents.
contents := []*genai.Content{
    genai.NewContentFromText("Good morning! How are you?", genai.RoleUser),
}

// Set the system instruction as a *genai.Content.
config := &genai.GenerateContentConfig{
    SystemInstruction: genai.NewContentFromText("You are a cat. Your name is Neko.", genai.RoleUser),
}

response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", contents, config)
if err != nil {
    log.Fatal(err)
}
printResponse(response)
```

:::

@tab 缓存

:::tabs

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
document = client.files.upload(file=media / "a11.txt")
model_name = "gemini-3.8-flash"

cache = client.caches.create(
    model=model_name,
    config=types.CreateCachedContentConfig(
        contents=[document],
        system_instruction="You are an expert analyzing transcripts.",
    ),
)
print(cache)

response = client.models.generate_content(
    model=model_name,
    contents="Please summarize this transcript",
    config=types.GenerateContentConfig(cached_content=cache.name),
)
print(response.text)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  apiVersion: 'v1beta',
});
const filePath = path.join(media, 'a11.txt');
const document = await ai.files.upload({
  file: filePath,
  config: {mimeType: 'text/plain'},
});
console.log('Uploaded file name:', document.name);
const modelName = 'gemini-3.8-flash';

const contents = [
  createUserContent(createPartFromUri(document.uri, document.mimeType)),
];

const cache = await ai.caches.create({
  model: modelName,
  config: {
    contents: contents,
    systemInstruction: 'You are an expert analyzing transcripts.',
  },
});
console.log('Cache created:', cache);

const response = await ai.models.generateContent({
  model: modelName,
  contents: 'Please summarize this transcript',
  config: {cachedContent: cache.name},
});
console.log('Response text:', response.text);
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:      os.Getenv("GEMINI_API_KEY"),
    Backend:     genai.BackendGeminiAPI,
    HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
})
if err != nil {
    log.Fatal(err)
}

modelName := "gemini-3.8-flash"
document, err := client.Files.UploadFromPath(
    ctx,
    filepath.Join(getMedia(), "a11.txt"),
    &genai.UploadFileConfig{
        MIMEType: "text/plain",
    },
)
if err != nil {
    log.Fatal(err)
}
parts := []*genai.Part{
    genai.NewPartFromURI(document.URI, document.MIMEType),
}
contents := []*genai.Content{
    genai.NewContentFromParts(parts, genai.RoleUser),
}
cache, err := client.Caches.Create(ctx, modelName, &genai.CreateCachedContentConfig{
    Contents: contents,
    SystemInstruction: genai.NewContentFromText(
        "You are an expert analyzing transcripts.", genai.RoleUser,
    ),
})
if err != nil {
    log.Fatal(err)
}
fmt.Println("Cache created:")
fmt.Println(cache)

// Use the cache for generating content.
response, err := client.Models.GenerateContent(
    ctx,
    modelName,
    genai.Text("Please summarize this transcript"),
    &genai.GenerateContentConfig{
        CachedContent: cache.Name,
    },
)
if err != nil {
    log.Fatal(err)
}
printResponse(response)
```

:::

@tab 代码执行

:::tabs

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=(
        "What is the sum of the first 50 prime numbers? Generate and run"
        " code for the calculation, and make sure you get all 50."
    ),
    config=types.GenerateContentConfig(
        tools=[types.Tool(code_execution=types.ToolCodeExecution())],
    ),
)
print(response.executable_code)
print(response.code_execution_result)
```

@tab Java

```java
Client client = new Client();

String prompt =
    """
    What is the sum of the first 50 prime numbers?
    Generate and run code for the calculation, and make sure you get all 50.
    """;

GenerateContentConfig config =
    GenerateContentConfig.builder()
        .tools(
            Collections.singletonList(
                Tool.builder().codeExecution(ToolCodeExecution.builder().build()).build()))
        .build();

GenerateContentResponse response =
    client.models.generateContent("gemini-3.8-flash", prompt, config);

System.out.println("-".repeat(80));
System.out.println(response.executableCode());
System.out.println(response.codeExecutionResult());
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

response, err := client.Models.GenerateContent(
    ctx,
    "gemini-3.8-flash",
    genai.Text(
        "What is the sum of the first 50 prime numbers? Generate and run code for the calculation, and make sure you get all 50.",
    ),
    &genai.GenerateContentConfig{
        Tools: []*genai.Tool{
            {CodeExecution: &genai.ToolCodeExecution{}},
        },
    },
)
if err != nil {
    log.Fatal(err)
}

// Print the response.
printResponse(response)

fmt.Println("--------------------------------------------------------------------------------")

fmt.Println(response.ExecutableCode())
fmt.Println(response.CodeExecutionResult())
```

:::

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `candidates` | [`Candidate`](/api-reference/generate-content/generate-content#Resource:Candidate) `array` | 否 | 模型的候选响应。 |
| `promptFeedback` | `PromptFeedback` | 否 | 返回 prompt 与内容过滤器相关的反馈。 |
| `promptFeedback.blockReason` | `string enum` | 否 | 可选。若设置，表示 prompt 被拦截且不返回任何候选。请改写 prompt。可选值： `BLOCK_REASON_UNSPECIFIED`：默认值，该值未使用。 `SAFETY`：prompt 因安全原因被拦截。请检查 `safety_ratings` 以了解是哪个安全类别导致拦截。 `OTHER`：prompt 因未知原因被拦截。 `BLOCKLIST`：prompt 因包含术语黑名单中的词汇而被拦截。 `PROHIBITED_CONTENT`：prompt 因包含违禁内容而被拦截。 `IMAGE_SAFETY`：候选因不安全的图片生成内容而被拦截。 |
| `promptFeedback.safetyRatings` | [`SafetyRating`](/api-reference/generate-content/generate-content#Resource:SafetyRating) `array` | 否 | prompt 的安全评级。每个类别最多一条评级。 |
| `usageMetadata` | `UsageMetadata` | 否 | 仅输出。生成请求 token 用量的元数据。 |
| `usageMetadata.promptTokenCount` | `integer` | 否 | prompt 中的 tokens 数量。当设置了 `cached_content` 时，这里仍是有效的 prompt 总大小，即包含缓存内容中的 tokens 数量。 |
| `usageMetadata.cachedContentTokenCount` | `integer` | 否 | prompt 中缓存部分（缓存内容）的 tokens 数量。 |
| `usageMetadata.candidatesTokenCount` | `integer` | 否 | 所有生成的响应候选的 tokens 总数。 |
| `usageMetadata.toolUsePromptTokenCount` | `integer` | 否 | 仅输出。工具使用 prompt 中出现的 tokens 数量。 |
| `usageMetadata.thoughtsTokenCount` | `integer` | 否 | 仅输出。思考模型用于思考的 tokens 数量。 |
| `usageMetadata.totalTokenCount` | `integer` | 否 | 生成请求的 token 总数（prompt + 工具使用 prompt + 思考 + 响应候选）。 |
| `usageMetadata.promptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅输出。请求输入中已处理的模态列表。 |
| `usageMetadata.cacheTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅输出。请求输入中缓存内容的模态列表。 |
| `usageMetadata.candidatesTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅输出。响应中返回的模态列表。 |
| `usageMetadata.toolUsePromptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅输出。工具使用请求输入中已处理的模态列表。 |
| `usageMetadata.serviceTier` | [`ServiceTier`](/api-reference/generate-content/generate-content#Resource:ServiceTier) | 否 | 仅输出。请求的服务层级。可选值： `unspecified`：默认服务层级，即标准层级。 `standard`：标准服务层级。 `flex`：Flex 服务层级。 `priority`：优先服务层级。 |
| `modelVersion` | `string` | 否 | 仅输出。用于生成响应的模型版本。 |
| `responseId` | `string` | 否 | 仅输出。response_id 用于标识每个响应。 |
| `modelStatus` | `ModelStatus` | 否 | 仅输出。该模型的当前模型状态。 |
| `modelStatus.modelStage` | `ModelStage` | 否 | 底层模型的阶段。可选值： `MODEL_STAGE_UNSPECIFIED`：未指定模型阶段。 `EXPERIMENTAL`：该阶段的模型仅用于实验目的。 `PREVIEW`：该阶段的模型比实验模型更成熟。 `STABLE`：该阶段的模型被认为稳定，可用于生产环境。 `LEGACY`：若模型处于该阶段，表示该模型即将被弃用，仅现有客户可以使用。 `RETIRED`：该阶段的模型已退役，无法使用。 |
| `modelStatus.retirementTime` | `string` | 否 | 模型将退役的时间。 |
| `modelStatus.message` | `string` | 否 | 说明模型状态的消息。 |


**示例响应**


:::tabs

@tab 文本

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "Maya found the backpack at a flea market, faded blue with a silver zipper that hummed when she touched it. That night she reached inside for a pencil and pulled out a lantern, then a map of a city that didn't exist, then a note in her own handwriting: \"Don't forget to bring it back.\"\n\nThe next morning, the backpack was a little heavier, and the zipper hummed a tune she almost recognized..."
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
    "candidatesTokenCount": 96,
    "promptTokenCount": 8,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 8
      }
    ],
    "thoughtsTokenCount": 412,
    "totalTokenCount": 516
  }
}
```

@tab 图片

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "This is a pipe organ, a keyboard instrument that makes sound by driving pressurized air through rows of pipes. The pipes visible here are arranged in ranks, each rank producing a different tone color. The player uses one or more manuals (keyboards) and a pedalboard, and selects ranks with stops."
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
    "candidatesTokenCount": 68,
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
    "totalTokenCount": 1463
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
            "text": "The audio is a recording of a speech. The speaker reflects on the progress of the space program, describes the challenges of the coming decade, and calls on the audience to support an ambitious goal of sending astronauts to the Moon."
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
    "candidatesTokenCount": 52,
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
    "totalTokenCount": 7901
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
            "text": "**00:00** - A wide shot of a forest at dawn; birdsong, no speech.\n**00:04** - Narrator: \"Every spring, the forest wakes up all at once.\"\n**00:09** - Close-up of a squirrel climbing a tree trunk.\n**00:15** - Narrator: \"And everyone is in a hurry.\" The camera pans across a stream."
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
    "candidatesTokenCount": 104,
    "promptTokenCount": 5236,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 22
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
    "thoughtsTokenCount": 620,
    "totalTokenCount": 5960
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
            "text": "Here are a few more lines in the same style:\n\nThe lamplight hums its quiet tune,\nAnd shadows stretch to meet the moon;\nThe window keeps the cold at bay,\nUntil the dark gives way to day."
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

@tab 聊天

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "Two dogs have 4 paws each, so there are 8 paws in your house."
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

@tab JSON 模式

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "[{\"recipe_name\": \"Chocolate Chip Cookies\"}, {\"recipe_name\": \"Oatmeal Raisin Cookies\"}, {\"recipe_name\": \"Peanut Butter Cookies\"}, {\"recipe_name\": \"Snickerdoodles\"}, {\"recipe_name\": \"Sugar Cookies\"}]"
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "5iL5aMaiGKOdz7IPyY3_mAk",
  "usageMetadata": {
    "candidatesTokenCount": 52,
    "promptTokenCount": 7,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 7
      }
    ],
    "thoughtsTokenCount": 143,
    "totalTokenCount": 202
  }
}
```

@tab 函数调用

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "functionCall": {
              "name": "enable_lights",
              "args": {}
            }
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "MCP5aKr0Hcuhz7IPnrO_0QU",
  "usageMetadata": {
    "candidatesTokenCount": 5,
    "promptTokenCount": 142,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 142
      }
    ],
    "thoughtsTokenCount": 64,
    "totalTokenCount": 211
  }
}
```

@tab 生成配置

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "At its core, AI works by learning patterns from data. A model is shown many examples, makes predictions, measures how wrong those predictions are, and adjusts its internal parameters to do better next time. After enough training, it can apply those patterns to new inputs it has never seen."
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "VyP5aNmbBPKcz7IPxLWx2As",
  "usageMetadata": {
    "candidatesTokenCount": 61,
    "promptTokenCount": 4,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 4
      }
    ],
    "thoughtsTokenCount": 289,
    "totalTokenCount": 354
  }
}
```

@tab 安全设置

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "\"Ah, Jupiterians Football Club: proof that even with the biggest planet behind you, you can still find a way to come in last.\""
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "eyP5aL3oJ_Wjz7IPgsGQ6Q0",
  "usageMetadata": {
    "candidatesTokenCount": 30,
    "promptTokenCount": 26,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 26
      }
    ],
    "thoughtsTokenCount": 211,
    "totalTokenCount": 267
  }
}
```

@tab 系统指令

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "Mrrrow! Hello there, human. I am Neko. Have you come to offer me a treat, or perhaps a warm sunbeam to nap in?"
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "niP5aIz3Kuqgz7IP1oOa8Qw",
  "usageMetadata": {
    "candidatesTokenCount": 28,
    "promptTokenCount": 13,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 13
      }
    ],
    "thoughtsTokenCount": 120,
    "totalTokenCount": 161
  }
}
```

@tab 缓存

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "The transcript covers the Apollo 11 mission from launch to splashdown. It records the crew's communications with Mission Control during translunar flight, the lunar module's descent and landing at Tranquility Base, the moonwalk, and the return journey to Earth."
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "xCL5aOf8IbChz7IP_e6y-Ao",
  "usageMetadata": {
    "cacheTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 323386
      }
    ],
    "cachedContentTokenCount": 323386,
    "candidatesTokenCount": 58,
    "promptTokenCount": 323394,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 323394
      }
    ],
    "thoughtsTokenCount": 512,
    "totalTokenCount": 323964
  }
}
```

@tab 代码执行

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "executableCode": {
              "code": "def is_prime(n):\n    if n < 2:\n        return False\n    for i in range(2, int(n**0.5) + 1):\n        if n % i == 0:\n            return False\n    return True\n\nprimes = []\nn = 2\nwhile len(primes) < 50:\n    if is_prime(n):\n        primes.append(n)\n    n += 1\n\nprint(sum(primes))\n",
              "language": "PYTHON"
            }
          },
          {
            "codeExecutionResult": {
              "outcome": "OUTCOME_OK",
              "output": "5117\n"
            }
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "modelVersion": "gemini-3.8-flash",
  "responseId": "CyP5aI_ODZ-iz7IPhq7G2Q4",
  "usageMetadata": {
    "candidatesTokenCount": 121,
    "promptTokenCount": 30,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 30
      }
    ],
    "thoughtsTokenCount": 236,
    "toolUsePromptTokenCount": 158,
    "totalTokenCount": 545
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
| `content` | [`Content`](/api-reference/generate-content/generate-content#Resource:Content) | 否 | 仅输出。模型返回的生成内容。 |
| `finishReason` | `string enum` | 否 | 可选。仅输出。模型停止生成 tokens 的原因。若为空，表示模型尚未停止生成 tokens。可选值： `FINISH_REASON_UNSPECIFIED`：默认值，该值未使用。 `STOP`：模型自然停止或遇到提供的停止序列。 `MAX_TOKENS`：达到请求中指定的 tokens 最大数量。 `SAFETY`：响应候选内容因安全原因被标记。 `RECITATION`：响应候选内容因复述原因被标记。 `LANGUAGE`：响应候选内容因使用了不支持的语言被标记。 `OTHER`：未知原因。 `BLOCKLIST`：内容包含禁用词汇，tokens 生成已停止。 `PROHIBITED_CONTENT`：内容可能包含违禁内容，tokens 生成已停止。 `SPII`：内容可能包含敏感的个人身份信息（SPII），tokens 生成已停止。 `MALFORMED_FUNCTION_CALL`：模型生成的函数调用无效。 `IMAGE_SAFETY`：生成的图片存在安全违规，tokens 生成已停止。 `IMAGE_PROHIBITED_CONTENT`：生成的图片包含其他违禁内容，图片生成已停止。 `IMAGE_OTHER`：因其他杂项问题，图片生成已停止。 `NO_IMAGE`：预期模型生成图片，但未生成任何图片。 `IMAGE_RECITATION`：因复述原因，图片生成已停止。 `UNEXPECTED_TOOL_CALL`：模型生成了工具调用，但请求中未启用任何工具。 `TOO_MANY_TOOL_CALLS`：模型连续调用工具次数过多，系统已退出执行。 `MISSING_THOUGHT_SIGNATURE`：请求中至少缺少一个思考签名。 `MALFORMED_RESPONSE`：因响应格式错误而结束。 `ESCALATION`：请求被升级规则过滤。 `PUP_LIMITED_DISABLED`：表示由于违反禁止使用政策（PUP），用户账号受限或被禁用，tokens 生成已停止。 `CONTINUATION`：响应达到单请求 token 上限但生成尚未完成，tokens 生成已停止。可使用返回的 `continuation_token` 通过后续请求继续获取模型响应。注意：`max_output_tokens` 在多次续传间是累计的，必须单调递增或省略。 |
| `finishMessage` | `string` | 否 | 可选。仅输出。详细说明模型停止生成 tokens 的原因。仅当设置了 `finish_reason` 时才会填写。 |
| `safetyRatings` | [`SafetyRating`](/api-reference/generate-content/generate-content#Resource:SafetyRating) `array` | 否 | 响应候选的安全评级列表。每个类别最多一条评级。 |
| `citationMetadata` | [`CitationMetadata`](/api-reference/generate-content/generate-content#Resource:CitationMetadata) | 否 | 仅输出。模型生成候选的引用信息。该字段可能包含 `content` 中任何文本的复述信息，即从基础大语言模型训练数据的受版权保护材料中“复述”的段落。 |
| `tokenCount` | `integer` | 否 | 仅输出。该候选的 token 数量。 |
| `groundingAttributions` | `GroundingAttribution array` | 否 | 仅输出。为有依据的回答做出贡献的来源归属信息。该字段在 `GenerateAnswer` 调用中填写。 |
| `groundingAttributions.sourceId` | `AttributionSourceId` | 否 | 仅输出。为该归属做出贡献的来源标识符。 |
| `groundingAttributions.sourceId.source` | `Union type` | 否 | Union 字段 `source` 只能是以下之一： |
| `groundingAttributions.sourceId.source.groundingPassage` | `GroundingPassageId` | 否 | 内联段落的标识符。 |
| `groundingAttributions.sourceId.source.groundingPassage.passageId` | `string` | 否 | 仅输出。与 `GenerateAnswerRequest` 的 `GroundingPassage.id` 匹配的段落 ID。 |
| `groundingAttributions.sourceId.source.groundingPassage.partIndex` | `integer` | 否 | 仅输出。该 part 在 `GenerateAnswerRequest` 的 `GroundingPassage.content` 中的索引。 |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk` | `SemanticRetrieverChunk` | 否 | 通过 Semantic Retriever 获取的 `Chunk` 的标识符。 |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.source` | `string` | 否 | 仅输出。与请求的 `SemanticRetrieverConfig.source` 匹配的来源名称。示例：`corpora/123` 或 `corpora/123/documents/abc` |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.chunk` | `string` | 否 | 仅输出。包含所归属文本的 `Chunk` 名称。示例：`corpora/123/documents/abc/chunks/xyz` |
| `groundingAttributions.content` | [`Content`](/api-reference/generate-content/generate-content#Resource:Content) | 否 | 构成该归属的 grounding 来源内容。 |
| `groundingMetadata` | `GroundingMetadata` | 否 | 仅输出。该候选的 grounding 元数据。该字段在 `GenerateContent` 调用中填写。 |
| `groundingMetadata.searchEntryPoint` | `SearchEntryPoint` | 否 | 可选。用于后续网络搜索的 Google 搜索条目。 |
| `groundingMetadata.searchEntryPoint.renderedContent` | `string` | 否 | 可选。可嵌入网页或应用 webview 的网页内容片段。 |
| `groundingMetadata.searchEntryPoint.sdkBlob` | `string` | 否 | 可选。Base64 编码的 JSON，表示 tuple 数组。 |
| `groundingMetadata.groundingChunks` | `GroundingChunk array` | 否 | 从指定 grounding 来源检索到的支持引用列表。流式传输时，这里仅包含尚未出现在之前响应 grounding 元数据中的 grounding chunks。 |
| `groundingMetadata.groundingChunks.chunkType` | `Union type` | 否 | chunk 类型。Union 字段 `chunkType` 只能是以下之一： |
| `groundingMetadata.groundingChunks.chunkType.web` | `Web` | 否 | 来自网络的 grounding chunk。 |
| `groundingMetadata.groundingChunks.chunkType.web.uri` | `string` | 否 | 仅输出。该 chunk 的 URI 引用。 |
| `groundingMetadata.groundingChunks.chunkType.web.title` | `string` | 否 | 仅输出。该 chunk 的标题。 |
| `groundingMetadata.groundingChunks.chunkType.image` | `Image` | 否 | 可选。来自图片搜索的 grounding chunk。 |
| `groundingMetadata.groundingChunks.chunkType.image.sourceUri` | `string` | 否 | 用于归属的网页 URI。 |
| `groundingMetadata.groundingChunks.chunkType.image.imageUri` | `string` | 否 | 图片资源的 URL。 |
| `groundingMetadata.groundingChunks.chunkType.image.title` | `string` | 否 | 图片所在网页的标题。 |
| `groundingMetadata.groundingChunks.chunkType.image.domain` | `string` | 否 | 图片所在网页的根域名，例如 "example.com"。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext` | `RetrievedContext` | 否 | 可选。来自文件搜索工具检索到的上下文的 grounding chunk。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.uri` | `string` | 否 | 可选。语义检索文档的 URI 引用。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.title` | `string` | 否 | 可选。文档的标题。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.text` | `string` | 否 | 可选。chunk 的文本。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.fileSearchStore` | `string` | 否 | 可选。包含该文档的 `FileSearchStore` 名称。示例：`fileSearchStores/123` |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata` | `GroundingChunkCustomMetadata array` | 否 | 可选。用户提供的关于所检索上下文的元数据。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value` | `Union type` | 否 | 元数据的值。可以是字符串、字符串列表或数字。Union 字段 `value` 只能是以下之一： |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringValue` | `string` | 否 | 可选。元数据的字符串值。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue` | `GroundingChunkStringList` | 否 | 可选。元数据的字符串值列表。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue.values` | `string array` | 否 | 列表的字符串值。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.numericValue` | `number` | 否 | 可选。元数据的数值。该值的预期范围取决于所使用的具体 `key`。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.key` | `string` | 否 | 元数据的键。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.pageNumber` | `integer` | 否 | 可选。所检索上下文的页码（若适用）。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.mediaId` | `string` | 否 | 可选。多模态文件搜索结果的媒体 blob 资源名。格式：fileSearchStores/{file_search_store_id}/media/{blob_id} |
| `groundingMetadata.groundingChunks.chunkType.maps` | `Maps` | 否 | 可选。来自 Google 地图的 grounding chunk。 |
| `groundingMetadata.groundingChunks.chunkType.maps.uri` | `string` | 否 | 地点的 URI 引用。 |
| `groundingMetadata.groundingChunks.chunkType.maps.title` | `string` | 否 | 地点的标题。 |
| `groundingMetadata.groundingChunks.chunkType.maps.text` | `string` | 否 | 地点回答的文本描述。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeId` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。用户可使用该 ID 查询该地点。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources` | `PlaceAnswerSources` | 否 | 提供关于 Google 地图中某个地点特征的回答的来源。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google 地图中某个地点特征的回答的评论摘要片段。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.reviewId` | `string` | 否 | 评论片段的 ID。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.googleMapsUri` | `string` | 否 | 对应用户在 Google 地图上评论的链接。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.title` | `string` | 否 | 评论的标题。 |
| `groundingMetadata.groundingSupports` | `GoogleAiGenerativelanguageV1betaGroundingSupport array` | 否 | grounding 支持内容的列表。 |
| `groundingMetadata.groundingSupports.segment` | `GoogleAiGenerativelanguageV1betaSegment` | 否 | 该支持内容所属的内容片段。 |
| `groundingMetadata.groundingSupports.segment.partIndex` | `integer` | 否 | 某个 Part 对象在其父 Content 对象中的索引。 |
| `groundingMetadata.groundingSupports.segment.startIndex` | `integer` | 否 | 给定 Part 中的起始索引，以字节为单位。偏移自 Part 起始位置算起，包含该位置，从零开始。 |
| `groundingMetadata.groundingSupports.segment.endIndex` | `integer` | 否 | 给定 Part 中的结束索引，以字节为单位。偏移自 Part 起始位置算起，不包含该位置，从零开始。 |
| `groundingMetadata.groundingSupports.segment.text` | `string` | 否 | 响应中该片段对应的文本。 |
| `groundingMetadata.groundingSupports.groundingChunkIndices` | `integer array` | 否 | 可选。一组索引（指向 `response.candidate.grounding_metadata` 中的 'grounding_chunk'），用于指明与该主张相关联的引用。例如 [1,3,4] 表示 grounding_chunk[1]、grounding_chunk[3]、grounding_chunk[4] 是归因于该主张的检索内容。若响应为流式，grounding_chunk_indices 指的是跨所有响应的索引。客户端有责任累积所有响应中的 grounding chunks（并保持相同顺序）。 |
| `groundingMetadata.groundingSupports.confidenceScores` | `number array` | 否 | 可选。支持引用的置信度分数。范围为 0 到 1，1 表示最可信。该列表的大小必须与 grounding_chunk_indices 相同。 |
| `groundingMetadata.groundingSupports.renderedParts` | `integer array` | 否 | 仅输出。指向候选内容 `parts` 字段的索引。这些索引指明哪些渲染后的 parts 与该支持来源相关联。 |
| `groundingMetadata.retrievalMetadata` | `RetrievalMetadata` | 否 | grounding 流程中与检索相关的元数据。 |
| `groundingMetadata.retrievalMetadata.googleSearchDynamicRetrievalScore` | `number` | 否 | 可选。表示 google 搜索信息有助于回答 prompt 的可能性的分数。分数范围为 [0, 1]，0 表示最不可能，1 表示最有可能。仅当启用 google 搜索 grounding 与动态检索时才会填写该分数。它会与阈值比较，以决定是否触发 google 搜索。 |
| `groundingMetadata.webSearchQueries` | `string array` | 否 | 用于后续网络搜索的网络搜索查询。 |
| `groundingMetadata.imageSearchQueries` | `string array` | 否 | 用于 grounding 的图片搜索查询。 |
| `groundingMetadata.googleMapsWidgetContextToken` | `string` | 否 | 可选。Google 地图 widget 上下文 token 的资源名，可与 PlacesContextElement widget 配合使用以渲染上下文数据。仅在启用 Google 地图 grounding 时填写。 |
| `avgLogprobs` | `number` | 否 | 仅输出。该候选的平均对数概率分数。 |
| `logprobsResult` | `LogprobsResult` | 否 | 仅输出。响应 tokens 与 top tokens 的对数似然分数 |
| `logprobsResult.logProbabilitySum` | `number` | 否 | 所有 tokens 的对数概率之和。 |
| `logprobsResult.topCandidates` | `TopCandidates array` | 否 | 长度 = 解码步骤总数。 |
| `logprobsResult.topCandidates.candidates` | `LogprobsResultCandidate array` | 否 | 按对数概率降序排序。 |
| `logprobsResult.topCandidates.candidates.token` | `string` | 否 | 该候选的 token 字符串值。 |
| `logprobsResult.topCandidates.candidates.tokenId` | `integer` | 否 | 该候选的 token id 值。 |
| `logprobsResult.topCandidates.candidates.logProbability` | `number` | 否 | 该候选的对数概率。 |
| `logprobsResult.chosenCandidates` | `LogprobsResultCandidate array` | 否 | 长度 = 解码步骤总数。所选候选可能包含也可能不包含在 top_candidates 中。 |
| `logprobsResult.chosenCandidates.token` | `string` | 否 | 该候选的 token 字符串值。 |
| `logprobsResult.chosenCandidates.tokenId` | `integer` | 否 | 该候选的 token id 值。 |
| `logprobsResult.chosenCandidates.logProbability` | `number` | 否 | 该候选的对数概率。 |
| `urlContextMetadata` | `UrlContextMetadata` | 否 | 仅输出。URL 上下文检索工具相关的元数据。 |
| `urlContextMetadata.urlMetadata` | `UrlMetadata array` | 否 | URL 上下文列表。 |
| `urlContextMetadata.urlMetadata.retrievedUrl` | `string` | 否 | 工具检索到的 url。 |
| `urlContextMetadata.urlMetadata.urlRetrievalStatus` | `string enum` | 否 | url 检索的状态。可选值： `URL_RETRIEVAL_STATUS_UNSPECIFIED`：默认值，该值未使用。 `URL_RETRIEVAL_STATUS_SUCCESS`：url 检索成功。 `URL_RETRIEVAL_STATUS_ERROR`：url 检索因错误而失败。 `URL_RETRIEVAL_STATUS_PAYWALL`：url 检索因内容处于付费墙之后而失败。 `URL_RETRIEVAL_STATUS_UNSAFE`：url 检索因内容不安全而失败。 |
| `continuationToken` | `string` | 否 | 当 `finish_reason` 为 `CONTINUATION` 时返回的可选不透明续传 token。客户端可在后续 [`GenerateContentRequest`](/api-reference/generate-content/generate-content#request-body) 中传入该 token 以继续生成。 |


### CitationMetadata  

针对某段内容的来源归属集合。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `citationSources` | `CitationSource array` | 否 | 对特定响应的来源引用。 |
| `citationSources.startIndex` | `integer` | 否 | 可选。响应中归因于该来源的片段起始位置。索引表示该片段的起点，以字节为单位。 |
| `citationSources.endIndex` | `integer` | 否 | 可选。归因于该来源的响应片段的结束位置，不包含该位置。 |
| `citationSources.uri` | `string` | 否 | 可选。被归属为部分文本来源的 URI。 |
| `citationSources.license` | `string` | 否 | 可选。作为片段来源被归属的 GitHub 项目的许可证。代码引用需要许可证信息。 |


### HarmCategory  

**可选值：**

- `HARM_CATEGORY_UNSPECIFIED`：未指定类别。
- `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。
- `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论与内容。
- `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情内容。
- `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。
- `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或破坏模型安全准则的 prompt（越狱尝试）。

### ModalityTokenCount  

表示单个模态的 token 计数信息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `modality` | `GenerativeLanguageModality` | 否 | 与该 token 计数关联的模态。可选值： `MODALITY_UNSPECIFIED`：未指定模态。 `TEXT`：纯文本。 `IMAGE`：图片。 `VIDEO`：视频。 `AUDIO`：音频。 `DOCUMENT`：文档，例如 PDF。 |
| `tokenCount` | `integer` | 否 | tokens 数量。 |


### SafetyRating  

针对某段内容的安全评级。

安全评级包含某段内容的有害类别，以及
该内容在该类别下的有害概率级别。
内容会跨多个有害类别进行安全分类，
并在此处给出有害分类的概率。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content/generate-content#Resource:HarmCategory) | 是 | 该评级的类别。可选值： `HARM_CATEGORY_UNSPECIFIED`：未指定类别。 `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论与内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或破坏模型安全准则的 prompt（越狱尝试）。 |
| `probability` | `string enum` | 是 | 该内容受到伤害的概率。可选值： `HARM_PROBABILITY_UNSPECIFIED`：未指定概率。 `NEGLIGIBLE`：内容不安全的可能性可忽略不计。 `LOW`：内容不安全的可能性较低。 `MEDIUM`：内容不安全的可能性中等。 `HIGH`：内容不安全的可能性较高。 |
| `blocked` | `boolean` | 否 | 该内容是否因该评级而被拦截？ |


### SafetySetting  

安全设置，影响安全拦截行为。

为某个类别传入安全设置会改变内容被拦截的允许概率。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content/generate-content#Resource:HarmCategory) | 是 | 该设置的类别。可选值： `HARM_CATEGORY_UNSPECIFIED`：未指定类别。 `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论与内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或破坏模型安全准则的 prompt（越狱尝试）。 |
| `threshold` | `string enum` | 是 | 控制拦截伤害的概率阈值。可选值： `HARM_BLOCK_THRESHOLD_UNSPECIFIED`：未指定阈值。 `BLOCK_LOW_AND_ABOVE`：允许概率为 NEGLIGIBLE 的内容。 `BLOCK_MEDIUM_AND_ABOVE`：允许概率为 NEGLIGIBLE 与 LOW 的内容。 `BLOCK_ONLY_HIGH`：允许概率为 NEGLIGIBLE、LOW 与 MEDIUM 的内容。 `BLOCK_NONE`：允许所有内容。 `OFF`：关闭安全过滤器。 |


### ServiceTier  

**可选值：**

- `unspecified`：默认服务层级，即标准层级。
- `standard`：标准服务层级。
- `flex`：Flex 服务层级。
- `priority`：优先服务层级。

### Content  

包含消息多部分内容的基础结构化数据类型。

[`Content`](/api-reference/generate-content/generate-content#Resource:Content) 包含一个 `role` 字段（用于指定该 [`Content`](/api-reference/generate-content/generate-content#Resource:Content) 的生成方）
以及一个 `parts` 字段，其中包含多部分数据，这些数据构成
本轮消息的内容。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各 Part 可以具有不同的 MIME 类型。 |
| `parts.data` | `Union type` | 否 | Union 字段 `data` 只能是以下之一： |
| `parts.data.text` | `string` | 否 | 内联文本。 |
| `parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的类型示例：- 图片：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf。更多背景信息参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用该 blob 时使用的名称（例如 “my_blob.png”）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，该名称用作 blob 的引用标识符。 |
| `parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及函数的参数及其取值。 |
| `parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。只能由 a-z、A-Z、0-9 组成，或包含下划线与短横线，最大长度为 128。 |
| `parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填写，客户端应执行该 `function_call` 并返回带有匹配 `id` 的响应。 |
| `parts.data.functionCall.args` | `object` | 否 | 可选。以 JSON 对象格式给出的函数参数及其取值。 |
| `parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串，以及一个承载该函数任意输出的结构化 JSON 对象，会作为模型的上下文。 |
| `parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。只能由 a-z、A-Z、0-9 组成，或包含下划线与短横线，最大长度为 128。 |
| `parts.data.functionResponse.response` | `object` | 是 | 以 JSON 对象格式给出的函数响应。调用方可以使用任何符合该函数语法的键来返回函数输出，例如 “output”“result” 等。特别是当函数调用执行失败时，响应可以带有一个 “error” 键，以便把错误详情返回给模型。要包含多媒体内容，可以使用一个仅含单个 “$ref” 键的子对象，其值为承载该多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `parts.data.functionResponse.id` | `string` | 否 | 可选。该响应所针对的函数调用的标识符。由客户端填写，以匹配对应的函数调用 `id`。 |
| `parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各 Part 可以具有不同的 IANA MIME 类型。 |
| `parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应 part 的数据。Union 字段 `data` 只能是以下之一： |
| `parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg。若提供了不支持的 MIME 类型，将返回错误。受支持类型的完整列表参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分不同 blob，并可从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供了不支持的 MIME 类型，将返回错误。受支持类型的完整列表参见[多模态函数响应](/docs/function-calling#multimodal)与[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分不同文件数据，并可从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置按 part 进行的静态媒体预处理。Union 字段 `metadata` 只能是以下之一： |
| `parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 取值范围为 (0.0, 24.0]。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转写文本。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。起始页码，从 1 开始计数且包含该页。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。结束页码，从 1 开始计数且包含该页。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。当设置了 DocumentMetadata 时，若为空则默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时使用默认的文档处理方式（例如对 PDF 使用页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取的页面文本。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 “A1:D10”）。若未设置，则使用工作表中全部已占用的区域。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始，按工作簿顺序）。若未设置，则提取所有工作表。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。当设置了 SpreadsheetMetadata 时，若为空则默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解本 part 的媒体所采用的处理方式。仅对视频 part（使用视频 MIME 的 `inline_data` 或 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为各模型特定的处理方式。 `STATIC`：按固定帧率抽帧，所有帧都会放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景使用。 |
| `parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的分辨率设置。 |
| `parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。Union 字段 `value` 只能是以下之一： |
| `parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 给定媒体所用的分词质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示该函数调用仍在继续，还会返回更多响应，从而把该函数调用变为生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。若设为 false，后续响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False` 来表示该函数调用已结束。这仍可能触发模型生成；若要避免触发生成并结束该函数调用，可另外将 `scheduling` 设为 `SILENT`。 |
| `parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定该响应应如何排入对话。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未使用。 `SILENT`：仅将结果加入对话上下文，既不打断也不触发生成。 `WHEN_IDLE`：将结果加入对话上下文，并在不打断进行中的生成的前提下提示生成输出。 `INTERRUPT`：将结果加入对话上下文，打断进行中的生成并提示生成输出。 |
| `parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用该文件时使用的名称（例如 “my_file.pdf”）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，该名称用作文件的引用标识符。 |
| `parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成、用于执行的代码。 |
| `parts.data.executableCode.language` | `string enum` | 是 | `code` 所使用的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言，不应使用该值。 `PYTHON`：Python >= 3.10，可用 numpy 与 simpy。Python 是默认语言。 |
| `parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` part 的唯一标识符。服务端会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 得到的结果。 |
| `parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值： `OUTCOME_UNSPECIFIED`：未指定状态，不应使用该值。 `OUTCOME_OK`：代码执行成功完成，`output` 中包含 stdout（若有）。 `OUTCOME_FAILED`：代码执行失败，`output` 中包含 stderr 与 stdout（若有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长已被取消，可能包含也可能不包含部分 `output`。 |
| `parts.data.codeExecutionResult.id` | `string` | 否 | 可选。该结果所对应的 `ExecutableCode` part 标识符。仅当对应的 `ExecutableCode` 带有 id 时才会填写。 |
| `parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout；否则包含 stderr 或其他说明。 |
| `parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测出应在服务端执行的工具调用时会填写该字段。客户端应将该 message 回传给 API。 |
| `parts.data.toolCall.toolType` | `ToolType` | 是 | 被调用的工具类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐式工具。 |
| `parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务端会返回带有匹配 `id` 的工具响应。 |
| `parts.data.toolCall.toolName` | `string` | 否 | 可选。被调用的工具名称。 |
| `parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `parts.data.toolResponse` | `ToolResponse` | 否 | 服务端执行 `ToolCall` 得到的输出。该字段由客户端填写，内容为执行对应 `ToolCall` 的结果。 |
| `parts.data.toolResponse.toolType` | `ToolType` | 是 | 被调用的工具类型，与对应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐式工具。 |
| `parts.data.toolResponse.id` | `string` | 否 | 可选。该响应所针对的工具调用标识符。 |
| `parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置按 part 进行的静态媒体预处理。Union 字段 `metadata` 只能是以下之一： |
| `parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 取值范围为 (0.0, 24.0]。 |
| `parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转写文本。 |
| `parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。起始页码，从 1 开始计数且包含该页。 |
| `parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。结束页码，从 1 开始计数且包含该页。 |
| `parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。当设置了 DocumentMetadata 时，若为空则默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时使用默认的文档处理方式（例如对 PDF 使用页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取的页面文本。 |
| `parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 “A1:D10”）。若未设置，则使用工作表中全部已占用的区域。 |
| `parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始，按工作簿顺序）。若未设置，则提取所有工作表。 |
| `parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。当设置了 SpreadsheetMetadata 时，若为空则默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `parts.thought` | `boolean` | 否 | 可选。表示该 part 是否为模型的思考内容。 |
| `parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，便于在后续请求中复用。 |
| `parts.partMetadata` | `object` | 否 | 与该 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪这些额外信息，例如该 Part 来源的文件/源名称，或用于多路复用多个 Part 流的方式。 |
| `parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的分辨率设置。 |
| `parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。Union 字段 `value` 只能是以下之一： |
| `parts.mediaResolution.value.level` | `string enum` | 否 | 给定媒体所用的分词质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解本 part 的媒体所采用的处理方式。仅对视频 part（使用视频 MIME 的 `inline_data` 或 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为各模型特定的处理方式。 `STATIC`：按固定帧率抽帧，所有帧都会放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景使用。 |
| `parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）的转写文本。仅当该 Part 包含音频数据时才会设置。 |
| `parts.audioTranscription.text` | `string` | 是 | 该音频片段的转写文本。 |
| `parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识该音频片段说话人的标签（例如 “spk_1”“spk_2”）。设置了说话人分离时存在。 |
| `parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。词级的详细转写内容与时间信息。设置了 word_timestamp 时存在。 |
| `parts.audioTranscription.words.word` | `string` | 是 | 该词的转写文本。 |
| `parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词在时间上的起始偏移，相对于音频的起始位置。 |
| `parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词在时间上的结束偏移，相对于音频的起始位置。 |
| `parts.audioTranscription.languageCode` | `string` | 否 | 可选。表示该音频片段所检测语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `VERBATIM` 转写模式下自动填写。 |
| `parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本 part 的元数据，用于定制其朗读或合成方式，例如指定说话人身份或说话风格。 |
| `parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选的说话人名称。 |
| `parts.speechMetadata.style` | `string` | 否 | 可选。语音合成时可选的风格指令。 |
| `parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图片的元数据。仅对包含图片的 parts 有效。 |
| `parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用该图片。可选值： `REFERENCE_TYPE_UNSPECIFIED`：默认值，未给图片分配掩码编辑角色。 `BASE_IMAGE`：要编辑的图片，掩码将应用于该图片。每轮最多一张。若未标记任何图片，由模型选择要编辑的图片。 `MASK`：基础图片上的掩码。白色像素标记要编辑的区域。每次掩码编辑恰好一个，且必须与基础图片尺寸一致。 |
| `role` | `string` | 否 | 可选。内容的生成方，必须是 'user' 或 'model'。在多轮对话中建议设置，否则可以留空或不设置。 |


### Schema  

[`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) 对象允许定义输入与输出的数据类型。
这些类型可以是对象，也可以是基本类型和数组。
它表示 [OpenAPI 3.0 schema
对象](https://spec.openapis.org/oas/v3.0.3#schema) 的一个选定子集。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `Type` | 是 | 数据类型。可选值： `TYPE_UNSPECIFIED`：未指定，不应使用。 `STRING`：字符串类型。 `NUMBER`：数字类型。 `INTEGER`：整数类型。 `BOOLEAN`：布尔类型。 `ARRAY`：数组类型。 `OBJECT`：对象类型。 `NULL`：空类型。 |
| `format` | `string` | 否 | 可选。数据的格式。允许任意值，但大多数值不会触发任何特殊功能。 |
| `title` | `string` | 否 | 可选。schema 的标题。 |
| `description` | `string` | 否 | 可选。参数的简要描述，可包含用法示例。参数描述可以使用 Markdown 格式化。 |
| `nullable` | `boolean` | 否 | 可选。表示该值是否可以为 null。 |
| `enum` | `string array` | 否 | 可选。Type.STRING 元素在 enum 格式下的可能取值。例如，我们可以定义一个枚举 Direction 为：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `items` | [`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) | 否 | 可选。Type.ARRAY 元素的 schema。 |
| `maxItems` | `string` | 否 | 可选。Type.ARRAY 的最大元素数量。 |
| `minItems` | `string` | 否 | 可选。Type.ARRAY 的最小元素数量。 |
| `properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `minProperties` | `string` | 否 | 可选。Type.OBJECT 的最小属性数量。 |
| `maxProperties` | `string` | 否 | 可选。Type.OBJECT 的最大属性数量。 |
| `minimum` | `number` | 否 | 可选。TYPE INTEGER 与 NUMBER 的 SCHEMA 字段：Type.INTEGER 与 Type.NUMBER 的最小值 |
| `maximum` | `number` | 否 | 可选。Type.INTEGER 与 Type.NUMBER 的最大值 |
| `minLength` | `string` | 否 | 可选。TYPE STRING 的 SCHEMA 字段：Type.STRING 的最小长度 |
| `maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于将字符串限制为符合某个正则表达式。 |
| `example` | `object` | 否 | 可选。对象示例。仅在对象为根对象时填写。 |
| `anyOf` | [`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) `array` | 否 | 可选。该值应通过列表中任意一个（或多个）子 schema 的校验。 |
| `propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 Open API 规范中的标准字段，用于确定响应中属性的顺序。 |
| `default` | `object` | 否 | 可选。字段的默认值。根据 JSON Schema，该字段面向文档生成器，不影响校验。因此这里将其包含并忽略，以便发送带 `default` 字段的 schema 的开发者不会遇到未知字段错误。 |


### Tool  

模型可用于生成响应的工具详情。

[`Tool`](/api-reference/generate-content/generate-content#Resource:Tool) 是一段代码，使系统能够与外部系统交互，
在模型的知识与能力范围之外执行某个或一组
操作。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionDeclarations` | `FunctionDeclaration array` | 否 | 可选。可供模型用于函数调用的 `FunctionDeclarations` 列表。模型或系统不会执行函数。相反，所定义的函数可能以带参数的 FunctionCall 形式返回给客户端执行。模型可以通过在响应中填充 FunctionCall 来决定调用这些函数中的一部分。下一轮对话可包含带有 Content.role "function" 的 FunctionResponse，作为下一轮模型生成的上下文。 |
| `functionDeclarations.name` | `string` | 是 | 函数名称。只能由 a-z、A-Z、0-9 组成，或包含下划线、冒号、点和短横线，最大长度为 128。 |
| `functionDeclarations.description` | `string` | 是 | 函数的简要描述。 |
| `functionDeclarations.parameters` | [`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) | 否 | 可选。描述该函数的参数。对应 Open API 3.03 Parameter Object。字符串键：参数的名称，参数名区分大小写。Schema 值：定义该参数所用类型的 Schema。 |
| `functionDeclarations.parametersJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述该函数的参数。schema 必须描述一个对象，其属性即函数的参数。例如：`{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` 该字段与 `parameters` 互斥。 |
| `functionDeclarations.response` | [`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) | 否 | 可选。以 JSON Schema 格式描述该函数的输出。对应 Open API 3.03 Response Object。Schema 定义该函数响应值所用的类型。 |
| `functionDeclarations.responseJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述该函数的输出。schema 所指定的值即该函数的响应值。该字段与 `response` 互斥。 |
| `functionDeclarations.behavior` | `string enum` | 否 | 可选。指定函数的行为（Behavior）。目前仅 BidiGenerateContent 方法支持。可选值： `UNSPECIFIED`：该值未使用。 `BLOCKING`：若设置，系统将等待收到函数响应后再继续对话。 `NON_BLOCKING`：若设置，系统不会等待收到函数响应，而是在维持用户与模型对话的同时，尝试在函数响应变为可用时立即处理。 |
| `googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | 可选。由 Google 搜索提供支持的检索工具。 |
| `googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | 为给定来源指定动态检索配置。 |
| `googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | 动态检索中所用预测器的模式。可选值： `MODE_UNSPECIFIED`：始终触发检索。 `MODE_DYNAMIC`：仅当系统认为必要时才运行检索。 |
| `googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | 动态检索中使用的阈值。若未设置，将使用系统默认值。 |
| `codeExecution` | `CodeExecution` | 否 | 可选。使模型能够在生成过程中执行代码。 |
| `googleSearch` | `GoogleSearch` | 否 | 可选。GoogleSearch 工具类型。用于在 Model 中支持 Google 搜索的工具，由 Google 提供支持。 |
| `googleSearch.timeRangeFilter` | `Interval` | 否 | 可选。将搜索结果过滤到特定时间范围。若客户设置了开始时间，则必须设置结束时间（反之亦然）。 |
| `googleSearch.timeRangeFilter.startTime` | `string` | 否 | 可选。区间起点（包含）。若指定，匹配该区间的 Timestamp 必须等于或晚于起点。 |
| `googleSearch.timeRangeFilter.endTime` | `string` | 否 | 可选。区间终点（不包含）。若指定，匹配该区间的 Timestamp 必须早于终点。 |
| `googleSearch.searchTypes` | `SearchTypes` | 否 | 可选。要启用的搜索类型集合。若未设置，默认启用网络搜索。 |
| `googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | 可选。启用网络搜索。仅返回文本结果。 |
| `googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | 可选。启用图片搜索。返回图片字节。 |
| `computerUse` | `ComputerUse` | 否 | 可选。支持模型直接与计算机交互的工具。若启用，将自动填充计算机使用专用的 Function Declarations。 |
| `computerUse.environment` | `string enum` | 是 | 所操作的环境。可选值： `ENVIRONMENT_UNSPECIFIED`：默认为 browser。 `ENVIRONMENT_BROWSER`：在网页浏览器中操作。 `ENVIRONMENT_MOBILE`：在移动环境中操作。 `ENVIRONMENT_DESKTOP`：在桌面环境中操作。 |
| `computerUse.excludedPredefinedFunctions` | `string array` | 否 | 可选。默认情况下，预定义函数会包含在最终模型调用中。其中部分函数可被显式排除在自动包含之外。这可以实现两个目的：1. 使用更受限制或不同的操作空间。2. 改进预定义函数的定义与指令。 |
| `computerUse.enablePromptInjectionDetection` | `boolean` | 否 | 可选。是否对计算机使用请求启用 prompt 注入检测检查。 |
| `computerUse.disabledSafetyPolicies` | `string enum array` | 否 | 可选。计算机使用的已禁用安全策略。可选值： `SAFETY_POLICY_UNSPECIFIED`：未指定安全策略。 `FINANCIAL_TRANSACTIONS`：金融交易安全策略。 `SENSITIVE_DATA_MODIFICATION`：敏感数据修改安全策略。 `COMMUNICATION_TOOL`：通信工具（例如 Gmail、Chat、Meet）安全策略。 `ACCOUNT_CREATION`：账号创建安全策略。 `DATA_MODIFICATION`：数据修改安全策略。 `USER_CONSENT_MANAGEMENT`：用户同意管理安全策略。 `LEGAL_TERMS_AND_AGREEMENTS`：法律条款与协议安全策略。 |
| `urlContext` | `UrlContext` | 否 | 可选。支持 URL 上下文检索的工具。 |
| `fileSearch` | `FileSearch` | 否 | 可选。FileSearch 工具类型。用于从 Semantic Retrieval 语料库中检索知识的工具。 |
| `fileSearch.fileSearchStoreNames` | `string array` | 是 | 要检索的 file_search_stores 名称。示例：`fileSearchStores/my-file-search-store-123` |
| `fileSearch.topK` | `integer` | 否 | 可选。要检索的语义检索 chunk 数量。 |
| `fileSearch.metadataFilter` | `string` | 否 | 可选。应用于语义检索文档与 chunks 的元数据过滤器。 |
| `mcpServers` | `McpServer array` | 否 | 可选。要连接的 MCP Servers。 |
| `mcpServers.transport` | `Union type` | 否 | 用于连接 MCPServer 的传输方式。Union 字段 `transport` 只能是以下之一： |
| `mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | 可流式传输 HTTP 请求与响应的传输方式。 |
| `mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | 可选：如有需要，用于认证头、超时等设置的字段。 |
| `mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | 常规操作的 HTTP 超时。 |
| `mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | SSE 读取操作的超时。 |
| `mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | 传输关闭时是否关闭客户端会话。 |
| `mcpServers.name` | `string` | 否 | MCPServer 的名称。 |
| `googleMaps` | `GoogleMaps` | 否 | 可选。允许利用与用户查询相关的地理空间上下文为模型响应提供 grounding 的工具。 |
| `googleMaps.enableWidget` | `boolean` | 否 | 可选。是否在响应的 GroundingMetadata 中返回 widget 上下文 token。开发者可以使用该 widget 上下文 token 渲染 Google 地图 widget，展示与模型在响应中提及的地点相关的地理空间上下文。 |
