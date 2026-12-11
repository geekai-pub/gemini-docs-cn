---
title: 创建临时令牌
description: 创建可用于约束 BidiGenerateContent 会话行为的临时令牌。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/auth_tokens`

创建一个可用于约束 BidiGenerateContent 会话行为的令牌。



## 请求体  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `config` | `Union type` | 否 | 所生成令牌的方法特定配置。联合字段 `config` 只能为以下之一： |
| `config.bidiGenerateContentSetup` | `BidiGenerateContentSetup` | 否 | 可选。仅限输入。不可变。专用于 `BidiGenerateContent` 的配置。 |
| `config.bidiGenerateContentSetup.model` | `string` | 是 | 模型的资源名称。用作要使用的 Model 的 ID。格式：`models/{model}` |
| `config.bidiGenerateContentSetup.generationConfig` | `GenerationConfig` | 否 | 可选。生成配置。不支持以下字段：- `response_logprobs` - `response_mime_type` - `logprobs` - `response_schema` - `response_json_schema` - `stop_sequence` - `skip_response_cache` - `routing_config` - `audio_timestamp` |
| `config.bidiGenerateContentSetup.generationConfig.candidateCount` | `integer` | 否 | 可选。要返回的生成响应数量。若未设置，默认为 1。请注意，这在上代模型（Gemini 1.0 系列）上不起作用。 |
| `config.bidiGenerateContentSetup.generationConfig.stopSequences` | `string array` | 否 | 可选。用于停止输出生成的字符序列集合（最多 5 个）。若指定，API 将在首次出现某个 `stop_sequence` 时停止。停止序列不会包含在响应中。 |
| `config.bidiGenerateContentSetup.generationConfig.maxOutputTokens` | `integer` | 否 | 可选。响应候选中包含的最大 token 数。注意：默认值因模型而异，请参见 `getModel` 函数返回的 `Model` 的 `Model.output_token_limit` 属性。 |
| `config.bidiGenerateContentSetup.generationConfig.temperature` | `number` | 否 | 可选。控制输出的随机性。注意：默认值因模型而异，请参见 `getModel` 函数返回的 `Model` 的 `Model.temperature` 属性。取值范围为 [0.0, 2.0]。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `config.bidiGenerateContentSetup.generationConfig.topP` | `number` | 否 | 可选。采样时考虑 token 的最大累积概率。模型使用 Top-k 与 Top-p（核）采样相结合的方式。Token 按其分配的概率排序，因此只考虑最可能的 token。Top-k 采样直接限制要考虑的最大 token 数，而核采样基于累积概率限制 token 数。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示模型不应用 top-k 采样，也不允许在请求中设置 `top_k`。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `config.bidiGenerateContentSetup.generationConfig.topK` | `integer` | 否 | 可选。采样时要考虑的最大 token 数。Gemini 模型使用 Top-p（核）采样或 Top-k 与核采样的组合。Top-k 采样考虑最可能的 `top_k` 个 token 集合。使用核采样的模型不允许设置 top_k。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示模型不应用 top-k 采样，也不允许在请求中设置 `top_k`。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `config.bidiGenerateContentSetup.generationConfig.seed` | `integer` | 否 | 可选。解码使用的种子。若未设置，请求将使用随机生成的种子。 |
| `config.bidiGenerateContentSetup.generationConfig.responseMimeType` | `string` | 否 | 可选。所生成候选文本的 MIME 类型。支持的 MIME 类型包括：`text/plain`：（默认）文本输出。`application/json`：响应候选中返回 JSON 响应。`text/x.enum`：响应候选中以字符串形式返回 ENUM。有关所有支持的文本 MIME 类型列表，请参阅[文档](/docs/file-input-methods#text-file-types)。 |
| `config.bidiGenerateContentSetup.generationConfig.responseJsonSchema` | `object` | 否 | 可选。内部细节。请使用 `responseJsonSchema` 而非此字段。 |
| `config.bidiGenerateContentSetup.generationConfig.presencePenalty` | `number` | 否 | 可选。如果下一个 token 已在响应中出现过，则对其 logprobs 施加存在惩罚。此惩罚为二元开关，与 token 使用次数（第一次之后）无关。如需随每次使用而递增的惩罚，请使用 frequency_penalty。正惩罚会抑制使用响应中已出现过的 token，从而扩大词汇量。负惩罚会鼓励使用响应中已出现过的 token，从而缩小词汇量。 |
| `config.bidiGenerateContentSetup.generationConfig.frequencyPenalty` | `number` | 否 | 可选。对下一个 token 的 logprobs 施加频率惩罚，惩罚值乘以该 token 目前已在响应中出现的次数。正惩罚会抑制使用已出现过的 token，抑制程度与使用次数成正比：某个 token 使用得越多，模型再次使用该 token 就越困难，从而扩大响应的词汇范围。注意：*负*惩罚会鼓励模型重复使用 token，程度与使用次数成正比。较小的负值会缩小响应的词汇范围。较大的负值会导致模型开始重复某个常见 token，直到达到 max_output_tokens 上限。 |
| `config.bidiGenerateContentSetup.generationConfig.responseLogprobs` | `boolean` | 否 | 可选。若为 true，则在响应中导出 logprobs 结果。 |
| `config.bidiGenerateContentSetup.generationConfig.logprobs` | `integer` | 否 | 可选。仅在 response_logprobs=True 时有效。此字段设置每个解码步骤在 Candidate.logprobs_result 中返回的 top logprobs 数量（包括所选候选）。该数值必须在 [0, 20] 范围内。 |
| `config.bidiGenerateContentSetup.generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | 可选。启用增强的公民类回答。并非所有模型都提供此功能。 |
| `config.bidiGenerateContentSetup.generationConfig.responseModalities` | `string enum array` | 否 | 可选。请求的响应模态。表示模型可以返回且响应中应包含的模态集合。这与响应的模态完全匹配。一个模型可能有多种受支持的模态组合。如果请求的模态与任何受支持的组合都不匹配，将返回错误。空列表等同于仅请求文本。可选值：`MODALITY_UNSPECIFIED`：默认值。`TEXT`：表示模型应返回文本。`IMAGE`：表示模型应返回图像。`AUDIO`：表示模型应返回音频。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig` | `SpeechConfig` | 否 | 可选。语音生成配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | 单语音输出时的配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能为以下之一： |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | 可选。多说话人设置的配置。它与 voice_config 字段互斥。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | 所有启用的说话人语音。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | 要使用的说话人名称。应与提示中的名称一致。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | 要使用的语音配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能为以下之一： |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.languageCode` | `string` | 否 | 可选。用户为应用配置的 IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 语言代码。用于语音识别和合成。有效值包括：`de-DE`、`en-AU`、`en-GB`、`en-IN`、`en-US`、`es-US`、`fr-FR`、`hi-IN`、`pt-BR`、`ar-XA`、`es-ES`、`fr-CA`、`id-ID`、`it-IT`、`ja-JP`、`tr-TR`、`vi-VN`、`bn-IN`、`gu-IN`、`kn-IN`、`ml-IN`、`mr-IN`、`ta-IN`、`te-IN`、`nl-NL`、`ko-KR`、`cmn-CN`、`pl-PL`、`ru-RU` 和 `th-TH`。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.textNormalization` | `string enum` | 否 | 可选。控制语音合成前的文本规范化。可选值：`TEXT_NORMALIZATION_UNSPECIFIED`：未指定文本规范化模式。默认为 `AUTO`。`AUTO`：根据模型和语音模式自动决定是否应用文本规范化。`ENABLED`：对数字、货币、日期和单位启用文本规范化。`DISABLED`：对已规范化或拼音输入禁用文本规范化。 |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | 可选。思考功能配置。对不支持思考的模型设置此字段将返回错误。 |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | 指示是否在响应中包含思考内容。若为 true，仅在思考内容可用时返回。 |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | 模型应生成的思考 token 数。 |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | 可选。控制模型在生成响应前内部推理过程的最大深度。默认值取决于模型。详情请参阅[思考级别指南](/docs/thinking#thinking-levels)。建议用于 Gemini 3 或更高版本的模型。对更早的模型使用会报错。可选值：`THINKING_LEVEL_UNSPECIFIED`：默认值。`MINIMAL`：极少或无思考。`LOW`：低思考级别。`MEDIUM`：中等思考级别。`HIGH`：高思考级别。`XHIGH`：超高思考级别。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig` | `ImageConfig` | 否 | 可选。图像生成配置。对不支持这些配置选项的模型设置此字段将返回错误。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.aspectRatio` | `string` | 否 | 可选。要生成图像的宽高比。支持的宽高比：`1:1`、`1:4`、`4:1`、`1:8`、`8:1`、`2:3`、`3:2`、`3:4`、`4:3`、`4:5`、`5:4`、`9:16`、`16:9` 或 `21:9`。若未指定，模型将根据提供的任何参考图像选择默认宽高比。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.imageSize` | `string` | 否 | 可选。指定生成图像的尺寸。支持的值为 `512`、`1K`、`2K`、`4K`。若未指定，模型将使用默认值 `1K`。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.background` | `string enum` | 否 | 可选。生成图像的背景透明度模式。可选值：`BACKGROUND_UNSPECIFIED`：默认值。视为 `AUTO`。`AUTO`：模型根据提示自动决定背景是透明还是不透明。在输出 MIME 类型为 `image/png`、`image/jpeg` 或未设置时支持（未设置时，透明图像以 `image/png` 返回，不透明图像以 `image/jpeg` 返回）。`TRANSPARENT`：生成带透明背景的图像。在输出 MIME 类型为 `image/png` 或未设置时支持（未设置时返回 `image/png`）；当输出 MIME 类型为 `image/jpeg` 时会失败并返回 `INVALID_ARGUMENT`。`OPAQUE`：生成带不透明背景的图像。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.task` | `string enum` | 否 | 可选。可选的图像任务。若未设置，模型根据提示和输入图像决定要执行的操作。可选值：`TASK_UNSPECIFIED`：模型根据提示和输入图像决定要执行的操作。`UPSCALE`：将输入图像放大到 `image_size`，不改变其内容。按输入顺序为每张输入图像返回一张图像。`SVG_LAYERING`：以分离的 SVG 图层形式生成图像。 |
| `config.bidiGenerateContentSetup.generationConfig.mediaResolution` | `string enum` | 否 | 可选。若指定，将使用指定的媒体分辨率。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低（64 个 token）。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中（256 个 token）。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高（带缩放重构图，256 个 token）。 |
| `config.bidiGenerateContentSetup.generationConfig.enableAffectiveDialog` | `boolean` | 否 | 可选。若启用，模型将检测情绪并相应调整回复。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | 可选。响应输出格式配置。允许以扁平结构按模态（文本、音频、图像）指定输出配置。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | 可选。文本输出格式配置。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | 可选。文本输出的 MIME 类型。可选值：`MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。`APPLICATION_JSON`：JSON 输出格式。`TEXT_PLAIN`：纯文本输出格式。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.text.schema` | `object` | 否 | 可选。输出应遵循的 JSON 架构。仅当 mime_type 为 APPLICATION_JSON 时适用。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | 可选。音频输出格式配置。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | 可选。音频输出的 MIME 类型。可选值：`MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。`AUDIO_MP3`：MP3 音频格式。`AUDIO_OGG_OPUS`：OGG Opus 音频格式。`AUDIO_L16`：原始 PCM（L16）音频格式。`AUDIO_WAV`：WAV 音频格式。`AUDIO_ALAW`：A-law 音频格式。`AUDIO_MULAW`：Mu-law 音频格式。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | 可选。音频输出的传输模式。可选值：`DELIVERY_UNSPECIFIED`：默认值。此值未使用。`INLINE`：音频数据内联返回在响应中。`URI`：音频数据以 URI 形式返回。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | 可选。采样率（Hz）。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | 可选。比特率（bps）。仅适用于压缩格式（MP3、Opus）。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | 可选。图像输出格式配置。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | 可选。图像输出的 MIME 类型。可选值：`MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。`IMAGE_JPEG`：JPEG 图像格式。`IMAGE_PNG`：PNG 图像格式。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.delivery` | `string enum` | 否 | 可选。图像输出的传输模式。可选值：`DELIVERY_UNSPECIFIED`：默认值。此值未使用。`INLINE`：图像数据内联返回在响应中。`URI`：图像数据以 URI 形式返回。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | 可选。图像输出的宽高比。可选值：`ASPECT_RATIO_UNSPECIFIED`：默认值。此值未使用。`ASPECT_RATIO_ONE_BY_ONE`：1:1 宽高比。`ASPECT_RATIO_TWO_BY_THREE`：2:3 宽高比。`ASPECT_RATIO_THREE_BY_TWO`：3:2 宽高比。`ASPECT_RATIO_THREE_BY_FOUR`：3:4 宽高比。`ASPECT_RATIO_FOUR_BY_THREE`：4:3 宽高比。`ASPECT_RATIO_FOUR_BY_FIVE`：4:5 宽高比。`ASPECT_RATIO_FIVE_BY_FOUR`：5:4 宽高比。`ASPECT_RATIO_NINE_BY_SIXTEEN`：9:16 宽高比。`ASPECT_RATIO_SIXTEEN_BY_NINE`：16:9 宽高比。`ASPECT_RATIO_TWENTY_ONE_BY_NINE`：21:9 宽高比。`ASPECT_RATIO_ONE_BY_EIGHT`：1:8 宽高比。`ASPECT_RATIO_EIGHT_BY_ONE`：8:1 宽高比。`ASPECT_RATIO_ONE_BY_FOUR`：1:4 宽高比。`ASPECT_RATIO_FOUR_BY_ONE`：4:1 宽高比。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | 可选。图像输出的尺寸。可选值：`IMAGE_SIZE_UNSPECIFIED`：默认值。此值未使用。`IMAGE_SIZE_FIVE_TWELVE`：512px 图像尺寸。`IMAGE_SIZE_ONE_K`：1K 图像尺寸。`IMAGE_SIZE_TWO_K`：2K 图像尺寸。`IMAGE_SIZE_FOUR_K`：4K 图像尺寸。 |
| `config.bidiGenerateContentSetup.generationConfig.translationConfig` | `TranslationConfig` | 否 | 可选。实时语音到语音翻译配置。仅由 Live API（通过 WebSocket 的 `BidiGenerateContent` / `BidiGenerateContentConstrained`）配合 `gemini-4-live-translate` 等 Live Translate 模型支持。不支持一元 `generateContent`、`streamGenerateContent` 或 Batch API。 |
| `config.bidiGenerateContentSetup.generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | 翻译的目标语言。支持的值为 BCP-47 语言代码（例如 "en"、"es"、"fr"）。 |
| `config.bidiGenerateContentSetup.generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | 可选。若为 true，当目标语言被说出时模型将生成音频，本质上即复述输入。若为 false，则不会为目标语言生成音频。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | 可选。音频转录（语音识别）配置。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中出现的语言。若省略或为空，默认为自动语言检测。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名称、专有名词、行话）。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳生成。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | 可选。配置说话人分离。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | 可选。要通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会根据此文本评估音频输入，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | 可选。配置转录模式。支持的值为 `VERBATIM`、`SMART`。若未指定，默认为 `VERBATIM` 转录。在 `SMART` 模式下，模型会执行不流畅内容移除（消除填充词、重复和虚假开头）、轻度语法清理、自动格式化（段落、项目符号、编号列表）以及细微的用户编辑（内联自我纠正）。时间戳和说话人分离与 `SMART` 模式不兼容。可选值：`MODE_UNSPECIFIED`：未指定转录模式。`VERBATIM`：逐字转录模式。`SMART`：智能转录模式。 |
| `config.bidiGenerateContentSetup.systemInstruction` | [`Content`](/api-reference/generate-content/create-token#Resource:Content) | 否 | 可选。用户为模型提供的系统指令。注意：各部分中只应使用文本，且每个部分的内容会位于单独的段落中。 |
| `config.bidiGenerateContentSetup.tools` | [`Tool`](/api-reference/generate-content/create-token#Resource:Tool) `array` | 否 | 可选。模型可用于生成下一个响应的 `Tools` 列表。[`Tool`](/api-reference/generate-content/create-token#Resource:Tool) 是一段代码，使系统能够与外部系统交互，在模型的知识和范围之外执行一项或多项操作。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig` | `RealtimeInputConfig` | 否 | 可选。配置实时输入的处理方式。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection` | `AutomaticActivityDetection` | 否 | 可选。若未设置，默认启用自动活动检测。若禁用自动语音检测，客户端必须发送活动信号。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.disabled` | `boolean` | 否 | 可选。若启用（默认），检测到的语音和文本输入都计为活动。若禁用，客户端必须发送活动信号。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.startOfSpeechSensitivity` | `string enum` | 否 | 可选。决定检测到语音的可能性。可选值：`START_SENSITIVITY_UNSPECIFIED`：默认值为 START_SENSITIVITY_HIGH。`START_SENSITIVITY_HIGH`：自动检测会更频繁地检测到语音开始。`START_SENSITIVITY_LOW`：自动检测会更少地检测到语音开始。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.prefixPaddingMs` | `integer` | 否 | 可选。检测到语音之前要包含的音频时长（毫秒）。这种回看可确保模型捕获完整的语音起始部分，包括可能在语音活动检测触发之前就已开始的第一音节。值过小可能导致单词开头被截断。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.endOfSpeechSensitivity` | `string enum` | 否 | 可选。决定已检测到的语音结束的可能性。可选值：`END_SENSITIVITY_UNSPECIFIED`：默认值为 END_SENSITIVITY_HIGH。`END_SENSITIVITY_HIGH`：自动检测会更频繁地结束语音。`END_SENSITIVITY_LOW`：自动检测会更少地结束语音。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.silenceDurationMs` | `integer` | 否 | 可选。提交语音结束前所需的检测到的非语音（例如静音）时长。此值越大，语音间隙在不打断用户活动的情况下可以越长，但会增加模型的延迟。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.activityHandling` | `ActivityHandling` | 否 | 可选。定义活动会产生什么效果。可选值：`ACTIVITY_HANDLING_UNSPECIFIED`：若未指定，默认行为为 `START_OF_ACTIVITY_INTERRUPTS`。`START_OF_ACTIVITY_INTERRUPTS`：若为 true，活动开始将打断模型的响应（也称为“插话”）。模型当前的响应会在打断的时刻被切断。这是默认行为。`NO_INTERRUPTION`：模型的响应不会被中断。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.turnCoverage` | `string enum` | 否 | 可选。定义哪些输入包含在用户回合中。可选值：`TURN_COVERAGE_UNSPECIFIED`：若未指定，将根据模型选择默认行为。例如，对于 Gemini 2.5，默认值为 `TURN_INCLUDES_ONLY_ACTIVITY`，而对于 Gemini 3.1 及更高版本，默认为 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`。`TURN_INCLUDES_ONLY_ACTIVITY`：包含自上一回合以来的活动，不包括不活动（例如音频流上的静音）。`TURN_INCLUDES_ALL_INPUT`：包含自上一回合以来的所有实时输入，包括不活动（例如音频流上的静音）。`TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`：包含自上一回合以来的音频活动和所有视频。在自动活动检测下，音频活动指语音，不包括静音。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.interimTranscriptTimestampEnabled` | `boolean` | 否 | 可选。配置临时转写时间戳。 |
| `config.bidiGenerateContentSetup.sessionResumption` | `SessionResumptionConfig` | 否 | 可选。配置会话恢复机制。若包含，服务器将发送 `SessionResumptionUpdate` 消息。 |
| `config.bidiGenerateContentSetup.sessionResumption.handle` | `string` | 否 | 先前会话的句柄。若不存在，则创建新会话。会话句柄来自先前连接中的 `SessionResumptionUpdate.token` 值。 |
| `config.bidiGenerateContentSetup.contextWindowCompression` | `ContextWindowCompressionConfig` | 否 | 可选。配置上下文窗口压缩机制。若包含，当上下文大小超过配置的长度时，服务器将自动缩减上下文大小。 |
| `config.bidiGenerateContentSetup.contextWindowCompression.compressionMechanism` | `Union type` | 否 | 所使用的上下文窗口压缩机制。联合字段 `compressionMechanism` 只能为以下之一： |
| `config.bidiGenerateContentSetup.contextWindowCompression.compressionMechanism.slidingWindow` | `SlidingWindow` | 否 | 滑动窗口机制。 |
| `config.bidiGenerateContentSetup.contextWindowCompression.compressionMechanism.slidingWindow.targetTokens` | `string` | 否 | 要保留的目标 token 数。默认值为 trigger_tokens/2。丢弃部分上下文窗口会导致临时延迟增加，因此应校准此值以避免频繁的压缩操作。 |
| `config.bidiGenerateContentSetup.contextWindowCompression.triggerTokens` | `string` | 否 | （运行回合之前）触发上下文窗口压缩所需的 token 数。可用于在质量与延迟之间取得平衡，因为较短的上下文窗口可能会使模型响应更快。但是，任何压缩操作都会导致临时延迟增加，因此不应频繁触发。若未设置，默认值为模型上下文窗口上限的 80%。这为下一个用户请求/模型响应留出 20%。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription` | `AudioTranscriptionConfig` | 否 | 可选。若设置，启用语音输入的转写。若已配置，转写将与输入音频语言对齐。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中出现的语言。若省略或为空，默认为自动语言检测。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名称、专有名词、行话）。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳生成。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.diarization` | `boolean` | 否 | 可选。配置说话人分离。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.sourceText` | `string` | 否 | 可选。要通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会根据此文本评估音频输入，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.mode` | `string enum` | 否 | 可选。配置转录模式。支持的值为 `VERBATIM`、`SMART`。若未指定，默认为 `VERBATIM` 转录。在 `SMART` 模式下，模型会执行不流畅内容移除（消除填充词、重复和虚假开头）、轻度语法清理、自动格式化（段落、项目符号、编号列表）以及细微的用户编辑（内联自我纠正）。时间戳和说话人分离与 `SMART` 模式不兼容。可选值：`MODE_UNSPECIFIED`：未指定转录模式。`VERBATIM`：逐字转录模式。`SMART`：智能转录模式。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription` | `AudioTranscriptionConfig` | 否 | 可选。若设置，启用模型音频输出的转写。若已配置，转写将与为输出音频指定的语言代码对齐。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中出现的语言。若省略或为空，默认为自动语言检测。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名称、专有名词、行话）。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳生成。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.diarization` | `boolean` | 否 | 可选。配置说话人分离。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.sourceText` | `string` | 否 | 可选。要通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会根据此文本评估音频输入，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.mode` | `string enum` | 否 | 可选。配置转录模式。支持的值为 `VERBATIM`、`SMART`。若未指定，默认为 `VERBATIM` 转录。在 `SMART` 模式下，模型会执行不流畅内容移除（消除填充词、重复和虚假开头）、轻度语法清理、自动格式化（段落、项目符号、编号列表）以及细微的用户编辑（内联自我纠正）。时间戳和说话人分离与 `SMART` 模式不兼容。可选值：`MODE_UNSPECIFIED`：未指定转录模式。`VERBATIM`：逐字转录模式。`SMART`：智能转录模式。 |
| `config.bidiGenerateContentSetup.proactivity` | `ProactivityConfig` | 否 | 可选。配置模型的主动性。这允许模型主动响应输入，并忽略无关输入。 |
| `config.bidiGenerateContentSetup.proactivity.proactiveAudio` | `boolean` | 否 | 可选。若启用，模型可以拒绝响应最后一个提示。例如，这允许模型忽略脱离上下文的语音，或者在用户尚未提出请求时保持沉默。 |
| `config.bidiGenerateContentSetup.proactivity.proactiveVideo` | `boolean` | 否 | 可选。若启用，系统可能会在每收到一张图像时触发一次生成。这要求启用 `proactive_audio`。生成速率取决于传入图像的速率，可能会导致成本显著增加。 |
| `config.bidiGenerateContentSetup.historyConfig` | `HistoryConfig` | 否 | 可选。配置客户端与服务器之间的历史记录交换。 |
| `config.bidiGenerateContentSetup.historyConfig.initialHistoryInClientContent` | `boolean` | 否 | 可选。若为 true，在发送 `setup_complete` 后，服务器将等待并首先处理 `client_content` 消息，直到 `turn_complete` 为 `true`。此初始历史不会触发模型调用，且可能以 `MODEL` 角色结束。在 `turn_complete` 为 `true` 后，客户端可以通过 `realtime_input` 开始实时对话。 |
| `config.bidiGenerateContentSetup.labels` | `object` | 否 | 可选。带有用户定义元数据的标签。可选。标签必须遵循标准统一 Cloud 标签要求：- 标签键必须以字母开头。- 标签键和值的长度不得超过 63 个字符（Unicode 码点），且只能包含小写字母、数字、下划线和短划线。- 允许使用国际字符。用法：- 来自聚合器的安全标识符：使用键 `safety_identifier`（例如 `{"safety_identifier": "user_session_123"}`） |
| `expireTime` | `string` | 否 | 可选。仅限输入。不可变。一个可选时间，超过该时间后，使用所生成令牌的 BidiGenerateContent 会话中的消息将被拒绝。（Gemini 可能会在此时间后抢先关闭会话。）若未设置，默认为未来 30 分钟。若设置，该值必须小于未来 20 小时。 |
| `newSessionExpireTime` | `string` | 否 | 可选。仅限输入。不可变。超过此时间后，使用本请求所生成令牌的新 Live API 会话将被拒绝。若未设置，默认为未来 60 秒。若设置，该值必须小于未来 20 小时。 |
| `uses` | `integer` | 否 | 可选。仅限输入。不可变。该令牌可被使用的次数。若此值为零，则不施加限制。恢复 Live API 会话不计为一次使用。若未指定，默认为 1。 |
| `fieldMask` | `string` | 否 | 可选。仅限输入。不可变。若 field_mask 为空且未提供 `bidi_generate_content_setup`，则有效的 `BidiGenerateContentSetup` 消息取自 Live API 连接。若 field_mask 为空且*确实*提供了 `bidi_generate_content_setup`，则有效的 `BidiGenerateContentSetup` 消息完全取自本请求中的 `bidi_generate_content_setup`。Live API 连接中的设置消息将被忽略。若 field_mask 不为空，则 `bidi_generate_content_setup` 中的相应字段将覆盖 Live API 连接中设置消息的字段。 |


