---
title: 计算 Token 数
description: 
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:countTokens`

Runs a model's tokenizer on input `Content` and returns the token count.
Refer to the [tokens guide](/docs/tokens)
to learn more about tokens.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | The model ID, for example `gemini-2.5-flash`. Forms the resource name `models/{model}`. |


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `contents` | `Content array` | 否 | Optional. The input given to the model as a prompt. This field is ignored when `generate_content_request` is set. |
| `contents.parts` | `Part array` | 否 | Ordered `Parts` that constitute a single message. Parts may have different MIME types. |
| `contents.parts.data` | `Union type` | 否 | Union field `data` can be only one of the following: |
| `contents.parts.data.text` | `string` | 否 | Inline text. |
| `contents.parts.data.inlineData` | `Blob` | 否 | Inline media bytes. |
| `contents.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `contents.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `contents.parts.data.inlineData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `contents.parts.data.functionCall` | `FunctionCall` | 否 | A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values. |
| `contents.parts.data.functionCall.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `contents.parts.data.functionCall.id` | `string` | 否 | Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `contents.parts.data.functionCall.args` | `object` | 否 | Optional. The function parameters and values in JSON object format. |
| `contents.parts.data.functionResponse` | `FunctionResponse` | 否 | The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model. |
| `contents.parts.data.functionResponse.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `contents.parts.data.functionResponse.response` | `object` | 是 | The function response in JSON object format. Callers can use any keys of their choice that fit the function's syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal). |
| `contents.parts.data.functionResponse.id` | `string` | 否 | Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `contents.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `contents.parts.data.functionResponse.parts.data` | `Union type` | 否 | The data of the function response part. Union field `data` can be only one of the following: |
| `contents.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | Inline media bytes. |
| `contents.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `contents.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `contents.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `contents.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | URI based data. |
| `contents.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `contents.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `contents.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `contents.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `contents.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `contents.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `contents.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `contents.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `contents.parts.data.functionResponse.willContinue` | `boolean` | 否 | Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. |
| `contents.parts.data.functionResponse.scheduling` | `string enum` | 否 | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output. |
| `contents.parts.data.fileData` | `FileData` | 否 | URI based data. |
| `contents.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `contents.parts.data.fileData.mimeType` | `string` | 否 | Optional. The IANA standard MIME type of the source data. |
| `contents.parts.data.fileData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `contents.parts.data.executableCode` | `ExecutableCode` | 否 | Code generated by the model that is meant to be executed. |
| `contents.parts.data.executableCode.language` | `string enum` | 是 | Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language. |
| `contents.parts.data.executableCode.code` | `string` | 是 | The code to be executed. |
| `contents.parts.data.executableCode.id` | `string` | 否 | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `contents.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | Result of executing the `ExecutableCode`. |
| `contents.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present. |
| `contents.parts.data.codeExecutionResult.id` | `string` | 否 | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `contents.parts.data.codeExecutionResult.output` | `string` | 否 | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |
| `contents.parts.data.toolCall` | `ToolCall` | 否 | Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `contents.parts.data.toolCall.toolType` | `ToolType` | 是 | The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `contents.parts.data.toolCall.id` | `string` | 否 | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `contents.parts.data.toolCall.toolName` | `string` | 否 | Optional. The name of the tool that was called. |
| `contents.parts.data.toolCall.args` | `object` | 否 | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `contents.parts.data.toolResponse` | `ToolResponse` | 否 | The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `contents.parts.data.toolResponse.toolType` | `ToolType` | 是 | The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `contents.parts.data.toolResponse.id` | `string` | 否 | Optional. The identifier of the tool call this response is for. |
| `contents.parts.data.toolResponse.response` | `object` | 否 | Optional. The tool response. |
| `contents.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `contents.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `contents.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `contents.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `contents.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `contents.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `contents.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `contents.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `contents.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `contents.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `contents.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `contents.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `contents.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `contents.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `contents.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `contents.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `contents.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `contents.parts.thought` | `boolean` | 否 | Optional. Indicates if the part is thought from the model. |
| `contents.parts.thoughtSignature` | `string` | 否 | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `contents.parts.partMetadata` | `object` | 否 | Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams. |
| `contents.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `contents.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `contents.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `contents.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `contents.parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `contents.parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `contents.parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `contents.parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `contents.parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `contents.parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `contents.parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `contents.parts.audioTranscription.languageCode` | `string` | 否 | Optional. Represents the [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) language code of the detected language for this audio segment (e.g. "en", "es"). Populated automatically in `VERBATIM` transcription mode. |
| `contents.parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `contents.parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `contents.parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `contents.parts.imageMetadata` | `ImageMetadata` | 否 | Optional. Metadata describing how the model uses an input image. Only valid on parts that contain an image. |
| `contents.parts.imageMetadata.referenceType` | `string enum` | 否 | Optional. How the model uses this image. 可选值： `REFERENCE_TYPE_UNSPECIFIED`: Default value. No masked-editing role is assigned to the image. `BASE_IMAGE`: The image to edit; the mask is applied to it. At most one per turn. If no image is marked, the model selects the image to edit. `MASK`: A mask over the base image. White pixels mark the area to edit. Exactly one per masked edit; must match the base image's size. |
| `contents.role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |
| `generateContentRequest` | `GenerateContentRequest` | 否 | Optional. The overall input given to the `Model`. This includes the prompt as well as other model steering information like [system instructions](/docs/text-generation#system-instructions), and/or function declarations for [function calling](/docs/function-calling). `Model`s/`Content`s and `generate_content_request`s are mutually exclusive. You can either send `Model` + `Content`s or a `generate_content_request`, but never both. |
| `generateContentRequest.model` | `string` | 是 | The name of the `Model` to use for generating the completion. Format: `models/{model}`. |
| `generateContentRequest.contents` | `Content array` | 是 | The content of the current conversation with the model. For single-turn queries, this is a single instance. For multi-turn queries like [chat](/docs/text-generation#multi-turn-conversations), this is a repeated field that contains the conversation history and the latest request. |
| `generateContentRequest.contents.parts` | `Part array` | 否 | Ordered `Parts` that constitute a single message. Parts may have different MIME types. |
| `generateContentRequest.contents.parts.data` | `Union type` | 否 | Union field `data` can be only one of the following: |
| `generateContentRequest.contents.parts.data.text` | `string` | 否 | Inline text. |
| `generateContentRequest.contents.parts.data.inlineData` | `Blob` | 否 | Inline media bytes. |
| `generateContentRequest.contents.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `generateContentRequest.contents.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `generateContentRequest.contents.parts.data.inlineData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `generateContentRequest.contents.parts.data.functionCall` | `FunctionCall` | 否 | A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values. |
| `generateContentRequest.contents.parts.data.functionCall.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `generateContentRequest.contents.parts.data.functionCall.id` | `string` | 否 | Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `generateContentRequest.contents.parts.data.functionCall.args` | `object` | 否 | Optional. The function parameters and values in JSON object format. |
| `generateContentRequest.contents.parts.data.functionResponse` | `FunctionResponse` | 否 | The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model. |
| `generateContentRequest.contents.parts.data.functionResponse.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `generateContentRequest.contents.parts.data.functionResponse.response` | `object` | 是 | The function response in JSON object format. Callers can use any keys of their choice that fit the function's syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal). |
| `generateContentRequest.contents.parts.data.functionResponse.id` | `string` | 否 | Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `generateContentRequest.contents.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data` | `Union type` | 否 | The data of the function response part. Union field `data` can be only one of the following: |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | Inline media bytes. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | URI based data. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `generateContentRequest.contents.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `generateContentRequest.contents.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `generateContentRequest.contents.parts.data.functionResponse.willContinue` | `boolean` | 否 | Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. |
| `generateContentRequest.contents.parts.data.functionResponse.scheduling` | `string enum` | 否 | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output. |
| `generateContentRequest.contents.parts.data.fileData` | `FileData` | 否 | URI based data. |
| `generateContentRequest.contents.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `generateContentRequest.contents.parts.data.fileData.mimeType` | `string` | 否 | Optional. The IANA standard MIME type of the source data. |
| `generateContentRequest.contents.parts.data.fileData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `generateContentRequest.contents.parts.data.executableCode` | `ExecutableCode` | 否 | Code generated by the model that is meant to be executed. |
| `generateContentRequest.contents.parts.data.executableCode.language` | `string enum` | 是 | Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language. |
| `generateContentRequest.contents.parts.data.executableCode.code` | `string` | 是 | The code to be executed. |
| `generateContentRequest.contents.parts.data.executableCode.id` | `string` | 否 | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `generateContentRequest.contents.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | Result of executing the `ExecutableCode`. |
| `generateContentRequest.contents.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present. |
| `generateContentRequest.contents.parts.data.codeExecutionResult.id` | `string` | 否 | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `generateContentRequest.contents.parts.data.codeExecutionResult.output` | `string` | 否 | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |
| `generateContentRequest.contents.parts.data.toolCall` | `ToolCall` | 否 | Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `generateContentRequest.contents.parts.data.toolCall.toolType` | `ToolType` | 是 | The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `generateContentRequest.contents.parts.data.toolCall.id` | `string` | 否 | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `generateContentRequest.contents.parts.data.toolCall.toolName` | `string` | 否 | Optional. The name of the tool that was called. |
| `generateContentRequest.contents.parts.data.toolCall.args` | `object` | 否 | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `generateContentRequest.contents.parts.data.toolResponse` | `ToolResponse` | 否 | The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `generateContentRequest.contents.parts.data.toolResponse.toolType` | `ToolType` | 是 | The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `generateContentRequest.contents.parts.data.toolResponse.id` | `string` | 否 | Optional. The identifier of the tool call this response is for. |
| `generateContentRequest.contents.parts.data.toolResponse.response` | `object` | 否 | Optional. The tool response. |
| `generateContentRequest.contents.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `generateContentRequest.contents.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `generateContentRequest.contents.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `generateContentRequest.contents.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `generateContentRequest.contents.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `generateContentRequest.contents.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `generateContentRequest.contents.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `generateContentRequest.contents.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `generateContentRequest.contents.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `generateContentRequest.contents.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `generateContentRequest.contents.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `generateContentRequest.contents.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `generateContentRequest.contents.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `generateContentRequest.contents.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `generateContentRequest.contents.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `generateContentRequest.contents.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `generateContentRequest.contents.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `generateContentRequest.contents.parts.thought` | `boolean` | 否 | Optional. Indicates if the part is thought from the model. |
| `generateContentRequest.contents.parts.thoughtSignature` | `string` | 否 | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `generateContentRequest.contents.parts.partMetadata` | `object` | 否 | Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams. |
| `generateContentRequest.contents.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `generateContentRequest.contents.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `generateContentRequest.contents.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `generateContentRequest.contents.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `generateContentRequest.contents.parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `generateContentRequest.contents.parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `generateContentRequest.contents.parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `generateContentRequest.contents.parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `generateContentRequest.contents.parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `generateContentRequest.contents.parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `generateContentRequest.contents.parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `generateContentRequest.contents.parts.audioTranscription.languageCode` | `string` | 否 | Optional. Represents the [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) language code of the detected language for this audio segment (e.g. "en", "es"). Populated automatically in `VERBATIM` transcription mode. |
| `generateContentRequest.contents.parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `generateContentRequest.contents.parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `generateContentRequest.contents.parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `generateContentRequest.contents.parts.imageMetadata` | `ImageMetadata` | 否 | Optional. Metadata describing how the model uses an input image. Only valid on parts that contain an image. |
| `generateContentRequest.contents.parts.imageMetadata.referenceType` | `string enum` | 否 | Optional. How the model uses this image. 可选值： `REFERENCE_TYPE_UNSPECIFIED`: Default value. No masked-editing role is assigned to the image. `BASE_IMAGE`: The image to edit; the mask is applied to it. At most one per turn. If no image is marked, the model selects the image to edit. `MASK`: A mask over the base image. White pixels mark the area to edit. Exactly one per masked edit; must match the base image's size. |
| `generateContentRequest.contents.role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |
| `generateContentRequest.systemInstruction` | `Content` | 否 | Optional. Developer set [system instruction(s)](/docs/text-generation#system-instructions). Currently, text only. |
| `generateContentRequest.systemInstruction.parts` | `Part array` | 否 | Ordered `Parts` that constitute a single message. Parts may have different MIME types. |
| `generateContentRequest.systemInstruction.parts.data` | `Union type` | 否 | Union field `data` can be only one of the following: |
| `generateContentRequest.systemInstruction.parts.data.text` | `string` | 否 | Inline text. |
| `generateContentRequest.systemInstruction.parts.data.inlineData` | `Blob` | 否 | Inline media bytes. |
| `generateContentRequest.systemInstruction.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `generateContentRequest.systemInstruction.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `generateContentRequest.systemInstruction.parts.data.inlineData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `generateContentRequest.systemInstruction.parts.data.functionCall` | `FunctionCall` | 否 | A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values. |
| `generateContentRequest.systemInstruction.parts.data.functionCall.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `generateContentRequest.systemInstruction.parts.data.functionCall.id` | `string` | 否 | Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `generateContentRequest.systemInstruction.parts.data.functionCall.args` | `object` | 否 | Optional. The function parameters and values in JSON object format. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse` | `FunctionResponse` | 否 | The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.response` | `object` | 是 | The function response in JSON object format. Callers can use any keys of their choice that fit the function's syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal). |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.id` | `string` | 否 | Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data` | `Union type` | 否 | The data of the function response part. Union field `data` can be only one of the following: |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | Inline media bytes. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | URI based data. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.willContinue` | `boolean` | 否 | Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.scheduling` | `string enum` | 否 | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output. |
| `generateContentRequest.systemInstruction.parts.data.fileData` | `FileData` | 否 | URI based data. |
| `generateContentRequest.systemInstruction.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `generateContentRequest.systemInstruction.parts.data.fileData.mimeType` | `string` | 否 | Optional. The IANA standard MIME type of the source data. |
| `generateContentRequest.systemInstruction.parts.data.fileData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `generateContentRequest.systemInstruction.parts.data.executableCode` | `ExecutableCode` | 否 | Code generated by the model that is meant to be executed. |
| `generateContentRequest.systemInstruction.parts.data.executableCode.language` | `string enum` | 是 | Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language. |
| `generateContentRequest.systemInstruction.parts.data.executableCode.code` | `string` | 是 | The code to be executed. |
| `generateContentRequest.systemInstruction.parts.data.executableCode.id` | `string` | 否 | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `generateContentRequest.systemInstruction.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | Result of executing the `ExecutableCode`. |
| `generateContentRequest.systemInstruction.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present. |
| `generateContentRequest.systemInstruction.parts.data.codeExecutionResult.id` | `string` | 否 | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `generateContentRequest.systemInstruction.parts.data.codeExecutionResult.output` | `string` | 否 | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |
| `generateContentRequest.systemInstruction.parts.data.toolCall` | `ToolCall` | 否 | Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `generateContentRequest.systemInstruction.parts.data.toolCall.toolType` | `ToolType` | 是 | The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `generateContentRequest.systemInstruction.parts.data.toolCall.id` | `string` | 否 | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `generateContentRequest.systemInstruction.parts.data.toolCall.toolName` | `string` | 否 | Optional. The name of the tool that was called. |
| `generateContentRequest.systemInstruction.parts.data.toolCall.args` | `object` | 否 | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `generateContentRequest.systemInstruction.parts.data.toolResponse` | `ToolResponse` | 否 | The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `generateContentRequest.systemInstruction.parts.data.toolResponse.toolType` | `ToolType` | 是 | The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `generateContentRequest.systemInstruction.parts.data.toolResponse.id` | `string` | 否 | Optional. The identifier of the tool call this response is for. |
| `generateContentRequest.systemInstruction.parts.data.toolResponse.response` | `object` | 否 | Optional. The tool response. |
| `generateContentRequest.systemInstruction.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `generateContentRequest.systemInstruction.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `generateContentRequest.systemInstruction.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `generateContentRequest.systemInstruction.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `generateContentRequest.systemInstruction.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `generateContentRequest.systemInstruction.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `generateContentRequest.systemInstruction.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `generateContentRequest.systemInstruction.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `generateContentRequest.systemInstruction.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `generateContentRequest.systemInstruction.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `generateContentRequest.systemInstruction.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `generateContentRequest.systemInstruction.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `generateContentRequest.systemInstruction.parts.thought` | `boolean` | 否 | Optional. Indicates if the part is thought from the model. |
| `generateContentRequest.systemInstruction.parts.thoughtSignature` | `string` | 否 | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `generateContentRequest.systemInstruction.parts.partMetadata` | `object` | 否 | Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams. |
| `generateContentRequest.systemInstruction.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `generateContentRequest.systemInstruction.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `generateContentRequest.systemInstruction.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `generateContentRequest.systemInstruction.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `generateContentRequest.systemInstruction.parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `generateContentRequest.systemInstruction.parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `generateContentRequest.systemInstruction.parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `generateContentRequest.systemInstruction.parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `generateContentRequest.systemInstruction.parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `generateContentRequest.systemInstruction.parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `generateContentRequest.systemInstruction.parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `generateContentRequest.systemInstruction.parts.audioTranscription.languageCode` | `string` | 否 | Optional. Represents the [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) language code of the detected language for this audio segment (e.g. "en", "es"). Populated automatically in `VERBATIM` transcription mode. |
| `generateContentRequest.systemInstruction.parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `generateContentRequest.systemInstruction.parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `generateContentRequest.systemInstruction.parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `generateContentRequest.systemInstruction.parts.imageMetadata` | `ImageMetadata` | 否 | Optional. Metadata describing how the model uses an input image. Only valid on parts that contain an image. |
| `generateContentRequest.systemInstruction.parts.imageMetadata.referenceType` | `string enum` | 否 | Optional. How the model uses this image. 可选值： `REFERENCE_TYPE_UNSPECIFIED`: Default value. No masked-editing role is assigned to the image. `BASE_IMAGE`: The image to edit; the mask is applied to it. At most one per turn. If no image is marked, the model selects the image to edit. `MASK`: A mask over the base image. White pixels mark the area to edit. Exactly one per masked edit; must match the base image's size. |
| `generateContentRequest.systemInstruction.role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |
| `generateContentRequest.tools` | `Tool array` | 否 | Optional. A list of `Tools` the `Model` may use to generate the next response. A `Tool` is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the `Model`. Supported `Tool`s are `Function` and `code_execution`. Refer to the [Function calling](/docs/function-calling) and the [Code execution](/docs/code-execution) guides to learn more. |
| `generateContentRequest.tools.functionDeclarations` | `FunctionDeclaration array` | 否 | Optional. A list of `FunctionDeclarations` available to the model that can be used for function calling. The model or system does not execute the function. Instead the defined function may be returned as a FunctionCall with arguments to the client side for execution. The model may decide to call a subset of these functions by populating FunctionCall in the response. The next conversation turn may contain a FunctionResponse with the Content.role "function" generation context for the next model turn. |
| `generateContentRequest.tools.functionDeclarations.name` | `string` | 是 | The name of the function. Must be a-z, A-Z, 0-9, or contain underscores, colons, dots, and dashes, with a maximum length of 128. |
| `generateContentRequest.tools.functionDeclarations.description` | `string` | 是 | A brief description of the function. |
| `generateContentRequest.tools.functionDeclarations.parameters` | `Schema` | 否 | Optional. Describes the parameters to this function. Reflects the Open API 3.03 Parameter Object string Key: the name of the parameter. Parameter names are case sensitive. Schema Value: the Schema defining the type used for the parameter. |
| `generateContentRequest.tools.functionDeclarations.parameters.type` | `Type` | 是 | Data type. 可选值： `TYPE_UNSPECIFIED`: Not specified, should not be used. `STRING`: String type. `NUMBER`: Number type. `INTEGER`: Integer type. `BOOLEAN`: Boolean type. `ARRAY`: Array type. `OBJECT`: Object type. `NULL`: Null type. |
| `generateContentRequest.tools.functionDeclarations.parameters.format` | `string` | 否 | Optional. The format of the data. Any value is allowed, but most do not trigger any special functionality. |
| `generateContentRequest.tools.functionDeclarations.parameters.title` | `string` | 否 | Optional. The title of the schema. |
| `generateContentRequest.tools.functionDeclarations.parameters.description` | `string` | 否 | Optional. A brief description of the parameter. This could contain examples of use. Parameter description may be formatted as Markdown. |
| `generateContentRequest.tools.functionDeclarations.parameters.nullable` | `boolean` | 否 | Optional. Indicates if the value may be null. |
| `generateContentRequest.tools.functionDeclarations.parameters.enum` | `string array` | 否 | Optional. Possible values of the element of Type.STRING with enum format. For example we can define an Enum Direction as : {type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `generateContentRequest.tools.functionDeclarations.parameters.items` | `Schema` | 否 | Optional. Schema of the elements of Type.ARRAY. |
| `generateContentRequest.tools.functionDeclarations.parameters.maxItems` | `string` | 否 | Optional. Maximum number of the elements for Type.ARRAY. |
| `generateContentRequest.tools.functionDeclarations.parameters.minItems` | `string` | 否 | Optional. Minimum number of the elements for Type.ARRAY. |
| `generateContentRequest.tools.functionDeclarations.parameters.properties` | `object` | 否 | Optional. Properties of Type.OBJECT. |
| `generateContentRequest.tools.functionDeclarations.parameters.required` | `string array` | 否 | Optional. Required properties of Type.OBJECT. |
| `generateContentRequest.tools.functionDeclarations.parameters.minProperties` | `string` | 否 | Optional. Minimum number of the properties for Type.OBJECT. |
| `generateContentRequest.tools.functionDeclarations.parameters.maxProperties` | `string` | 否 | Optional. Maximum number of the properties for Type.OBJECT. |
| `generateContentRequest.tools.functionDeclarations.parameters.minimum` | `number` | 否 | Optional. SCHEMA FIELDS FOR TYPE INTEGER and NUMBER Minimum value of the Type.INTEGER and Type.NUMBER |
| `generateContentRequest.tools.functionDeclarations.parameters.maximum` | `number` | 否 | Optional. Maximum value of the Type.INTEGER and Type.NUMBER |
| `generateContentRequest.tools.functionDeclarations.parameters.minLength` | `string` | 否 | Optional. SCHEMA FIELDS FOR TYPE STRING Minimum length of the Type.STRING |
| `generateContentRequest.tools.functionDeclarations.parameters.maxLength` | `string` | 否 | Optional. Maximum length of the Type.STRING |
| `generateContentRequest.tools.functionDeclarations.parameters.pattern` | `string` | 否 | Optional. Pattern of the Type.STRING to restrict a string to a regular expression. |
| `generateContentRequest.tools.functionDeclarations.parameters.example` | `object` | 否 | Optional. Example of the object. Will only populated when the object is the root. |
| `generateContentRequest.tools.functionDeclarations.parameters.anyOf` | `Schema array` | 否 | Optional. The value should be validated against any (one or more) of the subschemas in the list. |
| `generateContentRequest.tools.functionDeclarations.parameters.propertyOrdering` | `string array` | 否 | Optional. The order of the properties. Not a standard field in open api spec. Used to determine the order of the properties in the response. |
| `generateContentRequest.tools.functionDeclarations.parameters.default` | `object` | 否 | Optional. Default value of the field. Per JSON Schema, this field is intended for documentation generators and doesn't affect validation. Thus it's included here and ignored so that developers who send schemas with a `default` field don't get unknown-field errors. |
| `generateContentRequest.tools.functionDeclarations.parametersJsonSchema` | `object` | 否 | Optional. Describes the parameters to the function in JSON Schema format. The schema must describe an object where the properties are the parameters to the function. For example: `{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` This field is mutually exclusive with `parameters`. |
| `generateContentRequest.tools.functionDeclarations.response` | `Schema` | 否 | Optional. Describes the output from this function in JSON Schema format. Reflects the Open API 3.03 Response Object. The Schema defines the type used for the response value of the function. |
| `generateContentRequest.tools.functionDeclarations.response.type` | `Type` | 是 | Data type. 可选值： `TYPE_UNSPECIFIED`: Not specified, should not be used. `STRING`: String type. `NUMBER`: Number type. `INTEGER`: Integer type. `BOOLEAN`: Boolean type. `ARRAY`: Array type. `OBJECT`: Object type. `NULL`: Null type. |
| `generateContentRequest.tools.functionDeclarations.response.format` | `string` | 否 | Optional. The format of the data. Any value is allowed, but most do not trigger any special functionality. |
| `generateContentRequest.tools.functionDeclarations.response.title` | `string` | 否 | Optional. The title of the schema. |
| `generateContentRequest.tools.functionDeclarations.response.description` | `string` | 否 | Optional. A brief description of the parameter. This could contain examples of use. Parameter description may be formatted as Markdown. |
| `generateContentRequest.tools.functionDeclarations.response.nullable` | `boolean` | 否 | Optional. Indicates if the value may be null. |
| `generateContentRequest.tools.functionDeclarations.response.enum` | `string array` | 否 | Optional. Possible values of the element of Type.STRING with enum format. For example we can define an Enum Direction as : {type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `generateContentRequest.tools.functionDeclarations.response.items` | `Schema` | 否 | Optional. Schema of the elements of Type.ARRAY. |
| `generateContentRequest.tools.functionDeclarations.response.maxItems` | `string` | 否 | Optional. Maximum number of the elements for Type.ARRAY. |
| `generateContentRequest.tools.functionDeclarations.response.minItems` | `string` | 否 | Optional. Minimum number of the elements for Type.ARRAY. |
| `generateContentRequest.tools.functionDeclarations.response.properties` | `object` | 否 | Optional. Properties of Type.OBJECT. |
| `generateContentRequest.tools.functionDeclarations.response.required` | `string array` | 否 | Optional. Required properties of Type.OBJECT. |
| `generateContentRequest.tools.functionDeclarations.response.minProperties` | `string` | 否 | Optional. Minimum number of the properties for Type.OBJECT. |
| `generateContentRequest.tools.functionDeclarations.response.maxProperties` | `string` | 否 | Optional. Maximum number of the properties for Type.OBJECT. |
| `generateContentRequest.tools.functionDeclarations.response.minimum` | `number` | 否 | Optional. SCHEMA FIELDS FOR TYPE INTEGER and NUMBER Minimum value of the Type.INTEGER and Type.NUMBER |
| `generateContentRequest.tools.functionDeclarations.response.maximum` | `number` | 否 | Optional. Maximum value of the Type.INTEGER and Type.NUMBER |
| `generateContentRequest.tools.functionDeclarations.response.minLength` | `string` | 否 | Optional. SCHEMA FIELDS FOR TYPE STRING Minimum length of the Type.STRING |
| `generateContentRequest.tools.functionDeclarations.response.maxLength` | `string` | 否 | Optional. Maximum length of the Type.STRING |
| `generateContentRequest.tools.functionDeclarations.response.pattern` | `string` | 否 | Optional. Pattern of the Type.STRING to restrict a string to a regular expression. |
| `generateContentRequest.tools.functionDeclarations.response.example` | `object` | 否 | Optional. Example of the object. Will only populated when the object is the root. |
| `generateContentRequest.tools.functionDeclarations.response.anyOf` | `Schema array` | 否 | Optional. The value should be validated against any (one or more) of the subschemas in the list. |
| `generateContentRequest.tools.functionDeclarations.response.propertyOrdering` | `string array` | 否 | Optional. The order of the properties. Not a standard field in open api spec. Used to determine the order of the properties in the response. |
| `generateContentRequest.tools.functionDeclarations.response.default` | `object` | 否 | Optional. Default value of the field. Per JSON Schema, this field is intended for documentation generators and doesn't affect validation. Thus it's included here and ignored so that developers who send schemas with a `default` field don't get unknown-field errors. |
| `generateContentRequest.tools.functionDeclarations.responseJsonSchema` | `object` | 否 | Optional. Describes the output from this function in JSON Schema format. The value specified by the schema is the response value of the function. This field is mutually exclusive with `response`. |
| `generateContentRequest.tools.functionDeclarations.behavior` | `string enum` | 否 | Optional. Specifies the function Behavior. Currently only supported by the BidiGenerateContent method. 可选值： `UNSPECIFIED`: This value is unused. `BLOCKING`: If set, the system will wait to receive the function response before continuing the conversation. `NON_BLOCKING`: If set, the system will not wait to receive the function response. Instead, it will attempt to handle function responses as they become available while maintaining the conversation between the user and the model. |
| `generateContentRequest.tools.googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | Optional. Retrieval tool that is powered by Google search. |
| `generateContentRequest.tools.googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | Specifies the dynamic retrieval configuration for the given source. |
| `generateContentRequest.tools.googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | The mode of the predictor to be used in dynamic retrieval. 可选值： `MODE_UNSPECIFIED`: Always trigger retrieval. `MODE_DYNAMIC`: Run retrieval only when system decides it is necessary. |
| `generateContentRequest.tools.googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | The threshold to be used in dynamic retrieval. If not set, a system default value is used. |
| `generateContentRequest.tools.codeExecution` | `CodeExecution` | 否 | Optional. Enables the model to execute code as part of generation. |
| `generateContentRequest.tools.googleSearch` | `GoogleSearch` | 否 | Optional. GoogleSearch tool type. Tool to support Google Search in Model. Powered by Google. |
| `generateContentRequest.tools.googleSearch.timeRangeFilter` | `Interval` | 否 | Optional. Filter search results to a specific time range. If customers set a start time, they must set an end time (and vice versa). |
| `generateContentRequest.tools.googleSearch.timeRangeFilter.startTime` | `string` | 否 | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `generateContentRequest.tools.googleSearch.timeRangeFilter.endTime` | `string` | 否 | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `generateContentRequest.tools.googleSearch.searchTypes` | `SearchTypes` | 否 | Optional. The set of search types to enable. If not set, web search is enabled by default. |
| `generateContentRequest.tools.googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | Optional. Enables web search. Only text results are returned. |
| `generateContentRequest.tools.googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | Optional. Enables image search. Image bytes are returned. |
| `generateContentRequest.tools.computerUse` | `ComputerUse` | 否 | Optional. Tool to support the model interacting directly with the computer. If enabled, it automatically populates computer-use specific Function Declarations. |
| `generateContentRequest.tools.computerUse.environment` | `string enum` | 是 | The environment being operated. 可选值： `ENVIRONMENT_UNSPECIFIED`: Defaults to browser. `ENVIRONMENT_BROWSER`: Operates in a web browser. `ENVIRONMENT_MOBILE`: Operates in a mobile environment. `ENVIRONMENT_DESKTOP`: Operates in a desktop environment. |
| `generateContentRequest.tools.computerUse.excludedPredefinedFunctions` | `string array` | 否 | Optional. By default, predefined functions are included in the final model call. Some of them can be explicitly excluded from being automatically included. This can serve two purposes: 1. Using a more restricted / different action space. 2. Improving the definitions / instructions of predefined functions. |
| `generateContentRequest.tools.computerUse.enablePromptInjectionDetection` | `boolean` | 否 | Optional. Whether enable the prompt injection detection check on computer-use request. |
| `generateContentRequest.tools.computerUse.disabledSafetyPolicies` | `string enum array` | 否 | Optional. Disabled safety policies for computer use. 可选值： `SAFETY_POLICY_UNSPECIFIED`: Unspecified safety policy. `FINANCIAL_TRANSACTIONS`: Safety policy for financial transactions. `SENSITIVE_DATA_MODIFICATION`: Safety policy for sensitive data modification. `COMMUNICATION_TOOL`: Safety policy for communication tools (e.g. Gmail, Chat, Meet). `ACCOUNT_CREATION`: Safety policy for account creation. `DATA_MODIFICATION`: Safety policy for data modification. `USER_CONSENT_MANAGEMENT`: Safety policy for user consent management. `LEGAL_TERMS_AND_AGREEMENTS`: Safety policy for legal terms and agreements. |
| `generateContentRequest.tools.urlContext` | `UrlContext` | 否 | Optional. Tool to support URL context retrieval. |
| `generateContentRequest.tools.fileSearch` | `FileSearch` | 否 | Optional. FileSearch tool type. Tool to retrieve knowledge from Semantic Retrieval corpora. |
| `generateContentRequest.tools.fileSearch.fileSearchStoreNames` | `string array` | 是 | The names of the file_search_stores to retrieve from. Example: `fileSearchStores/my-file-search-store-123` |
| `generateContentRequest.tools.fileSearch.topK` | `integer` | 否 | Optional. The number of semantic retrieval chunks to retrieve. |
| `generateContentRequest.tools.fileSearch.metadataFilter` | `string` | 否 | Optional. Metadata filter to apply to the semantic retrieval documents and chunks. |
| `generateContentRequest.tools.mcpServers` | `McpServer array` | 否 | Optional. MCP Servers to connect to. |
| `generateContentRequest.tools.mcpServers.transport` | `Union type` | 否 | The transport to use to connect to the MCPServer. Union field `transport` can be only one of the following: |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | A transport that can stream HTTP requests and responses. |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp" |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | Optional: Fields for authentication headers, timeouts, etc., if needed. |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | HTTP timeout for regular operations. |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | Timeout for SSE read operations. |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | Whether to close the client session when the transport closes. |
| `generateContentRequest.tools.mcpServers.name` | `string` | 否 | The name of the MCPServer. |
| `generateContentRequest.tools.googleMaps` | `GoogleMaps` | 否 | Optional. Tool that allows grounding the model's response with geospatial context related to the user's query. |
| `generateContentRequest.tools.googleMaps.enableWidget` | `boolean` | 否 | Optional. Whether to return a widget context token in the GroundingMetadata of the response. Developers can use the widget context token to render a Google Maps widget with geospatial context related to the places that the model references in the response. |
| `generateContentRequest.toolConfig` | `ToolConfig` | 否 | Optional. Tool configuration for any `Tool` specified in the request. Refer to the [Function calling guide](/docs/function-calling#function_calling_modes) for a usage example. |
| `generateContentRequest.toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | Optional. Function calling config. |
| `generateContentRequest.toolConfig.functionCallingConfig.mode` | `string enum` | 否 | Optional. Specifies the mode in which function calling should execute. If unspecified, the default value will be set to AUTO. 可选值： `MODE_UNSPECIFIED`: Unspecified function calling mode. This value should not be used. `AUTO`: Default model behavior, model decides to predict either a function call or a natural language response. `ANY`: Model is constrained to always predicting a function call only. If "allowed_function_names" are set, the predicted function call will be limited to any one of "allowed_function_names", else the predicted function call will be any one of the provided "function_declarations". `NONE`: Model will not predict any function call. Model behavior is same as when not passing any function declarations. `VALIDATED`: Model decides to predict either a function call or a natural language response, but will validate function calls with constrained decoding. If "allowed_function_names" are set, the predicted function call will be limited to any one of "allowed_function_names", else the predicted function call will be any one of the provided "function_declarations". |
| `generateContentRequest.toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | Optional. A set of function names that, when provided, limits the functions the model will call. This should only be set when the Mode is ANY or VALIDATED. Function names should match [FunctionDeclaration.name]. When set, model will predict a function call from only allowed function names. |
| `generateContentRequest.toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | Optional. Retrieval config. |
| `generateContentRequest.toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | Optional. The location of the user. |
| `generateContentRequest.toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | The latitude in degrees. It must be in the range [-90.0, +90.0]. |
| `generateContentRequest.toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | The longitude in degrees. It must be in the range [-180.0, +180.0]. |
| `generateContentRequest.toolConfig.retrievalConfig.languageCode` | `string` | 否 | Optional. The language code of the user. Language code for content. Use language tags defined by [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt). |
| `generateContentRequest.toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | Optional. If true, the API response will include the server-side tool calls and responses within the `Content` message. This allows clients to observe the server's tool interactions. |
| `generateContentRequest.safetySettings` | `SafetySetting array` | 否 | Optional. A list of unique `SafetySetting` instances for blocking unsafe content. This will be enforced on the `GenerateContentRequest.contents` and `GenerateContentResponse.candidates`. There should not be more than one setting for each `SafetyCategory` type. The API will block any contents and responses that fail to meet the thresholds set by these settings. This list overrides the default settings for each `SafetyCategory` specified in the safety_settings. If there is no `SafetySetting` for a given `SafetyCategory` provided in the list, the API will use the default safety setting for that category. Harm categories HARM_CATEGORY_HATE_SPEECH, HARM_CATEGORY_SEXUALLY_EXPLICIT, HARM_CATEGORY_DANGEROUS_CONTENT, HARM_CATEGORY_HARASSMENT, HARM_CATEGORY_CIVIC_INTEGRITY, HARM_CATEGORY_JAILBREAK are supported. Refer to the [guide](/docs/safety-settings) for detailed information on available safety settings. Also refer to the [Safety guidance](/docs/safety-guidance) to learn how to incorporate safety considerations in your AI applications. |
| `generateContentRequest.safetySettings.category` | `HarmCategory` | 是 | The category for this setting. 可选值： `HARM_CATEGORY_UNSPECIFIED`: Category is unspecified. `HARM_CATEGORY_HARASSMENT`: **Gemini** - Harassment content. `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - Hate speech and content. `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - Sexually explicit content. `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - Dangerous content. `HARM_CATEGORY_JAILBREAK`: **Gemini** - Prompts attempting to bypass or subvert the model's safety guidelines (jailbreak attempts). |
| `generateContentRequest.safetySettings.threshold` | `string enum` | 是 | Controls the probability threshold at which harm is blocked. 可选值： `HARM_BLOCK_THRESHOLD_UNSPECIFIED`: Threshold is unspecified. `BLOCK_LOW_AND_ABOVE`: Content with NEGLIGIBLE will be allowed. `BLOCK_MEDIUM_AND_ABOVE`: Content with NEGLIGIBLE and LOW will be allowed. `BLOCK_ONLY_HIGH`: Content with NEGLIGIBLE, LOW, and MEDIUM will be allowed. `BLOCK_NONE`: All content will be allowed. `OFF`: Turn off the safety filter. |
| `generateContentRequest.generationConfig` | `GenerationConfig` | 否 | Optional. Configuration options for model generation and outputs. |
| `generateContentRequest.generationConfig.candidateCount` | `integer` | 否 | Optional. Number of generated responses to return. If unset, this will default to 1. Please note that this doesn't work for previous generation models (Gemini 1.0 family) |
| `generateContentRequest.generationConfig.stopSequences` | `string array` | 否 | Optional. The set of character sequences (up to 5) that will stop output generation. If specified, the API will stop at the first appearance of a `stop_sequence`. The stop sequence will not be included as part of the response. |
| `generateContentRequest.generationConfig.maxOutputTokens` | `integer` | 否 | Optional. The maximum number of tokens to include in a response candidate. Note: The default value varies by model, see the `Model.output_token_limit` attribute of the `Model` returned from the `getModel` function. |
| `generateContentRequest.generationConfig.temperature` | `number` | 否 | Optional. Controls the randomness of the output. Note: The default value varies by model, see the `Model.temperature` attribute of the `Model` returned from the `getModel` function. Values can range from [0.0, 2.0]. This field is no longer supported and is silently ignored on Gemini 3.6 Flash and newer models. |
| `generateContentRequest.generationConfig.topP` | `number` | 否 | Optional. The maximum cumulative probability of tokens to consider when sampling. The model uses combined Top-k and Top-p (nucleus) sampling. Tokens are sorted based on their assigned probabilities so that only the most likely tokens are considered. Top-k sampling directly limits the maximum number of tokens to consider, while Nucleus sampling limits the number of tokens based on the cumulative probability. Note: The default value varies by `Model` and is specified by the`Model.top_p` attribute returned from the `getModel` function. An empty `top_k` attribute indicates that the model doesn't apply top-k sampling and doesn't allow setting `top_k` on requests. This field is no longer supported and is silently ignored on Gemini 3.6 Flash and newer models. |
| `generateContentRequest.generationConfig.topK` | `integer` | 否 | Optional. The maximum number of tokens to consider when sampling. Gemini models use Top-p (nucleus) sampling or a combination of Top-k and nucleus sampling. Top-k sampling considers the set of `top_k` most probable tokens. Models running with nucleus sampling don't allow top_k setting. Note: The default value varies by `Model` and is specified by the`Model.top_p` attribute returned from the `getModel` function. An empty `top_k` attribute indicates that the model doesn't apply top-k sampling and doesn't allow setting `top_k` on requests. This field is no longer supported and is silently ignored on Gemini 3.6 Flash and newer models. |
| `generateContentRequest.generationConfig.seed` | `integer` | 否 | Optional. Seed used in decoding. If not set, the request uses a randomly generated seed. |
| `generateContentRequest.generationConfig.responseMimeType` | `string` | 否 | Optional. MIME type of the generated candidate text. Supported MIME types are: `text/plain`: (default) Text output. `application/json`: JSON response in the response candidates. `text/x.enum`: ENUM as a string response in the response candidates. Refer to the [docs](/docs/file-input-methods#text-file-types) for a list of all supported text MIME types. |
| `generateContentRequest.generationConfig.responseJsonSchema` | `object` | 否 | Optional. An internal detail. Use `responseJsonSchema` rather than this field. |
| `generateContentRequest.generationConfig.presencePenalty` | `number` | 否 | Optional. Presence penalty applied to the next token's logprobs if the token has already been seen in the response. This penalty is binary on/off and not dependant on the number of times the token is used (after the first). Use frequency_penalty for a penalty that increases with each use. A positive penalty will discourage the use of tokens that have already been used in the response, increasing the vocabulary. A negative penalty will encourage the use of tokens that have already been used in the response, decreasing the vocabulary. |
| `generateContentRequest.generationConfig.frequencyPenalty` | `number` | 否 | Optional. Frequency penalty applied to the next token's logprobs, multiplied by the number of times each token has been seen in the respponse so far. A positive penalty will discourage the use of tokens that have already been used, proportional to the number of times the token has been used: The more a token is used, the more difficult it is for the model to use that token again increasing the vocabulary of responses. Caution: A *negative* penalty will encourage the model to reuse tokens proportional to the number of times the token has been used. Small negative values will reduce the vocabulary of a response. Larger negative values will cause the model to start repeating a common token until it hits the max_output_tokens limit. |
| `generateContentRequest.generationConfig.responseLogprobs` | `boolean` | 否 | Optional. If true, export the logprobs results in response. |
| `generateContentRequest.generationConfig.logprobs` | `integer` | 否 | Optional. Only valid if response_logprobs=True. This sets the number of top logprobs, including the chosen candidate, to return at each decoding step in the Candidate.logprobs_result. The number must be in the range of [0, 20]. |
| `generateContentRequest.generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | Optional. Enables enhanced civic answers. It may not be available for all models. |
| `generateContentRequest.generationConfig.responseModalities` | `string enum array` | 否 | Optional. The requested modalities of the response. Represents the set of modalities that the model can return, and should be expected in the response. This is an exact match to the modalities of the response. A model may have multiple combinations of supported modalities. If the requested modalities do not match any of the supported combinations, an error will be returned. An empty list is equivalent to requesting only text. 可选值： `MODALITY_UNSPECIFIED`: Default value. `TEXT`: Indicates the model should return text. `IMAGE`: Indicates the model should return images. `AUDIO`: Indicates the model should return audio. |
| `generateContentRequest.generationConfig.speechConfig` | `SpeechConfig` | 否 | Optional. The speech generation config. |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | The configuration in case of single-voice output. |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | The configuration for the speaker to use. Union field `voiceConfig` can be only one of the following: |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | The configuration for the prebuilt voice to use. |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | Optional. The name of the preset voice to use. |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | Optional. The speaker identifier for synthesis. Supported formats: - Speaker name for prebuilt voices (for example, `Orus` or `Kore`). - Voice ID for stored voices (for example, `voice_xxx`). - Voice replication key (for example, `voicekey_xxx`). |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | Optional. The configuration for the multi-speaker setup. It is mutually exclusive with the voice_config field. |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | All the enabled speaker voices. |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | The name of the speaker to use. Should be the same as in the prompt. |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | The configuration for the voice to use. |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | The configuration for the speaker to use. Union field `voiceConfig` can be only one of the following: |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | The configuration for the prebuilt voice to use. |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | Optional. The name of the preset voice to use. |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | Optional. The speaker identifier for synthesis. Supported formats: - Speaker name for prebuilt voices (for example, `Orus` or `Kore`). - Voice ID for stored voices (for example, `voice_xxx`). - Voice replication key (for example, `voicekey_xxx`). |
| `generateContentRequest.generationConfig.speechConfig.languageCode` | `string` | 否 | Optional. The IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language code that the user configured the app to use. Used for speech recognition and synthesis. Valid values are: `de-DE`, `en-AU`, `en-GB`, `en-IN`, `en-US`, `es-US`, `fr-FR`, `hi-IN`, `pt-BR`, `ar-XA`, `es-ES`, `fr-CA`, `id-ID`, `it-IT`, `ja-JP`, `tr-TR`, `vi-VN`, `bn-IN`, `gu-IN`, `kn-IN`, `ml-IN`, `mr-IN`, `ta-IN`, `te-IN`, `nl-NL`, `ko-KR`, `cmn-CN`, `pl-PL`, `ru-RU`, and `th-TH`. |
| `generateContentRequest.generationConfig.speechConfig.textNormalization` | `string enum` | 否 | Optional. Controls text normalization before speech synthesis. 可选值： `TEXT_NORMALIZATION_UNSPECIFIED`: Unspecified text normalization mode. Defaults to `AUTO`. `AUTO`: Automatically determines whether to apply text normalization based on the model and speech mode. `ENABLED`: Enables text normalization for numbers, currencies, dates, and units. `DISABLED`: Disables text normalization for pre-normalized or phonetic inputs. |
| `generateContentRequest.generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | Optional. Config for thinking features. An error will be returned if this field is set for models that don't support thinking. |
| `generateContentRequest.generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | Indicates whether to include thoughts in the response. If true, thoughts are returned only when available. |
| `generateContentRequest.generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | The number of thoughts tokens that the model should generate. |
| `generateContentRequest.generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | Optional. Controls the maximum depth of the model's internal reasoning process before it produces a response. The default value is model-dependent. Refer to the [Thinking levels guide](/docs/thinking#thinking-levels) for more details. Recommended for Gemini 3 or later models. Use with earlier models results in an error. 可选值： `THINKING_LEVEL_UNSPECIFIED`: Default value. `MINIMAL`: Little to no thinking. `LOW`: Low thinking level. `MEDIUM`: Medium thinking level. `HIGH`: High thinking level. `XHIGH`: XHigh thinking level. |
| `generateContentRequest.generationConfig.imageConfig` | `ImageConfig` | 否 | Optional. Config for image generation. An error will be returned if this field is set for models that don't support these config options. |
| `generateContentRequest.generationConfig.imageConfig.aspectRatio` | `string` | 否 | Optional. The aspect ratio of the image to generate. Supported aspect ratios: `1:1`, `1:4`, `4:1`, `1:8`, `8:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, or `21:9`. If not specified, the model will choose a default aspect ratio based on any reference images provided. |
| `generateContentRequest.generationConfig.imageConfig.imageSize` | `string` | 否 | Optional. Specifies the size of generated images. Supported values are `512`, `1K`, `2K`, `4K`. If not specified, the model will use default value `1K`. |
| `generateContentRequest.generationConfig.imageConfig.background` | `string enum` | 否 | Optional. Background transparency mode for generated images. 可选值： `BACKGROUND_UNSPECIFIED`: Default value. Treated as `AUTO`. `AUTO`: The model automatically decides whether the background is transparent or opaque based on the prompt. Supported when the output MIME type is `image/png`, `image/jpeg`, or unset (when unset, transparent images are returned as `image/png` and opaque images as `image/jpeg`). `TRANSPARENT`: Generates an image with a transparent background. Supported when the output MIME type is `image/png` or unset (unset returns `image/png`); fails with `INVALID_ARGUMENT` when the output MIME type is `image/jpeg`. `OPAQUE`: Generates an image with an opaque background. |
| `generateContentRequest.generationConfig.imageConfig.task` | `string enum` | 否 | Optional. Optional image task. If not set, the model decides what to do from the prompt and input images. 可选值： `TASK_UNSPECIFIED`: The model decides what to do from the prompt and input images. `UPSCALE`: Upscales the input images to `image_size` without changing their content. Returns one image per input image, in input order. `SVG_LAYERING`: Generates an image as separate SVG layers. |
| `generateContentRequest.generationConfig.mediaResolution` | `string enum` | 否 | Optional. If specified, the media resolution specified will be used. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low (64 tokens). `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium (256 tokens). `MEDIA_RESOLUTION_HIGH`: Media resolution set to high (zoomed reframing with 256 tokens). |
| `generateContentRequest.generationConfig.enableAffectiveDialog` | `boolean` | 否 | Optional. If enabled, the model will detect emotions and adapt its responses accordingly. |
| `generateContentRequest.generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | Optional. Configuration for the response output format. Allows specifying output configuration per modality (text, audio, image) in a flat structure. |
| `generateContentRequest.generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | Optional. Text output format configuration. |
| `generateContentRequest.generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | Optional. The MIME type of the text output. 可选值： `MIME_TYPE_UNSPECIFIED`: Default value. This value is unused. `APPLICATION_JSON`: JSON output format. `TEXT_PLAIN`: Plain text output format. |
| `generateContentRequest.generationConfig.responseFormat.text.schema` | `object` | 否 | Optional. The JSON schema that the output should conform to. Only applicable when mime_type is APPLICATION_JSON. |
| `generateContentRequest.generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | Optional. Audio output format configuration. |
| `generateContentRequest.generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | Optional. The MIME type of the audio output. 可选值： `MIME_TYPE_UNSPECIFIED`: Default value. This value is unused. `AUDIO_MP3`: MP3 audio format. `AUDIO_OGG_OPUS`: OGG Opus audio format. `AUDIO_L16`: Raw PCM (L16) audio format. `AUDIO_WAV`: WAV audio format. `AUDIO_ALAW`: A-law audio format. `AUDIO_MULAW`: Mu-law audio format. |
| `generateContentRequest.generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | Optional. The delivery mode for the audio output. 可选值： `DELIVERY_UNSPECIFIED`: Default value. This value is unused. `INLINE`: Audio data is returned inline in the response. `URI`: Audio data is returned as a URI. |
| `generateContentRequest.generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | Optional. Sample rate in Hz. |
| `generateContentRequest.generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | Optional. Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |
| `generateContentRequest.generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | Optional. Image output format configuration. |
| `generateContentRequest.generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | Optional. The MIME type of the image output. 可选值： `MIME_TYPE_UNSPECIFIED`: Default value. This value is unused. `IMAGE_JPEG`: JPEG image format. `IMAGE_PNG`: PNG image format. |
| `generateContentRequest.generationConfig.responseFormat.image.delivery` | `string enum` | 否 | Optional. The delivery mode for the image output. 可选值： `DELIVERY_UNSPECIFIED`: Default value. This value is unused. `INLINE`: Image data is returned inline in the response. `URI`: Image data is returned as a URI. |
| `generateContentRequest.generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | Optional. The aspect ratio for the image output. 可选值： `ASPECT_RATIO_UNSPECIFIED`: Default value. This value is unused. `ASPECT_RATIO_ONE_BY_ONE`: 1:1 aspect ratio. `ASPECT_RATIO_TWO_BY_THREE`: 2:3 aspect ratio. `ASPECT_RATIO_THREE_BY_TWO`: 3:2 aspect ratio. `ASPECT_RATIO_THREE_BY_FOUR`: 3:4 aspect ratio. `ASPECT_RATIO_FOUR_BY_THREE`: 4:3 aspect ratio. `ASPECT_RATIO_FOUR_BY_FIVE`: 4:5 aspect ratio. `ASPECT_RATIO_FIVE_BY_FOUR`: 5:4 aspect ratio. `ASPECT_RATIO_NINE_BY_SIXTEEN`: 9:16 aspect ratio. `ASPECT_RATIO_SIXTEEN_BY_NINE`: 16:9 aspect ratio. `ASPECT_RATIO_TWENTY_ONE_BY_NINE`: 21:9 aspect ratio. `ASPECT_RATIO_ONE_BY_EIGHT`: 1:8 aspect ratio. `ASPECT_RATIO_EIGHT_BY_ONE`: 8:1 aspect ratio. `ASPECT_RATIO_ONE_BY_FOUR`: 1:4 aspect ratio. `ASPECT_RATIO_FOUR_BY_ONE`: 4:1 aspect ratio. |
| `generateContentRequest.generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | Optional. The size of the image output. 可选值： `IMAGE_SIZE_UNSPECIFIED`: Default value. This value is unused. `IMAGE_SIZE_FIVE_TWELVE`: 512px image size. `IMAGE_SIZE_ONE_K`: 1K image size. `IMAGE_SIZE_TWO_K`: 2K image size. `IMAGE_SIZE_FOUR_K`: 4K image size. |
| `generateContentRequest.generationConfig.translationConfig` | `TranslationConfig` | 否 | Optional. Config for real-time speech-to-speech translation. Supported only by the Live API (`BidiGenerateContent` / `BidiGenerateContentConstrained` over WebSockets) with Live Translate models such as `gemini-4-live-translate`. Not supported by unary `generateContent`, `streamGenerateContent`, or the Batch API. |
| `generateContentRequest.generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | The target language for translation. Supported values are BCP-47 language codes (e.g. "en", "es", "fr"). |
| `generateContentRequest.generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | Optional. If true, the model will generate audio when the target language is spoken, essentially it will parrot the input. If false, we will not produce audio for the target language. |
| `generateContentRequest.generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | Optional. Config for audio transcription (speech recognition). |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms (product names, proper nouns, jargon). |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | Optional. Configures word-level timestamp generation. |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | Optional. Configures speaker diarization. |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | Optional. The source text to be edited or rewritten via voice instructions. When provided in `SMART` mode, the model evaluates the audio input against this text and emits the complete replacement text in the candidate response rather than appending to it. |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | Optional. Configures transcription mode. Supported values: `VERBATIM`, `SMART`. If unspecified, defaults to `VERBATIM` transcription. In `SMART` mode, the model performs disfluency removal (eliminating filler words, repetitions, and false starts), light grammatical cleanup, automatic formatting (paragraphs, bullet points, numbered lists), and minor user edits (inline self-corrections). Timestamps and diarization are incompatible with mode `SMART`. 可选值： `MODE_UNSPECIFIED`: Unspecified transcription mode. `VERBATIM`: Verbatim transcription mode. `SMART`: Smart transcription mode. |
| `generateContentRequest.cachedContent` | `string` | 否 | Optional. The name of the content [cached](/docs/caching) to use as context to serve the prediction. Format: `cachedContents/{cachedContent}` |
| `generateContentRequest.serviceTier` | `ServiceTier` | 否 | Optional. The service tier of the request. 可选值： `unspecified`: Default service tier, which is standard. `standard`: Standard service tier. `flex`: Flex service tier. `priority`: Priority service tier. |
| `generateContentRequest.store` | `boolean` | 否 | Optional. Configures the logging behavior for a given request. If set, it takes precedence over the project-level logging config. |
| `generateContentRequest.continuationToken` | `string` | 否 | Optional. An opaque continuation token used to resume generation from a previous `GenerateContent` or `StreamGenerateContent` response that stopped with `finish_reason` set to `CONTINUATION`. Note that `contents` is mandatory and must identically replicate the prompt and conversation history from the initial request when continuation token is provided in a request. |
| `generateContentRequest.labels` | `object` | 否 | Optional. Labels with user-defined metadata for the request. Optional. Labels must follow standard unified Cloud label requirements: - Label keys must start with a letter. - Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. - International characters are allowed. Usage: - Safety identifiers from aggregators: Use the key `safety_identifier` (e.g. `{"safety_identifier": "user_session_123"}`) |
| `generateContentRequest.cacheControl` | `RequestCacheControl` | 否 | Optional. Request-level prefix caching controls. When omitted, the project or platform default applies. Cannot be combined with `cached_content` unless `mode` is `OFF` (returns `INVALID_ARGUMENT`). |
| `generateContentRequest.cacheControl.mode` | `string enum` | 是 | Request-level prefix caching mode. Omitting `cache_control` applies the project or platform default. 可选值： `MODE_UNSPECIFIED`: Unspecified caching mode. Set `mode` explicitly when `cache_control` is provided on the request. `OFF`: Disables all cache writes for this request while still allowing cached-read lookups. |


**Example request** 


:::tabs

@tab Text

:::tabs

@tab REST

```sh
curl https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:countTokens?key=$GEMINI_API_KEY \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [{
        "parts":[{
          "text": "The quick brown fox jumps over the lazy dog."
          }],
        }],
      }'
```

@tab Python

```python
from google import genai

client = genai.Client()
prompt = "The quick brown fox jumps over the lazy dog."

# Count tokens using the new client method.
total_tokens = client.models.count_tokens(
    model="gemini-3.8-flash", contents=prompt
)
print("total_tokens: ", total_tokens)
# ( e.g., total_tokens: 10 )

response = client.models.generate_content(
    model="gemini-3.8-flash", contents=prompt
)

# The usage_metadata provides detailed token counts.
print(response.usage_metadata)
# ( e.g., prompt_token_count: 11, candidates_token_count: 73, total_token_count: 84 )
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const prompt = 'The quick brown fox jumps over the lazy dog.';
const countTokensResponse = await ai.models.countTokens({
  model: 'gemini-3.8-flash',
  contents: prompt,
});
console.log(countTokensResponse.totalTokens);

const generateResponse = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: prompt,
});
console.log(generateResponse.usageMetadata);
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
prompt := "The quick brown fox jumps over the lazy dog."

// Convert prompt to a slice of *genai.Content using the helper.
contents := []*genai.Content{
    genai.NewContentFromText(prompt, genai.RoleUser),
}
countResp, err := client.Models.CountTokens(ctx, "gemini-3.8-flash", contents, nil)
if err != nil {
    return err
}
fmt.Println("total_tokens:", countResp.TotalTokens)

response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", contents, nil)
if err != nil {
    log.Fatal(err)
}
usageMetadata, err := json.MarshalIndent(response.UsageMetadata, "", "  ")
if err != nil {
    log.Fatal(err)
}
fmt.Println(string(usageMetadata))
```

:::

@tab Chat

:::tabs

@tab REST

```sh
curl https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:countTokens?key=$GEMINI_API_KEY \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [
        {"role": "user",
        "parts": [{"text": "Hi, my name is Bob."}],
        },
        {"role": "model",
         "parts":[{"text": "Hi Bob"}],
        },
      ],
      }'
```

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()

chat = client.chats.create(
    model="gemini-3.8-flash",
    history=[
        types.Content(
            role="user", parts=[types.Part(text="Hi my name is Bob")]
        ),
        types.Content(role="model", parts=[types.Part(text="Hi Bob!")]),
    ],
)
# Count tokens for the chat history.
print(
    client.models.count_tokens(
        model="gemini-3.8-flash", contents=chat.get_history()
    )
)
# ( e.g., total_tokens: 10 )

response = chat.send_message(
    message=(
        "In one sentence, explain how a computer works to a young child."
    )
)
print(response.usage_metadata)
# ( e.g., prompt_token_count: 25, candidates_token_count: 21, total_token_count: 46 )

# You can count tokens for the combined history and a new message.
extra = types.UserContent(
    parts=[
        types.Part(
            text="What is the meaning of life?",
        )
    ]
)
history = chat.get_history()
history.append(extra)
print(
    client.models.count_tokens(model="gemini-3.8-flash", contents=history)
)
# ( e.g., total_tokens: 56 )
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
// Initial chat history.
const history = [
  {role: 'user', parts: [{text: 'Hi my name is Bob'}]},
  {role: 'model', parts: [{text: 'Hi Bob!'}]},
];
const chat = ai.chats.create({
  model: 'gemini-3.8-flash',
  history: history,
});

// Count tokens for the current chat history.
const countTokensResponse = await ai.models.countTokens({
  model: 'gemini-3.8-flash',
  contents: chat.getHistory(),
});
console.log(countTokensResponse.totalTokens);

const chatResponse = await chat.sendMessage({
  message: 'In one sentence, explain how a computer works to a young child.',
});
console.log(chatResponse.usageMetadata);

// Add an extra user message to the history.
const extraMessage = {
  role: 'user',
  parts: [{text: 'What is the meaning of life?'}],
};
const combinedHistory = chat.getHistory();
combinedHistory.push(extraMessage);
const combinedCountTokensResponse = await ai.models.countTokens({
  model: 'gemini-3.8-flash',
  contents: combinedHistory,
});
console.log(
    'Combined history token count:',
    combinedCountTokensResponse.totalTokens,
);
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

// Initialize chat with some history.
history := []*genai.Content{
    {Role: genai.RoleUser, Parts: []*genai.Part{{Text: "Hi my name is Bob"}}},
    {Role: genai.RoleModel, Parts: []*genai.Part{{Text: "Hi Bob!"}}},
}
chat, err := client.Chats.Create(ctx, "gemini-3.8-flash", nil, history)
if err != nil {
    log.Fatal(err)
}

firstTokenResp, err := client.Models.CountTokens(ctx, "gemini-3.8-flash", chat.History(false), nil)
if err != nil {
    log.Fatal(err)
}
fmt.Println(firstTokenResp.TotalTokens)

resp, err := chat.SendMessage(ctx, genai.Part{
    Text: "In one sentence, explain how a computer works to a young child."},
)
if err != nil {
    log.Fatal(err)
}
fmt.Printf("%#v\n", resp.UsageMetadata)

// Append an extra user message and recount.
extra := genai.NewContentFromText("What is the meaning of life?", genai.RoleUser)
hist := chat.History(false)
hist = append(hist, extra)

secondTokenResp, err := client.Models.CountTokens(ctx, "gemini-3.8-flash", hist, nil)
if err != nil {
    log.Fatal(err)
}
fmt.Println(secondTokenResp.TotalTokens)
```

:::

@tab Inline Media

:::tabs

@tab REST

```sh
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:countTokens?key=$GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [{
        "parts":[
            {"text": "Tell me about this instrument"},
            {
              "inline_data": {
                "mime_type":"image/jpeg",
                "data": "'$(base64 $B64FLAGS $IMG_PATH)'"
              }
            }
        ]
        }]
       }' 2> /dev/null
```

@tab Python

```python
from google import genai
import PIL.Image

client = genai.Client()
prompt = "Tell me about this image"
your_image_file = PIL.Image.open(media / "organ.jpg")

# Count tokens for combined text and inline image.
print(
    client.models.count_tokens(
        model="gemini-3.8-flash", contents=[prompt, your_image_file]
    )
)
# ( e.g., total_tokens: 263 )

response = client.models.generate_content(
    model="gemini-3.8-flash", contents=[prompt, your_image_file]
)
print(response.usage_metadata)
# ( e.g., prompt_token_count: 264, candidates_token_count: 80, total_token_count: 345 )
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const prompt = 'Tell me about this image';
const imageBuffer = fs.readFileSync(path.join(media, 'organ.jpg'));

// Convert buffer to base64 string.
const imageBase64 = imageBuffer.toString('base64');

// Build contents using createUserContent and createPartFromBase64.
const contents = createUserContent([
  prompt,
  createPartFromBase64(imageBase64, 'image/jpeg'),
]);

const countTokensResponse = await ai.models.countTokens({
  model: 'gemini-3.8-flash',
  contents: contents,
});
console.log(countTokensResponse.totalTokens);

const generateResponse = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: contents,
});
console.log(generateResponse.usageMetadata);
```

:::

@tab Video

:::tabs

@tab REST

```sh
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

state=$(jq ".file.state" file_info.json)

name=$(jq ".file.name" file_info.json)

while [[ "($state)" = *"PROCESSING"* ]];
do
  echo "Processing video..."
  sleep 5
  # Get the file of interest to check state
  curl https://generativelanguage.googleapis.com/v1beta/files/$name > file_info.json
  state=$(jq ".file.state" file_info.json)
done

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:countTokens?key=$GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -X POST \
    -d '{
      "contents": [{
        "parts":[
          {"text": "Describe this video clip"},
          {"file_data":{"mime_type": "video/mp4", "file_uri": '$file_uri'}}]
        }]
       }'
```

@tab Python

```python
from google import genai
import time

client = genai.Client()
prompt = "Tell me about this video"
your_file = client.files.upload(file=media / "Big_Buck_Bunny.mp4")

# Poll until the video file is completely processed (state becomes ACTIVE).
while not your_file.state or your_file.state.name != "ACTIVE":
  print("Processing video...")
  print("File state:", your_file.state)
  time.sleep(5)
  your_file = client.files.get(name=your_file.name)

print(
    client.models.count_tokens(
        model="gemini-3.8-flash", contents=[prompt, your_file]
    )
)
# ( e.g., total_tokens: 300 )

response = client.models.generate_content(
    model="gemini-3.8-flash", contents=[prompt, your_file]
)
print(response.usage_metadata)
# ( e.g., prompt_token_count: 301, candidates_token_count: 60, total_token_count: 361 )
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const prompt = 'Tell me about this video';
let videoFile = await ai.files.upload({
  file: path.join(media, 'Big_Buck_Bunny.mp4'),
  config: {mimeType: 'video/mp4'},
});

// Poll until the video file is completely processed (state becomes ACTIVE).
while (!videoFile.state || videoFile.state.toString() !== 'ACTIVE') {
  console.log('Processing video...');
  console.log('File state: ', videoFile.state);
  await sleep(5000);
  videoFile = await ai.files.get({name: videoFile.name});
}

const countTokensResponse = await ai.models.countTokens({
  model: 'gemini-3.8-flash',
  contents: createUserContent([
    prompt,
    createPartFromUri(videoFile.uri, videoFile.mimeType),
  ]),
});
console.log(countTokensResponse.totalTokens);

const generateResponse = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: createUserContent([
    prompt,
    createPartFromUri(videoFile.uri, videoFile.mimeType),
  ]),
});
console.log(generateResponse.usageMetadata);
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
    genai.NewPartFromText("Tell me about this video"),
    genai.NewPartFromURI(file.URI, file.MIMEType),
}
contents := []*genai.Content{
    genai.NewContentFromParts(parts, genai.RoleUser),
}

