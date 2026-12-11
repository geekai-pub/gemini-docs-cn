---
title: 生成嵌入
description: 生成嵌入（models.embedContent）接口说明：请求体字段、响应与 ContentEmbedding、TaskType、EmbedContentConfig 等数据模型的中文翻译。
updated: 2026-12-11
---


`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:embedContent`

使用指定的 [Gemini 嵌入
模型](/docs/models#specialized-task-models)
从输入的 `Content` 生成文本嵌入向量。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型 ID，例如 `gemini-2.5-flash`。用于组成资源名 `models/{model}`。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型的资源名，用作所选 Model 的 ID。该名称应与 `ListModels` 方法返回的模型名称一致。格式：`models/{model}` |
| `content` | `Content` | 是 | 要生成嵌入的内容，仅统计 `parts.text` 字段。 |
| `content.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各 Part 可以具有不同的 MIME 类型。 |
| `content.parts.data` | `Union type` | 否 | Union 字段 `data` 只能是以下之一： |
| `content.parts.data.text` | `string` | 否 | 内联文本。 |
| `content.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `content.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的类型示例：- 图片：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf。更多背景信息参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `content.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `content.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用该 blob 时使用的名称（例如 “my_blob.png”）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，该名称用作 blob 的引用标识符。 |
| `content.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及函数的参数及其取值。 |
| `content.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。只能由 a-z、A-Z、0-9 组成，或包含下划线与短横线，最大长度为 128。 |
| `content.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填写，客户端应执行该 `function_call` 并返回带有匹配 `id` 的响应。 |
| `content.parts.data.functionCall.args` | `object` | 否 | 可选。以 JSON 对象格式给出的函数参数及其取值。 |
| `content.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串，以及一个承载该函数任意输出的结构化 JSON 对象，会作为模型的上下文。 |
| `content.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。只能由 a-z、A-Z、0-9 组成，或包含下划线与短横线，最大长度为 128。 |
| `content.parts.data.functionResponse.response` | `object` | 是 | 以 JSON 对象格式给出的函数响应。调用方可以使用任何符合该函数语法的键来返回函数输出，例如 “output”“result” 等。特别是当函数调用执行失败时，响应可以带有一个 “error” 键，以便把错误详情返回给模型。要包含多媒体内容，可以使用一个仅含单个 “$ref” 键的子对象，其值为承载该多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `content.parts.data.functionResponse.id` | `string` | 否 | 可选。该响应所针对的函数调用的标识符。由客户端填写，以匹配对应的函数调用 `id`。 |
| `content.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各 Part 可以具有不同的 IANA MIME 类型。 |
| `content.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应 part 的数据。Union 字段 `data` 只能是以下之一： |
| `content.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `content.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg。若提供了不支持的 MIME 类型，将返回错误。受支持类型的完整列表参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `content.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `content.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分不同 blob，并可从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `content.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `content.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `content.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供了不支持的 MIME 类型，将返回错误。受支持类型的完整列表参见[多模态函数响应](/docs/function-calling#multimodal)与[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `content.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分不同文件数据，并可从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `content.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置按 part 进行的静态媒体预处理。Union 字段 `metadata` 只能是以下之一： |
| `content.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `content.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `content.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `content.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 取值范围为 (0.0, 24.0]。 |
| `content.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转写文本。 |
| `content.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `content.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。起始页码，从 1 开始计数且包含该页。 |
| `content.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。结束页码，从 1 开始计数且包含该页。 |
| `content.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。当设置了 DocumentMetadata 时，若为空则默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时使用默认的文档处理方式（例如对 PDF 使用页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取的页面文本。 |
| `content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 “A1:D10”）。若未设置，则使用工作表中全部已占用的区域。 |
| `content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始，按工作簿顺序）。若未设置，则提取所有工作表。 |
| `content.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。当设置了 SpreadsheetMetadata 时，若为空则默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `content.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `content.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `content.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `content.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解本 part 的媒体所采用的处理方式。仅对视频 part（使用视频 MIME 的 `inline_data` 或 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为各模型特定的处理方式。 `STATIC`：按固定帧率抽帧，所有帧都会放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景使用。 |
| `content.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的分辨率设置。 |
| `content.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。Union 字段 `value` 只能是以下之一： |
| `content.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 给定媒体所用的分词质量，供 Gemini API 使用。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `content.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示该函数调用仍在继续，还会返回更多响应，从而把该函数调用变为生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。若设为 false，后续响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False` 来表示该函数调用已结束。这仍可能触发模型生成；若要避免触发生成并结束该函数调用，可另外将 `scheduling` 设为 `SILENT`。 |
| `content.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定该响应应如何排入对话。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未使用。 `SILENT`：仅将结果加入对话上下文，既不打断也不触发生成。 `WHEN_IDLE`：将结果加入对话上下文，并在不打断进行中的生成的前提下提示生成输出。 `INTERRUPT`：将结果加入对话上下文，打断进行中的生成并提示生成输出。 |
| `content.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `content.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `content.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `content.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用该文件时使用的名称（例如 “my_file.pdf”）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，该名称用作文件的引用标识符。 |
| `content.parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成、用于执行的代码。 |
| `content.parts.data.executableCode.language` | `string enum` | 是 | `code` 所使用的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言，不应使用该值。 `PYTHON`：Python >= 3.10，可用 numpy 与 simpy。Python 是默认语言。 |
| `content.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `content.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` part 的唯一标识符。服务端会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `content.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 得到的结果。 |
| `content.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值： `OUTCOME_UNSPECIFIED`：未指定状态，不应使用该值。 `OUTCOME_OK`：代码执行成功完成，`output` 中包含 stdout（若有）。 `OUTCOME_FAILED`：代码执行失败，`output` 中包含 stderr 与 stdout（若有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长已被取消，可能包含也可能不包含部分 `output`。 |
| `content.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。该结果所对应的 `ExecutableCode` part 标识符。仅当对应的 `ExecutableCode` 带有 id 时才会填写。 |
| `content.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout；否则包含 stderr 或其他说明。 |
| `content.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测出应在服务端执行的工具调用时会填写该字段。客户端应将该 message 回传给 API。 |
| `content.parts.data.toolCall.toolType` | `ToolType` | 是 | 被调用的工具类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐式工具。 |
| `content.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务端会返回带有匹配 `id` 的工具响应。 |
| `content.parts.data.toolCall.toolName` | `string` | 否 | 可选。被调用的工具名称。 |
| `content.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `content.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端执行 `ToolCall` 得到的输出。该字段由客户端填写，内容为执行对应 `ToolCall` 的结果。 |
| `content.parts.data.toolResponse.toolType` | `ToolType` | 是 | 被调用的工具类型，与对应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐式工具。 |
| `content.parts.data.toolResponse.id` | `string` | 否 | 可选。该响应所针对的工具调用标识符。 |
| `content.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `content.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置按 part 进行的静态媒体预处理。Union 字段 `metadata` 只能是以下之一： |
| `content.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `content.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `content.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `content.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 取值范围为 (0.0, 24.0]。 |
| `content.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转写文本。 |
| `content.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `content.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。起始页码，从 1 开始计数且包含该页。 |
| `content.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。结束页码，从 1 开始计数且包含该页。 |
| `content.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。当设置了 DocumentMetadata 时，若为空则默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时使用默认的文档处理方式（例如对 PDF 使用页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取的页面文本。 |
| `content.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `content.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 “A1:D10”）。若未设置，则使用工作表中全部已占用的区域。 |
| `content.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始，按工作簿顺序）。若未设置，则提取所有工作表。 |
| `content.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。当设置了 SpreadsheetMetadata 时，若为空则默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `content.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据通过 inline_data 或 file_data 提供时才应指定该元数据。 |
| `content.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起始位置。 |
| `content.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起始位置。 |
| `content.parts.thought` | `boolean` | 否 | 可选。表示该 part 是否为模型的思考内容。 |
| `content.parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，便于在后续请求中复用。 |
| `content.parts.partMetadata` | `object` | 否 | 与该 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪这些额外信息，例如该 Part 来源的文件/源名称，或用于多路复用多个 Part 流的方式。 |
| `content.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的分辨率设置。 |
| `content.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。Union 字段 `value` 只能是以下之一： |
| `content.parts.mediaResolution.value.level` | `string enum` | 否 | 给定媒体所用的分词质量，供 Gemini API 使用。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `content.parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解本 part 的媒体所采用的处理方式。仅对视频 part（使用视频 MIME 的 `inline_data` 或 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为各模型特定的处理方式。 `STATIC`：按固定帧率抽帧，所有帧都会放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景使用。 |
| `content.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）的转写文本。仅当该 Part 包含音频数据时才会设置。 |
| `content.parts.audioTranscription.text` | `string` | 是 | 该音频片段的转写文本。 |
| `content.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识该音频片段说话人的标签（例如 “spk_1”“spk_2”）。设置了说话人分离时存在。 |
| `content.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。词级的详细转写内容与时间信息。设置了 word_timestamp 时存在。 |
| `content.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写文本。 |
| `content.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词在时间上的起始偏移，相对于音频的起始位置。 |
| `content.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词在时间上的结束偏移，相对于音频的起始位置。 |
| `content.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本 part 的元数据，用于定制其朗读或合成方式，例如指定说话人身份或说话风格。 |
| `content.parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选的说话人名称。 |
| `content.parts.speechMetadata.style` | `string` | 否 | 可选。语音合成时可选的风格指令。 |
| `content.role` | `string` | 否 | 可选。内容的生成方，必须是 'user' 或 'model'。在多轮对话中建议设置，否则可以留空或不设置。 |
| `embedContentConfig` | [`EmbedContentConfig`](/api-reference/embeddings/embed-content#Resource:EmbedContentConfig) | 否 | 可选。EmbedContent 请求的配置。 |


**示例请求**


:::tabs

@tab REST

```sh
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-H 'Content-Type: application/json' \
-d '{"model": "models/gemini-embedding-001",
     "content": {
     "parts":[{
     "text": "What is the meaning of life?"}]}
    }'
