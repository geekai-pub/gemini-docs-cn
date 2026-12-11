---
title: 创建缓存内容
description: 创建一个 CachedContent 资源，用于缓存模型输入内容并在后续请求中复用。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/cachedContents`

创建 CachedContent 资源。


## 请求体  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 不可变。用于缓存内容的 `Model` 名称。格式：`models/{model}` |
| `expiration` | `Union type` | 否 | 指定此资源的过期时间。联合字段 `expiration` 只能是以下之一： |
| `expiration.expireTime` | `string` | 否 | 此资源被视为过期的 UTC 时间戳。无论输入时发送了什么，输出时*始终*提供此项。 |
| `expiration.ttl` | `string` | 否 | 仅输入。此资源的新 TTL，仅限输入。 |
| `displayName` | `string` | 否 | 可选。不可变。缓存内容的用户生成、有意义的显示名称。最多 128 个 Unicode 字符。 |
| `systemInstruction` | `Content` | 否 | 可选。仅输入。不可变。开发者设置的系统指令。目前仅支持文本。 |
| `systemInstruction.parts` | `Part array` | 否 | 构成单条消息的有序 `Part`。各部分可以具有不同的 MIME 类型。 |
| `systemInstruction.parts.data` | `Union type` | 否 | 联合字段 `data` 只能是以下之一： |
| `systemInstruction.parts.data.text` | `string` | 否 | 内联文本。 |
| `systemInstruction.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `systemInstruction.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。受支持类型的示例： - 图片：image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - 音频：audio/*, video/audio/s16le, video/audio/wav - 视频：video/* - 文本：text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - 应用：application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf 更多背景信息请参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `systemInstruction.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `systemInstruction.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 Blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 Blob 引用标识符。 |
| `systemInstruction.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及参数及其值。 |
| `systemInstruction.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `systemInstruction.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行该 `function_call` 并返回带有匹配 `id` 的响应。 |
| `systemInstruction.parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `systemInstruction.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，其中包含表示 `FunctionDeclaration.name` 的字符串，以及包含函数任何输出的结构化 JSON 对象，该结果会作为模型上下文使用。 |
| `systemInstruction.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `systemInstruction.parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别地，如果函数调用执行失败，响应可以带有 "error" 键，以向模型返回错误详情。可以通过一个仅包含单个 "$ref" 键的子对象来包含多模态内容，其值为承载该多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `systemInstruction.parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所属函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `systemInstruction.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Part`。各部分可以具有不同的 IANA MIME 类型。 |
| `systemInstruction.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能是以下之一： |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例： - image/png - image/jpeg 若提供不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。Blob 的显示名称。用于提供标签或文件名以区分 Blob，并从 `FunctionResponse.response` 引用该 Blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参见[多模态函数响应](/docs/function-calling#multimodal) 和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置每个部分的静态媒体预处理。联合字段 `metadata` 只能是以下之一： |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页（含）。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页（含）。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时使用默认文档处理（例如对 PDF 使用页面图片）。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图片。 `PAGE_TEXT`：提取的页面文本。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始，按工作簿顺序）。若未设置，则提取所有工作表。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并和格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图片。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `systemInstruction.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该部分的媒体进行理解处理。仅对视频部分（`inline_data` 或带视频 MIME 的 `file_data`）有意义。非视频部分会忽略此字段。 可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。 `STATIC`：固定帧率提取，所有帧都放入上下文。 `AGENTIC`：模型驱动的动态导航。推荐用于大多数使用场景。 |
| `systemInstruction.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `systemInstruction.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下之一： |
| `systemInstruction.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 给定媒体所使用的分词质量，用于 Gemini API 支持。 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `systemInstruction.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用会继续，将返回更多响应，从而把函数调用变为生成器。仅适用于 NON_BLOCKING 函数调用，其他情况会被忽略。若设为 false，后续响应将不再被考虑。允许在 `will_continue=False` 时返回空的 `response`，以表示函数调用已结束。这仍可能触发模型生成。若要避免触发生成并结束函数调用，请另外将 `scheduling` 设为 `SILENT`。 |
| `systemInstruction.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应应如何安排到对话中。仅适用于 NON_BLOCKING 函数调用，其他情况会被忽略。默认为 WHEN_IDLE。 可选值： `SCHEDULING_UNSPECIFIED`：此值未使用。 `SILENT`：仅将结果添加到对话上下文，不打断或触发生成。 `WHEN_IDLE`：将结果添加到对话上下文，并在不打断进行中生成的情况下提示生成输出。 `INTERRUPT`：将结果添加到对话上下文，打断进行中的生成并提示生成输出。 |
| `systemInstruction.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `systemInstruction.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `systemInstruction.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `systemInstruction.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `systemInstruction.parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成的、旨在被执行的代码。 |
| `systemInstruction.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。 可选值： `LANGUAGE_UNSPECIFIED`：未指定语言。不应使用该值。 `PYTHON`：Python >= 3.10，提供 numpy 和 simpy。Python 是默认语言。 |
| `systemInstruction.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `systemInstruction.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `systemInstruction.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `systemInstruction.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。 可选值： `OUTCOME_UNSPECIFIED`：未指定状态。不应使用该值。 `OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如有）。 `OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `systemInstruction.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所属 `ExecutableCode` 部分的标识符。仅当相应的 `ExecutableCode` 具有 id 时才填充。 |
| `systemInstruction.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `systemInstruction.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测到应在服务端执行的工具调用时，会填充此字段。客户端应将该消息回传给 API。 |
| `systemInstruction.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。 可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，映射到 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解（如 GOOGLE_UNDERSTANDING_VIDEO）的隐形工具。 |
| `systemInstruction.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `systemInstruction.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `systemInstruction.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `systemInstruction.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行的输出。客户端会以执行相应 `ToolCall` 的结果填充此字段。 |
| `systemInstruction.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 一致。 可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，映射到 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解（如 GOOGLE_UNDERSTANDING_VIDEO）的隐形工具。 |
| `systemInstruction.parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所属工具调用的标识符。 |
| `systemInstruction.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `systemInstruction.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置每个部分的静态媒体预处理。联合字段 `metadata` 只能是以下之一： |
| `systemInstruction.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `systemInstruction.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `systemInstruction.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `systemInstruction.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `systemInstruction.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页（含）。 |
| `systemInstruction.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页（含）。 |
| `systemInstruction.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时使用默认文档处理（例如对 PDF 使用页面图片）。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图片。 `PAGE_TEXT`：提取的页面文本。 |
| `systemInstruction.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `systemInstruction.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始，按工作簿顺序）。若未设置，则提取所有工作表。 |
| `systemInstruction.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并和格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图片。 |
| `systemInstruction.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `systemInstruction.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `systemInstruction.parts.thought` | `boolean` | 否 | 可选。表示该部分是否为模型的思考内容。 |
| `systemInstruction.parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，以便在后续请求中复用。 |
| `systemInstruction.parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪额外信息。例如，它可以是 Part 来源的文件或来源名称，也可以是复用一个或多个 Part 流的方式。 |
| `systemInstruction.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `systemInstruction.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下之一： |
| `systemInstruction.parts.mediaResolution.value.level` | `string enum` | 否 | 给定媒体所使用的分词质量，用于 Gemini API 支持。 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `systemInstruction.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该部分的媒体进行理解处理。仅对视频部分（`inline_data` 或带视频 MIME 的 `file_data`）有意义。非视频部分会忽略此字段。 可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。 `STATIC`：固定帧率提取，所有帧都放入上下文。 `AGENTIC`：模型驱动的动态导航。推荐用于大多数使用场景。 |
| `systemInstruction.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转录。仅当此 Part 包含音频数据时才设置。 |
| `systemInstruction.parts.audioTranscription.text` | `string` | 是 | 此音频片段的转录文本。 |
| `systemInstruction.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。设置说话人分离时存在。 |
| `systemInstruction.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的单词级转录和时序信息。设置 word_timestamp 时存在。 |
| `systemInstruction.parts.audioTranscription.words.word` | `string` | 是 | 单词的转录文本。 |
| `systemInstruction.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。单词相对于音频起点的起始时间偏移。 |
| `systemInstruction.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。单词相对于音频起点的结束时间偏移。 |
| `systemInstruction.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分的元数据，用于自定义其朗读或合成方式，例如指定说话人身份或说话风格。 |
| `systemInstruction.parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选的说话人名称。 |
| `systemInstruction.parts.speechMetadata.style` | `string` | 否 | 可选。语音合成的可选风格指令。 |
| `systemInstruction.role` | `string` | 否 | 可选。内容的生成者。必须为 'user' 或 'model'。在多轮对话中设置较为有用，否则可以留空或不设置。 |
| `contents` | `Content array` | 否 | 可选。仅输入。不可变。要缓存的内容。 |
| `contents.parts` | `Part array` | 否 | 构成单条消息的有序 `Part`。各部分可以具有不同的 MIME 类型。 |
| `contents.parts.data` | `Union type` | 否 | 联合字段 `data` 只能是以下之一： |
| `contents.parts.data.text` | `string` | 否 | 内联文本。 |
| `contents.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `contents.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。受支持类型的示例： - 图片：image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - 音频：audio/*, video/audio/s16le, video/audio/wav - 视频：video/* - 文本：text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - 应用：application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf 更多背景信息请参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `contents.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `contents.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用此 Blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 Blob 引用标识符。 |
| `contents.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及参数及其值。 |
| `contents.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `contents.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行该 `function_call` 并返回带有匹配 `id` 的响应。 |
| `contents.parts.data.functionCall.args` | `object` | 否 | 可选。JSON 对象格式的函数参数和值。 |
| `contents.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，其中包含表示 `FunctionDeclaration.name` 的字符串，以及包含函数任何输出的结构化 JSON 对象，该结果会作为模型上下文使用。 |
| `contents.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短划线，最大长度为 128。 |
| `contents.parts.data.functionResponse.response` | `object` | 是 | JSON 对象格式的函数响应。调用方可以使用任何符合函数语法的键来返回函数输出，例如 "output"、"result" 等。特别地，如果函数调用执行失败，响应可以带有 "error" 键，以向模型返回错误详情。可以通过一个仅包含单个 "$ref" 键的子对象来包含多模态内容，其值为承载该多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `contents.parts.data.functionResponse.id` | `string` | 否 | 可选。此响应所属函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `contents.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Part`。各部分可以具有不同的 IANA MIME 类型。 |
| `contents.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能是以下之一： |
| `contents.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `contents.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例： - image/png - image/jpeg 若提供不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `contents.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `contents.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。Blob 的显示名称。用于提供标签或文件名以区分 Blob，并从 `FunctionResponse.response` 引用该 Blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `contents.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `contents.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `contents.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参见[多模态函数响应](/docs/function-calling#multimodal) 和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `contents.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分文件数据，并从 `FunctionResponse.response` 引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `contents.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置每个部分的静态媒体预处理。联合字段 `metadata` 只能是以下之一： |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页（含）。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页（含）。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时使用默认文档处理（例如对 PDF 使用页面图片）。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图片。 `PAGE_TEXT`：提取的页面文本。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始，按工作簿顺序）。若未设置，则提取所有工作表。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并和格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图片。 |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `contents.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该部分的媒体进行理解处理。仅对视频部分（`inline_data` 或带视频 MIME 的 `file_data`）有意义。非视频部分会忽略此字段。 可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。 `STATIC`：固定帧率提取，所有帧都放入上下文。 `AGENTIC`：模型驱动的动态导航。推荐用于大多数使用场景。 |
| `contents.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `contents.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下之一： |
| `contents.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 给定媒体所使用的分词质量，用于 Gemini API 支持。 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `contents.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用会继续，将返回更多响应，从而把函数调用变为生成器。仅适用于 NON_BLOCKING 函数调用，其他情况会被忽略。若设为 false，后续响应将不再被考虑。允许在 `will_continue=False` 时返回空的 `response`，以表示函数调用已结束。这仍可能触发模型生成。若要避免触发生成并结束函数调用，请另外将 `scheduling` 设为 `SILENT`。 |
| `contents.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定响应应如何安排到对话中。仅适用于 NON_BLOCKING 函数调用，其他情况会被忽略。默认为 WHEN_IDLE。 可选值： `SCHEDULING_UNSPECIFIED`：此值未使用。 `SILENT`：仅将结果添加到对话上下文，不打断或触发生成。 `WHEN_IDLE`：将结果添加到对话上下文，并在不打断进行中生成的情况下提示生成输出。 `INTERRUPT`：将结果添加到对话上下文，打断进行中的生成并提示生成输出。 |
| `contents.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `contents.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `contents.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `contents.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用此文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `contents.parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成的、旨在被执行的代码。 |
| `contents.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。 可选值： `LANGUAGE_UNSPECIFIED`：未指定语言。不应使用该值。 `PYTHON`：Python >= 3.10，提供 numpy 和 simpy。Python 是默认语言。 |
| `contents.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `contents.parts.data.executableCode.id` | `string` | 否 | 可选。`ExecutableCode` 部分的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `contents.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `contents.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。 可选值： `OUTCOME_UNSPECIFIED`：未指定状态。不应使用该值。 `OUTCOME_OK`：代码执行成功完成。`output` 包含 stdout（如有）。 `OUTCOME_FAILED`：代码执行失败。`output` 包含 stderr 和 stdout（如有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `contents.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。此结果所属 `ExecutableCode` 部分的标识符。仅当相应的 `ExecutableCode` 具有 id 时才填充。 |
| `contents.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `contents.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测到应在服务端执行的工具调用时，会填充此字段。客户端应将该消息回传给 API。 |
| `contents.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。 可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，映射到 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解（如 GOOGLE_UNDERSTANDING_VIDEO）的隐形工具。 |
| `contents.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `contents.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `contents.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `contents.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行的输出。客户端会以执行相应 `ToolCall` 的结果填充此字段。 |
| `contents.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 一致。 可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，映射到 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，映射到 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，映射到 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，映射到 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，映射到 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），映射到用于多模态理解（如 GOOGLE_UNDERSTANDING_VIDEO）的隐形工具。 |
| `contents.parts.data.toolResponse.id` | `string` | 否 | 可选。此响应所属工具调用的标识符。 |
| `contents.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `contents.parts.metadata` | `Union type` | 否 | 控制数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置每个部分的静态媒体预处理。联合字段 `metadata` 只能是以下之一： |
| `contents.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `contents.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `contents.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `contents.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `contents.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页（含）。 |
| `contents.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页（含）。 |
| `contents.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时使用默认文档处理（例如对 PDF 使用页面图片）。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图片。 `PAGE_TEXT`：提取的页面文本。 |
| `contents.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `contents.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始，按工作簿顺序）。若未设置，则提取所有工作表。 |
| `contents.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。 可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并和格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图片。 |
| `contents.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `contents.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `contents.parts.thought` | `boolean` | 否 | 可选。表示该部分是否为模型的思考内容。 |
| `contents.parts.thoughtSignature` | `string` | 否 | 可选。思考内容的不透明签名，以便在后续请求中复用。 |
| `contents.parts.partMetadata` | `object` | 否 | 与 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪额外信息。例如，它可以是 Part 来源的文件或来源名称，也可以是复用一个或多个 Part 流的方式。 |
| `contents.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `contents.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下之一： |
| `contents.parts.mediaResolution.value.level` | `string enum` | 否 | 给定媒体所使用的分词质量，用于 Gemini API 支持。 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `contents.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该部分的媒体进行理解处理。仅对视频部分（`inline_data` 或带视频 MIME 的 `file_data`）有意义。非视频部分会忽略此字段。 可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为模型特定的处理方式。 `STATIC`：固定帧率提取，所有帧都放入上下文。 `AGENTIC`：模型驱动的动态导航。推荐用于大多数使用场景。 |
| `contents.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）转录。仅当此 Part 包含音频数据时才设置。 |
| `contents.parts.audioTranscription.text` | `string` | 是 | 此音频片段的转录文本。 |
| `contents.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识此音频片段说话人的标签（例如 "spk_1"、"spk_2"）。设置说话人分离时存在。 |
| `contents.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。详细的单词级转录和时序信息。设置 word_timestamp 时存在。 |
| `contents.parts.audioTranscription.words.word` | `string` | 是 | 单词的转录文本。 |
| `contents.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。单词相对于音频起点的起始时间偏移。 |
| `contents.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。单词相对于音频起点的结束时间偏移。 |
| `contents.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本部分的元数据，用于自定义其朗读或合成方式，例如指定说话人身份或说话风格。 |
| `contents.parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选的说话人名称。 |
| `contents.parts.speechMetadata.style` | `string` | 否 | 可选。语音合成的可选风格指令。 |
| `contents.role` | `string` | 否 | 可选。内容的生成者。必须为 'user' 或 'model'。在多轮对话中设置较为有用，否则可以留空或不设置。 |
| `tools` | `Tool array` | 否 | 可选。仅输入。不可变。模型可用于生成下一个响应的 `Tool` 列表。 |
| `tools.functionDeclarations` | `FunctionDeclaration array` | 否 | 可选。可供模型使用、可用于函数调用的 `FunctionDeclaration` 列表。模型或系统不会执行该函数。相反，定义的函数可能以带参数的 FunctionCall 形式返回给客户端执行。模型可能通过填充响应中的 FunctionCall 来决定调用这些函数的一个子集。下一轮对话可以包含带有 Content.role "function" 生成上下文的 FunctionResponse，供下一轮模型生成使用。 |
| `tools.functionDeclarations.name` | `string` | 是 | 函数名称。必须为 a-z、A-Z、0-9，或包含下划线、冒号、点和短划线，最大长度为 128。 |
| `tools.functionDeclarations.description` | `string` | 是 | 函数的简要说明。 |
| `tools.functionDeclarations.parameters` | `Schema` | 否 | 可选。描述此函数的参数。反映 Open API 3.03 的 Parameter Object。字符串键：参数名称，参数名称区分大小写。Schema 值：定义该参数所用类型的 Schema。 |
| `tools.functionDeclarations.parameters.type` | `Type` | 是 | 数据类型。 可选值： `TYPE_UNSPECIFIED`：未指定，不应使用。 `STRING`：字符串类型。 `NUMBER`：数字类型。 `INTEGER`：整数类型。 `BOOLEAN`：布尔类型。 `ARRAY`：数组类型。 `OBJECT`：对象类型。 `NULL`：空类型。 |
| `tools.functionDeclarations.parameters.format` | `string` | 否 | 可选。数据的格式。允许任意值，但大多数值不会触发任何特殊功能。 |
| `tools.functionDeclarations.parameters.title` | `string` | 否 | 可选。schema 的标题。 |
| `tools.functionDeclarations.parameters.description` | `string` | 否 | 可选。参数的简要说明。可包含用法示例。参数说明可以按 Markdown 格式书写。 |
| `tools.functionDeclarations.parameters.nullable` | `boolean` | 否 | 可选。表示值是否可以为 null。 |
| `tools.functionDeclarations.parameters.enum` | `string array` | 否 | 可选。格式为 enum 的 Type.STRING 元素的可能值。例如，我们可以定义一个 Direction 枚举：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `tools.functionDeclarations.parameters.items` | `Schema` | 否 | 可选。Type.ARRAY 元素的 Schema。 |
| `tools.functionDeclarations.parameters.maxItems` | `string` | 否 | 可选。Type.ARRAY 元素的最大数量。 |
| `tools.functionDeclarations.parameters.minItems` | `string` | 否 | 可选。Type.ARRAY 元素的最小数量。 |
| `tools.functionDeclarations.parameters.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `tools.functionDeclarations.parameters.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `tools.functionDeclarations.parameters.minProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最小数量。 |
| `tools.functionDeclarations.parameters.maxProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最大数量。 |
| `tools.functionDeclarations.parameters.minimum` | `number` | 否 | 可选。为 INTEGER 和 NUMBER 类型定义的 SCHEMA 字段。Type.INTEGER 和 Type.NUMBER 的最小值 |
| `tools.functionDeclarations.parameters.maximum` | `number` | 否 | 可选。Type.INTEGER 和 Type.NUMBER 的最大值 |
| `tools.functionDeclarations.parameters.minLength` | `string` | 否 | 可选。为 STRING 类型定义的 SCHEMA 字段。Type.STRING 的最小长度 |
| `tools.functionDeclarations.parameters.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `tools.functionDeclarations.parameters.pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于将字符串限制为正则表达式。 |
| `tools.functionDeclarations.parameters.example` | `object` | 否 | 可选。对象的示例。仅在对象为根对象时才会填充。 |
| `tools.functionDeclarations.parameters.anyOf` | `Schema array` | 否 | 可选。该值应根据列表中的任一（一个或多个）子 schema 进行校验。 |
| `tools.functionDeclarations.parameters.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 open api 规范中的标准字段。用于确定响应中属性的顺序。 |
| `tools.functionDeclarations.parameters.default` | `object` | 否 | 可选。字段的默认值。根据 JSON Schema，此字段面向文档生成器，不影响校验。因此这里包含该字段但会忽略它，以免发送带 `default` 字段的 schema 的开发者遇到未知字段错误。 |
| `tools.functionDeclarations.parametersJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述函数的参数。该 schema 必须描述一个对象，其属性即函数的参数。例如：`{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` 此字段与 `parameters` 互斥。 |
| `tools.functionDeclarations.response` | `Schema` | 否 | 可选。以 JSON Schema 格式描述此函数的输出。反映 Open API 3.03 的 Response Object。该 Schema 定义函数响应值所用的类型。 |
| `tools.functionDeclarations.response.type` | `Type` | 是 | 数据类型。 可选值： `TYPE_UNSPECIFIED`：未指定，不应使用。 `STRING`：字符串类型。 `NUMBER`：数字类型。 `INTEGER`：整数类型。 `BOOLEAN`：布尔类型。 `ARRAY`：数组类型。 `OBJECT`：对象类型。 `NULL`：空类型。 |
| `tools.functionDeclarations.response.format` | `string` | 否 | 可选。数据的格式。允许任意值，但大多数值不会触发任何特殊功能。 |
| `tools.functionDeclarations.response.title` | `string` | 否 | 可选。schema 的标题。 |
| `tools.functionDeclarations.response.description` | `string` | 否 | 可选。参数的简要说明。可包含用法示例。参数说明可以按 Markdown 格式书写。 |
| `tools.functionDeclarations.response.nullable` | `boolean` | 否 | 可选。表示值是否可以为 null。 |
| `tools.functionDeclarations.response.enum` | `string array` | 否 | 可选。格式为 enum 的 Type.STRING 元素的可能值。例如，我们可以定义一个 Direction 枚举：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `tools.functionDeclarations.response.items` | `Schema` | 否 | 可选。Type.ARRAY 元素的 Schema。 |
| `tools.functionDeclarations.response.maxItems` | `string` | 否 | 可选。Type.ARRAY 元素的最大数量。 |
| `tools.functionDeclarations.response.minItems` | `string` | 否 | 可选。Type.ARRAY 元素的最小数量。 |
| `tools.functionDeclarations.response.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `tools.functionDeclarations.response.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `tools.functionDeclarations.response.minProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最小数量。 |
| `tools.functionDeclarations.response.maxProperties` | `string` | 否 | 可选。Type.OBJECT 属性的最大数量。 |
| `tools.functionDeclarations.response.minimum` | `number` | 否 | 可选。为 INTEGER 和 NUMBER 类型定义的 SCHEMA 字段。Type.INTEGER 和 Type.NUMBER 的最小值 |
| `tools.functionDeclarations.response.maximum` | `number` | 否 | 可选。Type.INTEGER 和 Type.NUMBER 的最大值 |
| `tools.functionDeclarations.response.minLength` | `string` | 否 | 可选。为 STRING 类型定义的 SCHEMA 字段。Type.STRING 的最小长度 |
| `tools.functionDeclarations.response.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `tools.functionDeclarations.response.pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于将字符串限制为正则表达式。 |
| `tools.functionDeclarations.response.example` | `object` | 否 | 可选。对象的示例。仅在对象为根对象时才会填充。 |
| `tools.functionDeclarations.response.anyOf` | `Schema array` | 否 | 可选。该值应根据列表中的任一（一个或多个）子 schema 进行校验。 |
| `tools.functionDeclarations.response.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 open api 规范中的标准字段。用于确定响应中属性的顺序。 |
| `tools.functionDeclarations.response.default` | `object` | 否 | 可选。字段的默认值。根据 JSON Schema，此字段面向文档生成器，不影响校验。因此这里包含该字段但会忽略它，以免发送带 `default` 字段的 schema 的开发者遇到未知字段错误。 |
| `tools.functionDeclarations.responseJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述此函数的输出。schema 指定的值即函数的响应值。此字段与 `response` 互斥。 |
| `tools.functionDeclarations.behavior` | `string enum` | 否 | 可选。指定函数行为。目前仅 BidiGenerateContent 方法支持。 可选值： `UNSPECIFIED`：此值未使用。 `BLOCKING`：若设置，系统将等待接收函数响应后再继续对话。 `NON_BLOCKING`：若设置，系统不会等待接收函数响应，而是在维护用户与模型之间对话的同时，尝试在函数响应可用时处理它们。 |
| `tools.googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | 可选。由 Google 搜索提供支持的检索工具。 |
| `tools.googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | 指定给定来源的动态检索配置。 |
| `tools.googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | 动态检索中所用预测器的模式。 可选值： `MODE_UNSPECIFIED`：始终触发检索。 `MODE_DYNAMIC`：仅在系统认为必要时运行检索。 |
| `tools.googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | 动态检索中使用的阈值。若未设置，则使用系统默认值。 |
| `tools.codeExecution` | `CodeExecution` | 否 | 可选。使模型能够在生成过程中执行代码。 |
| `tools.googleSearch` | `GoogleSearch` | 否 | 可选。GoogleSearch 工具类型。在模型中支持 Google 搜索的工具，由 Google 提供支持。 |
| `tools.googleSearch.timeRangeFilter` | `Interval` | 否 | 可选。将搜索结果过滤到特定时间范围。如果客户设置了开始时间，则必须设置结束时间（反之亦然）。 |
| `tools.googleSearch.timeRangeFilter.startTime` | `string` | 否 | 可选。区间的起始（含）。若指定，与匹配该区间的时间戳必须等于或晚于起始时间。 |
| `tools.googleSearch.timeRangeFilter.endTime` | `string` | 否 | 可选。区间的结束（不含）。若指定，与匹配该区间的时间戳必须早于结束时间。 |
| `tools.googleSearch.searchTypes` | `SearchTypes` | 否 | 可选。要启用的搜索类型集合。若未设置，默认启用网页搜索。 |
| `tools.googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | 可选。启用网页搜索。仅返回文本结果。 |
| `tools.googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | 可选。启用图片搜索。返回图片字节。 |
| `tools.computerUse` | `ComputerUse` | 否 | 可选。支持模型直接与计算机交互的工具。启用后，会自动填充计算机使用专用的 Function Declaration。 |
| `tools.computerUse.environment` | `string enum` | 是 | 所操作的环境。 可选值： `ENVIRONMENT_UNSPECIFIED`：默认为浏览器。 `ENVIRONMENT_BROWSER`：在 Web 浏览器中操作。 `ENVIRONMENT_MOBILE`：在移动环境中操作。 `ENVIRONMENT_DESKTOP`：在桌面环境中操作。 |
| `tools.computerUse.excludedPredefinedFunctions` | `string array` | 否 | 可选。默认情况下，预定义函数会包含在最终模型调用中。其中一些可以明确排除在自动包含之外。这样做有两个目的：1. 使用更受限或不同的操作空间。2. 改进预定义函数的定义或指令。 |
| `tools.computerUse.enablePromptInjectionDetection` | `boolean` | 否 | 可选。是否在计算机使用请求上启用提示注入检测检查。 |
| `tools.computerUse.disabledSafetyPolicies` | `string enum array` | 否 | 可选。对计算机使用禁用的安全策略。 可选值： `SAFETY_POLICY_UNSPECIFIED`：未指定的安全策略。 `FINANCIAL_TRANSACTIONS`：金融交易的安全策略。 `SENSITIVE_DATA_MODIFICATION`：敏感数据修改的安全策略。 `COMMUNICATION_TOOL`：通信工具（例如 Gmail、Chat、Meet）的安全策略。 `ACCOUNT_CREATION`：账户创建的安全策略。 `DATA_MODIFICATION`：数据修改的安全策略。 `USER_CONSENT_MANAGEMENT`：用户同意管理的安全策略。 `LEGAL_TERMS_AND_AGREEMENTS`：法律条款和协议的安全策略。 |
| `tools.urlContext` | `UrlContext` | 否 | 可选。支持 URL 上下文检索的工具。 |
| `tools.fileSearch` | `FileSearch` | 否 | 可选。FileSearch 工具类型。从语义检索语料库中检索知识的工具。 |
| `tools.fileSearch.fileSearchStoreNames` | `string array` | 是 | 要从中检索的 file_search_store 名称。示例：`fileSearchStores/my-file-search-store-123` |
| `tools.fileSearch.topK` | `integer` | 否 | 可选。要检索的语义检索分块数量。 |
| `tools.fileSearch.metadataFilter` | `string` | 否 | 可选。应用于语义检索文档和分块的元数据过滤器。 |
| `tools.mcpServers` | `McpServer array` | 否 | 可选。要连接的 MCP 服务器。 |
| `tools.mcpServers.transport` | `Union type` | 否 | 用于连接 MCP 服务器（MCPServer）的传输方式。联合字段 `transport` 只能是以下之一： |
| `tools.mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | 可以流式传输 HTTP 请求和响应的传输方式。 |
| `tools.mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | MCP 服务器（MCPServer）端点的完整 URL。示例："https://api.example.com/mcp" |
| `tools.mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | 可选：按需提供的身份验证标头、超时等字段。 |
| `tools.mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | 常规操作的 HTTP 超时时间。 |
| `tools.mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | SSE 读取操作的超时时间。 |
| `tools.mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | 传输关闭时是否关闭客户端会话。 |
| `tools.mcpServers.name` | `string` | 否 | MCP 服务器（MCPServer）的名称。 |
| `tools.googleMaps` | `GoogleMaps` | 否 | 可选。允许使用与用户查询相关的地理空间上下文为模型响应提供依据的工具。 |
| `tools.googleMaps.enableWidget` | `boolean` | 否 | 可选。是否在响应的 GroundingMetadata 中返回小组件上下文令牌。开发者可以使用该小组件上下文令牌渲染 Google Maps 小组件，其中包含与模型在响应中引用的地点相关的地理空间上下文。 |
| `toolConfig` | `ToolConfig` | 否 | 可选。仅输入。不可变。工具配置。此配置由所有工具共享。 |
| `toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | 可选。函数调用配置。 |
| `toolConfig.functionCallingConfig.mode` | `string enum` | 否 | 可选。指定函数调用的执行模式。若未指定，默认值将设为 AUTO。 可选值： `MODE_UNSPECIFIED`：未指定的函数调用模式。不应使用该值。 `AUTO`：默认模型行为，模型自行决定预测函数调用或自然语言响应。 `ANY`：模型被限制为始终只预测函数调用。若设置了 "allowed_function_names"，预测的函数调用将限于 "allowed_function_names" 中的任意一个，否则预测的函数调用将是所提供 "function_declarations" 中的任意一个。 `NONE`：模型不会预测任何函数调用。其行为与不传入任何函数声明时相同。 `VALIDATED`：模型自行决定预测函数调用或自然语言响应，但会通过约束解码验证函数调用。若设置了 "allowed_function_names"，预测的函数调用将限于 "allowed_function_names" 中的任意一个，否则预测的函数调用将是所提供 "function_declarations" 中的任意一个。 |
| `toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | 可选。一组函数名称，提供后将限制模型可调用的函数。仅当 Mode 为 ANY 或 VALIDATED 时才应设置。函数名称应与 [FunctionDeclaration.name] 匹配。设置后，模型只会从允许的函数名称中预测函数调用。 |
| `toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | 可选。检索配置。 |
| `toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | 可选。用户的位置。 |
| `toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | 以度表示的纬度。必须处于 [-90.0, +90.0] 范围内。 |
| `toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | 以度表示的经度。必须处于 [-180.0, +180.0] 范围内。 |
| `toolConfig.retrievalConfig.languageCode` | `string` | 否 | 可选。用户的语言代码。用于内容语言。使用 [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 定义的语言标签。 |
| `toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | 可选。若为 true，API 响应将在 `Content` 消息中包含服务端工具调用和响应。这使客户端能够观察服务器的工具交互。 |


**请求示例** 


:::tabs

@tab 基础用法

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

@tab 按名称获取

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

@tab 基于聊天记录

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


## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 不可变。用于缓存内容的 `Model` 名称。格式：`models/{model}` |
| `expiration` | `Union type` | 否 | 指定此资源的过期时间。联合字段 `expiration` 只能是以下之一： |
| `expiration.expireTime` | `string` | 否 | 此资源被视为过期的 UTC 时间戳。无论输入时发送了什么，输出时*始终*提供此项。 |
| `name` | `string` | 否 | 仅输出。标识符。引用缓存内容的资源名称。格式：`cachedContents/{id}` |
| `displayName` | `string` | 否 | 可选。不可变。缓存内容的用户生成、有意义的显示名称。最多 128 个 Unicode 字符。 |
| `createTime` | `string` | 否 | 仅输出。缓存条目的创建时间。 |
| `updateTime` | `string` | 否 | 仅输出。缓存条目的最后更新时间（UTC 时间）。 |
| `usageMetadata` | `CachedContentUsageMetadata` | 否 | 仅输出。缓存内容使用情况的元数据。 |
| `usageMetadata.totalTokenCount` | `integer` | 否 | 缓存内容消耗的令牌总数。 |
