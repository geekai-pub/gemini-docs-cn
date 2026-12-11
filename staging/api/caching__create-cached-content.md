---
title: 创建缓存内容
description: 
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/cachedContents`

Creates CachedContent resource.


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | Immutable. The name of the `Model` to use for cached content Format: `models/{model}` |
| `expiration` | `Union type` | 否 | Specifies when this resource will expire. Union field `expiration` can be only one of the following: |
| `expiration.expireTime` | `string` | 否 | Timestamp in UTC of when this resource is considered expired. This is *always* provided on output, regardless of what was sent on input. |
| `expiration.ttl` | `string` | 否 | Input only. New TTL for this resource, input only. |
| `displayName` | `string` | 否 | Optional. Immutable. The user-generated meaningful display name of the cached content. Maximum 128 Unicode characters. |
| `systemInstruction` | `Content` | 否 | Optional. Input only. Immutable. Developer set system instruction. Currently text only. |
| `systemInstruction.parts` | `Part array` | 否 | Ordered `Parts` that constitute a single message. Parts may have different MIME types. |
| `systemInstruction.parts.data` | `Union type` | 否 | Union field `data` can be only one of the following: |
| `systemInstruction.parts.data.text` | `string` | 否 | Inline text. |
| `systemInstruction.parts.data.inlineData` | `Blob` | 否 | Inline media bytes. |
| `systemInstruction.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `systemInstruction.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `systemInstruction.parts.data.inlineData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `systemInstruction.parts.data.functionCall` | `FunctionCall` | 否 | A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values. |
| `systemInstruction.parts.data.functionCall.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `systemInstruction.parts.data.functionCall.id` | `string` | 否 | Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `systemInstruction.parts.data.functionCall.args` | `object` | 否 | Optional. The function parameters and values in JSON object format. |
| `systemInstruction.parts.data.functionResponse` | `FunctionResponse` | 否 | The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model. |
| `systemInstruction.parts.data.functionResponse.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `systemInstruction.parts.data.functionResponse.response` | `object` | 是 | The function response in JSON object format. Callers can use any keys of their choice that fit the function's syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal). |
| `systemInstruction.parts.data.functionResponse.id` | `string` | 否 | Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `systemInstruction.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `systemInstruction.parts.data.functionResponse.parts.data` | `Union type` | 否 | The data of the function response part. Union field `data` can be only one of the following: |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | Inline media bytes. |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | URI based data. |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `systemInstruction.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `systemInstruction.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `systemInstruction.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `systemInstruction.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `systemInstruction.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `systemInstruction.parts.data.functionResponse.willContinue` | `boolean` | 否 | Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. |
| `systemInstruction.parts.data.functionResponse.scheduling` | `string enum` | 否 | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output. |
| `systemInstruction.parts.data.fileData` | `FileData` | 否 | URI based data. |
| `systemInstruction.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `systemInstruction.parts.data.fileData.mimeType` | `string` | 否 | Optional. The IANA standard MIME type of the source data. |
| `systemInstruction.parts.data.fileData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `systemInstruction.parts.data.executableCode` | `ExecutableCode` | 否 | Code generated by the model that is meant to be executed. |
| `systemInstruction.parts.data.executableCode.language` | `string enum` | 是 | Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language. |
| `systemInstruction.parts.data.executableCode.code` | `string` | 是 | The code to be executed. |
| `systemInstruction.parts.data.executableCode.id` | `string` | 否 | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `systemInstruction.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | Result of executing the `ExecutableCode`. |
| `systemInstruction.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present. |
| `systemInstruction.parts.data.codeExecutionResult.id` | `string` | 否 | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `systemInstruction.parts.data.codeExecutionResult.output` | `string` | 否 | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |
| `systemInstruction.parts.data.toolCall` | `ToolCall` | 否 | Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `systemInstruction.parts.data.toolCall.toolType` | `ToolType` | 是 | The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `systemInstruction.parts.data.toolCall.id` | `string` | 否 | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `systemInstruction.parts.data.toolCall.toolName` | `string` | 否 | Optional. The name of the tool that was called. |
| `systemInstruction.parts.data.toolCall.args` | `object` | 否 | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `systemInstruction.parts.data.toolResponse` | `ToolResponse` | 否 | The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `systemInstruction.parts.data.toolResponse.toolType` | `ToolType` | 是 | The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `systemInstruction.parts.data.toolResponse.id` | `string` | 否 | Optional. The identifier of the tool call this response is for. |
| `systemInstruction.parts.data.toolResponse.response` | `object` | 否 | Optional. The tool response. |
| `systemInstruction.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `systemInstruction.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `systemInstruction.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `systemInstruction.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `systemInstruction.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `systemInstruction.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `systemInstruction.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `systemInstruction.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `systemInstruction.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `systemInstruction.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `systemInstruction.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `systemInstruction.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `systemInstruction.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `systemInstruction.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `systemInstruction.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `systemInstruction.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `systemInstruction.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `systemInstruction.parts.thought` | `boolean` | 否 | Optional. Indicates if the part is thought from the model. |
| `systemInstruction.parts.thoughtSignature` | `string` | 否 | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `systemInstruction.parts.partMetadata` | `object` | 否 | Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams. |
| `systemInstruction.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `systemInstruction.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `systemInstruction.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `systemInstruction.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `systemInstruction.parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `systemInstruction.parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `systemInstruction.parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `systemInstruction.parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `systemInstruction.parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `systemInstruction.parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `systemInstruction.parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `systemInstruction.parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `systemInstruction.parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `systemInstruction.parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `systemInstruction.role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |
| `contents` | `Content array` | 否 | Optional. Input only. Immutable. The content to cache. |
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
| `contents.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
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
| `contents.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `contents.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `contents.parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `contents.parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `contents.parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `contents.parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `contents.parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `contents.parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `contents.parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `contents.parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `contents.parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `contents.parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `contents.role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |
| `tools` | `Tool array` | 否 | Optional. Input only. Immutable. A list of `Tools` the model may use to generate the next response |
| `tools.functionDeclarations` | `FunctionDeclaration array` | 否 | Optional. A list of `FunctionDeclarations` available to the model that can be used for function calling. The model or system does not execute the function. Instead the defined function may be returned as a FunctionCall with arguments to the client side for execution. The model may decide to call a subset of these functions by populating FunctionCall in the response. The next conversation turn may contain a FunctionResponse with the Content.role "function" generation context for the next model turn. |
| `tools.functionDeclarations.name` | `string` | 是 | The name of the function. Must be a-z, A-Z, 0-9, or contain underscores, colons, dots, and dashes, with a maximum length of 128. |
| `tools.functionDeclarations.description` | `string` | 是 | A brief description of the function. |
| `tools.functionDeclarations.parameters` | `Schema` | 否 | Optional. Describes the parameters to this function. Reflects the Open API 3.03 Parameter Object string Key: the name of the parameter. Parameter names are case sensitive. Schema Value: the Schema defining the type used for the parameter. |
| `tools.functionDeclarations.parameters.type` | `Type` | 是 | Data type. 可选值： `TYPE_UNSPECIFIED`: Not specified, should not be used. `STRING`: String type. `NUMBER`: Number type. `INTEGER`: Integer type. `BOOLEAN`: Boolean type. `ARRAY`: Array type. `OBJECT`: Object type. `NULL`: Null type. |
| `tools.functionDeclarations.parameters.format` | `string` | 否 | Optional. The format of the data. Any value is allowed, but most do not trigger any special functionality. |
| `tools.functionDeclarations.parameters.title` | `string` | 否 | Optional. The title of the schema. |
| `tools.functionDeclarations.parameters.description` | `string` | 否 | Optional. A brief description of the parameter. This could contain examples of use. Parameter description may be formatted as Markdown. |
| `tools.functionDeclarations.parameters.nullable` | `boolean` | 否 | Optional. Indicates if the value may be null. |
| `tools.functionDeclarations.parameters.enum` | `string array` | 否 | Optional. Possible values of the element of Type.STRING with enum format. For example we can define an Enum Direction as : {type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `tools.functionDeclarations.parameters.items` | `Schema` | 否 | Optional. Schema of the elements of Type.ARRAY. |
| `tools.functionDeclarations.parameters.maxItems` | `string` | 否 | Optional. Maximum number of the elements for Type.ARRAY. |
| `tools.functionDeclarations.parameters.minItems` | `string` | 否 | Optional. Minimum number of the elements for Type.ARRAY. |
| `tools.functionDeclarations.parameters.properties` | `object` | 否 | Optional. Properties of Type.OBJECT. |
| `tools.functionDeclarations.parameters.required` | `string array` | 否 | Optional. Required properties of Type.OBJECT. |
| `tools.functionDeclarations.parameters.minProperties` | `string` | 否 | Optional. Minimum number of the properties for Type.OBJECT. |
| `tools.functionDeclarations.parameters.maxProperties` | `string` | 否 | Optional. Maximum number of the properties for Type.OBJECT. |
| `tools.functionDeclarations.parameters.minimum` | `number` | 否 | Optional. SCHEMA FIELDS FOR TYPE INTEGER and NUMBER Minimum value of the Type.INTEGER and Type.NUMBER |
| `tools.functionDeclarations.parameters.maximum` | `number` | 否 | Optional. Maximum value of the Type.INTEGER and Type.NUMBER |
| `tools.functionDeclarations.parameters.minLength` | `string` | 否 | Optional. SCHEMA FIELDS FOR TYPE STRING Minimum length of the Type.STRING |
| `tools.functionDeclarations.parameters.maxLength` | `string` | 否 | Optional. Maximum length of the Type.STRING |
| `tools.functionDeclarations.parameters.pattern` | `string` | 否 | Optional. Pattern of the Type.STRING to restrict a string to a regular expression. |
| `tools.functionDeclarations.parameters.example` | `object` | 否 | Optional. Example of the object. Will only populated when the object is the root. |
| `tools.functionDeclarations.parameters.anyOf` | `Schema array` | 否 | Optional. The value should be validated against any (one or more) of the subschemas in the list. |
| `tools.functionDeclarations.parameters.propertyOrdering` | `string array` | 否 | Optional. The order of the properties. Not a standard field in open api spec. Used to determine the order of the properties in the response. |
| `tools.functionDeclarations.parameters.default` | `object` | 否 | Optional. Default value of the field. Per JSON Schema, this field is intended for documentation generators and doesn't affect validation. Thus it's included here and ignored so that developers who send schemas with a `default` field don't get unknown-field errors. |
| `tools.functionDeclarations.parametersJsonSchema` | `object` | 否 | Optional. Describes the parameters to the function in JSON Schema format. The schema must describe an object where the properties are the parameters to the function. For example: `{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` This field is mutually exclusive with `parameters`. |
| `tools.functionDeclarations.response` | `Schema` | 否 | Optional. Describes the output from this function in JSON Schema format. Reflects the Open API 3.03 Response Object. The Schema defines the type used for the response value of the function. |
| `tools.functionDeclarations.response.type` | `Type` | 是 | Data type. 可选值： `TYPE_UNSPECIFIED`: Not specified, should not be used. `STRING`: String type. `NUMBER`: Number type. `INTEGER`: Integer type. `BOOLEAN`: Boolean type. `ARRAY`: Array type. `OBJECT`: Object type. `NULL`: Null type. |
| `tools.functionDeclarations.response.format` | `string` | 否 | Optional. The format of the data. Any value is allowed, but most do not trigger any special functionality. |
| `tools.functionDeclarations.response.title` | `string` | 否 | Optional. The title of the schema. |
| `tools.functionDeclarations.response.description` | `string` | 否 | Optional. A brief description of the parameter. This could contain examples of use. Parameter description may be formatted as Markdown. |
| `tools.functionDeclarations.response.nullable` | `boolean` | 否 | Optional. Indicates if the value may be null. |
| `tools.functionDeclarations.response.enum` | `string array` | 否 | Optional. Possible values of the element of Type.STRING with enum format. For example we can define an Enum Direction as : {type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `tools.functionDeclarations.response.items` | `Schema` | 否 | Optional. Schema of the elements of Type.ARRAY. |
| `tools.functionDeclarations.response.maxItems` | `string` | 否 | Optional. Maximum number of the elements for Type.ARRAY. |
| `tools.functionDeclarations.response.minItems` | `string` | 否 | Optional. Minimum number of the elements for Type.ARRAY. |
| `tools.functionDeclarations.response.properties` | `object` | 否 | Optional. Properties of Type.OBJECT. |
| `tools.functionDeclarations.response.required` | `string array` | 否 | Optional. Required properties of Type.OBJECT. |
| `tools.functionDeclarations.response.minProperties` | `string` | 否 | Optional. Minimum number of the properties for Type.OBJECT. |
| `tools.functionDeclarations.response.maxProperties` | `string` | 否 | Optional. Maximum number of the properties for Type.OBJECT. |
| `tools.functionDeclarations.response.minimum` | `number` | 否 | Optional. SCHEMA FIELDS FOR TYPE INTEGER and NUMBER Minimum value of the Type.INTEGER and Type.NUMBER |
| `tools.functionDeclarations.response.maximum` | `number` | 否 | Optional. Maximum value of the Type.INTEGER and Type.NUMBER |
| `tools.functionDeclarations.response.minLength` | `string` | 否 | Optional. SCHEMA FIELDS FOR TYPE STRING Minimum length of the Type.STRING |
| `tools.functionDeclarations.response.maxLength` | `string` | 否 | Optional. Maximum length of the Type.STRING |
| `tools.functionDeclarations.response.pattern` | `string` | 否 | Optional. Pattern of the Type.STRING to restrict a string to a regular expression. |
| `tools.functionDeclarations.response.example` | `object` | 否 | Optional. Example of the object. Will only populated when the object is the root. |
| `tools.functionDeclarations.response.anyOf` | `Schema array` | 否 | Optional. The value should be validated against any (one or more) of the subschemas in the list. |
| `tools.functionDeclarations.response.propertyOrdering` | `string array` | 否 | Optional. The order of the properties. Not a standard field in open api spec. Used to determine the order of the properties in the response. |
| `tools.functionDeclarations.response.default` | `object` | 否 | Optional. Default value of the field. Per JSON Schema, this field is intended for documentation generators and doesn't affect validation. Thus it's included here and ignored so that developers who send schemas with a `default` field don't get unknown-field errors. |
| `tools.functionDeclarations.responseJsonSchema` | `object` | 否 | Optional. Describes the output from this function in JSON Schema format. The value specified by the schema is the response value of the function. This field is mutually exclusive with `response`. |
| `tools.functionDeclarations.behavior` | `string enum` | 否 | Optional. Specifies the function Behavior. Currently only supported by the BidiGenerateContent method. 可选值： `UNSPECIFIED`: This value is unused. `BLOCKING`: If set, the system will wait to receive the function response before continuing the conversation. `NON_BLOCKING`: If set, the system will not wait to receive the function response. Instead, it will attempt to handle function responses as they become available while maintaining the conversation between the user and the model. |
| `tools.googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | Optional. Retrieval tool that is powered by Google search. |
| `tools.googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | Specifies the dynamic retrieval configuration for the given source. |
| `tools.googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | The mode of the predictor to be used in dynamic retrieval. 可选值： `MODE_UNSPECIFIED`: Always trigger retrieval. `MODE_DYNAMIC`: Run retrieval only when system decides it is necessary. |
| `tools.googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | The threshold to be used in dynamic retrieval. If not set, a system default value is used. |
| `tools.codeExecution` | `CodeExecution` | 否 | Optional. Enables the model to execute code as part of generation. |
| `tools.googleSearch` | `GoogleSearch` | 否 | Optional. GoogleSearch tool type. Tool to support Google Search in Model. Powered by Google. |
| `tools.googleSearch.timeRangeFilter` | `Interval` | 否 | Optional. Filter search results to a specific time range. If customers set a start time, they must set an end time (and vice versa). |
| `tools.googleSearch.timeRangeFilter.startTime` | `string` | 否 | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `tools.googleSearch.timeRangeFilter.endTime` | `string` | 否 | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `tools.googleSearch.searchTypes` | `SearchTypes` | 否 | Optional. The set of search types to enable. If not set, web search is enabled by default. |
| `tools.googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | Optional. Enables web search. Only text results are returned. |
| `tools.googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | Optional. Enables image search. Image bytes are returned. |
| `tools.computerUse` | `ComputerUse` | 否 | Optional. Tool to support the model interacting directly with the computer. If enabled, it automatically populates computer-use specific Function Declarations. |
| `tools.computerUse.environment` | `string enum` | 是 | The environment being operated. 可选值： `ENVIRONMENT_UNSPECIFIED`: Defaults to browser. `ENVIRONMENT_BROWSER`: Operates in a web browser. `ENVIRONMENT_MOBILE`: Operates in a mobile environment. `ENVIRONMENT_DESKTOP`: Operates in a desktop environment. |
| `tools.computerUse.excludedPredefinedFunctions` | `string array` | 否 | Optional. By default, predefined functions are included in the final model call. Some of them can be explicitly excluded from being automatically included. This can serve two purposes: 1. Using a more restricted / different action space. 2. Improving the definitions / instructions of predefined functions. |
| `tools.computerUse.enablePromptInjectionDetection` | `boolean` | 否 | Optional. Whether enable the prompt injection detection check on computer-use request. |
| `tools.computerUse.disabledSafetyPolicies` | `string enum array` | 否 | Optional. Disabled safety policies for computer use. 可选值： `SAFETY_POLICY_UNSPECIFIED`: Unspecified safety policy. `FINANCIAL_TRANSACTIONS`: Safety policy for financial transactions. `SENSITIVE_DATA_MODIFICATION`: Safety policy for sensitive data modification. `COMMUNICATION_TOOL`: Safety policy for communication tools (e.g. Gmail, Chat, Meet). `ACCOUNT_CREATION`: Safety policy for account creation. `DATA_MODIFICATION`: Safety policy for data modification. `USER_CONSENT_MANAGEMENT`: Safety policy for user consent management. `LEGAL_TERMS_AND_AGREEMENTS`: Safety policy for legal terms and agreements. |
| `tools.urlContext` | `UrlContext` | 否 | Optional. Tool to support URL context retrieval. |
| `tools.fileSearch` | `FileSearch` | 否 | Optional. FileSearch tool type. Tool to retrieve knowledge from Semantic Retrieval corpora. |
| `tools.fileSearch.fileSearchStoreNames` | `string array` | 是 | The names of the file_search_stores to retrieve from. Example: `fileSearchStores/my-file-search-store-123` |
| `tools.fileSearch.topK` | `integer` | 否 | Optional. The number of semantic retrieval chunks to retrieve. |
| `tools.fileSearch.metadataFilter` | `string` | 否 | Optional. Metadata filter to apply to the semantic retrieval documents and chunks. |
| `tools.mcpServers` | `McpServer array` | 否 | Optional. MCP Servers to connect to. |
| `tools.mcpServers.transport` | `Union type` | 否 | The transport to use to connect to the MCPServer. Union field `transport` can be only one of the following: |
| `tools.mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | A transport that can stream HTTP requests and responses. |
| `tools.mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp" |
| `tools.mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | Optional: Fields for authentication headers, timeouts, etc., if needed. |
| `tools.mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | HTTP timeout for regular operations. |
| `tools.mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | Timeout for SSE read operations. |
| `tools.mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | Whether to close the client session when the transport closes. |
| `tools.mcpServers.name` | `string` | 否 | The name of the MCPServer. |
| `tools.googleMaps` | `GoogleMaps` | 否 | Optional. Tool that allows grounding the model's response with geospatial context related to the user's query. |
| `tools.googleMaps.enableWidget` | `boolean` | 否 | Optional. Whether to return a widget context token in the GroundingMetadata of the response. Developers can use the widget context token to render a Google Maps widget with geospatial context related to the places that the model references in the response. |
| `toolConfig` | `ToolConfig` | 否 | Optional. Input only. Immutable. Tool config. This config is shared for all tools. |
| `toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | Optional. Function calling config. |
| `toolConfig.functionCallingConfig.mode` | `string enum` | 否 | Optional. Specifies the mode in which function calling should execute. If unspecified, the default value will be set to AUTO. 可选值： `MODE_UNSPECIFIED`: Unspecified function calling mode. This value should not be used. `AUTO`: Default model behavior, model decides to predict either a function call or a natural language response. `ANY`: Model is constrained to always predicting a function call only. If "allowed_function_names" are set, the predicted function call will be limited to any one of "allowed_function_names", else the predicted function call will be any one of the provided "function_declarations". `NONE`: Model will not predict any function call. Model behavior is same as when not passing any function declarations. `VALIDATED`: Model decides to predict either a function call or a natural language response, but will validate function calls with constrained decoding. If "allowed_function_names" are set, the predicted function call will be limited to any one of "allowed_function_names", else the predicted function call will be any one of the provided "function_declarations". |
| `toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | Optional. A set of function names that, when provided, limits the functions the model will call. This should only be set when the Mode is ANY or VALIDATED. Function names should match [FunctionDeclaration.name]. When set, model will predict a function call from only allowed function names. |
| `toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | Optional. Retrieval config. |
| `toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | Optional. The location of the user. |
| `toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | The latitude in degrees. It must be in the range [-90.0, +90.0]. |
| `toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | The longitude in degrees. It must be in the range [-180.0, +180.0]. |
| `toolConfig.retrievalConfig.languageCode` | `string` | 否 | Optional. The language code of the user. Language code for content. Use language tags defined by [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt). |
| `toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | Optional. If true, the API response will include the server-side tool calls and responses within the `Content` message. This allows clients to observe the server's tool interactions. |


**Example request** 


:::tabs

@tab Basic

:::tabs

@tab REST

```sh
wget https://storage.googleapis.com/generativeai-downloads/data/a11.txt
echo '{
  "model": "models/gemini-3.8-flash",
  "contents":[
    {
      "parts":[
        {
          "inline_data": {
            "mime_type":"text/plain",
            "data": "'$(base64 $B64FLAGS a11.txt)'"
          }
        }
      ],
    "role": "user"
    }
  ],
  "systemInstruction": {
    "parts": [
      {
        "text": "You are an expert at analyzing transcripts."
      }
    ]
  },
  "ttl": "300s"
}' > request.json

curl -X POST "https://generativelanguage.googleapis.com/v1beta/cachedContents?key=$GEMINI_API_KEY" \
 -H 'Content-Type: application/json' \
 -d @request.json \
 > cache.json

CACHE_NAME=$(cat cache.json | grep '"name":' | cut -d '"' -f 4 | head -n 1)

curl -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=$GEMINI_API_KEY" \
-H 'Content-Type: application/json' \
-d '{
      "contents": [
        {
          "parts":[{
            "text": "Please summarize this transcript"
          }],
          "role": "user"
        },
      ],
      "cachedContent": "'$CACHE_NAME'"
    }'
