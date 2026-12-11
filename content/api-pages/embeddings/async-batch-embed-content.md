---
title: 异步批量生成嵌入
description: 异步批量生成嵌入：将一批 `EmbedContent` 请求加入队列以进行批处理，并返回操作状态与批量结果数据结构的字段说明。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:asyncBatchEmbedContent`

将一个 `EmbedContent` 请求批次加入队列以进行批处理。`GenerativeService` 中已有一个 `BatchEmbedContents` 处理器，但它是同步的，因此我们将此方法命名为 `Async` 以避免混淆。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型 ID，例如 `gemini-2.5-flash`。用于构成资源名称 `models/{model}`。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `batch` | [`EmbedContentBatch`](/api-reference/embeddings/async-batch-embed-content#Resource:EmbedContentBatch) | 是 | 要创建的批处理任务。 |


**示例请求**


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


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `error` | `Status` | 否 | 操作失败或取消时的错误结果。 |
| `error.code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `error.message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化，并通过 google.rpc.Status.details 字段传递，或者由客户端进行本地化。 |
| `error.details` | `object array` | 否 | 携带错误详情的一组消息。API 可以使用一组通用的消息类型。 |
| `response` | `AsyncBatchEmbedContentResponse` | 否 | — |
| `response.output` | `EmbedContentBatchOutput` | 否 | 仅输出。批处理请求的输出。 |
| `response.output.output` | `Union type` | 否 | 批处理请求的输出。联合字段 `output` 只能是以下各项之一： |
| `response.output.output.responsesFile` | `string` | 否 | 仅输出。包含响应的文件 ID。该文件是一个 JSONL 文件，每行一个响应。响应将是格式化为 JSON 的 [`EmbedContentResponse`](/api-reference/embeddings/async-batch-embed-content#Resource:EmbedContentResponse) 消息。响应将按与输入请求相同的顺序写入。 |
| `response.output.output.inlinedResponses` | `InlinedEmbedContentResponses` | 否 | 仅输出。该批次中各请求的响应。当批次使用内联请求构建时返回。响应将按与输入请求相同的顺序排列。 |
| `response.output.output.inlinedResponses.inlinedResponses` | `InlinedEmbedContentResponse array` | 否 | 仅输出。该批次中各请求的响应。 |
| `response.output.output.inlinedResponses.inlinedResponses.output` | `Union type` | 否 | 该请求的输出。联合字段 `output` 只能是以下各项之一： |
| `response.output.output.inlinedResponses.inlinedResponses.output.error` | `Status` | 否 | 仅输出。处理该请求时遇到的错误。 |
| `response.output.output.inlinedResponses.inlinedResponses.output.error.code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `response.output.output.inlinedResponses.inlinedResponses.output.error.message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化，并通过 google.rpc.Status.details 字段传递，或者由客户端进行本地化。 |
| `response.output.output.inlinedResponses.inlinedResponses.output.error.details` | `object array` | 否 | 携带错误详情的一组消息。API 可以使用一组通用的消息类型。 |
| `response.output.output.inlinedResponses.inlinedResponses.output.response` | [`EmbedContentResponse`](/api-reference/embeddings/async-batch-embed-content#Resource:EmbedContentResponse) | 否 | 仅输出。对该请求的响应。 |
| `response.output.output.inlinedResponses.inlinedResponses.metadata` | `object` | 否 | 仅输出。与该请求关联的元数据。 |
| `name` | `string` | 否 | 由服务器分配的名称，仅在最初返回它的同一服务内唯一。如果使用默认的 HTTP 映射，`name` 应为以 `operations/{unique_id}` 结尾的资源名。 |
| `metadata` | [`EmbedContentBatch`](/api-reference/embeddings/async-batch-embed-content#Resource:EmbedContentBatch) | 否 | — |
| `done` | `boolean` | 否 | 如果该值为 `false`，表示操作仍在进行中。如果为 `true`，表示操作已完成，此时 `error` 或 `response` 之一可用。 |


**示例响应**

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


## 数据模型

### EmbedContentResponse  

The response to an `EmbedContentRequest`.

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `embedding` | [`ContentEmbedding`](/api-reference/embeddings/async-batch-embed-content#Resource:ContentEmbedding) | 否 | 仅输出。根据输入内容生成的嵌入。 |
| `usageMetadata` | [`EmbeddingUsageMetadata`](/api-reference/embeddings/async-batch-embed-content#Resource:EmbeddingUsageMetadata) | 否 | 仅输出。该请求的用量元数据。 |


### ContentEmbedding  

A list of floats representing an embedding.

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `values` | `number array` | 否 | 嵌入值。该字段仅面向第三方用户，第一方（1P）调用不会填充该字段。 |
| `shape` | `integer array` | 否 | 该字段存储 soft token 张量的帧形状（例如 [1, 1, 256, 2048]）。 |


### TaskType  

**可选值：**

- `TASK_TYPE_UNSPECIFIED`：未设置的值，将默认取其他枚举值之一。
- `RETRIEVAL_QUERY`：指定给定文本是搜索/检索场景中的查询。
- `RETRIEVAL_DOCUMENT`：指定给定文本是被检索语料库中的一篇文档。
- `SEMANTIC_SIMILARITY`：指定给定文本将用于 STS（语义文本相似度）。
- `CLASSIFICATION`：指定给定文本将被分类。
- `CLUSTERING`：指定这些嵌入将用于聚类。
- `QUESTION_ANSWERING`：指定给定文本将用于问答。
- `FACT_VERIFICATION`：指定给定文本将用于事实核验。
- `CODE_RETRIEVAL_QUERY`：指定给定文本将用于代码检索。

### EmbedContentBatch  

A resource representing a batch of `EmbedContent` requests.

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 用于生成补全的 `Model` 名称。格式：`models/{model}`。 |
| `displayName` | `string` | 是 | 该批次由用户定义的名称。 |
| `inputConfig` | `InputEmbedContentConfig` | 是 | 执行批量处理时所针对的各实例的输入配置。 |
| `inputConfig.source` | `Union type` | 是 | 输入的来源。联合字段 `source` 只能是以下各项之一： |
| `inputConfig.source.fileName` | `string` | 否 | 包含输入请求的 `File` 的名称。 |
| `inputConfig.source.requests` | `InlinedEmbedContentRequests` | 否 | 要在该批次中处理的请求。 |
| `inputConfig.source.requests.requests` | `InlinedEmbedContentRequest array` | 是 | 要在该批次中处理的请求。 |
| `inputConfig.source.requests.requests.request` | `EmbedContentRequest` | 是 | 要在该批次中处理的那个请求。 |
| `inputConfig.source.requests.requests.request.model` | `string` | 是 | 模型的资源名。它充当要使用的 Model 的 ID。该名称应与 `ListModels` 方法返回的模型名称一致。格式：`models/{model}` |
| `inputConfig.source.requests.requests.request.content` | `Content` | 是 | 要嵌入的内容。仅统计 `parts.text` 字段。 |
| `inputConfig.source.requests.requests.request.content.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各个 Part 可以具有不同的 MIME 类型。 |
| `inputConfig.source.requests.requests.request.content.parts.data` | `Union type` | 否 | 联合字段 `data` 只能是以下各项之一： |
| `inputConfig.source.requests.requests.request.content.parts.data.text` | `string` | 否 | 内联文本。 |
| `inputConfig.source.requests.requests.request.content.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.content.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。受支持类型的示例： - 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息请参阅[受支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.content.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.content.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定用于向模型引用该 blob 的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 blob 的引用标识符。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及参数及其值。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行该 `function_call` 并返回带有匹配 `id` 的响应。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionCall.args` | `object` | 否 | 可选。以 JSON 对象格式表示的函数参数及其值。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，其中包含表示 `FunctionDeclaration.name` 的字符串，以及一个结构化 JSON 对象，该对象包含函数产生的任何输出，用作模型的上下文。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.response` | `object` | 是 | 以 JSON 对象格式表示的函数响应。调用方可以使用任何符合该函数语法的键来返回函数输出，例如 "output"、"result" 等。特别地，如果函数调用执行失败，响应可以带有一个 "error" 键，以便把错误详情返回给模型。多媒体内容可以通过包含单个 "$ref" 键的子对象来纳入，该键的值为承载多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.id` | `string` | 否 | 可选。该响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成一条函数响应的有序 `Parts`。各个 Part 可以具有不同的 IANA MIME 类型。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能是以下各项之一： |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例： - image/png - image/jpeg 如果提供了不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[受支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分不同的 blob，并从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。如果提供了不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[多模态函数响应](/docs/function-calling#multimodal)和[受支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分不同的文件数据，并从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能是以下各项之一： |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页码（包含该页）。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页码（包含该页）。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认的文档处理方式（例如对 PDF 返回页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取出的页面文本。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的完整已占用区域。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表的索引（从 1 开始），按工作簿中的顺序编号。如果未设置，则提取所有工作表。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并项与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解该 part 的媒体而采用的处理方式。仅对视频 part 有意义（`inline_data` 或使用视频 mime 的 `file_data`）。非视频 part 会忽略此字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为与模型相关的处理方式。 `STATIC`：固定速率抽帧。所有帧都会放入上下文中。 `AGENTIC`：由模型驱动的动态导航。建议在大多数用例中使用。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下各项之一： |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。用于 Gemini API 支持。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用仍在继续，后续还会返回更多响应，从而把函数调用变为生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。如果设为 false，则后续响应将不再被考虑。可以返回空的 `response` 并将 `will_continue=False`，以表示函数调用已结束。这仍可能触发模型生成。若想避免触发生成并结束函数调用，请额外把 `scheduling` 设置为 `SILENT`。 |
| `inputConfig.source.requests.requests.request.content.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定该响应应如何安排到对话中。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未使用。 `SILENT`：仅把结果添加到对话上下文中，不中断也不触发生成。 `WHEN_IDLE`：把结果添加到对话上下文中，并在不中断进行中的生成的情况下提示模型生成输出。 `INTERRUPT`：把结果添加到对话上下文中，中断进行中的生成并提示模型生成输出。 |
| `inputConfig.source.requests.requests.request.content.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.content.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `inputConfig.source.requests.requests.request.content.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `inputConfig.source.requests.requests.request.content.parts.data.fileData.displayName` | `string` | 否 | 可选。指定用于向模型引用该文件的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件的引用标识符。 |
| `inputConfig.source.requests.requests.request.content.parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成、用于执行的代码。 |
| `inputConfig.source.requests.requests.request.content.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言。不应使用该值。 `PYTHON`：Python >= 3.10，可使用 numpy 和 simpy。Python 是默认语言。 |
| `inputConfig.source.requests.requests.request.content.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `inputConfig.source.requests.requests.request.content.parts.data.executableCode.id` | `string` | 否 | 可选。该 `ExecutableCode` part 的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值： `OUTCOME_UNSPECIFIED`：未指定状态。不应使用该值。 `OUTCOME_OK`：代码执行成功完成。如果存在 stdout，则包含在 `output` 中。 `OUTCOME_FAILED`：代码执行失败。如果存在 stderr 和 stdout，则包含在 `output` 中。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行耗时过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。该结果所对应的 `ExecutableCode` part 的标识符。仅当相应的 `ExecutableCode` 带有 id 时才会填充。 |
| `inputConfig.source.requests.requests.request.content.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他说明。 |
| `inputConfig.source.requests.requests.request.content.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测应调用某个在服务端执行的工具时，会填充该字段。客户端应将该消息原样回传给 API。 |
| `inputConfig.source.requests.requests.request.content.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定的工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），对应用于多模态理解的非可见工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.content.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `inputConfig.source.requests.requests.request.content.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `inputConfig.source.requests.requests.request.content.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `inputConfig.source.requests.requests.request.content.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行产生的输出。客户端会填充该字段，放入执行相应 `ToolCall` 的结果。 |
| `inputConfig.source.requests.requests.request.content.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定的工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），对应用于多模态理解的非可见工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.content.parts.data.toolResponse.id` | `string` | 否 | 可选。该响应所对应的工具调用的标识符。 |
| `inputConfig.source.requests.requests.request.content.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能是以下各项之一： |
| `inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页码（包含该页）。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页码（包含该页）。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认的文档处理方式（例如对 PDF 返回页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取出的页面文本。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的完整已占用区域。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表的索引（从 1 开始），按工作簿中的顺序编号。如果未设置，则提取所有工作表。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并项与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.content.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.content.parts.thought` | `boolean` | 否 | 可选。表示该 part 是否为模型的思考内容。 |
| `inputConfig.source.requests.requests.request.content.parts.thoughtSignature` | `string` | 否 | 可选。用于表示思考内容的不透明签名，以便在后续请求中复用。 |
| `inputConfig.source.requests.requests.request.content.parts.partMetadata` | `object` | 否 | 与该 Part 关联的自定义元数据。使用 genai.Part 作为内容表示形式的智能体可能需要跟踪这些附加信息。例如，它可以是该 Part 来源的文件/源名称，或者用于多路复用多个 Part 流的方式。 |
| `inputConfig.source.requests.requests.request.content.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.content.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下各项之一： |
| `inputConfig.source.requests.requests.request.content.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。用于 Gemini API 支持。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.content.parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解该 part 的媒体而采用的处理方式。仅对视频 part 有意义（`inline_data` 或使用视频 mime 的 `file_data`）。非视频 part 会忽略此字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为与模型相关的处理方式。 `STATIC`：固定速率抽帧。所有帧都会放入上下文中。 `AGENTIC`：由模型驱动的动态导航。建议在大多数用例中使用。 |
| `inputConfig.source.requests.requests.request.content.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）的转录内容。仅当该 Part 包含音频数据时才会设置。 |
| `inputConfig.source.requests.requests.request.content.parts.audioTranscription.text` | `string` | 是 | 该音频片段的转录文本。 |
| `inputConfig.source.requests.requests.request.content.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识该音频片段说话人的标签（例如 "spk_1"、"spk_2"）。当设置了说话人分离（diarization）时存在。 |
| `inputConfig.source.requests.requests.request.content.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。词级别的详细转录与时间信息。当设置了 word_timestamp 时存在。 |
| `inputConfig.source.requests.requests.request.content.parts.audioTranscription.words.word` | `string` | 是 | 该词的转录文本。 |
| `inputConfig.source.requests.requests.request.content.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移量。 |
| `inputConfig.source.requests.requests.request.content.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移量。 |
| `inputConfig.source.requests.requests.request.content.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本 part 的元数据，用于自定义其朗读或合成方式，例如指定说话人身份或说话风格。 |
| `inputConfig.source.requests.requests.request.content.parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `inputConfig.source.requests.requests.request.content.parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `inputConfig.source.requests.requests.request.content.role` | `string` | 否 | 可选。内容的产生方。必须是 'user' 或 'model'。在多轮对话中设置该字段会很有用，否则可以留空或不设置。 |
| `inputConfig.source.requests.requests.request.embedContentConfig` | [`EmbedContentConfig`](/api-reference/embeddings/async-batch-embed-content#Resource:EmbedContentConfig) | 否 | 可选。EmbedContent 请求的配置。 |
| `inputConfig.source.requests.requests.metadata` | `object` | 否 | 可选。要与该请求关联的元数据。 |
| `name` | `string` | 否 | 仅输出。标识符。该批次的资源名。格式：`batches/{batch_id}`。 |
| `output` | `EmbedContentBatchOutput` | 否 | 仅输出。批处理请求的输出。 |
| `output.output` | `Union type` | 否 | 批处理请求的输出。联合字段 `output` 只能是以下各项之一： |
| `output.output.responsesFile` | `string` | 否 | 仅输出。包含响应的文件 ID。该文件是一个 JSONL 文件，每行一个响应。响应将是格式化为 JSON 的 [`EmbedContentResponse`](/api-reference/embeddings/async-batch-embed-content#Resource:EmbedContentResponse) 消息。响应将按与输入请求相同的顺序写入。 |
| `output.output.inlinedResponses` | `InlinedEmbedContentResponses` | 否 | 仅输出。该批次中各请求的响应。当批次使用内联请求构建时返回。响应将按与输入请求相同的顺序排列。 |
| `output.output.inlinedResponses.inlinedResponses` | `InlinedEmbedContentResponse array` | 否 | 仅输出。该批次中各请求的响应。 |
| `output.output.inlinedResponses.inlinedResponses.output` | `Union type` | 否 | 该请求的输出。联合字段 `output` 只能是以下各项之一： |
| `output.output.inlinedResponses.inlinedResponses.output.error` | `Status` | 否 | 仅输出。处理该请求时遇到的错误。 |
| `output.output.inlinedResponses.inlinedResponses.output.error.code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `output.output.inlinedResponses.inlinedResponses.output.error.message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化，并通过 google.rpc.Status.details 字段传递，或者由客户端进行本地化。 |
| `output.output.inlinedResponses.inlinedResponses.output.error.details` | `object array` | 否 | 携带错误详情的一组消息。API 可以使用一组通用的消息类型。 |
| `output.output.inlinedResponses.inlinedResponses.output.response` | [`EmbedContentResponse`](/api-reference/embeddings/async-batch-embed-content#Resource:EmbedContentResponse) | 否 | 仅输出。对该请求的响应。 |
| `output.output.inlinedResponses.inlinedResponses.metadata` | `object` | 否 | 仅输出。与该请求关联的元数据。 |
| `createTime` | `string` | 否 | 仅输出。该批次创建的时间。 |
| `endTime` | `string` | 否 | 仅输出。该批次处理完成的时间。 |
| `updateTime` | `string` | 否 | 仅输出。该批次最后一次更新的时间。 |
| `batchStats` | `EmbedContentBatchStats` | 否 | 仅输出。该批次的统计信息。 |
| `batchStats.requestCount` | `string` | 否 | 仅输出。该批次中的请求数量。 |
| `batchStats.successfulRequestCount` | `string` | 否 | 仅输出。成功处理的请求数量。 |
| `batchStats.failedRequestCount` | `string` | 否 | 仅输出。处理失败的请求数量。 |
| `batchStats.pendingRequestCount` | `string` | 否 | 仅输出。仍在等待处理的请求数量。 |
| `state` | `BatchState` | 否 | 仅输出。该批次的状态。可选值： `BATCH_STATE_UNSPECIFIED`：批次状态未指定。 `BATCH_STATE_PENDING`：服务正在准备运行该批次。 `BATCH_STATE_RUNNING`：该批次正在处理中。 `BATCH_STATE_SUCCEEDED`：该批次已成功完成。 `BATCH_STATE_FAILED`：该批次失败。 `BATCH_STATE_CANCELLED`：该批次已被取消。 `BATCH_STATE_EXPIRED`：该批次已过期。 |
| `priority` | `string` | 否 | 可选。该批次的优先级。优先级值更高的批次会先于优先级值更低的批次被处理。允许使用负值。默认值为 0。 |


### EmbedContentConfig  

Configurations for the EmbedContent request.

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `title` | `string` | 否 | 可选。文本的标题。 |
| `taskType` | [`TaskType`](/api-reference/embeddings/async-batch-embed-content#Resource:TaskType) | 否 | 可选。嵌入的任务类型。可选值： `TASK_TYPE_UNSPECIFIED`：未设置的值，将默认取其他枚举值之一。 `RETRIEVAL_QUERY`：指定给定文本是搜索/检索场景中的查询。 `RETRIEVAL_DOCUMENT`：指定给定文本是被检索语料库中的一篇文档。 `SEMANTIC_SIMILARITY`：指定给定文本将用于 STS（语义文本相似度）。 `CLASSIFICATION`：指定给定文本将被分类。 `CLUSTERING`：指定这些嵌入将用于聚类。 `QUESTION_ANSWERING`：指定给定文本将用于问答。 `FACT_VERIFICATION`：指定给定文本将用于事实核验。 `CODE_RETRIEVAL_QUERY`：指定给定文本将用于代码检索。 |
| `autoTruncate` | `boolean` | 否 | 可选。当输入内容超过最大序列长度时，是否静默截断。 |
| `outputDimensionality` | `integer` | 否 | 可选。输出嵌入的降维维度。若设置，输出嵌入中多余的值将从末尾截断。 |
| `documentOcr` | `boolean` | 否 | 可选。是否为文档内容启用 OCR。 |
| `audioTrackExtraction` | `boolean` | 否 | 可选。是否从视频内容中提取音频。 |


### EmbeddingUsageMetadata  

Metadata on the usage of the embedding request.

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `promptTokenCount` | `integer` | 否 | 仅输出。prompt 中的 token 数量。 |
| `promptTokenDetails` | `ModalityTokenCount array` | 否 | 仅输出。在请求输入中被处理的模态列表。 |
| `promptTokenDetails.modality` | `GenerativeLanguageModality` | 否 | 与该 token 数量关联的模态。可选值： `MODALITY_UNSPECIFIED`：未指定的模态。 `TEXT`：纯文本。 `IMAGE`：图像。 `VIDEO`：视频。 `AUDIO`：音频。 `DOCUMENT`：文档，例如 PDF。 |
| `promptTokenDetails.tokenCount` | `integer` | 否 | token 数量。 |