**请求示例** 


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/auth_tokens" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | 仅输出。标识符。令牌本身。 |


**响应示例** 

```json
{
  "bidiGenerateContentSetup": {
    "model": "string",
    "generationConfig": {
      "candidateCount": 0,
      "stopSequences": [
        "string"
      ],
      "maxOutputTokens": 0,
      "temperature": 0.0,
      "topP": 0.0,
      "topK": 0,
      "seed": 0,
      "responseMimeType": "string",
      "responseJsonSchema": {},
      "presencePenalty": 0.0,
      "frequencyPenalty": 0.0,
      "responseLogprobs": true,
      "logprobs": 0,
      "enableEnhancedCivicAnswers": true,
      "responseModalities": [
        "MODALITY_UNSPECIFIED"
      ],
      "speechConfig": {
        "voiceConfig": {
          "prebuiltVoiceConfig": "...",
          "voice": "string"
        },
        "multiSpeakerVoiceConfig": {
          "speakerVoiceConfigs": [
            "..."
          ]
        },
        "languageCode": "string",
        "textNormalization": "TEXT_NORMALIZATION_UNSPECIFIED"
      },
      "thinkingConfig": {
        "includeThoughts": true,
        "thinkingBudget": 0,
        "thinkingLevel": "THINKING_LEVEL_UNSPECIFIED"
      },
      "imageConfig": {
        "aspectRatio": "string",
        "imageSize": "string",
        "background": "BACKGROUND_UNSPECIFIED",
        "task": "TASK_UNSPECIFIED"
      },
      "mediaResolution": "MEDIA_RESOLUTION_UNSPECIFIED",
      "enableAffectiveDialog": true,
      "responseFormat": {
        "text": {
          "mimeType": "MIME_TYPE_UNSPECIFIED",
          "schema": {}
        },
        "audio": {
          "mimeType": "MIME_TYPE_UNSPECIFIED",
          "delivery": "DELIVERY_UNSPECIFIED",
          "sampleRate": 0,
          "bitRate": 0
        },
        "image": {
          "mimeType": "MIME_TYPE_UNSPECIFIED",
          "delivery": "DELIVERY_UNSPECIFIED",
          "aspectRatio": "ASPECT_RATIO_UNSPECIFIED",
          "imageSize": "IMAGE_SIZE_UNSPECIFIED"
        }
      },
      "translationConfig": {
        "targetLanguageCode": "string",
        "echoTargetLanguage": true
      },
      "audioTranscriptionConfig": {
        "languageCodes": [
          "string"
        ],
        "customVocabulary": [
          "string"
        ],
        "wordTimestamp": true,
        "diarization": true,
        "sourceText": "string",
        "mode": "MODE_UNSPECIFIED"
      }
    },
    "systemInstruction": {
      "parts": [
        {
          "text": "string",
          "inlineData": {
            "mimeType": "...",
            "data": "...",
            "displayName": "..."
          },
          "functionCall": {
            "name": "...",
            "id": "...",
            "args": "..."
          },
          "functionResponse": {
            "name": "...",
            "response": "...",
            "id": "...",
            "parts": "...",
            "willContinue": "...",
            "scheduling": "..."
          },
          "fileData": {
            "fileUri": "...",
            "mimeType": "...",
            "displayName": "..."
          },
          "executableCode": {
            "language": "...",
            "code": "...",
            "id": "..."
          },
          "codeExecutionResult": {
            "outcome": "...",
            "id": "...",
            "output": "..."
          },
          "toolCall": {
            "toolType": "...",
            "id": "...",
            "toolName": "...",
            "args": "..."
          },
          "toolResponse": {
            "toolType": "...",
            "id": "...",
            "response": "..."
          },
          "videoMetadata": {
            "startOffset": "...",
            "endOffset": "...",
            "fps": "...",
            "contentLayers": "..."
          },
          "documentMetadata": {
            "startPage": "...",
            "endPage": "...",
            "contentLayers": "..."
          },
          "spreadsheetMetadata": {
            "visibleCells": "...",
            "sheetIndex": "...",
            "contentLayers": "..."
          },
          "audioMetadata": {
            "startOffset": "...",
            "endOffset": "..."
          },
          "thought": true,
          "thoughtSignature": "string",
          "partMetadata": {},
          "mediaResolution": {
            "level": "..."
          },
          "mediaProcessing": "MEDIA_PROCESSING_UNSPECIFIED",
          "audioTranscription": {
            "text": "...",
            "speakerLabel": "...",
            "words": "...",
            "languageCode": "..."
          },
          "speechMetadata": {
            "speaker": "...",
            "style": "..."
          },
          "imageMetadata": {
            "referenceType": "..."
          }
        }
      ],
      "role": "string"
    },
    "tools": [
      {
        "functionDeclarations": [
          {
            "name": "string",
            "description": "string",
            "parameters": "...",
            "parametersJsonSchema": {},
            "response": "...",
            "responseJsonSchema": {},
            "behavior": "UNSPECIFIED"
          }
        ],
        "googleSearchRetrieval": {
          "dynamicRetrievalConfig": {
            "mode": "...",
            "dynamicThreshold": "..."
          }
        },
        "codeExecution": {},
        "googleSearch": {
          "timeRangeFilter": {
            "startTime": "...",
            "endTime": "..."
          },
          "searchTypes": {
            "webSearch": "...",
            "imageSearch": "..."
          }
        },
        "computerUse": {
          "environment": "ENVIRONMENT_UNSPECIFIED",
          "excludedPredefinedFunctions": [
            "string"
          ],
          "enablePromptInjectionDetection": true,
          "disabledSafetyPolicies": [
            "SAFETY_POLICY_UNSPECIFIED"
          ]
        },
        "urlContext": {},
        "fileSearch": {
          "fileSearchStoreNames": [
            "string"
          ],
          "topK": 0,
          "metadataFilter": "string"
        },
        "mcpServers": [
          {
            "streamableHttpTransport": "...",
            "name": "string"
          }
        ],
        "googleMaps": {
          "enableWidget": true
        }
      }
    ],
    "realtimeInputConfig": {
      "automaticActivityDetection": {
        "disabled": true,
        "startOfSpeechSensitivity": "START_SENSITIVITY_UNSPECIFIED",
        "prefixPaddingMs": 0,
        "endOfSpeechSensitivity": "END_SENSITIVITY_UNSPECIFIED",
        "silenceDurationMs": 0
      },
      "activityHandling": "ACTIVITY_HANDLING_UNSPECIFIED",
      "turnCoverage": "TURN_COVERAGE_UNSPECIFIED",
      "interimTranscriptTimestampEnabled": true
    },
    "sessionResumption": {
      "handle": "string"
    },
    "contextWindowCompression": {
      "slidingWindow": {
        "targetTokens": "string"
      },
      "triggerTokens": "string"
    },
    "inputAudioTranscription": {
      "languageCodes": [
        "string"
      ],
      "customVocabulary": [
        "string"
      ],
      "wordTimestamp": true,
      "diarization": true,
      "sourceText": "string",
      "mode": "MODE_UNSPECIFIED"
    },
    "outputAudioTranscription": {
      "languageCodes": [
        "string"
      ],
      "customVocabulary": [
        "string"
      ],
      "wordTimestamp": true,
      "diarization": true,
      "sourceText": "string",
      "mode": "MODE_UNSPECIFIED"
    },
    "proactivity": {
      "proactiveAudio": true,
      "proactiveVideo": true
    },
    "historyConfig": {
      "initialHistoryInClientContent": true
    },
    "labels": {}
  },
  "name": "string",
  "expireTime": "string",
  "newSessionExpireTime": "string",
  "uses": 0,
  "fieldMask": "string"
}
```


