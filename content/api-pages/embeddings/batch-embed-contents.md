---
title: 批量生成嵌入
description: 从一批以 EmbedContentRequest 对象表示的字符串生成多个嵌入向量。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:batchEmbedContents`

从输入 `Content` 生成多个嵌入向量，该输入由一批以 `EmbedContentRequest` 对象表示的字符串组成。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型 ID，例如 `gemini-2.5-flash`。构成资源名称 `models/{model}`。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `requests` | `EmbedContentRequest array` | 是 | 批处理中的嵌入请求。其中每个请求中的模型必须与 `BatchEmbedContentsRequest.model` 指定的模型一致。 |
| `requests.model` | `string` | 是 | 模型的资源名称。用作要使用的 Model 的 ID。此名称应与 `ListModels` 方法返回的模型名称一致。格式：`models/{model}` |
| `requests.content` | `Content` | 是 | 要嵌入的内容。仅会统计 `parts.text` 字段。 |
| `requests.content.parts` | `Part array` | 否 | 构成单条消息的有序 `Part`。各部分可以具有不同的 MIME 类型。 |
| `requests.content.parts.data` | `Union type` | 否 | 联合字段 `data` 只能是以下之一： |
| `requests.content.parts.data.text` | `string` | 否 | 内联文本。 |
| `requests.content.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `requests.content.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的示例类型：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 有关更多背景信息，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `requests.content.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `requests.content.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 Blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 Blob 引用标识符。 |
| `requests.content.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，包含表示 `FunctionDeclaration.name` 的字符串以及参数及其值。 |
| `requests.content.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `requests.content.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。如果已填充，客户端应执行该 `function_call` 并返回具有匹配 `id` 的响应。 |
| `requests.content.parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `requests.content.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串以及包含函数任何输出的结构化 JSON 对象，用作模型的上下文。 |
| `requests.content.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `requests.content.parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别是，如果函数调用执行失败，响应可以包含 "error" 键，以便向模型返回错误详情。可以通过包含单个 "$ref" 键的子对象来包含多媒体内容，该键的值为承载多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。请参阅[多模态函数响应](/docs/function-calling#multimodal)。 |
| `requests.content.parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `requests.content.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Part`。各部分可以具有不同的 IANA MIME 类型。 |
| `requests.content.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能是以下之一： |
| `requests.content.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `requests.content.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 如果提供了不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `requests.content.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `requests.content.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。Blob 的显示名称。用于提供标签或文件名以区分 Blob，并从 `FunctionResponse.response` 引用该 Blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `requests.content.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `requests.content.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `requests.content.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。如果提供了不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `requests.content.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `requests.content.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置每个部分的静态媒体预处理。联合字段 `metadata` 只能是以下之一： |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `requests.content.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转写文本。 |
| `requests.content.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `requests.content.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始计数的起始页（含）。 |
| `requests.content.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始计数的结束页（含）。 |
| `requests.content.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。如果未设置 DocumentMetadata，则使用默认文档处理方式（例如对 PDF 使用页面图像）。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染的页面图像。 `PAGE_TEXT`：提取的页面文本。 |
| `requests.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `requests.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的整个已占用区域。 |
| `requests.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始计数），按工作簿顺序排列。如果未设置，则提取所有工作表。 |
| `requests.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并和格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `requests.content.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `requests.content.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `requests.content.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `requests.content.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为此部分的媒体进行处理以理解内容。仅对视频部分（带有视频 MIME 的 `inline_data` 或 `file_data`）有意义。非视频部分会忽略此字段。 可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为特定于模型的处理方式。 `STATIC`：固定速率帧提取。所有帧均放置到上下文中。 `AGENTIC`：模型驱动的动态导航。建议在大多数用例中使用。 |
| `requests.content.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `requests.content.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下之一： |
| `requests.content.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量，适用于 Gemini API 支持。 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `requests.content.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而将函数调用转变为生成器。仅适用于 NON_BLOCKING 函数调用，否则会被忽略。如果设为 false，则不会考虑后续响应。允许在 `will_continue=False` 时返回空 `response`，以表示函数调用已结束。这仍可能触发模型生成。为避免触发生成并结束函数调用，请额外将 `scheduling` 设为 `SILENT`。 |
| `requests.content.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应在对话中的调度方式。仅适用于 NON_BLOCKING 函数调用，否则会被忽略。默认为 WHEN_IDLE。 可选值： `SCHEDULING_UNSPECIFIED`：未使用此值。 `SILENT`：仅将结果添加到对话上下文，不中断或触发生成。 `WHEN_IDLE`：将结果添加到对话上下文，并在不中断正在进行的生成的情况下提示生成输出。 `INTERRUPT`：将结果添加到对话上下文，中断正在进行的生成并提示生成输出。 |
| `requests.content.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `requests.content.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `requests.content.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `requests.content.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `requests.content.parts.data.executableCode` | `ExecutableCode` | 否 | 模型生成的、需要执行的代码。 |
| `requests.content.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。 可选值： `LANGUAGE_UNSPECIFIED`：未指定语言。不应使用此值。 `PYTHON`：Python >= 3.10，提供 numpy 和 simpy。Python 是默认语言。 |
| `requests.content.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `requests.content.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `requests.content.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `requests.content.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。 可选值： `OUTCOME_UNSPECIFIED`：未指定状态。不应使用此值。 `OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如果有）。 `OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如果有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在部分 `output`，也可能不存在。 |
| `requests.content.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所对应的 `ExecutableCode` 部分的标识符。仅当相应的 `ExecutableCode` 具有 ID 时才会填充。 |
| `requests.content.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `requests.content.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测应执行服务端的工具调用时，会填充此字段。客户端应将该消息原样回传给 API。 |
| `requests.content.parts.data.toolCall.toolType` | `ToolType` | 是 | 被调用工具的类型。 可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，映射到 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解（如 GOOGLE_UNDERSTANDING_VIDEO）的不可见工具。 |
| `requests.content.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `requests.content.parts.data.toolCall.toolName` | `string` | 否 | 可选。被调用工具的名称。 |
| `requests.content.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `requests.content.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行的输出。客户端会使用执行相应 `ToolCall` 的结果填充此字段。 |
| `requests.content.parts.data.toolResponse.toolType` | `ToolType` | 是 | 被调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 一致。 可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，映射到 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解（如 GOOGLE_UNDERSTANDING_VIDEO）的不可见工具。 |
| `requests.content.parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所对应的工具调用的标识符。 |
| `requests.content.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `requests.content.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置每个部分的静态媒体预处理。联合字段 `metadata` 只能是以下之一： |
| `requests.content.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `requests.content.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `requests.content.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `requests.content.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `requests.content.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转写文本。 |
| `requests.content.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `requests.content.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始计数的起始页（含）。 |
| `requests.content.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始计数的结束页（含）。 |
| `requests.content.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。如果未设置 DocumentMetadata，则使用默认文档处理方式（例如对 PDF 使用页面图像）。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染的页面图像。 `PAGE_TEXT`：提取的页面文本。 |
| `requests.content.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `requests.content.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的整个已占用区域。 |
| `requests.content.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始计数），按工作簿顺序排列。如果未设置，则提取所有工作表。 |
| `requests.content.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并和格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `requests.content.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 呈现时才应指定此元数据。 |
| `requests.content.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `requests.content.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `requests.content.parts.thought` | `boolean` | 否 | 可选。表示该部分是否来自模型的思考。 |
| `requests.content.parts.thoughtSignature` | `string` | 否 | 可选。思考的不透明签名，以便在后续请求中复用。 |
| `requests.content.parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪附加信息。例如，它可以是该 Part 的来源文件/源的名称，或者是多路复用多个 Part 流的方式。 |
| `requests.content.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `requests.content.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下之一： |
| `requests.content.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量，适用于 Gemini API 支持。 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `requests.content.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为此部分的媒体进行处理以理解内容。仅对视频部分（带有视频 MIME 的 `inline_data` 或 `file_data`）有意义。非视频部分会忽略此字段。 可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为特定于模型的处理方式。 `STATIC`：固定速率帧提取。所有帧均放置到上下文中。 `AGENTIC`：模型驱动的动态导航。建议在大多数用例中使用。 |
| `requests.content.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转写。仅当此 Part 包含音频数据时才会设置。 |
| `requests.content.parts.audioTranscription.text` | `string` | 是 | 此音频片段的转写文本。 |
| `requests.content.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。设置说话人分离时存在。 |
| `requests.content.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的词级转写和时间信息。设置 word_timestamp 时存在。 |
| `requests.content.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写。 |
| `requests.content.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始时间的时间起始偏移量。 |
| `requests.content.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始时间的时间结束偏移量。 |
| `requests.content.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分的元数据，用于自定义其朗读或合成方式，例如指定说话人身份或说话风格。 |
| `requests.content.parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选指定说话人名称。 |
| `requests.content.parts.speechMetadata.style` | `string` | 否 | 可选。语音合成的可选风格指令。 |
| `requests.content.role` | `string` | 否 | 可选。内容的生成方。必须为 'user' 或 'model'。对于多轮对话建议设置，否则可以留空或不设置。 |
| `requests.embedContentConfig` | [`EmbedContentConfig`](/api-reference/embeddings/batch-embed-contents#Resource:EmbedContentConfig) | 否 | 可选。EmbedContent 请求的配置。 |


**请求示例**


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


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `embeddings` | [`ContentEmbedding`](/api-reference/embeddings/batch-embed-contents#Resource:ContentEmbedding) `array` | 否 | 仅输出。每个请求的嵌入，顺序与批处理请求中提供的顺序相同。 |
| `usageMetadata` | [`EmbeddingUsageMetadata`](/api-reference/embeddings/batch-embed-contents#Resource:EmbeddingUsageMetadata) | 否 | 仅输出。请求的使用情况元数据。 |


## 数据模型

### ContentEmbedding

表示嵌入的浮点数列表。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `values` | `number array` | 否 | 嵌入值。此字段仅面向第三方用户，第一方调用不会填充。 |
| `shape` | `integer array` | 否 | 此字段存储软 token 张量帧形状（例如 [1, 1, 256, 2048]）。 |


### TaskType

**可选值：**

- `TASK_TYPE_UNSPECIFIED`：未设置的值，将默认为其他枚举值之一。
- `RETRIEVAL_QUERY`：指定给定文本是搜索/检索设置中的查询。
- `RETRIEVAL_DOCUMENT`：指定给定文本是正在搜索的语料库中的文档。
- `SEMANTIC_SIMILARITY`：指定给定文本将用于 STS（语义文本相似度）。
- `CLASSIFICATION`：指定给定文本将被分类。
- `CLUSTERING`：指定嵌入将用于聚类。
- `QUESTION_ANSWERING`：指定给定文本将用于问答。
- `FACT_VERIFICATION`：指定给定文本将用于事实核查。
- `CODE_RETRIEVAL_QUERY`：指定给定文本将用于代码检索。

### EmbedContentConfig

EmbedContent 请求的配置。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `title` | `string` | 否 | 可选。文本的标题。 |
| `taskType` | [`TaskType`](/api-reference/embeddings/batch-embed-contents#Resource:TaskType) | 否 | 可选。嵌入的任务类型。 可选值： `TASK_TYPE_UNSPECIFIED`：未设置的值，将默认为其他枚举值之一。 `RETRIEVAL_QUERY`：指定给定文本是搜索/检索设置中的查询。 `RETRIEVAL_DOCUMENT`：指定给定文本是正在搜索的语料库中的文档。 `SEMANTIC_SIMILARITY`：指定给定文本将用于 STS（语义文本相似度）。 `CLASSIFICATION`：指定给定文本将被分类。 `CLUSTERING`：指定嵌入将用于聚类。 `QUESTION_ANSWERING`：指定给定文本将用于问答。 `FACT_VERIFICATION`：指定给定文本将用于事实核查。 `CODE_RETRIEVAL_QUERY`：指定给定文本将用于代码检索。 |
| `autoTruncate` | `boolean` | 否 | 可选。如果输入内容超过最大序列长度，是否以静默方式截断。 |
| `outputDimensionality` | `integer` | 否 | 可选。输出嵌入的降维维度。如果设置，输出嵌入中多余的值将从末尾截断。 |
| `documentOcr` | `boolean` | 否 | 可选。是否为文档内容启用 OCR。 |
| `audioTrackExtraction` | `boolean` | 否 | 可选。是否从视频内容中提取音频。 |


### EmbeddingUsageMetadata

嵌入请求使用情况的元数据。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `promptTokenCount` | `integer` | 否 | 仅输出。提示词中的 token 数。 |
| `promptTokenDetails` | `ModalityTokenCount array` | 否 | 仅输出。请求输入中已处理的模态列表。 |
| `promptTokenDetails.modality` | `GenerativeLanguageModality` | 否 | 与此 token 计数关联的模态。 可选值： `MODALITY_UNSPECIFIED`：未指定模态。 `TEXT`：纯文本。 `IMAGE`：图像。 `VIDEO`：视频。 `AUDIO`：音频。 `DOCUMENT`：文档，例如 PDF。 |
| `promptTokenDetails.tokenCount` | `integer` | 否 | token 数。 |