tokenResp, err := client.Models.CountTokens(ctx, "gemini-3.8-flash", contents, nil)
if err != nil {
    log.Fatal(err)
}
fmt.Println("Multimodal video/audio token count:", tokenResp.TotalTokens)
response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", contents, nil)
if err != nil {
    log.Fatal(err)
}
usageMetadata, err := json.MarshalIndent(response.UsageMetadata, "", "  ")
if err != nil {
    log.Fatal(err)
}
fmt.Println(string(usageMetadata))
```

:::

@tab Pdf

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()
sample_pdf = client.files.upload(file=media / "test.pdf")
token_count = client.models.count_tokens(
    model="gemini-3.8-flash",
    contents=["Give me a summary of this document.", sample_pdf],
)
print(f"{token_count=}")

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=["Give me a summary of this document.", sample_pdf],
)
print(response.usage_metadata)
```

:::

@tab Cache

:::tabs

@tab Python

```python
from google import genai
from google.genai import types
import time

client = genai.Client(http_options={"api_version": "v1beta"})
your_file = client.files.upload(file=media / "a11.txt")

cache = client.caches.create(
    model="gemini-3.8-flash",
    config={
        "contents": ["Here the Apollo 11 transcript:", your_file],
        "system_instruction": None,
        "tools": None,
    },
)

# Create a prompt.
prompt = "Please give a short summary of this file."

# Count tokens for the prompt (the cached content is not passed here).
print(client.models.count_tokens(model="gemini-3.8-flash", contents=prompt))
# ( e.g., total_tokens: 9 )

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        cached_content=cache.name,
    ),
)
print(response.usage_metadata)
# ( e.g., prompt_token_count: ..., cached_content_token_count: ..., candidates_token_count: ... )
client.caches.delete(name=cache.name)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  apiVersion: 'v1beta',
});
const textFile = await ai.files.upload({
  file: path.join(media, 'a11.txt'),
  config: {mimeType: 'text/plain'},
});

const cache = await ai.caches.create({
  model: 'gemini-3.8-flash',
  config: {
    contents: createUserContent([
      'Here the Apollo 11 transcript:',
      createPartFromUri(textFile.uri, textFile.mimeType),
    ]),
    system_instruction: null,
    tools: null,
  },
});

const prompt = 'Please give a short summary of this file.';
const countTokensResponse = await ai.models.countTokens({
  model: 'gemini-3.8-flash',
  contents: prompt,
});
console.log(countTokensResponse.totalTokens);

const generateResponse = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: prompt,
  config: {cachedContent: cache.name},
});
console.log(generateResponse.usageMetadata);

await ai.caches.delete({name: cache.name});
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

file, err := client.Files.UploadFromPath(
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
    genai.NewPartFromText("Here the Apollo 11 transcript:"),
    genai.NewPartFromURI(file.URI, file.MIMEType),
}
contents := []*genai.Content{
    genai.NewContentFromParts(parts, genai.RoleUser),
}

// Create cached content using a simple slice with text and a file.
cache, err := client.Caches.Create(ctx, "gemini-3.8-flash", &genai.CreateCachedContentConfig{
    Contents: contents,
})
if err != nil {
    log.Fatal(err)
}

prompt := "Please give a short summary of this file."
countResp, err := client.Models.CountTokens(ctx, "gemini-3.8-flash", []*genai.Content{
    genai.NewContentFromText(prompt, genai.RoleUser),
}, nil)
if err != nil {
    log.Fatal(err)
}
fmt.Printf("%d", countResp.TotalTokens)
response, err := client.Models.GenerateContent(ctx, "gemini-3.8-flash", []*genai.Content{
    genai.NewContentFromText(prompt, genai.RoleUser),
}, &genai.GenerateContentConfig{
    CachedContent: cache.Name,
})
if err != nil {
    log.Fatal(err)
}

usageMetadata, err := json.MarshalIndent(response.UsageMetadata, "", "  ")
if err != nil {
    log.Fatal(err)
}
// Returns `nil` for some reason
fmt.Println(string(usageMetadata))
_, err = client.Caches.Delete(ctx, cache.Name, &genai.DeleteCachedContentConfig{})
```

