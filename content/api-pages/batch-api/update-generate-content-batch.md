---
title: 更新内容批处理
description: 更新一批用于批处理的 GenerateContent 请求。
updated: 2026-12-11
---

`PATCH` `https://generativelanguage.googleapis.com/v1beta/batches/{generateContentBatch}:updateGenerateContentBatch`

更新一批用于批处理的 GenerateContent 请求。


## 请求参数  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `generateContentBatch` | `string` | 是 | 批处理 ID。构成资源名称 `batches/{generateContentBatch}`。 |
| `updateMask` | `string` | 否 | 可选。要更新的字段列表。 |


## 请求体  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 用于生成补全的 `Model` 的名称。格式：`models/{model}`。 |
| `displayName` | `string` | 是 | 此批处理的用户自定义名称。 |
| `inputConfig` | `InputConfig` | 是 | 执行批处理的实例的输入配置。 |
| `inputConfig.source` | `Union type` | 是 | 输入的来源。联合字段 `source` 只能是以下之一： |
| `inputConfig.source.fileName` | `string` | 否 | 包含输入请求的 `File` 的名称。 |
| `inputConfig.source.requests` | `InlinedRequests` | 否 | 要在批处理中处理的请求。 |
| `inputConfig.source.requests.requests` | `InlinedRequest array` | 是 | 要在批处理中处理的请求。 |
| `inputConfig.source.requests.requests.request` | `GenerateContentRequest` | 是 | 要在批处理中处理的请求。 |
| `inputConfig.source.requests.requests.request.model` | `string` | 是 | 用于生成补全的 `Model` 的名称。格式：`models/{model}`。 |
| `inputConfig.source.requests.requests.request.contents` | `Content array` | 是 | 与模型当前对话的内容。对于单轮查询，这是单个实例。对于[对话](/docs/text-generation#multi-turn-conversations)等多轮查询，这是一个重复字段，包含对话历史和最新请求。 |
| `inputConfig.source.requests.requests.request.contents.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各部分可以具有不同的 MIME 类型。 |
| `inputConfig.source.requests.requests.request.contents.parts.data` | `Union type` | 否 | 联合字段 `data` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.data.text` | `string` | 否 | 内联文本。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的类型的示例：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用程序：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作 blob 引用标识符。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，包含表示 `FunctionDeclaration.name` 的字符串及参数及其值。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行 `function_call` 并返回带有匹配 `id` 的响应。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串以及包含函数任何输出的结构化 JSON 对象，用作模型的上下文。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别是，如果函数调用执行失败，响应可以包含 "error" 键以向模型返回错误详情。可以通过使用包含单个 "$ref" 键的子对象来包含多媒体，该键的值为保存多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。请参阅[多模态函数响应](/docs/function-calling#multimodal)。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各部分可以具有不同的 IANA MIME 类型。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分 blob，并从 `FunctionResponse.response` 引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而将函数调用转变为生成器。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。若设为 false，将来的响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False`，以表示函数调用已结束。这可能仍会触发模型生成。为避免触发生成并结束函数调用，还需将 `scheduling` 设置为 `SILENT`。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应在对话中的调度方式。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。默认为 WHEN_IDLE。可选值：`SCHEDULING_UNSPECIFIED`：此值未使用。`SILENT`：仅将结果添加到对话上下文，不打断或触发生成。`WHEN_IDLE`：将结果添加到对话上下文，并在不打断进行中生成的情况下提示生成输出。`INTERRUPT`：将结果添加到对话上下文，打断进行中的生成并提示生成输出。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.executableCode` | `ExecutableCode` | 否 | 模型生成的、用于执行的代码。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值：`LANGUAGE_UNSPECIFIED`：未指定语言。此值不应使用。`PYTHON`：Python >= 3.10，可用 numpy 和 simpy。Python 是默认语言。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器将返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值：`OUTCOME_UNSPECIFIED`：未指定状态。此值不应使用。`OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如有）。`OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如有）。`OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所对应的 `ExecutableCode` 部分的标识符。仅在相应的 `ExecutableCode` 具有 id 时才填充。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。当代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall` | `ToolCall` | 否 | 服务器端工具调用。当模型预测应执行服务器端的工具调用时填充此字段。客户端应将此消息回传给 API。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器将返回带有匹配 `id` 的工具响应。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolResponse` | `ToolResponse` | 否 | 服务器端 `ToolCall` 执行的输出。客户端用执行相应 `ToolCall` 的结果填充此字段。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 匹配。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所对应的工具调用的标识符。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.contents.parts.thought` | `boolean` | 否 | 可选。指示该部分是否是模型的思考内容。 |
| `inputConfig.source.requests.requests.request.contents.parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，以便在后续请求中复用。 |
| `inputConfig.source.requests.requests.request.contents.parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪额外信息。例如，它可以是 Part 来源的文件/源名称，或复用多个 Part 流的方式。 |
| `inputConfig.source.requests.requests.request.contents.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.contents.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.contents.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转写。仅当此 Part 包含音频数据时才设置。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.text` | `string` | 是 | 此音频片段的转写文本。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。在设置了说话人分离时存在。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的词级转写和时间信息。在设置了 word_timestamp 时存在。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分、用于自定义其朗读或合成方式的元数据，例如指定说话人身份或说话风格。 |
| `inputConfig.source.requests.requests.request.contents.parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `inputConfig.source.requests.requests.request.contents.parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `inputConfig.source.requests.requests.request.contents.parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的部分有效。 |
| `inputConfig.source.requests.requests.request.contents.parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用此图像。可选值：`REFERENCE_TYPE_UNSPECIFIED`：默认值。未为图像分配蒙版编辑角色。`BASE_IMAGE`：要编辑的图像；蒙版应用于该图像。每回合最多一个。如果没有标记任何图像，模型会选择要编辑的图像。`MASK`：基础图像上的蒙版。白色像素标记要编辑的区域。每次蒙版编辑恰好一个；必须与基础图像的尺寸匹配。 |
| `inputConfig.source.requests.requests.request.contents.role` | `string` | 否 | 可选。内容的生成方。必须为 'user' 或 'model'。对多轮对话很有用，否则可以留空或未设置。 |
| `inputConfig.source.requests.requests.request.systemInstruction` | `Content` | 否 | 可选。开发者设置的[系统指令](/docs/text-generation#system-instructions)。目前仅支持文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各部分可以具有不同的 MIME 类型。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data` | `Union type` | 否 | 联合字段 `data` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.text` | `string` | 否 | 内联文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的类型的示例：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用程序：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作 blob 引用标识符。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，包含表示 `FunctionDeclaration.name` 的字符串及参数及其值。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行 `function_call` 并返回带有匹配 `id` 的响应。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串以及包含函数任何输出的结构化 JSON 对象，用作模型的上下文。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别是，如果函数调用执行失败，响应可以包含 "error" 键以向模型返回错误详情。可以通过使用包含单个 "$ref" 键的子对象来包含多媒体，该键的值为保存多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。请参阅[多模态函数响应](/docs/function-calling#multimodal)。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各部分可以具有不同的 IANA MIME 类型。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分 blob，并从 `FunctionResponse.response` 引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而将函数调用转变为生成器。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。若设为 false，将来的响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False`，以表示函数调用已结束。这可能仍会触发模型生成。为避免触发生成并结束函数调用，还需将 `scheduling` 设置为 `SILENT`。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应在对话中的调度方式。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。默认为 WHEN_IDLE。可选值：`SCHEDULING_UNSPECIFIED`：此值未使用。`SILENT`：仅将结果添加到对话上下文，不打断或触发生成。`WHEN_IDLE`：将结果添加到对话上下文，并在不打断进行中生成的情况下提示生成输出。`INTERRUPT`：将结果添加到对话上下文，打断进行中的生成并提示生成输出。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.executableCode` | `ExecutableCode` | 否 | 模型生成的、用于执行的代码。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值：`LANGUAGE_UNSPECIFIED`：未指定语言。此值不应使用。`PYTHON`：Python >= 3.10，可用 numpy 和 simpy。Python 是默认语言。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器将返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值：`OUTCOME_UNSPECIFIED`：未指定状态。此值不应使用。`OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如有）。`OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如有）。`OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所对应的 `ExecutableCode` 部分的标识符。仅在相应的 `ExecutableCode` 具有 id 时才填充。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。当代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall` | `ToolCall` | 否 | 服务器端工具调用。当模型预测应执行服务器端的工具调用时填充此字段。客户端应将此消息回传给 API。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器将返回带有匹配 `id` 的工具响应。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolResponse` | `ToolResponse` | 否 | 服务器端 `ToolCall` 执行的输出。客户端用执行相应 `ToolCall` 的结果填充此字段。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 匹配。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所对应的工具调用的标识符。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.thought` | `boolean` | 否 | 可选。指示该部分是否是模型的思考内容。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，以便在后续请求中复用。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪额外信息。例如，它可以是 Part 来源的文件/源名称，或复用多个 Part 流的方式。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转写。仅当此 Part 包含音频数据时才设置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.text` | `string` | 是 | 此音频片段的转写文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。在设置了说话人分离时存在。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的词级转写和时间信息。在设置了 word_timestamp 时存在。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分、用于自定义其朗读或合成方式的元数据，例如指定说话人身份或说话风格。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的部分有效。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用此图像。可选值：`REFERENCE_TYPE_UNSPECIFIED`：默认值。未为图像分配蒙版编辑角色。`BASE_IMAGE`：要编辑的图像；蒙版应用于该图像。每回合最多一个。如果没有标记任何图像，模型会选择要编辑的图像。`MASK`：基础图像上的蒙版。白色像素标记要编辑的区域。每次蒙版编辑恰好一个；必须与基础图像的尺寸匹配。 |
| `inputConfig.source.requests.requests.request.systemInstruction.role` | `string` | 否 | 可选。内容的生成方。必须为 'user' 或 'model'。对多轮对话很有用，否则可以留空或未设置。 |
| `inputConfig.source.requests.requests.request.tools` | `Tool array` | 否 | 可选。`Model` 可用于生成下一个响应的 `Tools` 列表。`Tool` 是一段代码，使系统能够与外部系统交互，以在 `Model` 的知识和范围之外执行一个或多个操作。支持的 `Tool` 包括 `Function` 和 `code_execution`。请参阅[函数调用](/docs/function-calling)和[代码执行](/docs/code-execution)指南了解更多信息。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations` | `FunctionDeclaration array` | 否 | 可选。可供模型用于函数调用的 `FunctionDeclarations` 列表。模型或系统不会执行该函数。相反，定义的函数可能会作为 FunctionCall 返回给客户端并附带参数以便执行。模型可能决定通过填充响应中的 FunctionCall 来调用这些函数的子集。下一个对话回合可能包含 Content.role 为 "function" 的 FunctionResponse，作为下一个模型回合的生成上下文。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.name` | `string` | 是 | 函数名称。必须为 a-z、A-Z、0-9，或包含下划线、冒号、点和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.description` | `string` | 是 | 函数的简要说明。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters` | `Schema` | 否 | 可选。描述此函数的参数。对应 Open API 3.03 Parameter Object：键（字符串）：参数名称。参数名称区分大小写。值（Schema）：定义参数所用类型的 Schema。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.type` | `Type` | 是 | 数据类型。可选值：`TYPE_UNSPECIFIED`：未指定，不应使用。`STRING`：字符串类型。`NUMBER`：数字类型。`INTEGER`：整数类型。`BOOLEAN`：布尔类型。`ARRAY`：数组类型。`OBJECT`：对象类型。`NULL`：空类型。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.format` | `string` | 否 | 可选。数据的格式。允许任何值，但大多数值不会触发任何特殊功能。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.title` | `string` | 否 | 可选。架构的标题。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.description` | `string` | 否 | 可选。参数的简要说明。可以包含用法示例。参数说明可以格式化为 Markdown。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.nullable` | `boolean` | 否 | 可选。指示该值是否可以为 null。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.enum` | `string array` | 否 | 可选。Type.STRING 元素在 enum 格式下的可能值。例如，我们可以定义一个枚举 Direction 为：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.items` | `Schema` | 否 | 可选。Type.ARRAY 元素的架构。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.maxItems` | `string` | 否 | 可选。Type.ARRAY 元素的最大数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.minItems` | `string` | 否 | 可选。Type.ARRAY 元素的最小数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.minProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最小数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.maxProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最大数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.minimum` | `number` | 否 | 可选。TYPE INTEGER 和 NUMBER 的架构字段 Type.INTEGER 和 Type.NUMBER 的最小值 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.maximum` | `number` | 否 | 可选。Type.INTEGER 和 Type.NUMBER 的最大值 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.minLength` | `string` | 否 | 可选。TYPE STRING 的架构字段 Type.STRING 的最小长度 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于将字符串限制为正则表达式。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.example` | `object` | 否 | 可选。对象的示例。仅在对象为根时填充。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.anyOf` | `Schema array` | 否 | 可选。该值应根据列表中的任何一个（或多个）子架构进行校验。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 open api 规范中的标准字段。用于确定响应中属性的顺序。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.default` | `object` | 否 | 可选。字段的默认值。根据 JSON Schema，此字段旨在供文档生成器使用，不影响校验。因此此处包含它但会忽略它，以便发送带 `default` 字段的架构的开发者不会收到未知字段错误。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parametersJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述函数的参数。该架构必须描述一个对象，其属性为函数的参数。例如：`{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` 此字段与 `parameters` 互斥。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response` | `Schema` | 否 | 可选。以 JSON Schema 格式描述此函数的输出。反映 Open API 3.03 响应对象。Schema 定义函数响应值所用的类型。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.type` | `Type` | 是 | 数据类型。可选值：`TYPE_UNSPECIFIED`：未指定，不应使用。`STRING`：字符串类型。`NUMBER`：数字类型。`INTEGER`：整数类型。`BOOLEAN`：布尔类型。`ARRAY`：数组类型。`OBJECT`：对象类型。`NULL`：空类型。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.format` | `string` | 否 | 可选。数据的格式。允许任何值，但大多数值不会触发任何特殊功能。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.title` | `string` | 否 | 可选。架构的标题。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.description` | `string` | 否 | 可选。参数的简要说明。可以包含用法示例。参数说明可以格式化为 Markdown。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.nullable` | `boolean` | 否 | 可选。指示该值是否可以为 null。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.enum` | `string array` | 否 | 可选。Type.STRING 元素在 enum 格式下的可能值。例如，我们可以定义一个枚举 Direction 为：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.items` | `Schema` | 否 | 可选。Type.ARRAY 元素的架构。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.maxItems` | `string` | 否 | 可选。Type.ARRAY 元素的最大数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.minItems` | `string` | 否 | 可选。Type.ARRAY 元素的最小数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.minProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最小数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.maxProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最大数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.minimum` | `number` | 否 | 可选。TYPE INTEGER 和 NUMBER 的架构字段 Type.INTEGER 和 Type.NUMBER 的最小值 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.maximum` | `number` | 否 | 可选。Type.INTEGER 和 Type.NUMBER 的最大值 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.minLength` | `string` | 否 | 可选。TYPE STRING 的架构字段 Type.STRING 的最小长度 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于将字符串限制为正则表达式。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.example` | `object` | 否 | 可选。对象的示例。仅在对象为根时填充。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.anyOf` | `Schema array` | 否 | 可选。该值应根据列表中的任何一个（或多个）子架构进行校验。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 open api 规范中的标准字段。用于确定响应中属性的顺序。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.default` | `object` | 否 | 可选。字段的默认值。根据 JSON Schema，此字段旨在供文档生成器使用，不影响校验。因此此处包含它但会忽略它，以便发送带 `default` 字段的架构的开发者不会收到未知字段错误。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.responseJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述此函数的输出。架构指定的值即为函数的响应值。此字段与 `response` 互斥。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.behavior` | `string enum` | 否 | 可选。指定函数的 Behavior。目前仅由 BidiGenerateContent 方法支持。可选值：`UNSPECIFIED`：此值未使用。`BLOCKING`：若设置，系统将等待收到函数响应后再继续对话。`NON_BLOCKING`：若设置，系统不会等待收到函数响应，而是在维护用户与模型之间对话的同时，尝试在函数响应可用时处理它们。 |
| `inputConfig.source.requests.requests.request.tools.googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | 可选。由 Google 搜索提供支持的检索工具。 |
| `inputConfig.source.requests.requests.request.tools.googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | 指定给定源的动态检索配置。 |
| `inputConfig.source.requests.requests.request.tools.googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | 动态检索中要使用的预测器模式。可选值：`MODE_UNSPECIFIED`：始终触发检索。`MODE_DYNAMIC`：仅在系统认为必要时运行检索。 |
| `inputConfig.source.requests.requests.request.tools.googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | 动态检索中使用的阈值。若未设置，使用系统默认值。 |
| `inputConfig.source.requests.requests.request.tools.codeExecution` | `CodeExecution` | 否 | 可选。使模型能够在生成过程中执行代码。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch` | `GoogleSearch` | 否 | 可选。GoogleSearch 工具类型。用于在 Model 中支持 Google 搜索的工具。由 Google 提供支持。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.timeRangeFilter` | `Interval` | 否 | 可选。将搜索结果过滤到特定时间范围。如果客户设置了开始时间，则必须设置结束时间（反之亦然）。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.timeRangeFilter.startTime` | `string` | 否 | 可选。区间的包含起始时间。若指定，匹配此区间的时间戳必须等于或晚于开始时间。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.timeRangeFilter.endTime` | `string` | 否 | 可选。区间的排除结束时间。若指定，匹配此区间的时间戳必须早于结束时间。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.searchTypes` | `SearchTypes` | 否 | 可选。要启用的搜索类型集合。若未设置，默认启用网页搜索。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | 可选。启用网页搜索。仅返回文本结果。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | 可选。启用图像搜索。返回图像字节。 |
| `inputConfig.source.requests.requests.request.tools.computerUse` | `ComputerUse` | 否 | 可选。用于支持模型直接与计算机交互的工具。若启用，会自动填充计算机使用专用的函数声明。 |
| `inputConfig.source.requests.requests.request.tools.computerUse.environment` | `string enum` | 是 | 所操作的环境。可选值：`ENVIRONMENT_UNSPECIFIED`：默认为浏览器。`ENVIRONMENT_BROWSER`：在 Web 浏览器中操作。`ENVIRONMENT_MOBILE`：在移动环境中操作。`ENVIRONMENT_DESKTOP`：在桌面环境中操作。 |
| `inputConfig.source.requests.requests.request.tools.computerUse.excludedPredefinedFunctions` | `string array` | 否 | 可选。默认情况下，预定义函数会包含在最终模型调用中。其中一些可以显式排除在自动包含之外。这可以有两个目的：1. 使用更受限/不同的操作空间。2. 改进预定义函数的定义/指令。 |
| `inputConfig.source.requests.requests.request.tools.computerUse.enablePromptInjectionDetection` | `boolean` | 否 | 可选。是否在计算机使用请求上启用提示注入检测检查。 |
| `inputConfig.source.requests.requests.request.tools.computerUse.disabledSafetyPolicies` | `string enum array` | 否 | 可选。计算机使用中禁用的安全策略。可选值：`SAFETY_POLICY_UNSPECIFIED`：未指定安全策略。`FINANCIAL_TRANSACTIONS`：金融交易安全策略。`SENSITIVE_DATA_MODIFICATION`：敏感数据修改安全策略。`COMMUNICATION_TOOL`：通信工具安全策略（例如 Gmail、Chat、Meet）。`ACCOUNT_CREATION`：账户创建安全策略。`DATA_MODIFICATION`：数据修改安全策略。`USER_CONSENT_MANAGEMENT`：用户同意管理安全策略。`LEGAL_TERMS_AND_AGREEMENTS`：法律条款和协议安全策略。 |
| `inputConfig.source.requests.requests.request.tools.urlContext` | `UrlContext` | 否 | 可选。用于支持 URL 上下文检索的工具。 |
| `inputConfig.source.requests.requests.request.tools.fileSearch` | `FileSearch` | 否 | 可选。FileSearch 工具类型。用于从语义检索语料库中检索知识的工具。 |
| `inputConfig.source.requests.requests.request.tools.fileSearch.fileSearchStoreNames` | `string array` | 是 | 要从中检索的 file_search_stores 名称。例如：`fileSearchStores/my-file-search-store-123` |
| `inputConfig.source.requests.requests.request.tools.fileSearch.topK` | `integer` | 否 | 可选。要检索的语义检索分块数量。 |
| `inputConfig.source.requests.requests.request.tools.fileSearch.metadataFilter` | `string` | 否 | 可选。应用于语义检索文档和分块的元数据过滤器。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers` | `McpServer array` | 否 | 可选。要连接的 MCP 服务器。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport` | `Union type` | 否 | 用于连接到 MCPServer 的传输方式。联合字段 `transport` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | 可流式传输 HTTP 请求和响应的传输方式。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | MCPServer 端点的完整 URL。例如："https://api.example.com/mcp" |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | 可选：认证标头、超时等字段（如需要）。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | 常规操作的 HTTP 超时。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | SSE 读取操作的超时。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | 传输关闭时是否关闭客户端会话。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.name` | `string` | 否 | MCPServer 的名称。 |
| `inputConfig.source.requests.requests.request.tools.googleMaps` | `GoogleMaps` | 否 | 可选。允许使用与用户查询相关的地理空间上下文为模型响应提供依据的工具。 |
| `inputConfig.source.requests.requests.request.tools.googleMaps.enableWidget` | `boolean` | 否 | 可选。是否在响应的 GroundingMetadata 中返回 widget context token。开发者可以使用 widget context token 渲染 Google 地图小组件，其中包含与模型在响应中引用的地点相关的地理空间上下文。 |
| `inputConfig.source.requests.requests.request.toolConfig` | `ToolConfig` | 否 | 可选。请求中指定的任何 `Tool` 的工具配置。有关用法示例，请参阅[函数调用指南](/docs/function-calling#function_calling_modes)。 |
| `inputConfig.source.requests.requests.request.toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | 可选。函数调用配置。 |
| `inputConfig.source.requests.requests.request.toolConfig.functionCallingConfig.mode` | `string enum` | 否 | 可选。指定函数调用的执行模式。如果未指定，默认值将设置为 AUTO。可选值： `MODE_UNSPECIFIED`: 未指定函数调用模式。不应使用此值。 `AUTO`: 默认模型行为，模型决定预测函数调用还是自然语言响应。 `ANY`: 模型被约束为始终只预测函数调用。如果设置了 "allowed_function_names"，则预测的函数调用将限于 "allowed_function_names" 中的任意一个，否则预测的函数调用将是所提供的 "function_declarations" 中的任意一个。 `NONE`: 模型不会预测任何函数调用。模型行为与不传递任何函数声明时相同。 `VALIDATED`: 模型决定预测函数调用还是自然语言响应，但会使用约束解码验证函数调用。如果设置了 "allowed_function_names"，则预测的函数调用将限于 "allowed_function_names" 中的任意一个，否则预测的函数调用将是所提供的 "function_declarations" 中的任意一个。 |
| `inputConfig.source.requests.requests.request.toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | 可选。一组函数名称，提供后将限制模型可调用的函数。仅当模式为 ANY 或 VALIDATED 时才应设置此项。函数名称应与 [FunctionDeclaration.name] 匹配。设置后，模型将仅从允许的函数名称中预测函数调用。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | 可选。检索配置。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | 可选。用户的位置。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | 纬度（单位：度）。必须在 [-90.0, +90.0] 范围内。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | 经度（单位：度）。必须在 [-180.0, +180.0] 范围内。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig.languageCode` | `string` | 否 | 可选。用户的语言代码。内容使用的语言代码。请使用 [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 定义的语言标签。 |
| `inputConfig.source.requests.requests.request.toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | 可选。如果为 true，API 响应将在 `Content` 消息中包含服务器端的工具调用和响应。这使客户端能够观察服务器的工具交互。 |
| `inputConfig.source.requests.requests.request.safetySettings` | `SafetySetting array` | 否 | 可选。用于阻止不安全内容的唯一 `SafetySetting` 实例列表。这将对 `GenerateContentRequest.contents` 和 `GenerateContentResponse.candidates` 强制执行。每种 `SafetyCategory` 类型不应有多个设置。API 将阻止任何未达到这些设置所设阈值的内容和响应。此列表会覆盖 safety_settings 中为每种 `SafetyCategory` 指定的默认设置。如果列表中未提供针对给定 `SafetyCategory` 的 `SafetySetting`，API 将使用该类别的默认安全设置。支持的有害类别包括 HARM_CATEGORY_HATE_SPEECH、HARM_CATEGORY_SEXUALLY_EXPLICIT、HARM_CATEGORY_DANGEROUS_CONTENT、HARM_CATEGORY_HARASSMENT、HARM_CATEGORY_CIVIC_INTEGRITY、HARM_CATEGORY_JAILBREAK。有关可用安全设置的详细信息，请参阅[指南](/docs/safety-settings)。另请参阅[安全指南](/docs/safety-guidance)，了解如何将安全考量纳入你的 AI 应用。 |
| `inputConfig.source.requests.requests.request.safetySettings.category` | `HarmCategory` | 是 | 此设置的类别。可选值： `HARM_CATEGORY_UNSPECIFIED`: 类别未指定。 `HARM_CATEGORY_HARASSMENT`: **Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - 仇恨言论和内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - 色情内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`: **Gemini** - 试图绕过或破坏模型安全准则的提示（越狱尝试）。 |
| `inputConfig.source.requests.requests.request.safetySettings.threshold` | `string enum` | 是 | 控制阻止有害内容的概率阈值。可选值： `HARM_BLOCK_THRESHOLD_UNSPECIFIED`: 阈值未指定。 `BLOCK_LOW_AND_ABOVE`: 将允许 NEGLIGIBLE 的内容。 `BLOCK_MEDIUM_AND_ABOVE`: 将允许 NEGLIGIBLE 和 LOW 的内容。 `BLOCK_ONLY_HIGH`: 将允许 NEGLIGIBLE、LOW 和 MEDIUM 的内容。 `BLOCK_NONE`: 将允许所有内容。 `OFF`: 关闭安全过滤器。 |
| `inputConfig.source.requests.requests.request.generationConfig` | `GenerationConfig` | 否 | 可选。模型生成和输出的配置选项。 |
| `inputConfig.source.requests.requests.request.generationConfig.candidateCount` | `integer` | 否 | 可选。要返回的生成响应数量。若未设置，默认为 1。请注意，这在上代模型（Gemini 1.0 系列）上不起作用。 |
| `inputConfig.source.requests.requests.request.generationConfig.stopSequences` | `string array` | 否 | 可选。用于停止输出生成的字符序列集合（最多 5 个）。若指定，API 将在首次出现某个 `stop_sequence` 时停止。停止序列不会包含在响应中。 |
| `inputConfig.source.requests.requests.request.generationConfig.maxOutputTokens` | `integer` | 否 | 可选。响应候选中包含的最大 token 数。注意：默认值因模型而异，请参见 `getModel` 函数返回的 `Model` 的 `Model.output_token_limit` 属性。 |
| `inputConfig.source.requests.requests.request.generationConfig.temperature` | `number` | 否 | 可选。控制输出的随机性。注意：默认值因模型而异，请参见 `getModel` 函数返回的 `Model` 的 `Model.temperature` 属性。取值范围为 [0.0, 2.0]。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `inputConfig.source.requests.requests.request.generationConfig.topP` | `number` | 否 | 可选。采样时考虑 token 的最大累积概率。模型使用 Top-k 与 Top-p（核）采样相结合的方式。Token 按其分配的概率排序，因此只考虑最可能的 token。Top-k 采样直接限制要考虑的最大 token 数，而核采样基于累积概率限制 token 数。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示模型不应用 top-k 采样，也不允许在请求中设置 `top_k`。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `inputConfig.source.requests.requests.request.generationConfig.topK` | `integer` | 否 | 可选。采样时要考虑的最大 token 数。Gemini 模型使用 Top-p（核）采样或 Top-k 与核采样的组合。Top-k 采样考虑最可能的 `top_k` 个 token 集合。使用核采样的模型不允许设置 top_k。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示模型不应用 top-k 采样，也不允许在请求中设置 `top_k`。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `inputConfig.source.requests.requests.request.generationConfig.seed` | `integer` | 否 | 可选。解码使用的种子。若未设置，请求将使用随机生成的种子。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseMimeType` | `string` | 否 | 可选。所生成候选文本的 MIME 类型。支持的 MIME 类型包括：`text/plain`：（默认）文本输出。`application/json`：响应候选中返回 JSON 响应。`text/x.enum`：响应候选中以字符串形式返回 ENUM。有关所有支持的文本 MIME 类型列表，请参阅[文档](/docs/file-input-methods#text-file-types)。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseJsonSchema` | `object` | 否 | 可选。内部细节。请使用 `responseJsonSchema` 而非此字段。 |
| `inputConfig.source.requests.requests.request.generationConfig.presencePenalty` | `number` | 否 | 可选。如果下一个 token 已在响应中出现过，则对其 logprobs 施加存在惩罚。此惩罚为二元开关，与 token 使用次数（第一次之后）无关。如需随每次使用而递增的惩罚，请使用 frequency_penalty。正惩罚会抑制使用响应中已出现过的 token，从而扩大词汇量。负惩罚会鼓励使用响应中已出现过的 token，从而缩小词汇量。 |
| `inputConfig.source.requests.requests.request.generationConfig.frequencyPenalty` | `number` | 否 | 可选。对下一个 token 的 logprobs 施加频率惩罚，惩罚值乘以该 token 目前已在响应中出现的次数。正惩罚会抑制使用已出现过的 token，抑制程度与使用次数成正比：某个 token 使用得越多，模型再次使用该 token 就越困难，从而扩大响应的词汇范围。注意：*负*惩罚会鼓励模型重复使用 token，程度与使用次数成正比。较小的负值会缩小响应的词汇范围。较大的负值会导致模型开始重复某个常见 token，直到达到 max_output_tokens 上限。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseLogprobs` | `boolean` | 否 | 可选。若为 true，则在响应中导出 logprobs 结果。 |
| `inputConfig.source.requests.requests.request.generationConfig.logprobs` | `integer` | 否 | 可选。仅在 response_logprobs=True 时有效。此字段设置每个解码步骤在 Candidate.logprobs_result 中返回的 top logprobs 数量（包括所选候选）。该数值必须在 [0, 20] 范围内。 |
| `inputConfig.source.requests.requests.request.generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | 可选。启用增强的公民类回答。并非所有模型都提供此功能。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseModalities` | `string enum array` | 否 | 可选。请求的响应模态。表示模型可以返回且响应中应包含的模态集合。这与响应的模态完全匹配。一个模型可能有多种受支持的模态组合。如果请求的模态与任何受支持的组合都不匹配，将返回错误。空列表等同于仅请求文本。可选值：`MODALITY_UNSPECIFIED`：默认值。`TEXT`：表示模型应返回文本。`IMAGE`：表示模型应返回图像。`AUDIO`：表示模型应返回音频。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig` | `SpeechConfig` | 否 | 可选。语音生成配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | 单语音输出时的配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | 可选。多说话人设置的配置。它与 voice_config 字段互斥。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | 所有启用的说话人语音。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | 要使用的说话人名称。应与提示中的名称一致。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | 要使用的语音配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.languageCode` | `string` | 否 | 可选。用户为应用配置的 IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 语言代码。用于语音识别和合成。有效值包括：`de-DE`、`en-AU`、`en-GB`、`en-IN`、`en-US`、`es-US`、`fr-FR`、`hi-IN`、`pt-BR`、`ar-XA`、`es-ES`、`fr-CA`、`id-ID`、`it-IT`、`ja-JP`、`tr-TR`、`vi-VN`、`bn-IN`、`gu-IN`、`kn-IN`、`ml-IN`、`mr-IN`、`ta-IN`、`te-IN`、`nl-NL`、`ko-KR`、`cmn-CN`、`pl-PL`、`ru-RU` 和 `th-TH`。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.textNormalization` | `string enum` | 否 | 可选。控制语音合成前的文本规范化。可选值：`TEXT_NORMALIZATION_UNSPECIFIED`：未指定文本规范化模式。默认为 `AUTO`。`AUTO`：根据模型和语音模式自动决定是否应用文本规范化。`ENABLED`：对数字、货币、日期和单位启用文本规范化。`DISABLED`：对已规范化或拼音输入禁用文本规范化。 |
| `inputConfig.source.requests.requests.request.generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | 可选。思考功能配置。对不支持思考的模型设置此字段将返回错误。 |
| `inputConfig.source.requests.requests.request.generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | 指示是否在响应中包含思考内容。若为 true，仅在思考内容可用时返回。 |
| `inputConfig.source.requests.requests.request.generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | 模型应生成的思考 token 数。 |
| `inputConfig.source.requests.requests.request.generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | 可选。控制模型在生成响应前内部推理过程的最大深度。默认值取决于模型。详情请参阅[思考级别指南](/docs/thinking#thinking-levels)。建议用于 Gemini 3 或更高版本的模型。对更早的模型使用会报错。可选值：`THINKING_LEVEL_UNSPECIFIED`：默认值。`MINIMAL`：极少或无思考。`LOW`：低思考级别。`MEDIUM`：中等思考级别。`HIGH`：高思考级别。`XHIGH`：超高思考级别。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig` | `ImageConfig` | 否 | 可选。图像生成配置。对不支持这些配置选项的模型设置此字段将返回错误。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig.aspectRatio` | `string` | 否 | 可选。要生成图像的宽高比。支持的宽高比：`1:1`、`1:4`、`4:1`、`1:8`、`8:1`、`2:3`、`3:2`、`3:4`、`4:3`、`4:5`、`5:4`、`9:16`、`16:9` 或 `21:9`。若未指定，模型将根据提供的任何参考图像选择默认宽高比。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig.imageSize` | `string` | 否 | 可选。指定生成图像的尺寸。支持的值为 `512`、`1K`、`2K`、`4K`。若未指定，模型将使用默认值 `1K`。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig.background` | `string enum` | 否 | 可选。生成图像的背景透明度模式。可选值：`BACKGROUND_UNSPECIFIED`：默认值。视为 `AUTO`。`AUTO`：模型根据提示自动决定背景是透明还是不透明。在输出 MIME 类型为 `image/png`、`image/jpeg` 或未设置时支持（未设置时，透明图像以 `image/png` 返回，不透明图像以 `image/jpeg` 返回）。`TRANSPARENT`：生成带透明背景的图像。在输出 MIME 类型为 `image/png` 或未设置时支持（未设置时返回 `image/png`）；当输出 MIME 类型为 `image/jpeg` 时会失败并返回 `INVALID_ARGUMENT`。`OPAQUE`：生成带不透明背景的图像。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig.task` | `string enum` | 否 | 可选。可选的图像任务。若未设置，模型根据提示和输入图像决定要执行的操作。可选值：`TASK_UNSPECIFIED`：模型根据提示和输入图像决定要执行的操作。`UPSCALE`：将输入图像放大到 `image_size`，不改变其内容。按输入顺序为每张输入图像返回一张图像。`SVG_LAYERING`：以分离的 SVG 图层形式生成图像。 |
| `inputConfig.source.requests.requests.request.generationConfig.mediaResolution` | `string enum` | 否 | 可选。若指定，将使用指定的媒体分辨率。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低（64 个 token）。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中（256 个 token）。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高（带缩放重构图，256 个 token）。 |
| `inputConfig.source.requests.requests.request.generationConfig.enableAffectiveDialog` | `boolean` | 否 | 可选。若启用，模型将检测情绪并相应调整回复。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | 可选。响应输出格式配置。允许以扁平结构按模态（文本、音频、图像）指定输出配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | 可选。文本输出格式配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | 可选。文本输出的 MIME 类型。可选值：`MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。`APPLICATION_JSON`：JSON 输出格式。`TEXT_PLAIN`：纯文本输出格式。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.text.schema` | `object` | 否 | 可选。输出应遵循的 JSON 架构。仅当 mime_type 为 APPLICATION_JSON 时适用。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | 可选。音频输出格式配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | 可选。音频输出的 MIME 类型。可选值：`MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。`AUDIO_MP3`：MP3 音频格式。`AUDIO_OGG_OPUS`：OGG Opus 音频格式。`AUDIO_L16`：原始 PCM（L16）音频格式。`AUDIO_WAV`：WAV 音频格式。`AUDIO_ALAW`：A-law 音频格式。`AUDIO_MULAW`：Mu-law 音频格式。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | 可选。音频输出的传输模式。可选值：`DELIVERY_UNSPECIFIED`：默认值。此值未使用。`INLINE`：音频数据内联返回在响应中。`URI`：音频数据以 URI 形式返回。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | 可选。采样率（Hz）。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | 可选。比特率（bps）。仅适用于压缩格式（MP3、Opus）。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | 可选。图像输出格式配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | 可选。图像输出的 MIME 类型。可选值：`MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。`IMAGE_JPEG`：JPEG 图像格式。`IMAGE_PNG`：PNG 图像格式。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image.delivery` | `string enum` | 否 | 可选。图像输出的传输模式。可选值：`DELIVERY_UNSPECIFIED`：默认值。此值未使用。`INLINE`：图像数据内联返回在响应中。`URI`：图像数据以 URI 形式返回。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | 可选。图像输出的宽高比。可选值：`ASPECT_RATIO_UNSPECIFIED`：默认值。此值未使用。`ASPECT_RATIO_ONE_BY_ONE`：1:1 宽高比。`ASPECT_RATIO_TWO_BY_THREE`：2:3 宽高比。`ASPECT_RATIO_THREE_BY_TWO`：3:2 宽高比。`ASPECT_RATIO_THREE_BY_FOUR`：3:4 宽高比。`ASPECT_RATIO_FOUR_BY_THREE`：4:3 宽高比。`ASPECT_RATIO_FOUR_BY_FIVE`：4:5 宽高比。`ASPECT_RATIO_FIVE_BY_FOUR`：5:4 宽高比。`ASPECT_RATIO_NINE_BY_SIXTEEN`：9:16 宽高比。`ASPECT_RATIO_SIXTEEN_BY_NINE`：16:9 宽高比。`ASPECT_RATIO_TWENTY_ONE_BY_NINE`：21:9 宽高比。`ASPECT_RATIO_ONE_BY_EIGHT`：1:8 宽高比。`ASPECT_RATIO_EIGHT_BY_ONE`：8:1 宽高比。`ASPECT_RATIO_ONE_BY_FOUR`：1:4 宽高比。`ASPECT_RATIO_FOUR_BY_ONE`：4:1 宽高比。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | 可选。图像输出的尺寸。可选值：`IMAGE_SIZE_UNSPECIFIED`：默认值。此值未使用。`IMAGE_SIZE_FIVE_TWELVE`：512px 图像尺寸。`IMAGE_SIZE_ONE_K`：1K 图像尺寸。`IMAGE_SIZE_TWO_K`：2K 图像尺寸。`IMAGE_SIZE_FOUR_K`：4K 图像尺寸。 |
| `inputConfig.source.requests.requests.request.generationConfig.translationConfig` | `TranslationConfig` | 否 | 可选。实时语音到语音翻译配置。仅由 Live API（通过 WebSocket 的 `BidiGenerateContent` / `BidiGenerateContentConstrained`）配合 `gemini-4-live-translate` 等 Live Translate 模型支持。不支持一元 `generateContent`、`streamGenerateContent` 或 Batch API。 |
| `inputConfig.source.requests.requests.request.generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | 翻译的目标语言。支持的值为 BCP-47 语言代码（例如 "en"、"es"、"fr"）。 |
| `inputConfig.source.requests.requests.request.generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | 可选。若为 true，当目标语言被说出时模型将生成音频，本质上即复述输入。若为 false，则不会为目标语言生成音频。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | 可选。音频转录（语音识别）配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中出现的语言。若省略或为空，默认为自动语言检测。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名称、专有名词、行话）。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳生成。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | 可选。配置说话人分离。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | 可选。要通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会根据此文本评估音频输入，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | 可选。配置转录模式。支持的值为 `VERBATIM`、`SMART`。若未指定，默认为 `VERBATIM` 转录。在 `SMART` 模式下，模型会执行不流畅内容移除（消除填充词、重复和虚假开头）、轻度语法清理、自动格式化（段落、项目符号、编号列表）以及细微的用户编辑（内联自我纠正）。时间戳和说话人分离与 `SMART` 模式不兼容。可选值：`MODE_UNSPECIFIED`：未指定转录模式。`VERBATIM`：逐字转录模式。`SMART`：智能转录模式。 |
| `inputConfig.source.requests.requests.request.cachedContent` | `string` | 否 | 可选。用作上下文来提供预测的内容[缓存](/docs/caching)名称。格式：`cachedContents/{cachedContent}` |
| `inputConfig.source.requests.requests.request.serviceTier` | [`ServiceTier`](/api-reference/batch-api/update-generate-content-batch#Resource:ServiceTier) | 否 | 可选。请求的服务层级。可选值： `unspecified`: 默认服务层级，即标准层级。 `standard`: 标准服务层级。 `flex`: Flex 服务层级。 `priority`: 优先级服务层级。 |
| `inputConfig.source.requests.requests.request.store` | `boolean` | 否 | 可选。配置给定请求的日志记录行为。如果设置，将优先于项目级日志配置。 |
| `inputConfig.source.requests.requests.request.continuationToken` | `string` | 否 | 可选。一个不透明的续传令牌，用于从之前以 `finish_reason` 设置为 `CONTINUATION` 结束的 `GenerateContent` 或 `StreamGenerateContent` 响应继续生成。请注意，当请求中提供续传令牌时，`contents` 是必填的，并且必须与初始请求中的提示和对话历史完全一致。 |
| `inputConfig.source.requests.requests.request.labels` | `object` | 否 | 可选。带有用户定义元数据的标签。可选。标签必须遵循标准统一 Cloud 标签要求：- 标签键必须以字母开头。- 标签键和值的长度不得超过 63 个字符（Unicode 码点），且只能包含小写字母、数字、下划线和短划线。- 允许使用国际字符。用法：- 来自聚合器的安全标识符：使用键 `safety_identifier`（例如 `{"safety_identifier": "user_session_123"}`） |
| `inputConfig.source.requests.requests.metadata` | `object` | 否 | 可选。要与请求关联的元数据。 |
| `priority` | `string` | 否 | 可选。批处理的优先级。优先级值较高的批处理将先于优先级值较低的批处理被处理。允许负值。默认为 0。 |


**请求示例** 


:::tabs

@tab REST

```sh
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/batches/$BATCH_ID:updateGenerateContentBatch" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "model": "string",
  "displayName": "string",
  "inputConfig": {
    "fileName": "string"
  }
}'
```

:::

## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 用于生成补全的 `Model` 的名称。格式：`models/{model}`。 |
| `displayName` | `string` | 是 | 此批处理的用户自定义名称。 |
| `inputConfig` | `InputConfig` | 是 | 执行批处理的实例的输入配置。 |
| `inputConfig.source` | `Union type` | 是 | 输入的来源。联合字段 `source` 只能是以下之一： |
| `inputConfig.source.fileName` | `string` | 否 | 包含输入请求的 `File` 的名称。 |
| `inputConfig.source.requests` | `InlinedRequests` | 否 | 要在批处理中处理的请求。 |
| `inputConfig.source.requests.requests` | `InlinedRequest array` | 是 | 要在批处理中处理的请求。 |
| `inputConfig.source.requests.requests.request` | `GenerateContentRequest` | 是 | 要在批处理中处理的请求。 |
| `inputConfig.source.requests.requests.request.model` | `string` | 是 | 用于生成补全的 `Model` 的名称。格式：`models/{model}`。 |
| `inputConfig.source.requests.requests.request.contents` | `Content array` | 是 | 与模型当前对话的内容。对于单轮查询，这是单个实例。对于[对话](/docs/text-generation#multi-turn-conversations)等多轮查询，这是一个重复字段，包含对话历史和最新请求。 |
| `inputConfig.source.requests.requests.request.contents.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各部分可以具有不同的 MIME 类型。 |
| `inputConfig.source.requests.requests.request.contents.parts.data` | `Union type` | 否 | 联合字段 `data` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.data.text` | `string` | 否 | 内联文本。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的类型的示例：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用程序：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作 blob 引用标识符。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，包含表示 `FunctionDeclaration.name` 的字符串及参数及其值。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行 `function_call` 并返回带有匹配 `id` 的响应。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串以及包含函数任何输出的结构化 JSON 对象，用作模型的上下文。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别是，如果函数调用执行失败，响应可以包含 "error" 键以向模型返回错误详情。可以通过使用包含单个 "$ref" 键的子对象来包含多媒体，该键的值为保存多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。请参阅[多模态函数响应](/docs/function-calling#multimodal)。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各部分可以具有不同的 IANA MIME 类型。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分 blob，并从 `FunctionResponse.response` 引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而将函数调用转变为生成器。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。若设为 false，将来的响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False`，以表示函数调用已结束。这可能仍会触发模型生成。为避免触发生成并结束函数调用，还需将 `scheduling` 设置为 `SILENT`。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应在对话中的调度方式。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。默认为 WHEN_IDLE。可选值：`SCHEDULING_UNSPECIFIED`：此值未使用。`SILENT`：仅将结果添加到对话上下文，不打断或触发生成。`WHEN_IDLE`：将结果添加到对话上下文，并在不打断进行中生成的情况下提示生成输出。`INTERRUPT`：将结果添加到对话上下文，打断进行中的生成并提示生成输出。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.executableCode` | `ExecutableCode` | 否 | 模型生成的、用于执行的代码。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值：`LANGUAGE_UNSPECIFIED`：未指定语言。此值不应使用。`PYTHON`：Python >= 3.10，可用 numpy 和 simpy。Python 是默认语言。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器将返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值：`OUTCOME_UNSPECIFIED`：未指定状态。此值不应使用。`OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如有）。`OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如有）。`OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所对应的 `ExecutableCode` 部分的标识符。仅在相应的 `ExecutableCode` 具有 id 时才填充。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。当代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall` | `ToolCall` | 否 | 服务器端工具调用。当模型预测应执行服务器端的工具调用时填充此字段。客户端应将此消息回传给 API。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器将返回带有匹配 `id` 的工具响应。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolResponse` | `ToolResponse` | 否 | 服务器端 `ToolCall` 执行的输出。客户端用执行相应 `ToolCall` 的结果填充此字段。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 匹配。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所对应的工具调用的标识符。 |
| `inputConfig.source.requests.requests.request.contents.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.contents.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.contents.parts.thought` | `boolean` | 否 | 可选。指示该部分是否是模型的思考内容。 |
| `inputConfig.source.requests.requests.request.contents.parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，以便在后续请求中复用。 |
| `inputConfig.source.requests.requests.request.contents.parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪额外信息。例如，它可以是 Part 来源的文件/源名称，或复用多个 Part 流的方式。 |
| `inputConfig.source.requests.requests.request.contents.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.contents.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.contents.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.contents.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转写。仅当此 Part 包含音频数据时才设置。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.text` | `string` | 是 | 此音频片段的转写文本。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。在设置了说话人分离时存在。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的词级转写和时间信息。在设置了 word_timestamp 时存在。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移。 |
| `inputConfig.source.requests.requests.request.contents.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分、用于自定义其朗读或合成方式的元数据，例如指定说话人身份或说话风格。 |
| `inputConfig.source.requests.requests.request.contents.parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `inputConfig.source.requests.requests.request.contents.parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `inputConfig.source.requests.requests.request.contents.parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的部分有效。 |
| `inputConfig.source.requests.requests.request.contents.parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用此图像。可选值：`REFERENCE_TYPE_UNSPECIFIED`：默认值。未为图像分配蒙版编辑角色。`BASE_IMAGE`：要编辑的图像；蒙版应用于该图像。每回合最多一个。如果没有标记任何图像，模型会选择要编辑的图像。`MASK`：基础图像上的蒙版。白色像素标记要编辑的区域。每次蒙版编辑恰好一个；必须与基础图像的尺寸匹配。 |
| `inputConfig.source.requests.requests.request.contents.role` | `string` | 否 | 可选。内容的生成方。必须为 'user' 或 'model'。对多轮对话很有用，否则可以留空或未设置。 |
| `inputConfig.source.requests.requests.request.systemInstruction` | `Content` | 否 | 可选。开发者设置的[系统指令](/docs/text-generation#system-instructions)。目前仅支持文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各部分可以具有不同的 MIME 类型。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data` | `Union type` | 否 | 联合字段 `data` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.text` | `string` | 否 | 内联文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的类型的示例：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用程序：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作 blob 引用标识符。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，包含表示 `FunctionDeclaration.name` 的字符串及参数及其值。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行 `function_call` 并返回带有匹配 `id` 的响应。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串以及包含函数任何输出的结构化 JSON 对象，用作模型的上下文。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别是，如果函数调用执行失败，响应可以包含 "error" 键以向模型返回错误详情。可以通过使用包含单个 "$ref" 键的子对象来包含多媒体，该键的值为保存多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。请参阅[多模态函数响应](/docs/function-calling#multimodal)。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各部分可以具有不同的 IANA MIME 类型。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分 blob，并从 `FunctionResponse.response` 引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而将函数调用转变为生成器。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。若设为 false，将来的响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False`，以表示函数调用已结束。这可能仍会触发模型生成。为避免触发生成并结束函数调用，还需将 `scheduling` 设置为 `SILENT`。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应在对话中的调度方式。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。默认为 WHEN_IDLE。可选值：`SCHEDULING_UNSPECIFIED`：此值未使用。`SILENT`：仅将结果添加到对话上下文，不打断或触发生成。`WHEN_IDLE`：将结果添加到对话上下文，并在不打断进行中生成的情况下提示生成输出。`INTERRUPT`：将结果添加到对话上下文，打断进行中的生成并提示生成输出。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.executableCode` | `ExecutableCode` | 否 | 模型生成的、用于执行的代码。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值：`LANGUAGE_UNSPECIFIED`：未指定语言。此值不应使用。`PYTHON`：Python >= 3.10，可用 numpy 和 simpy。Python 是默认语言。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器将返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值：`OUTCOME_UNSPECIFIED`：未指定状态。此值不应使用。`OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如有）。`OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如有）。`OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所对应的 `ExecutableCode` 部分的标识符。仅在相应的 `ExecutableCode` 具有 id 时才填充。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。当代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall` | `ToolCall` | 否 | 服务器端工具调用。当模型预测应执行服务器端的工具调用时填充此字段。客户端应将此消息回传给 API。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器将返回带有匹配 `id` 的工具响应。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolResponse` | `ToolResponse` | 否 | 服务器端 `ToolCall` 执行的输出。客户端用执行相应 `ToolCall` 的结果填充此字段。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 匹配。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所对应的工具调用的标识符。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.thought` | `boolean` | 否 | 可选。指示该部分是否是模型的思考内容。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，以便在后续请求中复用。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪额外信息。例如，它可以是 Part 来源的文件/源名称，或复用多个 Part 流的方式。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转写。仅当此 Part 包含音频数据时才设置。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.text` | `string` | 是 | 此音频片段的转写文本。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。在设置了说话人分离时存在。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的词级转写和时间信息。在设置了 word_timestamp 时存在。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分、用于自定义其朗读或合成方式的元数据，例如指定说话人身份或说话风格。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的部分有效。 |
| `inputConfig.source.requests.requests.request.systemInstruction.parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用此图像。可选值：`REFERENCE_TYPE_UNSPECIFIED`：默认值。未为图像分配蒙版编辑角色。`BASE_IMAGE`：要编辑的图像；蒙版应用于该图像。每回合最多一个。如果没有标记任何图像，模型会选择要编辑的图像。`MASK`：基础图像上的蒙版。白色像素标记要编辑的区域。每次蒙版编辑恰好一个；必须与基础图像的尺寸匹配。 |
| `inputConfig.source.requests.requests.request.systemInstruction.role` | `string` | 否 | 可选。内容的生成方。必须为 'user' 或 'model'。对多轮对话很有用，否则可以留空或未设置。 |
| `inputConfig.source.requests.requests.request.tools` | `Tool array` | 否 | 可选。`Model` 可用于生成下一个响应的 `Tools` 列表。`Tool` 是一段代码，使系统能够与外部系统交互，以在 `Model` 的知识和范围之外执行一个或多个操作。支持的 `Tool` 包括 `Function` 和 `code_execution`。请参阅[函数调用](/docs/function-calling)和[代码执行](/docs/code-execution)指南了解更多信息。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations` | `FunctionDeclaration array` | 否 | 可选。可供模型用于函数调用的 `FunctionDeclarations` 列表。模型或系统不会执行该函数。相反，定义的函数可能会作为 FunctionCall 返回给客户端并附带参数以便执行。模型可能决定通过填充响应中的 FunctionCall 来调用这些函数的子集。下一个对话回合可能包含 Content.role 为 "function" 的 FunctionResponse，作为下一个模型回合的生成上下文。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.name` | `string` | 是 | 函数名称。必须为 a-z、A-Z、0-9，或包含下划线、冒号、点和短划线，最大长度为 128。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.description` | `string` | 是 | 函数的简要说明。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters` | `Schema` | 否 | 可选。描述此函数的参数。对应 Open API 3.03 Parameter Object：键（字符串）：参数名称。参数名称区分大小写。值（Schema）：定义参数所用类型的 Schema。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.type` | `Type` | 是 | 数据类型。可选值：`TYPE_UNSPECIFIED`：未指定，不应使用。`STRING`：字符串类型。`NUMBER`：数字类型。`INTEGER`：整数类型。`BOOLEAN`：布尔类型。`ARRAY`：数组类型。`OBJECT`：对象类型。`NULL`：空类型。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.format` | `string` | 否 | 可选。数据的格式。允许任何值，但大多数值不会触发任何特殊功能。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.title` | `string` | 否 | 可选。架构的标题。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.description` | `string` | 否 | 可选。参数的简要说明。可以包含用法示例。参数说明可以格式化为 Markdown。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.nullable` | `boolean` | 否 | 可选。指示该值是否可以为 null。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.enum` | `string array` | 否 | 可选。Type.STRING 元素在 enum 格式下的可能值。例如，我们可以定义一个枚举 Direction 为：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.items` | `Schema` | 否 | 可选。Type.ARRAY 元素的架构。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.maxItems` | `string` | 否 | 可选。Type.ARRAY 元素的最大数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.minItems` | `string` | 否 | 可选。Type.ARRAY 元素的最小数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.minProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最小数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.maxProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最大数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.minimum` | `number` | 否 | 可选。TYPE INTEGER 和 NUMBER 的架构字段 Type.INTEGER 和 Type.NUMBER 的最小值 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.maximum` | `number` | 否 | 可选。Type.INTEGER 和 Type.NUMBER 的最大值 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.minLength` | `string` | 否 | 可选。TYPE STRING 的架构字段 Type.STRING 的最小长度 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于将字符串限制为正则表达式。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.example` | `object` | 否 | 可选。对象的示例。仅在对象为根时填充。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.anyOf` | `Schema array` | 否 | 可选。该值应根据列表中的任何一个（或多个）子架构进行校验。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 open api 规范中的标准字段。用于确定响应中属性的顺序。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parameters.default` | `object` | 否 | 可选。字段的默认值。根据 JSON Schema，此字段旨在供文档生成器使用，不影响校验。因此此处包含它但会忽略它，以便发送带 `default` 字段的架构的开发者不会收到未知字段错误。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.parametersJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述函数的参数。该架构必须描述一个对象，其属性为函数的参数。例如：`{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` 此字段与 `parameters` 互斥。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response` | `Schema` | 否 | 可选。以 JSON Schema 格式描述此函数的输出。反映 Open API 3.03 响应对象。Schema 定义函数响应值所用的类型。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.type` | `Type` | 是 | 数据类型。可选值：`TYPE_UNSPECIFIED`：未指定，不应使用。`STRING`：字符串类型。`NUMBER`：数字类型。`INTEGER`：整数类型。`BOOLEAN`：布尔类型。`ARRAY`：数组类型。`OBJECT`：对象类型。`NULL`：空类型。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.format` | `string` | 否 | 可选。数据的格式。允许任何值，但大多数值不会触发任何特殊功能。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.title` | `string` | 否 | 可选。架构的标题。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.description` | `string` | 否 | 可选。参数的简要说明。可以包含用法示例。参数说明可以格式化为 Markdown。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.nullable` | `boolean` | 否 | 可选。指示该值是否可以为 null。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.enum` | `string array` | 否 | 可选。Type.STRING 元素在 enum 格式下的可能值。例如，我们可以定义一个枚举 Direction 为：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.items` | `Schema` | 否 | 可选。Type.ARRAY 元素的架构。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.maxItems` | `string` | 否 | 可选。Type.ARRAY 元素的最大数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.minItems` | `string` | 否 | 可选。Type.ARRAY 元素的最小数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.minProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最小数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.maxProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最大数量。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.minimum` | `number` | 否 | 可选。TYPE INTEGER 和 NUMBER 的架构字段 Type.INTEGER 和 Type.NUMBER 的最小值 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.maximum` | `number` | 否 | 可选。Type.INTEGER 和 Type.NUMBER 的最大值 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.minLength` | `string` | 否 | 可选。TYPE STRING 的架构字段 Type.STRING 的最小长度 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于将字符串限制为正则表达式。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.example` | `object` | 否 | 可选。对象的示例。仅在对象为根时填充。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.anyOf` | `Schema array` | 否 | 可选。该值应根据列表中的任何一个（或多个）子架构进行校验。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 open api 规范中的标准字段。用于确定响应中属性的顺序。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.response.default` | `object` | 否 | 可选。字段的默认值。根据 JSON Schema，此字段旨在供文档生成器使用，不影响校验。因此此处包含它但会忽略它，以便发送带 `default` 字段的架构的开发者不会收到未知字段错误。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.responseJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述此函数的输出。架构指定的值即为函数的响应值。此字段与 `response` 互斥。 |
| `inputConfig.source.requests.requests.request.tools.functionDeclarations.behavior` | `string enum` | 否 | 可选。指定函数的 Behavior。目前仅由 BidiGenerateContent 方法支持。可选值：`UNSPECIFIED`：此值未使用。`BLOCKING`：若设置，系统将等待收到函数响应后再继续对话。`NON_BLOCKING`：若设置，系统不会等待收到函数响应，而是在维护用户与模型之间对话的同时，尝试在函数响应可用时处理它们。 |
| `inputConfig.source.requests.requests.request.tools.googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | 可选。由 Google 搜索提供支持的检索工具。 |
| `inputConfig.source.requests.requests.request.tools.googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | 指定给定源的动态检索配置。 |
| `inputConfig.source.requests.requests.request.tools.googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | 动态检索中要使用的预测器模式。可选值：`MODE_UNSPECIFIED`：始终触发检索。`MODE_DYNAMIC`：仅在系统认为必要时运行检索。 |
| `inputConfig.source.requests.requests.request.tools.googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | 动态检索中使用的阈值。若未设置，使用系统默认值。 |
| `inputConfig.source.requests.requests.request.tools.codeExecution` | `CodeExecution` | 否 | 可选。使模型能够在生成过程中执行代码。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch` | `GoogleSearch` | 否 | 可选。GoogleSearch 工具类型。用于在 Model 中支持 Google 搜索的工具。由 Google 提供支持。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.timeRangeFilter` | `Interval` | 否 | 可选。将搜索结果过滤到特定时间范围。如果客户设置了开始时间，则必须设置结束时间（反之亦然）。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.timeRangeFilter.startTime` | `string` | 否 | 可选。区间的包含起始时间。若指定，匹配此区间的时间戳必须等于或晚于开始时间。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.timeRangeFilter.endTime` | `string` | 否 | 可选。区间的排除结束时间。若指定，匹配此区间的时间戳必须早于结束时间。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.searchTypes` | `SearchTypes` | 否 | 可选。要启用的搜索类型集合。若未设置，默认启用网页搜索。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | 可选。启用网页搜索。仅返回文本结果。 |
| `inputConfig.source.requests.requests.request.tools.googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | 可选。启用图像搜索。返回图像字节。 |
| `inputConfig.source.requests.requests.request.tools.computerUse` | `ComputerUse` | 否 | 可选。用于支持模型直接与计算机交互的工具。若启用，会自动填充计算机使用专用的函数声明。 |
| `inputConfig.source.requests.requests.request.tools.computerUse.environment` | `string enum` | 是 | 所操作的环境。可选值：`ENVIRONMENT_UNSPECIFIED`：默认为浏览器。`ENVIRONMENT_BROWSER`：在 Web 浏览器中操作。`ENVIRONMENT_MOBILE`：在移动环境中操作。`ENVIRONMENT_DESKTOP`：在桌面环境中操作。 |
| `inputConfig.source.requests.requests.request.tools.computerUse.excludedPredefinedFunctions` | `string array` | 否 | 可选。默认情况下，预定义函数会包含在最终模型调用中。其中一些可以显式排除在自动包含之外。这可以有两个目的：1. 使用更受限/不同的操作空间。2. 改进预定义函数的定义/指令。 |
| `inputConfig.source.requests.requests.request.tools.computerUse.enablePromptInjectionDetection` | `boolean` | 否 | 可选。是否在计算机使用请求上启用提示注入检测检查。 |
| `inputConfig.source.requests.requests.request.tools.computerUse.disabledSafetyPolicies` | `string enum array` | 否 | 可选。计算机使用中禁用的安全策略。可选值：`SAFETY_POLICY_UNSPECIFIED`：未指定安全策略。`FINANCIAL_TRANSACTIONS`：金融交易安全策略。`SENSITIVE_DATA_MODIFICATION`：敏感数据修改安全策略。`COMMUNICATION_TOOL`：通信工具安全策略（例如 Gmail、Chat、Meet）。`ACCOUNT_CREATION`：账户创建安全策略。`DATA_MODIFICATION`：数据修改安全策略。`USER_CONSENT_MANAGEMENT`：用户同意管理安全策略。`LEGAL_TERMS_AND_AGREEMENTS`：法律条款和协议安全策略。 |
| `inputConfig.source.requests.requests.request.tools.urlContext` | `UrlContext` | 否 | 可选。用于支持 URL 上下文检索的工具。 |
| `inputConfig.source.requests.requests.request.tools.fileSearch` | `FileSearch` | 否 | 可选。FileSearch 工具类型。用于从语义检索语料库中检索知识的工具。 |
| `inputConfig.source.requests.requests.request.tools.fileSearch.fileSearchStoreNames` | `string array` | 是 | 要从中检索的 file_search_stores 名称。例如：`fileSearchStores/my-file-search-store-123` |
| `inputConfig.source.requests.requests.request.tools.fileSearch.topK` | `integer` | 否 | 可选。要检索的语义检索分块数量。 |
| `inputConfig.source.requests.requests.request.tools.fileSearch.metadataFilter` | `string` | 否 | 可选。应用于语义检索文档和分块的元数据过滤器。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers` | `McpServer array` | 否 | 可选。要连接的 MCP 服务器。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport` | `Union type` | 否 | 用于连接到 MCPServer 的传输方式。联合字段 `transport` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | 可流式传输 HTTP 请求和响应的传输方式。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | MCPServer 端点的完整 URL。例如："https://api.example.com/mcp" |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | 可选：认证标头、超时等字段（如需要）。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | 常规操作的 HTTP 超时。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | SSE 读取操作的超时。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | 传输关闭时是否关闭客户端会话。 |
| `inputConfig.source.requests.requests.request.tools.mcpServers.name` | `string` | 否 | MCPServer 的名称。 |
| `inputConfig.source.requests.requests.request.tools.googleMaps` | `GoogleMaps` | 否 | 可选。允许使用与用户查询相关的地理空间上下文为模型响应提供依据的工具。 |
| `inputConfig.source.requests.requests.request.tools.googleMaps.enableWidget` | `boolean` | 否 | 可选。是否在响应的 GroundingMetadata 中返回 widget context token。开发者可以使用 widget context token 渲染 Google 地图小组件，其中包含与模型在响应中引用的地点相关的地理空间上下文。 |
| `inputConfig.source.requests.requests.request.toolConfig` | `ToolConfig` | 否 | 可选。请求中指定的任何 `Tool` 的工具配置。有关用法示例，请参阅[函数调用指南](/docs/function-calling#function_calling_modes)。 |
| `inputConfig.source.requests.requests.request.toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | 可选。函数调用配置。 |
| `inputConfig.source.requests.requests.request.toolConfig.functionCallingConfig.mode` | `string enum` | 否 | 可选。指定函数调用的执行模式。如果未指定，默认值将设置为 AUTO。可选值： `MODE_UNSPECIFIED`: 未指定函数调用模式。不应使用此值。 `AUTO`: 默认模型行为，模型决定预测函数调用还是自然语言响应。 `ANY`: 模型被约束为始终只预测函数调用。如果设置了 "allowed_function_names"，则预测的函数调用将限于 "allowed_function_names" 中的任意一个，否则预测的函数调用将是所提供的 "function_declarations" 中的任意一个。 `NONE`: 模型不会预测任何函数调用。模型行为与不传递任何函数声明时相同。 `VALIDATED`: 模型决定预测函数调用还是自然语言响应，但会使用约束解码验证函数调用。如果设置了 "allowed_function_names"，则预测的函数调用将限于 "allowed_function_names" 中的任意一个，否则预测的函数调用将是所提供的 "function_declarations" 中的任意一个。 |
| `inputConfig.source.requests.requests.request.toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | 可选。一组函数名称，提供后将限制模型可调用的函数。仅当模式为 ANY 或 VALIDATED 时才应设置此项。函数名称应与 [FunctionDeclaration.name] 匹配。设置后，模型将仅从允许的函数名称中预测函数调用。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | 可选。检索配置。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | 可选。用户的位置。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | 纬度（单位：度）。必须在 [-90.0, +90.0] 范围内。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | 经度（单位：度）。必须在 [-180.0, +180.0] 范围内。 |
| `inputConfig.source.requests.requests.request.toolConfig.retrievalConfig.languageCode` | `string` | 否 | 可选。用户的语言代码。内容使用的语言代码。请使用 [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 定义的语言标签。 |
| `inputConfig.source.requests.requests.request.toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | 可选。如果为 true，API 响应将在 `Content` 消息中包含服务器端的工具调用和响应。这使客户端能够观察服务器的工具交互。 |
| `inputConfig.source.requests.requests.request.safetySettings` | `SafetySetting array` | 否 | 可选。用于阻止不安全内容的唯一 `SafetySetting` 实例列表。这将对 `GenerateContentRequest.contents` 和 `GenerateContentResponse.candidates` 强制执行。每种 `SafetyCategory` 类型不应有多个设置。API 将阻止任何未达到这些设置所设阈值的内容和响应。此列表会覆盖 safety_settings 中为每种 `SafetyCategory` 指定的默认设置。如果列表中未提供针对给定 `SafetyCategory` 的 `SafetySetting`，API 将使用该类别的默认安全设置。支持的有害类别包括 HARM_CATEGORY_HATE_SPEECH、HARM_CATEGORY_SEXUALLY_EXPLICIT、HARM_CATEGORY_DANGEROUS_CONTENT、HARM_CATEGORY_HARASSMENT、HARM_CATEGORY_CIVIC_INTEGRITY、HARM_CATEGORY_JAILBREAK。有关可用安全设置的详细信息，请参阅[指南](/docs/safety-settings)。另请参阅[安全指南](/docs/safety-guidance)，了解如何将安全考量纳入你的 AI 应用。 |
| `inputConfig.source.requests.requests.request.safetySettings.category` | `HarmCategory` | 是 | 此设置的类别。可选值： `HARM_CATEGORY_UNSPECIFIED`: 类别未指定。 `HARM_CATEGORY_HARASSMENT`: **Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - 仇恨言论和内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - 色情内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`: **Gemini** - 试图绕过或破坏模型安全准则的提示（越狱尝试）。 |
| `inputConfig.source.requests.requests.request.safetySettings.threshold` | `string enum` | 是 | 控制阻止有害内容的概率阈值。可选值： `HARM_BLOCK_THRESHOLD_UNSPECIFIED`: 阈值未指定。 `BLOCK_LOW_AND_ABOVE`: 将允许 NEGLIGIBLE 的内容。 `BLOCK_MEDIUM_AND_ABOVE`: 将允许 NEGLIGIBLE 和 LOW 的内容。 `BLOCK_ONLY_HIGH`: 将允许 NEGLIGIBLE、LOW 和 MEDIUM 的内容。 `BLOCK_NONE`: 将允许所有内容。 `OFF`: 关闭安全过滤器。 |
| `inputConfig.source.requests.requests.request.generationConfig` | `GenerationConfig` | 否 | 可选。模型生成和输出的配置选项。 |
| `inputConfig.source.requests.requests.request.generationConfig.candidateCount` | `integer` | 否 | 可选。要返回的生成响应数量。若未设置，默认为 1。请注意，这在上代模型（Gemini 1.0 系列）上不起作用。 |
| `inputConfig.source.requests.requests.request.generationConfig.stopSequences` | `string array` | 否 | 可选。用于停止输出生成的字符序列集合（最多 5 个）。若指定，API 将在首次出现某个 `stop_sequence` 时停止。停止序列不会包含在响应中。 |
| `inputConfig.source.requests.requests.request.generationConfig.maxOutputTokens` | `integer` | 否 | 可选。响应候选中包含的最大 token 数。注意：默认值因模型而异，请参见 `getModel` 函数返回的 `Model` 的 `Model.output_token_limit` 属性。 |
| `inputConfig.source.requests.requests.request.generationConfig.temperature` | `number` | 否 | 可选。控制输出的随机性。注意：默认值因模型而异，请参见 `getModel` 函数返回的 `Model` 的 `Model.temperature` 属性。取值范围为 [0.0, 2.0]。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `inputConfig.source.requests.requests.request.generationConfig.topP` | `number` | 否 | 可选。采样时考虑 token 的最大累积概率。模型使用 Top-k 与 Top-p（核）采样相结合的方式。Token 按其分配的概率排序，因此只考虑最可能的 token。Top-k 采样直接限制要考虑的最大 token 数，而核采样基于累积概率限制 token 数。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示模型不应用 top-k 采样，也不允许在请求中设置 `top_k`。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `inputConfig.source.requests.requests.request.generationConfig.topK` | `integer` | 否 | 可选。采样时要考虑的最大 token 数。Gemini 模型使用 Top-p（核）采样或 Top-k 与核采样的组合。Top-k 采样考虑最可能的 `top_k` 个 token 集合。使用核采样的模型不允许设置 top_k。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示模型不应用 top-k 采样，也不允许在请求中设置 `top_k`。此字段已不再受支持，在 Gemini 3.6 Flash 及更新模型上会被静默忽略。 |
| `inputConfig.source.requests.requests.request.generationConfig.seed` | `integer` | 否 | 可选。解码使用的种子。若未设置，请求将使用随机生成的种子。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseMimeType` | `string` | 否 | 可选。所生成候选文本的 MIME 类型。支持的 MIME 类型包括：`text/plain`：（默认）文本输出。`application/json`：响应候选中返回 JSON 响应。`text/x.enum`：响应候选中以字符串形式返回 ENUM。有关所有支持的文本 MIME 类型列表，请参阅[文档](/docs/file-input-methods#text-file-types)。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseJsonSchema` | `object` | 否 | 可选。内部细节。请使用 `responseJsonSchema` 而非此字段。 |
| `inputConfig.source.requests.requests.request.generationConfig.presencePenalty` | `number` | 否 | 可选。如果下一个 token 已在响应中出现过，则对其 logprobs 施加存在惩罚。此惩罚为二元开关，与 token 使用次数（第一次之后）无关。如需随每次使用而递增的惩罚，请使用 frequency_penalty。正惩罚会抑制使用响应中已出现过的 token，从而扩大词汇量。负惩罚会鼓励使用响应中已出现过的 token，从而缩小词汇量。 |
| `inputConfig.source.requests.requests.request.generationConfig.frequencyPenalty` | `number` | 否 | 可选。对下一个 token 的 logprobs 施加频率惩罚，惩罚值乘以该 token 目前已在响应中出现的次数。正惩罚会抑制使用已出现过的 token，抑制程度与使用次数成正比：某个 token 使用得越多，模型再次使用该 token 就越困难，从而扩大响应的词汇范围。注意：*负*惩罚会鼓励模型重复使用 token，程度与使用次数成正比。较小的负值会缩小响应的词汇范围。较大的负值会导致模型开始重复某个常见 token，直到达到 max_output_tokens 上限。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseLogprobs` | `boolean` | 否 | 可选。若为 true，则在响应中导出 logprobs 结果。 |
| `inputConfig.source.requests.requests.request.generationConfig.logprobs` | `integer` | 否 | 可选。仅在 response_logprobs=True 时有效。此字段设置每个解码步骤在 Candidate.logprobs_result 中返回的 top logprobs 数量（包括所选候选）。该数值必须在 [0, 20] 范围内。 |
| `inputConfig.source.requests.requests.request.generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | 可选。启用增强的公民类回答。并非所有模型都提供此功能。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseModalities` | `string enum array` | 否 | 可选。请求的响应模态。表示模型可以返回且响应中应包含的模态集合。这与响应的模态完全匹配。一个模型可能有多种受支持的模态组合。如果请求的模态与任何受支持的组合都不匹配，将返回错误。空列表等同于仅请求文本。可选值：`MODALITY_UNSPECIFIED`：默认值。`TEXT`：表示模型应返回文本。`IMAGE`：表示模型应返回图像。`AUDIO`：表示模型应返回音频。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig` | `SpeechConfig` | 否 | 可选。语音生成配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | 单语音输出时的配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | 可选。多说话人设置的配置。它与 voice_config 字段互斥。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | 所有启用的说话人语音。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | 要使用的说话人名称。应与提示中的名称一致。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | 要使用的语音配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能为以下之一： |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.languageCode` | `string` | 否 | 可选。用户为应用配置的 IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 语言代码。用于语音识别和合成。有效值包括：`de-DE`、`en-AU`、`en-GB`、`en-IN`、`en-US`、`es-US`、`fr-FR`、`hi-IN`、`pt-BR`、`ar-XA`、`es-ES`、`fr-CA`、`id-ID`、`it-IT`、`ja-JP`、`tr-TR`、`vi-VN`、`bn-IN`、`gu-IN`、`kn-IN`、`ml-IN`、`mr-IN`、`ta-IN`、`te-IN`、`nl-NL`、`ko-KR`、`cmn-CN`、`pl-PL`、`ru-RU` 和 `th-TH`。 |
| `inputConfig.source.requests.requests.request.generationConfig.speechConfig.textNormalization` | `string enum` | 否 | 可选。控制语音合成前的文本规范化。可选值：`TEXT_NORMALIZATION_UNSPECIFIED`：未指定文本规范化模式。默认为 `AUTO`。`AUTO`：根据模型和语音模式自动决定是否应用文本规范化。`ENABLED`：对数字、货币、日期和单位启用文本规范化。`DISABLED`：对已规范化或拼音输入禁用文本规范化。 |
| `inputConfig.source.requests.requests.request.generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | 可选。思考功能配置。对不支持思考的模型设置此字段将返回错误。 |
| `inputConfig.source.requests.requests.request.generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | 指示是否在响应中包含思考内容。若为 true，仅在思考内容可用时返回。 |
| `inputConfig.source.requests.requests.request.generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | 模型应生成的思考 token 数。 |
| `inputConfig.source.requests.requests.request.generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | 可选。控制模型在生成响应前内部推理过程的最大深度。默认值取决于模型。详情请参阅[思考级别指南](/docs/thinking#thinking-levels)。建议用于 Gemini 3 或更高版本的模型。对更早的模型使用会报错。可选值：`THINKING_LEVEL_UNSPECIFIED`：默认值。`MINIMAL`：极少或无思考。`LOW`：低思考级别。`MEDIUM`：中等思考级别。`HIGH`：高思考级别。`XHIGH`：超高思考级别。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig` | `ImageConfig` | 否 | 可选。图像生成配置。对不支持这些配置选项的模型设置此字段将返回错误。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig.aspectRatio` | `string` | 否 | 可选。要生成图像的宽高比。支持的宽高比：`1:1`、`1:4`、`4:1`、`1:8`、`8:1`、`2:3`、`3:2`、`3:4`、`4:3`、`4:5`、`5:4`、`9:16`、`16:9` 或 `21:9`。若未指定，模型将根据提供的任何参考图像选择默认宽高比。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig.imageSize` | `string` | 否 | 可选。指定生成图像的尺寸。支持的值为 `512`、`1K`、`2K`、`4K`。若未指定，模型将使用默认值 `1K`。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig.background` | `string enum` | 否 | 可选。生成图像的背景透明度模式。可选值：`BACKGROUND_UNSPECIFIED`：默认值。视为 `AUTO`。`AUTO`：模型根据提示自动决定背景是透明还是不透明。在输出 MIME 类型为 `image/png`、`image/jpeg` 或未设置时支持（未设置时，透明图像以 `image/png` 返回，不透明图像以 `image/jpeg` 返回）。`TRANSPARENT`：生成带透明背景的图像。在输出 MIME 类型为 `image/png` 或未设置时支持（未设置时返回 `image/png`）；当输出 MIME 类型为 `image/jpeg` 时会失败并返回 `INVALID_ARGUMENT`。`OPAQUE`：生成带不透明背景的图像。 |
| `inputConfig.source.requests.requests.request.generationConfig.imageConfig.task` | `string enum` | 否 | 可选。可选的图像任务。若未设置，模型根据提示和输入图像决定要执行的操作。可选值：`TASK_UNSPECIFIED`：模型根据提示和输入图像决定要执行的操作。`UPSCALE`：将输入图像放大到 `image_size`，不改变其内容。按输入顺序为每张输入图像返回一张图像。`SVG_LAYERING`：以分离的 SVG 图层形式生成图像。 |
| `inputConfig.source.requests.requests.request.generationConfig.mediaResolution` | `string enum` | 否 | 可选。若指定，将使用指定的媒体分辨率。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低（64 个 token）。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中（256 个 token）。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高（带缩放重构图，256 个 token）。 |
| `inputConfig.source.requests.requests.request.generationConfig.enableAffectiveDialog` | `boolean` | 否 | 可选。若启用，模型将检测情绪并相应调整回复。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | 可选。响应输出格式配置。允许以扁平结构按模态（文本、音频、图像）指定输出配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | 可选。文本输出格式配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | 可选。文本输出的 MIME 类型。可选值：`MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。`APPLICATION_JSON`：JSON 输出格式。`TEXT_PLAIN`：纯文本输出格式。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.text.schema` | `object` | 否 | 可选。输出应遵循的 JSON 架构。仅当 mime_type 为 APPLICATION_JSON 时适用。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | 可选。音频输出格式配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | 可选。音频输出的 MIME 类型。可选值：`MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。`AUDIO_MP3`：MP3 音频格式。`AUDIO_OGG_OPUS`：OGG Opus 音频格式。`AUDIO_L16`：原始 PCM（L16）音频格式。`AUDIO_WAV`：WAV 音频格式。`AUDIO_ALAW`：A-law 音频格式。`AUDIO_MULAW`：Mu-law 音频格式。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | 可选。音频输出的传输模式。可选值：`DELIVERY_UNSPECIFIED`：默认值。此值未使用。`INLINE`：音频数据内联返回在响应中。`URI`：音频数据以 URI 形式返回。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | 可选。采样率（Hz）。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | 可选。比特率（bps）。仅适用于压缩格式（MP3、Opus）。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | 可选。图像输出格式配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | 可选。图像输出的 MIME 类型。可选值：`MIME_TYPE_UNSPECIFIED`：默认值。此值未使用。`IMAGE_JPEG`：JPEG 图像格式。`IMAGE_PNG`：PNG 图像格式。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image.delivery` | `string enum` | 否 | 可选。图像输出的传输模式。可选值：`DELIVERY_UNSPECIFIED`：默认值。此值未使用。`INLINE`：图像数据内联返回在响应中。`URI`：图像数据以 URI 形式返回。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | 可选。图像输出的宽高比。可选值：`ASPECT_RATIO_UNSPECIFIED`：默认值。此值未使用。`ASPECT_RATIO_ONE_BY_ONE`：1:1 宽高比。`ASPECT_RATIO_TWO_BY_THREE`：2:3 宽高比。`ASPECT_RATIO_THREE_BY_TWO`：3:2 宽高比。`ASPECT_RATIO_THREE_BY_FOUR`：3:4 宽高比。`ASPECT_RATIO_FOUR_BY_THREE`：4:3 宽高比。`ASPECT_RATIO_FOUR_BY_FIVE`：4:5 宽高比。`ASPECT_RATIO_FIVE_BY_FOUR`：5:4 宽高比。`ASPECT_RATIO_NINE_BY_SIXTEEN`：9:16 宽高比。`ASPECT_RATIO_SIXTEEN_BY_NINE`：16:9 宽高比。`ASPECT_RATIO_TWENTY_ONE_BY_NINE`：21:9 宽高比。`ASPECT_RATIO_ONE_BY_EIGHT`：1:8 宽高比。`ASPECT_RATIO_EIGHT_BY_ONE`：8:1 宽高比。`ASPECT_RATIO_ONE_BY_FOUR`：1:4 宽高比。`ASPECT_RATIO_FOUR_BY_ONE`：4:1 宽高比。 |
| `inputConfig.source.requests.requests.request.generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | 可选。图像输出的尺寸。可选值：`IMAGE_SIZE_UNSPECIFIED`：默认值。此值未使用。`IMAGE_SIZE_FIVE_TWELVE`：512px 图像尺寸。`IMAGE_SIZE_ONE_K`：1K 图像尺寸。`IMAGE_SIZE_TWO_K`：2K 图像尺寸。`IMAGE_SIZE_FOUR_K`：4K 图像尺寸。 |
| `inputConfig.source.requests.requests.request.generationConfig.translationConfig` | `TranslationConfig` | 否 | 可选。实时语音到语音翻译配置。仅由 Live API（通过 WebSocket 的 `BidiGenerateContent` / `BidiGenerateContentConstrained`）配合 `gemini-4-live-translate` 等 Live Translate 模型支持。不支持一元 `generateContent`、`streamGenerateContent` 或 Batch API。 |
| `inputConfig.source.requests.requests.request.generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | 翻译的目标语言。支持的值为 BCP-47 语言代码（例如 "en"、"es"、"fr"）。 |
| `inputConfig.source.requests.requests.request.generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | 可选。若为 true，当目标语言被说出时模型将生成音频，本质上即复述输入。若为 false，则不会为目标语言生成音频。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | 可选。音频转录（语音识别）配置。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中出现的语言。若省略或为空，默认为自动语言检测。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名称、专有名词、行话）。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳生成。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | 可选。配置说话人分离。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | 可选。要通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会根据此文本评估音频输入，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `inputConfig.source.requests.requests.request.generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | 可选。配置转录模式。支持的值为 `VERBATIM`、`SMART`。若未指定，默认为 `VERBATIM` 转录。在 `SMART` 模式下，模型会执行不流畅内容移除（消除填充词、重复和虚假开头）、轻度语法清理、自动格式化（段落、项目符号、编号列表）以及细微的用户编辑（内联自我纠正）。时间戳和说话人分离与 `SMART` 模式不兼容。可选值：`MODE_UNSPECIFIED`：未指定转录模式。`VERBATIM`：逐字转录模式。`SMART`：智能转录模式。 |
| `inputConfig.source.requests.requests.request.cachedContent` | `string` | 否 | 可选。用作上下文来提供预测的内容[缓存](/docs/caching)名称。格式：`cachedContents/{cachedContent}` |
| `inputConfig.source.requests.requests.request.serviceTier` | [`ServiceTier`](/api-reference/batch-api/update-generate-content-batch#Resource:ServiceTier) | 否 | 可选。请求的服务层级。可选值： `unspecified`: 默认服务层级，即标准层级。 `standard`: 标准服务层级。 `flex`: Flex 服务层级。 `priority`: 优先级服务层级。 |
| `inputConfig.source.requests.requests.request.store` | `boolean` | 否 | 可选。配置给定请求的日志记录行为。如果设置，将优先于项目级日志配置。 |
| `inputConfig.source.requests.requests.request.continuationToken` | `string` | 否 | 可选。一个不透明的续传令牌，用于从之前以 `finish_reason` 设置为 `CONTINUATION` 结束的 `GenerateContent` 或 `StreamGenerateContent` 响应继续生成。请注意，当请求中提供续传令牌时，`contents` 是必填的，并且必须与初始请求中的提示和对话历史完全一致。 |
| `inputConfig.source.requests.requests.request.labels` | `object` | 否 | 可选。带有用户定义元数据的标签。可选。标签必须遵循标准统一 Cloud 标签要求：- 标签键必须以字母开头。- 标签键和值的长度不得超过 63 个字符（Unicode 码点），且只能包含小写字母、数字、下划线和短划线。- 允许使用国际字符。用法：- 来自聚合器的安全标识符：使用键 `safety_identifier`（例如 `{"safety_identifier": "user_session_123"}`） |
| `inputConfig.source.requests.requests.metadata` | `object` | 否 | 可选。要与请求关联的元数据。 |
| `name` | `string` | 否 | 仅输出。标识符。批处理的资源名称。格式：`batches/{batch_id}`。 |
| `output` | `GenerateContentBatchOutput` | 否 | 仅输出。批处理请求的输出。 |
| `output.output` | `Union type` | 否 | 批处理请求的输出。联合字段 `output` 只能是以下之一： |
| `output.output.responsesFile` | `string` | 否 | 仅输出。包含响应的文件的文件 ID。该文件将是 JSONL 文件，每行一个响应。响应将是格式化为 JSON 的 `GenerateContentResponse` 消息。响应将按与输入请求相同的顺序写入。 |
| `output.output.inlinedResponses` | `InlinedResponses` | 否 | 仅输出。批处理中请求的响应。当批处理使用内联请求构建时返回。响应将与输入请求的顺序相同。 |
| `output.output.inlinedResponses.inlinedResponses` | `InlinedResponse array` | 否 | 仅输出。批处理中请求的响应。 |
| `output.output.inlinedResponses.inlinedResponses.output` | `Union type` | 否 | 请求的输出。联合字段 `output` 只能是以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.error` | `Status` | 否 | 仅输出。处理请求时遇到的错误。 |
| `output.output.inlinedResponses.inlinedResponses.output.error.code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `output.output.inlinedResponses.inlinedResponses.output.error.message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化，并通过 google.rpc.Status.details 字段发送，或由客户端本地化。 |
| `output.output.inlinedResponses.inlinedResponses.output.error.details` | `object array` | 否 | 包含错误详情的消息列表。API 有一套通用的消息类型可供使用。 |
| `output.output.inlinedResponses.inlinedResponses.output.response` | `GenerateContentResponse` | 否 | 仅输出。对请求的响应。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates` | `Candidate array` | 否 | 来自模型的候选响应。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.index` | `integer` | 否 | 仅输出。候选在响应候选列表中的索引。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content` | `Content` | 否 | 仅输出。模型返回的生成内容。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各部分可以具有不同的 MIME 类型。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data` | `Union type` | 否 | 联合字段 `data` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.text` | `string` | 否 | 内联文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的类型的示例：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用程序：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作 blob 引用标识符。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，包含表示 `FunctionDeclaration.name` 的字符串及参数及其值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行 `function_call` 并返回带有匹配 `id` 的响应。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串以及包含函数任何输出的结构化 JSON 对象，用作模型的上下文。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别是，如果函数调用执行失败，响应可以包含 "error" 键以向模型返回错误详情。可以通过使用包含单个 "$ref" 键的子对象来包含多媒体，该键的值为保存多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。请参阅[多模态函数响应](/docs/function-calling#multimodal)。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各部分可以具有不同的 IANA MIME 类型。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分 blob，并从 `FunctionResponse.response` 引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而将函数调用转变为生成器。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。若设为 false，将来的响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False`，以表示函数调用已结束。这可能仍会触发模型生成。为避免触发生成并结束函数调用，还需将 `scheduling` 设置为 `SILENT`。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应在对话中的调度方式。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。默认为 WHEN_IDLE。可选值：`SCHEDULING_UNSPECIFIED`：此值未使用。`SILENT`：仅将结果添加到对话上下文，不打断或触发生成。`WHEN_IDLE`：将结果添加到对话上下文，并在不打断进行中生成的情况下提示生成输出。`INTERRUPT`：将结果添加到对话上下文，打断进行中的生成并提示生成输出。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.executableCode` | `ExecutableCode` | 否 | 模型生成的、用于执行的代码。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值：`LANGUAGE_UNSPECIFIED`：未指定语言。此值不应使用。`PYTHON`：Python >= 3.10，可用 numpy 和 simpy。Python 是默认语言。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器将返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值：`OUTCOME_UNSPECIFIED`：未指定状态。此值不应使用。`OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如有）。`OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如有）。`OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所对应的 `ExecutableCode` 部分的标识符。仅在相应的 `ExecutableCode` 具有 id 时才填充。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。当代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.toolCall` | `ToolCall` | 否 | 服务器端工具调用。当模型预测应执行服务器端的工具调用时填充此字段。客户端应将此消息回传给 API。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器将返回带有匹配 `id` 的工具响应。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.toolResponse` | `ToolResponse` | 否 | 服务器端 `ToolCall` 执行的输出。客户端用执行相应 `ToolCall` 的结果填充此字段。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 匹配。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所对应的工具调用的标识符。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.thought` | `boolean` | 否 | 可选。指示该部分是否是模型的思考内容。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，以便在后续请求中复用。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪额外信息。例如，它可以是 Part 来源的文件/源名称，或复用多个 Part 流的方式。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转写。仅当此 Part 包含音频数据时才设置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.audioTranscription.text` | `string` | 是 | 此音频片段的转写文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。在设置了说话人分离时存在。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的词级转写和时间信息。在设置了 word_timestamp 时存在。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分、用于自定义其朗读或合成方式的元数据，例如指定说话人身份或说话风格。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的部分有效。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用此图像。可选值：`REFERENCE_TYPE_UNSPECIFIED`：默认值。未为图像分配蒙版编辑角色。`BASE_IMAGE`：要编辑的图像；蒙版应用于该图像。每回合最多一个。如果没有标记任何图像，模型会选择要编辑的图像。`MASK`：基础图像上的蒙版。白色像素标记要编辑的区域。每次蒙版编辑恰好一个；必须与基础图像的尺寸匹配。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.content.role` | `string` | 否 | 可选。内容的生成方。必须为 'user' 或 'model'。对多轮对话很有用，否则可以留空或未设置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.finishReason` | `string enum` | 否 | 可选。仅输出。模型停止生成令牌的原因。如果为空，则模型尚未停止生成令牌。可选值： `FINISH_REASON_UNSPECIFIED`: 默认值。此值未被使用。 `STOP`: 模型或提供的停止序列的自然停止点。 `MAX_TOKENS`: 已达到请求中指定的最大令牌数。 `SAFETY`: 响应候选内容因安全原因被标记。 `RECITATION`: 响应候选内容因复述原因被标记。 `LANGUAGE`: 响应候选内容因使用不支持的语言被标记。 `OTHER`: 未知原因。 `BLOCKLIST`: 令牌生成停止，因为内容包含禁止的术语。 `PROHIBITED_CONTENT`: 令牌生成停止，因为内容可能包含违禁内容。 `SPII`: 令牌生成停止，因为内容可能包含敏感个人身份信息 (SPII)。 `MALFORMED_FUNCTION_CALL`: 模型生成的函数调用无效。 `IMAGE_SAFETY`: 令牌生成停止，因为生成的图像包含安全违规。 `IMAGE_PROHIBITED_CONTENT`: 图像生成停止，因为生成的图像包含其他违禁内容。 `IMAGE_OTHER`: 图像生成因其他杂项问题而停止。 `NO_IMAGE`: 模型本应生成图像，但未生成任何图像。 `IMAGE_RECITATION`: 图像生成因复述而停止。 `UNEXPECTED_TOOL_CALL`: 模型生成了工具调用，但请求中未启用任何工具。 `TOO_MANY_TOOL_CALLS`: 模型连续调用了太多工具，因此系统退出了执行。 `MISSING_THOUGHT_SIGNATURE`: 请求至少缺少一个思维签名。 `MALFORMED_RESPONSE`: 因响应格式错误而结束。 `ESCALATION`: 请求被升级规则过滤。 `PUP_LIMITED_DISABLED`: 表示令牌生成停止，因为用户账号因违反禁止使用政策 (PUP) 而被限制或禁用。 `CONTINUATION`: 令牌生成停止，因为响应达到了每请求令牌限制，但生成尚未完成。可以使用返回的 `continuation_token` 通过后续请求继续模型响应。请注意，`max_output_tokens` 在多次续传之间是累积的，并且必须单调递增或省略。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.finishMessage` | `string` | 否 | 可选。仅输出。详细说明模型停止生成令牌的原因。仅当设置了 `finish_reason` 时才会填充。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.safetyRatings` | `SafetyRating array` | 否 | 响应候选的安全评级列表。每个类别最多一个评级。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.safetyRatings.category` | `HarmCategory` | 是 | 此评级的类别。可选值： `HARM_CATEGORY_UNSPECIFIED`: 类别未指定。 `HARM_CATEGORY_HARASSMENT`: **Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - 仇恨言论和内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - 色情内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`: **Gemini** - 试图绕过或破坏模型安全准则的提示（越狱尝试）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.safetyRatings.probability` | `string enum` | 是 | 此内容受到伤害的概率。可选值： `HARM_PROBABILITY_UNSPECIFIED`: 概率未指定。 `NEGLIGIBLE`: 内容不安全的机会可忽略不计。 `LOW`: 内容不安全的机会较低。 `MEDIUM`: 内容不安全的机会中等。 `HIGH`: 内容不安全的机会较高。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.safetyRatings.blocked` | `boolean` | 否 | 此内容是否因此评级而被阻止？ |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.citationMetadata` | `CitationMetadata` | 否 | 仅输出。模型生成的候选的引用信息。此字段可能包含 `content` 中任何文本的复述信息。这些是从基础 LLM 训练数据中的受版权保护材料中"复述"的段落。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.citationMetadata.citationSources` | `CitationSource array` | 否 | 指向特定响应的来源引用。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.citationMetadata.citationSources.startIndex` | `integer` | 否 | 可选。归属于此来源的响应片段的起始位置。该索引指示片段的起始位置，以字节为单位。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.citationMetadata.citationSources.endIndex` | `integer` | 否 | 可选。归属片段的结束位置（不含）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.citationMetadata.citationSources.uri` | `string` | 否 | 可选。被归属为部分文本来源的 URI。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.citationMetadata.citationSources.license` | `string` | 否 | 可选。归属于此片段的 GitHub 项目的许可证。代码引用需要许可证信息。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.tokenCount` | `integer` | 否 | 仅输出。此候选的令牌数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions` | `GroundingAttribution array` | 否 | 仅输出。为有依据的回答做出贡献的来源的归属信息。此字段为 `GenerateAnswer` 调用填充。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.sourceId` | `AttributionSourceId` | 否 | 仅输出。对此归属做出贡献的来源的标识符。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.sourceId.source` | `Union type` | 否 | 联合字段 `source` 只能是以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.sourceId.source.groundingPassage` | `GroundingPassageId` | 否 | 内联段落的标识符。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.sourceId.source.groundingPassage.passageId` | `string` | 否 | 仅输出。与 `GenerateAnswerRequest` 的 `GroundingPassage.id` 匹配的段落 ID。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.sourceId.source.groundingPassage.partIndex` | `integer` | 否 | 仅输出。`GenerateAnswerRequest` 的 `GroundingPassage.content` 内该部分的索引。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.sourceId.source.semanticRetrieverChunk` | `SemanticRetrieverChunk` | 否 | 通过语义检索器获取的 `Chunk` 的标识符。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.sourceId.source.semanticRetrieverChunk.source` | `string` | 否 | 仅输出。与请求的 `SemanticRetrieverConfig.source` 匹配的来源名称。示例：`corpora/123` 或 `corpora/123/documents/abc` |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.sourceId.source.semanticRetrieverChunk.chunk` | `string` | 否 | 仅输出。包含归属文本的 `Chunk` 的名称。示例：`corpora/123/documents/abc/chunks/xyz` |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content` | `Content` | 否 | 构成此归属的有依据来源内容。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各部分可以具有不同的 MIME 类型。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data` | `Union type` | 否 | 联合字段 `data` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.text` | `string` | 否 | 内联文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的类型的示例：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用程序：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作 blob 引用标识符。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，包含表示 `FunctionDeclaration.name` 的字符串及参数及其值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行 `function_call` 并返回带有匹配 `id` 的响应。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串以及包含函数任何输出的结构化 JSON 对象，用作模型的上下文。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别是，如果函数调用执行失败，响应可以包含 "error" 键以向模型返回错误详情。可以通过使用包含单个 "$ref" 键的子对象来包含多媒体，该键的值为保存多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。请参阅[多模态函数响应](/docs/function-calling#multimodal)。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各部分可以具有不同的 IANA MIME 类型。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分 blob，并从 `FunctionResponse.response` 引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。有关支持类型的完整列表，请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而将函数调用转变为生成器。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。若设为 false，将来的响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False`，以表示函数调用已结束。这可能仍会触发模型生成。为避免触发生成并结束函数调用，还需将 `scheduling` 设置为 `SILENT`。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应在对话中的调度方式。仅适用于 NON_BLOCKING 函数调用，否则将被忽略。默认为 WHEN_IDLE。可选值：`SCHEDULING_UNSPECIFIED`：此值未使用。`SILENT`：仅将结果添加到对话上下文，不打断或触发生成。`WHEN_IDLE`：将结果添加到对话上下文，并在不打断进行中生成的情况下提示生成输出。`INTERRUPT`：将结果添加到对话上下文，打断进行中的生成并提示生成输出。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.fileData.fileUri` | `string` | 是 | URI（统一资源标识符）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设置为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.executableCode` | `ExecutableCode` | 否 | 模型生成的、用于执行的代码。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值：`LANGUAGE_UNSPECIFIED`：未指定语言。此值不应使用。`PYTHON`：Python >= 3.10，可用 numpy 和 simpy。Python 是默认语言。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器将返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值：`OUTCOME_UNSPECIFIED`：未指定状态。此值不应使用。`OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如有）。`OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如有）。`OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所对应的 `ExecutableCode` 部分的标识符。仅在相应的 `ExecutableCode` 具有 id 时才填充。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。当代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.toolCall` | `ToolCall` | 否 | 服务器端工具调用。当模型预测应执行服务器端的工具调用时填充此字段。客户端应将此消息回传给 API。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器将返回带有匹配 `id` 的工具响应。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.toolResponse` | `ToolResponse` | 否 | 服务器端 `ToolCall` 执行的输出。客户端用执行相应 `ToolCall` 的结果填充此字段。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 匹配。可选值：`TOOL_TYPE_UNSPECIFIED`：未指定工具类型。`GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。`GOOGLE_SEARCH_IMAGE`：图像搜索工具，映射到 Tool.google_search.search_types.image_search。`URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。`GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。`FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。`MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解的无形工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所对应的工具调用的标识符。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置按部分的静态媒体预处理。联合字段 `metadata` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`FRAMES`：提取视频帧。`AUDIO`：提取音轨。`TRANSCRIPT`：提取音频转写。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的包含起始页。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的包含结束页。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认文档处理方式（例如 PDF 的页面图像）。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`PAGE_IMAGE`：渲染的页面图像。`PAGE_TEXT`：提取的页面文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值：`CONTENT_LAYER_UNSPECIFIED`：默认值。`DATA`：单元格值、合并和格式。`FORMULAS`：公式表达式及其计算结果。`VISUAL`：工作表的渲染图像。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据在 inline_data 或 file_data 中呈现时才应指定元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.thought` | `boolean` | 否 | 可选。指示该部分是否是模型的思考内容。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，以便在后续请求中复用。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪额外信息。例如，它可以是 Part 来源的文件/源名称，或复用多个 Part 流的方式。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能为以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的分词质量。可选值：`MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。`MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。`MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。`MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。`MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何处理此部分的媒体以进行理解。仅对视频部分（`inline_data` 或 `file_data`，且 MIME 为视频）有意义。非视频部分忽略此字段。可选值：`MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。`STATIC`：固定速率提取帧。所有帧都放入上下文中。`AGENTIC`：模型驱动的动态导航。建议用于大多数用例。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转写。仅当此 Part 包含音频数据时才设置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.audioTranscription.text` | `string` | 是 | 此音频片段的转写文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。在设置了说话人分离时存在。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的词级转写和时间信息。在设置了 word_timestamp 时存在。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分、用于自定义其朗读或合成方式的元数据，例如指定说话人身份或说话风格。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的部分有效。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用此图像。可选值：`REFERENCE_TYPE_UNSPECIFIED`：默认值。未为图像分配蒙版编辑角色。`BASE_IMAGE`：要编辑的图像；蒙版应用于该图像。每回合最多一个。如果没有标记任何图像，模型会选择要编辑的图像。`MASK`：基础图像上的蒙版。白色像素标记要编辑的区域。每次蒙版编辑恰好一个；必须与基础图像的尺寸匹配。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingAttributions.content.role` | `string` | 否 | 可选。内容的生成方。必须为 'user' 或 'model'。对多轮对话很有用，否则可以留空或未设置。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata` | `GroundingMetadata` | 否 | 仅输出。候选的接地元数据。此字段为 `GenerateContent` 调用填充。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.searchEntryPoint` | `SearchEntryPoint` | 否 | 可选。用于后续网络搜索的 Google 搜索入口。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.searchEntryPoint.renderedContent` | `string` | 否 | 可选。可嵌入网页或应用 webview 的 Web 内容片段。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.searchEntryPoint.sdkBlob` | `string` | 否 | 可选。Base64 编码的 JSON，表示元组数组。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks` | `GroundingChunk array` | 否 | 从指定接地来源检索到的支持性引用列表。流式传输时，仅包含尚未包含在先前响应的接地元数据中的接地区块。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType` | `Union type` | 否 | 区块类型。联合字段 `chunkType` 只能是以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.web` | `Web` | 否 | 来自网络的接地区块。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.web.uri` | `string` | 否 | 仅输出。区块的 URI 引用。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.web.title` | `string` | 否 | 仅输出。区块的标题。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.image` | `Image` | 否 | 可选。来自图片搜索的接地区块。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.image.sourceUri` | `string` | 否 | 用于归属的网页 URI。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.image.imageUri` | `string` | 否 | 图片资产 URL。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.image.title` | `string` | 否 | 图片所在网页的标题。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.image.domain` | `string` | 否 | 图片所在网页的根域名，例如 "example.com"。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext` | `RetrievedContext` | 否 | 可选。来自文件搜索工具检索到的上下文的接地区块。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.uri` | `string` | 否 | 可选。语义检索文档的 URI 引用。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.title` | `string` | 否 | 可选。文档的标题。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.text` | `string` | 否 | 可选。区块的文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.fileSearchStore` | `string` | 否 | 可选。包含文档的 `FileSearchStore` 的名称。示例：`fileSearchStores/123` |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata` | `GroundingChunkCustomMetadata array` | 否 | 可选。用户提供的关于检索上下文的元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value` | `Union type` | 否 | 元数据的值。可以是字符串、字符串列表或数字。联合字段 `value` 只能是以下之一： |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringValue` | `string` | 否 | 可选。元数据的字符串值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue` | `GroundingChunkStringList` | 否 | 可选。元数据的字符串值列表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue.values` | `string array` | 否 | 列表的字符串值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.numericValue` | `number` | 否 | 可选。元数据的数值。此值的预期范围取决于所使用的具体 `key`。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.key` | `string` | 否 | 元数据的键。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.pageNumber` | `integer` | 否 | 可选。检索上下文的页码（如适用）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.retrievedContext.mediaId` | `string` | 否 | 可选。多模态文件搜索结果的媒体 blob 资源名称。格式：fileSearchStores/{file_search_store_id}/media/{blob_id} |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps` | `Maps` | 否 | 可选。来自 Google 地图的接地区块。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps.uri` | `string` | 否 | 地点的 URI 引用。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps.title` | `string` | 否 | 地点的标题。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps.text` | `string` | 否 | 地点答案的文本描述。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps.placeId` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。用户可以使用此 ID 查找该地点。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources` | `PlaceAnswerSources` | 否 | 提供 Google 地图中给定地点特征相关答案的来源。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google 地图中特定地点功能回答的评论摘要。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.reviewId` | `string` | 否 | 评论摘要的 ID。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.googleMapsUri` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.title` | `string` | 否 | 评论的标题。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingSupports` | `GoogleAiGenerativelanguageV1betaGroundingSupport array` | 否 | 接地支持列表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingSupports.segment` | `GoogleAiGenerativelanguageV1betaSegment` | 否 | 此支持所属内容的片段。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingSupports.segment.partIndex` | `integer` | 否 | Part 对象在其父 Content 对象中的索引。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingSupports.segment.startIndex` | `integer` | 否 | 给定 Part 中的起始索引，以字节为单位。从 Part 起始处开始计算（含起始，从零开始）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingSupports.segment.endIndex` | `integer` | 否 | 给定 Part 中的结束索引，以字节为单位。从 Part 起始处开始计算（不含结束，从零开始）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingSupports.segment.text` | `string` | 否 | 响应中与该片段对应的文本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingSupports.groundingChunkIndices` | `integer array` | 否 | 可选。索引列表（指向 `response.candidate.grounding_metadata` 中的 'grounding_chunk'），用于指定与声明相关联的引用。例如 [1,3,4] 表示 grounding_chunk[1]、grounding_chunk[3]、grounding_chunk[4] 是归属于该声明的检索内容。如果响应是流式的，grounding_chunk_indices 指跨所有响应的索引。客户端有责任累积所有响应中的接地区块（同时保持相同顺序）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingSupports.confidenceScores` | `number array` | 否 | 可选。支持引用的置信度分数。范围为 0 到 1。1 表示置信度最高。此列表的大小必须与 grounding_chunk_indices 相同。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.groundingSupports.renderedParts` | `integer array` | 否 | 仅输出。候选内容 `parts` 字段的索引。这些索引指定哪些渲染部分与此支持来源相关联。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.retrievalMetadata` | `RetrievalMetadata` | 否 | 与接地流程中的检索相关的元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.retrievalMetadata.googleSearchDynamicRetrievalScore` | `number` | 否 | 可选。表示来自 google 搜索的信息有多大可能帮助回答提示的分数。分数范围为 [0, 1]，0 表示可能性最低，1 表示可能性最高。仅当启用 google 搜索接地和动态检索时才会填充此分数。它将与阈值进行比较，以确定是否触发 google 搜索。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.webSearchQueries` | `string array` | 否 | 用于后续网络搜索的网络搜索查询。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.imageSearchQueries` | `string array` | 否 | 用于接地的图片搜索查询。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.groundingMetadata.googleMapsWidgetContextToken` | `string` | 否 | 可选。Google 地图小组件上下文令牌的资源名称，可与 PlacesContextElement 小组件一起使用以渲染上下文数据。仅在启用 Google 地图接地时填充。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.avgLogprobs` | `number` | 否 | 仅输出。候选的平均对数概率分数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult` | `LogprobsResult` | 否 | 仅输出。响应令牌和排名靠前令牌的对数似然分数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.logProbabilitySum` | `number` | 否 | 所有令牌的对数概率之和。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.topCandidates` | `TopCandidates array` | 否 | 长度 = 解码步骤总数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.topCandidates.candidates` | `LogprobsResultCandidate array` | 否 | 按对数概率降序排序。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.topCandidates.candidates.token` | `string` | 否 | 候选的令牌字符串值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.topCandidates.candidates.tokenId` | `integer` | 否 | 候选的令牌 ID 值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.topCandidates.candidates.logProbability` | `number` | 否 | 候选的对数概率。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.chosenCandidates` | `LogprobsResultCandidate array` | 否 | 长度 = 解码步骤总数。所选候选可能不在 top_candidates 中。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.chosenCandidates.token` | `string` | 否 | 候选的令牌字符串值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.chosenCandidates.tokenId` | `integer` | 否 | 候选的令牌 ID 值。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.logprobsResult.chosenCandidates.logProbability` | `number` | 否 | 候选的对数概率。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.urlContextMetadata` | `UrlContextMetadata` | 否 | 仅输出。与 URL 上下文检索工具相关的元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.urlContextMetadata.urlMetadata` | `UrlMetadata array` | 否 | URL 上下文列表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.urlContextMetadata.urlMetadata.retrievedUrl` | `string` | 否 | 工具检索到的 URL。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.urlContextMetadata.urlMetadata.urlRetrievalStatus` | `string enum` | 否 | URL 检索的状态。可选值： `URL_RETRIEVAL_STATUS_UNSPECIFIED`: 默认值。此值未被使用。 `URL_RETRIEVAL_STATUS_SUCCESS`: URL 检索成功。 `URL_RETRIEVAL_STATUS_ERROR`: URL 检索因错误而失败。 `URL_RETRIEVAL_STATUS_PAYWALL`: URL 检索失败，因为内容位于付费墙之后。 `URL_RETRIEVAL_STATUS_UNSAFE`: URL 检索失败，因为内容不安全。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.candidates.continuationToken` | `string` | 否 | 当 `finish_reason` 为 `CONTINUATION` 时返回的可选不透明续传令牌。客户端可以在后续的 `GenerateContentRequest` 中传递此令牌以继续生成。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.promptFeedback` | `PromptFeedback` | 否 | 返回提示与内容过滤器相关的反馈。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.promptFeedback.blockReason` | `string enum` | 否 | 可选。如果设置，表示提示已被阻止，不会返回任何候选。请改写提示。可选值： `BLOCK_REASON_UNSPECIFIED`: 默认值。此值未被使用。 `SAFETY`: 提示因安全原因被阻止。请检查 `safety_ratings` 以了解是哪个安全类别阻止了它。 `OTHER`: 提示因未知原因被阻止。 `BLOCKLIST`: 提示因包含术语阻止列表中的术语而被阻止。 `PROHIBITED_CONTENT`: 提示因违禁内容而被阻止。 `IMAGE_SAFETY`: 候选因不安全的图像生成内容而被阻止。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.promptFeedback.safetyRatings` | `SafetyRating array` | 否 | 提示的安全性评级。每个类别最多一个评级。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.promptFeedback.safetyRatings.category` | `HarmCategory` | 是 | 此评级的类别。可选值： `HARM_CATEGORY_UNSPECIFIED`: 类别未指定。 `HARM_CATEGORY_HARASSMENT`: **Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - 仇恨言论和内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - 色情内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`: **Gemini** - 试图绕过或破坏模型安全准则的提示（越狱尝试）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.promptFeedback.safetyRatings.probability` | `string enum` | 是 | 此内容受到伤害的概率。可选值： `HARM_PROBABILITY_UNSPECIFIED`: 概率未指定。 `NEGLIGIBLE`: 内容不安全的机会可忽略不计。 `LOW`: 内容不安全的机会较低。 `MEDIUM`: 内容不安全的机会中等。 `HIGH`: 内容不安全的机会较高。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.promptFeedback.safetyRatings.blocked` | `boolean` | 否 | 此内容是否因此评级而被阻止？ |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata` | `UsageMetadata` | 否 | 仅输出。生成请求的令牌使用情况元数据。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokenCount` | `integer` | 否 | 提示中的令牌数。当设置了 `cached_content` 时，这仍是总有效提示大小，即包括缓存内容中的令牌数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.cachedContentTokenCount` | `integer` | 否 | 提示中缓存部分（缓存内容）的令牌数 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.candidatesTokenCount` | `integer` | 否 | 所有生成的响应候选的令牌总数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.toolUsePromptTokenCount` | `integer` | 否 | 仅输出。工具使用提示中存在的令牌数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.thoughtsTokenCount` | `integer` | 否 | 仅输出。思考模型的思考令牌数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.totalTokenCount` | `integer` | 否 | 生成请求的令牌总数（提示 + 工具使用提示 + 思考 + 响应候选）。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokensDetails` | `ModalityTokenCount array` | 否 | 仅输出。请求输入中处理的模态列表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokensDetails.modality` | `GenerativeLanguageModality` | 否 | 与此令牌数关联的模态。可选值： `MODALITY_UNSPECIFIED`: 未指定模态。 `TEXT`: 纯文本。 `IMAGE`: 图像。 `VIDEO`: 视频。 `AUDIO`: 音频。 `DOCUMENT`: 文档，例如 PDF。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.promptTokensDetails.tokenCount` | `integer` | 否 | 令牌数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.cacheTokensDetails` | `ModalityTokenCount array` | 否 | 仅输出。请求输入中缓存内容的模态列表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.cacheTokensDetails.modality` | `GenerativeLanguageModality` | 否 | 与此令牌数关联的模态。可选值： `MODALITY_UNSPECIFIED`: 未指定模态。 `TEXT`: 纯文本。 `IMAGE`: 图像。 `VIDEO`: 视频。 `AUDIO`: 音频。 `DOCUMENT`: 文档，例如 PDF。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.cacheTokensDetails.tokenCount` | `integer` | 否 | 令牌数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.candidatesTokensDetails` | `ModalityTokenCount array` | 否 | 仅输出。响应中返回的模态列表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.candidatesTokensDetails.modality` | `GenerativeLanguageModality` | 否 | 与此令牌数关联的模态。可选值： `MODALITY_UNSPECIFIED`: 未指定模态。 `TEXT`: 纯文本。 `IMAGE`: 图像。 `VIDEO`: 视频。 `AUDIO`: 音频。 `DOCUMENT`: 文档，例如 PDF。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.candidatesTokensDetails.tokenCount` | `integer` | 否 | 令牌数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.toolUsePromptTokensDetails` | `ModalityTokenCount array` | 否 | 仅输出。工具使用请求输入中处理的模态列表。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.toolUsePromptTokensDetails.modality` | `GenerativeLanguageModality` | 否 | 与此令牌数关联的模态。可选值： `MODALITY_UNSPECIFIED`: 未指定模态。 `TEXT`: 纯文本。 `IMAGE`: 图像。 `VIDEO`: 视频。 `AUDIO`: 音频。 `DOCUMENT`: 文档，例如 PDF。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.toolUsePromptTokensDetails.tokenCount` | `integer` | 否 | 令牌数。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.usageMetadata.serviceTier` | [`ServiceTier`](/api-reference/batch-api/update-generate-content-batch#Resource:ServiceTier) | 否 | 仅输出。请求的服务层级。可选值： `unspecified`: 默认服务层级，即标准层级。 `standard`: 标准服务层级。 `flex`: Flex 服务层级。 `priority`: 优先级服务层级。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.modelVersion` | `string` | 否 | 仅输出。用于生成响应的模型版本。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.responseId` | `string` | 否 | 仅输出。response_id 用于标识每个响应。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.modelStatus` | `ModelStatus` | 否 | 仅输出。此模型的当前模型状态。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.modelStatus.modelStage` | `ModelStage` | 否 | 底层模型的阶段。可选值： `MODEL_STAGE_UNSPECIFIED`: 未指定模型阶段。 `EXPERIMENTAL`: 此阶段的模型仅供实验用途。 `PREVIEW`: 此阶段的模型比实验性模型更成熟。 `STABLE`: 此阶段的模型被认为稳定并可用于生产环境。 `LEGACY`: 如果模型处于此阶段，意味着该模型将在不久的将来弃用。仅现有客户可以使用此模型。 `RETIRED`: 此阶段的模型已退役。这些模型无法使用。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.modelStatus.retirementTime` | `string` | 否 | 模型将退役的时间。 |
| `output.output.inlinedResponses.inlinedResponses.output.response.modelStatus.message` | `string` | 否 | 解释模型状态的消息。 |
| `output.output.inlinedResponses.inlinedResponses.metadata` | `object` | 否 | 仅输出。与请求关联的元数据。 |
| `createTime` | `string` | 否 | 仅输出。批处理的创建时间。 |
| `endTime` | `string` | 否 | 仅输出。批处理完成处理的时间。 |
| `updateTime` | `string` | 否 | 仅输出。批处理最后更新的时间。 |
| `batchStats` | `BatchStats` | 否 | 仅输出。关于批处理的统计信息。 |
| `batchStats.requestCount` | `string` | 否 | 仅输出。批处理中的请求数。 |
| `batchStats.successfulRequestCount` | `string` | 否 | 仅输出。成功处理的请求数。 |
| `batchStats.failedRequestCount` | `string` | 否 | 仅输出。处理失败的请求数。 |
| `batchStats.pendingRequestCount` | `string` | 否 | 仅输出。仍在等待处理的请求数。 |
| `state` | [`BatchState`](/api-reference/batch-api/update-generate-content-batch#Resource:BatchState) | 否 | 仅输出。批处理的状态。可选值： `BATCH_STATE_UNSPECIFIED`: 批处理状态未指定。 `BATCH_STATE_PENDING`: 服务正在准备运行批处理。 `BATCH_STATE_RUNNING`: 批处理正在进行中。 `BATCH_STATE_SUCCEEDED`: 批处理已成功完成。 `BATCH_STATE_FAILED`: 批处理失败。 `BATCH_STATE_CANCELLED`: 批处理已被取消。 `BATCH_STATE_EXPIRED`: 批处理已过期。 |
| `priority` | `string` | 否 | 可选。批处理的优先级。优先级值较高的批处理将先于优先级值较低的批处理被处理。允许负值。默认为 0。 |


**响应示例** 

```json
{
  "model": "string",
  "displayName": "string",
  "inputConfig": {
    "fileName": "string",
    "requests": {
      "requests": [
        {
          "request": {
            "model": "...",
            "contents": "...",
            "systemInstruction": "...",
            "tools": "...",
            "toolConfig": "...",
            "safetySettings": "...",
            "generationConfig": "...",
            "cachedContent": "...",
            "serviceTier": "...",
            "store": "...",
            "continuationToken": "...",
            "labels": "..."
          },
          "metadata": {}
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
          "error": {
            "code": "...",
            "message": "...",
            "details": "..."
          },
          "response": {
            "candidates": "...",
            "promptFeedback": "...",
            "usageMetadata": "...",
            "modelVersion": "...",
            "responseId": "...",
            "modelStatus": "..."
          },
          "metadata": {}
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
}
```


## 数据模型  

### BatchState  

**可能的取值：**

- `BATCH_STATE_UNSPECIFIED`: 批处理状态未指定。
- `BATCH_STATE_PENDING`: 服务正在准备运行批处理。
- `BATCH_STATE_RUNNING`: 批处理正在进行中。
- `BATCH_STATE_SUCCEEDED`: 批处理已成功完成。
- `BATCH_STATE_FAILED`: 批处理失败。
- `BATCH_STATE_CANCELLED`: 批处理已被取消。
- `BATCH_STATE_EXPIRED`: 批处理已过期。

### ServiceTier  

**可能的取值：**

- `unspecified`: 默认服务层级，即标准层级。
- `standard`: 标准服务层级。
- `flex`: Flex 服务层级。
- `priority`: 优先级服务层级。
