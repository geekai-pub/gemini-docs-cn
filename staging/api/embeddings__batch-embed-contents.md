---
title: 批量生成嵌入
description: 
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:batchEmbedContents`

Generates multiple embedding vectors from the input `Content` which
consists of a batch of strings represented as `EmbedContentRequest`
objects.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | The model ID, for example `gemini-2.5-flash`. Forms the resource name `models/{model}`. |


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `requests` | `EmbedContentRequest array` | 是 | Embed requests for the batch. The model in each of these requests must match the model specified `BatchEmbedContentsRequest.model`. |
| `requests.model` | `string` | 是 | The model's resource name. This serves as an ID for the Model to use. This name should match a model name returned by the `ListModels` method. Format: `models/{model}` |
| `requests.content` | `Content` | 是 | The content to embed. Only the `parts.text` fields will be counted. |
| `requests.content.parts` | `Part array` | 否 | Ordered `Parts` that constitute a single message. Parts may have different MIME types. |
| `requests.content.parts.data` | `Union type` | 否 | Union field `data` can be only one of the following: |
| `requests.content.parts.data.text` | `string` | 否 | Inline text. |
| `requests.content.parts.data.inlineData` | `Blob` | 否 | Inline media bytes. |
| `requests.content.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `requests.content.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `requests.content.parts.data.inlineData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `requests.content.parts.data.functionCall` | `FunctionCall` | 否 | A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values. |
| `requests.content.parts.data.functionCall.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `requests.content.parts.data.functionCall.id` | `string` | 否 | Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `requests.content.parts.data.functionCall.args` | `object` | 否 | Optional. The function parameters and values in JSON object format. |
| `requests.content.parts.data.functionResponse` | `FunctionResponse` | 否 | The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model. |
| `requests.content.parts.data.functionResponse.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `requests.content.parts.data.functionResponse.response` | `object` | 是 | The function response in JSON object format. Callers can use any keys of their choice that fit the function's syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal). |
| `requests.content.parts.data.functionResponse.id` | `string` | 否 | Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `requests.content.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `requests.content.parts.data.functionResponse.parts.data` | `Union type` | 否 | The data of the function response part. Union field `data` can be only one of the following: |
| `requests.content.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | Inline media bytes. |
| `requests.content.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `requests.content.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `requests.content.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `requests.content.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | URI based data. |
| `requests.content.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `requests.content.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `requests.content.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `requests.content.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `requests.content.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `requests.content.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `requests.content.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `requests.content.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `requests.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `requests.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `requests.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `requests.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `requests.content.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `requests.content.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `requests.content.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `requests.content.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `requests.content.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `requests.content.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `requests.content.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `requests.content.parts.data.functionResponse.willContinue` | `boolean` | 否 | Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. |
| `requests.content.parts.data.functionResponse.scheduling` | `string enum` | 否 | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output. |
| `requests.content.parts.data.fileData` | `FileData` | 否 | URI based data. |
| `requests.content.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `requests.content.parts.data.fileData.mimeType` | `string` | 否 | Optional. The IANA standard MIME type of the source data. |
| `requests.content.parts.data.fileData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `requests.content.parts.data.executableCode` | `ExecutableCode` | 否 | Code generated by the model that is meant to be executed. |
| `requests.content.parts.data.executableCode.language` | `string enum` | 是 | Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language. |
| `requests.content.parts.data.executableCode.code` | `string` | 是 | The code to be executed. |
| `requests.content.parts.data.executableCode.id` | `string` | 否 | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `requests.content.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | Result of executing the `ExecutableCode`. |
| `requests.content.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present. |
| `requests.content.parts.data.codeExecutionResult.id` | `string` | 否 | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `requests.content.parts.data.codeExecutionResult.output` | `string` | 否 | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |
| `requests.content.parts.data.toolCall` | `ToolCall` | 否 | Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `requests.content.parts.data.toolCall.toolType` | `ToolType` | 是 | The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `requests.content.parts.data.toolCall.id` | `string` | 否 | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `requests.content.parts.data.toolCall.toolName` | `string` | 否 | Optional. The name of the tool that was called. |
| `requests.content.parts.data.toolCall.args` | `object` | 否 | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `requests.content.parts.data.toolResponse` | `ToolResponse` | 否 | The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `requests.content.parts.data.toolResponse.toolType` | `ToolType` | 是 | The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `requests.content.parts.data.toolResponse.id` | `string` | 否 | Optional. The identifier of the tool call this response is for. |
| `requests.content.parts.data.toolResponse.response` | `object` | 否 | Optional. The tool response. |
| `requests.content.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `requests.content.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `requests.content.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `requests.content.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `requests.content.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `requests.content.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `requests.content.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `requests.content.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `requests.content.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `requests.content.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `requests.content.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `requests.content.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `requests.content.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `requests.content.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `requests.content.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `requests.content.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `requests.content.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `requests.content.parts.thought` | `boolean` | 否 | Optional. Indicates if the part is thought from the model. |
| `requests.content.parts.thoughtSignature` | `string` | 否 | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `requests.content.parts.partMetadata` | `object` | 否 | Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams. |
| `requests.content.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `requests.content.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `requests.content.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `requests.content.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `requests.content.parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `requests.content.parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `requests.content.parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `requests.content.parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `requests.content.parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `requests.content.parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `requests.content.parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `requests.content.parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `requests.content.parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `requests.content.parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `requests.content.role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |
| `requests.embedContentConfig` | [`EmbedContentConfig`](/api-reference/embeddings/batch-embed-contents#Resource:EmbedContentConfig) | 否 | Optional. Configuration for the EmbedContent request. |


**Example request** 


:::tabs

@tab REST

```sh
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:batchEmbedContents" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-H 'Content-Type: application/json' \
-d '{"requests": [{
      "model": "models/gemini-embedding-001",
      "content": {
      "parts":[{
        "text": "What is the meaning of life?"}]}, },
      {
      "model": "models/gemini-embedding-001",
      "content": {
      "parts":[{
        "text": "How much wood would a woodchuck chuck?"}]}, },
      {
      "model": "models/gemini-embedding-001",
      "content": {
      "parts":[{
        "text": "How does the brain work?"}]}, }, ]}' 2> /dev/null | grep -C 5 values
