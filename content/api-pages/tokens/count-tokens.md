---
title: 计算 Token 数
description: 在输入内容上运行模型的分词器并返回 token 数，涵盖文本、聊天、内联媒体、视频、PDF、缓存与系统指令等示例。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/models/{model}:countTokens`

对输入 `Content` 运行模型的分词器，并返回 token 数。
请参阅 [tokens 指南](/docs/tokens)，
以了解更多关于 token 的信息。


## 参数  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型 ID，例如 `gemini-2.5-flash`。构成资源名称 `models/{model}`。 |


## 请求正文  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `contents` | `Content array` | 否 | 可选。作为 prompt 提供给模型的输入。当设置了 `generate_content_request` 时，此字段会被忽略。 |
| `contents.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各个 Part 可以具有不同的 MIME 类型。 |
| `contents.parts.data` | `Union type` | 否 | 联合字段 `data` 只能取以下值之一： |
| `contents.parts.data.text` | `string` | 否 | 内联文本。 |
| `contents.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `contents.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的示例类型：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多说明请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `contents.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `contents.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用该 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 blob 的引用标识符。 |
| `contents.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及参数及其取值。 |
| `contents.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须是 a-z、A-Z、0-9，或包含下划线与短横线，最大长度为 128。 |
| `contents.parts.data.functionCall.id` | `string` | 否 | 可选。该函数调用的唯一标识符。若已填充，客户端在执行 `function_call` 后应返回带有匹配 `id` 的响应。 |
| `contents.parts.data.functionCall.args` | `object` | 否 | 可选。以 JSON 对象格式表示的函数参数及取值。 |
| `contents.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，其中包含表示 `FunctionDeclaration.name` 的字符串，以及包含函数任何输出的结构化 JSON 对象，作为模型的上下文使用。 |
| `contents.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须是 a-z、A-Z、0-9，或包含下划线与短横线，最大长度为 128。 |
| `contents.parts.data.functionResponse.response` | `object` | 是 | 以 JSON 对象格式表示的函数响应。调用方可使用任何符合该函数语法的键来返回函数输出，例如 "output"、"result" 等。特别地，如果函数调用执行失败，响应中可以包含 "error" 键，向模型返回错误详情。多媒体内容可通过一个子对象包含，该子对象只有一个 "$ref" 键，其值为承载该多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `contents.parts.data.functionResponse.id` | `string` | 否 | 可选。该响应所对应的函数调用的标识符。由客户端填充，以匹配对应的函数调用 `id`。 |
| `contents.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各个 Part 可以具有不同的 IANA MIME 类型。 |
| `contents.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应 part 的数据。联合字段 `data` 只能取以下值之一： |
| `contents.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `contents.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `contents.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `contents.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。该 blob 的显示名称。用于提供标签或文件名以区分不同 blob，并可用于从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `contents.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `contents.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `contents.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `contents.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。该文件的显示名称。用于提供标签或文件名以区分不同文件数据，并可用于从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `contents.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能取以下值之一： |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `contents.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：抽取视频帧。 `AUDIO`：抽取音轨。 `TRANSCRIPT`：抽取音频转写文本。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的起始页。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的结束页。 |
| `contents.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时，使用默认的文档处理方式（例如 PDF 输出页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：抽取的页面文本。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要抽取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表中全部已占用区域。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要抽取的工作表索引，以 1 为起始，按工作簿中的顺序排列。若未设置，则抽取所有工作表。 |
| `contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格取值、合并区域与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `contents.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `contents.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该 part 的媒体做理解处理。仅对视频 part（`inline_data` 或 MIME 为视频的 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认采用与模型相关的处理方式。 `STATIC`：固定帧率抽取。所有帧都放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景下使用。 |
| `contents.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `contents.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能取以下值之一： |
| `contents.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `contents.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而把该函数调用变成生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。若设为 false，则后续响应将不再被考虑。允许返回空的 `response` 且 `will_continue=False`，以表示函数调用已结束。这仍可能触发模型生成。若希望避免触发生成并结束函数调用，还需将 `scheduling` 设为 `SILENT`。 |
| `contents.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定该响应应如何在对话中排期。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未被使用。 `SILENT`：仅把结果加入对话上下文，不打断也不触发生成。 `WHEN_IDLE`：把结果加入对话上下文，并在不打断正在进行的生成的前提下提示生成输出。 `INTERRUPT`：把结果加入对话上下文，打断正在进行的生成并提示生成输出。 |
| `contents.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `contents.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `contents.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `contents.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用该文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `contents.parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成、待执行的代码。 |
| `contents.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言，不应使用该值。 `PYTHON`：Python >= 3.10，可使用 numpy 与 simpy。Python 是默认语言。 |
| `contents.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `contents.parts.data.executableCode.id` | `string` | 否 | 可选。该 `ExecutableCode` part 的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `contents.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `contents.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果状态。可选值： `OUTCOME_UNSPECIFIED`：未指定状态，不应使用该值。 `OUTCOME_OK`：代码执行成功。`output` 中包含 stdout（如有）。 `OUTCOME_FAILED`：代码执行失败。`output` 中包含 stderr 与 stdout（如有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长而被取消。可能存在也可能不存在部分 `output`。 |
| `contents.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。该结果所对应的 `ExecutableCode` part 的标识符。仅当对应的 `ExecutableCode` 有 id 时才会填充。 |
| `contents.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `contents.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测存在应在服务器上执行的工具调用时，该字段会被填充。客户端应把该消息原样回传给 API。 |
| `contents.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google maps 工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐形工具。 |
| `contents.parts.data.toolCall.id` | `string` | 否 | 可选。该工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `contents.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `contents.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `contents.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行的输出。该字段由客户端填充，内容为执行对应 `ToolCall` 的结果。 |
| `contents.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与对应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google maps 工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐形工具。 |
| `contents.parts.data.toolResponse.id` | `string` | 否 | 可选。该响应所对应的工具调用的标识符。 |
| `contents.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `contents.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能取以下值之一： |
| `contents.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `contents.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `contents.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `contents.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `contents.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：抽取视频帧。 `AUDIO`：抽取音轨。 `TRANSCRIPT`：抽取音频转写文本。 |
| `contents.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `contents.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的起始页。 |
| `contents.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的结束页。 |
| `contents.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时，使用默认的文档处理方式（例如 PDF 输出页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：抽取的页面文本。 |
| `contents.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `contents.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要抽取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表中全部已占用区域。 |
| `contents.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要抽取的工作表索引，以 1 为起始，按工作簿中的顺序排列。若未设置，则抽取所有工作表。 |
| `contents.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格取值、合并区域与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `contents.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `contents.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `contents.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `contents.parts.thought` | `boolean` | 否 | 可选。表示该 part 是否为模型的思考内容。 |
| `contents.parts.thoughtSignature` | `string` | 否 | 可选。用于该思考内容的不透明签名，以便在后续请求中复用。 |
| `contents.parts.partMetadata` | `object` | 否 | 与该 Part 关联的自定义元数据。以 genai.Part 作为内容表示的智能体可能需要跟踪这些附加信息。例如它可以是该 Part 来源的文件/来源名称，或用于多路复用多个 Part 流的方式。 |
| `contents.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `contents.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能取以下值之一： |
| `contents.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `contents.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该 part 的媒体做理解处理。仅对视频 part（`inline_data` 或 MIME 为视频的 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认采用与模型相关的处理方式。 `STATIC`：固定帧率抽取。所有帧都放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景下使用。 |
| `contents.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）的转写结果。仅当该 Part 包含音频数据时才会设置。 |
| `contents.parts.audioTranscription.text` | `string` | 是 | 该音频片段的转写文本。 |
| `contents.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识该音频片段说话人的标签（例如 "spk_1"、"spk_2"）。当启用说话人分离（diarization）时存在。 |
| `contents.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。词级的详细转写与时间信息。当启用 word_timestamp 时存在。 |
| `contents.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写文本。 |
| `contents.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起点的起始时间偏移。 |
| `contents.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起点的结束时间偏移。 |
| `contents.parts.audioTranscription.languageCode` | `string` | 否 | 可选。表示该音频片段所检测到的语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `VERBATIM` 转写模式下会自动填充。 |
| `contents.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本 part 的元数据，用于自定义文本应如何被朗读或合成，例如指定说话人身份或说话风格。 |
| `contents.parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选的说话人名称。 |
| `contents.parts.speechMetadata.style` | `string` | 否 | 可选。语音合成时可选的风格指令。 |
| `contents.parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的 part 有效。 |
| `contents.parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用该图像。可选值： `REFERENCE_TYPE_UNSPECIFIED`：默认值。未给该图像分配掩码编辑角色。 `BASE_IMAGE`：要编辑的图像，掩码会应用在它上面。每轮最多一个。若未标记任何图像，模型会自行选择要编辑的图像。 `MASK`：覆盖在基础图像上的掩码。白色像素标记要编辑的区域。每次掩码编辑恰好一个，且尺寸必须与基础图像一致。 |
| `contents.role` | `string` | 否 | 可选。该内容的生成方。必须是 'user' 或 'model'。在多轮对话中建议设置，否则可留空或不设置。 |
| `generateContentRequest` | `GenerateContentRequest` | 否 | 可选。提供给 `Model` 的整体输入。这包括 prompt 以及其他模型引导信息，例如[系统指令](/docs/text-generation#system-instructions)，和/或用于 [function calling](/docs/function-calling) 的函数声明。`Model`/`Content` 与 `generate_content_request` 互斥。你可以发送 `Model` + `Content`，也可以发送 `generate_content_request`，但绝不能同时发送两者。 |
| `generateContentRequest.model` | `string` | 是 | 用于生成补全内容的 `Model` 名称。格式：`models/{model}`。 |
| `generateContentRequest.contents` | `Content array` | 是 | 与模型当前对话的内容。对于单轮查询，这是一个单一实例。对于像[聊天](/docs/text-generation#multi-turn-conversations)这样的多轮查询，这是一个重复字段，包含对话历史和最新请求。 |
| `generateContentRequest.contents.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各个 Part 可以具有不同的 MIME 类型。 |
| `generateContentRequest.contents.parts.data` | `Union type` | 否 | 联合字段 `data` 只能取以下值之一： |
| `generateContentRequest.contents.parts.data.text` | `string` | 否 | 内联文本。 |
| `generateContentRequest.contents.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `generateContentRequest.contents.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的示例类型：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多说明请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `generateContentRequest.contents.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `generateContentRequest.contents.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用该 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 blob 的引用标识符。 |
| `generateContentRequest.contents.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及参数及其取值。 |
| `generateContentRequest.contents.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须是 a-z、A-Z、0-9，或包含下划线与短横线，最大长度为 128。 |
| `generateContentRequest.contents.parts.data.functionCall.id` | `string` | 否 | 可选。该函数调用的唯一标识符。若已填充，客户端在执行 `function_call` 后应返回带有匹配 `id` 的响应。 |
| `generateContentRequest.contents.parts.data.functionCall.args` | `object` | 否 | 可选。以 JSON 对象格式表示的函数参数及取值。 |
| `generateContentRequest.contents.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，其中包含表示 `FunctionDeclaration.name` 的字符串，以及包含函数任何输出的结构化 JSON 对象，作为模型的上下文使用。 |
| `generateContentRequest.contents.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须是 a-z、A-Z、0-9，或包含下划线与短横线，最大长度为 128。 |
| `generateContentRequest.contents.parts.data.functionResponse.response` | `object` | 是 | 以 JSON 对象格式表示的函数响应。调用方可使用任何符合该函数语法的键来返回函数输出，例如 "output"、"result" 等。特别地，如果函数调用执行失败，响应中可以包含 "error" 键，向模型返回错误详情。多媒体内容可通过一个子对象包含，该子对象只有一个 "$ref" 键，其值为承载该多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `generateContentRequest.contents.parts.data.functionResponse.id` | `string` | 否 | 可选。该响应所对应的函数调用的标识符。由客户端填充，以匹配对应的函数调用 `id`。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各个 Part 可以具有不同的 IANA MIME 类型。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应 part 的数据。联合字段 `data` 只能取以下值之一： |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。该 blob 的显示名称。用于提供标签或文件名以区分不同 blob，并可用于从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。该文件的显示名称。用于提供标签或文件名以区分不同文件数据，并可用于从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能取以下值之一： |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：抽取视频帧。 `AUDIO`：抽取音轨。 `TRANSCRIPT`：抽取音频转写文本。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的起始页。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的结束页。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时，使用默认的文档处理方式（例如 PDF 输出页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：抽取的页面文本。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要抽取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表中全部已占用区域。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要抽取的工作表索引，以 1 为起始，按工作簿中的顺序排列。若未设置，则抽取所有工作表。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格取值、合并区域与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该 part 的媒体做理解处理。仅对视频 part（`inline_data` 或 MIME 为视频的 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认采用与模型相关的处理方式。 `STATIC`：固定帧率抽取。所有帧都放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景下使用。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `generateContentRequest.contents.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能取以下值之一： |
| `generateContentRequest.contents.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `generateContentRequest.contents.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而把该函数调用变成生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。若设为 false，则后续响应将不再被考虑。允许返回空的 `response` 且 `will_continue=False`，以表示函数调用已结束。这仍可能触发模型生成。若希望避免触发生成并结束函数调用，还需将 `scheduling` 设为 `SILENT`。 |
| `generateContentRequest.contents.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定该响应应如何在对话中排期。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未被使用。 `SILENT`：仅把结果加入对话上下文，不打断也不触发生成。 `WHEN_IDLE`：把结果加入对话上下文，并在不打断正在进行的生成的前提下提示生成输出。 `INTERRUPT`：把结果加入对话上下文，打断正在进行的生成并提示生成输出。 |
| `generateContentRequest.contents.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `generateContentRequest.contents.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `generateContentRequest.contents.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `generateContentRequest.contents.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用该文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `generateContentRequest.contents.parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成、待执行的代码。 |
| `generateContentRequest.contents.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言，不应使用该值。 `PYTHON`：Python >= 3.10，可使用 numpy 与 simpy。Python 是默认语言。 |
| `generateContentRequest.contents.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `generateContentRequest.contents.parts.data.executableCode.id` | `string` | 否 | 可选。该 `ExecutableCode` part 的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `generateContentRequest.contents.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `generateContentRequest.contents.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果状态。可选值： `OUTCOME_UNSPECIFIED`：未指定状态，不应使用该值。 `OUTCOME_OK`：代码执行成功。`output` 中包含 stdout（如有）。 `OUTCOME_FAILED`：代码执行失败。`output` 中包含 stderr 与 stdout（如有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长而被取消。可能存在也可能不存在部分 `output`。 |
| `generateContentRequest.contents.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。该结果所对应的 `ExecutableCode` part 的标识符。仅当对应的 `ExecutableCode` 有 id 时才会填充。 |
| `generateContentRequest.contents.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `generateContentRequest.contents.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测存在应在服务器上执行的工具调用时，该字段会被填充。客户端应把该消息原样回传给 API。 |
| `generateContentRequest.contents.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google maps 工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐形工具。 |
| `generateContentRequest.contents.parts.data.toolCall.id` | `string` | 否 | 可选。该工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `generateContentRequest.contents.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `generateContentRequest.contents.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `generateContentRequest.contents.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行的输出。该字段由客户端填充，内容为执行对应 `ToolCall` 的结果。 |
| `generateContentRequest.contents.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与对应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google maps 工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐形工具。 |
| `generateContentRequest.contents.parts.data.toolResponse.id` | `string` | 否 | 可选。该响应所对应的工具调用的标识符。 |
| `generateContentRequest.contents.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `generateContentRequest.contents.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能取以下值之一： |
| `generateContentRequest.contents.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.contents.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `generateContentRequest.contents.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `generateContentRequest.contents.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `generateContentRequest.contents.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：抽取视频帧。 `AUDIO`：抽取音轨。 `TRANSCRIPT`：抽取音频转写文本。 |
| `generateContentRequest.contents.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.contents.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的起始页。 |
| `generateContentRequest.contents.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的结束页。 |
| `generateContentRequest.contents.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时，使用默认的文档处理方式（例如 PDF 输出页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：抽取的页面文本。 |
| `generateContentRequest.contents.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.contents.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要抽取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表中全部已占用区域。 |
| `generateContentRequest.contents.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要抽取的工作表索引，以 1 为起始，按工作簿中的顺序排列。若未设置，则抽取所有工作表。 |
| `generateContentRequest.contents.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格取值、合并区域与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `generateContentRequest.contents.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.contents.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `generateContentRequest.contents.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `generateContentRequest.contents.parts.thought` | `boolean` | 否 | 可选。表示该 part 是否为模型的思考内容。 |
| `generateContentRequest.contents.parts.thoughtSignature` | `string` | 否 | 可选。用于该思考内容的不透明签名，以便在后续请求中复用。 |
| `generateContentRequest.contents.parts.partMetadata` | `object` | 否 | 与该 Part 关联的自定义元数据。以 genai.Part 作为内容表示的智能体可能需要跟踪这些附加信息。例如它可以是该 Part 来源的文件/来源名称，或用于多路复用多个 Part 流的方式。 |
| `generateContentRequest.contents.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `generateContentRequest.contents.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能取以下值之一： |
| `generateContentRequest.contents.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `generateContentRequest.contents.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该 part 的媒体做理解处理。仅对视频 part（`inline_data` 或 MIME 为视频的 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认采用与模型相关的处理方式。 `STATIC`：固定帧率抽取。所有帧都放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景下使用。 |
| `generateContentRequest.contents.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）的转写结果。仅当该 Part 包含音频数据时才会设置。 |
| `generateContentRequest.contents.parts.audioTranscription.text` | `string` | 是 | 该音频片段的转写文本。 |
| `generateContentRequest.contents.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识该音频片段说话人的标签（例如 "spk_1"、"spk_2"）。当启用说话人分离（diarization）时存在。 |
| `generateContentRequest.contents.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。词级的详细转写与时间信息。当启用 word_timestamp 时存在。 |
| `generateContentRequest.contents.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写文本。 |
| `generateContentRequest.contents.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起点的起始时间偏移。 |
| `generateContentRequest.contents.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起点的结束时间偏移。 |
| `generateContentRequest.contents.parts.audioTranscription.languageCode` | `string` | 否 | 可选。表示该音频片段所检测到的语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `VERBATIM` 转写模式下会自动填充。 |
| `generateContentRequest.contents.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本 part 的元数据，用于自定义文本应如何被朗读或合成，例如指定说话人身份或说话风格。 |
| `generateContentRequest.contents.parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选的说话人名称。 |
| `generateContentRequest.contents.parts.speechMetadata.style` | `string` | 否 | 可选。语音合成时可选的风格指令。 |
| `generateContentRequest.contents.parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的 part 有效。 |
| `generateContentRequest.contents.parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用该图像。可选值： `REFERENCE_TYPE_UNSPECIFIED`：默认值。未给该图像分配掩码编辑角色。 `BASE_IMAGE`：要编辑的图像，掩码会应用在它上面。每轮最多一个。若未标记任何图像，模型会自行选择要编辑的图像。 `MASK`：覆盖在基础图像上的掩码。白色像素标记要编辑的区域。每次掩码编辑恰好一个，且尺寸必须与基础图像一致。 |
| `generateContentRequest.contents.role` | `string` | 否 | 可选。该内容的生成方。必须是 'user' 或 'model'。在多轮对话中建议设置，否则可留空或不设置。 |
| `generateContentRequest.systemInstruction` | `Content` | 否 | 可选。开发者设置的[系统指令](/docs/text-generation#system-instructions)。目前仅支持文本。 |
| `generateContentRequest.systemInstruction.parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各个 Part 可以具有不同的 MIME 类型。 |
| `generateContentRequest.systemInstruction.parts.data` | `Union type` | 否 | 联合字段 `data` 只能取以下值之一： |
| `generateContentRequest.systemInstruction.parts.data.text` | `string` | 否 | 内联文本。 |
| `generateContentRequest.systemInstruction.parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `generateContentRequest.systemInstruction.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的示例类型：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多说明请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `generateContentRequest.systemInstruction.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `generateContentRequest.systemInstruction.parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用该 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 blob 的引用标识符。 |
| `generateContentRequest.systemInstruction.parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及参数及其取值。 |
| `generateContentRequest.systemInstruction.parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须是 a-z、A-Z、0-9，或包含下划线与短横线，最大长度为 128。 |
| `generateContentRequest.systemInstruction.parts.data.functionCall.id` | `string` | 否 | 可选。该函数调用的唯一标识符。若已填充，客户端在执行 `function_call` 后应返回带有匹配 `id` 的响应。 |
| `generateContentRequest.systemInstruction.parts.data.functionCall.args` | `object` | 否 | 可选。以 JSON 对象格式表示的函数参数及取值。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，其中包含表示 `FunctionDeclaration.name` 的字符串，以及包含函数任何输出的结构化 JSON 对象，作为模型的上下文使用。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须是 a-z、A-Z、0-9，或包含下划线与短横线，最大长度为 128。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.response` | `object` | 是 | 以 JSON 对象格式表示的函数响应。调用方可使用任何符合该函数语法的键来返回函数输出，例如 "output"、"result" 等。特别地，如果函数调用执行失败，响应中可以包含 "error" 键，向模型返回错误详情。多媒体内容可通过一个子对象包含，该子对象只有一个 "$ref" 键，其值为承载该多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.id` | `string` | 否 | 可选。该响应所对应的函数调用的标识符。由客户端填充，以匹配对应的函数调用 `id`。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各个 Part 可以具有不同的 IANA MIME 类型。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应 part 的数据。联合字段 `data` 只能取以下值之一： |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。该 blob 的显示名称。用于提供标签或文件名以区分不同 blob，并可用于从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。该文件的显示名称。用于提供标签或文件名以区分不同文件数据，并可用于从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能取以下值之一： |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：抽取视频帧。 `AUDIO`：抽取音轨。 `TRANSCRIPT`：抽取音频转写文本。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的起始页。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的结束页。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时，使用默认的文档处理方式（例如 PDF 输出页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：抽取的页面文本。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要抽取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表中全部已占用区域。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要抽取的工作表索引，以 1 为起始，按工作簿中的顺序排列。若未设置，则抽取所有工作表。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格取值、合并区域与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该 part 的媒体做理解处理。仅对视频 part（`inline_data` 或 MIME 为视频的 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认采用与模型相关的处理方式。 `STATIC`：固定帧率抽取。所有帧都放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景下使用。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能取以下值之一： |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而把该函数调用变成生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。若设为 false，则后续响应将不再被考虑。允许返回空的 `response` 且 `will_continue=False`，以表示函数调用已结束。这仍可能触发模型生成。若希望避免触发生成并结束函数调用，还需将 `scheduling` 设为 `SILENT`。 |
| `generateContentRequest.systemInstruction.parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定该响应应如何在对话中排期。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未被使用。 `SILENT`：仅把结果加入对话上下文，不打断也不触发生成。 `WHEN_IDLE`：把结果加入对话上下文，并在不打断正在进行的生成的前提下提示生成输出。 `INTERRUPT`：把结果加入对话上下文，打断正在进行的生成并提示生成输出。 |
| `generateContentRequest.systemInstruction.parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `generateContentRequest.systemInstruction.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `generateContentRequest.systemInstruction.parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `generateContentRequest.systemInstruction.parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用该文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `generateContentRequest.systemInstruction.parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成、待执行的代码。 |
| `generateContentRequest.systemInstruction.parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言，不应使用该值。 `PYTHON`：Python >= 3.10，可使用 numpy 与 simpy。Python 是默认语言。 |
| `generateContentRequest.systemInstruction.parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `generateContentRequest.systemInstruction.parts.data.executableCode.id` | `string` | 否 | 可选。该 `ExecutableCode` part 的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `generateContentRequest.systemInstruction.parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `generateContentRequest.systemInstruction.parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果状态。可选值： `OUTCOME_UNSPECIFIED`：未指定状态，不应使用该值。 `OUTCOME_OK`：代码执行成功。`output` 中包含 stdout（如有）。 `OUTCOME_FAILED`：代码执行失败。`output` 中包含 stderr 与 stdout（如有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长而被取消。可能存在也可能不存在部分 `output`。 |
| `generateContentRequest.systemInstruction.parts.data.codeExecutionResult.id` | `string` | 否 | 可选。该结果所对应的 `ExecutableCode` part 的标识符。仅当对应的 `ExecutableCode` 有 id 时才会填充。 |
| `generateContentRequest.systemInstruction.parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `generateContentRequest.systemInstruction.parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测存在应在服务器上执行的工具调用时，该字段会被填充。客户端应把该消息原样回传给 API。 |
| `generateContentRequest.systemInstruction.parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google maps 工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐形工具。 |
| `generateContentRequest.systemInstruction.parts.data.toolCall.id` | `string` | 否 | 可选。该工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `generateContentRequest.systemInstruction.parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `generateContentRequest.systemInstruction.parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `generateContentRequest.systemInstruction.parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行的输出。该字段由客户端填充，内容为执行对应 `ToolCall` 的结果。 |
| `generateContentRequest.systemInstruction.parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与对应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google maps 工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐形工具。 |
| `generateContentRequest.systemInstruction.parts.data.toolResponse.id` | `string` | 否 | 可选。该响应所对应的工具调用的标识符。 |
| `generateContentRequest.systemInstruction.parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `generateContentRequest.systemInstruction.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能取以下值之一： |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `generateContentRequest.systemInstruction.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：抽取视频帧。 `AUDIO`：抽取音轨。 `TRANSCRIPT`：抽取音频转写文本。 |
| `generateContentRequest.systemInstruction.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.systemInstruction.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的起始页。 |
| `generateContentRequest.systemInstruction.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的结束页。 |
| `generateContentRequest.systemInstruction.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时，使用默认的文档处理方式（例如 PDF 输出页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：抽取的页面文本。 |
| `generateContentRequest.systemInstruction.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.systemInstruction.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要抽取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表中全部已占用区域。 |
| `generateContentRequest.systemInstruction.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要抽取的工作表索引，以 1 为起始，按工作簿中的顺序排列。若未设置，则抽取所有工作表。 |
| `generateContentRequest.systemInstruction.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格取值、合并区域与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `generateContentRequest.systemInstruction.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `generateContentRequest.systemInstruction.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `generateContentRequest.systemInstruction.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `generateContentRequest.systemInstruction.parts.thought` | `boolean` | 否 | 可选。表示该 part 是否为模型的思考内容。 |
| `generateContentRequest.systemInstruction.parts.thoughtSignature` | `string` | 否 | 可选。用于该思考内容的不透明签名，以便在后续请求中复用。 |
| `generateContentRequest.systemInstruction.parts.partMetadata` | `object` | 否 | 与该 Part 关联的自定义元数据。以 genai.Part 作为内容表示的智能体可能需要跟踪这些附加信息。例如它可以是该 Part 来源的文件/来源名称，或用于多路复用多个 Part 流的方式。 |
| `generateContentRequest.systemInstruction.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `generateContentRequest.systemInstruction.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能取以下值之一： |
| `generateContentRequest.systemInstruction.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `generateContentRequest.systemInstruction.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该 part 的媒体做理解处理。仅对视频 part（`inline_data` 或 MIME 为视频的 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认采用与模型相关的处理方式。 `STATIC`：固定帧率抽取。所有帧都放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景下使用。 |
| `generateContentRequest.systemInstruction.parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）的转写结果。仅当该 Part 包含音频数据时才会设置。 |
| `generateContentRequest.systemInstruction.parts.audioTranscription.text` | `string` | 是 | 该音频片段的转写文本。 |
| `generateContentRequest.systemInstruction.parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识该音频片段说话人的标签（例如 "spk_1"、"spk_2"）。当启用说话人分离（diarization）时存在。 |
| `generateContentRequest.systemInstruction.parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。词级的详细转写与时间信息。当启用 word_timestamp 时存在。 |
| `generateContentRequest.systemInstruction.parts.audioTranscription.words.word` | `string` | 是 | 该词的转写文本。 |
| `generateContentRequest.systemInstruction.parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起点的起始时间偏移。 |
| `generateContentRequest.systemInstruction.parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起点的结束时间偏移。 |
| `generateContentRequest.systemInstruction.parts.audioTranscription.languageCode` | `string` | 否 | 可选。表示该音频片段所检测到的语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `VERBATIM` 转写模式下会自动填充。 |
| `generateContentRequest.systemInstruction.parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本 part 的元数据，用于自定义文本应如何被朗读或合成，例如指定说话人身份或说话风格。 |
| `generateContentRequest.systemInstruction.parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选的说话人名称。 |
| `generateContentRequest.systemInstruction.parts.speechMetadata.style` | `string` | 否 | 可选。语音合成时可选的风格指令。 |
| `generateContentRequest.systemInstruction.parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的 part 有效。 |
| `generateContentRequest.systemInstruction.parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用该图像。可选值： `REFERENCE_TYPE_UNSPECIFIED`：默认值。未给该图像分配掩码编辑角色。 `BASE_IMAGE`：要编辑的图像，掩码会应用在它上面。每轮最多一个。若未标记任何图像，模型会自行选择要编辑的图像。 `MASK`：覆盖在基础图像上的掩码。白色像素标记要编辑的区域。每次掩码编辑恰好一个，且尺寸必须与基础图像一致。 |
| `generateContentRequest.systemInstruction.role` | `string` | 否 | 可选。该内容的生成方。必须是 'user' 或 'model'。在多轮对话中建议设置，否则可留空或不设置。 |
| `generateContentRequest.tools` | `Tool array` | 否 | 可选。`Model` 可用于生成下一个响应的 `Tools` 列表。`Tool` 是一段代码，使系统能够与外部系统交互，以执行超出 `Model` 知识范围之外的动作或一组动作。支持的 `Tool` 包括 `Function` 和 `code_execution`。请参阅 [Function calling](/docs/function-calling) 和 [Code execution](/docs/code-execution) 指南了解更多信息。 |
| `generateContentRequest.tools.functionDeclarations` | `FunctionDeclaration array` | 否 | 可选。模型可用的、可用于函数调用的 `FunctionDeclarations` 列表。模型或系统不会执行该函数，而是可能把所定义的函数以带有参数的 FunctionCall 形式返回给客户端执行。模型可能通过在响应中填充 FunctionCall 来决定调用其中一部分函数。下一轮对话可以包含一个 FunctionResponse，其 Content.role 为 "function"，作为下一轮模型生成的上下文。 |
| `generateContentRequest.tools.functionDeclarations.name` | `string` | 是 | 函数名称。必须是 a-z、A-Z、0-9，或包含下划线、冒号、点号与短横线，最大长度为 128。 |
| `generateContentRequest.tools.functionDeclarations.description` | `string` | 是 | 对该函数的简要描述。 |
| `generateContentRequest.tools.functionDeclarations.parameters` | `Schema` | 否 | 可选。描述该函数的参数，对应 Open API 3.03 的 Parameter Object：字符串键为该参数的名称，参数名区分大小写；Schema 值为定义该参数所用类型的 Schema。 |
| `generateContentRequest.tools.functionDeclarations.parameters.type` | `Type` | 是 | 数据类型。可选值： `TYPE_UNSPECIFIED`：未指定，不应使用。 `STRING`：字符串类型。 `NUMBER`：数字类型。 `INTEGER`：整数类型。 `BOOLEAN`：布尔类型。 `ARRAY`：数组类型。 `OBJECT`：对象类型。 `NULL`：空类型。 |
| `generateContentRequest.tools.functionDeclarations.parameters.format` | `string` | 否 | 可选。数据的格式。允许取任意值，但大多数取值不会触发任何特殊功能。 |
| `generateContentRequest.tools.functionDeclarations.parameters.title` | `string` | 否 | 可选。该 schema 的标题。 |
| `generateContentRequest.tools.functionDeclarations.parameters.description` | `string` | 否 | 可选。该参数的简要说明，可以包含用法示例。参数说明可用 Markdown 格式书写。 |
| `generateContentRequest.tools.functionDeclarations.parameters.nullable` | `boolean` | 否 | 可选。表示该值是否可以为 null。 |
| `generateContentRequest.tools.functionDeclarations.parameters.enum` | `string array` | 否 | 可选。Type.STRING 在 enum 格式下的元素可能取值。例如可以这样定义一个枚举 Direction：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `generateContentRequest.tools.functionDeclarations.parameters.items` | `Schema` | 否 | 可选。Type.ARRAY 各元素的 schema。 |
| `generateContentRequest.tools.functionDeclarations.parameters.maxItems` | `string` | 否 | 可选。Type.ARRAY 的元素数量上限。 |
| `generateContentRequest.tools.functionDeclarations.parameters.minItems` | `string` | 否 | 可选。Type.ARRAY 的元素数量下限。 |
| `generateContentRequest.tools.functionDeclarations.parameters.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `generateContentRequest.tools.functionDeclarations.parameters.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `generateContentRequest.tools.functionDeclarations.parameters.minProperties` | `string` | 否 | 可选。Type.OBJECT 的属性数量下限。 |
| `generateContentRequest.tools.functionDeclarations.parameters.maxProperties` | `string` | 否 | 可选。Type.OBJECT 的属性数量上限。 |
| `generateContentRequest.tools.functionDeclarations.parameters.minimum` | `number` | 否 | 可选。TYPE INTEGER 与 NUMBER 的 SCHEMA 字段：Type.INTEGER 与 Type.NUMBER 的最小值 |
| `generateContentRequest.tools.functionDeclarations.parameters.maximum` | `number` | 否 | 可选。Type.INTEGER 与 Type.NUMBER 的最大值 |
| `generateContentRequest.tools.functionDeclarations.parameters.minLength` | `string` | 否 | 可选。TYPE STRING 的 SCHEMA 字段：Type.STRING 的最小长度 |
| `generateContentRequest.tools.functionDeclarations.parameters.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `generateContentRequest.tools.functionDeclarations.parameters.pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于把字符串限制为正则表达式。 |
| `generateContentRequest.tools.functionDeclarations.parameters.example` | `object` | 否 | 可选。该对象的示例。仅当该对象为根对象时才会填充。 |
| `generateContentRequest.tools.functionDeclarations.parameters.anyOf` | `Schema array` | 否 | 可选。该取值应能通过列表中任意（一个或多个）子 schema 的校验。 |
| `generateContentRequest.tools.functionDeclarations.parameters.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。这不是 open api 规范中的标准字段，用于确定响应中属性的顺序。 |
| `generateContentRequest.tools.functionDeclarations.parameters.default` | `object` | 否 | 可选。该字段的默认值。按 JSON Schema 规范，该字段面向文档生成工具，不影响校验。因此这里包含该字段但会被忽略，以免发送带 `default` 字段的 schema 的开发者遇到未知字段错误。 |
| `generateContentRequest.tools.functionDeclarations.parametersJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述该函数的参数。该 schema 必须描述一个对象，其属性即为该函数的参数。例如：`{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` 该字段与 `parameters` 互斥。 |
| `generateContentRequest.tools.functionDeclarations.response` | `Schema` | 否 | 可选。以 JSON Schema 格式描述该函数的输出，对应 Open API 3.03 的 Response Object。该 Schema 定义函数响应值所用的类型。 |
| `generateContentRequest.tools.functionDeclarations.response.type` | `Type` | 是 | 数据类型。可选值： `TYPE_UNSPECIFIED`：未指定，不应使用。 `STRING`：字符串类型。 `NUMBER`：数字类型。 `INTEGER`：整数类型。 `BOOLEAN`：布尔类型。 `ARRAY`：数组类型。 `OBJECT`：对象类型。 `NULL`：空类型。 |
| `generateContentRequest.tools.functionDeclarations.response.format` | `string` | 否 | 可选。数据的格式。允许取任意值，但大多数取值不会触发任何特殊功能。 |
| `generateContentRequest.tools.functionDeclarations.response.title` | `string` | 否 | 可选。该 schema 的标题。 |
| `generateContentRequest.tools.functionDeclarations.response.description` | `string` | 否 | 可选。该参数的简要说明，可以包含用法示例。参数说明可用 Markdown 格式书写。 |
| `generateContentRequest.tools.functionDeclarations.response.nullable` | `boolean` | 否 | 可选。表示该值是否可以为 null。 |
| `generateContentRequest.tools.functionDeclarations.response.enum` | `string array` | 否 | 可选。Type.STRING 在 enum 格式下的元素可能取值。例如可以这样定义一个枚举 Direction：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `generateContentRequest.tools.functionDeclarations.response.items` | `Schema` | 否 | 可选。Type.ARRAY 各元素的 schema。 |
| `generateContentRequest.tools.functionDeclarations.response.maxItems` | `string` | 否 | 可选。Type.ARRAY 的元素数量上限。 |
| `generateContentRequest.tools.functionDeclarations.response.minItems` | `string` | 否 | 可选。Type.ARRAY 的元素数量下限。 |
| `generateContentRequest.tools.functionDeclarations.response.properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `generateContentRequest.tools.functionDeclarations.response.required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `generateContentRequest.tools.functionDeclarations.response.minProperties` | `string` | 否 | 可选。Type.OBJECT 的属性数量下限。 |
| `generateContentRequest.tools.functionDeclarations.response.maxProperties` | `string` | 否 | 可选。Type.OBJECT 的属性数量上限。 |
| `generateContentRequest.tools.functionDeclarations.response.minimum` | `number` | 否 | 可选。TYPE INTEGER 与 NUMBER 的 SCHEMA 字段：Type.INTEGER 与 Type.NUMBER 的最小值 |
| `generateContentRequest.tools.functionDeclarations.response.maximum` | `number` | 否 | 可选。Type.INTEGER 与 Type.NUMBER 的最大值 |
| `generateContentRequest.tools.functionDeclarations.response.minLength` | `string` | 否 | 可选。TYPE STRING 的 SCHEMA 字段：Type.STRING 的最小长度 |
| `generateContentRequest.tools.functionDeclarations.response.maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `generateContentRequest.tools.functionDeclarations.response.pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于把字符串限制为正则表达式。 |
| `generateContentRequest.tools.functionDeclarations.response.example` | `object` | 否 | 可选。该对象的示例。仅当该对象为根对象时才会填充。 |
| `generateContentRequest.tools.functionDeclarations.response.anyOf` | `Schema array` | 否 | 可选。该取值应能通过列表中任意（一个或多个）子 schema 的校验。 |
| `generateContentRequest.tools.functionDeclarations.response.propertyOrdering` | `string array` | 否 | 可选。属性的顺序。这不是 open api 规范中的标准字段，用于确定响应中属性的顺序。 |
| `generateContentRequest.tools.functionDeclarations.response.default` | `object` | 否 | 可选。该字段的默认值。按 JSON Schema 规范，该字段面向文档生成工具，不影响校验。因此这里包含该字段但会被忽略，以免发送带 `default` 字段的 schema 的开发者遇到未知字段错误。 |
| `generateContentRequest.tools.functionDeclarations.responseJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述该函数的输出。该 schema 所指定的值即函数的响应值。该字段与 `response` 互斥。 |
| `generateContentRequest.tools.functionDeclarations.behavior` | `string enum` | 否 | 可选。指定函数的行为。目前仅 BidiGenerateContent 方法支持。可选值： `UNSPECIFIED`：该值未被使用。 `BLOCKING`：若设置，系统会等待收到函数响应后再继续对话。 `NON_BLOCKING`：若设置，系统不会等待收到函数响应，而是在函数响应可用时尝试处理，同时保持用户与模型之间的对话。 |
| `generateContentRequest.tools.googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | 可选。由 Google 搜索提供支持的检索工具。 |
| `generateContentRequest.tools.googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | 指定给定来源的动态检索配置。 |
| `generateContentRequest.tools.googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | 动态检索中所使用的预测器模式。可选值： `MODE_UNSPECIFIED`：始终触发检索。 `MODE_DYNAMIC`：仅当系统判断有必要时才运行检索。 |
| `generateContentRequest.tools.googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | 动态检索中使用的阈值。若未设置，则使用系统默认值。 |
| `generateContentRequest.tools.codeExecution` | `CodeExecution` | 否 | 可选。使模型能够在生成过程中执行代码。 |
| `generateContentRequest.tools.googleSearch` | `GoogleSearch` | 否 | 可选。GoogleSearch 工具类型。用于支持模型中的 Google 搜索，由 Google 提供支持。 |
| `generateContentRequest.tools.googleSearch.timeRangeFilter` | `Interval` | 否 | 可选。把搜索结果过滤到特定时间范围。如果客户设置了开始时间，就必须同时设置结束时间（反之亦然）。 |
| `generateContentRequest.tools.googleSearch.timeRangeFilter.startTime` | `string` | 否 | 可选。区间的起始时间，包含端点。若指定，匹配该区间的时间戳必须等于或晚于该起始时间。 |
| `generateContentRequest.tools.googleSearch.timeRangeFilter.endTime` | `string` | 否 | 可选。区间的结束时间，不包含端点。若指定，匹配该区间的时间戳必须早于该结束时间。 |
| `generateContentRequest.tools.googleSearch.searchTypes` | `SearchTypes` | 否 | 可选。要启用的搜索类型集合。若未设置，默认启用网页搜索。 |
| `generateContentRequest.tools.googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | 可选。启用网页搜索，仅返回文本结果。 |
| `generateContentRequest.tools.googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | 可选。启用图片搜索，会返回图片字节。 |
| `generateContentRequest.tools.computerUse` | `ComputerUse` | 否 | 可选。用于支持模型直接与计算机交互的工具。若启用，它会自动填充计算机使用（computer-use）专用的 Function Declarations。 |
| `generateContentRequest.tools.computerUse.environment` | `string enum` | 是 | 所操作的环境。可选值： `ENVIRONMENT_UNSPECIFIED`：默认为浏览器。 `ENVIRONMENT_BROWSER`：在网页浏览器中操作。 `ENVIRONMENT_MOBILE`：在移动环境中操作。 `ENVIRONMENT_DESKTOP`：在桌面环境中操作。 |
| `generateContentRequest.tools.computerUse.excludedPredefinedFunctions` | `string array` | 否 | 可选。默认情况下，预定义函数会被包含在最终的模型调用中。其中一些可以显式排除，不自动包含。这可服务于两个目的：1. 使用更受限或不同的动作空间。2. 改进预定义函数的定义与指令。 |
| `generateContentRequest.tools.computerUse.enablePromptInjectionDetection` | `boolean` | 否 | 可选。是否对 computer-use 请求启用 prompt 注入检测检查。 |
| `generateContentRequest.tools.computerUse.disabledSafetyPolicies` | `string enum array` | 否 | 可选。computer use 中被禁用的安全策略。可选值： `SAFETY_POLICY_UNSPECIFIED`：未指定安全策略。 `FINANCIAL_TRANSACTIONS`：金融交易安全策略。 `SENSITIVE_DATA_MODIFICATION`：敏感数据修改安全策略。 `COMMUNICATION_TOOL`：通信工具安全策略（例如 Gmail、Chat、Meet）。 `ACCOUNT_CREATION`：账号创建安全策略。 `DATA_MODIFICATION`：数据修改安全策略。 `USER_CONSENT_MANAGEMENT`：用户同意管理安全策略。 `LEGAL_TERMS_AND_AGREEMENTS`：法律条款与协议安全策略。 |
| `generateContentRequest.tools.urlContext` | `UrlContext` | 否 | 可选。用于支持 URL context 检索的工具。 |
| `generateContentRequest.tools.fileSearch` | `FileSearch` | 否 | 可选。FileSearch 工具类型。用于从 Semantic Retrieval 语料库中检索知识的工具。 |
| `generateContentRequest.tools.fileSearch.fileSearchStoreNames` | `string array` | 是 | 要从中检索的 file_search_stores 名称。示例：`fileSearchStores/my-file-search-store-123` |
| `generateContentRequest.tools.fileSearch.topK` | `integer` | 否 | 可选。要检索的语义检索分块数量。 |
| `generateContentRequest.tools.fileSearch.metadataFilter` | `string` | 否 | 可选。应用于语义检索文档与分块的元数据过滤器。 |
| `generateContentRequest.tools.mcpServers` | `McpServer array` | 否 | 可选。要连接的 MCP 服务器。 |
| `generateContentRequest.tools.mcpServers.transport` | `Union type` | 否 | 用于连接该 MCPServer 的传输方式。联合字段 `transport` 只能取以下值之一： |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | 可对流式传输 HTTP 请求与响应的传输方式。 |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | 可选：如需使用，用于认证请求头、超时等设置的字段。 |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | 常规操作的 HTTP 超时时间。 |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | SSE 读取操作的超时时间。 |
| `generateContentRequest.tools.mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | 传输关闭时是否关闭客户端会话。 |
| `generateContentRequest.tools.mcpServers.name` | `string` | 否 | 该 MCPServer 的名称。 |
| `generateContentRequest.tools.googleMaps` | `GoogleMaps` | 否 | 可选。使模型响应能够结合与用户查询相关的地理空间上下文做 grounding 的工具。 |
| `generateContentRequest.tools.googleMaps.enableWidget` | `boolean` | 否 | 可选。是否在响应的 GroundingMetadata 中返回 widget 上下文令牌。开发者可用该 widget 上下文令牌渲染 Google Maps widget，展示与模型在响应中引用的地点相关的地理空间上下文。 |
| `generateContentRequest.toolConfig` | `ToolConfig` | 否 | 可选。请求中指定的任何 `Tool` 的工具配置。用法示例请参阅 [Function calling 指南](/docs/function-calling#function_calling_modes)。 |
| `generateContentRequest.toolConfig.functionCallingConfig` | `FunctionCallingConfig` | 否 | 可选。function calling 配置。 |
| `generateContentRequest.toolConfig.functionCallingConfig.mode` | `string enum` | 否 | 可选。指定 function calling 的执行模式。如果未指定，默认值将设置为 AUTO。 可选值： `MODE_UNSPECIFIED`：未指定 function calling 模式。不应使用此值。 `AUTO`：默认模型行为，模型自行决定预测 function call 还是自然语言响应。 `ANY`：模型被约束为始终只预测 function call。如果设置了 "allowed_function_names"，预测的 function call 将仅限于 "allowed_function_names" 中的任意一个；否则，预测的 function call 将是提供的 "function_declarations" 中的任意一个。 `NONE`：模型不会预测任何 function call。模型行为与不传递任何函数声明时相同。 `VALIDATED`：模型自行决定预测 function call 还是自然语言响应，但会通过约束解码验证 function call。如果设置了 "allowed_function_names"，预测的 function call 将仅限于 "allowed_function_names" 中的任意一个；否则，预测的 function call 将是提供的 "function_declarations" 中的任意一个。 |
| `generateContentRequest.toolConfig.functionCallingConfig.allowedFunctionNames` | `string array` | 否 | 可选。一组函数名称；提供后，将限制模型可以调用的函数。仅当 Mode 为 ANY 或 VALIDATED 时才应设置此项。函数名称应与 [FunctionDeclaration.name] 匹配。设置后，模型将仅从允许的函数名称中预测 function call。 |
| `generateContentRequest.toolConfig.retrievalConfig` | `RetrievalConfig` | 否 | 可选。检索配置。 |
| `generateContentRequest.toolConfig.retrievalConfig.latLng` | `LatLng` | 否 | 可选。用户的位置。 |
| `generateContentRequest.toolConfig.retrievalConfig.latLng.latitude` | `number` | 否 | 纬度（以度为单位）。必须在 [-90.0, +90.0] 范围内。 |
| `generateContentRequest.toolConfig.retrievalConfig.latLng.longitude` | `number` | 否 | 经度（以度为单位）。必须在 [-180.0, +180.0] 范围内。 |
| `generateContentRequest.toolConfig.retrievalConfig.languageCode` | `string` | 否 | 可选。用户的语言代码。内容语言代码。使用 [BCP47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 定义的语言标签。 |
| `generateContentRequest.toolConfig.includeServerSideToolInvocations` | `boolean` | 否 | 可选。如果为 true，API 响应将在 `Content` 消息中包含服务器端工具调用和响应。这使客户端能够观察服务器的工具交互。 |
| `generateContentRequest.safetySettings` | `SafetySetting array` | 否 | 可选。用于屏蔽不安全内容的唯一 `SafetySetting` 实例列表。此设置将应用于 `GenerateContentRequest.contents` 和 `GenerateContentResponse.candidates`。每个 `SafetyCategory` 类型不应有多个设置。API 将屏蔽任何未达到这些设置所设阈值的内容和响应。此列表会覆盖 safety_settings 中为每个 `SafetyCategory` 指定的默认设置。如果列表中没有为给定的 `SafetyCategory` 提供 `SafetySetting`，API 将使用该类别的默认安全设置。支持的有害类别包括 HARM_CATEGORY_HATE_SPEECH、HARM_CATEGORY_SEXUALLY_EXPLICIT、HARM_CATEGORY_DANGEROUS_CONTENT、HARM_CATEGORY_HARASSMENT、HARM_CATEGORY_CIVIC_INTEGRITY、HARM_CATEGORY_JAILBREAK。有关可用安全设置的详细信息，请参阅[指南](/docs/safety-settings)。另请参阅[安全指南](/docs/safety-guidance)，了解如何将安全考量融入你的 AI 应用。 |
| `generateContentRequest.safetySettings.category` | `HarmCategory` | 是 | 该设置对应的类别。可选值： `HARM_CATEGORY_UNSPECIFIED`：未指定类别。 `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论及内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情露骨内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或颠覆模型安全准则的 prompt（越狱尝试）。 |
| `generateContentRequest.safetySettings.threshold` | `string enum` | 是 | 控制伤害被拦截的概率阈值。可选值： `HARM_BLOCK_THRESHOLD_UNSPECIFIED`：未指定阈值。 `BLOCK_LOW_AND_ABOVE`：NEGLIGIBLE 级别的内容会被允许。 `BLOCK_MEDIUM_AND_ABOVE`：NEGLIGIBLE 与 LOW 级别的内容会被允许。 `BLOCK_ONLY_HIGH`：NEGLIGIBLE、LOW 与 MEDIUM 级别的内容会被允许。 `BLOCK_NONE`：所有内容都会被允许。 `OFF`：关闭安全过滤器。 |
| `generateContentRequest.generationConfig` | `GenerationConfig` | 否 | 可选。模型生成和输出的配置选项。 |
| `generateContentRequest.generationConfig.candidateCount` | `integer` | 否 | 可选。要返回的生成响应数量。若未设置，默认值为 1。请注意，这对上一代模型（Gemini 1.0 系列）不适用 |
| `generateContentRequest.generationConfig.stopSequences` | `string array` | 否 | 可选。将停止输出生成的字符序列集合（最多 5 个）。若指定，API 会在首次出现 `stop_sequence` 时停止。该停止序列不会包含在响应中。 |
| `generateContentRequest.generationConfig.maxOutputTokens` | `integer` | 否 | 可选。响应候选中包含的最大 token 数。注意：默认值因模型而异，请参阅 `getModel` 函数返回的 `Model` 的 `Model.output_token_limit` 属性。 |
| `generateContentRequest.generationConfig.temperature` | `number` | 否 | 可选。控制输出的随机性。注意：默认值因模型而异，请参阅 `getModel` 函数返回的 `Model` 的 `Model.temperature` 属性。取值范围为 [0.0, 2.0]。该字段已不再受支持，在 Gemini 3.6 Flash 及更新的模型上会被静默忽略。 |
| `generateContentRequest.generationConfig.topP` | `number` | 否 | 可选。采样时要考虑的 token 最大累积概率。模型使用 Top-k 与 Top-p（核采样）的组合采样。tokens 按其被赋予的概率排序，从而只考虑最可能的 tokens。Top-k 采样直接限制要考虑的 token 最大数量，而核采样则基于累积概率限制 token 数量。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示该模型不应用 top-k 采样，且不允许在请求中设置 `top_k`。该字段已不再受支持，在 Gemini 3.6 Flash 及更新的模型上会被静默忽略。 |
| `generateContentRequest.generationConfig.topK` | `integer` | 否 | 可选。采样时要考虑的 token 最大数量。Gemini 模型使用 Top-p（核采样）或 Top-k 与核采样的组合。Top-k 采样考虑 `top_k` 个最可能的 token 集合。使用核采样的模型不允许设置 top_k。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示该模型不应用 top-k 采样，且不允许在请求中设置 `top_k`。该字段已不再受支持，在 Gemini 3.6 Flash 及更新的模型上会被静默忽略。 |
| `generateContentRequest.generationConfig.seed` | `integer` | 否 | 可选。解码中使用的随机种子。若未设置，请求将使用随机生成的种子。 |
| `generateContentRequest.generationConfig.responseMimeType` | `string` | 否 | 可选。所生成候选文本的 MIME 类型。支持的 MIME 类型：`text/plain`：（默认）文本输出。`application/json`：响应候选中返回 JSON 响应。`text/x.enum`：响应候选中以字符串形式返回 ENUM。所有受支持文本 MIME 类型的列表请参阅[文档](/docs/file-input-methods#text-file-types)。 |
| `generateContentRequest.generationConfig.responseJsonSchema` | `object` | 否 | 可选。内部细节字段。请使用 `responseJsonSchema` 而不是该字段。 |
| `generateContentRequest.generationConfig.presencePenalty` | `number` | 否 | 可选。存在惩罚（presence penalty）会在某个 token 已出现在响应中时，应用于下一个 token 的 logprobs。该惩罚是二元的开关，不取决于该 token 被使用的次数（首次之后）。若需要随使用次数递增的惩罚，请使用 frequency_penalty。正惩罚会抑制使用已出现过的 token，从而扩大词汇量；负惩罚会鼓励使用已出现过的 token，从而缩小词汇量。 |
| `generateContentRequest.generationConfig.frequencyPenalty` | `number` | 否 | 可选。频率惩罚（frequency penalty）会应用到下一个 token 的 logprobs，并按该 token 目前已在响应中出现的次数相乘。正惩罚会抑制使用已用过的 token，且抑制程度与使用次数成正比：某个 token 被用得越多，模型就越难再次使用它，从而扩大响应的词汇量。注意：*负*惩罚会鼓励模型重复使用 token，程度与使用次数成正比。较小的负值会缩小响应的词汇量；较大的负值会让模型开始反复输出某个常见 token，直到触及 max_output_tokens 上限。 |
| `generateContentRequest.generationConfig.responseLogprobs` | `boolean` | 否 | 可选。若为 true，则在响应中导出 logprobs 结果。 |
| `generateContentRequest.generationConfig.logprobs` | `integer` | 否 | 可选。仅在 response_logprobs=True 时有效。它设置每个解码步骤在 Candidate.logprobs_result 中返回的 top logprobs 数量（包含被选中的候选）。该数值必须在 [0, 20] 范围内。 |
| `generateContentRequest.generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | 可选。启用增强的公民回答（civic answers）。并非所有模型都可用。 |
| `generateContentRequest.generationConfig.responseModalities` | `string enum array` | 否 | 可选。请求的响应模态。表示模型可以返回、且响应中应当出现的模态集合，必须与响应的模态精确匹配。一个模型可能有多组受支持的模态组合。若请求的模态与任何受支持的组合都不匹配，将返回错误。空列表等同于只请求文本。可选值： `MODALITY_UNSPECIFIED`：默认值。 `TEXT`：表示模型应返回文本。 `IMAGE`：表示模型应返回图像。 `AUDIO`：表示模型应返回音频。 |
| `generateContentRequest.generationConfig.speechConfig` | `SpeechConfig` | 否 | 可选。语音生成配置。 |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | 单说话人输出时的配置。 |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能取以下值之一： |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音的配置。 |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `generateContentRequest.generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 已存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | 可选。多说话人设置的配置。它与 voice_config 字段互斥。 |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | 全部已启用的说话人语音。 |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | 要使用的说话人名称，应与 prompt 中的名称一致。 |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | 要使用的语音配置。 |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能取以下值之一： |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音的配置。 |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `generateContentRequest.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 已存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `generateContentRequest.generationConfig.speechConfig.languageCode` | `string` | 否 | 可选。用户为应用配置使用的 IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 语言代码，用于语音识别与合成。有效取值包括：`de-DE`、`en-AU`、`en-GB`、`en-IN`、`en-US`、`es-US`、`fr-FR`、`hi-IN`、`pt-BR`、`ar-XA`、`es-ES`、`fr-CA`、`id-ID`、`it-IT`、`ja-JP`、`tr-TR`、`vi-VN`、`bn-IN`、`gu-IN`、`kn-IN`、`ml-IN`、`mr-IN`、`ta-IN`、`te-IN`、`nl-NL`、`ko-KR`、`cmn-CN`、`pl-PL`、`ru-RU` 与 `th-TH`。 |
| `generateContentRequest.generationConfig.speechConfig.textNormalization` | `string enum` | 否 | 可选。控制语音合成前的文本规范化。可选值： `TEXT_NORMALIZATION_UNSPECIFIED`：未指定文本规范化模式，默认为 `AUTO`。 `AUTO`：根据模型与语音模式自动决定是否应用文本规范化。 `ENABLED`：对数字、货币、日期与单位启用文本规范化。 `DISABLED`：对已预先规范化或注音形式的输入禁用文本规范化。 |
| `generateContentRequest.generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | 可选。思考功能的配置。若为不支持思考的模型设置该字段，将返回错误。 |
| `generateContentRequest.generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | 表示是否在响应中包含思考内容。若为 true，则仅在可用时返回思考内容。 |
| `generateContentRequest.generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | 模型应生成的 thoughts token 数量。 |
| `generateContentRequest.generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | 可选。控制模型在产出响应之前内部推理过程的最大深度。默认值取决于模型。更多细节请参阅[思考级别指南](/docs/thinking#thinking-levels)。建议用于 Gemini 3 及更新的模型，在更早的模型上使用会导致错误。可选值： `THINKING_LEVEL_UNSPECIFIED`：默认值。 `MINIMAL`：几乎不思考或不思考。 `LOW`：低思考级别。 `MEDIUM`：中等思考级别。 `HIGH`：高思考级别。 `XHIGH`：极高思考级别。 |
| `generateContentRequest.generationConfig.imageConfig` | `ImageConfig` | 否 | 可选。图像生成配置。若为不支持这些配置选项的模型设置该字段，将返回错误。 |
| `generateContentRequest.generationConfig.imageConfig.aspectRatio` | `string` | 否 | 可选。要生成图像的宽高比。支持的宽高比：`1:1`、`1:4`、`4:1`、`1:8`、`8:1`、`2:3`、`3:2`、`3:4`、`4:3`、`4:5`、`5:4`、`9:16`、`16:9` 或 `21:9`。若未指定，模型将根据所提供的参考图像选择默认宽高比。 |
| `generateContentRequest.generationConfig.imageConfig.imageSize` | `string` | 否 | 可选。指定所生成图像的尺寸。支持的取值有 `512`、`1K`、`2K`、`4K`。若未指定，模型将使用默认值 `1K`。 |
| `generateContentRequest.generationConfig.imageConfig.background` | `string enum` | 否 | 可选。所生成图像的背景透明度模式。可选值： `BACKGROUND_UNSPECIFIED`：默认值，按 `AUTO` 处理。 `AUTO`：模型根据 prompt 自动决定背景是透明还是不透明确。当输出 MIME 类型为 `image/png`、`image/jpeg` 或未设置时受支持（未设置时，透明图像以 `image/png` 返回，不透明图像以 `image/jpeg` 返回）。 `TRANSPARENT`：生成透明背景的图像。当输出 MIME 类型为 `image/png` 或未设置时受支持（未设置时返回 `image/png`）；当输出 MIME 类型为 `image/jpeg` 时会以 `INVALID_ARGUMENT` 失败。 `OPAQUE`：生成不透明背景的图像。 |
| `generateContentRequest.generationConfig.imageConfig.task` | `string enum` | 否 | 可选。可选的图像任务。若未设置，模型会根据 prompt 与输入图像自行决定。可选值： `TASK_UNSPECIFIED`：模型根据 prompt 与输入图像自行决定。 `UPSCALE`：在不改变内容的前提下把输入图像放大到 `image_size`。按输入顺序为每张输入图像返回一张图像。 `SVG_LAYERING`：以分离的 SVG 图层形式生成图像。 |
| `generateContentRequest.generationConfig.mediaResolution` | `string enum` | 否 | 可选。若指定，将使用所指定的媒体分辨率。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低（64 tokens）。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中（256 tokens）。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高（以 256 tokens 缩放重构图）。 |
| `generateContentRequest.generationConfig.enableAffectiveDialog` | `boolean` | 否 | 可选。若启用，模型将识别情绪并相应调整其响应。 |
| `generateContentRequest.generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | 可选。响应输出格式的配置。可通过扁平结构按模态（文本、音频、图像）指定输出配置。 |
| `generateContentRequest.generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | 可选。文本输出格式配置。 |
| `generateContentRequest.generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | 可选。文本输出的 MIME 类型。可选值： `MIME_TYPE_UNSPECIFIED`：默认值，该值未被使用。 `APPLICATION_JSON`：JSON 输出格式。 `TEXT_PLAIN`：纯文本输出格式。 |
| `generateContentRequest.generationConfig.responseFormat.text.schema` | `object` | 否 | 可选。输出应遵循的 JSON schema。仅在 mime_type 为 APPLICATION_JSON 时适用。 |
| `generateContentRequest.generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | 可选。音频输出格式配置。 |
| `generateContentRequest.generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | 可选。音频输出的 MIME 类型。可选值： `MIME_TYPE_UNSPECIFIED`：默认值，该值未被使用。 `AUDIO_MP3`：MP3 音频格式。 `AUDIO_OGG_OPUS`：OGG Opus 音频格式。 `AUDIO_L16`：原始 PCM（L16）音频格式。 `AUDIO_WAV`：WAV 音频格式。 `AUDIO_ALAW`：A-law 音频格式。 `AUDIO_MULAW`：Mu-law 音频格式。 |
| `generateContentRequest.generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | 可选。音频输出的投递模式。可选值： `DELIVERY_UNSPECIFIED`：默认值，该值未被使用。 `INLINE`：音频数据以行内方式在响应中返回。 `URI`：音频数据以 URI 形式返回。 |
| `generateContentRequest.generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | 可选。采样率（Hz）。 |
| `generateContentRequest.generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | 可选。比特率（比特每秒，bps）。仅适用于压缩格式（MP3、Opus）。 |
| `generateContentRequest.generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | 可选。图像输出格式配置。 |
| `generateContentRequest.generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | 可选。图像输出的 MIME 类型。可选值： `MIME_TYPE_UNSPECIFIED`：默认值，该值未被使用。 `IMAGE_JPEG`：JPEG 图像格式。 `IMAGE_PNG`：PNG 图像格式。 |
| `generateContentRequest.generationConfig.responseFormat.image.delivery` | `string enum` | 否 | 可选。图像输出的投递模式。可选值： `DELIVERY_UNSPECIFIED`：默认值，该值未被使用。 `INLINE`：图像数据以行内方式在响应中返回。 `URI`：图像数据以 URI 形式返回。 |
| `generateContentRequest.generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | 可选。图像输出的宽高比。可选值： `ASPECT_RATIO_UNSPECIFIED`：默认值，该值未被使用。 `ASPECT_RATIO_ONE_BY_ONE`：1:1 宽高比。 `ASPECT_RATIO_TWO_BY_THREE`：2:3 宽高比。 `ASPECT_RATIO_THREE_BY_TWO`：3:2 宽高比。 `ASPECT_RATIO_THREE_BY_FOUR`：3:4 宽高比。 `ASPECT_RATIO_FOUR_BY_THREE`：4:3 宽高比。 `ASPECT_RATIO_FOUR_BY_FIVE`：4:5 宽高比。 `ASPECT_RATIO_FIVE_BY_FOUR`：5:4 宽高比。 `ASPECT_RATIO_NINE_BY_SIXTEEN`：9:16 宽高比。 `ASPECT_RATIO_SIXTEEN_BY_NINE`：16:9 宽高比。 `ASPECT_RATIO_TWENTY_ONE_BY_NINE`：21:9 宽高比。 `ASPECT_RATIO_ONE_BY_EIGHT`：1:8 宽高比。 `ASPECT_RATIO_EIGHT_BY_ONE`：8:1 宽高比。 `ASPECT_RATIO_ONE_BY_FOUR`：1:4 宽高比。 `ASPECT_RATIO_FOUR_BY_ONE`：4:1 宽高比。 |
| `generateContentRequest.generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | 可选。图像输出的尺寸。可选值： `IMAGE_SIZE_UNSPECIFIED`：默认值，该值未被使用。 `IMAGE_SIZE_FIVE_TWELVE`：512px 图像尺寸。 `IMAGE_SIZE_ONE_K`：1K 图像尺寸。 `IMAGE_SIZE_TWO_K`：2K 图像尺寸。 `IMAGE_SIZE_FOUR_K`：4K 图像尺寸。 |
| `generateContentRequest.generationConfig.translationConfig` | `TranslationConfig` | 否 | 可选。实时语音到语音翻译的配置。仅 Live API（通过 WebSockets 使用 `BidiGenerateContent` / `BidiGenerateContentConstrained`）配合 `gemini-4-live-translate` 等 Live Translate 模型时受支持。单次调用的 `generateContent`、`streamGenerateContent` 或 Batch API 不支持。 |
| `generateContentRequest.generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | 翻译的目标语言。支持的取值为 BCP-47 语言代码（例如 "en"、"es"、"fr"）。 |
| `generateContentRequest.generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | 可选。若为 true，当使用目标语言说话时模型会生成音频，本质上就是复述输入。若为 false，则不会为目标语言生成音频。 |
| `generateContentRequest.generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | 可选。音频转写（语音识别）的配置。 |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中可能出现哪些语言。若省略或为空，则默认为自动语言检测。 |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名、专有名词、行话）。 |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳的生成。 |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | 可选。配置说话人分离（diarization）。 |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | 可选。待通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会将音频输入与该文本对照评估，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `generateContentRequest.generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | 可选。配置转写模式。支持的取值：`VERBATIM`、`SMART`。若未指定，默认为 `VERBATIM` 转写。在 `SMART` 模式下，模型会执行去除不流畅表达（去除填充词、重复与起句失误）、轻度语法清理、自动排版（段落、项目符号、编号列表）以及少量用户编辑（行内自我纠正）。时间戳与说话人分离与 `SMART` 模式不兼容。可选值： `MODE_UNSPECIFIED`：未指定转写模式。 `VERBATIM`：逐字转写模式。 `SMART`：智能转写模式。 |
| `generateContentRequest.cachedContent` | `string` | 否 | 可选。用作上下文以服务预测的[缓存](/docs/caching)内容名称。格式：`cachedContents/{cachedContent}` |
| `generateContentRequest.serviceTier` | `ServiceTier` | 否 | 可选。请求的服务层级。 可选值： `unspecified`：默认服务层级，即标准层级。 `standard`：标准服务层级。 `flex`：Flex 服务层级。 `priority`：优先服务层级。 |
| `generateContentRequest.store` | `boolean` | 否 | 可选。配置给定请求的日志记录行为。如果设置，将优先于项目级日志配置。 |
| `generateContentRequest.continuationToken` | `string` | 否 | 可选。一个不透明的续传 token，用于从之前因 `finish_reason` 设置为 `CONTINUATION` 而停止的 `GenerateContent` 或 `StreamGenerateContent` 响应继续生成。请注意，当请求中提供续传 token 时，`contents` 是必填的，并且必须与初始请求中的 prompt 和对话历史完全一致。 |
| `generateContentRequest.labels` | `object` | 否 | 可选。为该请求设置带用户自定义元数据的标签。可选。标签必须遵循标准的统一 Cloud 标签要求：- 标签键必须以字母开头。- 标签键与取值长度不得超过 63 个字符（Unicode 码点），且只能包含小写字母、数字字符、下划线与短横线。- 允许使用国际字符。用法：- 来自聚合方的安全标识符：使用键 `safety_identifier`（例如 `{"safety_identifier": "user_session_123"}`） |
| `generateContentRequest.cacheControl` | `RequestCacheControl` | 否 | 可选。请求级前缀缓存控制。省略时，应用项目或平台默认值。除非 `mode` 为 `OFF`（否则返回 `INVALID_ARGUMENT`），否则不能与 `cached_content` 组合使用。 |
| `generateContentRequest.cacheControl.mode` | `string enum` | 是 | 请求级前缀缓存模式。省略 `cache_control` 时应用项目或平台默认值。 可选值： `MODE_UNSPECIFIED`：未指定缓存模式。当请求中提供了 `cache_control` 时，请显式设置 `mode`。 `OFF`：禁用此请求的所有缓存写入，但仍允许缓存读取查找。 |


**示例请求** 


:::tabs

@tab 文本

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

@tab 聊天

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

@tab 内联媒体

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

@tab 视频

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

@tab PDF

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

@tab 缓存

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

@tab 系统指令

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


## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `totalTokens` | `integer` | 否 | `Model` 将 `prompt` 分词后得到的 token 数。始终为非负数。 |
| `cachedContentTokenCount` | `integer` | 否 | prompt 中被缓存部分（缓存内容）的 token 数。 |
| `promptTokensDetails` | `ModalityTokenCount array` | 否 | 仅用于输出。请求输入中被处理的模态列表。 |
| `promptTokensDetails.modality` | `GenerativeLanguageModality` | 否 | 与该 token 计数关联的模态。可选值： `MODALITY_UNSPECIFIED`：未指定模态。 `TEXT`：纯文本。 `IMAGE`：图像。 `VIDEO`：视频。 `AUDIO`：音频。 `DOCUMENT`：文档，例如 PDF。 |
| `promptTokensDetails.tokenCount` | `integer` | 否 | token 数量。 |
| `cacheTokensDetails` | `ModalityTokenCount array` | 否 | 仅用于输出。在缓存内容中处理过的模态列表。 |
| `cacheTokensDetails.modality` | `GenerativeLanguageModality` | 否 | 与该 token 计数关联的模态。可选值： `MODALITY_UNSPECIFIED`：未指定模态。 `TEXT`：纯文本。 `IMAGE`：图像。 `VIDEO`：视频。 `AUDIO`：音频。 `DOCUMENT`：文档，例如 PDF。 |
| `cacheTokensDetails.tokenCount` | `integer` | 否 | token 数量。 |