```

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

@tab From Name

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
cache_name = cache.name  # Save the name for later

# Later retrieve the cache
cache = client.caches.get(name=cache_name)
response = client.models.generate_content(
    model=model_name,
    contents="Find a lighthearted moment from this transcript",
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
const cacheName = cache.name;  // Save the name for later

// Later retrieve the cache
const retrievedCache = await ai.caches.get({name: cacheName});
const response = await ai.models.generateContent({
  model: modelName,
  contents: 'Find a lighthearted moment from this transcript',
  config: {cachedContent: retrievedCache.name},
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
cacheName := cache.Name

// Later retrieve the cache.
cache, err = client.Caches.Get(ctx, cacheName, &genai.GetCachedContentConfig{})
if err != nil {
    log.Fatal(err)
}

response, err := client.Models.GenerateContent(
    ctx,
    modelName,
    genai.Text("Find a lighthearted moment from this transcript"),
    &genai.GenerateContentConfig{
        CachedContent: cache.Name,
    },
)
if err != nil {
    log.Fatal(err)
}
fmt.Println("Response from cache (create from name):")
printResponse(response)
```

:::

@tab From Chat

:::tabs

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model_name = "gemini-3.8-flash"
system_instruction = "You are an expert analyzing transcripts."

# Create a chat session with the given system instruction.
chat = client.chats.create(
    model=model_name,
    config=types.GenerateContentConfig(
        system_instruction=system_instruction
    ),
)
document = client.files.upload(file=media / "a11.txt")