## 数据模型  

### Content  

包含消息多部分内容的基础结构化数据类型。

A [`Content`](/api-reference/generate-content/create-token#Resource:Content) 包含 `role` 字段，用于指定 [`Content`](/api-reference/generate-content/create-token#Resource:Content)
的生成方；还包含 `parts` 字段，其中含有构成该消息回合内容的多部分数据。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各部分可以具有不同的 MIME 类型。 |
| `parts.data` | `Union type` | 否 | 联合字段 `data` 只能为以下之一： |
| `parts.data.text` | `string` | 否 | 内联文本。 |
| `parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的类型的示例：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用程序：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作 blob 引用标识符。 |
| `parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，包含表示 `FunctionDeclaration.name` 的字符串及参数及其值。 |
| `parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行 `function_call` 并返回带有匹配 `id` 的响应。 |
| `parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串以及包含函数任何输出的结构化 JSON 对象，用作模型的上下文。 |
| `parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别是，如果函数调用执行失败，响应可以包含 "error" 键以向模型返回错误详情。可以通过使用包含单个 "$ref" 键的子对象来包含多媒体，该键的值为保存多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。请参阅[多模态函数响应](/docs/function-calling#multimodal)。 |
| `parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各部分可以具有不同的 IANA MIME 类型。 |
| `parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能为以下之一： |
| `parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分 blob，并从 `FunctionResponse.response` 引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而将函数调用转变为生成器。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。若设为 false，将来的响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False`，以表示函数调用已结束。这可能仍会触发模型生成。为避免触发生成并结束函数调用，还需将 `scheduling` 设置为 `SILENT`。 |
| `parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应在对话中的调度方式。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。默认为 WHEN_IDLE。可选值：`SCHEDULING_UNSPECIFIED`：此值未使用。`SILENT`：仅将结果添加到对话上下文，不打断或触发生成。`WHEN_IDLE`：将结果添加到对话上下文，并在不打断进行中生成的情况下提示生成输出。`INTERRUPT`：将结果添加到对话上下文，打断进行中的生成并提示生成输出。 |
| `parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `parts.data.executableCode` | `ExecutableCode` | 否 | 模型生成的、用于执行的代码。 |
| `parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值：`LANGUAGE_UNSPECIFIED`：未指定语言。此值不应使用。`PYTHON`：Python >= 3.10，可用 numpy 和 simpy。Python 是默认语言。 |
| `parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器将返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值：`OUTCOME_UNSPECIFIED`：未指定状态。此值不应使用。`OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如有）。`OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如有）。`OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所对应的 `ExecutableCode` 部分的标识符。仅在相应的 `ExecutableCode` 具有 id 时才填充。 |
| `parts.data.codeExecutionResult.output` | `string` | 否 | 可选。当代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `parts.data.toolCall` | `ToolCall` | 否 | 服务器端工具调用。当模型预测应执行服务器端的工具调用时填充此字段。客户端应将此消息回传给 API。 |
| `parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器将返回带有匹配 `id` 的工具响应。 |
| `parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `parts.data.toolCall.args` | `object` | 否 | 可选。工具调用参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `parts.data.toolResponse` | `ToolResponse` | 否 | 服务器端 `ToolCall` 执行的输出。客户端用执行相应 `ToolCall` 的结果填充此字段。 |
| `parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 匹配。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所对应的工具调用的标识符。 |
| `parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `parts.thought` | `boolean` | 否 | 可选。指示该部分是否是模型的思考内容。 |
| `parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，以便在后续请求中复用。 |
| `parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪额外信息。例如，它可以是 Part 来源的文件/源名称，或复用多个 Part 流的方式。 |
| `parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转写。仅当此 Part 包含音频数据时才设置。 |
| `parts.audioTranscription.text` | `string` | 是 | 此音频片段的转写文本。 |
| `parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。在设置了说话人分离时存在。 |
| `parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的词级转写和时间信息。在设置了 word_timestamp 时存在。 |
| `parts.audioTranscription.words.word` | `string` | 是 | 该词的转写。 |
| `parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移。 |
| `parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移。 |
| `parts.audioTranscription.languageCode` | `string` | 否 | 可选。表示此音频片段检测到的语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `VERBATIM` 转录模式下会自动填充。 |
| `parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分、用于自定义其朗读或合成方式的元数据，例如指定说话人身份或说话风格。 |
| `parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的部分有效。 |
| `parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用此图像。可选值：`REFERENCE_TYPE_UNSPECIFIED`：默认值。未为图像分配蒙版编辑角色。`BASE_IMAGE`：要编辑的图像；蒙版应用于该图像。每回合最多一个。如果没有标记任何图像，模型会选择要编辑的图像。`MASK`：基础图像上的蒙版。白色像素标记要编辑的区域。每次蒙版编辑恰好一个；必须与基础图像的尺寸匹配。 |
| `role` | `string` | 否 | 可选。内容的生成方。必须为 'user' 或 'model'。对多轮对话很有用，否则可以留空或未设置。 |


### Schema  

[`Schema`](/api-reference/generate-content/create-token#Resource:Schema) 对象允许定义输入和输出数据类型。
这些类型可以是对象，也可以是基本类型和数组。
它表示 [OpenAPI 3.0 架构
对象](https://spec.openapis.org/oas/v3.0.3#schema) 的一个选定子集。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `Type` | 是 | 数据类型。可选值：`TYPE_UNSPECIFIED`：未指定，不应使用。`STRING`：字符串类型。`NUMBER`：数字类型。`INTEGER`：整数类型。`BOOLEAN`：布尔类型。`ARRAY`：数组类型。`OBJECT`：对象类型。`NULL`：空类型。 |
| `format` | `string` | 否 | 可选。数据的格式。允许任何值，但大多数值不会触发任何特殊功能。 |
| `title` | `string` | 否 | 可选。架构的标题。 |
| `description` | `string` | 否 | 可选。参数的简要说明。可以包含用法示例。参数说明可以格式化为 Markdown。 |
| `nullable` | `boolean` | 否 | 可选。指示该值是否可以为 null。 |
| `enum` | `string array` | 否 | 可选。Type.STRING 元素在 enum 格式下的可能值。例如，我们可以定义一个枚举 Direction 为：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `items` | [`Schema`](/api-reference/generate-content/create-token#Resource:Schema) | 否 | 可选。Type.ARRAY 元素的架构。 |
| `maxItems` | `string` | 否 | 可选。Type.ARRAY 元素的最大数量。 |
| `minItems` | `string` | 否 | 可选。Type.ARRAY 元素的最小数量。 |
| `properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `minProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最小数量。 |
| `maxProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最大数量。 |
| `minimum` | `number` | 否 | 可选。TYPE INTEGER 和 NUMBER 的架构字段 Type.INTEGER 和 Type.NUMBER 的最小值 |
| `maximum` | `number` | 否 | 可选。Type.INTEGER 和 Type.NUMBER 的最大值 |
| `minLength` | `string` | 否 | 可选。TYPE STRING 的架构字段 Type.STRING 的最小长度 |
| `maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于将字符串限制为正则表达式。 |
| `example` | `object` | 否 | 可选。对象的示例。仅在对象为根时填充。 |
| `anyOf` | [`Schema`](/api-reference/generate-content/create-token#Resource:Schema) `array` | 否 | 可选。该值应根据列表中的任何一个（或多个）子架构进行校验。 |
| `propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 open api 规范中的标准字段。用于确定响应中属性的顺序。 |
| `default` | `object` | 否 | 可选。字段的默认值。根据 JSON Schema，此字段旨在供文档生成器使用，不影响校验。因此此处包含它但会忽略它，以便发送带 `default` 字段的架构的开发者不会收到未知字段错误。 |


### Tool  

模型可用于生成响应的工具详情。

[`Tool`](/api-reference/generate-content/create-token#Resource:Tool) 是一段代码，使系统能够与外部系统交互，
在模型的知识和范围之外执行一项或多项操作。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionDeclarations` | `FunctionDeclaration array` | 否 | 可选。可供模型用于函数调用的 `FunctionDeclarations` 列表。模型或系统不会执行该函数。相反，定义的函数可能会作为 FunctionCall 返回给客户端并附带参数以便执行。模型可能决定通过填充响应中的 FunctionCall 来调用这些函数的子集。下一个对话回合可能包含 Content.role 为 "function" 的 FunctionResponse，作为下一个模型回合的生成上下文。 |
| `functionDeclarations.name` | `string` | 是 | 函数名称。必须为 a-z、A-Z、0-9，或包含下划线、冒号、点和短划线，最大长度为 128。 |
| `functionDeclarations.description` | `string` | 是 | 函数的简要说明。 |
| `functionDeclarations.parameters` | [`Schema`](/api-reference/generate-content/create-token#Resource:Schema) | 否 | 可选。描述此函数的参数。对应 Open API 3.03 Parameter Object：键（字符串）：参数名称。参数名称区分大小写。值（Schema）：定义参数所用类型的 Schema。 |
| `functionDeclarations.parametersJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述函数的参数。该架构必须描述一个对象，其属性为函数的参数。例如：`{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` 此字段与 `parameters` 互斥。 |
| `functionDeclarations.response` | [`Schema`](/api-reference/generate-content/create-token#Resource:Schema) | 否 | 可选。以 JSON Schema 格式描述此函数的输出。反映 Open API 3.03 响应对象。Schema 定义函数响应值所用的类型。 |
| `functionDeclarations.responseJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述此函数的输出。架构指定的值即为函数的响应值。此字段与 `response` 互斥。 |
| `functionDeclarations.behavior` | `string enum` | 否 | 可选。指定函数的 Behavior。目前仅由 BidiGenerateContent 方法支持。可选值：`UNSPECIFIED`：此值未使用。`BLOCKING`：若设置，系统将等待收到函数响应后再继续对话。`NON_BLOCKING`：若设置，系统不会等待收到函数响应，而是在维护用户与模型之间对话的同时，尝试在函数响应可用时处理它们。 |
| `googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | 可选。由 Google 搜索提供支持的检索工具。 |
| `googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | 指定给定源的动态检索配置。 |
| `googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | 动态检索中要使用的预测器模式。可选值：`MODE_UNSPECIFIED`：始终触发检索。`MODE_DYNAMIC`：仅在系统认为必要时运行检索。 |
| `googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | 动态检索中使用的阈值。若未设置，使用系统默认值。 |
| `codeExecution` | `CodeExecution` | 否 | 可选。使模型能够在生成过程中执行代码。 |
| `googleSearch` | `GoogleSearch` | 否 | 可选。GoogleSearch 工具类型。用于在 Model 中支持 Google 搜索的工具。由 Google 提供支持。 |
| `googleSearch.timeRangeFilter` | `Interval` | 否 | 可选。将搜索结果过滤到特定时间范围。如果客户设置了开始时间，则必须设置结束时间（反之亦然）。 |
| `googleSearch.timeRangeFilter.startTime` | `string` | 否 | 可选。区间的包含起始时间。若指定，匹配此区间的时间戳必须等于或晚于开始时间。 |
| `googleSearch.timeRangeFilter.endTime` | `string` | 否 | 可选。区间的排除结束时间。若指定，匹配此区间的时间戳必须早于结束时间。 |
| `googleSearch.searchTypes` | `SearchTypes` | 否 | 可选。要启用的搜索类型集合。若未设置，默认启用网页搜索。 |
| `googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | 可选。启用网页搜索。仅返回文本结果。 |
| `googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | 可选。启用图像搜索。返回图像字节。 |
| `computerUse` | `ComputerUse` | 否 | 可选。用于支持模型直接与计算机交互的工具。若启用，会自动填充计算机使用专用的函数声明。 |
| `computerUse.environment` | `string enum` | 是 | 所操作的环境。可选值：`ENVIRONMENT_UNSPECIFIED`：默认为浏览器。`ENVIRONMENT_BROWSER`：在 Web 浏览器中操作。`ENVIRONMENT_MOBILE`：在移动环境中操作。`ENVIRONMENT_DESKTOP`：在桌面环境中操作。 |
| `computerUse.excludedPredefinedFunctions` | `string array` | 否 | 可选。默认情况下，预定义函数会包含在最终模型调用中。其中一些可以显式排除在自动包含之外。这可以有两个目的：1. 使用更受限/不同的操作空间。2. 改进预定义函数的定义/指令。 |
| `computerUse.enablePromptInjectionDetection` | `boolean` | 否 | 可选。是否在计算机使用请求上启用提示注入检测检查。 |
| `computerUse.disabledSafetyPolicies` | `string enum array` | 否 | 可选。计算机使用中禁用的安全策略。可选值：`SAFETY_POLICY_UNSPECIFIED`：未指定安全策略。`FINANCIAL_TRANSACTIONS`：金融交易安全策略。`SENSITIVE_DATA_MODIFICATION`：敏感数据修改安全策略。`COMMUNICATION_TOOL`：通信工具安全策略（例如 Gmail、Chat、Meet）。`ACCOUNT_CREATION`：账户创建安全策略。`DATA_MODIFICATION`：数据修改安全策略。`USER_CONSENT_MANAGEMENT`：用户同意管理安全策略。`LEGAL_TERMS_AND_AGREEMENTS`：法律条款和协议安全策略。 |
| `urlContext` | `UrlContext` | 否 | 可选。用于支持 URL 上下文检索的工具。 |
| `fileSearch` | `FileSearch` | 否 | 可选。FileSearch 工具类型。用于从语义检索语料库中检索知识的工具。 |
| `fileSearch.fileSearchStoreNames` | `string array` | 是 | 要从中检索的 file_search_stores 名称。例如：`fileSearchStores/my-file-search-store-123` |
| `fileSearch.topK` | `integer` | 否 | 可选。要检索的语义检索分块数量。 |
| `fileSearch.metadataFilter` | `string` | 否 | 可选。应用于语义检索文档和分块的元数据过滤器。 |
| `mcpServers` | `McpServer array` | 否 | 可选。要连接的 MCP 服务器。 |
| `mcpServers.transport` | `Union type` | 否 | 用于连接到 MCPServer 的传输方式。联合字段 `transport` 只能为以下之一： |
| `mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | 可流式传输 HTTP 请求和响应的传输方式。 |
| `mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | MCPServer 端点的完整 URL。例如："https://api.example.com/mcp" |
| `mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | 可选：认证标头、超时等字段（如需要）。 |
| `mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | 常规操作的 HTTP 超时。 |
| `mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | SSE 读取操作的超时。 |
| `mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | 传输关闭时是否关闭客户端会话。 |
| `mcpServers.name` | `string` | 否 | MCPServer 的名称。 |
| `googleMaps` | `GoogleMaps` | 否 | 可选。允许使用与用户查询相关的地理空间上下文为模型响应提供依据的工具。 |
| `googleMaps.enableWidget` | `boolean` | 否 | 可选。是否在响应的 GroundingMetadata 中返回 widget context token。开发者可以使用 widget context token 渲染 Google 地图小组件，其中包含与模型在响应中引用的地点相关的地理空间上下文。 |
