---
title: 异步批量生成嵌入
description: 
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:asyncBatchEmbedContent`

Enqueues a batch of `EmbedContent` requests for batch processing.
We have a `BatchEmbedContents` handler in `GenerativeService`, but it was
synchronized. So we name this one to be `Async` to avoid confusion.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | The model ID, for example `gemini-2.5-flash`. Forms the resource name `models/{model}`. |


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `batch` | `EmbedContentBatch` | 是 | The batch to create. |
| `batch.model` | `string` | 是 | The name of the `Model` to use for generating the completion. Format: `models/{model}`. |
| `batch.displayName` | `string` | 是 | The user-defined name of this batch. |
| `batch.inputConfig` | `InputEmbedContentConfig` | 是 | Input configuration of the instances on which batch processing are performed. |
| `batch.inputConfig.source` | `Union type` | 是 | The source of the input. Union field `source` can be only one of the following: |
| `batch.inputConfig.source.fileName` | `string` | 否 | The name of the `File` containing the input requests. |
| `batch.inputConfig.source.requests` | `InlinedEmbedContentRequests` | 否 | The requests to be processed in the batch. |
| `batch.inputConfig.source.requests.requests` | `InlinedEmbedContentRequest array` | 是 | The requests to be processed in the batch. |
| `batch.inputConfig.source.requests.requests.request` | `EmbedContentRequest` | 是 | The request to be processed in the batch. |
| `batch.inputConfig.source.requests.requests.request.model` | `string` | 是 | The model's resource name. This serves as an ID for the Model to use. This name should match a model name returned by the `ListModels` method. Format: `models/{model}` |
| `batch.inputConfig.source.requests.requests.request.content` | `Content` | 是 | The content to embed. Only the `parts.text` fields will be counted. |
| `batch.inputConfig.source.requests.requests.request.content.parts` | `Part array` | 否 | Ordered `Parts` that constitute a single message. Parts may have different MIME types. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data` | `Union type` | 否 | Union field `data` can be only one of the following: |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.text` | `string` | 否 | Inline text. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.inlineData` | `Blob` | 否 | Inline media bytes. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.inlineData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionCall` | `FunctionCall` | 否 | A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionCall.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionCall.id` | `string` | 否 | Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionCall.args` | `object` | 否 | Optional. The function parameters and values in JSON object format. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse` | `FunctionResponse` | 否 | The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.response` | `object` | 是 | The function response in JSON object format. Callers can use any keys of their choice that fit the function's syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal). |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.id` | `string` | 否 | Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data` | `Union type` | 否 | The data of the function response part. Union field `data` can be only one of the following: |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | Inline media bytes. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | URI based data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.willContinue` | `boolean` | 否 | Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.scheduling` | `string enum` | 否 | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.fileData` | `FileData` | 否 | URI based data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.fileData.mimeType` | `string` | 否 | Optional. The IANA standard MIME type of the source data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.fileData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.executableCode` | `ExecutableCode` | 否 | Code generated by the model that is meant to be executed. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.executableCode.language` | `string enum` | 是 | Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.executableCode.code` | `string` | 是 | The code to be executed. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.executableCode.id` | `string` | 否 | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | Result of executing the `ExecutableCode`. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult.id` | `string` | 否 | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult.output` | `string` | 否 | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.toolCall` | `ToolCall` | 否 | Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.toolCall.toolType` | `ToolType` | 是 | The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.toolCall.id` | `string` | 否 | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.toolCall.toolName` | `string` | 否 | Optional. The name of the tool that was called. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.toolCall.args` | `object` | 否 | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.toolResponse` | `ToolResponse` | 否 | The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.toolResponse.toolType` | `ToolType` | 是 | The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.toolResponse.id` | `string` | 否 | Optional. The identifier of the tool call this response is for. |
| `batch.inputConfig.source.requests.requests.request.content.parts.data.toolResponse.response` | `object` | 否 | Optional. The tool response. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `batch.inputConfig.source.requests.requests.request.content.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `batch.inputConfig.source.requests.requests.request.content.parts.thought` | `boolean` | 否 | Optional. Indicates if the part is thought from the model. |
| `batch.inputConfig.source.requests.requests.request.content.parts.thoughtSignature` | `string` | 否 | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `batch.inputConfig.source.requests.requests.request.content.parts.partMetadata` | `object` | 否 | Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams. |
| `batch.inputConfig.source.requests.requests.request.content.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `batch.inputConfig.source.requests.requests.request.content.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `batch.inputConfig.source.requests.requests.request.content.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `batch.inputConfig.source.requests.requests.request.content.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `batch.inputConfig.source.requests.requests.request.content.parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `batch.inputConfig.source.requests.requests.request.content.parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `batch.inputConfig.source.requests.requests.request.content.parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `batch.inputConfig.source.requests.requests.request.content.parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `batch.inputConfig.source.requests.requests.request.content.parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `batch.inputConfig.source.requests.requests.request.content.parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `batch.inputConfig.source.requests.requests.request.content.parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `batch.inputConfig.source.requests.requests.request.content.parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `batch.inputConfig.source.requests.requests.request.content.parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `batch.inputConfig.source.requests.requests.request.content.parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `batch.inputConfig.source.requests.requests.request.content.role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |
| `batch.inputConfig.source.requests.requests.request.embedContentConfig` | `EmbedContentConfig` | 否 | Optional. Configuration for the EmbedContent request. |
| `batch.inputConfig.source.requests.requests.request.embedContentConfig.title` | `string` | 否 | Optional. The title for the text. |
| `batch.inputConfig.source.requests.requests.request.embedContentConfig.taskType` | `TaskType` | 否 | Optional. The task type of the embedding. 可选值： `TASK_TYPE_UNSPECIFIED`: Unset value, which will default to one of the other enum values. `RETRIEVAL_QUERY`: Specifies the given text is a query in a search/retrieval setting. `RETRIEVAL_DOCUMENT`: Specifies the given text is a document from the corpus being searched. `SEMANTIC_SIMILARITY`: Specifies the given text will be used for STS. `CLASSIFICATION`: Specifies that the given text will be classified. `CLUSTERING`: Specifies that the embeddings will be used for clustering. `QUESTION_ANSWERING`: Specifies that the given text will be used for question answering. `FACT_VERIFICATION`: Specifies that the given text will be used for fact verification. `CODE_RETRIEVAL_QUERY`: Specifies that the given text will be used for code retrieval. |
| `batch.inputConfig.source.requests.requests.request.embedContentConfig.autoTruncate` | `boolean` | 否 | Optional. Whether to silently truncate the input content if it's longer than the maximum sequence length. |
| `batch.inputConfig.source.requests.requests.request.embedContentConfig.outputDimensionality` | `integer` | 否 | Optional. Reduced dimension for the output embedding. If set, excessive values in the output embedding are truncated from the end. |
| `batch.inputConfig.source.requests.requests.request.embedContentConfig.documentOcr` | `boolean` | 否 | Optional. Whether to enable OCR for document content. |
| `batch.inputConfig.source.requests.requests.request.embedContentConfig.audioTrackExtraction` | `boolean` | 否 | Optional. Whether to extract audio from video content. |
| `batch.inputConfig.source.requests.requests.metadata` | `object` | 否 | Optional. The metadata to be associated with the request. |
| `batch.name` | `string` | 否 | Output only. Identifier. Resource name of the batch. Format: `batches/{batch_id}`. |
| `batch.output` | `EmbedContentBatchOutput` | 否 | Output only. The output of the batch request. |
| `batch.output.output` | `Union type` | 否 | The output of the batch request. Union field `output` can be only one of the following: |
| `batch.output.output.responsesFile` | `string` | 否 | Output only. The file ID of the file containing the responses. The file will be a JSONL file with a single response per line. The responses will be `EmbedContentResponse` messages formatted as JSON. The responses will be written in the same order as the input requests. |
| `batch.output.output.inlinedResponses` | `InlinedEmbedContentResponses` | 否 | Output only. The responses to the requests in the batch. Returned when the batch was built using inlined requests. The responses will be in the same order as the input requests. |
| `batch.output.output.inlinedResponses.inlinedResponses` | `InlinedEmbedContentResponse array` | 否 | Output only. The responses to the requests in the batch. |
| `batch.output.output.inlinedResponses.inlinedResponses.output` | `Union type` | 否 | The output of the request. Union field `output` can be only one of the following: |
| `batch.output.output.inlinedResponses.inlinedResponses.output.error` | `Status` | 否 | Output only. The error encountered while processing the request. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.error.code` | `integer` | 否 | The status code, which should be an enum value of google.rpc.Code. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.error.message` | `string` | 否 | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.error.details` | `object array` | 否 | A list of messages that carry the error details. There is a common set of message types for APIs to use. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.response` | `EmbedContentResponse` | 否 | Output only. The response to the request. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.response.embedding` | `ContentEmbedding` | 否 | Output only. The embedding generated from the input content. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.response.embedding.values` | `number array` | 否 | The embedding values. This is for 3P users only and will not be populated for 1P calls. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.response.embedding.shape` | `integer array` | 否 | This field stores the soft tokens tensor frame shape (e.g. [1, 1, 256, 2048]). |
| `batch.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata` | `EmbeddingUsageMetadata` | 否 | Output only. The usage metadata for the request. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenCount` | `integer` | 否 | Output only. Number of tokens in the prompt. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenDetails` | `ModalityTokenCount array` | 否 | Output only. List of modalities that were processed in the request input. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenDetails.modality` | `GenerativeLanguageModality` | 否 | The modality associated with this token count. 可选值： `MODALITY_UNSPECIFIED`: Unspecified modality. `TEXT`: Plain text. `IMAGE`: Image. `VIDEO`: Video. `AUDIO`: Audio. `DOCUMENT`: Document, e.g. PDF. |
| `batch.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenDetails.tokenCount` | `integer` | 否 | Number of tokens. |
| `batch.output.output.inlinedResponses.inlinedResponses.metadata` | `object` | 否 | Output only. The metadata associated with the request. |
| `batch.createTime` | `string` | 否 | Output only. The time at which the batch was created. |
| `batch.endTime` | `string` | 否 | Output only. The time at which the batch processing completed. |
| `batch.updateTime` | `string` | 否 | Output only. The time at which the batch was last updated. |
| `batch.batchStats` | `EmbedContentBatchStats` | 否 | Output only. Stats about the batch. |
| `batch.batchStats.requestCount` | `string` | 否 | Output only. The number of requests in the batch. |
| `batch.batchStats.successfulRequestCount` | `string` | 否 | Output only. The number of requests that were successfully processed. |
| `batch.batchStats.failedRequestCount` | `string` | 否 | Output only. The number of requests that failed to be processed. |
| `batch.batchStats.pendingRequestCount` | `string` | 否 | Output only. The number of requests that are still pending processing. |
| `batch.state` | [`BatchState`](/api-reference/batch-api/async-batch-embed-content#Resource:BatchState) | 否 | Output only. The state of the batch. 可选值： `BATCH_STATE_UNSPECIFIED`: The batch state is unspecified. `BATCH_STATE_PENDING`: The service is preparing to run the batch. `BATCH_STATE_RUNNING`: The batch is in progress. `BATCH_STATE_SUCCEEDED`: The batch completed successfully. `BATCH_STATE_FAILED`: The batch failed. `BATCH_STATE_CANCELLED`: The batch has been cancelled. `BATCH_STATE_EXPIRED`: The batch has expired. |
| `batch.priority` | `string` | 否 | Optional. The priority of the batch. Batches with a higher priority value will be processed before batches with a lower priority value. Negative values are allowed. Default is 0. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/models/$MODEL_ID:asyncBatchEmbedContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "batch": {
    "model": "string",
    "displayName": "string",
    "inputConfig": {
      "fileName": "string"
    }
  }
}'
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `error` | `Status` | 否 | The error result of the operation in case of failure or cancellation. |
| `error.code` | `integer` | 否 | The status code, which should be an enum value of google.rpc.Code. |
| `error.message` | `string` | 否 | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |
| `error.details` | `object array` | 否 | A list of messages that carry the error details. There is a common set of message types for APIs to use. |
| `response` | `AsyncBatchEmbedContentResponse` | 否 | — |
| `response.output` | `EmbedContentBatchOutput` | 否 | Output only. The output of the batch request. |
| `response.output.output` | `Union type` | 否 | The output of the batch request. Union field `output` can be only one of the following: |
| `response.output.output.responsesFile` | `string` | 否 | Output only. The file ID of the file containing the responses. The file will be a JSONL file with a single response per line. The responses will be `EmbedContentResponse` messages formatted as JSON. The responses will be written in the same order as the input requests. |
| `response.output.output.inlinedResponses` | `InlinedEmbedContentResponses` | 否 | Output only. The responses to the requests in the batch. Returned when the batch was built using inlined requests. The responses will be in the same order as the input requests. |
| `response.output.output.inlinedResponses.inlinedResponses` | `InlinedEmbedContentResponse array` | 否 | Output only. The responses to the requests in the batch. |
| `response.output.output.inlinedResponses.inlinedResponses.output` | `Union type` | 否 | The output of the request. Union field `output` can be only one of the following: |
| `response.output.output.inlinedResponses.inlinedResponses.output.error` | `Status` | 否 | Output only. The error encountered while processing the request. |
| `response.output.output.inlinedResponses.inlinedResponses.output.error.code` | `integer` | 否 | The status code, which should be an enum value of google.rpc.Code. |
| `response.output.output.inlinedResponses.inlinedResponses.output.error.message` | `string` | 否 | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |
| `response.output.output.inlinedResponses.inlinedResponses.output.error.details` | `object array` | 否 | A list of messages that carry the error details. There is a common set of message types for APIs to use. |
| `response.output.output.inlinedResponses.inlinedResponses.output.response` | `EmbedContentResponse` | 否 | Output only. The response to the request. |
| `response.output.output.inlinedResponses.inlinedResponses.output.response.embedding` | `ContentEmbedding` | 否 | Output only. The embedding generated from the input content. |
| `response.output.output.inlinedResponses.inlinedResponses.output.response.embedding.values` | `number array` | 否 | The embedding values. This is for 3P users only and will not be populated for 1P calls. |
| `response.output.output.inlinedResponses.inlinedResponses.output.response.embedding.shape` | `integer array` | 否 | This field stores the soft tokens tensor frame shape (e.g. [1, 1, 256, 2048]). |
| `response.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata` | `EmbeddingUsageMetadata` | 否 | Output only. The usage metadata for the request. |
| `response.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenCount` | `integer` | 否 | Output only. Number of tokens in the prompt. |
| `response.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenDetails` | `ModalityTokenCount array` | 否 | Output only. List of modalities that were processed in the request input. |
| `response.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenDetails.modality` | `GenerativeLanguageModality` | 否 | The modality associated with this token count. 可选值： `MODALITY_UNSPECIFIED`: Unspecified modality. `TEXT`: Plain text. `IMAGE`: Image. `VIDEO`: Video. `AUDIO`: Audio. `DOCUMENT`: Document, e.g. PDF. |
| `response.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenDetails.tokenCount` | `integer` | 否 | Number of tokens. |
| `response.output.output.inlinedResponses.inlinedResponses.metadata` | `object` | 否 | Output only. The metadata associated with the request. |
| `name` | `string` | 否 | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `metadata` | `EmbedContentBatch` | 否 | — |
| `metadata.model` | `string` | 是 | The name of the `Model` to use for generating the completion. Format: `models/{model}`. |
| `metadata.displayName` | `string` | 是 | The user-defined name of this batch. |
| `metadata.inputConfig` | `InputEmbedContentConfig` | 是 | Input configuration of the instances on which batch processing are performed. |
| `metadata.inputConfig.source` | `Union type` | 是 | The source of the input. Union field `source` can be only one of the following: |
| `metadata.inputConfig.source.fileName` | `string` | 否 | The name of the `File` containing the input requests. |
| `metadata.inputConfig.source.requests` | `InlinedEmbedContentRequests` | 否 | The requests to be processed in the batch. |
| `metadata.inputConfig.source.requests.requests` | `InlinedEmbedContentRequest array` | 是 | The requests to be processed in the batch. |
| `metadata.inputConfig.source.requests.requests.request` | `EmbedContentRequest` | 是 | The request to be processed in the batch. |
| `metadata.inputConfig.source.requests.requests.request.model` | `string` | 是 | The model's resource name. This serves as an ID for the Model to use. This name should match a model name returned by the `ListModels` method. Format: `models/{model}` |
| `metadata.inputConfig.source.requests.requests.request.content` | `Content` | 是 | The content to embed. Only the `parts.text` fields will be counted. |
| `metadata.inputConfig.source.requests.requests.request.content.parts` | `Part array` | 否 | Ordered `Parts` that constitute a single message. Parts may have different MIME types. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data` | `Union type` | 否 | Union field `data` can be only one of the following: |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.text` | `string` | 否 | Inline text. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.inlineData` | `Blob` | 否 | Inline media bytes. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.inlineData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionCall` | `FunctionCall` | 否 | A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionCall.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionCall.id` | `string` | 否 | Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionCall.args` | `object` | 否 | Optional. The function parameters and values in JSON object format. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse` | `FunctionResponse` | 否 | The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.response` | `object` | 是 | The function response in JSON object format. Callers can use any keys of their choice that fit the function's syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal). |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.id` | `string` | 否 | Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data` | `Union type` | 否 | The data of the function response part. Union field `data` can be only one of the following: |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | Inline media bytes. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | URI based data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.willContinue` | `boolean` | 否 | Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.functionResponse.scheduling` | `string enum` | 否 | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.fileData` | `FileData` | 否 | URI based data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.fileData.mimeType` | `string` | 否 | Optional. The IANA standard MIME type of the source data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.fileData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.executableCode` | `ExecutableCode` | 否 | Code generated by the model that is meant to be executed. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.executableCode.language` | `string enum` | 是 | Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.executableCode.code` | `string` | 是 | The code to be executed. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.executableCode.id` | `string` | 否 | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | Result of executing the `ExecutableCode`. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult.id` | `string` | 否 | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult.output` | `string` | 否 | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.toolCall` | `ToolCall` | 否 | Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.toolCall.toolType` | `ToolType` | 是 | The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.toolCall.id` | `string` | 否 | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.toolCall.toolName` | `string` | 否 | Optional. The name of the tool that was called. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.toolCall.args` | `object` | 否 | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.toolResponse` | `ToolResponse` | 否 | The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.toolResponse.toolType` | `ToolType` | 是 | The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.toolResponse.id` | `string` | 否 | Optional. The identifier of the tool call this response is for. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.data.toolResponse.response` | `object` | 否 | Optional. The tool response. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.thought` | `boolean` | 否 | Optional. Indicates if the part is thought from the model. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.thoughtSignature` | `string` | 否 | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.partMetadata` | `object` | 否 | Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `metadata.inputConfig.source.requests.requests.request.content.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `metadata.inputConfig.source.requests.requests.request.content.parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `metadata.inputConfig.source.requests.requests.request.content.role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |
| `metadata.inputConfig.source.requests.requests.request.embedContentConfig` | `EmbedContentConfig` | 否 | Optional. Configuration for the EmbedContent request. |
| `metadata.inputConfig.source.requests.requests.request.embedContentConfig.title` | `string` | 否 | Optional. The title for the text. |
| `metadata.inputConfig.source.requests.requests.request.embedContentConfig.taskType` | `TaskType` | 否 | Optional. The task type of the embedding. 可选值： `TASK_TYPE_UNSPECIFIED`: Unset value, which will default to one of the other enum values. `RETRIEVAL_QUERY`: Specifies the given text is a query in a search/retrieval setting. `RETRIEVAL_DOCUMENT`: Specifies the given text is a document from the corpus being searched. `SEMANTIC_SIMILARITY`: Specifies the given text will be used for STS. `CLASSIFICATION`: Specifies that the given text will be classified. `CLUSTERING`: Specifies that the embeddings will be used for clustering. `QUESTION_ANSWERING`: Specifies that the given text will be used for question answering. `FACT_VERIFICATION`: Specifies that the given text will be used for fact verification. `CODE_RETRIEVAL_QUERY`: Specifies that the given text will be used for code retrieval. |
| `metadata.inputConfig.source.requests.requests.request.embedContentConfig.autoTruncate` | `boolean` | 否 | Optional. Whether to silently truncate the input content if it's longer than the maximum sequence length. |
| `metadata.inputConfig.source.requests.requests.request.embedContentConfig.outputDimensionality` | `integer` | 否 | Optional. Reduced dimension for the output embedding. If set, excessive values in the output embedding are truncated from the end. |
| `metadata.inputConfig.source.requests.requests.request.embedContentConfig.documentOcr` | `boolean` | 否 | Optional. Whether to enable OCR for document content. |
| `metadata.inputConfig.source.requests.requests.request.embedContentConfig.audioTrackExtraction` | `boolean` | 否 | Optional. Whether to extract audio from video content. |
| `metadata.inputConfig.source.requests.requests.metadata` | `object` | 否 | Optional. The metadata to be associated with the request. |
| `metadata.name` | `string` | 否 | Output only. Identifier. Resource name of the batch. Format: `batches/{batch_id}`. |
| `metadata.output` | `EmbedContentBatchOutput` | 否 | Output only. The output of the batch request. |
| `metadata.output.output` | `Union type` | 否 | The output of the batch request. Union field `output` can be only one of the following: |
| `metadata.output.output.responsesFile` | `string` | 否 | Output only. The file ID of the file containing the responses. The file will be a JSONL file with a single response per line. The responses will be `EmbedContentResponse` messages formatted as JSON. The responses will be written in the same order as the input requests. |
| `metadata.output.output.inlinedResponses` | `InlinedEmbedContentResponses` | 否 | Output only. The responses to the requests in the batch. Returned when the batch was built using inlined requests. The responses will be in the same order as the input requests. |
| `metadata.output.output.inlinedResponses.inlinedResponses` | `InlinedEmbedContentResponse array` | 否 | Output only. The responses to the requests in the batch. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output` | `Union type` | 否 | The output of the request. Union field `output` can be only one of the following: |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.error` | `Status` | 否 | Output only. The error encountered while processing the request. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.error.code` | `integer` | 否 | The status code, which should be an enum value of google.rpc.Code. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.error.message` | `string` | 否 | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.error.details` | `object array` | 否 | A list of messages that carry the error details. There is a common set of message types for APIs to use. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.response` | `EmbedContentResponse` | 否 | Output only. The response to the request. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.response.embedding` | `ContentEmbedding` | 否 | Output only. The embedding generated from the input content. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.response.embedding.values` | `number array` | 否 | The embedding values. This is for 3P users only and will not be populated for 1P calls. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.response.embedding.shape` | `integer array` | 否 | This field stores the soft tokens tensor frame shape (e.g. [1, 1, 256, 2048]). |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata` | `EmbeddingUsageMetadata` | 否 | Output only. The usage metadata for the request. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenCount` | `integer` | 否 | Output only. Number of tokens in the prompt. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenDetails` | `ModalityTokenCount array` | 否 | Output only. List of modalities that were processed in the request input. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenDetails.modality` | `GenerativeLanguageModality` | 否 | The modality associated with this token count. 可选值： `MODALITY_UNSPECIFIED`: Unspecified modality. `TEXT`: Plain text. `IMAGE`: Image. `VIDEO`: Video. `AUDIO`: Audio. `DOCUMENT`: Document, e.g. PDF. |
| `metadata.output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenDetails.tokenCount` | `integer` | 否 | Number of tokens. |
| `metadata.output.output.inlinedResponses.inlinedResponses.metadata` | `object` | 否 | Output only. The metadata associated with the request. |
| `metadata.createTime` | `string` | 否 | Output only. The time at which the batch was created. |
| `metadata.endTime` | `string` | 否 | Output only. The time at which the batch processing completed. |
| `metadata.updateTime` | `string` | 否 | Output only. The time at which the batch was last updated. |
| `metadata.batchStats` | `EmbedContentBatchStats` | 否 | Output only. Stats about the batch. |
| `metadata.batchStats.requestCount` | `string` | 否 | Output only. The number of requests in the batch. |
| `metadata.batchStats.successfulRequestCount` | `string` | 否 | Output only. The number of requests that were successfully processed. |
| `metadata.batchStats.failedRequestCount` | `string` | 否 | Output only. The number of requests that failed to be processed. |
| `metadata.batchStats.pendingRequestCount` | `string` | 否 | Output only. The number of requests that are still pending processing. |
| `metadata.state` | [`BatchState`](/api-reference/batch-api/async-batch-embed-content#Resource:BatchState) | 否 | Output only. The state of the batch. 可选值： `BATCH_STATE_UNSPECIFIED`: The batch state is unspecified. `BATCH_STATE_PENDING`: The service is preparing to run the batch. `BATCH_STATE_RUNNING`: The batch is in progress. `BATCH_STATE_SUCCEEDED`: The batch completed successfully. `BATCH_STATE_FAILED`: The batch failed. `BATCH_STATE_CANCELLED`: The batch has been cancelled. `BATCH_STATE_EXPIRED`: The batch has expired. |
| `metadata.priority` | `string` | 否 | Optional. The priority of the batch. Batches with a higher priority value will be processed before batches with a lower priority value. Negative values are allowed. Default is 0. |
| `done` | `boolean` | 否 | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |


**Example response** 

```json
{
  "error": {
    "code": 0,
    "message": "string",
    "details": [
      {}
    ]
  },
  "response": {
    "output": {
      "responsesFile": "string",
      "inlinedResponses": {
        "inlinedResponses": [
          {
            "error": "...",
            "response": "...",
            "metadata": "..."
          }
        ]
      }
    }
  },
  "name": "string",
  "metadata": {
    "model": "string",
    "displayName": "string",
    "inputConfig": {
      "fileName": "string",
      "requests": {
        "requests": [
          {
            "request": "...",
            "metadata": "..."
          }
        ]
      }
    },
    "name": "string",
    "output": {
      "responsesFile": "string",
      "inlinedResponses": {
        "inlinedResponses": [
          {
            "error": "...",
            "response": "...",
            "metadata": "..."
          }
        ]
      }
    },
    "createTime": "string",
    "endTime": "string",
    "updateTime": "string",
    "batchStats": {
      "requestCount": "string",
      "successfulRequestCount": "string",
      "failedRequestCount": "string",
      "pendingRequestCount": "string"
    },
    "state": "BATCH_STATE_UNSPECIFIED",
    "priority": "string"
  },
  "done": true
}
```


## Data Models  

### BatchState  

**Possible values:**

- `BATCH_STATE_UNSPECIFIED`: The batch state is unspecified.
- `BATCH_STATE_PENDING`: The service is preparing to run the batch.
- `BATCH_STATE_RUNNING`: The batch is in progress.
- `BATCH_STATE_SUCCEEDED`: The batch completed successfully.
- `BATCH_STATE_FAILED`: The batch failed.
- `BATCH_STATE_CANCELLED`: The batch has been cancelled.
- `BATCH_STATE_EXPIRED`: The batch has expired.