response = chat.send_message(
    message=["Hi, could you summarize this transcript?", document]
)
print("\n\nmodel:  ", response.text)
response = chat.send_message(
    message=["Okay, could you tell me more about the trans-lunar injection"]
)
print("\n\nmodel:  ", response.text)

# To cache the conversation so far, pass the chat history as the list of contents.
cache = client.caches.create(
    model=model_name,
    config={
        "contents": chat.get_history(),
        "system_instruction": system_instruction,
    },
)
# Continue the conversation using the cached content.
chat = client.chats.create(
    model=model_name,
    config=types.GenerateContentConfig(cached_content=cache.name),
)
response = chat.send_message(
    message=(
        "I didn't understand that last part, could you explain it in"
        " simpler language?"
    )
)
print("\n\nmodel:  ", response.text)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  apiVersion: 'v1beta',
});
const modelName = 'gemini-3.8-flash';
const systemInstruction = 'You are an expert analyzing transcripts.';

// Create a chat session with the system instruction.
const chat = ai.chats.create({
  model: modelName,
  config: {systemInstruction: systemInstruction},
});
const filePath = path.join(media, 'a11.txt');
const document = await ai.files.upload({
  file: filePath,
  config: {mimeType: 'text/plain'},
});
console.log('Uploaded file name:', document.name);

