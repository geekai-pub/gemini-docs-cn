## 数据模型


### Content


响应的内容。

**多态类型：**


****[AudioContent](/api-reference/interactions-api/get-interaction-by-id#Resource:AudioContent)****

一个音频内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`audio` |
| `data` | `string` | 否 | 音频内容。 |
| `uri` | `string` | 否 | 该音频的 URI。 |
| `channels` | `integer` | 否 | 音频声道数。 |
| `sample_rate` | `integer` | 否 | 音频的采样率。 |
| `processing` | `AudioMediaProcessing` or `string enum` | 否 | 模型如何为该音频做理解处理。**可能的类型：** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | 可选。片段开始时间，相对于音频流的起点。以十进制秒数加 's' 后缀表示，例如 "10.5s"。必须为非负数。 |
| `processing.end_offset` | `string` | 否 | 可选。片段结束时间，相对于音频流的起点。以十进制秒数加 's' 后缀表示，例如 "30s"。必须为正数，且若设置了 `start_offset`，还必须大于 `start_offset`。 |
| `mime_type` | `string enum` | 否 | 音频的 mime 类型。可选值： `audio/wav`：WAV 音频格式 `audio/mp3`：MP3 音频格式 `audio/aiff`：AIFF 音频格式 `audio/aac`：AAC 音频格式 `audio/ogg`：OGG 音频格式 `audio/flac`：FLAC 音频格式 `audio/mpeg`：MPEG 音频格式 `audio/m4a`：M4A 音频格式 `audio/l16`：L16 音频格式 `audio/opus`：OPUS 音频格式 `audio/alaw`：ALAW 音频格式 `audio/mulaw`：MULAW 音频格式 `audio/webm`：WEBM 音频格式 |


**示例**

**音频**

```json
{
  "type": "audio",
  "data": "BASE64_ENCODED_AUDIO",
  "mime_type": "audio/wav"
}
```


****[DocumentContent](/api-reference/interactions-api/get-interaction-by-id#Resource:DocumentContent)****

一个文档内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`document` |
| `data` | `string` | 否 | 文档内容。 |
| `uri` | `string` | 否 | 该文档的 URI。 |
| `resolution` | `MediaResolution` | 否 | 媒体分辨率。当 content_layers 中选择 PAGE_IMAGE 时适用。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `processing` | `DocumentMediaProcessing` or `string enum` | 否 | 模型如何为该文档做理解处理。**可能的类型：** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.page_options` | `PageProcessingOptions` | 否 | 分页文档的处理选项。仅对分页文档 MIME 类型（例如 PDF、Office 文档和演示文稿）有效。 |
| `processing.page_options.start_page` | `integer` | 否 | 可选。以 1 为起始的起始页，包含端点。 |
| `processing.page_options.end_page` | `integer` | 否 | 可选。以 1 为起始的结束页，包含端点。若设置了 `start_page`，则必须 >= `start_page`。 |
| `processing.page_options.content_layers` | `string enum array` | 否 | 可选。要从分页文档中抽取的内容层。可选值： `page_image`：页面的渲染图像。 `page_text`：页面的文本。 |
| `processing.spreadsheet_options` | `SpreadsheetProcessingOptions` | 否 | 电子表格的处理选项。仅对电子表格 MIME 类型（.xlsx、.xls、.ods）有效。 |
| `processing.spreadsheet_options.visible_cells` | `string` | 否 | 可选。要抽取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表中全部已占用区域。 |
| `processing.spreadsheet_options.sheet_index` | `integer` | 否 | 可选。要抽取的工作表索引，以 1 为起始，按工作簿中的顺序排列。若未设置，则抽取所有工作表。 |
| `processing.spreadsheet_options.content_layers` | `string enum array` | 否 | 可选。要从电子表格中抽取的内容层。可选值： `visual`：工作表的渲染图像。 `data`：单元格取值、合并区域与格式。 `formulas`：公式表达式及其计算结果。 |
| `mime_type` | `string enum` | 否 | 文档的 mime 类型。可选值： `application/pdf`：PDF 文档格式 `text/csv`：CSV 文档格式 `application/vnd.openxmlformats-officedocument.presentationml.presentation`：PPTX 演示文稿格式 `application/vnd.ms-powerpoint`：PPT 演示文稿格式 `application/vnd.oasis.opendocument.presentation`：ODP 演示文稿格式 `application/vnd.openxmlformats-officedocument.wordprocessingml.document`：DOCX 文档格式 `application/msword`：DOC 文档格式 `application/vnd.openxmlformats-officedocument.wordprocessingml.template`：DOTX 文档模板格式 `application/vnd.oasis.opendocument.text`：ODT 文档格式 `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`：XLSX 电子表格格式 `application/vnd.ms-excel`：XLS 电子表格格式 `application/vnd.oasis.opendocument.spreadsheet`：ODS 电子表格格式 |


**示例**

**文档**

```json
{
  "type": "document",
  "data": "BASE64_ENCODED_DOCUMENT",
  "mime_type": "application/pdf"
}
```


****[ImageContent](/api-reference/interactions-api/get-interaction-by-id#Resource:ImageContent)****

一个图像内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`image` |
| `data` | `string` | 否 | 图像内容。 |
| `uri` | `string` | 否 | 该图像的 URI。 |
| `resolution` | `MediaResolution` | 否 | 媒体分辨率。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `annotations` | `ImageAnnotation array` | 否 | 该图像的元数据与标注。**可能的类型：** |
| `annotations.type` | `object` | 是 | 值：`image_metadata`；值：`url_citation` |
| `annotations.reference_type` | `string enum` | 否 | 模型如何使用该图像。可选值： `base_image`：要编辑的图像，掩码会应用在它上面。每轮最多一个。若未标记任何图像，模型会自行选择要编辑的图像。 `mask`：覆盖在基础图像上的掩码。白色像素标记要编辑的区域。每次掩码编辑恰好一个，且尺寸必须与基础图像一致。 |
| `annotations.url` | `string` | 否 | URL。 |
| `annotations.title` | `string` | 否 | 该 URL 的标题。 |
| `annotations.image_url` | `string` | 否 | 用于 grounding 的来源中该图像的 URL。 |
| `mime_type` | `string enum` | 否 | 图像的 mime 类型。可选值： `image/png`：PNG 图像格式 `image/jpeg`：JPEG 图像格式 `image/webp`：WebP 图像格式 `image/heic`：HEIC 图像格式 `image/heif`：HEIF 图像格式 `image/gif`：GIF 图像格式 `image/bmp`：BMP 图像格式 `image/tiff`：TIFF 图像格式 |


**示例**

**图像**

```json
{
  "type": "image",
  "data": "BASE64_ENCODED_IMAGE",
  "mime_type": "image/png"
}
```


****[TextContent](/api-reference/interactions-api/get-interaction-by-id#Resource:TextContent)****

一个文本内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `text` | `string` | 是 | 文本内容。 |
| `type` | `object` | 是 | 值：`text` |
| `annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `annotations.document_uri` | `string` | 否 | 该文件的 URI。 |
| `annotations.file_name` | `string` | 否 | 文件名。 |
| `annotations.source` | `string` | 否 | 被归属为文本某一部分来源的源。 |
| `annotations.custom_metadata` | `object` | 否 | 用户提供的关于所检索上下文的元数据。 |
| `annotations.page_number` | `integer` | 否 | 被引用文档的页码（如适用）。 |
| `annotations.media_id` | `string` | 否 | 图像引用情况下的媒体 ID（如适用）。 |
| `annotations.start_index` | `integer` | 否 | 响应中归因于该来源的片段的起始位置。索引以字节为单位，表示该片段的起点。 |
| `annotations.end_index` | `integer` | 否 | 所归属片段的结束位置，不包含该位置。 |
| `annotations.place_id` | `string` | 否 | 该地点的 ID，格式为 `places/{place_id}`。 |
| `annotations.name` | `string` | 否 | 该地点的标题。 |
| `annotations.url` | `string` | 否 | 该地点的 URI 引用。；URL。 |
| `annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google Maps 中某地点各项特征回答的评论片段。 |
| `annotations.review_snippets.title` | `string` | 否 | 该评论的标题。 |
| `annotations.review_snippets.url` | `string` | 否 | 指向 Google Maps 上该用户评论的链接。 |
| `annotations.review_snippets.review_id` | `string` | 否 | 该评论片段的 ID。 |
| `annotations.speaker` | `string` | 否 | 要与此轮关联的说话人。；可选。该词的说话人标签（例如 "spk_1"、"spk_2"）。当 TranscriptionConfig 中设置了 diarization_mode 时存在。 |
| `annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `annotations.title` | `string` | 否 | 该 URL 的标题。 |
| `annotations.image_url` | `string` | 否 | 用于 grounding 的来源中该图像的 URL。 |
| `annotations.text` | `string` | 否 | 转写出的词。 |
| `annotations.start_offset` | `string` | 否 | 该词相对于音频起点的起始时间偏移。当 timestamp_granularities 包含 "word" 时存在。 |
| `annotations.end_offset` | `string` | 否 | 该词相对于音频起点的结束时间偏移。当 timestamp_granularities 包含 "word" 时存在。 |
| `annotations.language_code` | `string` | 否 | 可选。表示该词或片段所检测到的语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `verbatim` 转写模式下会自动填充。 |


**示例**

**文本**

```json
{
  "type": "text",
  "text": "Hello, how are you?"
}
```


****[VideoContent](/api-reference/interactions-api/get-interaction-by-id#Resource:VideoContent)****

一个视频内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`video` |
| `data` | `string` | 否 | 视频内容。 |
| `uri` | `string` | 否 | 该视频的 URI。 |
| `resolution` | `MediaResolution` | 否 | 媒体分辨率。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `processing` | `MediaProcessing` or `string enum` | 否 | 模型如何为该视频做理解处理。**可能的类型：** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | 可选。片段开始时间。以十进制秒数加 's' 后缀表示，例如 "10.5s"。必须为非负数。 |
| `processing.end_offset` | `string` | 否 | 可选。片段结束时间。以十进制秒数加 's' 后缀表示，例如 "30s"。必须为非负数，且若设置了 `start_offset`，还必须大于 `start_offset`。 |
| `processing.fps` | `number` | 否 | 可选。视频帧率采样密度。 |
| `processing.content_layers` | `string enum array` | 否 | 可选。要从视频中抽取的内容层。可选值： `frames`：视频的帧。 `audio`：视频的音频。 `transcript`：音轨的转写文本。 |
| `name` | `string` | 否 | 该内容块的用户自定义名称。模型可在最终响应中引用它。 |
| `mime_type` | `string enum` | 否 | 视频的 mime 类型。可选值： `video/mp4`：MP4 视频格式 `video/mpeg`：MPEG 视频格式 `video/mpg`：MPG 视频格式 `video/mov`：MOV 视频格式 `video/avi`：AVI 视频格式 `video/x-flv`：FLV 视频格式 `video/webm`：WebM 视频格式 `video/wmv`：WMV 视频格式 `video/3gpp`：3GPP 视频格式 |


**示例**

**视频**

```json
{
  "type": "video",
  "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
}
```
