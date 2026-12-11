---
title: 生成内容
description: Gemini API 内容生成接口总览：方法索引，以及 GenerateContentResponse、Candidate、Content、Tool 等数据模型的字段说明。
updated: 2026-12-11
---

Gemini API 支持生成图像、音频、代码、工具调用等多种内容，也支持更多能力。关于这些功能各自的细节，请继续阅读下文，并参考以任务为导向的示例代码，或阅读完整的指南。

*  [文本生成](/docs/text-generation)
*  [视觉](/docs/image-understanding)
*  [音频](/docs/audio)
*  [嵌入](/docs/embeddings)
*  [长上下文](/docs/long-context)
*  [代码执行](/docs/code-execution)
*  [JSON 模式](/docs/structured-output)
*  [函数调用](/docs/function-calling)
*  [系统指令](/docs/text-generation#system-instructions)

## 方法


| 方法 | HTTP 请求 |
| --- | --- |
| [生成内容](/api-reference/generate-content/generate-content) | `POST``/v1beta/models/{model}:generateContent` 根据输入的 [`GenerateContentRequest`](/api-reference/generate-content/generate-content#request-body) 生成模型响应。 |
| [流式生成内容](/api-reference/generate-content/stream-generate-content) | `POST``/v1beta/models/{model}:streamGenerateContent` 根据输入的 [`GenerateContentRequest`](/api-reference/generate-content/stream-generate-content#request-body) 从模型生成[流式响应](/docs/text-generation#streaming-responses)。 |
| [创建临时认证令牌](/api-reference/generate-content/create-token) | `POST``/v1beta/auth_tokens` 创建一个令牌，可用于约束 BidiGenerateContent 会话的行为。 |


## 数据模型


### GenerateContentResponse


支持多个候选响应的模型响应。

安全评分与内容过滤会针对 prompt 在 `GenerateContentResponse.prompt_feedback` 中报告，并针对每个候选在 `finish_reason` 与 `safety_ratings` 中报告。该 API：

-  会返回全部请求的候选，或一个都不返回

-  仅当 prompt 本身存在问题时才会完全不返回候选（请检查 `prompt_feedback`）

-  在 `finish_reason` 与 `safety_ratings` 中报告每个候选的反馈。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `candidates` | [`Candidate`](/api-reference/generate-content#Resource:Candidate) `array` | 否 | 模型返回的候选响应。 |
| `promptFeedback` | `PromptFeedback` | 否 | 返回与内容过滤器相关的 prompt 反馈。 |
| `promptFeedback.blockReason` | `string enum` | 否 | 可选。若设置，表示 prompt 已被拦截，不会返回任何候选，请改写 prompt。可选值： `BLOCK_REASON_UNSPECIFIED`：默认值，该值未被使用。 `SAFETY`：prompt 因安全原因被拦截，请检查 `safety_ratings` 以了解是哪个安全类别导致拦截。 `OTHER`：prompt 因未知原因被拦截。 `BLOCKLIST`：prompt 因包含术语黑名单中的词语被拦截。 `PROHIBITED_CONTENT`：prompt 因包含被禁止的内容被拦截。 `IMAGE_SAFETY`：候选因不安全的图像生成内容被拦截。 |
| `promptFeedback.safetyRatings` | [`SafetyRating`](/api-reference/generate-content#Resource:SafetyRating) `array` | 否 | prompt 的安全评分。每个类别最多只有一个评分。 |
| `usageMetadata` | `UsageMetadata` | 否 | 仅用于输出。生成请求的 token 用量元数据。 |
| `usageMetadata.promptTokenCount` | `integer` | 否 | prompt 中的 token 数。当设置了 `cached_content` 时，这里仍是有效的 prompt 总大小，即包含缓存内容中的 token 数。 |
| `usageMetadata.cachedContentTokenCount` | `integer` | 否 | prompt 中被缓存部分（缓存内容）的 token 数 |
| `usageMetadata.candidatesTokenCount` | `integer` | 否 | 所有已生成响应候选的 token 总数。 |
| `usageMetadata.toolUsePromptTokenCount` | `integer` | 否 | 仅用于输出。工具调用 prompt 中出现的 token 数。 |
| `usageMetadata.thoughtsTokenCount` | `integer` | 否 | 仅用于输出。思考型模型的 thoughts token 数。 |
| `usageMetadata.totalTokenCount` | `integer` | 否 | 该生成请求的 token 总数（prompt + 工具调用 prompt + thoughts + 响应候选）。 |
| `usageMetadata.promptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅用于输出。请求输入中被处理的模态列表。 |
| `usageMetadata.cacheTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅用于输出。请求输入中缓存内容所涉及的模态列表。 |
| `usageMetadata.candidatesTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅用于输出。响应中返回的模态列表。 |
| `usageMetadata.toolUsePromptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | 仅用于输出。工具调用请求输入中被处理的模态列表。 |
| `usageMetadata.serviceTier` | [`ServiceTier`](/api-reference/generate-content#Resource:ServiceTier) | 否 | 仅用于输出。请求的服务层级。可选值： `unspecified`：默认服务层级，即标准层级。 `standard`：标准服务层级。 `flex`：Flex 服务层级。 `priority`：优先级服务层级。 |
| `modelVersion` | `string` | 否 | 仅用于输出。用于生成该响应的模型版本。 |
| `responseId` | `string` | 否 | 仅用于输出。response_id 用于标识每个响应。 |
| `modelStatus` | `ModelStatus` | 否 | 仅用于输出。该模型的当前模型状态。 |
| `modelStatus.modelStage` | `ModelStage` | 否 | 底层模型所处的阶段。可选值： `MODEL_STAGE_UNSPECIFIED`：未指定模型阶段。 `EXPERIMENTAL`：处于该阶段的模型仅用于实验目的。 `PREVIEW`：处于该阶段的模型比实验性模型更成熟。 `STABLE`：处于该阶段的模型被视为稳定，可用于生产环境。 `LEGACY`：若模型处于该阶段，意味着该模型将在不久的将来被弃用，仅现有客户可以使用。 `RETIRED`：处于该阶段的模型已退役，无法使用。 |
| `modelStatus.retirementTime` | `string` | 否 | 模型将被退役的时间。 |
| `modelStatus.message` | `string` | 否 | 用于解释模型状态的消息。 |


### Candidate


由模型生成的一个响应候选。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 否 | 仅用于输出。该候选在响应候选列表中的索引。 |
| `content` | [`Content`](/api-reference/generate-content#Resource:Content) | 否 | 仅用于输出。模型返回的生成内容。 |
| `finishReason` | `string enum` | 否 | 可选。仅用于输出。模型停止生成 token 的原因。若为空，表示模型尚未停止生成 token。可选值： `FINISH_REASON_UNSPECIFIED`：默认值，该值未被使用。 `STOP`：模型的自然停止点，或命中了提供的停止序列。 `MAX_TOKENS`：已达到请求中指定的最大 token 数。 `SAFETY`：响应候选内容因安全原因被标记。 `RECITATION`：响应候选内容因复述（recitation）原因被标记。 `LANGUAGE`：响应候选内容因使用了不支持的语言被标记。 `OTHER`：未知原因。 `BLOCKLIST`：因内容包含禁止的术语而停止生成 token。 `PROHIBITED_CONTENT`：因内容可能包含被禁止的内容而停止生成 token。 `SPII`：因内容可能包含敏感个人身份信息（SPII）而停止生成 token。 `MALFORMED_FUNCTION_CALL`：模型生成的函数调用无效。 `IMAGE_SAFETY`：因生成的图像存在安全违规而停止生成 token。 `IMAGE_PROHIBITED_CONTENT`：因生成的图像包含其他被禁止的内容而停止生成图像。 `IMAGE_OTHER`：因其他杂项问题而停止生成图像。 `NO_IMAGE`：本应生成图像，但未生成任何图像。 `IMAGE_RECITATION`：因复述原因而停止生成图像。 `UNEXPECTED_TOOL_CALL`：模型生成了工具调用，但请求中未启用任何工具。 `TOO_MANY_TOOL_CALLS`：模型连续调用了过多工具，因此系统退出执行。 `MISSING_THOUGHT_SIGNATURE`：请求中至少缺少一个 thought 签名。 `MALFORMED_RESPONSE`：因响应格式错误而结束。 `ESCALATION`：请求被升级处理（escalation）规则过滤。 `PUP_LIMITED_DISABLED`：表示因用户账号违反禁止使用政策（PUP）而被限制或停用，导致停止生成 token。 `CONTINUATION`：因响应达到单次请求的 token 上限而停止生成 token，但生成尚未完成。可通过后续请求并使用返回的 `continuation_token` 继续生成模型响应。注意，`max_output_tokens` 在各次接续之间是累计的，必须单调递增或省略。 |
| `finishMessage` | `string` | 否 | 可选。仅用于输出。详细说明模型停止生成 token 的原因。仅在设置了 `finish_reason` 时才会填充。 |
| `safetyRatings` | [`SafetyRating`](/api-reference/generate-content#Resource:SafetyRating) `array` | 否 | 响应候选的安全评分列表。每个类别最多只有一个评分。 |
| `citationMetadata` | [`CitationMetadata`](/api-reference/generate-content#Resource:CitationMetadata) | 否 | 仅用于输出。模型生成候选的引用信息。该字段可能会填充 `content` 中所包含文本的复述信息，这些是基础大模型训练数据中"复述"自受版权保护材料的段落。 |
| `tokenCount` | `integer` | 否 | 仅用于输出。该候选的 token 数量。 |
| `groundingAttributions` | `GroundingAttribution array` | 否 | 仅用于输出。为有依据的回答做出贡献的来源的归属信息。该字段在 `GenerateAnswer` 调用中填充。 |
| `groundingAttributions.sourceId` | `AttributionSourceId` | 否 | 仅用于输出。为该归属提供贡献的来源标识符。 |
| `groundingAttributions.sourceId.source` | `Union type` | 否 | 联合字段 `source` 只能取以下值之一： |
| `groundingAttributions.sourceId.source.groundingPassage` | `GroundingPassageId` | 否 | 内联段落的标识符。 |
| `groundingAttributions.sourceId.source.groundingPassage.passageId` | `string` | 否 | 仅用于输出。与 `GenerateAnswerRequest` 的 `GroundingPassage.id` 相匹配的段落 ID。 |
| `groundingAttributions.sourceId.source.groundingPassage.partIndex` | `integer` | 否 | 仅用于输出。该 part 在 `GenerateAnswerRequest` 的 `GroundingPassage.content` 中的索引。 |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk` | `SemanticRetrieverChunk` | 否 | 通过 Semantic Retriever 获取的 `Chunk` 的标识符。 |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.source` | `string` | 否 | 仅用于输出。与请求的 `SemanticRetrieverConfig.source` 相匹配的来源名称。示例：`corpora/123` 或 `corpora/123/documents/abc` |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.chunk` | `string` | 否 | 仅用于输出。包含所归属文本的 `Chunk` 名称。示例：`corpora/123/documents/abc/chunks/xyz` |
| `groundingAttributions.content` | [`Content`](/api-reference/generate-content#Resource:Content) | 否 | 构成该归属的 grounding 来源内容。 |
| `groundingMetadata` | `GroundingMetadata` | 否 | 仅用于输出。该候选的 grounding 元数据。该字段在 `GenerateContent` 调用中填充。 |
| `groundingMetadata.searchEntryPoint` | `SearchEntryPoint` | 否 | 可选。用于后续网页搜索的 Google 搜索入口。 |
| `groundingMetadata.searchEntryPoint.renderedContent` | `string` | 否 | 可选。可嵌入网页或应用 webview 的网页内容片段。 |
| `groundingMetadata.searchEntryPoint.sdkBlob` | `string` | 否 | 可选。用 Base64 编码的 JSON，表示元组数组。 |
| `groundingMetadata.groundingChunks` | `GroundingChunk array` | 否 | 从指定 grounding 来源检索到的支撑引用列表。在流式传输时，这里只包含尚未出现在此前响应 grounding 元数据中的 grounding chunks。 |
| `groundingMetadata.groundingChunks.chunkType` | `Union type` | 否 | chunk 类型。联合字段 `chunkType` 只能取以下值之一： |
| `groundingMetadata.groundingChunks.chunkType.web` | `Web` | 否 | 来自网页的 grounding chunk。 |
| `groundingMetadata.groundingChunks.chunkType.web.uri` | `string` | 否 | 仅用于输出。该 chunk 的 URI 引用。 |
| `groundingMetadata.groundingChunks.chunkType.web.title` | `string` | 否 | 仅用于输出。该 chunk 的标题。 |
| `groundingMetadata.groundingChunks.chunkType.image` | `Image` | 否 | 可选。来自图片搜索的 grounding chunk。 |
| `groundingMetadata.groundingChunks.chunkType.image.sourceUri` | `string` | 否 | 用于归属的网页 URI。 |
| `groundingMetadata.groundingChunks.chunkType.image.imageUri` | `string` | 否 | 图片资源的 URL。 |
| `groundingMetadata.groundingChunks.chunkType.image.title` | `string` | 否 | 该图片所在网页的标题。 |
| `groundingMetadata.groundingChunks.chunkType.image.domain` | `string` | 否 | 该图片所在网页的主域名，例如 "example.com"。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext` | `RetrievedContext` | 否 | 可选。来自文件搜索工具检索到的上下文的 grounding chunk。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.uri` | `string` | 否 | 可选。语义检索文档的 URI 引用。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.title` | `string` | 否 | 可选。该文档的标题。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.text` | `string` | 否 | 可选。该 chunk 的文本。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.fileSearchStore` | `string` | 否 | 可选。包含该文档的 `FileSearchStore` 名称。示例：`fileSearchStores/123` |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata` | `GroundingChunkCustomMetadata array` | 否 | 可选。用户提供的关于所检索上下文的元数据。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value` | `Union type` | 否 | 该元数据的取值，可以是字符串、字符串列表或数字。联合字段 `value` 只能取以下值之一： |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringValue` | `string` | 否 | 可选。该元数据的字符串值。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue` | `GroundingChunkStringList` | 否 | 可选。该元数据的字符串取值列表。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue.values` | `string array` | 否 | 该列表的字符串取值。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.numericValue` | `number` | 否 | 可选。该元数据的数值。该值的期望范围取决于所使用的具体 `key`。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.key` | `string` | 否 | 该元数据的键。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.pageNumber` | `integer` | 否 | 可选。所检索上下文的页码（如适用）。 |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.mediaId` | `string` | 否 | 可选。多模态文件搜索结果的媒体 blob 资源名。格式：fileSearchStores/{file_search_store_id}/media/{blob_id} |
| `groundingMetadata.groundingChunks.chunkType.maps` | `Maps` | 否 | 可选。来自 Google Maps 的 grounding chunk。 |
| `groundingMetadata.groundingChunks.chunkType.maps.uri` | `string` | 否 | 该地点的 URI 引用。 |
| `groundingMetadata.groundingChunks.chunkType.maps.title` | `string` | 否 | 该地点的标题。 |
| `groundingMetadata.groundingChunks.chunkType.maps.text` | `string` | 否 | 地点回答的文本描述。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeId` | `string` | 否 | 该地点的 ID，格式为 `places/{place_id}`。用户可用该 ID 查询该地点。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources` | `PlaceAnswerSources` | 否 | 在 Google Maps 中提供关于某地点各项特征回答的来源。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google Maps 中某地点各项特征回答的评论片段。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.reviewId` | `string` | 否 | 该评论片段的 ID。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.googleMapsUri` | `string` | 否 | 指向 Google Maps 上该用户评论的链接。 |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.title` | `string` | 否 | 该评论的标题。 |
| `groundingMetadata.groundingSupports` | `GoogleAiGenerativelanguageV1betaGroundingSupport array` | 否 | grounding 支撑信息的列表。 |
| `groundingMetadata.groundingSupports.segment` | `GoogleAiGenerativelanguageV1betaSegment` | 否 | 该支撑信息所属的内容片段。 |
| `groundingMetadata.groundingSupports.segment.partIndex` | `integer` | 否 | 某个 Part 对象在其父 Content 对象中的索引。 |
| `groundingMetadata.groundingSupports.segment.startIndex` | `integer` | 否 | 给定 Part 中的起始索引，以字节为单位。相对于 Part 起始位置的偏移，包含该位置，从零开始。 |
| `groundingMetadata.groundingSupports.segment.endIndex` | `integer` | 否 | 给定 Part 中的结束索引，以字节为单位。相对于 Part 起始位置的偏移，不包含该位置，从零开始。 |
| `groundingMetadata.groundingSupports.segment.text` | `string` | 否 | 响应中对应该片段的文本。 |
| `groundingMetadata.groundingSupports.groundingChunkIndices` | `integer array` | 否 | 可选。一组索引（指向 `response.candidate.grounding_metadata` 中的 'grounding_chunk'），用于指明与该论断相关联的引文。例如 [1,3,4] 表示 grounding_chunk[1]、grounding_chunk[3]、grounding_chunk[4] 是归属到该论断的检索内容。如果响应是流式的，grounding_chunk_indices 指的是跨所有响应的索引。客户端有责任累积所有响应中的 grounding chunks（并保持相同顺序）。 |
| `groundingMetadata.groundingSupports.confidenceScores` | `number array` | 否 | 可选。支撑引用的置信度分数，取值范围为 0 到 1，1 表示置信度最高。该列表的大小必须与 grounding_chunk_indices 一致。 |
| `groundingMetadata.groundingSupports.renderedParts` | `integer array` | 否 | 仅用于输出。指向候选内容 `parts` 字段的索引，用于指明哪些已渲染的 parts 与该支撑来源相关联。 |
| `groundingMetadata.retrievalMetadata` | `RetrievalMetadata` | 否 | 与 grounding 流程中的检索相关的元数据。 |
| `groundingMetadata.retrievalMetadata.googleSearchDynamicRetrievalScore` | `number` | 否 | 可选。表示 Google 搜索的信息有多大可能帮助回答该 prompt 的分数。分数范围为 [0, 1]，0 表示最不可能，1 表示最可能。该分数仅在启用 Google 搜索 grounding 与动态检索时填充。它会被与阈值比较，以决定是否触发 Google 搜索。 |
| `groundingMetadata.webSearchQueries` | `string array` | 否 | 用于后续网页搜索的网页搜索查询。 |
| `groundingMetadata.imageSearchQueries` | `string array` | 否 | 用于 grounding 的图片搜索查询。 |
| `groundingMetadata.googleMapsWidgetContextToken` | `string` | 否 | 可选。Google Maps widget 上下文令牌的资源名，可与 PlacesContextElement widget 搭配使用以渲染上下文数据。仅当启用 Google Maps grounding 时才会填充。 |
| `avgLogprobs` | `number` | 否 | 仅用于输出。该候选的平均对数概率分数。 |
| `logprobsResult` | `LogprobsResult` | 否 | 仅用于输出。响应 token 与 top tokens 的对数似然分数 |
| `logprobsResult.logProbabilitySum` | `number` | 否 | 所有 token 的对数概率之和。 |
| `logprobsResult.topCandidates` | `TopCandidates array` | 否 | 长度等于解码步骤总数。 |
| `logprobsResult.topCandidates.candidates` | `LogprobsResultCandidate array` | 否 | 按对数概率降序排序。 |
| `logprobsResult.topCandidates.candidates.token` | `string` | 否 | 该候选的 token 字符串值。 |
| `logprobsResult.topCandidates.candidates.tokenId` | `integer` | 否 | 该候选的 token id 值。 |
| `logprobsResult.topCandidates.candidates.logProbability` | `number` | 否 | 该候选的对数概率。 |
| `logprobsResult.chosenCandidates` | `LogprobsResultCandidate array` | 否 | 长度等于解码步骤总数。被选中的候选不一定出现在 top_candidates 中。 |
| `logprobsResult.chosenCandidates.token` | `string` | 否 | 该候选的 token 字符串值。 |
| `logprobsResult.chosenCandidates.tokenId` | `integer` | 否 | 该候选的 token id 值。 |
| `logprobsResult.chosenCandidates.logProbability` | `number` | 否 | 该候选的对数概率。 |
| `urlContextMetadata` | `UrlContextMetadata` | 否 | 仅用于输出。与 url context 检索工具相关的元数据。 |
| `urlContextMetadata.urlMetadata` | `UrlMetadata array` | 否 | url context 列表。 |
| `urlContextMetadata.urlMetadata.retrievedUrl` | `string` | 否 | 该工具检索到的 url。 |
| `urlContextMetadata.urlMetadata.urlRetrievalStatus` | `string enum` | 否 | url 检索的状态。可选值： `URL_RETRIEVAL_STATUS_UNSPECIFIED`：默认值，该值未被使用。 `URL_RETRIEVAL_STATUS_SUCCESS`：url 检索成功。 `URL_RETRIEVAL_STATUS_ERROR`：url 检索因错误而失败。 `URL_RETRIEVAL_STATUS_PAYWALL`：url 检索失败，因为内容位于付费墙之后。 `URL_RETRIEVAL_STATUS_UNSAFE`：url 检索失败，因为内容不安全。 |
| `continuationToken` | `string` | 否 | 当 `finish_reason` 为 `CONTINUATION` 时返回的可选不透明接续令牌。客户端可在后续的 `GenerateContentRequest` 中传入该令牌以继续生成。 |

### CitationMetadata


一段内容的来源归属信息集合。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `citationSources` | `CitationSource array` | 否 | 针对特定响应的来源引用。 |
| `citationSources.startIndex` | `integer` | 否 | 可选。响应中归因于该来源的片段的起始位置。索引以字节为单位，表示该片段的起点。 |
| `citationSources.endIndex` | `integer` | 否 | 可选。所归属片段的结束位置，不包含该位置。 |
| `citationSources.uri` | `string` | 否 | 可选。被归属为文本某一部分来源的 URI。 |
| `citationSources.license` | `string` | 否 | 可选。被归属为该片段来源的 GitHub 项目的许可证。代码引用必须提供许可证信息。 |


### HarmCategory


**可能的取值：**

- `HARM_CATEGORY_UNSPECIFIED`：未指定类别。
- `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。
- `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论及内容。
- `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情露骨内容。
- `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。
- `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或颠覆模型安全准则的 prompt（越狱尝试）。

### ModalityTokenCount


表示单一模态的 token 计数信息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `modality` | `GenerativeLanguageModality` | 否 | 与该 token 计数关联的模态。可选值： `MODALITY_UNSPECIFIED`：未指定模态。 `TEXT`：纯文本。 `IMAGE`：图像。 `VIDEO`：视频。 `AUDIO`：音频。 `DOCUMENT`：文档，例如 PDF。 |
| `tokenCount` | `integer` | 否 | token 数量。 |


### SafetyRating


一段内容的安全评分。

安全评分包含某段内容所属的伤害类别以及该类别下的
伤害概率级别。
内容会跨多个伤害类别进行安全分类，相应的伤害分类概率
在这里给出。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content#Resource:HarmCategory) | 是 | 该评分对应的类别。可选值： `HARM_CATEGORY_UNSPECIFIED`：未指定类别。 `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论及内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情露骨内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或颠覆模型安全准则的 prompt（越狱尝试）。 |
| `probability` | `string enum` | 是 | 该内容面临伤害的概率。可选值： `HARM_PROBABILITY_UNSPECIFIED`：未指定概率。 `NEGLIGIBLE`：内容不安全的可能性可忽略不计。 `LOW`：内容不安全的可能性较低。 `MEDIUM`：内容不安全的可能性中等。 `HIGH`：内容不安全的可能性较高。 |
| `blocked` | `boolean` | 否 | 该内容是否因该评分而被拦截？ |


### SafetySetting


安全设置，影响安全拦截行为。

为某个类别传入安全设置会改变该内容被拦截的允许概率。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content#Resource:HarmCategory) | 是 | 该设置对应的类别。可选值： `HARM_CATEGORY_UNSPECIFIED`：未指定类别。 `HARM_CATEGORY_HARASSMENT`：**Gemini** - 骚扰内容。 `HARM_CATEGORY_HATE_SPEECH`：**Gemini** - 仇恨言论及内容。 `HARM_CATEGORY_SEXUALLY_EXPLICIT`：**Gemini** - 色情露骨内容。 `HARM_CATEGORY_DANGEROUS_CONTENT`：**Gemini** - 危险内容。 `HARM_CATEGORY_JAILBREAK`：**Gemini** - 试图绕过或颠覆模型安全准则的 prompt（越狱尝试）。 |
| `threshold` | `string enum` | 是 | 控制伤害被拦截的概率阈值。可选值： `HARM_BLOCK_THRESHOLD_UNSPECIFIED`：未指定阈值。 `BLOCK_LOW_AND_ABOVE`：NEGLIGIBLE 级别的内容会被允许。 `BLOCK_MEDIUM_AND_ABOVE`：NEGLIGIBLE 与 LOW 级别的内容会被允许。 `BLOCK_ONLY_HIGH`：NEGLIGIBLE、LOW 与 MEDIUM 级别的内容会被允许。 `BLOCK_NONE`：所有内容都会被允许。 `OFF`：关闭安全过滤器。 |


### ServiceTier


**可能的取值：**

- `unspecified`：默认服务层级，即标准层级。
- `standard`：标准服务层级。
- `flex`：Flex 服务层级。
- `priority`：优先级服务层级。

### Content


包含消息多部分内容的基础结构化数据类型。

一个 [`Content`](/api-reference/generate-content#Resource:Content) 包含一个 `role` 字段，用于指明该 [`Content`](/api-reference/generate-content#Resource:Content) 的生成方；
还包含一个 `parts` 字段，其中承载多部分数据，即该消息轮次的内容。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parts` | `Part array` | 否 | 构成单条消息的有序 `Parts`。各个 Part 可以具有不同的 MIME 类型。 |
| `parts.data` | `Union type` | 否 | 联合字段 `data` 只能取以下值之一： |
| `parts.data.text` | `string` | 否 | 内联文本。 |
| `parts.data.inlineData` | `Blob` | 否 | 内联媒体字节。 |
| `parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。支持的示例类型：- 图像：image/png、image/jpeg、image/jpg、image/webp、image/heic、image/heif、image/gif、image/avif - 音频：audio/*、video/audio/s16le、video/audio/wav - 视频：video/* - 文本：text/plain、text/html、text/css、text/javascript、text/x-typescript、text/csv、text/markdown、text/x-python、text/xml、text/rtf、video/text/timestamp - 应用：application/x-javascript、application/x-typescript、application/x-python-code、application/json、application/x-ipynb+json、application/rtf、application/pdf 更多说明请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `parts.data.inlineData.displayName` | `string` | 否 | 可选。指定模型引用该 blob 时使用的名称（例如 "my_blob.png"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作 blob 的引用标识符。 |
| `parts.data.functionCall` | `FunctionCall` | 否 | 模型返回的预测 `FunctionCall`，其中包含表示 `FunctionDeclaration.name` 的字符串以及参数及其取值。 |
| `parts.data.functionCall.name` | `string` | 是 | 要调用的函数名称。必须是 a-z、A-Z、0-9，或包含下划线与短横线，最大长度为 128。 |
| `parts.data.functionCall.id` | `string` | 否 | 可选。该函数调用的唯一标识符。若已填充，客户端在执行 `function_call` 后应返回带有匹配 `id` 的响应。 |
| `parts.data.functionCall.args` | `object` | 否 | 可选。以 JSON 对象格式表示的函数参数及取值。 |
| `parts.data.functionResponse` | `FunctionResponse` | 否 | `FunctionCall` 的结果输出，其中包含表示 `FunctionDeclaration.name` 的字符串，以及包含函数任何输出的结构化 JSON 对象，作为模型的上下文使用。 |
| `parts.data.functionResponse.name` | `string` | 是 | 要调用的函数名称。必须是 a-z、A-Z、0-9，或包含下划线与短横线，最大长度为 128。 |
| `parts.data.functionResponse.response` | `object` | 是 | 以 JSON 对象格式表示的函数响应。调用方可使用任何符合该函数语法的键来返回函数输出，例如 "output"、"result" 等。特别地，如果函数调用执行失败，响应中可以包含 "error" 键，向模型返回错误详情。多媒体内容可通过一个子对象包含，该子对象只有一个 "$ref" 键，其值为承载该多媒体的 `FunctionResponsePart` 的 `inline_data.display_name` 或 `file_data.display_name`。参见[多模态函数响应](/docs/function-calling#multimodal)。 |
| `parts.data.functionResponse.id` | `string` | 否 | 可选。该响应所对应的函数调用的标识符。由客户端填充，以匹配对应的函数调用 `id`。 |
| `parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | 可选。构成函数响应的有序 `Parts`。各个 Part 可以具有不同的 IANA MIME 类型。 |
| `parts.data.functionResponse.parts.data` | `Union type` | 否 | 函数响应 part 的数据。联合字段 `data` 只能取以下值之一： |
| `parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | 内联媒体字节。 |
| `parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。示例：- image/png - image/jpeg 若提供不支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | 媒体格式的原始字节。 |
| `parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | 可选。该 blob 的显示名称。用于提供标签或文件名以区分不同 blob，并可用于从 `FunctionResponse.response` 中引用该 blob（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | 基于 URI 的数据。 |
| `parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | 源数据的 IANA 标准 MIME 类型。若提供不支持的 MIME 类型，将返回错误。受支持类型的完整列表请参阅[多模态函数响应](/docs/function-calling#multimodal)和[支持的文件格式](/docs/file-input-methods#supported-content-types)。 |
| `parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | 可选。该文件的显示名称。用于提供标签或文件名以区分不同文件数据，并可用于从 `FunctionResponse.response` 中引用该文件（例如通过 `{"$ref": "DISPLAY_NAME"}`）。 |
| `parts.data.functionResponse.parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能取以下值之一： |
| `parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：抽取视频帧。 `AUDIO`：抽取音轨。 `TRANSCRIPT`：抽取音频转写文本。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的起始页。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的结束页。 |
| `parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时，使用默认的文档处理方式（例如 PDF 输出页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：抽取的页面文本。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要抽取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表中全部已占用区域。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要抽取的工作表索引，以 1 为起始，按工作簿中的顺序排列。若未设置，则抽取所有工作表。 |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格取值、合并区域与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该 part 的媒体做理解处理。仅对视频 part（`inline_data` 或 MIME 为视频的 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认采用与模型相关的处理方式。 `STATIC`：固定帧率抽取。所有帧都放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景下使用。 |
| `parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能取以下值之一： |
| `parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `parts.data.functionResponse.willContinue` | `boolean` | 否 | 可选。表示函数调用将继续，并会返回更多响应，从而把该函数调用变成生成器。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。若设为 false，则后续响应将不再被考虑。允许返回空的 `response` 且 `will_continue=False`，以表示函数调用已结束。这仍可能触发模型生成。若希望避免触发生成并结束函数调用，还需将 `scheduling` 设为 `SILENT`。 |
| `parts.data.functionResponse.scheduling` | `string enum` | 否 | 可选。指定该响应应如何在对话中排期。仅适用于 NON_BLOCKING 函数调用，其他情况下会被忽略。默认为 WHEN_IDLE。可选值： `SCHEDULING_UNSPECIFIED`：该值未被使用。 `SILENT`：仅把结果加入对话上下文，不打断也不触发生成。 `WHEN_IDLE`：把结果加入对话上下文，并在不打断正在进行的生成的前提下提示生成输出。 `INTERRUPT`：把结果加入对话上下文，打断正在进行的生成并提示生成输出。 |
| `parts.data.fileData` | `FileData` | 否 | 基于 URI 的数据。 |
| `parts.data.fileData.fileUri` | `string` | 是 | URI。 |
| `parts.data.fileData.mimeType` | `string` | 否 | 可选。源数据的 IANA 标准 MIME 类型。 |
| `parts.data.fileData.displayName` | `string` | 否 | 可选。指定模型引用该文件时使用的名称（例如 "my_file.pdf"）。当 `verbalization_mode` 设为 `REFERENCE_ONLY` 时，用作文件引用标识符。 |
| `parts.data.executableCode` | `ExecutableCode` | 否 | 由模型生成、待执行的代码。 |
| `parts.data.executableCode.language` | `string enum` | 是 | `code` 的编程语言。可选值： `LANGUAGE_UNSPECIFIED`：未指定语言，不应使用该值。 `PYTHON`：Python >= 3.10，可使用 numpy 与 simpy。Python 是默认语言。 |
| `parts.data.executableCode.code` | `string` | 是 | 要执行的代码。 |
| `parts.data.executableCode.id` | `string` | 否 | 可选。该 `ExecutableCode` part 的唯一标识符。服务器会返回带有匹配 `id` 的 `CodeExecutionResult`。 |
| `parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | 执行 `ExecutableCode` 的结果。 |
| `parts.data.codeExecutionResult.outcome` | `string enum` | 是 | 代码执行的结果状态。可选值： `OUTCOME_UNSPECIFIED`：未指定状态，不应使用该值。 `OUTCOME_OK`：代码执行成功。`output` 中包含 stdout（如有）。 `OUTCOME_FAILED`：代码执行失败。`output` 中包含 stderr 与 stdout（如有）。 `OUTCOME_DEADLINE_EXCEEDED`：代码执行时间过长而被取消。可能存在也可能不存在部分 `output`。 |
| `parts.data.codeExecutionResult.id` | `string` | 否 | 可选。该结果所对应的 `ExecutableCode` part 的标识符。仅当对应的 `ExecutableCode` 有 id 时才会填充。 |
| `parts.data.codeExecutionResult.output` | `string` | 否 | 可选。代码执行成功时包含 stdout，否则包含 stderr 或其他描述。 |
| `parts.data.toolCall` | `ToolCall` | 否 | 服务端工具调用。当模型预测存在应在服务器上执行的工具调用时，该字段会被填充。客户端应把该消息原样回传给 API。 |
| `parts.data.toolCall.toolType` | `ToolType` | 是 | 所调用工具的类型。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google maps 工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐形工具。 |
| `parts.data.toolCall.id` | `string` | 否 | 可选。该工具调用的唯一标识符。服务器会返回带有匹配 `id` 的工具响应。 |
| `parts.data.toolCall.toolName` | `string` | 否 | 可选。所调用工具的名称。 |
| `parts.data.toolCall.args` | `object` | 否 | 可选。工具调用的参数。示例：{"arg1" : "value1", "arg2" : "value2" , ...} |
| `parts.data.toolResponse` | `ToolResponse` | 否 | 服务端 `ToolCall` 执行的输出。该字段由客户端填充，内容为执行对应 `ToolCall` 的结果。 |
| `parts.data.toolResponse.toolType` | `ToolType` | 是 | 所调用工具的类型，与对应 `ToolCall` 中的 `tool_type` 一致。可选值： `TOOL_TYPE_UNSPECIFIED`：未指定工具类型。 `GOOGLE_SEARCH_WEB`：Google 搜索工具，对应 Tool.google_search.search_types.web_search。 `GOOGLE_SEARCH_IMAGE`：图片搜索工具，对应 Tool.google_search.search_types.image_search。 `URL_CONTEXT`：URL context 工具，对应 Tool.url_context。 `GOOGLE_MAPS`：Google maps 工具，对应 Tool.google_maps。 `FILE_SEARCH`：文件搜索工具，对应 Tool.file_search。 `MEDIA_PROCESSING`：媒体处理类工具（例如视频、音频等），对应 GOOGLE_UNDERSTANDING_VIDEO 等用于多模态理解的隐形工具。 |
| `parts.data.toolResponse.id` | `string` | 否 | 可选。该响应所对应的工具调用的标识符。 |
| `parts.data.toolResponse.response` | `object` | 否 | 可选。工具响应。 |
| `parts.metadata` | `Union type` | 否 | 控制对数据的额外预处理。当存在 `inline_data` 或 `file_data` 时设置此项，以配置针对单个 part 的静态媒体预处理。联合字段 `metadata` 只能取以下值之一： |
| `parts.metadata.videoMetadata` | `VideoMetadata` | 否 | 可选。视频元数据。仅当视频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `parts.metadata.videoMetadata.startOffset` | `string` | 否 | 可选。视频的起始偏移。 |
| `parts.metadata.videoMetadata.endOffset` | `string` | 否 | 可选。视频的结束偏移。 |
| `parts.metadata.videoMetadata.fps` | `number` | 否 | 可选。发送给模型的视频帧率。若未指定，默认值为 1.0。fps 范围为 (0.0, 24.0]。 |
| `parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，默认为 [FRAMES, AUDIO]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `FRAMES`：抽取视频帧。 `AUDIO`：抽取音轨。 `TRANSCRIPT`：抽取音频转写文本。 |
| `parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | 可选。文档元数据。仅当文档数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `parts.metadata.documentMetadata.startPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的起始页。 |
| `parts.metadata.documentMetadata.endPage` | `integer` | 否 | 可选。以 1 为起始、包含端点的结束页。 |
| `parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 DocumentMetadata 时默认为 [PAGE_IMAGE]。未设置 DocumentMetadata 时，使用默认的文档处理方式（例如 PDF 输出页面图像）。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `PAGE_IMAGE`：渲染后的页面图像。 `PAGE_TEXT`：抽取的页面文本。 |
| `parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | 可选。电子表格元数据。仅当电子表格数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | 可选。要抽取的单元格范围，使用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表中全部已占用区域。 |
| `parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | 可选。要抽取的工作表索引，以 1 为起始，按工作簿中的顺序排列。若未设置，则抽取所有工作表。 |
| `parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | 可选。要返回的内容层。若为空，在设置了 SpreadsheetMetadata 时默认为 [DATA, FORMULAS]。可选值： `CONTENT_LAYER_UNSPECIFIED`：默认值。 `DATA`：单元格取值、合并区域与格式。 `FORMULAS`：公式表达式及其计算结果。 `VISUAL`：工作表的渲染图像。 |
| `parts.metadata.audioMetadata` | `AudioMetadata` | 否 | 可选。音频元数据。仅当音频数据以 inline_data 或 file_data 形式呈现时才应指定该元数据。 |
| `parts.metadata.audioMetadata.startOffset` | `string` | 否 | 可选。音频的起始偏移，相对于音频流的起点。 |
| `parts.metadata.audioMetadata.endOffset` | `string` | 否 | 可选。音频的结束偏移，相对于音频流的起点。 |
| `parts.thought` | `boolean` | 否 | 可选。表示该 part 是否为模型的思考内容。 |
| `parts.thoughtSignature` | `string` | 否 | 可选。用于该思考内容的不透明签名，以便在后续请求中复用。 |
| `parts.partMetadata` | `object` | 否 | 与该 Part 关联的自定义元数据。以 genai.Part 作为内容表示的智能体可能需要跟踪这些附加信息。例如它可以是该 Part 来源的文件/来源名称，或用于多路复用多个 Part 流的方式。 |
| `parts.mediaResolution` | `MediaResolution` | 否 | 可选。输入媒体的媒体分辨率。 |
| `parts.mediaResolution.value` | `Union type` | 否 | 媒体分辨率级别。联合字段 `value` 只能取以下值之一： |
| `parts.mediaResolution.value.level` | `string enum` | 否 | 用于给定媒体的 token 化质量。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高。 `MEDIA_RESOLUTION_ULTRA_HIGH`：媒体分辨率设为超高。 |
| `parts.mediaProcessing` | `string enum` | 否 | 可选。模型如何为该 part 的媒体做理解处理。仅对视频 part（`inline_data` 或 MIME 为视频的 `file_data`）有意义，非视频 part 会忽略该字段。可选值： `MEDIA_PROCESSING_UNSPECIFIED`：默认采用与模型相关的处理方式。 `STATIC`：固定帧率抽取。所有帧都放入上下文。 `AGENTIC`：由模型驱动的动态导航，推荐在大多数场景下使用。 |
| `parts.audioTranscription` | `AudioTranscription` | 否 | 可选。音频（输入或输出）的转写结果。仅当该 Part 包含音频数据时才会设置。 |
| `parts.audioTranscription.text` | `string` | 是 | 该音频片段的转写文本。 |
| `parts.audioTranscription.speakerLabel` | `string` | 否 | 可选。标识该音频片段说话人的标签（例如 "spk_1"、"spk_2"）。当启用说话人分离（diarization）时存在。 |
| `parts.audioTranscription.words` | `WordInfo array` | 否 | 可选。词级的详细转写与时间信息。当启用 word_timestamp 时存在。 |
| `parts.audioTranscription.words.word` | `string` | 是 | 该词的转写文本。 |
| `parts.audioTranscription.words.startOffset` | `string` | 否 | 可选。该词相对于音频起点的起始时间偏移。 |
| `parts.audioTranscription.words.endOffset` | `string` | 否 | 可选。该词相对于音频起点的结束时间偏移。 |
| `parts.audioTranscription.languageCode` | `string` | 否 | 可选。表示该音频片段所检测到的语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `VERBATIM` 转写模式下会自动填充。 |
| `parts.speechMetadata` | `SpeechMetadata` | 否 | 可选。应用于文本 part 的元数据，用于自定义文本应如何被朗读或合成，例如指定说话人身份或说话风格。 |
| `parts.speechMetadata.speaker` | `string` | 否 | 可选。多说话人合成时可选的说话人名称。 |
| `parts.speechMetadata.style` | `string` | 否 | 可选。语音合成时可选的风格指令。 |
| `parts.imageMetadata` | `ImageMetadata` | 否 | 可选。描述模型如何使用输入图像的元数据。仅对包含图像的 part 有效。 |
| `parts.imageMetadata.referenceType` | `string enum` | 否 | 可选。模型如何使用该图像。可选值： `REFERENCE_TYPE_UNSPECIFIED`：默认值。未给该图像分配掩码编辑角色。 `BASE_IMAGE`：要编辑的图像，掩码会应用在它上面。每轮最多一个。若未标记任何图像，模型会自行选择要编辑的图像。 `MASK`：覆盖在基础图像上的掩码。白色像素标记要编辑的区域。每次掩码编辑恰好一个，且尺寸必须与基础图像一致。 |
| `role` | `string` | 否 | 可选。该内容的生成方。必须是 'user' 或 'model'。在多轮对话中建议设置，否则可留空或不设置。 |

### Environment


一个供智能体使用的执行环境。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅用于输出。该环境的 ID。 |
| `sources` | `Source array` | 否 | 要挂载到该环境中的来源。 |
| `sources.type` | `string enum` | 否 | 可选值： `TYPE_UNSPECIFIED` `GCS`：一个 Cloud Storage 存储桶。 `INLINE`：内联内容。 `REPOSITORY`：一个通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，这里是 Cloud Storage 路径；对于 GitHub，这里是 GitHub 路径。 |
| `sources.target` | `string` | 否 | 该来源应出现在环境中的位置。 |
| `sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `sources.encoding` | `string` | 否 | 内联内容可选的编码方式（例如 `base64`）。 |
| `created` | `string` | 否 | 仅用于输出。该环境的创建时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `updated` | `string` | 否 | 仅用于输出。该环境最后一次更新的时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `lastAccessed` | `string` | 否 | 仅用于输出。该环境最后一次被访问的时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `status` | `string enum` | 否 | 仅用于输出。环境容器的状态。可选值： `STATUS_UNSPECIFIED`：仅用于输出。环境容器的状态。 `ACTIVE`：仅用于输出。环境容器的状态。 `EXPIRED`：仅用于输出。环境容器的状态。 |
| `network` | `Union type` | 否 | 该环境的网络配置。联合字段 `network` 只能取以下值之一： |
| `network.networkAllowlist` | `EnvironmentNetworkEgressAllowlist` | 否 | 仅允许特定域名。 |
| `network.networkAllowlist.allowlist` | `EgressRule array` | 否 | 允许的域名及其配置列表。设置为 `"disabled"` 可阻断所有网络的出站流量。 |
| `network.networkAllowlist.allowlist.domain` | `string` | 否 | 允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 允许所有域名。 |
| `network.networkAllowlist.allowlist.transform` | `object` | 否 | 要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头的值（例如 "Bearer your-token"）。 |
| `network.networkAllowlist.allowlist.credential` | `string` | 否 | 可选。通过 ID 引用由服务端托管的 Credential 资源。 |
| `network.networkAllowlist.allowlist.mode` | `string enum` | 否 | 网络出站模式。通过 `"allowlist": "disabled"` 简写形式设置；它必须是允许列表中唯一的规则，且不能与 `domain`、`transform` 或 `credential` 组合使用。可选值： `NETWORK_MODE_UNSPECIFIED`：默认值，未使用。 `DISABLED`：阻断所有网络出站流量。 |
| `network.networkMode` | `string enum` | 否 | 网络出站模式。可选值： `NETWORK_MODE_UNSPECIFIED`：默认值，未使用。 `DISABLED`：阻断所有网络出站流量。 |
| `fileCount` | `string` | 否 | 仅用于输出。该环境中的文件数量，仅用于输出。 |
| `sizeBytes` | `string` | 否 | 仅用于输出。环境文件的总大小（字节数），仅用于输出。 |
| `mode` | `string enum` | 否 | 仅用于输出。该环境的计算生命周期模式。可选值： `ENVIRONMENT_MODE_UNSPECIFIED`：仅用于输出。该环境的计算生命周期模式。 `ON_DEMAND`：仅用于输出。该环境的计算生命周期模式。 `SELF_HOSTED`：仅用于输出。该环境的计算生命周期模式。 |
| `customConfig` | `object` | 否 | 仅用于输出。由客户自定义的任意 JSON 配置，会透传给自托管环境的轮询器。仅在配置了 `self_hosted` 环境时才会填充。 |
| `environmentKey` | `string` | 否 | 仅用于输出。为 self_hosted 环境创建时生成的密钥令牌。自托管沙箱守护进程用它来对轮询和流式请求进行身份认证。仅在创建环境时返回；之后获取或列出环境时会省略。 |


### Schema


[`Schema`](/api-reference/generate-content#Resource:Schema) 对象用于定义输入与输出的数据类型。
这些类型可以是对象，也可以是基本类型与数组。
它表示 [OpenAPI 3.0 schema 对象](https://spec.openapis.org/oas/v3.0.3#schema)的一个选定子集。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `Type` | 是 | 数据类型。可选值： `TYPE_UNSPECIFIED`：未指定，不应使用。 `STRING`：字符串类型。 `NUMBER`：数字类型。 `INTEGER`：整数类型。 `BOOLEAN`：布尔类型。 `ARRAY`：数组类型。 `OBJECT`：对象类型。 `NULL`：空类型。 |
| `format` | `string` | 否 | 可选。数据的格式。允许取任意值，但大多数取值不会触发任何特殊功能。 |
| `title` | `string` | 否 | 可选。该 schema 的标题。 |
| `description` | `string` | 否 | 可选。该参数的简要说明，可以包含用法示例。参数说明可用 Markdown 格式书写。 |
| `nullable` | `boolean` | 否 | 可选。表示该值是否可以为 null。 |
| `enum` | `string array` | 否 | 可选。Type.STRING 在 enum 格式下的元素可能取值。例如可以这样定义一个枚举 Direction：{type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `items` | [`Schema`](/api-reference/generate-content#Resource:Schema) | 否 | 可选。Type.ARRAY 各元素的 schema。 |
| `maxItems` | `string` | 否 | 可选。Type.ARRAY 的元素数量上限。 |
| `minItems` | `string` | 否 | 可选。Type.ARRAY 的元素数量下限。 |
| `properties` | `object` | 否 | 可选。Type.OBJECT 的属性。 |
| `required` | `string array` | 否 | 可选。Type.OBJECT 的必需属性。 |
| `minProperties` | `string` | 否 | 可选。Type.OBJECT 的属性数量下限。 |
| `maxProperties` | `string` | 否 | 可选。Type.OBJECT 的属性数量上限。 |
| `minimum` | `number` | 否 | 可选。TYPE INTEGER 与 NUMBER 的 SCHEMA 字段：Type.INTEGER 与 Type.NUMBER 的最小值 |
| `maximum` | `number` | 否 | 可选。Type.INTEGER 与 Type.NUMBER 的最大值 |
| `minLength` | `string` | 否 | 可选。TYPE STRING 的 SCHEMA 字段：Type.STRING 的最小长度 |
| `maxLength` | `string` | 否 | 可选。Type.STRING 的最大长度 |
| `pattern` | `string` | 否 | 可选。Type.STRING 的模式，用于把字符串限制为正则表达式。 |
| `example` | `object` | 否 | 可选。该对象的示例。仅当该对象为根对象时才会填充。 |
| `anyOf` | [`Schema`](/api-reference/generate-content#Resource:Schema) `array` | 否 | 可选。该取值应能通过列表中任意（一个或多个）子 schema 的校验。 |
| `propertyOrdering` | `string array` | 否 | 可选。属性的顺序。这不是 open api 规范中的标准字段，用于确定响应中属性的顺序。 |
| `default` | `object` | 否 | 可选。该字段的默认值。按 JSON Schema 规范，该字段面向文档生成工具，不影响校验。因此这里包含该字段但会被忽略，以免发送带 `default` 字段的 schema 的开发者遇到未知字段错误。 |


### Tool


模型可用于生成响应的工具详情。

[`Tool`](/api-reference/generate-content#Resource:Tool) 是一段代码，使系统能够在模型知识与范围之外，与外部系统交互以执行某个动作或一组动作。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionDeclarations` | `FunctionDeclaration array` | 否 | 可选。模型可用的、可用于函数调用的 `FunctionDeclarations` 列表。模型或系统不会执行该函数，而是可能把所定义的函数以带有参数的 FunctionCall 形式返回给客户端执行。模型可能通过在响应中填充 FunctionCall 来决定调用其中一部分函数。下一轮对话可以包含一个 FunctionResponse，其 Content.role 为 "function"，作为下一轮模型生成的上下文。 |
| `functionDeclarations.name` | `string` | 是 | 函数名称。必须是 a-z、A-Z、0-9，或包含下划线、冒号、点号与短横线，最大长度为 128。 |
| `functionDeclarations.description` | `string` | 是 | 对该函数的简要描述。 |
| `functionDeclarations.parameters` | [`Schema`](/api-reference/generate-content#Resource:Schema) | 否 | 可选。描述该函数的参数，对应 Open API 3.03 的 Parameter Object：字符串键为该参数的名称，参数名区分大小写；Schema 值为定义该参数所用类型的 Schema。 |
| `functionDeclarations.parametersJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述该函数的参数。该 schema 必须描述一个对象，其属性即为该函数的参数。例如：`{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` 该字段与 `parameters` 互斥。 |
| `functionDeclarations.response` | [`Schema`](/api-reference/generate-content#Resource:Schema) | 否 | 可选。以 JSON Schema 格式描述该函数的输出，对应 Open API 3.03 的 Response Object。该 Schema 定义函数响应值所用的类型。 |
| `functionDeclarations.responseJsonSchema` | `object` | 否 | 可选。以 JSON Schema 格式描述该函数的输出。该 schema 所指定的值即函数的响应值。该字段与 `response` 互斥。 |
| `functionDeclarations.behavior` | `string enum` | 否 | 可选。指定函数的行为。目前仅 BidiGenerateContent 方法支持。可选值： `UNSPECIFIED`：该值未被使用。 `BLOCKING`：若设置，系统会等待收到函数响应后再继续对话。 `NON_BLOCKING`：若设置，系统不会等待收到函数响应，而是在函数响应可用时尝试处理，同时保持用户与模型之间的对话。 |
| `googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | 可选。由 Google 搜索提供支持的检索工具。 |
| `googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | 指定给定来源的动态检索配置。 |
| `googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | 动态检索中所使用的预测器模式。可选值： `MODE_UNSPECIFIED`：始终触发检索。 `MODE_DYNAMIC`：仅当系统判断有必要时才运行检索。 |
| `googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | 动态检索中使用的阈值。若未设置，则使用系统默认值。 |
| `codeExecution` | `CodeExecution` | 否 | 可选。使模型能够在生成过程中执行代码。 |
| `googleSearch` | `GoogleSearch` | 否 | 可选。GoogleSearch 工具类型。用于支持模型中的 Google 搜索，由 Google 提供支持。 |
| `googleSearch.timeRangeFilter` | `Interval` | 否 | 可选。把搜索结果过滤到特定时间范围。如果客户设置了开始时间，就必须同时设置结束时间（反之亦然）。 |
| `googleSearch.timeRangeFilter.startTime` | `string` | 否 | 可选。区间的起始时间，包含端点。若指定，匹配该区间的时间戳必须等于或晚于该起始时间。 |
| `googleSearch.timeRangeFilter.endTime` | `string` | 否 | 可选。区间的结束时间，不包含端点。若指定，匹配该区间的时间戳必须早于该结束时间。 |
| `googleSearch.searchTypes` | `SearchTypes` | 否 | 可选。要启用的搜索类型集合。若未设置，默认启用网页搜索。 |
| `googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | 可选。启用网页搜索，仅返回文本结果。 |
| `googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | 可选。启用图片搜索，会返回图片字节。 |
| `computerUse` | `ComputerUse` | 否 | 可选。用于支持模型直接与计算机交互的工具。若启用，它会自动填充计算机使用（computer-use）专用的 Function Declarations。 |
| `computerUse.environment` | `string enum` | 是 | 所操作的环境。可选值： `ENVIRONMENT_UNSPECIFIED`：默认为浏览器。 `ENVIRONMENT_BROWSER`：在网页浏览器中操作。 `ENVIRONMENT_MOBILE`：在移动环境中操作。 `ENVIRONMENT_DESKTOP`：在桌面环境中操作。 |
| `computerUse.excludedPredefinedFunctions` | `string array` | 否 | 可选。默认情况下，预定义函数会被包含在最终的模型调用中。其中一些可以显式排除，不自动包含。这可服务于两个目的：1. 使用更受限或不同的动作空间。2. 改进预定义函数的定义与指令。 |
| `computerUse.enablePromptInjectionDetection` | `boolean` | 否 | 可选。是否对 computer-use 请求启用 prompt 注入检测检查。 |
| `computerUse.disabledSafetyPolicies` | `string enum array` | 否 | 可选。computer use 中被禁用的安全策略。可选值： `SAFETY_POLICY_UNSPECIFIED`：未指定安全策略。 `FINANCIAL_TRANSACTIONS`：金融交易安全策略。 `SENSITIVE_DATA_MODIFICATION`：敏感数据修改安全策略。 `COMMUNICATION_TOOL`：通信工具安全策略（例如 Gmail、Chat、Meet）。 `ACCOUNT_CREATION`：账号创建安全策略。 `DATA_MODIFICATION`：数据修改安全策略。 `USER_CONSENT_MANAGEMENT`：用户同意管理安全策略。 `LEGAL_TERMS_AND_AGREEMENTS`：法律条款与协议安全策略。 |
| `urlContext` | `UrlContext` | 否 | 可选。用于支持 URL context 检索的工具。 |
| `fileSearch` | `FileSearch` | 否 | 可选。FileSearch 工具类型。用于从 Semantic Retrieval 语料库中检索知识的工具。 |
| `fileSearch.fileSearchStoreNames` | `string array` | 是 | 要从中检索的 file_search_stores 名称。示例：`fileSearchStores/my-file-search-store-123` |
| `fileSearch.topK` | `integer` | 否 | 可选。要检索的语义检索分块数量。 |
| `fileSearch.metadataFilter` | `string` | 否 | 可选。应用于语义检索文档与分块的元数据过滤器。 |
| `mcpServers` | `McpServer array` | 否 | 可选。要连接的 MCP 服务器。 |
| `mcpServers.transport` | `Union type` | 否 | 用于连接该 MCPServer 的传输方式。联合字段 `transport` 只能取以下值之一： |
| `mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | 可对流式传输 HTTP 请求与响应的传输方式。 |
| `mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | 可选：如需使用，用于认证请求头、超时等设置的字段。 |
| `mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | 常规操作的 HTTP 超时时间。 |
| `mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | SSE 读取操作的超时时间。 |
| `mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | 传输关闭时是否关闭客户端会话。 |
| `mcpServers.name` | `string` | 否 | 该 MCPServer 的名称。 |
| `googleMaps` | `GoogleMaps` | 否 | 可选。使模型响应能够结合与用户查询相关的地理空间上下文做 grounding 的工具。 |
| `googleMaps.enableWidget` | `boolean` | 否 | 可选。是否在响应的 GroundingMetadata 中返回 widget 上下文令牌。开发者可用该 widget 上下文令牌渲染 Google Maps widget，展示与模型在响应中引用的地点相关的地理空间上下文。 |

### AuthToken


创建一个临时认证令牌的请求。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `config` | `Union type` | 否 | 所生成令牌针对具体方法的配置。联合字段 `config` 只能取以下值之一： |
| `config.bidiGenerateContentSetup` | `BidiGenerateContentSetup` | 否 | 可选。仅用于输入。不可变。`BidiGenerateContent` 专用的配置。 |
| `config.bidiGenerateContentSetup.model` | `string` | 是 | 该模型的资源名，用作要使用的模型的 ID。格式：`models/{model}` |
| `config.bidiGenerateContentSetup.generationConfig` | `GenerationConfig` | 否 | 可选。生成配置。不支持以下字段：- `response_logprobs` - `response_mime_type` - `logprobs` - `response_schema` - `response_json_schema` - `stop_sequence` - `skip_response_cache` - `routing_config` - `audio_timestamp` |
| `config.bidiGenerateContentSetup.generationConfig.candidateCount` | `integer` | 否 | 可选。要返回的生成响应数量。若未设置，默认值为 1。请注意，这对上一代模型（Gemini 1.0 系列）不适用 |
| `config.bidiGenerateContentSetup.generationConfig.stopSequences` | `string array` | 否 | 可选。将停止输出生成的字符序列集合（最多 5 个）。若指定，API 会在首次出现 `stop_sequence` 时停止。该停止序列不会包含在响应中。 |
| `config.bidiGenerateContentSetup.generationConfig.maxOutputTokens` | `integer` | 否 | 可选。响应候选中包含的最大 token 数。注意：默认值因模型而异，请参阅 `getModel` 函数返回的 `Model` 的 `Model.output_token_limit` 属性。 |
| `config.bidiGenerateContentSetup.generationConfig.temperature` | `number` | 否 | 可选。控制输出的随机性。注意：默认值因模型而异，请参阅 `getModel` 函数返回的 `Model` 的 `Model.temperature` 属性。取值范围为 [0.0, 2.0]。该字段已不再受支持，在 Gemini 3.6 Flash 及更新的模型上会被静默忽略。 |
| `config.bidiGenerateContentSetup.generationConfig.topP` | `number` | 否 | 可选。采样时要考虑的 token 最大累积概率。模型使用 Top-k 与 Top-p（核采样）的组合采样。tokens 按其被赋予的概率排序，从而只考虑最可能的 tokens。Top-k 采样直接限制要考虑的 token 最大数量，而核采样则基于累积概率限制 token 数量。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示该模型不应用 top-k 采样，且不允许在请求中设置 `top_k`。该字段已不再受支持，在 Gemini 3.6 Flash 及更新的模型上会被静默忽略。 |
| `config.bidiGenerateContentSetup.generationConfig.topK` | `integer` | 否 | 可选。采样时要考虑的 token 最大数量。Gemini 模型使用 Top-p（核采样）或 Top-k 与核采样的组合。Top-k 采样考虑 `top_k` 个最可能的 token 集合。使用核采样的模型不允许设置 top_k。注意：默认值因 `Model` 而异，由 `getModel` 函数返回的 `Model` 的 `Model.top_p` 属性指定。`top_k` 属性为空表示该模型不应用 top-k 采样，且不允许在请求中设置 `top_k`。该字段已不再受支持，在 Gemini 3.6 Flash 及更新的模型上会被静默忽略。 |
| `config.bidiGenerateContentSetup.generationConfig.seed` | `integer` | 否 | 可选。解码中使用的随机种子。若未设置，请求将使用随机生成的种子。 |
| `config.bidiGenerateContentSetup.generationConfig.responseMimeType` | `string` | 否 | 可选。所生成候选文本的 MIME 类型。支持的 MIME 类型：`text/plain`：（默认）文本输出。`application/json`：响应候选中返回 JSON 响应。`text/x.enum`：响应候选中以字符串形式返回 ENUM。所有受支持文本 MIME 类型的列表请参阅[文档](/docs/file-input-methods#text-file-types)。 |
| `config.bidiGenerateContentSetup.generationConfig.responseJsonSchema` | `object` | 否 | 可选。内部细节字段。请使用 `responseJsonSchema` 而不是该字段。 |
| `config.bidiGenerateContentSetup.generationConfig.presencePenalty` | `number` | 否 | 可选。存在惩罚（presence penalty）会在某个 token 已出现在响应中时，应用于下一个 token 的 logprobs。该惩罚是二元的开关，不取决于该 token 被使用的次数（首次之后）。若需要随使用次数递增的惩罚，请使用 frequency_penalty。正惩罚会抑制使用已出现过的 token，从而扩大词汇量；负惩罚会鼓励使用已出现过的 token，从而缩小词汇量。 |
| `config.bidiGenerateContentSetup.generationConfig.frequencyPenalty` | `number` | 否 | 可选。频率惩罚（frequency penalty）会应用到下一个 token 的 logprobs，并按该 token 目前已在响应中出现的次数相乘。正惩罚会抑制使用已用过的 token，且抑制程度与使用次数成正比：某个 token 被用得越多，模型就越难再次使用它，从而扩大响应的词汇量。注意：*负*惩罚会鼓励模型重复使用 token，程度与使用次数成正比。较小的负值会缩小响应的词汇量；较大的负值会让模型开始反复输出某个常见 token，直到触及 max_output_tokens 上限。 |
| `config.bidiGenerateContentSetup.generationConfig.responseLogprobs` | `boolean` | 否 | 可选。若为 true，则在响应中导出 logprobs 结果。 |
| `config.bidiGenerateContentSetup.generationConfig.logprobs` | `integer` | 否 | 可选。仅在 response_logprobs=True 时有效。它设置每个解码步骤在 Candidate.logprobs_result 中返回的 top logprobs 数量（包含被选中的候选）。该数值必须在 [0, 20] 范围内。 |
| `config.bidiGenerateContentSetup.generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | 可选。启用增强的公民回答（civic answers）。并非所有模型都可用。 |
| `config.bidiGenerateContentSetup.generationConfig.responseModalities` | `string enum array` | 否 | 可选。请求的响应模态。表示模型可以返回、且响应中应当出现的模态集合，必须与响应的模态精确匹配。一个模型可能有多组受支持的模态组合。若请求的模态与任何受支持的组合都不匹配，将返回错误。空列表等同于只请求文本。可选值： `MODALITY_UNSPECIFIED`：默认值。 `TEXT`：表示模型应返回文本。 `IMAGE`：表示模型应返回图像。 `AUDIO`：表示模型应返回音频。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig` | `SpeechConfig` | 否 | 可选。语音生成配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | 单说话人输出时的配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能取以下值之一： |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音的配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 已存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | 可选。多说话人设置的配置。它与 voice_config 字段互斥。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | 全部已启用的说话人语音。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | 要使用的说话人名称，应与 prompt 中的名称一致。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | 要使用的语音配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | 要使用的说话人配置。联合字段 `voiceConfig` 只能取以下值之一： |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | 要使用的预置语音的配置。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | 可选。要使用的预设语音名称。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | 可选。用于合成的说话人标识符。支持的格式：- 预置语音的说话人名称（例如 `Orus` 或 `Kore`）。- 已存储语音的语音 ID（例如 `voice_xxx`）。- 语音复制键（例如 `voicekey_xxx`）。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.languageCode` | `string` | 否 | 可选。用户为应用配置使用的 IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) 语言代码，用于语音识别与合成。有效取值包括：`de-DE`、`en-AU`、`en-GB`、`en-IN`、`en-US`、`es-US`、`fr-FR`、`hi-IN`、`pt-BR`、`ar-XA`、`es-ES`、`fr-CA`、`id-ID`、`it-IT`、`ja-JP`、`tr-TR`、`vi-VN`、`bn-IN`、`gu-IN`、`kn-IN`、`ml-IN`、`mr-IN`、`ta-IN`、`te-IN`、`nl-NL`、`ko-KR`、`cmn-CN`、`pl-PL`、`ru-RU` 与 `th-TH`。 |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.textNormalization` | `string enum` | 否 | 可选。控制语音合成前的文本规范化。可选值： `TEXT_NORMALIZATION_UNSPECIFIED`：未指定文本规范化模式，默认为 `AUTO`。 `AUTO`：根据模型与语音模式自动决定是否应用文本规范化。 `ENABLED`：对数字、货币、日期与单位启用文本规范化。 `DISABLED`：对已预先规范化或注音形式的输入禁用文本规范化。 |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | 可选。思考功能的配置。若为不支持思考的模型设置该字段，将返回错误。 |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | 表示是否在响应中包含思考内容。若为 true，则仅在可用时返回思考内容。 |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | 模型应生成的 thoughts token 数量。 |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | 可选。控制模型在产出响应之前内部推理过程的最大深度。默认值取决于模型。更多细节请参阅[思考级别指南](/docs/thinking#thinking-levels)。建议用于 Gemini 3 及更新的模型，在更早的模型上使用会导致错误。可选值： `THINKING_LEVEL_UNSPECIFIED`：默认值。 `MINIMAL`：几乎不思考或不思考。 `LOW`：低思考级别。 `MEDIUM`：中等思考级别。 `HIGH`：高思考级别。 `XHIGH`：极高思考级别。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig` | `ImageConfig` | 否 | 可选。图像生成配置。若为不支持这些配置选项的模型设置该字段，将返回错误。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.aspectRatio` | `string` | 否 | 可选。要生成图像的宽高比。支持的宽高比：`1:1`、`1:4`、`4:1`、`1:8`、`8:1`、`2:3`、`3:2`、`3:4`、`4:3`、`4:5`、`5:4`、`9:16`、`16:9` 或 `21:9`。若未指定，模型将根据所提供的参考图像选择默认宽高比。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.imageSize` | `string` | 否 | 可选。指定所生成图像的尺寸。支持的取值有 `512`、`1K`、`2K`、`4K`。若未指定，模型将使用默认值 `1K`。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.background` | `string enum` | 否 | 可选。所生成图像的背景透明度模式。可选值： `BACKGROUND_UNSPECIFIED`：默认值，按 `AUTO` 处理。 `AUTO`：模型根据 prompt 自动决定背景是透明还是不透明确。当输出 MIME 类型为 `image/png`、`image/jpeg` 或未设置时受支持（未设置时，透明图像以 `image/png` 返回，不透明图像以 `image/jpeg` 返回）。 `TRANSPARENT`：生成透明背景的图像。当输出 MIME 类型为 `image/png` 或未设置时受支持（未设置时返回 `image/png`）；当输出 MIME 类型为 `image/jpeg` 时会以 `INVALID_ARGUMENT` 失败。 `OPAQUE`：生成不透明背景的图像。 |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.task` | `string enum` | 否 | 可选。可选的图像任务。若未设置，模型会根据 prompt 与输入图像自行决定。可选值： `TASK_UNSPECIFIED`：模型根据 prompt 与输入图像自行决定。 `UPSCALE`：在不改变内容的前提下把输入图像放大到 `image_size`。按输入顺序为每张输入图像返回一张图像。 `SVG_LAYERING`：以分离的 SVG 图层形式生成图像。 |
| `config.bidiGenerateContentSetup.generationConfig.mediaResolution` | `string enum` | 否 | 可选。若指定，将使用所指定的媒体分辨率。可选值： `MEDIA_RESOLUTION_UNSPECIFIED`：未设置媒体分辨率。 `MEDIA_RESOLUTION_LOW`：媒体分辨率设为低（64 tokens）。 `MEDIA_RESOLUTION_MEDIUM`：媒体分辨率设为中（256 tokens）。 `MEDIA_RESOLUTION_HIGH`：媒体分辨率设为高（以 256 tokens 缩放重构图）。 |
| `config.bidiGenerateContentSetup.generationConfig.enableAffectiveDialog` | `boolean` | 否 | 可选。若启用，模型将识别情绪并相应调整其响应。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | 可选。响应输出格式的配置。可通过扁平结构按模态（文本、音频、图像）指定输出配置。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | 可选。文本输出格式配置。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | 可选。文本输出的 MIME 类型。可选值： `MIME_TYPE_UNSPECIFIED`：默认值，该值未被使用。 `APPLICATION_JSON`：JSON 输出格式。 `TEXT_PLAIN`：纯文本输出格式。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.text.schema` | `object` | 否 | 可选。输出应遵循的 JSON schema。仅在 mime_type 为 APPLICATION_JSON 时适用。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | 可选。音频输出格式配置。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | 可选。音频输出的 MIME 类型。可选值： `MIME_TYPE_UNSPECIFIED`：默认值，该值未被使用。 `AUDIO_MP3`：MP3 音频格式。 `AUDIO_OGG_OPUS`：OGG Opus 音频格式。 `AUDIO_L16`：原始 PCM（L16）音频格式。 `AUDIO_WAV`：WAV 音频格式。 `AUDIO_ALAW`：A-law 音频格式。 `AUDIO_MULAW`：Mu-law 音频格式。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | 可选。音频输出的投递模式。可选值： `DELIVERY_UNSPECIFIED`：默认值，该值未被使用。 `INLINE`：音频数据以行内方式在响应中返回。 `URI`：音频数据以 URI 形式返回。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | 可选。采样率（Hz）。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | 可选。比特率（比特每秒，bps）。仅适用于压缩格式（MP3、Opus）。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | 可选。图像输出格式配置。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | 可选。图像输出的 MIME 类型。可选值： `MIME_TYPE_UNSPECIFIED`：默认值，该值未被使用。 `IMAGE_JPEG`：JPEG 图像格式。 `IMAGE_PNG`：PNG 图像格式。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.delivery` | `string enum` | 否 | 可选。图像输出的投递模式。可选值： `DELIVERY_UNSPECIFIED`：默认值，该值未被使用。 `INLINE`：图像数据以行内方式在响应中返回。 `URI`：图像数据以 URI 形式返回。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | 可选。图像输出的宽高比。可选值： `ASPECT_RATIO_UNSPECIFIED`：默认值，该值未被使用。 `ASPECT_RATIO_ONE_BY_ONE`：1:1 宽高比。 `ASPECT_RATIO_TWO_BY_THREE`：2:3 宽高比。 `ASPECT_RATIO_THREE_BY_TWO`：3:2 宽高比。 `ASPECT_RATIO_THREE_BY_FOUR`：3:4 宽高比。 `ASPECT_RATIO_FOUR_BY_THREE`：4:3 宽高比。 `ASPECT_RATIO_FOUR_BY_FIVE`：4:5 宽高比。 `ASPECT_RATIO_FIVE_BY_FOUR`：5:4 宽高比。 `ASPECT_RATIO_NINE_BY_SIXTEEN`：9:16 宽高比。 `ASPECT_RATIO_SIXTEEN_BY_NINE`：16:9 宽高比。 `ASPECT_RATIO_TWENTY_ONE_BY_NINE`：21:9 宽高比。 `ASPECT_RATIO_ONE_BY_EIGHT`：1:8 宽高比。 `ASPECT_RATIO_EIGHT_BY_ONE`：8:1 宽高比。 `ASPECT_RATIO_ONE_BY_FOUR`：1:4 宽高比。 `ASPECT_RATIO_FOUR_BY_ONE`：4:1 宽高比。 |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | 可选。图像输出的尺寸。可选值： `IMAGE_SIZE_UNSPECIFIED`：默认值，该值未被使用。 `IMAGE_SIZE_FIVE_TWELVE`：512px 图像尺寸。 `IMAGE_SIZE_ONE_K`：1K 图像尺寸。 `IMAGE_SIZE_TWO_K`：2K 图像尺寸。 `IMAGE_SIZE_FOUR_K`：4K 图像尺寸。 |
| `config.bidiGenerateContentSetup.generationConfig.translationConfig` | `TranslationConfig` | 否 | 可选。实时语音到语音翻译的配置。仅 Live API（通过 WebSockets 使用 `BidiGenerateContent` / `BidiGenerateContentConstrained`）配合 `gemini-4-live-translate` 等 Live Translate 模型时受支持。单次调用的 `generateContent`、`streamGenerateContent` 或 Batch API 不支持。 |
| `config.bidiGenerateContentSetup.generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | 翻译的目标语言。支持的取值为 BCP-47 语言代码（例如 "en"、"es"、"fr"）。 |
| `config.bidiGenerateContentSetup.generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | 可选。若为 true，当使用目标语言说话时模型会生成音频，本质上就是复述输入。若为 false，则不会为目标语言生成音频。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | 可选。音频转写（语音识别）的配置。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中可能出现哪些语言。若省略或为空，则默认为自动语言检测。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名、专有名词、行话）。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳的生成。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | 可选。配置说话人分离（diarization）。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | 可选。待通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会将音频输入与该文本对照评估，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | 可选。配置转写模式。支持的取值：`VERBATIM`、`SMART`。若未指定，默认为 `VERBATIM` 转写。在 `SMART` 模式下，模型会执行去除不流畅表达（去除填充词、重复与起句失误）、轻度语法清理、自动排版（段落、项目符号、编号列表）以及少量用户编辑（行内自我纠正）。时间戳与说话人分离与 `SMART` 模式不兼容。可选值： `MODE_UNSPECIFIED`：未指定转写模式。 `VERBATIM`：逐字转写模式。 `SMART`：智能转写模式。 |
| `config.bidiGenerateContentSetup.systemInstruction` | [`Content`](/api-reference/generate-content#Resource:Content) | 否 | 可选。用户为模型提供的系统指令。注意：parts 中只应使用文本，且每个 part 的内容会成为独立段落。 |
| `config.bidiGenerateContentSetup.tools` | [`Tool`](/api-reference/generate-content#Resource:Tool) `array` | 否 | 可选。模型可用于生成下一个响应的 `Tools` 列表。一个 [`Tool`](/api-reference/generate-content#Resource:Tool) 是一段代码，使系统能够在模型知识与范围之外，与外部系统交互以执行某个动作或一组动作。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig` | `RealtimeInputConfig` | 否 | 可选。配置实时输入的处理方式。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection` | `AutomaticActivityDetection` | 否 | 可选。若未设置，默认启用自动活动检测。若禁用自动语音检测，客户端必须发送活动信号。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.disabled` | `boolean` | 否 | 可选。若启用（默认），检测到的语音与文本输入都算作活动。若禁用，客户端必须发送活动信号。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.startOfSpeechSensitivity` | `string enum` | 否 | 可选。决定语音被检测到的可能性高低。可选值： `START_SENSITIVITY_UNSPECIFIED`：默认为 START_SENSITIVITY_HIGH。 `START_SENSITIVITY_HIGH`：自动检测会更频繁地检测到语音开始。 `START_SENSITIVITY_LOW`：自动检测会更少地检测到语音开始。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.prefixPaddingMs` | `integer` | 否 | 可选。在检测到语音之前要纳入的音频时长（毫秒）。这个回看窗口可确保模型捕获完整的语音起始部分，包括可能在语音活动检测触发之前就已开始的第一个音节。取值过小可能导致词首被截断。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.endOfSpeechSensitivity` | `string enum` | 否 | 可选。决定检测到的语音被判定为结束的可能性高低。可选值： `END_SENSITIVITY_UNSPECIFIED`：默认为 END_SENSITIVITY_HIGH。 `END_SENSITIVITY_HIGH`：自动检测会更频繁地结束语音。 `END_SENSITIVITY_LOW`：自动检测会更少地结束语音。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.silenceDurationMs` | `integer` | 否 | 可选。判定语音结束之前，检测到的非语音（例如静音）需持续的时间。该值越大，语音间隙可以越长而不会中断用户的活动，但会增加模型的延迟。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.activityHandling` | `ActivityHandling` | 否 | 可选。定义活动带来的效果。可选值： `ACTIVITY_HANDLING_UNSPECIFIED`：若未指定，默认行为为 `START_OF_ACTIVITY_INTERRUPTS`。 `START_OF_ACTIVITY_INTERRUPTS`：若为 true，活动开始会打断模型的响应（也称为「barge in」）。模型当前的响应会在打断的瞬间被截断。这是默认行为。 `NO_INTERRUPTION`：模型的响应不会被打断。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.turnCoverage` | `string enum` | 否 | 可选。定义哪些输入被计入用户的轮次。可选值： `TURN_COVERAGE_UNSPECIFIED`：若未指定，将根据模型选择默认行为。例如对于 Gemini 2.5，默认是 `TURN_INCLUDES_ONLY_ACTIVITY`，而对于 Gemini 3.1 及以后版本，默认是 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`。 `TURN_INCLUDES_ONLY_ACTIVITY`：包含自上一轮以来的活动，但不包含无活动时段（例如音频流上的静音）。 `TURN_INCLUDES_ALL_INPUT`：包含自上一轮以来的所有实时输入，也包括无活动时段（例如音频流上的静音）。 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`：包含自上一轮以来的音频活动以及全部视频。在自动活动检测下，音频活动指说话，不包含静音。 |
| `config.bidiGenerateContentSetup.realtimeInputConfig.interimTranscriptTimestampEnabled` | `boolean` | 否 | 可选。配置临时转写文本的时间戳。 |
| `config.bidiGenerateContentSetup.sessionResumption` | `SessionResumptionConfig` | 否 | 可选。配置会话恢复机制。若包含该字段，服务器将发送 `SessionResumptionUpdate` 消息。 |
| `config.bidiGenerateContentSetup.sessionResumption.handle` | `string` | 否 | 上一次会话的句柄。若不存在，则创建新会话。会话句柄来自此前连接中的 `SessionResumptionUpdate.token` 值。 |
| `config.bidiGenerateContentSetup.contextWindowCompression` | `ContextWindowCompressionConfig` | 否 | 可选。配置上下文窗口压缩机制。若包含该字段，当上下文超过所配置的长度时，服务器会自动缩减上下文大小。 |
| `config.bidiGenerateContentSetup.contextWindowCompression.compressionMechanism` | `Union type` | 否 | 所使用的上下文窗口压缩机制。联合字段 `compressionMechanism` 只能取以下值之一： |
| `config.bidiGenerateContentSetup.contextWindowCompression.compressionMechanism.slidingWindow` | `SlidingWindow` | 否 | 滑动窗口机制。 |
| `config.bidiGenerateContentSetup.contextWindowCompression.compressionMechanism.slidingWindow.targetTokens` | `string` | 否 | 希望保留的目标 token 数。默认值为 trigger_tokens/2。丢弃上下文窗口的一部分会导致临时性的延迟上升，因此该值应经过校准，以避免频繁的压缩操作。 |
| `config.bidiGenerateContentSetup.contextWindowCompression.triggerTokens` | `string` | 否 | 触发上下文窗口压缩所需的 token 数（在运行某一轮之前计入）。这可用于在质量与延迟之间权衡，因为较短的上下文窗口可能带来更快的模型响应。不过任何压缩操作都会造成临时性的延迟上升，因此不应频繁触发。若未设置，默认为模型上下文窗口上限的 80%，从而为下一次用户请求/模型响应留出 20%。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription` | `AudioTranscriptionConfig` | 否 | 可选。若设置，则启用语音输入的转写。若已配置，转写结果会与输入音频的语言保持一致。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中可能出现哪些语言。若省略或为空，则默认为自动语言检测。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名、专有名词、行话）。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳的生成。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.diarization` | `boolean` | 否 | 可选。配置说话人分离（diarization）。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.sourceText` | `string` | 否 | 可选。待通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会将音频输入与该文本对照评估，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `config.bidiGenerateContentSetup.inputAudioTranscription.mode` | `string enum` | 否 | 可选。配置转写模式。支持的取值：`VERBATIM`、`SMART`。若未指定，默认为 `VERBATIM` 转写。在 `SMART` 模式下，模型会执行去除不流畅表达（去除填充词、重复与起句失误）、轻度语法清理、自动排版（段落、项目符号、编号列表）以及少量用户编辑（行内自我纠正）。时间戳与说话人分离与 `SMART` 模式不兼容。可选值： `MODE_UNSPECIFIED`：未指定转写模式。 `VERBATIM`：逐字转写模式。 `SMART`：智能转写模式。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription` | `AudioTranscriptionConfig` | 否 | 可选。若设置，则启用模型音频输出的转写。若已配置，转写结果会与为输出音频指定的语言代码保持一致。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.languageCodes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中可能出现哪些语言。若省略或为空，则默认为自动语言检测。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.customVocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语（产品名、专有名词、行话）。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.wordTimestamp` | `boolean` | 否 | 可选。配置词级时间戳的生成。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.diarization` | `boolean` | 否 | 可选。配置说话人分离（diarization）。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.sourceText` | `string` | 否 | 可选。待通过语音指令编辑或改写的源文本。在 `SMART` 模式下提供时，模型会将音频输入与该文本对照评估，并在候选响应中输出完整的替换文本，而不是在其后追加。 |
| `config.bidiGenerateContentSetup.outputAudioTranscription.mode` | `string enum` | 否 | 可选。配置转写模式。支持的取值：`VERBATIM`、`SMART`。若未指定，默认为 `VERBATIM` 转写。在 `SMART` 模式下，模型会执行去除不流畅表达（去除填充词、重复与起句失误）、轻度语法清理、自动排版（段落、项目符号、编号列表）以及少量用户编辑（行内自我纠正）。时间戳与说话人分离与 `SMART` 模式不兼容。可选值： `MODE_UNSPECIFIED`：未指定转写模式。 `VERBATIM`：逐字转写模式。 `SMART`：智能转写模式。 |
| `config.bidiGenerateContentSetup.proactivity` | `ProactivityConfig` | 否 | 可选。配置模型的主动（proactivity）行为。这允许模型主动回应输入，并忽略无关输入。 |
| `config.bidiGenerateContentSetup.proactivity.proactiveAudio` | `boolean` | 否 | 可选。若启用，模型可以拒绝对最近一条 prompt 作出响应。例如这可以让模型忽略不相关的语音，或在用户尚未提出请求时保持沉默。 |
| `config.bidiGenerateContentSetup.proactivity.proactiveVideo` | `boolean` | 否 | 可选。若启用，系统可能会在每收到一张图像时触发生成。这要求 `proactive_audio` 已启用。生成频率取决于传入图像的频率，可能导致成本显著上升。 |
| `config.bidiGenerateContentSetup.historyConfig` | `HistoryConfig` | 否 | 可选。配置客户端与服务器之间的历史交换方式。 |
| `config.bidiGenerateContentSetup.historyConfig.initialHistoryInClientContent` | `boolean` | 否 | 可选。若为 true，在发送 `setup_complete` 之后，服务器会等待，并先处理 `client_content` 消息，直到 `turn_complete` 为 `true`。这段初始历史不会触发模型调用，且可以以 `MODEL` 角色结束。在 `turn_complete` 为 `true` 之后，客户端即可通过 `realtime_input` 开始实时对话。 |
| `config.bidiGenerateContentSetup.labels` | `object` | 否 | 可选。为该请求设置带用户自定义元数据的标签。可选。标签必须遵循标准的统一 Cloud 标签要求：- 标签键必须以字母开头。- 标签键与取值长度不得超过 63 个字符（Unicode 码点），且只能包含小写字母、数字字符、下划线与短横线。- 允许使用国际字符。用法：- 来自聚合方的安全标识符：使用键 `safety_identifier`（例如 `{"safety_identifier": "user_session_123"}`） |
| `name` | `string` | 否 | 仅用于输出。标识符。令牌本身。 |
| `expireTime` | `string` | 否 | 可选。仅用于输入。不可变。一个可选的时间点，超过该时间后，使用该令牌的 BidiGenerateContent 会话中的消息将被拒绝。（Gemini 可能会在该时间之后提前关闭会话。）若未设置，默认为未来 30 分钟。若设置，该值必须小于未来 20 小时。 |
| `newSessionExpireTime` | `string` | 否 | 可选。仅用于输入。不可变。超过该时间后，使用由该请求生成的令牌新建的 Live API 会话将被拒绝。若未设置，默认为未来 60 秒。若设置，该值必须小于未来 20 小时。 |
| `uses` | `integer` | 否 | 可选。仅用于输入。不可变。该令牌可被使用的次数。若该值为 0，则不施加限制。恢复 Live API 会话不算作一次使用。若未指定，默认为 1。 |
| `fieldMask` | `string` | 否 | 可选。仅用于输入。不可变。若 field_mask 为空且不存在 `bidi_generate_content_setup`，则有效的 `BidiGenerateContentSetup` 消息取自 Live API 连接。若 field_mask 为空且*存在* `bidi_generate_content_setup`，则有效的 `BidiGenerateContentSetup` 消息完全取自本请求中的 `bidi_generate_content_setup`，Live API 连接中的 setup 消息会被忽略。若 field_mask 不为空，则 `bidi_generate_content_setup` 中对应的字段将覆盖 Live API 连接中 setup 消息的相应字段。 |