let response = await chat.sendMessage({
  message: createUserContent([
    'Hi, could you summarize this transcript?',
    createPartFromUri(document.uri, document.mimeType),
  ]),
});
console.log('\n\nmodel:', response.text);

response = await chat.sendMessage({
  message: 'Okay, could you tell me more about the trans-lunar injection',
});
console.log('\n\nmodel:', response.text);

// To cache the conversation so far, pass the chat history as the list of
// contents.
const chatHistory = chat.getHistory();
const cache = await ai.caches.create({
  model: modelName,
  config: {
    contents: chatHistory,
    systemInstruction: systemInstruction,
  },
});

// Continue the conversation using the cached content.
const chatWithCache = ai.chats.create({
  model: modelName,
  config: {cachedContent: cache.name},
});
response = await chatWithCache.sendMessage({
  message:
      'I didn\'t understand that last part, could you explain it in simpler language?',
});
console.log('\n\nmodel:', response.text);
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
systemInstruction := "You are an expert analyzing transcripts."

// Create initial chat with a system instruction.
chat, err := client.Chats.Create(ctx, modelName, &genai.GenerateContentConfig{
    SystemInstruction: genai.NewContentFromText(systemInstruction, genai.RoleUser),
}, nil)
if err != nil {
    log.Fatal(err)
}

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