```

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()
text = "Hello World!"
result = client.models.embed_content(
    model="gemini-embedding-001",
    contents=text,
    config=types.EmbedContentConfig(output_dimensionality=10),
)
print(result.embeddings)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const text = 'Hello World!';
const result = await ai.models.embedContent({
  model: 'gemini-embedding-001',
  contents: text,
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

text := "Hello World!"
outputDim := int32(10)
contents := []*genai.Content{
    genai.NewContentFromText(text, genai.RoleUser),
}
result, err := client.Models.EmbedContent(ctx, "gemini-embedding-001",
    contents, &genai.EmbedContentConfig{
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
| `embedding` | [`ContentEmbedding`](/api-reference/embeddings/embed-content#Resource:ContentEmbedding) | 否 | 仅输出。由输入内容生成的嵌入。 |
| `usageMetadata` | [`EmbeddingUsageMetadata`](/api-reference/embeddings/embed-content#Resource:EmbeddingUsageMetadata) | 否 | 仅输出。该请求的用量元数据。 |


## 数据模型

### ContentEmbedding  

表示一条嵌入的一组浮点数。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `values` | `number array` | 否 | 嵌入的数值。仅面向第三方（3P）用户，第一方（1P）调用不会填写。 |
| `shape` | `integer array` | 否 | 该字段存储 soft tokens 张量的帧形状（例如 [1, 1, 256, 2048]）。 |


### TaskType  

**可选值：**

- `TASK_TYPE_UNSPECIFIED`：未设置的值，将默认为其他枚举值之一。
- `RETRIEVAL_QUERY`：指定给定文本是搜索/检索场景中的查询。
- `RETRIEVAL_DOCUMENT`：指定给定文本是被检索语料库中的文档。
- `SEMANTIC_SIMILARITY`：指定给定文本将用于 STS（语义相似度）。
- `CLASSIFICATION`：指定给定文本将被分类。
- `CLUSTERING`：指定这些嵌入将用于聚类。
- `QUESTION_ANSWERING`：指定给定文本将用于问答。
- `FACT_VERIFICATION`：指定给定文本将用于事实核查。
- `CODE_RETRIEVAL_QUERY`：指定给定文本将用于代码检索。

### EmbedContentConfig  

EmbedContent 请求的配置项。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `title` | `string` | 否 | 可选。该文本的标题。 |
| `taskType` | [`TaskType`](/api-reference/embeddings/embed-content#Resource:TaskType) | 否 | 可选。嵌入的任务类型。可选值： `TASK_TYPE_UNSPECIFIED`：未设置的值，将默认为其他枚举值之一。 `RETRIEVAL_QUERY`：指定给定文本是搜索/检索场景中的查询。 `RETRIEVAL_DOCUMENT`：指定给定文本是被检索语料库中的文档。 `SEMANTIC_SIMILARITY`：指定给定文本将用于 STS（语义相似度）。 `CLASSIFICATION`：指定给定文本将被分类。 `CLUSTERING`：指定这些嵌入将用于聚类。 `QUESTION_ANSWERING`：指定给定文本将用于问答。 `FACT_VERIFICATION`：指定给定文本将用于事实核查。 `CODE_RETRIEVAL_QUERY`：指定给定文本将用于代码检索。 |
| `autoTruncate` | `boolean` | 否 | 可选。当输入内容超过最大序列长度时，是否静默截断。 |
| `outputDimensionality` | `integer` | 否 | 可选。输出嵌入的降维维度。若设置，输出嵌入末尾多余的数值会被截断。 |
| `documentOcr` | `boolean` | 否 | 可选。是否为文档内容启用 OCR。 |
| `audioTrackExtraction` | `boolean` | 否 | 可选。是否从视频内容中提取音频。 |


### EmbeddingUsageMetadata  

嵌入请求用量相关的元数据。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `promptTokenCount` | `integer` | 否 | 仅输出。prompt 中的 tokens 数量。 |
| `promptTokenDetails` | `ModalityTokenCount array` | 否 | 仅输出。请求输入中已处理的模态列表。 |
| `promptTokenDetails.modality` | `GenerativeLanguageModality` | 否 | 与该 token 计数关联的模态。可选值： `MODALITY_UNSPECIFIED`：未指定模态。 `TEXT`：纯文本。 `IMAGE`：图片。 `VIDEO`：视频。 `AUDIO`：音频。 `DOCUMENT`：文档，例如 PDF。 |
| `promptTokenDetails.tokenCount` | `integer` | 否 | tokens 数量。 |
