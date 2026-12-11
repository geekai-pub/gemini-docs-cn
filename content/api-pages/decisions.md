---
title: 决策概览
description: 决策 API 在单个请求中针对共享输入评估一批结构化决策问题，并返回带置信度的校准答案。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段。端点位于 `/v1beta/` 下。
:::

`Decisions API` 在单个请求中针对共享输入评估一批结构化决策问题。每个问题属于三种类型之一：二值（true / false）的 `noul` 问题、在互斥选项之间单选（`choice`）的问题，或基于离散等级评分标准的定量（`score`）问题。响应中包含每个问题的校准答案，以请求中的问题 ID 为键，并包含置信度分数；对于 `choice` 和 `score` 问题，还包含每个选项或等级的概率。

## 方法

| 方法 | HTTP 请求 |
| --- | --- |
| [创建决策](/api-reference/decisions/create-decision) | `POST``/v1beta/decisions` 针对共享输入评估一批结构化决策问题。 |

## 数据模型

### CreateDecisionResponse

评估一批决策问题后的响应。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `answers` | `object` | 否 | 仅输出。以 `questions` 中的问题标识符为键的决策答案。 |
| `usage` | `Usage` | 否 | 仅输出。此决策评估请求的 token 用量统计。 |
| `usage.total_input_tokens` | `integer` | 否 | 提示（上下文）中的 token 数量。 |
| `usage.initial_input_tokens` | `integer` | 否 | 此交互第一轮中使用的输入 token 数量。 |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值：`text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_cached_tokens` | `integer` | 否 | 提示中缓存部分（缓存内容）的 token 数量。 |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值：`text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_output_tokens` | `integer` | 否 | 所有生成响应中的 token 总数。 |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值：`text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_tool_use_tokens` | `integer` | 否 | 工具使用提示中存在的 token 数量。 |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值：`text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考 token 数量。 |
| `usage.total_tokens` | `integer` | 否 | 交互请求的 token 总数（提示 + 响应 + 其他内部 token）。 |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | 接地工具计数。 |
| `usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的接地工具类型。可选值：`google_search`：使用 Google 网页搜索和图像搜索进行接地，以及企业版 Web Grounding。`google_maps`：使用 Google 地图进行接地。 |
| `usage.grounding_tool_count.count` | `integer` | 否 | 接地工具调用的次数。 |
| `prompt_feedback` | [`PromptFeedback`](/api-reference/decisions#Resource:PromptFeedback) | 否 | 仅输出。输入内容过滤器返回的反馈。若设置了 `prompt_feedback.block_reason`，则提示（`input` 和问题文本）被输入政策拦截，未评估任何决策，`answers` 为空。 |

### Question

单个决策问题。

**多态类型：**

****[ChoiceQuestion](/api-reference/decisions#Resource:ChoiceQuestion)****

针对互斥选项的单选分类决策问题，
即从一组互斥选项中择一。

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `criteria` | `object` | 是 | 可供选择的互斥选项（2 到 255 个选项），将选项 ID 映射到可选的描述或评分标准。选项 ID 必须非空，不得包含控制字符或首尾空白。 |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | 可读的决策准则、评分标准或评判规则，将针对共享的 `input` 进行评估。至少需要一个内容块。**可能的类型：** |
| `instructions.text` | `string` | 是 | 文本内容。 |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `instructions.annotations.file_name` | `string` | 否 | 文件的名称。 |
| `instructions.annotations.source` | `string` | 否 | 归属于文本某一部分的来源。 |
| `instructions.annotations.custom_metadata` | `object` | 否 | 用户提供的关于检索上下文的元数据。 |
| `instructions.annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `instructions.annotations.media_id` | `string` | 否 | 图像引用时的媒体 ID（如适用）。 |
| `instructions.annotations.start_index` | `integer` | 否 | 响应中归属于该来源的片段起始位置。索引表示片段的起点，以字节为单位。 |
| `instructions.annotations.end_index` | `integer` | 否 | 归属片段的结束位置（不含）。 |
| `instructions.annotations.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `instructions.annotations.name` | `string` | 否 | 地点的名称。 |
| `instructions.annotations.url` | `string` | 否 | 地点的 URI 引用。；URL。 |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google 地图中特定地点特色的回答的评论摘要片段。 |
| `instructions.annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `instructions.annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | 评论摘要片段的 ID。 |
| `instructions.annotations.speaker` | `string` | 否 | 与此轮关联的说话人。；可选。该词的说话人标签（例如 "spk_1"、"spk_2"）。当 TranscriptionConfig 中设置了 diarization_mode 时存在。 |
| `instructions.annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `instructions.annotations.title` | `string` | 否 | URL 的标题。 |
| `instructions.annotations.text` | `string` | 否 | 转写出的词。 |
| `instructions.annotations.start_offset` | `string` | 否 | 该词相对于音频起始位置的时间起始偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `instructions.annotations.end_offset` | `string` | 否 | 该词相对于音频起始位置的时间结束偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `type` | `object` | 是 | 值：`choice` |

****[NoulQuestion](/api-reference/decisions#Resource:NoulQuestion)****

二值（true / false）决策问题。

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | 可读的决策准则、评分标准或评判规则，将针对共享的 `input` 进行评估。至少需要一个内容块。**可能的类型：** |
| `instructions.text` | `string` | 是 | 文本内容。 |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `instructions.annotations.file_name` | `string` | 否 | 文件的名称。 |
| `instructions.annotations.source` | `string` | 否 | 归属于文本某一部分的来源。 |
| `instructions.annotations.custom_metadata` | `object` | 否 | 用户提供的关于检索上下文的元数据。 |
| `instructions.annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `instructions.annotations.media_id` | `string` | 否 | 图像引用时的媒体 ID（如适用）。 |
| `instructions.annotations.start_index` | `integer` | 否 | 响应中归属于该来源的片段起始位置。索引表示片段的起点，以字节为单位。 |
| `instructions.annotations.end_index` | `integer` | 否 | 归属片段的结束位置（不含）。 |
| `instructions.annotations.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `instructions.annotations.name` | `string` | 否 | 地点的名称。 |
| `instructions.annotations.url` | `string` | 否 | 地点的 URI 引用。；URL。 |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google 地图中特定地点特色的回答的评论摘要片段。 |
| `instructions.annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `instructions.annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | 评论摘要片段的 ID。 |
| `instructions.annotations.speaker` | `string` | 否 | 与此轮关联的说话人。；可选。该词的说话人标签（例如 "spk_1"、"spk_2"）。当 TranscriptionConfig 中设置了 diarization_mode 时存在。 |
| `instructions.annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `instructions.annotations.title` | `string` | 否 | URL 的标题。 |
| `instructions.annotations.text` | `string` | 否 | 转写出的词。 |
| `instructions.annotations.start_offset` | `string` | 否 | 该词相对于音频起始位置的时间起始偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `instructions.annotations.end_offset` | `string` | 否 | 该词相对于音频起始位置的时间结束偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `type` | `object` | 是 | 值：`noul` |
| `criteria` | `Criteria` | 否 | 可选。针对 `true` 和 `false` 结果的可选评判标准。 |
| `criteria.true_description` | `string` | 否 | 可选。针对 `true` 结果的可选评判标准或描述。 |
| `criteria.false_description` | `string` | 否 | 可选。针对 `false` 结果的可选评判标准或描述。 |

****[ScoreQuestion](/api-reference/decisions#Resource:ScoreQuestion)****

基于离散数值等级的定量评分标准问题。

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `criteria` | `string array` | 是 | 评分标准中的离散分值等级（2 到 255 个非空等级），其中从 0 开始的索引 `i` 对应数值等级 `i` 和评分标准描述 `criteria[i]`。 |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | 可读的决策准则、评分标准或评判规则，将针对共享的 `input` 进行评估。至少需要一个内容块。**可能的类型：** |
| `instructions.text` | `string` | 是 | 文本内容。 |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `instructions.annotations.file_name` | `string` | 否 | 文件的名称。 |
| `instructions.annotations.source` | `string` | 否 | 归属于文本某一部分的来源。 |
| `instructions.annotations.custom_metadata` | `object` | 否 | 用户提供的关于检索上下文的元数据。 |
| `instructions.annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `instructions.annotations.media_id` | `string` | 否 | 图像引用时的媒体 ID（如适用）。 |
| `instructions.annotations.start_index` | `integer` | 否 | 响应中归属于该来源的片段起始位置。索引表示片段的起点，以字节为单位。 |
| `instructions.annotations.end_index` | `integer` | 否 | 归属片段的结束位置（不含）。 |
| `instructions.annotations.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `instructions.annotations.name` | `string` | 否 | 地点的名称。 |
| `instructions.annotations.url` | `string` | 否 | 地点的 URI 引用。；URL。 |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google 地图中特定地点特色的回答的评论摘要片段。 |
| `instructions.annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `instructions.annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | 评论摘要片段的 ID。 |
| `instructions.annotations.speaker` | `string` | 否 | 与此轮关联的说话人。；可选。该词的说话人标签（例如 "spk_1"、"spk_2"）。当 TranscriptionConfig 中设置了 diarization_mode 时存在。 |
| `instructions.annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `instructions.annotations.title` | `string` | 否 | URL 的标题。 |
| `instructions.annotations.text` | `string` | 否 | 转写出的词。 |
| `instructions.annotations.start_offset` | `string` | 否 | 该词相对于音频起始位置的时间起始偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `instructions.annotations.end_offset` | `string` | 否 | 该词相对于音频起始位置的时间结束偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `type` | `object` | 是 | 值：`score` |

### NoulQuestion

二值（true / false）决策问题。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | 可读的决策准则、评分标准或评判规则，将针对共享的 `input` 进行评估。至少需要一个内容块。**可能的类型：** |
| `instructions.text` | `string` | 是 | 文本内容。 |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `instructions.annotations.file_name` | `string` | 否 | 文件的名称。 |
| `instructions.annotations.source` | `string` | 否 | 归属于文本某一部分的来源。 |
| `instructions.annotations.custom_metadata` | `object` | 否 | 用户提供的关于检索上下文的元数据。 |
| `instructions.annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `instructions.annotations.media_id` | `string` | 否 | 图像引用时的媒体 ID（如适用）。 |
| `instructions.annotations.start_index` | `integer` | 否 | 响应中归属于该来源的片段起始位置。索引表示片段的起点，以字节为单位。 |
| `instructions.annotations.end_index` | `integer` | 否 | 归属片段的结束位置（不含）。 |
| `instructions.annotations.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `instructions.annotations.name` | `string` | 否 | 地点的名称。 |
| `instructions.annotations.url` | `string` | 否 | 地点的 URI 引用。；URL。 |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google 地图中特定地点特色的回答的评论摘要片段。 |
| `instructions.annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `instructions.annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | 评论摘要片段的 ID。 |
| `instructions.annotations.speaker` | `string` | 否 | 与此轮关联的说话人。；可选。该词的说话人标签（例如 "spk_1"、"spk_2"）。当 TranscriptionConfig 中设置了 diarization_mode 时存在。 |
| `instructions.annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `instructions.annotations.title` | `string` | 否 | URL 的标题。 |
| `instructions.annotations.text` | `string` | 否 | 转写出的词。 |
| `instructions.annotations.start_offset` | `string` | 否 | 该词相对于音频起始位置的时间起始偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `instructions.annotations.end_offset` | `string` | 否 | 该词相对于音频起始位置的时间结束偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `type` | `object` | 是 | 值：`noul` |
| `criteria` | `Criteria` | 否 | 可选。针对 `true` 和 `false` 结果的可选评判标准。 |
| `criteria.true_description` | `string` | 否 | 可选。针对 `true` 结果的可选评判标准或描述。 |
| `criteria.false_description` | `string` | 否 | 可选。针对 `false` 结果的可选评判标准或描述。 |

### ChoiceQuestion

针对互斥选项的单选分类决策问题，
即从一组互斥选项中择一。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `criteria` | `object` | 是 | 可供选择的互斥选项（2 到 255 个选项），将选项 ID 映射到可选的描述或评分标准。选项 ID 必须非空，不得包含控制字符或首尾空白。 |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | 可读的决策准则、评分标准或评判规则，将针对共享的 `input` 进行评估。至少需要一个内容块。**可能的类型：** |
| `instructions.text` | `string` | 是 | 文本内容。 |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `instructions.annotations.file_name` | `string` | 否 | 文件的名称。 |
| `instructions.annotations.source` | `string` | 否 | 归属于文本某一部分的来源。 |
| `instructions.annotations.custom_metadata` | `object` | 否 | 用户提供的关于检索上下文的元数据。 |
| `instructions.annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `instructions.annotations.media_id` | `string` | 否 | 图像引用时的媒体 ID（如适用）。 |
| `instructions.annotations.start_index` | `integer` | 否 | 响应中归属于该来源的片段起始位置。索引表示片段的起点，以字节为单位。 |
| `instructions.annotations.end_index` | `integer` | 否 | 归属片段的结束位置（不含）。 |
| `instructions.annotations.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `instructions.annotations.name` | `string` | 否 | 地点的名称。 |
| `instructions.annotations.url` | `string` | 否 | 地点的 URI 引用。；URL。 |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google 地图中特定地点特色的回答的评论摘要片段。 |
| `instructions.annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `instructions.annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | 评论摘要片段的 ID。 |
| `instructions.annotations.speaker` | `string` | 否 | 与此轮关联的说话人。；可选。该词的说话人标签（例如 "spk_1"、"spk_2"）。当 TranscriptionConfig 中设置了 diarization_mode 时存在。 |
| `instructions.annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `instructions.annotations.title` | `string` | 否 | URL 的标题。 |
| `instructions.annotations.text` | `string` | 否 | 转写出的词。 |
| `instructions.annotations.start_offset` | `string` | 否 | 该词相对于音频起始位置的时间起始偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `instructions.annotations.end_offset` | `string` | 否 | 该词相对于音频起始位置的时间结束偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `type` | `object` | 是 | 值：`choice` |

### ScoreQuestion

基于离散数值等级的定量评分标准问题。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `criteria` | `string array` | 是 | 评分标准中的离散分值等级（2 到 255 个非空等级），其中从 0 开始的索引 `i` 对应数值等级 `i` 和评分标准描述 `criteria[i]`。 |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | 可读的决策准则、评分标准或评判规则，将针对共享的 `input` 进行评估。至少需要一个内容块。**可能的类型：** |
| `instructions.text` | `string` | 是 | 文本内容。 |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `instructions.annotations.file_name` | `string` | 否 | 文件的名称。 |
| `instructions.annotations.source` | `string` | 否 | 归属于文本某一部分的来源。 |
| `instructions.annotations.custom_metadata` | `object` | 否 | 用户提供的关于检索上下文的元数据。 |
| `instructions.annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `instructions.annotations.media_id` | `string` | 否 | 图像引用时的媒体 ID（如适用）。 |
| `instructions.annotations.start_index` | `integer` | 否 | 响应中归属于该来源的片段起始位置。索引表示片段的起点，以字节为单位。 |
| `instructions.annotations.end_index` | `integer` | 否 | 归属片段的结束位置（不含）。 |
| `instructions.annotations.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `instructions.annotations.name` | `string` | 否 | 地点的名称。 |
| `instructions.annotations.url` | `string` | 否 | 地点的 URI 引用。；URL。 |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google 地图中特定地点特色的回答的评论摘要片段。 |
| `instructions.annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `instructions.annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | 评论摘要片段的 ID。 |
| `instructions.annotations.speaker` | `string` | 否 | 与此轮关联的说话人。；可选。该词的说话人标签（例如 "spk_1"、"spk_2"）。当 TranscriptionConfig 中设置了 diarization_mode 时存在。 |
| `instructions.annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `instructions.annotations.title` | `string` | 否 | URL 的标题。 |
| `instructions.annotations.text` | `string` | 否 | 转写出的词。 |
| `instructions.annotations.start_offset` | `string` | 否 | 该词相对于音频起始位置的时间起始偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `instructions.annotations.end_offset` | `string` | 否 | 该词相对于音频起始位置的时间结束偏移量。当 timestamp_granularities 包含 "word" 时存在。 |
| `type` | `object` | 是 | 值：`score` |

### Answer

单个问题的决策答案。

**多态类型：**

****[ChoiceAnswer](/api-reference/decisions#Resource:ChoiceAnswer)****

针对 [`ChoiceQuestion`](/api-reference/decisions#Resource:ChoiceQuestion) 的校准结果。

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `choice` | `string` | 是 | 仅输出。概率最高的选项 ID。 |
| `probabilities` | `object` | 是 | 仅输出。每个选项 ID 的闭世界归一化概率，取值在 `[0, 1]` 之间。 |
| `confidence` | `number` | 是 | 仅输出。闭世界置信度分数，取值在 `[0, 1]` 之间，等于获胜结果经过校准的概率：- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer)：`max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer)：`p_max`（`choice` 的概率） - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer)：`p_max`（`probabilities` 中的最高概率）。 |
| `type` | `object` | 是 | 值：`choice` |

****[NoulAnswer](/api-reference/decisions#Resource:NoulAnswer)****

针对 [`NoulQuestion`](/api-reference/decisions#Resource:NoulQuestion) 的校准结果。

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `noul` | `number` | 是 | 仅输出。经过校准的概率 `P(true)`，取值在 `[0.01, 0.99]` 之间。 |
| `confidence` | `number` | 是 | 仅输出。闭世界置信度分数，取值在 `[0, 1]` 之间，等于获胜结果经过校准的概率：- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer)：`max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer)：`p_max`（`choice` 的概率） - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer)：`p_max`（`probabilities` 中的最高概率）。 |
| `type` | `object` | 是 | 值：`noul` |

****[ScoreAnswer](/api-reference/decisions#Resource:ScoreAnswer)****

针对 [`ScoreQuestion`](/api-reference/decisions#Resource:ScoreQuestion) 的校准结果。

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `score` | `number` | 是 | 仅输出。按概率加权的期望分数（`sum_k k * probability_k`）。 |
| `probabilities` | `object` | 是 | 仅输出。每个从 0 开始的等级索引的闭世界归一化概率，取值在 `[0, 1]` 之间。 |
| `legend` | `object` | 是 | 仅输出。每个非空的从 0 开始的等级索引对应的评分标准描述。 |
| `confidence` | `number` | 是 | 仅输出。闭世界置信度分数，取值在 `[0, 1]` 之间，等于获胜结果经过校准的概率：- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer)：`max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer)：`p_max`（`choice` 的概率） - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer)：`p_max`（`probabilities` 中的最高概率）。 |
| `type` | `object` | 是 | 值：`score` |

### NoulAnswer

针对 [`NoulQuestion`](/api-reference/decisions#Resource:NoulQuestion) 的校准结果。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `noul` | `number` | 是 | 仅输出。经过校准的概率 `P(true)`，取值在 `[0.01, 0.99]` 之间。 |
| `confidence` | `number` | 是 | 仅输出。闭世界置信度分数，取值在 `[0, 1]` 之间，等于获胜结果经过校准的概率：- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer)：`max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer)：`p_max`（`choice` 的概率） - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer)：`p_max`（`probabilities` 中的最高概率）。 |
| `type` | `object` | 是 | 值：`noul` |

### ChoiceAnswer

针对 [`ChoiceQuestion`](/api-reference/decisions#Resource:ChoiceQuestion) 的校准结果。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `choice` | `string` | 是 | 仅输出。概率最高的选项 ID。 |
| `probabilities` | `object` | 是 | 仅输出。每个选项 ID 的闭世界归一化概率，取值在 `[0, 1]` 之间。 |
| `confidence` | `number` | 是 | 仅输出。闭世界置信度分数，取值在 `[0, 1]` 之间，等于获胜结果经过校准的概率：- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer)：`max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer)：`p_max`（`choice` 的概率） - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer)：`p_max`（`probabilities` 中的最高概率）。 |
| `type` | `object` | 是 | 值：`choice` |

### ScoreAnswer

针对 [`ScoreQuestion`](/api-reference/decisions#Resource:ScoreQuestion) 的校准结果。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `score` | `number` | 是 | 仅输出。按概率加权的期望分数（`sum_k k * probability_k`）。 |
| `probabilities` | `object` | 是 | 仅输出。每个从 0 开始的等级索引的闭世界归一化概率，取值在 `[0, 1]` 之间。 |
| `legend` | `object` | 是 | 仅输出。每个非空的从 0 开始的等级索引对应的评分标准描述。 |
| `confidence` | `number` | 是 | 仅输出。闭世界置信度分数，取值在 `[0, 1]` 之间，等于获胜结果经过校准的概率：- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer)：`max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer)：`p_max`（`choice` 的概率） - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer)：`p_max`（`probabilities` 中的最高概率）。 |
| `type` | `object` | 是 | 值：`score` |

### PromptFeedback

输入内容过滤器返回的反馈。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `block_reason` | `string enum` | 否 | 可选。若设置，则输入已被拦截，不返回任何答案。可选值：`safety`：提示因安全原因被拦截。`other`：提示因未知原因被拦截。`blocklist`：提示因术语黑名单中的词项被拦截。`prohibited_content`：提示因违禁内容被拦截。`image_safety`：提示因不安全的图像内容被拦截。 |
| `block_reason_message` | `string` | 否 | 可选。详细说明拦截原因的可选消息。 |