// Send first message with the transcript.
parts := make([]genai.Part, 2)
parts[0] = genai.Part{Text: "Hi, could you summarize this transcript?"}
parts[1] = genai.Part{
    FileData: &genai.FileData{
        FileURI:  document.URI,
        MIMEType: document.MIMEType,
    },
}

// Send chat message.
resp, err := chat.SendMessage(ctx, parts...)
if err != nil {
    log.Fatal(err)
}
fmt.Println("\n\nmodel: ", resp.Text())

resp, err = chat.SendMessage(
    ctx,
    genai.Part{
        Text: "Okay, could you tell me more about the trans-lunar injection",
    },
)
if err != nil {
    log.Fatal(err)
}
fmt.Println("\n\nmodel: ", resp.Text())

// To cache the conversation so far, pass the chat history as the list of contents.
cache, err := client.Caches.Create(ctx, modelName, &genai.CreateCachedContentConfig{
    Contents:          chat.History(false),
    SystemInstruction: genai.NewContentFromText(systemInstruction, genai.RoleUser),
})
if err != nil {
    log.Fatal(err)
}

// Continue the conversation using the cached history.
chat, err = client.Chats.Create(ctx, modelName, &genai.GenerateContentConfig{
    CachedContent: cache.Name,
}, nil)
if err != nil {
    log.Fatal(err)
}

