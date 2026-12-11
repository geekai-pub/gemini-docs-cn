---
title: 更新缓存内容
description: 更新缓存内容：`PATCH /v1beta/cachedContents/{id}` 的参数、请求体与响应字段的中文说明。
updated: 2026-12-11
---


`PATCH` `https://generativelanguage.googleapis.com/v1beta/cachedContents/{id}`

更新 CachedContent 资源（只有过期时间可以更新）。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 缓存的 content ID。用于构成资源名 `cachedContents/{id}`。 |
| `updateMask` | `string` | 否 | 要更新的字段列表。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 不可变。用于缓存内容的 `Model` 名称。格式：`models/{model}` |
| `expiration` | `Union type` | 否 | 指定该资源何时过期。联合字段 `expiration` 只能是以下各项之一： |
| `expiration.expireTime` | `string` | 否 | 该资源被视为过期的 UTC 时间戳。无论输入时传入什么，输出中*始终*提供该字段。 |
| `expiration.ttl` | `string` | 否 | 仅输入。该资源的新 TTL，仅输入。 |
| `displayName` | `string` | 否 | 可选。不可变。用户为缓存内容生成的有明确含义的显示名称。最多 128 个 Unicode 字符。 |
| `systemInstruction` | `Content` | 否 | 可选。仅输入。不可变。由开发者设置的系统指令。目前仅支持文本。 |
| `systemInstruction.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各个 Part 可以具有不同的 MIME 类型。 |
| `systemInstruction.parts.data` | `Union type` | 否 | 联合字段 `data` 只能是以下各项之一： |
| `systemInstruction.parts.data.text` | `string` | 否 | 内联文本。 |
| `systemInstruction.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `systemInstruction.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。受支持类型的示例： - 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息请参阅[受支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `systemInstruction.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `systemInstruction.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定用于向模型引用该 blob 的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 blob 的引用标识符。 |
| `systemInstruction.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及参数及其值。 |
| `systemInstruction.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `systemInstruction.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行该 `function_call` 并返回带有匹配 `id` 的响应。 |
| `systemInstruction.parts.data.functionCall.args` | `object` | 否 | 可选。以 JSON 对象格式表示的函数参数及其值。 |
| `systemInstruction.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，其中包含表示 `FunctionDeclaration.name` 的字符串，以及一个结构化 JSON 对象，该对象包含函数产生的任何输出，用作模型的上下文。 |
| `systemInstruction.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `systemInstruction.parts.data.functionResponse.response` | `object` | 是 | 以 JSON 对象格式表示的函数响应。调用方可以使用任何符合该函数语法的键来返回函数输出，例如 "output"、"result" 等。特别地，如果函数调用执行失败，响应可以带有一个 "error" 键，以便把错误详情返回给模型。多媒体内容可以通过包含单个 "$ref" 键的子对象来纳入，该键的值为承载多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `systemInstruction.parts.data.functionResponse.id` | `string` | 否 | 可选。该响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `systemInstruction.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成一条函数响应的有序 `Parts`。各个 Part 可以具有不同的 IANA MIME 类型。 |
| `systemInstruction.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能是以下各项之一： |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例： - image/png - image/jpeg 如果提供了不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[受支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `systemInstruction.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分不同的 blob，并从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。如果提供了不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[多模态函数响应](/docs/function-calling#multimodal)和[受支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `systemInstruction.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分不同的文件数据，并从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能是以下各项之一： |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页码（包含该页）。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页码（包含该页）。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认的文档处理方式（例如对 PDF 返回页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取出的页面文本。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的完整已占用区域。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表的索引（从 1 开始），按工作簿中的顺序编号。如果未设置，则提取所有工作表。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并项与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `systemInstruction.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解该 part 的媒体而采用的处理方式。仅对视频 part 有意义（`inline_data` 或使用视频 mime 的 `file_data`）。非视频 part 会忽略此字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为与模型相关的处理方式。 `STATIC`：固定速率抽帧。所有帧都会放入上下文中。 `AGENTIC`：由模型驱动的动态导航。建议在大多数用例中使用。 |
| `systemInstruction.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `systemInstruction.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下各项之一： |
| `systemInstruction.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。用于 Gemini API 支持。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `systemInstruction.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用仍在继续，后续还会返回更多响应，从而把函数调用变为生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。如果设为 false，则后续响应将不再被考虑。可以返回空的 `response` 并将 `will_continue=False`，以表示函数调用已结束。这仍可能触发模型生成。若想避免触发生成并结束函数调用，请额外把 `scheduling` 设置为 `SILENT`。 |
| `systemInstruction.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定该响应应如何安排到对话中。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未使用。 `SILENT`：仅把结果添加到对话上下文中，不中断也不触发生成。 `WHEN_IDLE`：把结果添加到对话上下文中，并在不中断进行中的生成的情况下提示模型生成输出。 `INTERRUPT`：把结果添加到对话上下文中，中断进行中的生成并提示模型生成输出。 |
| `systemInstruction.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `systemInstruction.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `systemInstruction.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `systemInstruction.parts.data.fileData.displayName` | `string` | 否 | 可选。指定用于向模型引用该文件的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件的引用标识符。 |
| `systemInstruction.parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成、用于执行的代码。 |
| `systemInstruction.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言。不应使用该值。 `PYTHON`：Python >= 3.10，可使用 numpy 和 simpy。Python 是默认语言。 |
| `systemInstruction.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `systemInstruction.parts.data.executableCode.id` | `string` | 否 | 可选。该 `ExecutableCode` part 的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `systemInstruction.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `systemInstruction.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值： `OUTCOME_UNSPECIFIED`：未指定状态。不应使用该值。 `OUTCOME_OK`：代码执行成功完成。如果存在 stdout，则包含在 `output` 中。 `OUTCOME_FAILED`：代码执行失败。如果存在 stderr 和 stdout，则包含在 `output` 中。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行耗时过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `systemInstruction.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。该结果所对应的 `ExecutableCode` part 的标识符。仅当相应的 `ExecutableCode` 带有 id 时才会填充。 |
| `systemInstruction.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他说明。 |
| `systemInstruction.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测应调用某个在服务端执行的工具时，会填充该字段。客户端应将该消息原样回传给 API。 |
| `systemInstruction.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定的工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），对应用于多模态理解的非可见工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `systemInstruction.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `systemInstruction.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `systemInstruction.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `systemInstruction.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行产生的输出。客户端会填充该字段，放入执行相应 `ToolCall` 的结果。 |
| `systemInstruction.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定的工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），对应用于多模态理解的非可见工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `systemInstruction.parts.data.toolResponse.id` | `string` | 否 | 可选。该响应所对应的工具调用的标识符。 |
| `systemInstruction.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `systemInstruction.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能是以下各项之一： |
| `systemInstruction.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `systemInstruction.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `systemInstruction.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `systemInstruction.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `systemInstruction.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页码（包含该页）。 |
| `systemInstruction.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页码（包含该页）。 |
| `systemInstruction.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认的文档处理方式（例如对 PDF 返回页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取出的页面文本。 |
| `systemInstruction.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的完整已占用区域。 |
| `systemInstruction.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表的索引（从 1 开始），按工作簿中的顺序编号。如果未设置，则提取所有工作表。 |
| `systemInstruction.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并项与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `systemInstruction.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `systemInstruction.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `systemInstruction.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `systemInstruction.parts.thought` | `boolean` | 否 | 可选。表示该 part 是否为模型的思考内容。 |
| `systemInstruction.parts.thoughtSignature` | `string` | 否 | 可选。用于表示思考内容的不透明签名，以便在后续请求中复用。 |
| `systemInstruction.parts.partMetadata` | `object` | 否 | 与该 Part 关联的自定义元数据。使用 genai.Part 作为内容表示形式的智能体可能需要跟踪这些附加信息。例如，它可以是该 Part 来源的文件/源名称，或者用于多路复用多个 Part 流的方式。 |
| `systemInstruction.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `systemInstruction.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下各项之一： |
| `systemInstruction.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。用于 Gemini API 支持。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `systemInstruction.parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解该 part 的媒体而采用的处理方式。仅对视频 part 有意义（`inline_data` 或使用视频 mime 的 `file_data`）。非视频 part 会忽略此字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为与模型相关的处理方式。 `STATIC`：固定速率抽帧。所有帧都会放入上下文中。 `AGENTIC`：由模型驱动的动态导航。建议在大多数用例中使用。 |
| `systemInstruction.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）的转录内容。仅当该 Part 包含音频数据时才会设置。 |
| `systemInstruction.parts.audioTranscription.text` | `string` | 是 | 该音频片段的转录文本。 |
| `systemInstruction.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识该音频片段说话人的标签（例如 "spk_1"、"spk_2"）。当设置了说话人分离（diarization）时存在。 |
| `systemInstruction.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。词级别的详细转录与时间信息。当设置了 word_timestamp 时存在。 |
| `systemInstruction.parts.audioTranscription.words.word` | `string` | 是 | 该词的转录文本。 |
| `systemInstruction.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移量。 |
| `systemInstruction.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移量。 |
| `systemInstruction.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本 part 的元数据，用于自定义其朗读或合成方式，例如指定说话人身份或说话风格。 |
| `systemInstruction.parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `systemInstruction.parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `systemInstruction.role` | `string` | 否 | 可选。内容的产生方。必须是 'user' 或 'model'。在多轮对话中设置该字段会很有用，否则可以留空或不设置。 |
| `contents` | `Content array` | 否 | 可选。仅输入。不可变。要缓存的内容。 |
| `contents.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各个 Part 可以具有不同的 MIME 类型。 |
| `contents.parts.data` | `Union type` | 否 | 联合字段 `data` 只能是以下各项之一： |
| `contents.parts.data.text` | `string` | 否 | 内联文本。 |
| `contents.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `contents.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。受支持类型的示例： - 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多背景信息请参阅[受支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `contents.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `contents.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定用于向模型引用该 blob 的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 blob 的引用标识符。 |
| `contents.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及参数及其值。 |
| `contents.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `contents.parts.data.functionCall.id` | `string` | 否 | 可选。函数调用的唯一标识符。若已填充，客户端应执行该 `function_call` 并返回带有匹配 `id` 的响应。 |
| `contents.parts.data.functionCall.args` | `object` | 否 | 可选。以 JSON 对象格式表示的函数参数及其值。 |
| `contents.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，其中包含表示 `FunctionDeclaration.name` 的字符串，以及一个结构化 JSON 对象，该对象包含函数产生的任何输出，用作模型的上下文。 |
| `contents.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须为 a-z、A-Z、0-9，或包含下划线和短横线，最大长度为 128。 |
| `contents.parts.data.functionResponse.response` | `object` | 是 | 以 JSON 对象格式表示的函数响应。调用方可以使用任何符合该函数语法的键来返回函数输出，例如 "output"、"result" 等。特别地，如果函数调用执行失败，响应可以带有一个 "error" 键，以便把错误详情返回给模型。多媒体内容可以通过包含单个 "$ref" 键的子对象来纳入，该键的值为承载多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `contents.parts.data.functionResponse.id` | `string` | 否 | 可选。该响应所对应的函数调用的标识符。由客户端填充，以匹配相应的函数调用 `id`。 |
| `contents.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成一条函数响应的有序 `Parts`。各个 Part 可以具有不同的 IANA MIME 类型。 |
| `contents.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应部分的数据。联合字段 `data` 只能是以下各项之一： |
| `contents.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `contents.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例： - image/png - image/jpeg 如果提供了不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[受支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `contents.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `contents.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。blob 的显示名称。用于提供标签或文件名以区分不同的 blob，并从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `contents.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `contents.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `contents.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。如果提供了不受支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[多模态函数响应](/docs/function-calling#multimodal)和[受支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `contents.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。文件的显示名称。用于提供标签或文件名以区分不同的文件数据，并从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `contents.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能是以下各项之一： |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页码（包含该页）。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页码（包含该页）。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认的文档处理方式（例如对 PDF 返回页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取出的页面文本。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的完整已占用区域。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表的索引（从 1 开始），按工作簿中的顺序编号。如果未设置，则提取所有工作表。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并项与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `contents.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解该 part 的媒体而采用的处理方式。仅对视频 part 有意义（`inline_data` 或使用视频 mime 的 `file_data`）。非视频 part 会忽略此字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为与模型相关的处理方式。 `STATIC`：固定速率抽帧。所有帧都会放入上下文中。 `AGENTIC`：由模型驱动的动态导航。建议在大多数用例中使用。 |
| `contents.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `contents.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下各项之一： |
| `contents.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。用于 Gemini API 支持。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `contents.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用仍在继续，后续还会返回更多响应，从而把函数调用变为生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。如果设为 false，则后续响应将不再被考虑。可以返回空的 `response` 并将 `will_continue=False`，以表示函数调用已结束。这仍可能触发模型生成。若想避免触发生成并结束函数调用，请额外把 `scheduling` 设置为 `SILENT`。 |
| `contents.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定该响应应如何安排到对话中。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未使用。 `SILENT`：仅把结果添加到对话上下文中，不中断也不触发生成。 `WHEN_IDLE`：把结果添加到对话上下文中，并在不中断进行中的生成的情况下提示模型生成输出。 `INTERRUPT`：把结果添加到对话上下文中，中断进行中的生成并提示模型生成输出。 |
| `contents.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `contents.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `contents.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `contents.parts.data.fileData.displayName` | `string` | 否 | 可选。指定用于向模型引用该文件的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件的引用标识符。 |
| `contents.parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成、用于执行的代码。 |
| `contents.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言。不应使用该值。 `PYTHON`：Python >= 3.10，可使用 numpy 和 simpy。Python 是默认语言。 |
| `contents.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `contents.parts.data.executableCode.id` | `string` | 否 | 可选。该 `ExecutableCode` part 的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `contents.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `contents.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果。可选值： `OUTCOME_UNSPECIFIED`：未指定状态。不应使用该值。 `OUTCOME_OK`：代码执行成功完成。如果存在 stdout，则包含在 `output` 中。 `OUTCOME_FAILED`：代码执行失败。如果存在 stderr 和 stdout，则包含在 `output` 中。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行耗时过长，已被取消。可能存在也可能不存在部分 `output`。 |
| `contents.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。该结果所对应的 `ExecutableCode` part 的标识符。仅当相应的 `ExecutableCode` 带有 id 时才会填充。 |
| `contents.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他说明。 |
| `contents.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测应调用某个在服务端执行的工具时，会填充该字段。客户端应将该消息原样回传给 API。 |
| `contents.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定的工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），对应用于多模态理解的非可见工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `contents.parts.data.toolCall.id` | `string` | 否 | 可选。工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `contents.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `contents.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `contents.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行产生的输出。客户端会填充该字段，放入执行相应 `ToolCall` 的结果。 |
| `contents.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与相应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定的工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理工具类型（例如视频、音频等），对应用于多模态理解的非可见工具，例如 GOOGLE_UNDERSTANDING_VIDEO。 |
| `contents.parts.data.toolResponse.id` | `string` | 否 | 可选。该响应所对应的工具调用的标识符。 |
| `contents.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `contents.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能是以下各项之一： |
| `contents.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移量。 |
| `contents.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移量。 |
| `contents.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。如果未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `contents.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转录文本。 |
| `contents.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。从 1 开始的起始页码（包含该页）。 |
| `contents.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。从 1 开始的结束页码（包含该页）。 |
| `contents.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。当未设置 DocumentMetadata 时，使用默认的文档处理方式（例如对 PDF 返回页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取出的页面文本。 |
| `contents.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要提取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的完整已占用区域。 |
| `contents.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要提取的工作表的索引（从 1 开始），按工作簿中的顺序编号。如果未设置，则提取所有工作表。 |
| `contents.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。如果为空，当设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并项与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `contents.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式提供时才应指定该元数据。 |
| `contents.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移量，相对于音频流的起始位置。 |
| `contents.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移量，相对于音频流的起始位置。 |
| `contents.parts.thought` | `boolean` | 否 | 可选。表示该 part 是否为模型的思考内容。 |
| `contents.parts.thoughtSignature` | `string` | 否 | 可选。用于表示思考内容的不透明签名，以便在后续请求中复用。 |
| `contents.parts.partMetadata` | `object` | 否 | 与该 Part 关联的自定义元数据。使用 genai.Part 作为内容表示形式的智能体可能需要跟踪这些附加信息。例如，它可以是该 Part 来源的文件/源名称，或者用于多路复用多个 Part 流的方式。 |
| `contents.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `contents.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能是以下各项之一： |
| `contents.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。用于 Gemini API 支持。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `contents.parts.mediaProcessing` | `string enum` | 否 | 可选。模型为理解该 part 的媒体而采用的处理方式。仅对视频 part 有意义（`inline_data` 或使用视频 mime 的 `file_data`）。非视频 part 会忽略此字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为与模型相关的处理方式。 `STATIC`：固定速率抽帧。所有帧都会放入上下文中。 `AGENTIC`：由模型驱动的动态导航。建议在大多数用例中使用。 |
| `contents.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）的转录内容。仅当该 Part 包含音频数据时才会设置。 |
| `contents.parts.audioTranscription.text` | `string` | 是 | 该音频片段的转录文本。 |
| `contents.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识该音频片段说话人的标签（例如 "spk_1"、"spk_2"）。当设置了说话人分离（diarization）时存在。 |
| `contents.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。词级别的详细转录与时间信息。当设置了 word_timestamp 时存在。 |
| `contents.parts.audioTranscription.words.word` | `string` | 是 | 该词的转录文本。 |
| `contents.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间起始偏移量。 |
| `contents.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起始位置的时间结束偏移量。 |
| `contents.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本 part 的元数据，用于自定义其朗读或合成方式，例如指定说话人身份或说话风格。 |
| `contents.parts.speechMetadata.speaker` | `string` | 否 | 可选。用于多说话人合成的可选说话人名称。 |
| `contents.parts.speechMetadata.style` | `string` | 否 | 可选。用于语音合成的可选风格指令。 |
| `contents.role` | `string` | 否 | 可选。内容的产生方。必须是 'user' 或 'model'。在多轮对话中设置该字段会很有用，否则可以留空或不设置。 |
| `tools` | `Tool array` | 否 | 可选。仅输入。不可变。模型可用于生成下一个响应的一组 `Tools` |
| `tools.functionDeclarations` | `FunctionDeclaration array` | 否 | 可选。模型可用的一组 `FunctionDeclarations`，可用于函数调用。模型或系统不会执行该函数。相反，所定义的函数可能以带参数的 FunctionCall 形式返回给客户端执行。模型可以通过在响应中填充 FunctionCall 来决定调用这些函数的一个子集。下一轮对话可能包含一个带 Content.role "function" 的 FunctionResponse，作为下一模型轮次的生成上下文。 |
| `tools.functionDeclarations.name` | `string` | 是 | 该函数的名称。必须为 a-z、A-Z、0-9，或包含下划线、冒号、点和短横线，最大长度为 128。 |
| `tools.functionDeclarations.description` | `string` | 是 | 对该函数的简短描述。 |
| `tools.functionDeclarations.parameters` | `Schema` | 否 | 可选。描述该函数的参数。对应 Open API 3.03 的 Parameter Object：字符串键为参数名，参数名区分大小写；Schema 值为定义该参数所用类型的 Schema。 |
| `tools.functionDeclarations.parameters.type` | `Type` | 是 | 数据类型。可选值： `TYPE_UNSPECIFIED`：未指定，不应使用。 `STRING`：字符串类型。 `NUMBER`：数字类型。 `INTEGER`：整数类型。 `BOOLEAN`：布尔类型。 `ARRAY`：数组类型。 `OBJECT`：对象类型。 `NULL`：空类型。 |
| `tools.functionDeclarations.parameters.format` | `string` | 否 | 可选。数据的格式。允许任何值，但大多数值不会触发任何特殊功能。 |
| `tools.functionDeclarations.parameters.title` | `string` | 否 | 可选。该 schema 的标题。 |
| `tools.functionDeclarations.parameters.description` | `string` | 否 | 可选。对该参数的简短描述。其中可以包含用法示例。参数描述可以使用 Markdown 格式。 |
| `tools.functionDeclarations.parameters.nullable` | `boolean` | 否 | 可选。表示该值是否可以为 null。 |
| `tools.functionDeclarations.parameters.enum` | `string array` | 否 | 可选。Type.STRING 且格式为 enum 的元素的可选值。例如我们可以定义一个枚举 Direction 为：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `tools.functionDeclarations.parameters.items` | `Schema` | 否 | 可选。Type.ARRAY 各元素的 Schema。 |
| `tools.functionDeclarations.parameters.maxItems` | `string` | 否 | 可选。Type.ARRAY 的元素最大数量。 |
| `tools.functionDeclarations.parameters.minItems` | `string` | 否 | 可选。Type.ARRAY 的元素最小数量。 |
| `tools.functionDeclarations.parameters.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `tools.functionDeclarations.parameters.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `tools.functionDeclarations.parameters.minProperties` | `string` | 否 | 可选。Type.OBJECT 的属性最小数量。 |
| `tools.functionDeclarations.parameters.maxProperties` | `string` | 否 | 可选。Type.OBJECT 的属性最大数量。 |
| `tools.functionDeclarations.parameters.minimum` | `number` | 否 | 可选。用于 TYPE INTEGER 和 NUMBER 的 SCHEMA 字段。Type.INTEGER 与 Type.NUMBER 的最小值 |
| `tools.functionDeclarations.parameters.maximum` | `number` | 否 | 可选。Type.INTEGER 与 Type.NUMBER 的最大值 |
| `tools.functionDeclarations.parameters.minLength` | `string` | 否 | 可选。用于 TYPE STRING 的 SCHEMA 字段。Type.STRING 的最小长度 |
| `tools.functionDeclarations.parameters.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `tools.functionDeclarations.parameters.pattern` | `string` | 否 | 可选。Type.STRING 的模式（pattern），用于把字符串限制为匹配某个正则表达式。 |
| `tools.functionDeclarations.parameters.example` | `object` | 否 | 可选。对象的示例。仅当该对象为根对象时才会填充。 |
| `tools.functionDeclarations.parameters.anyOf` | `Schema array` | 否 | 可选。该值应针对列表中的任意一个（或多个）子 schema 进行校验。 |
| `tools.functionDeclarations.parameters.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 Open API 规范中的标准字段。用于确定响应中各属性的顺序。 |
| `tools.functionDeclarations.parameters.default` | `object` | 否 | 可选。该字段的默认值。按照 JSON Schema 的规定，该字段面向文档生成器，不影响校验。因此此处包含但忽略它，以便发送带 `default` 字段 schema 的开发者不会收到未知字段错误。 |
| `tools.functionDeclarations.parametersJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述该函数的参数。该 schema 必须描述一个对象，其属性即为该函数的参数。例如：`{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` 该字段与 `parameters` 互斥。 |
| `tools.functionDeclarations.response` | `Schema` | 否 | 可选。以 JSON Schema 格式描述该函数的输出。对应 Open API 3.03 的 Response Object。该 Schema 定义该函数响应值所用的类型。 |
| `tools.functionDeclarations.response.type` | `Type` | 是 | 数据类型。可选值： `TYPE_UNSPECIFIED`：未指定，不应使用。 `STRING`：字符串类型。 `NUMBER`：数字类型。 `INTEGER`：整数类型。 `BOOLEAN`：布尔类型。 `ARRAY`：数组类型。 `OBJECT`：对象类型。 `NULL`：空类型。 |
| `tools.functionDeclarations.response.format` | `string` | 否 | 可选。数据的格式。允许任何值，但大多数值不会触发任何特殊功能。 |
| `tools.functionDeclarations.response.title` | `string` | 否 | 可选。该 schema 的标题。 |
| `tools.functionDeclarations.response.description` | `string` | 否 | 可选。对该参数的简短描述。其中可以包含用法示例。参数描述可以使用 Markdown 格式。 |
| `tools.functionDeclarations.response.nullable` | `boolean` | 否 | 可选。表示该值是否可以为 null。 |
| `tools.functionDeclarations.response.enum` | `string array` | 否 | 可选。Type.STRING 且格式为 enum 的元素的可选值。例如我们可以定义一个枚举 Direction 为：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `tools.functionDeclarations.response.items` | `Schema` | 否 | 可选。Type.ARRAY 各元素的 Schema。 |
| `tools.functionDeclarations.response.maxItems` | `string` | 否 | 可选。Type.ARRAY 的元素最大数量。 |
| `tools.functionDeclarations.response.minItems` | `string` | 否 | 可选。Type.ARRAY 的元素最小数量。 |
| `tools.functionDeclarations.response.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `tools.functionDeclarations.response.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `tools.functionDeclarations.response.minProperties` | `string` | 否 | 可选。Type.OBJECT 的属性最小数量。 |
| `tools.functionDeclarations.response.maxProperties` | `string` | 否 | 可选。Type.OBJECT 的属性最大数量。 |
| `tools.functionDeclarations.response.minimum` | `number` | 否 | 可选。用于 TYPE INTEGER 和 NUMBER 的 SCHEMA 字段。Type.INTEGER 与 Type.NUMBER 的最小值 |
| `tools.functionDeclarations.response.maximum` | `number` | 否 | 可选。Type.INTEGER 与 Type.NUMBER 的最大值 |
| `tools.functionDeclarations.response.minLength` | `string` | 否 | 可选。用于 TYPE STRING 的 SCHEMA 字段。Type.STRING 的最小长度 |
| `tools.functionDeclarations.response.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `tools.functionDeclarations.response.pattern` | `string` | 否 | 可选。Type.STRING 的模式（pattern），用于把字符串限制为匹配某个正则表达式。 |
| `tools.functionDeclarations.response.example` | `object` | 否 | 可选。对象的示例。仅当该对象为根对象时才会填充。 |
| `tools.functionDeclarations.response.anyOf` | `Schema array` | 否 | 可选。该值应针对列表中的任意一个（或多个）子 schema 进行校验。 |
| `tools.functionDeclarations.response.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。不是 Open API 规范中的标准字段。用于确定响应中各属性的顺序。 |
| `tools.functionDeclarations.response.default` | `object` | 否 | 可选。该字段的默认值。按照 JSON Schema 的规定，该字段面向文档生成器，不影响校验。因此此处包含但忽略它，以便发送带 `default` 字段 schema 的开发者不会收到未知字段错误。 |
| `tools.functionDeclarations.responseJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述该函数的输出。由 schema 指定的值即为该函数的响应值。该字段与 `response` 互斥。 |
| `tools.functionDeclarations.behavior` | `string enum` | 否 | 可选。指定函数的行为（Behavior）。目前仅 BidiGenerateContent 方法支持。可选值： `UNSPECIFIED`：该值未使用。 `BLOCKING`：若设置，系统会等待收到函数响应后再继续对话。 `NON_BLOCKING`：若设置，系统不会等待收到函数响应，而是在函数响应到达时尽可能处理，同时维持用户与模型之间的对话。 |
| `tools.googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | 可选。由 Google 搜索提供支持的检索工具。 |
| `tools.googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | 指定给定来源的动态检索配置。 |
| `tools.googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | 动态检索中所用预测器的模式。可选值： `MODE_UNSPECIFIED`：总是触发检索。 `MODE_DYNAMIC`：仅在系统判断必要时才执行检索。 |
| `tools.googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | 动态检索中使用的阈值。如果未设置，将使用系统默认值。 |
| `tools.codeExecution` | `CodeExecution` | 否 | 可选。使模型能够在生成过程中执行代码。 |
| `tools.googleSearch` | `GoogleSearch` | 否 | 可选。GoogleSearch 工具类型。用于在 Model 中支持 Google 搜索的工具。由 Google 提供支持。 |
| `tools.googleSearch.timeRangeFilter` | `Interval` | 否 | 可选。把搜索结果过滤到特定时间范围。如果客户设置了开始时间，就必须设置结束时间（反之亦然）。 |
| `tools.googleSearch.timeRangeFilter.startTime` | `string` | 否 | 可选。区间的起始（包含）。若指定，匹配该区间的时间戳必须等于或晚于该起始时间。 |
| `tools.googleSearch.timeRangeFilter.endTime` | `string` | 否 | 可选。区间的结束（不包含）。若指定，匹配该区间的时间戳必须早于该结束时间。 |
| `tools.googleSearch.searchTypes` | `SearchTypes` | 否 | 可选。要启用的搜索类型集合。如果未设置，默认启用网页搜索。 |
| `tools.googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | 可选。启用网页搜索。仅返回文本结果。 |
| `tools.googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | 可选。启用图片搜索。会返回图片字节。 |
| `tools.computerUse` | `ComputerUse` | 否 | 可选。支持模型直接与计算机交互的工具。若启用，会自动填充 computer-use 专用的 Function Declarations。 |
| `tools.computerUse.environment` | `string enum` | 是 | 所操作的环境。可选值： `ENVIRONMENT_UNSPECIFIED`：默认为浏览器。 `ENVIRONMENT_BROWSER`：在网页浏览器中操作。 `ENVIRONMENT_MOBILE`：在移动环境中操作。 `ENVIRONMENT_DESKTOP`：在桌面环境中操作。 |
| `tools.computerUse.excludedPredefinedFunctions` | `string array` | 否 | 可选。默认情况下，预定义函数会包含在最终的模型调用中。其中一些可以被显式排除在自动包含之外。这有两个用途：1. 使用更受限/不同的动作空间。2. 改进预定义函数的定义/指令。 |
| `tools.computerUse.enablePromptInjectionDetection` | `boolean` | 否 | 可选。是否对 computer-use 请求启用提示注入（prompt injection）检测。 |
| `tools.computerUse.disabledSafetyPolicies` | `string enum array` | 否 | 可选。为 computer use 禁用的安全策略。可选值： `SAFETY_POLICY_UNSPECIFIED`：未指定安全策略。 `FINANCIAL_TRANSACTIONS`：针对金融交易的安全策略。 `SENSITIVE_DATA_MODIFICATION`：针对敏感数据修改的安全策略。 `COMMUNICATION_TOOL`：针对通信工具（例如 Gmail、Chat、Meet）的安全策略。 `ACCOUNT_CREATION`：针对账号创建的安全策略。 `DATA_MODIFICATION`：针对数据修改的安全策略。 `USER_CONSENT_MANAGEMENT`：针对用户同意管理的安全策略。 `LEGAL_TERMS_AND_AGREEMENTS`：针对法律条款与协议的安全策略。 |
| `tools.urlContext` | `UrlContext` | 否 | 可选。支持 URL context 检索的工具。 |
| `tools.fileSearch` | `FileSearch` | 否 | 可选。FileSearch 工具类型。用于从 Semantic Retrieval 语料库中检索知识的工具。 |
| `tools.fileSearch.fileSearchStoreNames` | `string array` | 是 | 要从中检索的 file_search_stores 名称。示例：`fileSearchStores/my-file-search-store-123` |
| `tools.fileSearch.topK` | `integer` | 否 | 可选。要检索的语义检索 chunk 数量。 |
| `tools.fileSearch.metadataFilter` | `string` | 否 | 可选。应用于语义检索文档与 chunk 的元数据过滤条件。 |
| `tools.mcpServers` | `McpServer array` | 否 | 可选。要连接的 MCP Servers。 |
| `tools.mcpServers.transport` | `Union type` | 否 | 用于连接该 MCPServer 的传输方式。联合字段 `transport` 只能是以下各项之一： |
| `tools.mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | 可以流式传输 HTTP 请求和响应的传输方式。 |
| `tools.mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `tools.mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | 可选：如需使用，用于认证请求头、超时等设置的字段。 |
| `tools.mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | 常规操作的 HTTP 超时时间。 |
| `tools.mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | SSE 读取操作的超时时间。 |
| `tools.mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | 传输关闭时是否关闭客户端会话。 |
| `tools.mcpServers.name` | `string` | 否 | MCPServer 的名称。 |
| `tools.googleMaps` | `GoogleMaps` | 否 | 可选。允许使用与用户查询相关的地理空间上下文为模型响应提供 grounding 的工具。 |
| `tools.googleMaps.enableWidget` | `boolean` | 否 | 可选。是否在响应的 GroundingMetadata 中返回 widget 上下文令牌。开发者可以使用该 widget 上下文令牌渲染 Google 地图 widget，展示与模型响应中所引用地点相关的地理空间上下文。 |
| `toolConfig` | `ToolConfig` | 否 | 可选。仅输入。不可变。工具配置。该配置对所有工具共享。 |
| `toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | 可选。函数调用配置。 |
| `toolConfig.functionCallingConfig.mode` | `string enum` | 否 | 可选。指定函数调用应执行的模式。如果未指定，默认值将设为 AUTO。可选值： `MODE_UNSPECIFIED`：未指定函数调用模式。不应使用该值。 `AUTO`：默认模型行为，模型自行决定预测函数调用还是自然语言响应。 `ANY`：模型被约束为始终只预测函数调用。如果设置了 "allowed_function_names"，则预测的函数调用将限于 "allowed_function_names" 中的任意一个；否则预测的函数调用将是所提供的 "function_declarations" 中的任意一个。 `NONE`：模型不会预测任何函数调用。模型行为与不传任何函数声明时相同。 `VALIDATED`：模型自行决定预测函数调用还是自然语言响应，但会使用约束解码对函数调用进行校验。如果设置了 "allowed_function_names"，则预测的函数调用将限于 "allowed_function_names" 中的任意一个；否则预测的函数调用将是所提供的 "function_declarations" 中的任意一个。 |
| `toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | 可选。一组函数名称，提供后会限制模型可调用的函数。仅当 Mode 为 ANY 或 VALIDATED 时才应设置。函数名称应与 [FunctionDeclaration.name] 匹配。设置后，模型只会从允许的函数名称中预测函数调用。 |
| `toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | 可选。检索配置。 |
| `toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | 可选。用户的位置。 |
| `toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | 纬度（度）。必须在 [-90.0, +90.0] 范围内。 |
| `toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | 经度（度）。必须在 [-180.0, +180.0] 范围内。 |
| `toolConfig.retrievalConfig.languageCode` | `string` | 否 | 可选。用户的语言代码。内容所用的语言代码。请使用由 [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 定义的语言标签。 |
| `toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | 可选。若为 true，API 响应会在 `Content` 消息中包含服务端工具调用与响应。这使客户端能够观察服务端的工具交互。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/$CACHE_NAME?key=$GEMINI_API_KEY" \
 -H 'Content-Type: application/json' \
 -d '{"ttl": "600s"}'
```

@tab Python

```python
from google import genai
from google.genai import types
import datetime

client = genai.Client(http_options={"api_version": "v1beta"})
document = client.files.upload(file=media / "a11.txt")
model_name = "gemini-3.8-flash"

cache = client.caches.create(
    model=model_name,
    config={
        "contents": [document],
        "system_instruction": "You are an expert analyzing transcripts.",
    },
)

# Update the cache's time-to-live (ttl)
ttl = f"{int(datetime.timedelta(hours=2).total_seconds())}s"
client.caches.update(
    name=cache.name, config=types.UpdateCachedContentConfig(ttl=ttl)
)
print(f"After update:\n {cache}")

# Alternatively, update the expire_time directly
# Update the expire_time directly in valid RFC 3339 format (UTC with a "Z" suffix)
expire_time = (
    (
        datetime.datetime.now(datetime.timezone.utc)
        + datetime.timedelta(minutes=15)
    )
    .isoformat()
    .replace("+00:00", "Z")
)
client.caches.update(
    name=cache.name,
    config=types.UpdateCachedContentConfig(expire_time=expire_time),
)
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

let cache = await ai.caches.create({
  model: modelName,
  config: {
    contents: contents,
    systemInstruction: 'You are an expert analyzing transcripts.',
  },
});

// Update the cache's time-to-live (ttl)
const ttl = `${2 * 3600}s`;  // 2 hours in seconds
cache = await ai.caches.update({
  name: cache.name,
  config: {ttl},
});
console.log('After update (TTL):', cache);

// Alternatively, update the expire_time directly (in RFC 3339 format with a
// "Z" suffix)
const expireTime =
    new Date(Date.now() + 15 * 60000).toISOString().replace(/\.\d{3}Z$/, 'Z');
cache = await ai.caches.update({
  name: cache.name,
  config: {expireTime: expireTime},
});
console.log('After update (expire_time):', cache);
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

_, err = client.Caches.Delete(ctx, cache.Name, &genai.DeleteCachedContentConfig{})
if err != nil {
    log.Fatal(err)
}
fmt.Println("Cache deleted:", cache.Name)
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 不可变。用于缓存内容的 `Model` 名称。格式：`models/{model}` |
| `expiration` | `Union type` | 否 | 指定该资源何时过期。联合字段 `expiration` 只能是以下各项之一： |
| `expiration.expireTime` | `string` | 否 | 该资源被视为过期的 UTC 时间戳。无论输入时传入什么，输出中*始终*提供该字段。 |
| `name` | `string` | 否 | 仅输出。标识符。指向该缓存内容的资源名。格式：`cachedContents/{id}` |
| `displayName` | `string` | 否 | 可选。不可变。用户为缓存内容生成的有明确含义的显示名称。最多 128 个 Unicode 字符。 |
| `createTime` | `string` | 否 | 仅输出。缓存条目的创建时间。 |
| `updateTime` | `string` | 否 | 仅输出。缓存条目最后一次更新（UTC 时间）的时间。 |
| `usageMetadata` | `CachedContentUsageMetadata` | 否 | 仅输出。关于缓存内容用量情况的元数据。 |
| `usageMetadata.totalTokenCount` | `integer` | 否 | 该缓存内容所消耗的 token 总数。 |
