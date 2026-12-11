---
title: 生成内容
description: 
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent`

Generates a model response given an input [`GenerateContentRequest`](/api-reference/generate-content/generate-content#request-body).
Refer to the [text generation
guide](/docs/text-generation) for detailed
usage information. Input capabilities differ between models, including
tuned models. Refer to the [model
guide](/docs/models) and [tuning
guide](/docs/model-tuning) for details.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | The model ID, for example `gemini-2.5-flash`. Forms the resource name `models/{model}`. |


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | The name of the `Model` to use for generating the completion. Format: `models/{model}`. |
| `contents` | [`Content`](/api-reference/generate-content/generate-content#Resource:Content) `array` | 是 | The content of the current conversation with the model. For single-turn queries, this is a single instance. For multi-turn queries like [chat](/docs/text-generation#multi-turn-conversations), this is a repeated field that contains the conversation history and the latest request. |
| `systemInstruction` | [`Content`](/api-reference/generate-content/generate-content#Resource:Content) | 否 | Optional. Developer set [system instruction(s)](/docs/text-generation#system-instructions). Currently, text only. |
| `tools` | [`Tool`](/api-reference/generate-content/generate-content#Resource:Tool) `array` | 否 | Optional. A list of `Tools` the `Model` may use to generate the next response. A [`Tool`](/api-reference/generate-content/generate-content#Resource:Tool) is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the `Model`. Supported [`Tool`](/api-reference/generate-content/generate-content#Resource:Tool)s are `Function` and `code_execution`. Refer to the [Function calling](/docs/function-calling) and the [Code execution](/docs/code-execution) guides to learn more. |
| `toolConfig` | `ToolConfig` | 否 | Optional. Tool configuration for any [`Tool`](/api-reference/generate-content/generate-content#Resource:Tool) specified in the request. Refer to the [Function calling guide](/docs/function-calling#function_calling_modes) for a usage example. |
| `toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | Optional. Function calling config. |
| `toolConfig.functionCallingConfig.mode` | `string enum` | 否 | Optional. Specifies the mode in which function calling should execute. If unspecified, the default value will be set to AUTO. 可选值： `MODE_UNSPECIFIED`: Unspecified function calling mode. This value should not be used. `AUTO`: Default model behavior, model decides to predict either a function call or a natural language response. `ANY`: Model is constrained to always predicting a function call only. If "allowed_function_names" are set, the predicted function call will be limited to any one of "allowed_function_names", else the predicted function call will be any one of the provided "function_declarations". `NONE`: Model will not predict any function call. Model behavior is same as when not passing any function declarations. `VALIDATED`: Model decides to predict either a function call or a natural language response, but will validate function calls with constrained decoding. If "allowed_function_names" are set, the predicted function call will be limited to any one of "allowed_function_names", else the predicted function call will be any one of the provided "function_declarations". |
| `toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | Optional. A set of function names that, when provided, limits the functions the model will call. This should only be set when the Mode is ANY or VALIDATED. Function names should match [FunctionDeclaration.name]. When set, model will predict a function call from only allowed function names. |
| `toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | Optional. Retrieval config. |
| `toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | Optional. The location of the user. |
| `toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | The latitude in degrees. It must be in the range [-90.0, +90.0]. |
| `toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | The longitude in degrees. It must be in the range [-180.0, +180.0]. |
| `toolConfig.retrievalConfig.languageCode` | `string` | 否 | Optional. The language code of the user. Language code for content. Use language tags defined by [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt). |
| `toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | Optional. If true, the API response will include the server-side tool calls and responses within the [`Content`](/api-reference/generate-content/generate-content#Resource:Content) message. This allows clients to observe the server's tool interactions. |
| `safetySettings` | [`SafetySetting`](/api-reference/generate-content/generate-content#Resource:SafetySetting) `array` | 否 | Optional. A list of unique [`SafetySetting`](/api-reference/generate-content/generate-content#Resource:SafetySetting) instances for blocking unsafe content. This will be enforced on the `GenerateContentRequest.contents` and `GenerateContentResponse.candidates`. There should not be more than one setting for each `SafetyCategory` type. The API will block any contents and responses that fail to meet the thresholds set by these settings. This list overrides the default settings for each `SafetyCategory` specified in the safety_settings. If there is no [`SafetySetting`](/api-reference/generate-content/generate-content#Resource:SafetySetting) for a given `SafetyCategory` provided in the list, the API will use the default safety setting for that category. Harm categories HARM_CATEGORY_HATE_SPEECH, HARM_CATEGORY_SEXUALLY_EXPLICIT, HARM_CATEGORY_DANGEROUS_CONTENT, HARM_CATEGORY_HARASSMENT, HARM_CATEGORY_CIVIC_INTEGRITY, HARM_CATEGORY_JAILBREAK are supported. Refer to the [guide](/docs/safety-settings) for detailed information on available safety settings. Also refer to the [Safety guidance](/docs/safety-guidance) to learn how to incorporate safety considerations in your AI applications. |
| `generationConfig` | `GenerationConfig` | 否 | Optional. Configuration options for model generation and outputs. |
| `generationConfig.candidateCount` | `integer` | 否 | Optional. Number of generated responses to return. If unset, this will default to 1. Please note that this doesn't work for previous generation models (Gemini 1.0 family) |
| `generationConfig.stopSequences` | `string array` | 否 | Optional. The set of character sequences (up to 5) that will stop output generation. If specified, the API will stop at the first appearance of a `stop_sequence`. The stop sequence will not be included as part of the response. |
| `generationConfig.maxOutputTokens` | `integer` | 否 | Optional. The maximum number of tokens to include in a response candidate. Note: The default value varies by model, see the `Model.output_token_limit` attribute of the `Model` returned from the `getModel` function. |
| `generationConfig.temperature` | `number` | 否 | Optional. Controls the randomness of the output. Note: The default value varies by model, see the `Model.temperature` attribute of the `Model` returned from the `getModel` function. Values can range from [0.0, 2.0]. This field is no longer supported and is silently ignored on Gemini 3.6 Flash and newer models. |
| `generationConfig.topP` | `number` | 否 | Optional. The maximum cumulative probability of tokens to consider when sampling. The model uses combined Top-k and Top-p (nucleus) sampling. Tokens are sorted based on their assigned probabilities so that only the most likely tokens are considered. Top-k sampling directly limits the maximum number of tokens to consider, while Nucleus sampling limits the number of tokens based on the cumulative probability. Note: The default value varies by `Model` and is specified by the`Model.top_p` attribute returned from the `getModel` function. An empty `top_k` attribute indicates that the model doesn't apply top-k sampling and doesn't allow setting `top_k` on requests. This field is no longer supported and is silently ignored on Gemini 3.6 Flash and newer models. |
| `generationConfig.topK` | `integer` | 否 | Optional. The maximum number of tokens to consider when sampling. Gemini models use Top-p (nucleus) sampling or a combination of Top-k and nucleus sampling. Top-k sampling considers the set of `top_k` most probable tokens. Models running with nucleus sampling don't allow top_k setting. Note: The default value varies by `Model` and is specified by the`Model.top_p` attribute returned from the `getModel` function. An empty `top_k` attribute indicates that the model doesn't apply top-k sampling and doesn't allow setting `top_k` on requests. This field is no longer supported and is silently ignored on Gemini 3.6 Flash and newer models. |
| `generationConfig.seed` | `integer` | 否 | Optional. Seed used in decoding. If not set, the request uses a randomly generated seed. |
| `generationConfig.responseMimeType` | `string` | 否 | Optional. MIME type of the generated candidate text. Supported MIME types are: `text/plain`: (default) Text output. `application/json`: JSON response in the response candidates. `text/x.enum`: ENUM as a string response in the response candidates. Refer to the [docs](/docs/file-input-methods#text-file-types) for a list of all supported text MIME types. |
| `generationConfig.responseJsonSchema` | `object` | 否 | Optional. An internal detail. Use `responseJsonSchema` rather than this field. |
| `generationConfig.presencePenalty` | `number` | 否 | Optional. Presence penalty applied to the next token's logprobs if the token has already been seen in the response. This penalty is binary on/off and not dependant on the number of times the token is used (after the first). Use frequency_penalty for a penalty that increases with each use. A positive penalty will discourage the use of tokens that have already been used in the response, increasing the vocabulary. A negative penalty will encourage the use of tokens that have already been used in the response, decreasing the vocabulary. |
| `generationConfig.frequencyPenalty` | `number` | 否 | Optional. Frequency penalty applied to the next token's logprobs, multiplied by the number of times each token has been seen in the respponse so far. A positive penalty will discourage the use of tokens that have already been used, proportional to the number of times the token has been used: The more a token is used, the more difficult it is for the model to use that token again increasing the vocabulary of responses. Caution: A *negative* penalty will encourage the model to reuse tokens proportional to the number of times the token has been used. Small negative values will reduce the vocabulary of a response. Larger negative values will cause the model to start repeating a common token until it hits the max_output_tokens limit. |
| `generationConfig.responseLogprobs` | `boolean` | 否 | Optional. If true, export the logprobs results in response. |
| `generationConfig.logprobs` | `integer` | 否 | Optional. Only valid if response_logprobs=True. This sets the number of top logprobs, including the chosen candidate, to return at each decoding step in the Candidate.logprobs_result. The number must be in the range of [0, 20]. |
| `generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | Optional. Enables enhanced civic answers. It may not be available for all models. |
| `generationConfig.responseModalities` | `string enum array` | 否 | Optional. The requested modalities of the response. Represents the set of modalities that the model can return, and should be expected in the response. This is an exact match to the modalities of the response. A model may have multiple combinations of supported modalities. If the requested modalities do not match any of the supported combinations, an error will be returned. An empty list is equivalent to requesting only text. 可选值： `MODALITY_UNSPECIFIED`: Default value. `TEXT`: Indicates the model should return text. `IMAGE`: Indicates the model should return images. `AUDIO`: Indicates the model should return audio. |
| `generationConfig.speechConfig` | `SpeechConfig` | 否 | Optional. The speech generation config. |
| `generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | The configuration in case of single-voice output. |
| `generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | The configuration for the speaker to use. Union field `voiceConfig` can be only one of the following: |
| `generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | The configuration for the prebuilt voice to use. |
| `generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | Optional. The name of the preset voice to use. |
| `generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | Optional. The speaker identifier for synthesis. Supported formats: - Speaker name for prebuilt voices (for example, `Orus` or `Kore`). - Voice ID for stored voices (for example, `voice_xxx`). - Voice replication key (for example, `voicekey_xxx`). |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | Optional. The configuration for the multi-speaker setup. It is mutually exclusive with the voice_config field. |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | All the enabled speaker voices. |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | The name of the speaker to use. Should be the same as in the prompt. |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | The configuration for the voice to use. |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | The configuration for the speaker to use. Union field `voiceConfig` can be only one of the following: |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | The configuration for the prebuilt voice to use. |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | Optional. The name of the preset voice to use. |
| `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | Optional. The speaker identifier for synthesis. Supported formats: - Speaker name for prebuilt voices (for example, `Orus` or `Kore`). - Voice ID for stored voices (for example, `voice_xxx`). - Voice replication key (for example, `voicekey_xxx`). |
| `generationConfig.speechConfig.languageCode` | `string` | 否 | Optional. The IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language code that the user configured the app to use. Used for speech recognition and synthesis. Valid values are: `de-DE`, `en-AU`, `en-GB`, `en-IN`, `en-US`, `es-US`, `fr-FR`, `hi-IN`, `pt-BR`, `ar-XA`, `es-ES`, `fr-CA`, `id-ID`, `it-IT`, `ja-JP`, `tr-TR`, `vi-VN`, `bn-IN`, `gu-IN`, `kn-IN`, `ml-IN`, `mr-IN`, `ta-IN`, `te-IN`, `nl-NL`, `ko-KR`, `cmn-CN`, `pl-PL`, `ru-RU`, and `th-TH`. |
| `generationConfig.speechConfig.textNormalization` | `string enum` | 否 | Optional. Controls text normalization before speech synthesis. 可选值： `TEXT_NORMALIZATION_UNSPECIFIED`: Unspecified text normalization mode. Defaults to `AUTO`. `AUTO`: Automatically determines whether to apply text normalization based on the model and speech mode. `ENABLED`: Enables text normalization for numbers, currencies, dates, and units. `DISABLED`: Disables text normalization for pre-normalized or phonetic inputs. |
| `generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | Optional. Config for thinking features. An error will be returned if this field is set for models that don't support thinking. |
| `generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | Indicates whether to include thoughts in the response. If true, thoughts are returned only when available. |
| `generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | The number of thoughts tokens that the model should generate. |
| `generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | Optional. Controls the maximum depth of the model's internal reasoning process before it produces a response. The default value is model-dependent. Refer to the [Thinking levels guide](/docs/thinking#thinking-levels) for more details. Recommended for Gemini 3 or later models. Use with earlier models results in an error. 可选值： `THINKING_LEVEL_UNSPECIFIED`: Default value. `MINIMAL`: Little to no thinking. `LOW`: Low thinking level. `MEDIUM`: Medium thinking level. `HIGH`: High thinking level. `XHIGH`: XHigh thinking level. |
| `generationConfig.imageConfig` | `ImageConfig` | 否 | Optional. Config for image generation. An error will be returned if this field is set for models that don't support these config options. |
| `generationConfig.imageConfig.aspectRatio` | `string` | 否 | Optional. The aspect ratio of the image to generate. Supported aspect ratios: `1:1`, `1:4`, `4:1`, `1:8`, `8:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, or `21:9`. If not specified, the model will choose a default aspect ratio based on any reference images provided. |
| `generationConfig.imageConfig.imageSize` | `string` | 否 | Optional. Specifies the size of generated images. Supported values are `512`, `1K`, `2K`, `4K`. If not specified, the model will use default value `1K`. |
| `generationConfig.imageConfig.background` | `string enum` | 否 | Optional. Background transparency mode for generated images. 可选值： `BACKGROUND_UNSPECIFIED`: Default value. Treated as `AUTO`. `AUTO`: The model automatically decides whether the background is transparent or opaque based on the prompt. Supported when the output MIME type is `image/png`, `image/jpeg`, or unset (when unset, transparent images are returned as `image/png` and opaque images as `image/jpeg`). `TRANSPARENT`: Generates an image with a transparent background. Supported when the output MIME type is `image/png` or unset (unset returns `image/png`); fails with `INVALID_ARGUMENT` when the output MIME type is `image/jpeg`. `OPAQUE`: Generates an image with an opaque background. |
| `generationConfig.imageConfig.task` | `string enum` | 否 | Optional. Optional image task. If not set, the model decides what to do from the prompt and input images. 可选值： `TASK_UNSPECIFIED`: The model decides what to do from the prompt and input images. `UPSCALE`: Upscales the input images to `image_size` without changing their content. Returns one image per input image, in input order. `SVG_LAYERING`: Generates an image as separate SVG layers. |
| `generationConfig.mediaResolution` | `string enum` | 否 | Optional. If specified, the media resolution specified will be used. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low (64 tokens). `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium (256 tokens). `MEDIA_RESOLUTION_HIGH`: Media resolution set to high (zoomed reframing with 256 tokens). |
| `generationConfig.enableAffectiveDialog` | `boolean` | 否 | Optional. If enabled, the model will detect emotions and adapt its responses accordingly. |
| `generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | Optional. Configuration for the response output format. Allows specifying output configuration per modality (text, audio, image) in a flat structure. |
| `generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | Optional. Text output format configuration. |
| `generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | Optional. The MIME type of the text output. 可选值： `MIME_TYPE_UNSPECIFIED`: Default value. This value is unused. `APPLICATION_JSON`: JSON output format. `TEXT_PLAIN`: Plain text output format. |
| `generationConfig.responseFormat.text.schema` | `object` | 否 | Optional. The JSON schema that the output should conform to. Only applicable when mime_type is APPLICATION_JSON. |
| `generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | Optional. Audio output format configuration. |
| `generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | Optional. The MIME type of the audio output. 可选值： `MIME_TYPE_UNSPECIFIED`: Default value. This value is unused. `AUDIO_MP3`: MP3 audio format. `AUDIO_OGG_OPUS`: OGG Opus audio format. `AUDIO_L16`: Raw PCM (L16) audio format. `AUDIO_WAV`: WAV audio format. `AUDIO_ALAW`: A-law audio format. `AUDIO_MULAW`: Mu-law audio format. |
| `generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | Optional. The delivery mode for the audio output. 可选值： `DELIVERY_UNSPECIFIED`: Default value. This value is unused. `INLINE`: Audio data is returned inline in the response. `URI`: Audio data is returned as a URI. |
| `generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | Optional. Sample rate in Hz. |
| `generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | Optional. Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |
| `generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | Optional. Image output format configuration. |
| `generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | Optional. The MIME type of the image output. 可选值： `MIME_TYPE_UNSPECIFIED`: Default value. This value is unused. `IMAGE_JPEG`: JPEG image format. `IMAGE_PNG`: PNG image format. |
| `generationConfig.responseFormat.image.delivery` | `string enum` | 否 | Optional. The delivery mode for the image output. 可选值： `DELIVERY_UNSPECIFIED`: Default value. This value is unused. `INLINE`: Image data is returned inline in the response. `URI`: Image data is returned as a URI. |
| `generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | Optional. The aspect ratio for the image output. 可选值： `ASPECT_RATIO_UNSPECIFIED`: Default value. This value is unused. `ASPECT_RATIO_ONE_BY_ONE`: 1:1 aspect ratio. `ASPECT_RATIO_TWO_BY_THREE`: 2:3 aspect ratio. `ASPECT_RATIO_THREE_BY_TWO`: 3:2 aspect ratio. `ASPECT_RATIO_THREE_BY_FOUR`: 3:4 aspect ratio. `ASPECT_RATIO_FOUR_BY_THREE`: 4:3 aspect ratio. `ASPECT_RATIO_FOUR_BY_FIVE`: 4:5 aspect ratio. `ASPECT_RATIO_FIVE_BY_FOUR`: 5:4 aspect ratio. `ASPECT_RATIO_NINE_BY_SIXTEEN`: 9:16 aspect ratio. `ASPECT_RATIO_SIXTEEN_BY_NINE`: 16:9 aspect ratio. `ASPECT_RATIO_TWENTY_ONE_BY_NINE`: 21:9 aspect ratio. `ASPECT_RATIO_ONE_BY_EIGHT`: 1:8 aspect ratio. `ASPECT_RATIO_EIGHT_BY_ONE`: 8:1 aspect ratio. `ASPECT_RATIO_ONE_BY_FOUR`: 1:4 aspect ratio. `ASPECT_RATIO_FOUR_BY_ONE`: 4:1 aspect ratio. |
| `generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | Optional. The size of the image output. 可选值： `IMAGE_SIZE_UNSPECIFIED`: Default value. This value is unused. `IMAGE_SIZE_FIVE_TWELVE`: 512px image size. `IMAGE_SIZE_ONE_K`: 1K image size. `IMAGE_SIZE_TWO_K`: 2K image size. `IMAGE_SIZE_FOUR_K`: 4K image size. |
| `generationConfig.translationConfig` | `TranslationConfig` | 否 | Optional. Config for real-time speech-to-speech translation. Supported only by the Live API (`BidiGenerateContent` / `BidiGenerateContentConstrained` over WebSockets) with Live Translate models such as `gemini-4-live-translate`. Not supported by unary `generateContent`, `streamGenerateContent`, or the Batch API. |
| `generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | The target language for translation. Supported values are BCP-47 language codes (e.g. "en", "es", "fr"). |
| `generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | Optional. If true, the model will generate audio when the target language is spoken, essentially it will parrot the input. If false, we will not produce audio for the target language. |
| `generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | Optional. Config for audio transcription (speech recognition). |
| `generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms (product names, proper nouns, jargon). |
| `generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | Optional. Configures word-level timestamp generation. |
| `generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | Optional. Configures speaker diarization. |
| `generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | Optional. The source text to be edited or rewritten via voice instructions. When provided in `SMART` mode, the model evaluates the audio input against this text and emits the complete replacement text in the candidate response rather than appending to it. |
| `generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | Optional. Configures transcription mode. Supported values: `VERBATIM`, `SMART`. If unspecified, defaults to `VERBATIM` transcription. In `SMART` mode, the model performs disfluency removal (eliminating filler words, repetitions, and false starts), light grammatical cleanup, automatic formatting (paragraphs, bullet points, numbered lists), and minor user edits (inline self-corrections). Timestamps and diarization are incompatible with mode `SMART`. 可选值： `MODE_UNSPECIFIED`: Unspecified transcription mode. `VERBATIM`: Verbatim transcription mode. `SMART`: Smart transcription mode. |
| `cachedContent` | `string` | 否 | Optional. The name of the content [cached](/docs/caching) to use as context to serve the prediction. Format: `cachedContents/{cachedContent}` |
| `serviceTier` | [`ServiceTier`](/api-reference/generate-content/generate-content#Resource:ServiceTier) | 否 | Optional. The service tier of the request. 可选值： `unspecified`: Default service tier, which is standard. `standard`: Standard service tier. `flex`: Flex service tier. `priority`: Priority service tier. |
| `store` | `boolean` | 否 | Optional. Configures the logging behavior for a given request. If set, it takes precedence over the project-level logging config. |
| `continuationToken` | `string` | 否 | Optional. An opaque continuation token used to resume generation from a previous `GenerateContent` or `StreamGenerateContent` response that stopped with `finish_reason` set to `CONTINUATION`. Note that `contents` is mandatory and must identically replicate the prompt and conversation history from the initial request when continuation token is provided in a request. |
| `labels` | `object` | 否 | Optional. Labels with user-defined metadata for the request. Optional. Labels must follow standard unified Cloud label requirements: - Label keys must start with a letter. - Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. - International characters are allowed. Usage: - Safety identifiers from aggregators: Use the key `safety_identifier` (e.g. `{"safety_identifier": "user_session_123"}`) |
| `cacheControl` | `RequestCacheControl` | 否 | Optional. Request-level prefix caching controls. When omitted, the project or platform default applies. Cannot be combined with `cached_content` unless `mode` is `OFF` (returns `INVALID_ARGUMENT`). |
| `cacheControl.mode` | `string enum` | 是 | Request-level prefix caching mode. Omitting `cache_control` applies the project or platform default. 可选值： `MODE_UNSPECIFIED`: Unspecified caching mode. Set `mode` explicitly when `cache_control` is provided on the request. `OFF`: Disables all cache writes for this request while still allowing cached-read lookups. |


**Example request** 


:::tabs

@tab Text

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

@tab Image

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

@tab Audio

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

@tab Video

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

@tab Pdf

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

@tab Chat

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

@tab Json Mode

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

@tab Function Calling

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

@tab Generation Config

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

@tab Safety Settings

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

@tab System Instruction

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

@tab Cache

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

@tab Code Execution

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


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `candidates` | [`Candidate`](/api-reference/generate-content/generate-content#Resource:Candidate) `array` | 否 | Candidate responses from the model. |
| `promptFeedback` | `PromptFeedback` | 否 | Returns the prompt's feedback related to the content filters. |
| `promptFeedback.blockReason` | `string enum` | 否 | Optional. If set, the prompt was blocked and no candidates are returned. Rephrase the prompt. 可选值： `BLOCK_REASON_UNSPECIFIED`: Default value. This value is unused. `SAFETY`: Prompt was blocked due to safety reasons. Inspect `safety_ratings` to understand which safety category blocked it. `OTHER`: Prompt was blocked due to unknown reasons. `BLOCKLIST`: Prompt was blocked due to the terms which are included from the terminology blocklist. `PROHIBITED_CONTENT`: Prompt was blocked due to prohibited content. `IMAGE_SAFETY`: Candidates blocked due to unsafe image generation content. |
| `promptFeedback.safetyRatings` | [`SafetyRating`](/api-reference/generate-content/generate-content#Resource:SafetyRating) `array` | 否 | Ratings for safety of the prompt. There is at most one rating per category. |
| `usageMetadata` | `UsageMetadata` | 否 | Output only. Metadata on the generation requests' token usage. |
| `usageMetadata.promptTokenCount` | `integer` | 否 | Number of tokens in the prompt. When `cached_content` is set, this is still the total effective prompt size meaning this includes the number of tokens in the cached content. |
| `usageMetadata.cachedContentTokenCount` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content) |
| `usageMetadata.candidatesTokenCount` | `integer` | 否 | Total number of tokens across all the generated response candidates. |
| `usageMetadata.toolUsePromptTokenCount` | `integer` | 否 | Output only. Number of tokens present in tool-use prompt(s). |
| `usageMetadata.thoughtsTokenCount` | `integer` | 否 | Output only. Number of tokens of thoughts for thinking models. |
| `usageMetadata.totalTokenCount` | `integer` | 否 | Total token count for the generation request (prompt + tool-use prompt + thoughts + response candidates). |
| `usageMetadata.promptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/generate-content#Resource:ModalityTokenCount) `array` | 否 | Output only. List of modalities that were processed in the request input. |
| `usageMetadata.cacheTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/generate-content#Resource:ModalityTokenCount) `array` | 否 | Output only. List of modalities of the cached content in the request input. |
| `usageMetadata.candidatesTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/generate-content#Resource:ModalityTokenCount) `array` | 否 | Output only. List of modalities that were returned in the response. |
| `usageMetadata.toolUsePromptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content/generate-content#Resource:ModalityTokenCount) `array` | 否 | Output only. List of modalities that were processed for tool-use request inputs. |
| `usageMetadata.serviceTier` | [`ServiceTier`](/api-reference/generate-content/generate-content#Resource:ServiceTier) | 否 | Output only. Service tier of the request. 可选值： `unspecified`: Default service tier, which is standard. `standard`: Standard service tier. `flex`: Flex service tier. `priority`: Priority service tier. |
| `modelVersion` | `string` | 否 | Output only. The model version used to generate the response. |
| `responseId` | `string` | 否 | Output only. response_id is used to identify each response. |
| `modelStatus` | `ModelStatus` | 否 | Output only. The current model status of this model. |
| `modelStatus.modelStage` | `ModelStage` | 否 | The stage of the underlying model. 可选值： `MODEL_STAGE_UNSPECIFIED`: Unspecified model stage. `EXPERIMENTAL`: Models in this stage are for experimental purposes only. `PREVIEW`: Models in this stage are more mature than experimental models. `STABLE`: Models in this stage are considered stable and ready for production use. `LEGACY`: If the model is on this stage, it means that this model is on the path to deprecation in near future. Only existing customers can use this model. `RETIRED`: Models in this stage are retired. These models cannot be used. |
| `modelStatus.retirementTime` | `string` | 否 | The time at which the model will be retired. |
| `modelStatus.message` | `string` | 否 | A message explaining the model status. |


**Example response** 


:::tabs

@tab Text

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

@tab Image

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

@tab Audio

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

@tab Video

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

@tab Pdf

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

@tab Chat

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

@tab Json Mode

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

@tab Function Calling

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

@tab Generation Config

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

@tab Safety Settings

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

@tab System Instruction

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

@tab Cache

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

@tab Code Execution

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


## Data Models  

### Candidate  

A response candidate generated from the model.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 否 | Output only. Index of the candidate in the list of response candidates. |
| `content` | [`Content`](/api-reference/generate-content/generate-content#Resource:Content) | 否 | Output only. Generated content returned from the model. |
| `finishReason` | `string enum` | 否 | Optional. Output only. The reason why the model stopped generating tokens. If empty, the model has not stopped generating tokens. 可选值： `FINISH_REASON_UNSPECIFIED`: Default value. This value is unused. `STOP`: Natural stop point of the model or provided stop sequence. `MAX_TOKENS`: The maximum number of tokens as specified in the request was reached. `SAFETY`: The response candidate content was flagged for safety reasons. `RECITATION`: The response candidate content was flagged for recitation reasons. `LANGUAGE`: The response candidate content was flagged for using an unsupported language. `OTHER`: Unknown reason. `BLOCKLIST`: Token generation stopped because the content contains forbidden terms. `PROHIBITED_CONTENT`: Token generation stopped for potentially containing prohibited content. `SPII`: Token generation stopped because the content potentially contains Sensitive Personally Identifiable Information (SPII). `MALFORMED_FUNCTION_CALL`: The function call generated by the model is invalid. `IMAGE_SAFETY`: Token generation stopped because generated images contain safety violations. `IMAGE_PROHIBITED_CONTENT`: Image generation stopped because generated images has other prohibited content. `IMAGE_OTHER`: Image generation stopped because of other miscellaneous issue. `NO_IMAGE`: The model was expected to generate an image, but none was generated. `IMAGE_RECITATION`: Image generation stopped due to recitation. `UNEXPECTED_TOOL_CALL`: Model generated a tool call but no tools were enabled in the request. `TOO_MANY_TOOL_CALLS`: Model called too many tools consecutively, thus the system exited execution. `MISSING_THOUGHT_SIGNATURE`: Request has at least one thought signature missing. `MALFORMED_RESPONSE`: Finished due to malformed response. `ESCALATION`: Request was filtered by an escalation rule. `PUP_LIMITED_DISABLED`: Indicates that token generation stopped because the user account is limited or disabled due to Prohibited Use Policy (PUP) violations. `CONTINUATION`: Token generation was stopped because the response reached the per-request token limit, but generation is not yet complete. The model response can be continued via a subsequent request using the returned `continuation_token`. Note, the `max_output_tokens` is cumulative across continuation hops and must be monotonically increased or omitted. |
| `finishMessage` | `string` | 否 | Optional. Output only. Details the reason why the model stopped generating tokens. This is populated only when `finish_reason` is set. |
| `safetyRatings` | [`SafetyRating`](/api-reference/generate-content/generate-content#Resource:SafetyRating) `array` | 否 | List of ratings for the safety of a response candidate. There is at most one rating per category. |
| `citationMetadata` | [`CitationMetadata`](/api-reference/generate-content/generate-content#Resource:CitationMetadata) | 否 | Output only. Citation information for model-generated candidate. This field may be populated with recitation information for any text included in the `content`. These are passages that are "recited" from copyrighted material in the foundational LLM's training data. |
| `tokenCount` | `integer` | 否 | Output only. Token count for this candidate. |
| `groundingAttributions` | `GroundingAttribution array` | 否 | Output only. Attribution information for sources that contributed to a grounded answer. This field is populated for `GenerateAnswer` calls. |
| `groundingAttributions.sourceId` | `AttributionSourceId` | 否 | Output only. Identifier for the source contributing to this attribution. |
| `groundingAttributions.sourceId.source` | `Union type` | 否 | Union field `source` can be only one of the following: |
| `groundingAttributions.sourceId.source.groundingPassage` | `GroundingPassageId` | 否 | Identifier for an inline passage. |
| `groundingAttributions.sourceId.source.groundingPassage.passageId` | `string` | 否 | Output only. ID of the passage matching the `GenerateAnswerRequest`'s `GroundingPassage.id`. |
| `groundingAttributions.sourceId.source.groundingPassage.partIndex` | `integer` | 否 | Output only. Index of the part within the `GenerateAnswerRequest`'s `GroundingPassage.content`. |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk` | `SemanticRetrieverChunk` | 否 | Identifier for a `Chunk` fetched via Semantic Retriever. |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.source` | `string` | 否 | Output only. Name of the source matching the request's `SemanticRetrieverConfig.source`. Example: `corpora/123` or `corpora/123/documents/abc` |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.chunk` | `string` | 否 | Output only. Name of the `Chunk` containing the attributed text. Example: `corpora/123/documents/abc/chunks/xyz` |
| `groundingAttributions.content` | [`Content`](/api-reference/generate-content/generate-content#Resource:Content) | 否 | Grounding source content that makes up this attribution. |
| `groundingMetadata` | `GroundingMetadata` | 否 | Output only. Grounding metadata for the candidate. This field is populated for `GenerateContent` calls. |
| `groundingMetadata.searchEntryPoint` | `SearchEntryPoint` | 否 | Optional. Google search entry for the following-up web searches. |
| `groundingMetadata.searchEntryPoint.renderedContent` | `string` | 否 | Optional. Web content snippet that can be embedded in a web page or an app webview. |
| `groundingMetadata.searchEntryPoint.sdkBlob` | `string` | 否 | Optional. Base64 encoded JSON representing array of tuple. |
| `groundingMetadata.groundingChunks` | `GroundingChunk array` | 否 | List of supporting references retrieved from specified grounding source. When streaming, this only contains the grounding chunks that have not been included in the grounding metadata of previous responses. |
| `groundingMetadata.groundingChunks.chunkType` | `Union type` | 否 | Chunk type. Union field `chunkType` can be only one of the following: |
| `groundingMetadata.groundingChunks.chunkType.web` | `Web` | 否 | Grounding chunk from the web. |
| `groundingMetadata.groundingChunks.chunkType.web.uri` | `string` | 否 | Output only. URI reference of the chunk. |
| `groundingMetadata.groundingChunks.chunkType.web.title` | `string` | 否 | Output only. Title of the chunk. |
| `groundingMetadata.groundingChunks.chunkType.image` | `Image` | 否 | Optional. Grounding chunk from image search. |
| `groundingMetadata.groundingChunks.chunkType.image.sourceUri` | `string` | 否 | The web page URI for attribution. |
| `groundingMetadata.groundingChunks.chunkType.image.imageUri` | `string` | 否 | The image asset URL. |
| `groundingMetadata.groundingChunks.chunkType.image.title` | `string` | 否 | The title of the web page that the image is from. |
| `groundingMetadata.groundingChunks.chunkType.image.domain` | `string` | 否 | The root domain of the web page that the image is from, e.g. "example.com". |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext` | `RetrievedContext` | 否 | Optional. Grounding chunk from context retrieved by the file search tool. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.uri` | `string` | 否 | Optional. URI reference of the semantic retrieval document. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.title` | `string` | 否 | Optional. Title of the document. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.text` | `string` | 否 | Optional. Text of the chunk. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.fileSearchStore` | `string` | 否 | Optional. Name of the `FileSearchStore` containing the document. Example: `fileSearchStores/123` |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata` | `GroundingChunkCustomMetadata array` | 否 | Optional. User-provided metadata about the retrieved context. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value` | `Union type` | 否 | The value of the metadata. Can be a string, a list of strings, or a number. Union field `value` can be only one of the following: |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringValue` | `string` | 否 | Optional. The string value of the metadata. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue` | `GroundingChunkStringList` | 否 | Optional. A list of string values for the metadata. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue.values` | `string array` | 否 | The string values of the list. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.numericValue` | `number` | 否 | Optional. The numeric value of the metadata. The expected range for this value depends on the specific `key` used. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.key` | `string` | 否 | The key of the metadata. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.pageNumber` | `integer` | 否 | Optional. Page number of the retrieved context, if applicable. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.mediaId` | `string` | 否 | Optional. The media blob resource name for multimodal file search results. Format: fileSearchStores/{file_search_store_id}/media/{blob_id} |
| `groundingMetadata.groundingChunks.chunkType.maps` | `Maps` | 否 | Optional. Grounding chunk from Google Maps. |
| `groundingMetadata.groundingChunks.chunkType.maps.uri` | `string` | 否 | URI reference of the place. |
| `groundingMetadata.groundingChunks.chunkType.maps.title` | `string` | 否 | Title of the place. |
| `groundingMetadata.groundingChunks.chunkType.maps.text` | `string` | 否 | Text description of the place answer. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeId` | `string` | 否 | The ID of the place, in `places/{place_id}` format. A user can use this ID to look up that place. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources` | `PlaceAnswerSources` | 否 | Sources that provide answers about the features of a given place in Google Maps. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.reviewId` | `string` | 否 | The ID of the review snippet. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.googleMapsUri` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.title` | `string` | 否 | Title of the review. |
| `groundingMetadata.groundingSupports` | `GoogleAiGenerativelanguageV1betaGroundingSupport array` | 否 | List of grounding support. |
| `groundingMetadata.groundingSupports.segment` | `GoogleAiGenerativelanguageV1betaSegment` | 否 | Segment of the content this support belongs to. |
| `groundingMetadata.groundingSupports.segment.partIndex` | `integer` | 否 | The index of a Part object within its parent Content object. |
| `groundingMetadata.groundingSupports.segment.startIndex` | `integer` | 否 | Start index in the given Part, measured in bytes. Offset from the start of the Part, inclusive, starting at zero. |
| `groundingMetadata.groundingSupports.segment.endIndex` | `integer` | 否 | End index in the given Part, measured in bytes. Offset from the start of the Part, exclusive, starting at zero. |
| `groundingMetadata.groundingSupports.segment.text` | `string` | 否 | The text corresponding to the segment from the response. |
| `groundingMetadata.groundingSupports.groundingChunkIndices` | `integer array` | 否 | Optional. A list of indices (into 'grounding_chunk' in `response.candidate.grounding_metadata`) specifying the citations associated with the claim. For instance [1,3,4] means that grounding_chunk[1], grounding_chunk[3], grounding_chunk[4] are the retrieved content attributed to the claim. If the response is streaming, the grounding_chunk_indices refer to the indices across all responses. It is the client's responsibility to accumulate the grounding chunks from all responses (while maintaining the same order). |
| `groundingMetadata.groundingSupports.confidenceScores` | `number array` | 否 | Optional. Confidence score of the support references. Ranges from 0 to 1. 1 is the most confident. This list must have the same size as the grounding_chunk_indices. |
| `groundingMetadata.groundingSupports.renderedParts` | `integer array` | 否 | Output only. Indices into the `parts` field of the candidate's content. These indices specify which rendered parts are associated with this support source. |
| `groundingMetadata.retrievalMetadata` | `RetrievalMetadata` | 否 | Metadata related to retrieval in the grounding flow. |
| `groundingMetadata.retrievalMetadata.googleSearchDynamicRetrievalScore` | `number` | 否 | Optional. Score indicating how likely information from google search could help answer the prompt. The score is in the range [0, 1], where 0 is the least likely and 1 is the most likely. This score is only populated when google search grounding and dynamic retrieval is enabled. It will be compared to the threshold to determine whether to trigger google search. |
| `groundingMetadata.webSearchQueries` | `string array` | 否 | Web search queries for the following-up web search. |
| `groundingMetadata.imageSearchQueries` | `string array` | 否 | Image search queries used for grounding. |
| `groundingMetadata.googleMapsWidgetContextToken` | `string` | 否 | Optional. Resource name of the Google Maps widget context token that can be used with the PlacesContextElement widget in order to render contextual data. Only populated in the case that grounding with Google Maps is enabled. |
| `avgLogprobs` | `number` | 否 | Output only. Average log probability score of the candidate. |
| `logprobsResult` | `LogprobsResult` | 否 | Output only. Log-likelihood scores for the response tokens and top tokens |
| `logprobsResult.logProbabilitySum` | `number` | 否 | Sum of log probabilities for all tokens. |
| `logprobsResult.topCandidates` | `TopCandidates array` | 否 | Length = total number of decoding steps. |
| `logprobsResult.topCandidates.candidates` | `LogprobsResultCandidate array` | 否 | Sorted by log probability in descending order. |
| `logprobsResult.topCandidates.candidates.token` | `string` | 否 | The candidate’s token string value. |
| `logprobsResult.topCandidates.candidates.tokenId` | `integer` | 否 | The candidate’s token id value. |
| `logprobsResult.topCandidates.candidates.logProbability` | `number` | 否 | The candidate's log probability. |
| `logprobsResult.chosenCandidates` | `LogprobsResultCandidate array` | 否 | Length = total number of decoding steps. The chosen candidates may or may not be in top_candidates. |
| `logprobsResult.chosenCandidates.token` | `string` | 否 | The candidate’s token string value. |
| `logprobsResult.chosenCandidates.tokenId` | `integer` | 否 | The candidate’s token id value. |
| `logprobsResult.chosenCandidates.logProbability` | `number` | 否 | The candidate's log probability. |
| `urlContextMetadata` | `UrlContextMetadata` | 否 | Output only. Metadata related to url context retrieval tool. |
| `urlContextMetadata.urlMetadata` | `UrlMetadata array` | 否 | List of url context. |
| `urlContextMetadata.urlMetadata.retrievedUrl` | `string` | 否 | Retrieved url by the tool. |
| `urlContextMetadata.urlMetadata.urlRetrievalStatus` | `string enum` | 否 | Status of the url retrieval. 可选值： `URL_RETRIEVAL_STATUS_UNSPECIFIED`: Default value. This value is unused. `URL_RETRIEVAL_STATUS_SUCCESS`: Url retrieval is successful. `URL_RETRIEVAL_STATUS_ERROR`: Url retrieval is failed due to error. `URL_RETRIEVAL_STATUS_PAYWALL`: Url retrieval is failed because the content is behind paywall. `URL_RETRIEVAL_STATUS_UNSAFE`: Url retrieval is failed because the content is unsafe. |
| `continuationToken` | `string` | 否 | An optional opaque continuation token returned when `finish_reason` is `CONTINUATION`. Clients can pass this token in a subsequent [`GenerateContentRequest`](/api-reference/generate-content/generate-content#request-body) to continue generation. |


### CitationMetadata  

A collection of source attributions for a piece of content.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `citationSources` | `CitationSource array` | 否 | Citations to sources for a specific response. |
| `citationSources.startIndex` | `integer` | 否 | Optional. Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `citationSources.endIndex` | `integer` | 否 | Optional. End of the attributed segment, exclusive. |
| `citationSources.uri` | `string` | 否 | Optional. URI that is attributed as a source for a portion of the text. |
| `citationSources.license` | `string` | 否 | Optional. License for the GitHub project that is attributed as a source for segment. License info is required for code citations. |


### HarmCategory  

**Possible values:**

- `HARM_CATEGORY_UNSPECIFIED`: Category is unspecified.
- `HARM_CATEGORY_HARASSMENT`: **Gemini** - Harassment content.
- `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - Hate speech and content.
- `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - Sexually explicit content.
- `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - Dangerous content.
- `HARM_CATEGORY_JAILBREAK`: **Gemini** - Prompts attempting to bypass or subvert the model's safety guidelines (jailbreak attempts).

### ModalityTokenCount  

Represents token counting info for a single modality.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `modality` | `GenerativeLanguageModality` | 否 | The modality associated with this token count. 可选值： `MODALITY_UNSPECIFIED`: Unspecified modality. `TEXT`: Plain text. `IMAGE`: Image. `VIDEO`: Video. `AUDIO`: Audio. `DOCUMENT`: Document, e.g. PDF. |
| `tokenCount` | `integer` | 否 | Number of tokens. |


### SafetyRating  

Safety rating for a piece of content.

The safety rating contains the category of harm and the
harm probability level in that category for a piece of content.
Content is classified for safety across a number of
harm categories and the probability of the harm classification is included
here.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content/generate-content#Resource:HarmCategory) | 是 | The category for this rating. 可选值： `HARM_CATEGORY_UNSPECIFIED`: Category is unspecified. `HARM_CATEGORY_HARASSMENT`: **Gemini** - Harassment content. `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - Hate speech and content. `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - Sexually explicit content. `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - Dangerous content. `HARM_CATEGORY_JAILBREAK`: **Gemini** - Prompts attempting to bypass or subvert the model's safety guidelines (jailbreak attempts). |
| `probability` | `string enum` | 是 | The probability of harm for this content. 可选值： `HARM_PROBABILITY_UNSPECIFIED`: Probability is unspecified. `NEGLIGIBLE`: Content has a negligible chance of being unsafe. `LOW`: Content has a low chance of being unsafe. `MEDIUM`: Content has a medium chance of being unsafe. `HIGH`: Content has a high chance of being unsafe. |
| `blocked` | `boolean` | 否 | Was this content blocked because of this rating? |


### SafetySetting  

Safety setting, affecting the safety-blocking behavior.

Passing a safety setting for a category changes the allowed probability that
content is blocked.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content/generate-content#Resource:HarmCategory) | 是 | The category for this setting. 可选值： `HARM_CATEGORY_UNSPECIFIED`: Category is unspecified. `HARM_CATEGORY_HARASSMENT`: **Gemini** - Harassment content. `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - Hate speech and content. `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - Sexually explicit content. `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - Dangerous content. `HARM_CATEGORY_JAILBREAK`: **Gemini** - Prompts attempting to bypass or subvert the model's safety guidelines (jailbreak attempts). |
| `threshold` | `string enum` | 是 | Controls the probability threshold at which harm is blocked. 可选值： `HARM_BLOCK_THRESHOLD_UNSPECIFIED`: Threshold is unspecified. `BLOCK_LOW_AND_ABOVE`: Content with NEGLIGIBLE will be allowed. `BLOCK_MEDIUM_AND_ABOVE`: Content with NEGLIGIBLE and LOW will be allowed. `BLOCK_ONLY_HIGH`: Content with NEGLIGIBLE, LOW, and MEDIUM will be allowed. `BLOCK_NONE`: All content will be allowed. `OFF`: Turn off the safety filter. |


### ServiceTier  

**Possible values:**

- `unspecified`: Default service tier, which is standard.
- `standard`: Standard service tier.
- `flex`: Flex service tier.
- `priority`: Priority service tier.

### Content  

The base structured datatype containing multi-part content of a message.

A [`Content`](/api-reference/generate-content/generate-content#Resource:Content) includes a `role` field designating the producer of the [`Content`](/api-reference/generate-content/generate-content#Resource:Content)
and a `parts` field containing multi-part data that contains the content of
the message turn.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parts` | `Part array` | 否 | Ordered `Parts` that constitute a single message. Parts may have different MIME types. |
| `parts.data` | `Union type` | 否 | Union field `data` can be only one of the following: |
| `parts.data.text` | `string` | 否 | Inline text. |
| `parts.data.inlineData` | `Blob` | 否 | Inline media bytes. |
| `parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `parts.data.inlineData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `parts.data.functionCall` | `FunctionCall` | 否 | A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values. |
| `parts.data.functionCall.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `parts.data.functionCall.id` | `string` | 否 | Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `parts.data.functionCall.args` | `object` | 否 | Optional. The function parameters and values in JSON object format. |
| `parts.data.functionResponse` | `FunctionResponse` | 否 | The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model. |
| `parts.data.functionResponse.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `parts.data.functionResponse.response` | `object` | 是 | The function response in JSON object format. Callers can use any keys of their choice that fit the function's syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal). |
| `parts.data.functionResponse.id` | `string` | 否 | Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `parts.data.functionResponse.parts.data` | `Union type` | 否 | The data of the function response part. Union field `data` can be only one of the following: |
| `parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | Inline media bytes. |
| `parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | URI based data. |
| `parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `parts.data.functionResponse.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `parts.data.functionResponse.willContinue` | `boolean` | 否 | Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. |
| `parts.data.functionResponse.scheduling` | `string enum` | 否 | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output. |
| `parts.data.fileData` | `FileData` | 否 | URI based data. |
| `parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `parts.data.fileData.mimeType` | `string` | 否 | Optional. The IANA standard MIME type of the source data. |
| `parts.data.fileData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `parts.data.executableCode` | `ExecutableCode` | 否 | Code generated by the model that is meant to be executed. |
| `parts.data.executableCode.language` | `string enum` | 是 | Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language. |
| `parts.data.executableCode.code` | `string` | 是 | The code to be executed. |
| `parts.data.executableCode.id` | `string` | 否 | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | Result of executing the `ExecutableCode`. |
| `parts.data.codeExecutionResult.outcome` | `string enum` | 是 | Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present. |
| `parts.data.codeExecutionResult.id` | `string` | 否 | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `parts.data.codeExecutionResult.output` | `string` | 否 | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |
| `parts.data.toolCall` | `ToolCall` | 否 | Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `parts.data.toolCall.toolType` | `ToolType` | 是 | The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `parts.data.toolCall.id` | `string` | 否 | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `parts.data.toolCall.toolName` | `string` | 否 | Optional. The name of the tool that was called. |
| `parts.data.toolCall.args` | `object` | 否 | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `parts.data.toolResponse` | `ToolResponse` | 否 | The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `parts.data.toolResponse.toolType` | `ToolType` | 是 | The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `parts.data.toolResponse.id` | `string` | 否 | Optional. The identifier of the tool call this response is for. |
| `parts.data.toolResponse.response` | `object` | 否 | Optional. The tool response. |
| `parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `parts.thought` | `boolean` | 否 | Optional. Indicates if the part is thought from the model. |
| `parts.thoughtSignature` | `string` | 否 | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `parts.partMetadata` | `object` | 否 | Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams. |
| `parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `parts.audioTranscription.languageCode` | `string` | 否 | Optional. Represents the [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) language code of the detected language for this audio segment (e.g. "en", "es"). Populated automatically in `VERBATIM` transcription mode. |
| `parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `parts.imageMetadata` | `ImageMetadata` | 否 | Optional. Metadata describing how the model uses an input image. Only valid on parts that contain an image. |
| `parts.imageMetadata.referenceType` | `string enum` | 否 | Optional. How the model uses this image. 可选值： `REFERENCE_TYPE_UNSPECIFIED`: Default value. No masked-editing role is assigned to the image. `BASE_IMAGE`: The image to edit; the mask is applied to it. At most one per turn. If no image is marked, the model selects the image to edit. `MASK`: A mask over the base image. White pixels mark the area to edit. Exactly one per masked edit; must match the base image's size. |
| `role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |


### Schema  

The [`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) object allows the definition of input and output data types.
These types can be objects, but also primitives and arrays.
Represents a select subset of an [OpenAPI 3.0 schema
object](https://spec.openapis.org/oas/v3.0.3#schema).

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `Type` | 是 | Data type. 可选值： `TYPE_UNSPECIFIED`: Not specified, should not be used. `STRING`: String type. `NUMBER`: Number type. `INTEGER`: Integer type. `BOOLEAN`: Boolean type. `ARRAY`: Array type. `OBJECT`: Object type. `NULL`: Null type. |
| `format` | `string` | 否 | Optional. The format of the data. Any value is allowed, but most do not trigger any special functionality. |
| `title` | `string` | 否 | Optional. The title of the schema. |
| `description` | `string` | 否 | Optional. A brief description of the parameter. This could contain examples of use. Parameter description may be formatted as Markdown. |
| `nullable` | `boolean` | 否 | Optional. Indicates if the value may be null. |
| `enum` | `string array` | 否 | Optional. Possible values of the element of Type.STRING with enum format. For example we can define an Enum Direction as : {type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `items` | [`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) | 否 | Optional. Schema of the elements of Type.ARRAY. |
| `maxItems` | `string` | 否 | Optional. Maximum number of the elements for Type.ARRAY. |
| `minItems` | `string` | 否 | Optional. Minimum number of the elements for Type.ARRAY. |
| `properties` | `object` | 否 | Optional. Properties of Type.OBJECT. |
| `required` | `string array` | 否 | Optional. Required properties of Type.OBJECT. |
| `minProperties` | `string` | 否 | Optional. Minimum number of the properties for Type.OBJECT. |
| `maxProperties` | `string` | 否 | Optional. Maximum number of the properties for Type.OBJECT. |
| `minimum` | `number` | 否 | Optional. SCHEMA FIELDS FOR TYPE INTEGER and NUMBER Minimum value of the Type.INTEGER and Type.NUMBER |
| `maximum` | `number` | 否 | Optional. Maximum value of the Type.INTEGER and Type.NUMBER |
| `minLength` | `string` | 否 | Optional. SCHEMA FIELDS FOR TYPE STRING Minimum length of the Type.STRING |
| `maxLength` | `string` | 否 | Optional. Maximum length of the Type.STRING |
| `pattern` | `string` | 否 | Optional. Pattern of the Type.STRING to restrict a string to a regular expression. |
| `example` | `object` | 否 | Optional. Example of the object. Will only populated when the object is the root. |
| `anyOf` | [`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) `array` | 否 | Optional. The value should be validated against any (one or more) of the subschemas in the list. |
| `propertyOrdering` | `string array` | 否 | Optional. The order of the properties. Not a standard field in open api spec. Used to determine the order of the properties in the response. |
| `default` | `object` | 否 | Optional. Default value of the field. Per JSON Schema, this field is intended for documentation generators and doesn't affect validation. Thus it's included here and ignored so that developers who send schemas with a `default` field don't get unknown-field errors. |


### Tool  

Tool details that the model may use to generate response.

A [`Tool`](/api-reference/generate-content/generate-content#Resource:Tool) is a piece of code that enables the system to interact with
external systems to perform an action, or set of actions, outside of
knowledge and scope of the model.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionDeclarations` | `FunctionDeclaration array` | 否 | Optional. A list of `FunctionDeclarations` available to the model that can be used for function calling. The model or system does not execute the function. Instead the defined function may be returned as a FunctionCall with arguments to the client side for execution. The model may decide to call a subset of these functions by populating FunctionCall in the response. The next conversation turn may contain a FunctionResponse with the Content.role "function" generation context for the next model turn. |
| `functionDeclarations.name` | `string` | 是 | The name of the function. Must be a-z, A-Z, 0-9, or contain underscores, colons, dots, and dashes, with a maximum length of 128. |
| `functionDeclarations.description` | `string` | 是 | A brief description of the function. |
| `functionDeclarations.parameters` | [`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) | 否 | Optional. Describes the parameters to this function. Reflects the Open API 3.03 Parameter Object string Key: the name of the parameter. Parameter names are case sensitive. Schema Value: the Schema defining the type used for the parameter. |
| `functionDeclarations.parametersJsonSchema` | `object` | 否 | Optional. Describes the parameters to the function in JSON Schema format. The schema must describe an object where the properties are the parameters to the function. For example: `{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` This field is mutually exclusive with `parameters`. |
| `functionDeclarations.response` | [`Schema`](/api-reference/generate-content/generate-content#Resource:Schema) | 否 | Optional. Describes the output from this function in JSON Schema format. Reflects the Open API 3.03 Response Object. The Schema defines the type used for the response value of the function. |
| `functionDeclarations.responseJsonSchema` | `object` | 否 | Optional. Describes the output from this function in JSON Schema format. The value specified by the schema is the response value of the function. This field is mutually exclusive with `response`. |
| `functionDeclarations.behavior` | `string enum` | 否 | Optional. Specifies the function Behavior. Currently only supported by the BidiGenerateContent method. 可选值： `UNSPECIFIED`: This value is unused. `BLOCKING`: If set, the system will wait to receive the function response before continuing the conversation. `NON_BLOCKING`: If set, the system will not wait to receive the function response. Instead, it will attempt to handle function responses as they become available while maintaining the conversation between the user and the model. |
| `googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | Optional. Retrieval tool that is powered by Google search. |
| `googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | Specifies the dynamic retrieval configuration for the given source. |
| `googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | The mode of the predictor to be used in dynamic retrieval. 可选值： `MODE_UNSPECIFIED`: Always trigger retrieval. `MODE_DYNAMIC`: Run retrieval only when system decides it is necessary. |
| `googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | The threshold to be used in dynamic retrieval. If not set, a system default value is used. |
| `codeExecution` | `CodeExecution` | 否 | Optional. Enables the model to execute code as part of generation. |
| `googleSearch` | `GoogleSearch` | 否 | Optional. GoogleSearch tool type. Tool to support Google Search in Model. Powered by Google. |
| `googleSearch.timeRangeFilter` | `Interval` | 否 | Optional. Filter search results to a specific time range. If customers set a start time, they must set an end time (and vice versa). |
| `googleSearch.timeRangeFilter.startTime` | `string` | 否 | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `googleSearch.timeRangeFilter.endTime` | `string` | 否 | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `googleSearch.searchTypes` | `SearchTypes` | 否 | Optional. The set of search types to enable. If not set, web search is enabled by default. |
| `googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | Optional. Enables web search. Only text results are returned. |
| `googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | Optional. Enables image search. Image bytes are returned. |
| `computerUse` | `ComputerUse` | 否 | Optional. Tool to support the model interacting directly with the computer. If enabled, it automatically populates computer-use specific Function Declarations. |
| `computerUse.environment` | `string enum` | 是 | The environment being operated. 可选值： `ENVIRONMENT_UNSPECIFIED`: Defaults to browser. `ENVIRONMENT_BROWSER`: Operates in a web browser. `ENVIRONMENT_MOBILE`: Operates in a mobile environment. `ENVIRONMENT_DESKTOP`: Operates in a desktop environment. |
| `computerUse.excludedPredefinedFunctions` | `string array` | 否 | Optional. By default, predefined functions are included in the final model call. Some of them can be explicitly excluded from being automatically included. This can serve two purposes: 1. Using a more restricted / different action space. 2. Improving the definitions / instructions of predefined functions. |
| `computerUse.enablePromptInjectionDetection` | `boolean` | 否 | Optional. Whether enable the prompt injection detection check on computer-use request. |
| `computerUse.disabledSafetyPolicies` | `string enum array` | 否 | Optional. Disabled safety policies for computer use. 可选值： `SAFETY_POLICY_UNSPECIFIED`: Unspecified safety policy. `FINANCIAL_TRANSACTIONS`: Safety policy for financial transactions. `SENSITIVE_DATA_MODIFICATION`: Safety policy for sensitive data modification. `COMMUNICATION_TOOL`: Safety policy for communication tools (e.g. Gmail, Chat, Meet). `ACCOUNT_CREATION`: Safety policy for account creation. `DATA_MODIFICATION`: Safety policy for data modification. `USER_CONSENT_MANAGEMENT`: Safety policy for user consent management. `LEGAL_TERMS_AND_AGREEMENTS`: Safety policy for legal terms and agreements. |
| `urlContext` | `UrlContext` | 否 | Optional. Tool to support URL context retrieval. |
| `fileSearch` | `FileSearch` | 否 | Optional. FileSearch tool type. Tool to retrieve knowledge from Semantic Retrieval corpora. |
| `fileSearch.fileSearchStoreNames` | `string array` | 是 | The names of the file_search_stores to retrieve from. Example: `fileSearchStores/my-file-search-store-123` |
| `fileSearch.topK` | `integer` | 否 | Optional. The number of semantic retrieval chunks to retrieve. |
| `fileSearch.metadataFilter` | `string` | 否 | Optional. Metadata filter to apply to the semantic retrieval documents and chunks. |
| `mcpServers` | `McpServer array` | 否 | Optional. MCP Servers to connect to. |
| `mcpServers.transport` | `Union type` | 否 | The transport to use to connect to the MCPServer. Union field `transport` can be only one of the following: |
| `mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | A transport that can stream HTTP requests and responses. |
| `mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp" |
| `mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | Optional: Fields for authentication headers, timeouts, etc., if needed. |
| `mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | HTTP timeout for regular operations. |
| `mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | Timeout for SSE read operations. |
| `mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | Whether to close the client session when the transport closes. |
| `mcpServers.name` | `string` | 否 | The name of the MCPServer. |
| `googleMaps` | `GoogleMaps` | 否 | Optional. Tool that allows grounding the model's response with geospatial context related to the user's query. |
| `googleMaps.enableWidget` | `boolean` | 否 | Optional. Whether to return a widget context token in the GroundingMetadata of the response. Developers can use the widget context token to render a Google Maps widget with geospatial context related to the places that the model references in the response. |