resp, err = chat.SendMessage(
    ctx,
    genai.Part{
        Text: "I didn't understand that last part, could you explain it in simpler language?",
    },
)
if err != nil {
    log.Fatal(err)
}
fmt.Println("\n\nmodel: ", resp.Text())
```

:::

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | Immutable. The name of the `Model` to use for cached content Format: `models/{model}` |
| `expiration` | `Union type` | 否 | Specifies when this resource will expire. Union field `expiration` can be only one of the following: |
| `expiration.expireTime` | `string` | 否 | Timestamp in UTC of when this resource is considered expired. This is *always* provided on output, regardless of what was sent on input. |
| `name` | `string` | 否 | Output only. Identifier. The resource name referring to the cached content. Format: `cachedContents/{id}` |
| `displayName` | `string` | 否 | Optional. Immutable. The user-generated meaningful display name of the cached content. Maximum 128 Unicode characters. |
| `createTime` | `string` | 否 | Output only. Creation time of the cache entry. |
| `updateTime` | `string` | 否 | Output only. When the cache entry was last updated in UTC time. |
| `usageMetadata` | `CachedContentUsageMetadata` | 否 | Output only. Metadata on the usage of the cached content. |
| `usageMetadata.totalTokenCount` | `integer` | 否 | Total number of tokens that the cached content consumes. |
