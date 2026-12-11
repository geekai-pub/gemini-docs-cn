#!/usr/bin/env python3
"""Temporary helper: translate table-heavy API pages using a shared description dict."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

D = {
    "—": "—",
    "The model ID, for example `gemini-2.5-flash`. Forms the resource name `models/{model}`.":
        "模型 ID，例如 `gemini-2.5-flash`。用于组成资源名 `models/{model}`。",
    "The batch to create.": "要创建的批处理。",
    "The name of the `Model` to use for generating the completion. Format: `models/{model}`.":
        "用于生成补全的 `Model` 名称。格式：`models/{model}`。",
    "The user-defined name of this batch.": "用户为该批处理自定义的名称。",
    "Input configuration of the instances on which batch processing are performed.":
        "执行批处理时所针对实例的输入配置。",
    "The source of the input. Union field `source` can be only one of the following:":
        "输入的来源。Union 字段 `source` 只能是以下之一：",
    "The name of the `File` containing the input requests.": "包含输入请求的 `File` 名称。",
    "The requests to be processed in the batch.": "要在该批处理中处理的请求。",
    "The request to be processed in the batch.": "要在该批处理中处理的单个请求。",
    "The model's resource name. This serves as an ID for the Model to use. This name should match a model name returned by the `ListModels` method. Format: `models/{model}`":
        "模型的资源名，用作所选 Model 的 ID。该名称应与 `ListModels` 方法返回的模型名称一致。格式：`models/{model}`",
    "The content to embed. Only the `parts.text` fields will be counted.":
        "要生成嵌入的内容，仅统计 `parts.text` 字段。",
    "Ordered `Parts` that constitute a single message. Parts may have different MIME types.":
        "构成单条消息的有序 `Parts`。各 Part 可以具有不同的 MIME 类型。",
    "Union field `data` can be only one of the following:": "Union 字段 `data` 只能是以下之一：",
    "Inline text.": "内联文本。",
    "Inline media bytes.": "内联媒体字节。",
    "The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types).":
        "源数据的 IANA 标准 MIME 类型。支持的类型示例：- 图片：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf。更多背景信息参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。",
    "Raw bytes for media formats.": "媒体格式的原始字节。",
    'Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`.':
        "可选。指定模型引用该 blob 时使用的名称（例如 “my_blob.png”）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，该名称用作 blob 的引用标识符。",
    "A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values.":
        "模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及函数的参数及其取值。",
    "The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128.":
        "要调用的函数名称。只能由 a-z、A-Z、0-9 组成，或包含下划线与短横线，最大长度为 128。",
    "Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`.":
        "可选。函数调用的唯一标识符。若已填写，客户端应执行该 `function_call` 并返回带有匹配 `id` 的响应。",
    "Optional. The function parameters and values in JSON object format.":
        "可选。以 JSON 对象格式给出的函数参数及其取值。",
    "The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model.":
        "`FunctionCall` 的结果输出，包含表示 `FunctionDeclaration.name` 的字符串，以及一个承载该函数任意输出的结构化 JSON 对象，会作为模型的上下文。",
    'The function response in JSON object format. Callers can use any keys of their choice that fit the function\'s syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal).':
        "以 JSON 对象格式给出的函数响应。调用方可以使用任何符合该函数语法的键来返回函数输出，例如 “output”“result” 等。特别是当函数调用执行失败时，响应可以带有一个 “error” 键，以便把错误详情返回给模型。要包含多媒体内容，可以使用一个仅含单个 “$ref” 键的子对象，其值为承载该多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。",
    "Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`.":
        "可选。该响应所针对的函数调用的标识符。由客户端填写，以匹配对应的函数调用 `id`。",
    "Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types.":
        "可选。构成函数响应的有序 `Parts`。各 Part 可以具有不同的 IANA MIME 类型。",
    "The data of the function response part. Union field `data` can be only one of the following:":
        "函数响应 part 的数据。Union 字段 `data` 只能是以下之一：",
    "The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types).":
        "源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg。若提供了不支持的 MIME 类型，将返回错误。受支持类型的完整列表参见[支持的文件格式](/docs/file-input-methods#supported-content-types)。",
    'Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`).':
        '可选。blob 的显示名称。用于提供标签或文件名以区分不同 blob，并可从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。',
    "URI based data.": "基于 URI 的数据。",
    "URI.": "URI。",
    "The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types).":
        "源数据的 IANA 标准 MIME 类型。若提供了不支持的 MIME 类型，将返回错误。受支持类型的完整列表参见[多模态函数响应](/docs/function-calling#multimodal)与[支持的文件格式](/docs/file-input-methods#supported-content-types)。",
    'Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`).':
        '可选。文件的显示名称。用于提供标签或文件名以区分不同文件数据，并可从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。',
    "Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following:":
        "控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置该字段，以配置按 part 进行的静态媒体预处理。Union 字段 `metadata` 只能是以下之一：",
    "Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data.":
        "可选。视频元数据。仅当视频数据通过 inline_data 或 file_data 提供时才应指定该元数据。",
    "Optional. The start offset of the video.": "可选。视频的起始偏移。",
    "Optional. The end offset of the video.": "可选。视频的结束偏移。",
    "Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0].":
        "可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 取值范围为 (0.0, 24.0]。",
    "Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript.":
        "可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：提取视频帧。 `AUDIO`：提取音轨。 `TRANSCRIPT`：提取音频转写文本。",
    "Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data.":
        "可选。文档元数据。仅当文档数据通过 inline_data 或 file_data 提供时才应指定该元数据。",
    "Optional. 1-indexed inclusive start page.": "可选。起始页码，从 1 开始计数且包含该页。",
    "Optional. 1-indexed inclusive end page.": "可选。结束页码，从 1 开始计数且包含该页。",
    "Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text.":
        "可选。要返回的内容层。当设置了 DocumentMetadata 时，若为空则默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时使用默认的文档处理方式（例如对 PDF 使用页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：提取的页面文本。",
    "Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data.":
        "可选。电子表格元数据。仅当电子表格数据通过 inline_data 或 file_data 提供时才应指定该元数据。",
    'Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used.':
        "可选。要提取的单元格范围，使用 A1 表示法（例如 “A1:D10”）。若未设置，则使用工作表中全部已占用的区域。",
    "Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted.":
        "可选。要提取的工作表索引（从 1 开始，按工作簿顺序）。若未设置，则提取所有工作表。",
    "Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet.":
        "可选。要返回的内容层。当设置了 SpreadsheetMetadata 时，若为空则默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格值、合并与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。",
    "Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data.":
        "可选。音频元数据。仅当音频数据通过 inline_data 或 file_data 提供时才应指定该元数据。",
    "Optional. The start offset of the audio, relative to the start of the audio stream.":
        "可选。音频的起始偏移，相对于音频流的起始位置。",
    "Optional. The end offset of the audio, relative to the start of the audio stream.":
        "可选。音频的结束偏移，相对于音频流的起始位置。",
    "Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases.":
        "可选。模型为理解本 part 的媒体所采用的处理方式。仅对视频 part（使用视频 MIME 的 `inline_data` 或 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认为各模型特定的处理方式。 `STATIC`：按固定帧率抽帧，所有帧都会放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景使用。",
    "Optional. Media resolution for the input media.": "可选。输入媒体的分辨率设置。",
    "The media resolution level. Union field `value` can be only one of the following:":
        "媒体分辨率级别。Union 字段 `value` 只能是以下之一：",
    "The tokenization quality used for given media. for Gemini API support . 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high.":
        "给定媒体所用的分词质量，供 Gemini API 使用。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。",
    "Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`.":
        "可选。表示该函数调用仍在继续，还会返回更多响应，从而把该函数调用变为生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。若设为 false，后续响应将不再被考虑。允许返回空的 `response` 并设置 `will_continue=False` 来表示该函数调用已结束。这仍可能触发模型生成；若要避免触发生成并结束该函数调用，可另外将 `scheduling` 设为 `SILENT`。",
    "Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output.":
        "可选。指定该响应应如何排入对话。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未使用。 `SILENT`：仅将结果加入对话上下文，既不打断也不触发生成。 `WHEN_IDLE`：将结果加入对话上下文，并在不打断进行中的生成的前提下提示生成输出。 `INTERRUPT`：将结果加入对话上下文，打断进行中的生成并提示生成输出。",
    "Optional. The IANA standard MIME type of the source data.": "可选。源数据的 IANA 标准 MIME 类型。",
    'Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`.':
        "可选。指定模型引用该文件时使用的名称（例如 “my_file.pdf”）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，该名称用作文件的引用标识符。",
    "Code generated by the model that is meant to be executed.": "由模型生成、用于执行的代码。",
    "Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language.":
        "`code` 所使用的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言，不应使用该值。 `PYTHON`：Python >= 3.10，可用 numpy 与 simpy。Python 是默认语言。",
    "The code to be executed.": "要执行的代码。",
    "Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`.":
        "可选。`ExecutableCode` part 的唯一标识符。服务端会返回带有匹配 `id` 的 `CodeExecutionResult`。",
    "Result of executing the `ExecutableCode`.": "执行 `ExecutableCode` 得到的结果。",
    "Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present.":
        "代码执行的结果。可选值： `OUTCOME_UNSPECIFIED`：未指定状态，不应使用该值。 `OUTCOME_OK`：代码执行成功完成，`output` 中包含 stdout（若有）。 `OUTCOME_FAILED`：代码执行失败，`output` 中包含 stderr 与 stdout（若有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长已被取消，可能包含也可能不包含部分 `output`。",
    "Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id.":
        "可选。该结果所对应的 `ExecutableCode` part 标识符。仅当对应的 `ExecutableCode` 带有 id 时才会填写。",
    "Optional. Contains stdout when code execution is successful, stderr or other description otherwise.":
        "可选。代码执行成功时包含 stdout；否则包含 stderr 或其他说明。",
    "Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API.":
        "服务端工具调用。当模型预测出应在服务端执行的工具调用时会填写该字段。客户端应将该 message 回传给 API。",
    "The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO.":
        "被调用的工具类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐式工具。",
    "The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO.":
        "被调用的工具类型，与对应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL 上下文工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google 地图工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐式工具。",
    "Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`.":
        "可选。工具调用的唯一标识符。服务端会返回带有匹配 `id` 的工具响应。",
    "Optional. The name of the tool that was called.": "可选。被调用的工具名称。",
    'Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...}':
        "可选。工具调用的参数。示例：{\"arg1\" : \"value1\", \"arg2\" : \"value2\" , ...}",
    "The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`.":
        "服务端执行 `ToolCall` 得到的输出。该字段由客户端填写，内容为执行对应 `ToolCall` 的结果。",
    "Optional. The identifier of the tool call this response is for.": "可选。该响应所针对的工具调用标识符。",
    "Optional. The tool response.": "可选。工具响应。",
    "Optional. Indicates if the part is thought from the model.": "可选。表示该 part 是否为模型的思考内容。",
    "Optional. An opaque signature for the thought so it can be reused in subsequent requests.":
        "可选。思考内容的不透明签名，便于在后续请求中复用。",
    "Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams.":
        "与该 Part 关联的自定义元数据。使用 genai.Part 作为内容表示的智能体可能需要跟踪这些额外信息，例如该 Part 来源的文件/源名称，或用于多路复用多个 Part 流的方式。",
    "Optional. Audio (input or output) transcription. This is only set when this Part contains audio data.":
        "可选。音频（输入或输出）的转写文本。仅当该 Part 包含音频数据时才会设置。",
    "The transcription text of this audio segment.": "该音频片段的转写文本。",
    'Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set.':
        "可选。标识该音频片段说话人的标签（例如 “spk_1”“spk_2”）。设置了说话人分离时存在。",
    "Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set.":
        "可选。词级的详细转写内容与时间信息。设置了 word_timestamp 时存在。",
    "Transcript of the word.": "该词的转写文本。",
    "Optional. Start offset in time of the word relative to the start of the audio.":
        "可选。该词在时间上的起始偏移，相对于音频的起始位置。",
    "Optional. End offset in time of the word relative to the start of the audio.":
        "可选。该词在时间上的结束偏移，相对于音频的起始位置。",
    "Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style.":
        "可选。应用于文本 part 的元数据，用于定制其朗读或合成方式，例如指定说话人身份或说话风格。",
    "Optional. Optional speaker name for multi-speaker synthesis.": "可选。多说话人合成时可选的说话人名称。",
    "Optional. Optional style instruction for the speech synthesis.": "可选。语音合成时可选的风格指令。",
    "Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset.":
        "可选。内容的生成方，必须是 'user' 或 'model'。在多轮对话中建议设置，否则可以留空或不设置。",
    "Optional. Configuration for the EmbedContent request.": "可选。EmbedContent 请求的配置。",
    "Optional. The title for the text.": "可选。该文本的标题。",
    "Optional. The task type of the embedding. 可选值： `TASK_TYPE_UNSPECIFIED`: Unset value, which will default to one of the other enum values. `RETRIEVAL_QUERY`: Specifies the given text is a query in a search/retrieval setting. `RETRIEVAL_DOCUMENT`: Specifies the given text is a document from the corpus being searched. `SEMANTIC_SIMILARITY`: Specifies the given text will be used for STS. `CLASSIFICATION`: Specifies that the given text will be classified. `CLUSTERING`: Specifies that the embeddings will be used for clustering. `QUESTION_ANSWERING`: Specifies that the given text will be used for question answering. `FACT_VERIFICATION`: Specifies that the given text will be used for fact verification. `CODE_RETRIEVAL_QUERY`: Specifies that the given text will be used for code retrieval.":
        "可选。嵌入的任务类型。可选值： `TASK_TYPE_UNSPECIFIED`：未设置的值，将默认为其他枚举值之一。 `RETRIEVAL_QUERY`：指定给定文本是搜索/检索场景中的查询。 `RETRIEVAL_DOCUMENT`：指定给定文本是被检索语料库中的文档。 `SEMANTIC_SIMILARITY`：指定给定文本将用于 STS（语义相似度）。 `CLASSIFICATION`：指定给定文本将被分类。 `CLUSTERING`：指定这些嵌入将用于聚类。 `QUESTION_ANSWERING`：指定给定文本将用于问答。 `FACT_VERIFICATION`：指定给定文本将用于事实核查。 `CODE_RETRIEVAL_QUERY`：指定给定文本将用于代码检索。",
    "Optional. Whether to silently truncate the input content if it's longer than the maximum sequence length.":
        "可选。当输入内容超过最大序列长度时，是否静默截断。",
    "Optional. Reduced dimension for the output embedding. If set, excessive values in the output embedding are truncated from the end.":
        "可选。输出嵌入的降维维度。若设置，输出嵌入末尾多余的数值会被截断。",
    "Optional. Whether to enable OCR for document content.": "可选。是否为文档内容启用 OCR。",
    "Optional. Whether to extract audio from video content.": "可选。是否从视频内容中提取音频。",
    "Optional. The metadata to be associated with the request.": "可选。要与该请求关联的元数据。",
    "Output only. The metadata associated with the request.": "仅输出。与该请求关联的元数据。",
    "Output only. Identifier. Resource name of the batch. Format: `batches/{batch_id}`.":
        "仅输出。标识符。该批处理的资源名。格式：`batches/{batch_id}`。",
    "Output only. The output of the batch request.": "仅输出。批处理请求的输出。",
    "The output of the batch request. Union field `output` can be only one of the following:":
        "批处理请求的输出。Union 字段 `output` 只能是以下之一：",
    "Output only. The file ID of the file containing the responses. The file will be a JSONL file with a single response per line. The responses will be `EmbedContentResponse` messages formatted as JSON. The responses will be written in the same order as the input requests.":
        "仅输出。包含响应的文件 ID。该文件是 JSONL 文件，每行一个响应。响应为格式化为 JSON 的 `EmbedContentResponse` message，并按与输入请求相同的顺序写入。",
    "Output only. The responses to the requests in the batch. Returned when the batch was built using inlined requests. The responses will be in the same order as the input requests.":
        "仅输出。批中各请求的响应。当批处理使用内联请求构建时返回。响应顺序与输入请求一致。",
    "Output only. The responses to the requests in the batch.": "仅输出。批中各请求的响应。",
    "The output of the request. Union field `output` can be only one of the following:":
        "该请求的输出。Union 字段 `output` 只能是以下之一：",
    "Output only. The error encountered while processing the request.": "仅输出。处理该请求时遇到的错误。",
    "The status code, which should be an enum value of google.rpc.Code.":
        "状态码，应为 google.rpc.Code 的枚举值。",
    "A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client.":
        "面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化后放在 google.rpc.Status.details 字段中发送，或由客户端自行本地化。",
    "A list of messages that carry the error details. There is a common set of message types for APIs to use.":
        "一组携带错误详情的 message。API 有一套通用的 message 类型可供使用。",
    "Output only. The response to the request.": "仅输出。对该请求的响应。",
    "Output only. The embedding generated from the input content.": "仅输出。由输入内容生成的嵌入。",
    "The embedding values. This is for 3P users only and will not be populated for 1P calls.":
        "嵌入的数值。仅面向第三方（3P）用户，第一方（1P）调用不会填写。",
    "This field stores the soft tokens tensor frame shape (e.g. [1, 1, 256, 2048]).":
        "该字段存储 soft tokens 张量的帧形状（例如 [1, 1, 256, 2048]）。",
    "Output only. The usage metadata for the request.": "仅输出。该请求的用量元数据。",
    "Output only. Number of tokens in the prompt.": "仅输出。prompt 中的 tokens 数量。",
    "Output only. List of modalities that were processed in the request input.":
        "仅输出。请求输入中已处理的模态列表。",
    "The modality associated with this token count. 可选值： `MODALITY_UNSPECIFIED`: Unspecified modality. `TEXT`: Plain text. `IMAGE`: Image. `VIDEO`: Video. `AUDIO`: Audio. `DOCUMENT`: Document, e.g. PDF.":
        "与该 token 计数关联的模态。可选值： `MODALITY_UNSPECIFIED`：未指定模态。 `TEXT`：纯文本。 `IMAGE`：图片。 `VIDEO`：视频。 `AUDIO`：音频。 `DOCUMENT`：文档，例如 PDF。",
    "Number of tokens.": "tokens 数量。",
    "Output only. The time at which the batch was created.": "仅输出。该批处理的创建时间。",
    "Output only. The time at which the batch processing completed.": "仅输出。该批处理完成的时间。",
    "Output only. The time at which the batch was last updated.": "仅输出。该批处理的最后更新时间。",
    "Output only. Stats about the batch.": "仅输出。该批处理的统计信息。",
    "Output only. The number of requests in the batch.": "仅输出。该批处理中的请求数量。",
    "Output only. The number of requests that were successfully processed.": "仅输出。成功处理的请求数量。",
    "Output only. The number of requests that failed to be processed.": "仅输出。处理失败的请求数量。",
    "Output only. The number of requests that are still pending processing.": "仅输出。仍在等待处理的请求数量。",
    "Output only. The state of the batch. 可选值： `BATCH_STATE_UNSPECIFIED`: The batch state is unspecified. `BATCH_STATE_PENDING`: The service is preparing to run the batch. `BATCH_STATE_RUNNING`: The batch is in progress. `BATCH_STATE_SUCCEEDED`: The batch completed successfully. `BATCH_STATE_FAILED`: The batch failed. `BATCH_STATE_CANCELLED`: The batch has been cancelled. `BATCH_STATE_EXPIRED`: The batch has expired.":
        "仅输出。该批处理的状态。可选值： `BATCH_STATE_UNSPECIFIED`：未指定批处理状态。 `BATCH_STATE_PENDING`：服务正在准备运行该批处理。 `BATCH_STATE_RUNNING`：批处理正在进行中。 `BATCH_STATE_SUCCEEDED`：批处理已成功完成。 `BATCH_STATE_FAILED`：批处理失败。 `BATCH_STATE_CANCELLED`：批处理已被取消。 `BATCH_STATE_EXPIRED`：批处理已过期。",
    "Optional. The priority of the batch. Batches with a higher priority value will be processed before batches with a lower priority value. Negative values are allowed. Default is 0.":
        "可选。该批处理的优先级。优先级值较高的批处理会先于优先级值较低的批处理被处理。允许使用负值。默认值为 0。",
    "The error result of the operation in case of failure or cancellation.":
        "操作失败或被取消时的错误结果。",
    "The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`.":
        "服务端指定的名称，仅在最初返回它的同一服务内唯一。若使用默认的 HTTP 映射，`name` 应为以 `operations/{unique_id}` 结尾的资源名。",
    "If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available.":
        "若值为 `false`，表示操作仍在进行中；若为 `true`，表示操作已完成，并且 `error` 或 `response` 之一可用。",
    "The standard list filter.": "标准的列表过滤条件。",
    "The standard list page size.": "标准的列表分页大小。",
    "The standard list page token.": "标准的列表分页 token。",
    "When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `parent` is set to `\"projects/example/locations/-\"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation.":
        "当设为 `true` 时，可达的操作会正常返回，不可达的操作则在 ListOperationsResponse.unreachable 字段中返回。仅当跨集合读取时才可为 `true`，例如当 `parent` 设为 \"projects/example/locations/-\" 时。该字段默认不受支持，除非服务或产品专属文档中另有明确说明，否则设置它会返回 `UNIMPLEMENTED` 错误。",
    "A list of operations that matches the specified filter in the request.":
        "请求中与指定过滤条件匹配的操作列表。",
    "The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`.":
        "操作正常且成功时的响应。如果原方法在成功时不返回数据（例如 `Delete`），则响应为 `google.protobuf.Empty`。如果原方法是标准的 `Get`/`Create`/`Update`，响应应为该资源。对于其他方法，响应类型应为 `XxxResponse`，其中 `Xxx` 是原方法名。例如，若原方法名为 `TakeSnapshot()`，推断出的响应类型为 `TakeSnapshotResponse`。",
    "Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any.":
        "与该操作关联的服务专属元数据。它通常包含进度信息以及创建时间等通用元数据。部分服务可能不提供此类元数据。任何返回长时间运行操作的方法都应记录其元数据类型（若有）。",
    "The standard List next-page token.": "标准的 List 下一页 token。",
    "Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations.":
        "无序列表。不可达的资源。当请求设置了 `ListOperationsRequest.return_partial_success` 并跨集合读取时会填写。例如尝试列出所有受支持位置中的全部资源时。",
    "Resource ID segment making up resource `name`. It identifies the resource within its parent collection as described in https://google.aip.dev/122.":
        "组成资源 `name` 的资源 ID 片段。它按照 https://google.aip.dev/122 中的说明在父集合内标识该资源。",
    "Output only. The ID of the environment.": "仅输出。该环境的 ID。",
    "Sources to be mounted into the environment.": "要挂载到环境中的来源。",
    "可选值： `gcs`: A Cloud Storage bucket. `inline`: Inline content. `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://).":
        "可选值： `gcs`：一个 Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：一个通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。",
    "The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path.":
        "环境的来源。对于 Cloud Storage，这里是 Cloud Storage 路径；对于 GitHub，这里是 GitHub 路径。",
    "Where the source should appear in the environment.": "该来源应出现在环境中的位置。",
    "The inline content if `type` is `INLINE`.": "当 `type` 为 `INLINE` 时的内联内容。",
    "Optional encoding for inline content (e.g. `base64`).": "内联内容可选的编码方式（例如 `base64`）。",
    "Output only. The time at which the environment was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).":
        "仅输出。该环境的创建时间，使用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。",
    "Output only. The time at which the environment was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).":
        "仅输出。该环境的最后更新时间，使用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。",
    "Output only. The time at which the environment was last accessed in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).":
        "仅输出。该环境的最后访问时间，使用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。",
    "Output only. The status of the environment container. 可选值： `active`: Output only. The status of the environment container. `expired`: Output only. The status of the environment container.":
        "仅输出。环境容器的状态。可选值： `active`：仅输出。环境容器的状态。 `expired`：仅输出。环境容器的状态。",
    "Network configuration for the environment. **Possible Types:**":
        "该环境的网络配置。**可能的类型：**",
    "List of allowed domains and their configurations. Set to `\"disabled\"` to block all network egress. **Possible Types:**":
        "允许的域名及其配置列表。设置为 \"disabled\" 可阻断所有网络的出站流量。**可能的类型：**",
    "Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains.":
        "允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 允许所有域名。",
    "Headers to inject into requests matching this rule. Key: header name (e.g., \"Authorization\"). Value: header value (e.g., \"Bearer your-token\").":
        "要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 \"Authorization\"）。值：请求头的值（例如 \"Bearer your-token\"）。",
    "Optional. Reference to a server-managed Credential resource by ID.":
        "可选。通过 ID 引用由服务端托管的 Credential 资源。",
    "Output only. The number of files in the environment, output only.":
        "仅输出。该环境中的文件数量，仅输出。",
    "Output only. The total size of the environment files in bytes, output only.":
        "仅输出。该环境文件的总大小（字节），仅输出。",
    "Output only. The compute lifecycle mode for this environment. 可选值： `on_demand`: Output only. The compute lifecycle mode for this environment. `self_hosted`: Output only. The compute lifecycle mode for this environment.":
        "仅输出。该环境的计算生命周期模式。可选值： `on_demand`：仅输出。该环境的计算生命周期模式。 `self_hosted`：仅输出。该环境的计算生命周期模式。",
    "Output only. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only populated for `self_hosted` environments when configured.":
        "仅输出。由客户自定义的任意 JSON 配置，会透传给自托管环境的轮询器。仅在配置了 `self_hosted` 环境时才会填写。",
    "Output only. Secret token generated upon environment creation for self_hosted environments. Used by the self-hosted sandbox daemon to authenticate polling and streaming requests. Only returned when the environment is created; omitted when getting or listing environments later.":
        "仅输出。创建自托管（self_hosted）环境时生成的安全 token，供自托管沙箱守护进程用于认证轮询与流式请求。仅在创建环境时返回；之后获取或列出环境时不再包含。",
    "The file search store ID. Forms the resource name `fileSearchStores/{fileSearchStore}`.":
        "文件搜索存储 ID。用于组成资源名 `fileSearchStores/{fileSearchStore}`。",
    "Optional. The maximum number of `FileSearchStores` to return (per page). The service may return fewer `FileSearchStores`. If unspecified, at most 10 `FileSearchStores` will be returned. The maximum size limit is 20 `FileSearchStores` per page.":
        "可选。每页最多返回的 `FileSearchStore` 数量。服务可能返回更少的 `FileSearchStore`。若未指定，最多返回 10 个 `FileSearchStore`。每页的上限为 20 个 `FileSearchStore`。",
    "Optional. A page token, received from a previous `ListFileSearchStores` call. Provide the `next_page_token` returned in the response as an argument to the next request to retrieve the next page. When paginating, all other parameters provided to `ListFileSearchStores` must match the call that provided the page token.":
        "可选。分页 token，来自上一次 `ListFileSearchStores` 调用。将响应中返回的 `next_page_token` 作为下一次请求的参数传入以获取下一页。分页时，传给 `ListFileSearchStores` 的所有其他参数必须与提供该 page token 的那次调用一致。",
    "The returned rag_stores.": "返回的 rag_stores。",
    "A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no more pages.":
        "可作为 `page_token` 发送以获取下一页的 token。若省略该字段，表示没有更多页。",
    "The file ID. Forms the resource name `files/{file}`.": "文件 ID。用于组成资源名 `files/{file}`。",
    "The trigger ID to list executions from.": "要列出执行记录的触发器 ID。",
    "Optional. Filter expression.": "可选。过滤表达式。",
    "The maximum number of executions to return per page.": "每页返回的执行记录最大数量。",
    "A page token from a previous call to list trigger executions.":
        "来自上一次列出触发器执行记录调用返回的分页 token。",
    "The list of trigger executions.": "触发器执行记录的列表。",
    "Output only. Identifier. The ID of the trigger execution.":
        "仅输出。标识符。触发器执行记录的 ID。",
    "Output only. Identifier. The ID of the trigger that created this execution.":
        "仅输出。标识符。创建该执行记录的触发器 ID。",
    "Output only. The time when the execution was scheduled to run.":
        "仅输出。该执行记录计划运行的时间。",
    "Output only. The time when the execution started.": "仅输出。该执行记录开始的时间。",
    "Output only. The time when the execution finished.": "仅输出。该执行记录结束的时间。",
    "Output only. The status of the execution. 可选值： `in_progress`: The execution is currently in progress. `completed`: The execution completed successfully. `failed`: The execution failed. `skipped`: The execution was skipped (e.g., previous execution still running). `timed_out`: The execution timed out.":
        "仅输出。该执行记录的状态。可选值： `in_progress`：该执行记录正在进行中。 `completed`：该执行记录已成功完成。 `failed`：该执行记录失败。 `skipped`：该执行记录被跳过（例如上一次执行仍在运行）。 `timed_out`：该执行记录超时。",
    "Output only. The ID of the interaction created by this execution, if any.":
        "仅输出。该执行记录所创建的交互 ID（若有）。",
    "Output only. The environment ID used for the execution.": "仅输出。该执行记录所使用的环境 ID。",
    "Output only. The error message if the execution failed.": "仅输出。执行失败时的错误消息。",
    "A token to retrieve the next page of trigger executions. Pass it as `page_token` in the next request. If empty, there are no more pages.":
        "用于获取下一页触发器执行记录的 token。在下次请求中作为 `page_token` 传入。若为空，表示没有更多页。",
    "The batch ID. Forms the resource name `batches/{generateContentBatch}`.":
        "批处理 ID。用于组成资源名 `batches/{generateContentBatch}`。",
    "Optional. The list of fields to update.": "可选。要更新的字段列表。",
}
sys.path.insert(0, str(Path(__file__).resolve().parent))
from extra import EXTRA  # noqa: E402
from extra_prose import EXTRA_PROSE  # noqa: E402

D.update(EXTRA)

FSS_URLS = (
    "/api-reference/file-search/file-search-stores#Resource:FileSearchStore",
    "/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore",
)
for _u in FSS_URLS:
    L = f"[`FileSearchStore`]({_u})"
    D[f'Output only. Immutable. Identifier. The {L} resource name. It is an ID (name excluding the "fileSearchStores/" prefix) that can contain up to 40 characters that are lowercase alphanumeric or dashes (-). It is output only. The unique name will be derived from `display_name` along with a 12 character random suffix. Example: `fileSearchStores/my-awesome-file-search-store-123a456b789c` If `display_name` is not provided, the name will be randomly generated.'] = (
        f"仅输出。不可变。标识符。{L} 的资源名。它是一个 ID（即去掉 “fileSearchStores/” 前缀的名称），最多可包含 40 个字符，字符为小写字母、数字或短横线（-）。该字段仅输出。唯一名称将基于 `display_name` 派生，并附加 12 个字符的随机后缀。示例：`fileSearchStores/my-awesome-file-search-store-123a456b789c`。若未提供 `display_name`，名称将随机生成。"
    )
    D[f'Optional. The human-readable display name for the {L}. The display name must be no more than 512 characters in length, including spaces. Example: "Docs on Semantic Retriever"'] = (
        f"可选。{L} 的人类可读显示名称。显示名称长度不得超过 512 个字符（含空格）。示例：“Docs on Semantic Retriever”"
    )
    D[f'Output only. The Timestamp of when the {L} was created.'] = f"仅输出。{L} 的创建时间戳。"
    D[f'Output only. The Timestamp of when the {L} was last updated.'] = f"仅输出。{L} 的最后更新时间戳。"
    D[f'Output only. The number of documents in the {L} that are active and ready for retrieval.'] = (
        f"仅输出。{L} 中已激活且可供检索的文档数量。"
    )
    D[f'Output only. The number of documents in the {L} that are being processed.'] = (
        f"仅输出。{L} 中正在处理的文档数量。"
    )
    D[f'Output only. The number of documents in the {L} that have failed processing.'] = (
        f"仅输出。{L} 中处理失败的文档数量。"
    )
    D[f'Output only. The size of raw bytes ingested into the {L}. This is the total size of all the documents in the {L}.'] = (
        f"仅输出。已导入到 {L} 的原始字节大小，即 {L} 中所有文档的总大小。"
    )
    D[f"Optional. The embedding model to use for the {L}. The model's resource name. This serves as an ID for the Model to use. Format: `models/{{model}}`. If not specified, the default embedding model will be used."] = (
        f"可选。用于 {L} 的嵌入模型。这里是模型的资源名，用作所选 Model 的 ID。格式：`models/{{model}}`。若未指定，将使用默认嵌入模型。"
    )
    D[f'A {L} is a collection of `Document`s.'] = f"{L} 是一组 `Document` 的集合。"


PROSE_GLOBAL = {
    "## Parameters": "## 参数",
    "## Request Body": "## 请求体",
    "## Request body": "## 请求体",
    "## Response": "## 响应",
    "## Data Models": "## 数据模型",
    "## Data models": "## 数据模型",
    "## Methods": "## 方法",
    "## Resources": "## 资源",
    "**Example request**": "**示例请求**",
    "**Example response**": "**示例响应**",
    "**Possible values:**": "**可选值：**",
    "**Properties:**": "**属性：**",
    "**Example:**": "**示例：**",
    "This API is in Beta. Endpoints are under `/v1beta/`.":
        "该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。",
    "Lists operations that match the specified filter in the request. If the":
        "列出请求中与指定过滤条件匹配的操作。",
    "server doesn't support this method, it returns `UNIMPLEMENTED`.":
        "如果服务端不支持该方法，则返回 `UNIMPLEMENTED`。",
    "Deletes a credential.": "删除一个凭证。",
    "Deletes the [`File`](/api-reference/files#Resource:File).":
        "删除该 [`File`](/api-reference/files#Resource:File)。",
    "Lists executions for a trigger.": "列出一个触发器的执行记录。",
    "Gets information about a specific [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore).":
        "获取指定 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的信息。",
    "Lists all `FileSearchStores` owned by the user.": "列出该用户拥有的所有 `FileSearchStore`。",
    "A [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) is a collection of `Document`s.":
        "[`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 是一组 `Document` 的集合。",
    "Gets an environment.": "获取一个环境。",
    "- `BATCH_STATE_UNSPECIFIED`: The batch state is unspecified.": "- `BATCH_STATE_UNSPECIFIED`：未指定批处理状态。",
    "- `BATCH_STATE_PENDING`: The service is preparing to run the batch.": "- `BATCH_STATE_PENDING`：服务正在准备运行该批处理。",
    "- `BATCH_STATE_RUNNING`: The batch is in progress.": "- `BATCH_STATE_RUNNING`：批处理正在进行中。",
    "- `BATCH_STATE_SUCCEEDED`: The batch completed successfully.": "- `BATCH_STATE_SUCCEEDED`：批处理已成功完成。",
    "- `BATCH_STATE_FAILED`: The batch failed.": "- `BATCH_STATE_FAILED`：批处理失败。",
    "- `BATCH_STATE_CANCELLED`: The batch has been cancelled.": "- `BATCH_STATE_CANCELLED`：批处理已被取消。",
    "- `BATCH_STATE_EXPIRED`: The batch has expired.": "- `BATCH_STATE_EXPIRED`：批处理已过期。",
    "Updates a batch of EmbedContent requests for batch processing.":
        "更新一批 EmbedContent 请求以进行批处理。",
    "Generates a text embedding vector from the input `Content` using the":
        "使用指定的 [Gemini 嵌入",
    "specified [Gemini Embedding": "模型](/docs/models#specialized-task-models)",
    "model](/docs/models#specialized-task-models).": "从输入的 `Content` 生成文本嵌入向量。",
    "A list of floats representing an embedding.": "表示一条嵌入的一组浮点数。",
    "Configurations for the EmbedContent request.": "EmbedContent 请求的配置项。",
    "Metadata on the usage of the embedding request.": "嵌入请求用量相关的元数据。",
    "- `TASK_TYPE_UNSPECIFIED`: Unset value, which will default to one of the other enum values.":
        "- `TASK_TYPE_UNSPECIFIED`：未设置的值，将默认为其他枚举值之一。",
    "- `RETRIEVAL_QUERY`: Specifies the given text is a query in a search/retrieval setting.":
        "- `RETRIEVAL_QUERY`：指定给定文本是搜索/检索场景中的查询。",
    "- `RETRIEVAL_DOCUMENT`: Specifies the given text is a document from the corpus being searched.":
        "- `RETRIEVAL_DOCUMENT`：指定给定文本是被检索语料库中的文档。",
    "- `SEMANTIC_SIMILARITY`: Specifies the given text will be used for STS.":
        "- `SEMANTIC_SIMILARITY`：指定给定文本将用于 STS（语义相似度）。",
    "- `CLASSIFICATION`: Specifies that the given text will be classified.":
        "- `CLASSIFICATION`：指定给定文本将被分类。",
    "- `CLUSTERING`: Specifies that the embeddings will be used for clustering.":
        "- `CLUSTERING`：指定这些嵌入将用于聚类。",
    "- `QUESTION_ANSWERING`: Specifies that the given text will be used for question answering.":
        "- `QUESTION_ANSWERING`：指定给定文本将用于问答。",
    "- `FACT_VERIFICATION`: Specifies that the given text will be used for fact verification.":
        "- `FACT_VERIFICATION`：指定给定文本将用于事实核查。",
    "- `CODE_RETRIEVAL_QUERY`: Specifies that the given text will be used for code retrieval.":
        "- `CODE_RETRIEVAL_QUERY`：指定给定文本将用于代码检索。",
}

PROSE = {
    "batch-api/async-batch-embed-content": {
        "Enqueues a batch of `EmbedContent` requests for batch processing.":
            "将一批 `EmbedContent` 请求加入队列以进行批处理。",
        "We have a `BatchEmbedContents` handler in `GenerativeService`, but it was":
            "`GenerativeService` 中已有一个 `BatchEmbedContents` 处理器，但它是同步的。",
        "synchronized. So we name this one to be `Async` to avoid confusion.":
            "因此为避免混淆，我们将这个接口命名为 `Async`。",
        "## Parameters": "## 参数",
        "## Request Body": "## 请求体",
        "## Response": "## 响应",
        "## Data Models": "## 数据模型",
        "### BatchState": "### BatchState",
        "**Example request**": "**示例请求**",
        "**Example response**": "**示例响应**",
        "**Possible values:**": "**可选值：**",
    },
    "voices": {
        "The Voices API allows you to create custom voices from natural language prompts (Voice Design) or from reference audio and speaker consent recordings (Voice Replication), as well as list, retrieve, and manage custom and prebuilt voices for Text-to-Speech (TTS) synthesis.":
            "**Voices API** 允许你通过自然语言 prompt（Voice Design，语音设计）或通过参考音频与说话人同意录音（Voice Replication，语音复刻）创建自定义语音，还可以列出、获取和管理用于文本转语音（TTS）合成的自定义语音与预置语音。",
        "| Method | HTTP request |": "| 方法 | HTTP 请求 |",
        "| [Creating a voice](/api-reference/voices/create-voice) | `POST``/v1beta/voices` Creates a custom voice from a natural-language prompt (`VOICE_TYPE_PROMPTED`) or from reference and consent audio recordings (`VOICE_TYPE_REPLICATED`). |":
            "| [创建语音](/api-reference/voices/create-voice) | `POST``/v1beta/voices` 从自然语言 prompt（`VOICE_TYPE_PROMPTED`）或从参考音频与同意录音（`VOICE_TYPE_REPLICATED`）创建自定义语音。 |",
        "| [Listing voices](/api-reference/voices/list-voices) | `GET``/v1beta/voices` Lists custom stored voices owned by the caller (ordered newest first) followed by prebuilt system voices from Google's voice catalog. |":
            "| [列出语音](/api-reference/voices/list-voices) | `GET``/v1beta/voices` 列出调用方拥有的自定义存储语音（最新创建在前），随后是来自 Google 语音目录的预置系统语音。 |",
        "| [Getting a voice](/api-reference/voices/get-voice) | `GET``/v1beta/voices/{voicesId}` Gets a custom stored voice (`store = true`) by resource name. |":
            "| [获取语音](/api-reference/voices/get-voice) | `GET``/v1beta/voices/{voicesId}` 按资源名获取自定义存储语音（`store = true`）。 |",
        "| [Deleting a voice](/api-reference/voices/delete-voice) | `DELETE``/v1beta/voices/{voicesId}` Deletes a custom stored voice (`store = true`) by resource name. |":
            "| [删除语音](/api-reference/voices/delete-voice) | `DELETE``/v1beta/voices/{voicesId}` 按资源名删除自定义存储语音（`store = true`）。 |",
        "A voice resource representing either a custom voice that you create or a": "Voice 资源，表示你创建的自定义语音，或",
        "prebuilt system voice (returned when listing voices).": "预置的系统语音（在列出语音时返回）。",
    },
}

FRONT_DESC = {
    "batch-api/async-batch-embed-content":
        "异步批量生成嵌入（asyncBatchEmbedContent）接口说明：请求体、响应结构与 BatchState 枚举的中文翻译。",
    "batch-api/list-batches":
        "列出批处理任务（batches.list）接口说明：请求参数、响应字段与示例的中文翻译。",
    "credentials/delete-credential":
        "删除凭证（credentials.delete）接口说明：路径参数与示例请求的中文翻译。",
    "embeddings/embed-content":
        "生成嵌入（models.embedContent）接口说明：请求体字段、响应与 ContentEmbedding、TaskType、EmbedContentConfig 等数据模型的中文翻译。",
    "files/create-file":
        "创建文件（files.create）接口说明：请求体、File 资源模型、响应与示例的中文翻译。",
    "generate-content/generate-content":
        "生成内容（models.generateContent）接口说明：请求体、响应结构、候选结果与数据模型字段的中文翻译。",
    "interactions-api":
        "Interactions API 概览：方法索引与交互、内容、工具等资源模型字段的中文翻译。",
    "voices":
        "语音（Voices）API 概览：方法索引与 Voice 资源模型（语音类型、复刻参数、用量统计等）字段说明的中文翻译。",
    "files/delete-file":
        "删除文件（files.delete）接口说明：路径参数与 REST、Python、Go 示例的中文翻译。",
    "triggers/list-trigger-executions":
        "列出触发器执行记录（triggers.executions.list）接口说明：参数、响应字段与状态枚举的中文翻译。",
    "file-search/file-search-stores/get-file-search-store":
        "获取文件搜索存储（fileSearchStores.get）接口说明：路径参数、响应字段与示例的中文翻译。",
    "file-search/file-search-stores/list-file-search-stores":
        "列出文件搜索存储（fileSearchStores.list）接口说明：分页参数、响应字段与 FileSearchStore 资源模型的中文翻译。",
    "environments/get-environment":
        "获取环境（environments.get）接口说明：参数、示例与响应字段（来源挂载、网络配置、状态等）的中文翻译。",
    "batch-api/update-embed-content-batch":
        "更新嵌入批处理（batches.updateEmbedContentBatch）接口说明：请求体、响应结构与数据模型的中文翻译。",
}


def main() -> int:
    slug = sys.argv[1]
    assignments = json.loads((ROOT / "staging/assignments/api-6.json").read_text(encoding="utf-8"))
    entry = next(a for a in assignments if a["slug"] == slug)
    staged = ROOT / entry["staged"]
    target = ROOT / entry["target"]
    title = entry["title"]
    desc = FRONT_DESC[slug]
    prose = {**PROSE_GLOBAL, **EXTRA_PROSE, **PROSE.get(slug, {})}

    src = staged.read_text(encoding="utf-8")
    m = re.match(r"^---\n.*?\n---\n", src, re.S)
    body = src[m.end():] if m else src

    out = ["---", f"title: {title}", f"description: {desc}", "updated: 2026-12-11", "---", ""]
    missing = []
    residue = []
    in_code = False
    for line in body.splitlines():
        if re.match(r"^\s*```", line):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue
        s = line.strip()
        if s in prose:
            out.append(prose[s])
            continue
        if s.startswith("|") and s.endswith(" |") and not re.match(r"^\|[\s:|-]+\|$", s):
            row = s[2:-2]
            prefix, sep, d = row.rpartition(" | ")
            if sep and (d in D):
                out.append("| " + prefix + " | " + D[d] + " |")
                continue
            if re.match(r"^\|?\s*字段", s) or set(s) <= set("|-: "):
                out.append(line)
                continue
            if not sep:
                out.append(line)
                continue
            missing.append(d)
            out.append(line)
            continue
        out.append(line)
        words = re.findall(r"[A-Za-z][A-Za-z'-]+", s)
        if len(words) >= 8 and not re.search(r"[\u4e00-\u9fff]", s):
            residue.append(s[:100])

    if missing:
        print(f"MISSING {len(set(missing))} unique descriptions:")
        for x in sorted(set(missing)):
            print("  -", x)
        return 1

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"WROTE {target}")
    if residue:
        print("RESIDUE lines:")
        for r in residue:
            print("  >", r)
    else:
        print("no residue")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