:::

@tab System Instruction

:::tabs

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

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `totalTokens` | `integer` | 否 | The number of tokens that the `Model` tokenizes the `prompt` into. Always non-negative. |
| `cachedContentTokenCount` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content). |
| `promptTokensDetails` | `ModalityTokenCount array` | 否 | Output only. List of modalities that were processed in the request input. |
| `promptTokensDetails.modality` | `GenerativeLanguageModality` | 否 | The modality associated with this token count. 可选值： `MODALITY_UNSPECIFIED`: Unspecified modality. `TEXT`: Plain text. `IMAGE`: Image. `VIDEO`: Video. `AUDIO`: Audio. `DOCUMENT`: Document, e.g. PDF. |
| `promptTokensDetails.tokenCount` | `integer` | 否 | Number of tokens. |
| `cacheTokensDetails` | `ModalityTokenCount array` | 否 | Output only. List of modalities that were processed in the cached content. |
| `cacheTokensDetails.modality` | `GenerativeLanguageModality` | 否 | The modality associated with this token count. 可选值： `MODALITY_UNSPECIFIED`: Unspecified modality. `TEXT`: Plain text. `IMAGE`: Image. `VIDEO`: Video. `AUDIO`: Audio. `DOCUMENT`: Document, e.g. PDF. |
| `cacheTokensDetails.tokenCount` | `integer` | 否 | Number of tokens. |