```

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()
texts = [
    "What is the meaning of life?",
    "How much wood would a woodchuck chuck?",
    "How does the brain work?",
]
result = client.models.embed_content(
    model="gemini-embedding-001",
    contents=texts,
    config=types.EmbedContentConfig(output_dimensionality=10),
)
print(result.embeddings)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const texts = [
  'What is the meaning of life?',
  'How much wood would a woodchuck chuck?',
  'How does the brain work?',
];
const result = await ai.models.embedContent({
  model: 'gemini-embedding-001',
  contents: texts,
  config: {outputDimensionality: 10},
});
console.log(result.embeddings);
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
    genai.NewContentFromText("What is the meaning of life?", genai.RoleUser),
    genai.NewContentFromText("How much wood would a woodchuck chuck?", genai.RoleUser),
    genai.NewContentFromText("How does the brain work?", genai.RoleUser),
}

outputDim := int32(10)
result, err := client.Models.EmbedContent(ctx, "gemini-embedding-001", contents, &genai.EmbedContentConfig{
    OutputDimensionality: &outputDim,
})
if err != nil {
    log.Fatal(err)
}

embeddings, err := json.MarshalIndent(result.Embeddings, "", "  ")
if err != nil {
    log.Fatal(err)
}
fmt.Println(string(embeddings))
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `embeddings` | [`ContentEmbedding`](/api-reference/embeddings/batch-embed-contents#Resource:ContentEmbedding) `array` | 否 | Output only. The embeddings for each request, in the same order as provided in the batch request. |
| `usageMetadata` | [`EmbeddingUsageMetadata`](/api-reference/embeddings/batch-embed-contents#Resource:EmbeddingUsageMetadata) | 否 | Output only. The usage metadata for the request. |


## Data Models  

### ContentEmbedding  

A list of floats representing an embedding.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `values` | `number array` | 否 | The embedding values. This is for 3P users only and will not be populated for 1P calls. |
| `shape` | `integer array` | 否 | This field stores the soft tokens tensor frame shape (e.g. [1, 1, 256, 2048]). |


### TaskType  

**Possible values:**

- `TASK_TYPE_UNSPECIFIED`: Unset value, which will default to one of the other enum values.
- `RETRIEVAL_QUERY`: Specifies the given text is a query in a search/retrieval setting.
- `RETRIEVAL_DOCUMENT`: Specifies the given text is a document from the corpus being searched.
- `SEMANTIC_SIMILARITY`: Specifies the given text will be used for STS.
- `CLASSIFICATION`: Specifies that the given text will be classified.
- `CLUSTERING`: Specifies that the embeddings will be used for clustering.
- `QUESTION_ANSWERING`: Specifies that the given text will be used for question answering.
- `FACT_VERIFICATION`: Specifies that the given text will be used for fact verification.
- `CODE_RETRIEVAL_QUERY`: Specifies that the given text will be used for code retrieval.

### EmbedContentConfig  

Configurations for the EmbedContent request.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `title` | `string` | 否 | Optional. The title for the text. |
| `taskType` | [`TaskType`](/api-reference/embeddings/batch-embed-contents#Resource:TaskType) | 否 | Optional. The task type of the embedding. 可选值： `TASK_TYPE_UNSPECIFIED`: Unset value, which will default to one of the other enum values. `RETRIEVAL_QUERY`: Specifies the given text is a query in a search/retrieval setting. `RETRIEVAL_DOCUMENT`: Specifies the given text is a document from the corpus being searched. `SEMANTIC_SIMILARITY`: Specifies the given text will be used for STS. `CLASSIFICATION`: Specifies that the given text will be classified. `CLUSTERING`: Specifies that the embeddings will be used for clustering. `QUESTION_ANSWERING`: Specifies that the given text will be used for question answering. `FACT_VERIFICATION`: Specifies that the given text will be used for fact verification. `CODE_RETRIEVAL_QUERY`: Specifies that the given text will be used for code retrieval. |
| `autoTruncate` | `boolean` | 否 | Optional. Whether to silently truncate the input content if it's longer than the maximum sequence length. |
| `outputDimensionality` | `integer` | 否 | Optional. Reduced dimension for the output embedding. If set, excessive values in the output embedding are truncated from the end. |
| `documentOcr` | `boolean` | 否 | Optional. Whether to enable OCR for document content. |
| `audioTrackExtraction` | `boolean` | 否 | Optional. Whether to extract audio from video content. |


### EmbeddingUsageMetadata  

Metadata on the usage of the embedding request.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `promptTokenCount` | `integer` | 否 | Output only. Number of tokens in the prompt. |
| `promptTokenDetails` | `ModalityTokenCount array` | 否 | Output only. List of modalities that were processed in the request input. |
| `promptTokenDetails.modality` | `GenerativeLanguageModality` | 否 | The modality associated with this token count. 可选值： `MODALITY_UNSPECIFIED`: Unspecified modality. `TEXT`: Plain text. `IMAGE`: Image. `VIDEO`: Video. `AUDIO`: Audio. `DOCUMENT`: Document, e.g. PDF. |
| `promptTokenDetails.tokenCount` | `integer` | 否 | Number of tokens. |
