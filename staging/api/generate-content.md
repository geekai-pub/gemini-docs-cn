---
title: 生成内容
description: 
updated: 2026-12-11
---

The Gemini API supports content generation with images, audio, code, tools, and more. For details on each of these features, read on and check out the task-focused sample code, or read the comprehensive guides.

*  [Text generation](/docs/text-generation)
*  [Vision](/docs/image-understanding)
*  [Audio](/docs/audio)
*  [Embeddings](/docs/embeddings)
*  [Long context](/docs/long-context)
*  [Code execution](/docs/code-execution)
*  [JSON Mode](/docs/structured-output)
*  [Function calling](/docs/function-calling)
*  [System instructions](/docs/text-generation#system-instructions)

## Methods  


| Method | HTTP request |
| --- | --- |
| [Generating content](/api-reference/generate-content/generate-content) | `POST``/v1beta/models/{model}:generateContent` Generates a model response given an input [`GenerateContentRequest`](/api-reference/generate-content/generate-content#request-body). |
| [Streaming generated content](/api-reference/generate-content/stream-generate-content) | `POST``/v1beta/models/{model}:streamGenerateContent` Generates a [streamed response](/docs/text-generation#streaming-responses) from the model given an input [`GenerateContentRequest`](/api-reference/generate-content/stream-generate-content#request-body). |
| [Creating an ephemeral auth token](/api-reference/generate-content/create-token) | `POST``/v1beta/auth_tokens` Creates a token that can be used to constrain the behavior of a BidiGenerateContent session. |


## Data Models  

### GenerateContentResponse  

Response from the model supporting multiple candidate responses.

Safety ratings and content filtering are reported for both
prompt in `GenerateContentResponse.prompt_feedback` and for each candidate
in `finish_reason` and in `safety_ratings`. The API:

-  Returns either all requested candidates or none of them

-  Returns no candidates at all only if there was something wrong with the
   prompt (check `prompt_feedback`)

-  Reports feedback on each candidate in `finish_reason` and
   `safety_ratings`.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `candidates` | [`Candidate`](/api-reference/generate-content#Resource:Candidate) `array` | 否 | Candidate responses from the model. |
| `promptFeedback` | `PromptFeedback` | 否 | Returns the prompt's feedback related to the content filters. |
| `promptFeedback.blockReason` | `string enum` | 否 | Optional. If set, the prompt was blocked and no candidates are returned. Rephrase the prompt. 可选值： `BLOCK_REASON_UNSPECIFIED`: Default value. This value is unused. `SAFETY`: Prompt was blocked due to safety reasons. Inspect `safety_ratings` to understand which safety category blocked it. `OTHER`: Prompt was blocked due to unknown reasons. `BLOCKLIST`: Prompt was blocked due to the terms which are included from the terminology blocklist. `PROHIBITED_CONTENT`: Prompt was blocked due to prohibited content. `IMAGE_SAFETY`: Candidates blocked due to unsafe image generation content. |
| `promptFeedback.safetyRatings` | [`SafetyRating`](/api-reference/generate-content#Resource:SafetyRating) `array` | 否 | Ratings for safety of the prompt. There is at most one rating per category. |
| `usageMetadata` | `UsageMetadata` | 否 | Output only. Metadata on the generation requests' token usage. |
| `usageMetadata.promptTokenCount` | `integer` | 否 | Number of tokens in the prompt. When `cached_content` is set, this is still the total effective prompt size meaning this includes the number of tokens in the cached content. |
| `usageMetadata.cachedContentTokenCount` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content) |
| `usageMetadata.candidatesTokenCount` | `integer` | 否 | Total number of tokens across all the generated response candidates. |
| `usageMetadata.toolUsePromptTokenCount` | `integer` | 否 | Output only. Number of tokens present in tool-use prompt(s). |
| `usageMetadata.thoughtsTokenCount` | `integer` | 否 | Output only. Number of tokens of thoughts for thinking models. |
| `usageMetadata.totalTokenCount` | `integer` | 否 | Total token count for the generation request (prompt + tool-use prompt + thoughts + response candidates). |
| `usageMetadata.promptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | Output only. List of modalities that were processed in the request input. |
| `usageMetadata.cacheTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | Output only. List of modalities of the cached content in the request input. |
| `usageMetadata.candidatesTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | Output only. List of modalities that were returned in the response. |
| `usageMetadata.toolUsePromptTokensDetails` | [`ModalityTokenCount`](/api-reference/generate-content#Resource:ModalityTokenCount) `array` | 否 | Output only. List of modalities that were processed for tool-use request inputs. |
| `usageMetadata.serviceTier` | [`ServiceTier`](/api-reference/generate-content#Resource:ServiceTier) | 否 | Output only. Service tier of the request. 可选值： `unspecified`: Default service tier, which is standard. `standard`: Standard service tier. `flex`: Flex service tier. `priority`: Priority service tier. |
| `modelVersion` | `string` | 否 | Output only. The model version used to generate the response. |
| `responseId` | `string` | 否 | Output only. response_id is used to identify each response. |
| `modelStatus` | `ModelStatus` | 否 | Output only. The current model status of this model. |
| `modelStatus.modelStage` | `ModelStage` | 否 | The stage of the underlying model. 可选值： `MODEL_STAGE_UNSPECIFIED`: Unspecified model stage. `EXPERIMENTAL`: Models in this stage are for experimental purposes only. `PREVIEW`: Models in this stage are more mature than experimental models. `STABLE`: Models in this stage are considered stable and ready for production use. `LEGACY`: If the model is on this stage, it means that this model is on the path to deprecation in near future. Only existing customers can use this model. `RETIRED`: Models in this stage are retired. These models cannot be used. |
| `modelStatus.retirementTime` | `string` | 否 | The time at which the model will be retired. |
| `modelStatus.message` | `string` | 否 | A message explaining the model status. |


### Candidate  

A response candidate generated from the model.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 否 | Output only. Index of the candidate in the list of response candidates. |
| `content` | [`Content`](/api-reference/generate-content#Resource:Content) | 否 | Output only. Generated content returned from the model. |
| `finishReason` | `string enum` | 否 | Optional. Output only. The reason why the model stopped generating tokens. If empty, the model has not stopped generating tokens. 可选值： `FINISH_REASON_UNSPECIFIED`: Default value. This value is unused. `STOP`: Natural stop point of the model or provided stop sequence. `MAX_TOKENS`: The maximum number of tokens as specified in the request was reached. `SAFETY`: The response candidate content was flagged for safety reasons. `RECITATION`: The response candidate content was flagged for recitation reasons. `LANGUAGE`: The response candidate content was flagged for using an unsupported language. `OTHER`: Unknown reason. `BLOCKLIST`: Token generation stopped because the content contains forbidden terms. `PROHIBITED_CONTENT`: Token generation stopped for potentially containing prohibited content. `SPII`: Token generation stopped because the content potentially contains Sensitive Personally Identifiable Information (SPII). `MALFORMED_FUNCTION_CALL`: The function call generated by the model is invalid. `IMAGE_SAFETY`: Token generation stopped because generated images contain safety violations. `IMAGE_PROHIBITED_CONTENT`: Image generation stopped because generated images has other prohibited content. `IMAGE_OTHER`: Image generation stopped because of other miscellaneous issue. `NO_IMAGE`: The model was expected to generate an image, but none was generated. `IMAGE_RECITATION`: Image generation stopped due to recitation. `UNEXPECTED_TOOL_CALL`: Model generated a tool call but no tools were enabled in the request. `TOO_MANY_TOOL_CALLS`: Model called too many tools consecutively, thus the system exited execution. `MISSING_THOUGHT_SIGNATURE`: Request has at least one thought signature missing. `MALFORMED_RESPONSE`: Finished due to malformed response. `ESCALATION`: Request was filtered by an escalation rule. `PUP_LIMITED_DISABLED`: Indicates that token generation stopped because the user account is limited or disabled due to Prohibited Use Policy (PUP) violations. `CONTINUATION`: Token generation was stopped because the response reached the per-request token limit, but generation is not yet complete. The model response can be continued via a subsequent request using the returned `continuation_token`. Note, the `max_output_tokens` is cumulative across continuation hops and must be monotonically increased or omitted. |
| `finishMessage` | `string` | 否 | Optional. Output only. Details the reason why the model stopped generating tokens. This is populated only when `finish_reason` is set. |
| `safetyRatings` | [`SafetyRating`](/api-reference/generate-content#Resource:SafetyRating) `array` | 否 | List of ratings for the safety of a response candidate. There is at most one rating per category. |
| `citationMetadata` | [`CitationMetadata`](/api-reference/generate-content#Resource:CitationMetadata) | 否 | Output only. Citation information for model-generated candidate. This field may be populated with recitation information for any text included in the `content`. These are passages that are "recited" from copyrighted material in the foundational LLM's training data. |
| `tokenCount` | `integer` | 否 | Output only. Token count for this candidate. |
| `groundingAttributions` | `GroundingAttribution array` | 否 | Output only. Attribution information for sources that contributed to a grounded answer. This field is populated for `GenerateAnswer` calls. |
| `groundingAttributions.sourceId` | `AttributionSourceId` | 否 | Output only. Identifier for the source contributing to this attribution. |
| `groundingAttributions.sourceId.source` | `Union type` | 否 | Union field `source` can be only one of the following: |
| `groundingAttributions.sourceId.source.groundingPassage` | `GroundingPassageId` | 否 | Identifier for an inline passage. |
| `groundingAttributions.sourceId.source.groundingPassage.passageId` | `string` | 否 | Output only. ID of the passage matching the `GenerateAnswerRequest`'s `GroundingPassage.id`. |
| `groundingAttributions.sourceId.source.groundingPassage.partIndex` | `integer` | 否 | Output only. Index of the part within the `GenerateAnswerRequest`'s `GroundingPassage.content`. |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk` | `SemanticRetrieverChunk` | 否 | Identifier for a `Chunk` fetched via Semantic Retriever. |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.source` | `string` | 否 | Output only. Name of the source matching the request's `SemanticRetrieverConfig.source`. Example: `corpora/123` or `corpora/123/documents/abc` |
| `groundingAttributions.sourceId.source.semanticRetrieverChunk.chunk` | `string` | 否 | Output only. Name of the `Chunk` containing the attributed text. Example: `corpora/123/documents/abc/chunks/xyz` |
| `groundingAttributions.content` | [`Content`](/api-reference/generate-content#Resource:Content) | 否 | Grounding source content that makes up this attribution. |
| `groundingMetadata` | `GroundingMetadata` | 否 | Output only. Grounding metadata for the candidate. This field is populated for `GenerateContent` calls. |
| `groundingMetadata.searchEntryPoint` | `SearchEntryPoint` | 否 | Optional. Google search entry for the following-up web searches. |
| `groundingMetadata.searchEntryPoint.renderedContent` | `string` | 否 | Optional. Web content snippet that can be embedded in a web page or an app webview. |
| `groundingMetadata.searchEntryPoint.sdkBlob` | `string` | 否 | Optional. Base64 encoded JSON representing array of tuple. |
| `groundingMetadata.groundingChunks` | `GroundingChunk array` | 否 | List of supporting references retrieved from specified grounding source. When streaming, this only contains the grounding chunks that have not been included in the grounding metadata of previous responses. |
| `groundingMetadata.groundingChunks.chunkType` | `Union type` | 否 | Chunk type. Union field `chunkType` can be only one of the following: |
| `groundingMetadata.groundingChunks.chunkType.web` | `Web` | 否 | Grounding chunk from the web. |
| `groundingMetadata.groundingChunks.chunkType.web.uri` | `string` | 否 | Output only. URI reference of the chunk. |
| `groundingMetadata.groundingChunks.chunkType.web.title` | `string` | 否 | Output only. Title of the chunk. |
| `groundingMetadata.groundingChunks.chunkType.image` | `Image` | 否 | Optional. Grounding chunk from image search. |
| `groundingMetadata.groundingChunks.chunkType.image.sourceUri` | `string` | 否 | The web page URI for attribution. |
| `groundingMetadata.groundingChunks.chunkType.image.imageUri` | `string` | 否 | The image asset URL. |
| `groundingMetadata.groundingChunks.chunkType.image.title` | `string` | 否 | The title of the web page that the image is from. |
| `groundingMetadata.groundingChunks.chunkType.image.domain` | `string` | 否 | The root domain of the web page that the image is from, e.g. "example.com". |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext` | `RetrievedContext` | 否 | Optional. Grounding chunk from context retrieved by the file search tool. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.uri` | `string` | 否 | Optional. URI reference of the semantic retrieval document. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.title` | `string` | 否 | Optional. Title of the document. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.text` | `string` | 否 | Optional. Text of the chunk. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.fileSearchStore` | `string` | 否 | Optional. Name of the `FileSearchStore` containing the document. Example: `fileSearchStores/123` |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata` | `GroundingChunkCustomMetadata array` | 否 | Optional. User-provided metadata about the retrieved context. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value` | `Union type` | 否 | The value of the metadata. Can be a string, a list of strings, or a number. Union field `value` can be only one of the following: |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringValue` | `string` | 否 | Optional. The string value of the metadata. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue` | `GroundingChunkStringList` | 否 | Optional. A list of string values for the metadata. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.stringListValue.values` | `string array` | 否 | The string values of the list. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.value.numericValue` | `number` | 否 | Optional. The numeric value of the metadata. The expected range for this value depends on the specific `key` used. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.customMetadata.key` | `string` | 否 | The key of the metadata. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.pageNumber` | `integer` | 否 | Optional. Page number of the retrieved context, if applicable. |
| `groundingMetadata.groundingChunks.chunkType.retrievedContext.mediaId` | `string` | 否 | Optional. The media blob resource name for multimodal file search results. Format: fileSearchStores/{file_search_store_id}/media/{blob_id} |
| `groundingMetadata.groundingChunks.chunkType.maps` | `Maps` | 否 | Optional. Grounding chunk from Google Maps. |
| `groundingMetadata.groundingChunks.chunkType.maps.uri` | `string` | 否 | URI reference of the place. |
| `groundingMetadata.groundingChunks.chunkType.maps.title` | `string` | 否 | Title of the place. |
| `groundingMetadata.groundingChunks.chunkType.maps.text` | `string` | 否 | Text description of the place answer. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeId` | `string` | 否 | The ID of the place, in `places/{place_id}` format. A user can use this ID to look up that place. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources` | `PlaceAnswerSources` | 否 | Sources that provide answers about the features of a given place in Google Maps. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.reviewId` | `string` | 否 | The ID of the review snippet. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.googleMapsUri` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `groundingMetadata.groundingChunks.chunkType.maps.placeAnswerSources.reviewSnippets.title` | `string` | 否 | Title of the review. |
| `groundingMetadata.groundingSupports` | `GoogleAiGenerativelanguageV1betaGroundingSupport array` | 否 | List of grounding support. |
| `groundingMetadata.groundingSupports.segment` | `GoogleAiGenerativelanguageV1betaSegment` | 否 | Segment of the content this support belongs to. |
| `groundingMetadata.groundingSupports.segment.partIndex` | `integer` | 否 | The index of a Part object within its parent Content object. |
| `groundingMetadata.groundingSupports.segment.startIndex` | `integer` | 否 | Start index in the given Part, measured in bytes. Offset from the start of the Part, inclusive, starting at zero. |
| `groundingMetadata.groundingSupports.segment.endIndex` | `integer` | 否 | End index in the given Part, measured in bytes. Offset from the start of the Part, exclusive, starting at zero. |
| `groundingMetadata.groundingSupports.segment.text` | `string` | 否 | The text corresponding to the segment from the response. |
| `groundingMetadata.groundingSupports.groundingChunkIndices` | `integer array` | 否 | Optional. A list of indices (into 'grounding_chunk' in `response.candidate.grounding_metadata`) specifying the citations associated with the claim. For instance [1,3,4] means that grounding_chunk[1], grounding_chunk[3], grounding_chunk[4] are the retrieved content attributed to the claim. If the response is streaming, the grounding_chunk_indices refer to the indices across all responses. It is the client's responsibility to accumulate the grounding chunks from all responses (while maintaining the same order). |
| `groundingMetadata.groundingSupports.confidenceScores` | `number array` | 否 | Optional. Confidence score of the support references. Ranges from 0 to 1. 1 is the most confident. This list must have the same size as the grounding_chunk_indices. |
| `groundingMetadata.groundingSupports.renderedParts` | `integer array` | 否 | Output only. Indices into the `parts` field of the candidate's content. These indices specify which rendered parts are associated with this support source. |
| `groundingMetadata.retrievalMetadata` | `RetrievalMetadata` | 否 | Metadata related to retrieval in the grounding flow. |
| `groundingMetadata.retrievalMetadata.googleSearchDynamicRetrievalScore` | `number` | 否 | Optional. Score indicating how likely information from google search could help answer the prompt. The score is in the range [0, 1], where 0 is the least likely and 1 is the most likely. This score is only populated when google search grounding and dynamic retrieval is enabled. It will be compared to the threshold to determine whether to trigger google search. |
| `groundingMetadata.webSearchQueries` | `string array` | 否 | Web search queries for the following-up web search. |
| `groundingMetadata.imageSearchQueries` | `string array` | 否 | Image search queries used for grounding. |
| `groundingMetadata.googleMapsWidgetContextToken` | `string` | 否 | Optional. Resource name of the Google Maps widget context token that can be used with the PlacesContextElement widget in order to render contextual data. Only populated in the case that grounding with Google Maps is enabled. |
| `avgLogprobs` | `number` | 否 | Output only. Average log probability score of the candidate. |
| `logprobsResult` | `LogprobsResult` | 否 | Output only. Log-likelihood scores for the response tokens and top tokens |
| `logprobsResult.logProbabilitySum` | `number` | 否 | Sum of log probabilities for all tokens. |
| `logprobsResult.topCandidates` | `TopCandidates array` | 否 | Length = total number of decoding steps. |
| `logprobsResult.topCandidates.candidates` | `LogprobsResultCandidate array` | 否 | Sorted by log probability in descending order. |
| `logprobsResult.topCandidates.candidates.token` | `string` | 否 | The candidate’s token string value. |
| `logprobsResult.topCandidates.candidates.tokenId` | `integer` | 否 | The candidate’s token id value. |
| `logprobsResult.topCandidates.candidates.logProbability` | `number` | 否 | The candidate's log probability. |
| `logprobsResult.chosenCandidates` | `LogprobsResultCandidate array` | 否 | Length = total number of decoding steps. The chosen candidates may or may not be in top_candidates. |
| `logprobsResult.chosenCandidates.token` | `string` | 否 | The candidate’s token string value. |
| `logprobsResult.chosenCandidates.tokenId` | `integer` | 否 | The candidate’s token id value. |
| `logprobsResult.chosenCandidates.logProbability` | `number` | 否 | The candidate's log probability. |
| `urlContextMetadata` | `UrlContextMetadata` | 否 | Output only. Metadata related to url context retrieval tool. |
| `urlContextMetadata.urlMetadata` | `UrlMetadata array` | 否 | List of url context. |
| `urlContextMetadata.urlMetadata.retrievedUrl` | `string` | 否 | Retrieved url by the tool. |
| `urlContextMetadata.urlMetadata.urlRetrievalStatus` | `string enum` | 否 | Status of the url retrieval. 可选值： `URL_RETRIEVAL_STATUS_UNSPECIFIED`: Default value. This value is unused. `URL_RETRIEVAL_STATUS_SUCCESS`: Url retrieval is successful. `URL_RETRIEVAL_STATUS_ERROR`: Url retrieval is failed due to error. `URL_RETRIEVAL_STATUS_PAYWALL`: Url retrieval is failed because the content is behind paywall. `URL_RETRIEVAL_STATUS_UNSAFE`: Url retrieval is failed because the content is unsafe. |
| `continuationToken` | `string` | 否 | An optional opaque continuation token returned when `finish_reason` is `CONTINUATION`. Clients can pass this token in a subsequent `GenerateContentRequest` to continue generation. |


### CitationMetadata  

A collection of source attributions for a piece of content.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `citationSources` | `CitationSource array` | 否 | Citations to sources for a specific response. |
| `citationSources.startIndex` | `integer` | 否 | Optional. Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `citationSources.endIndex` | `integer` | 否 | Optional. End of the attributed segment, exclusive. |
| `citationSources.uri` | `string` | 否 | Optional. URI that is attributed as a source for a portion of the text. |
| `citationSources.license` | `string` | 否 | Optional. License for the GitHub project that is attributed as a source for segment. License info is required for code citations. |


### HarmCategory  

**Possible values:**

- `HARM_CATEGORY_UNSPECIFIED`: Category is unspecified.
- `HARM_CATEGORY_HARASSMENT`: **Gemini** - Harassment content.
- `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - Hate speech and content.
- `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - Sexually explicit content.
- `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - Dangerous content.
- `HARM_CATEGORY_JAILBREAK`: **Gemini** - Prompts attempting to bypass or subvert the model's safety guidelines (jailbreak attempts).

### ModalityTokenCount  

Represents token counting info for a single modality.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `modality` | `GenerativeLanguageModality` | 否 | The modality associated with this token count. 可选值： `MODALITY_UNSPECIFIED`: Unspecified modality. `TEXT`: Plain text. `IMAGE`: Image. `VIDEO`: Video. `AUDIO`: Audio. `DOCUMENT`: Document, e.g. PDF. |
| `tokenCount` | `integer` | 否 | Number of tokens. |


### SafetyRating  

Safety rating for a piece of content.

The safety rating contains the category of harm and the
harm probability level in that category for a piece of content.
Content is classified for safety across a number of
harm categories and the probability of the harm classification is included
here.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content#Resource:HarmCategory) | 是 | The category for this rating. 可选值： `HARM_CATEGORY_UNSPECIFIED`: Category is unspecified. `HARM_CATEGORY_HARASSMENT`: **Gemini** - Harassment content. `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - Hate speech and content. `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - Sexually explicit content. `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - Dangerous content. `HARM_CATEGORY_JAILBREAK`: **Gemini** - Prompts attempting to bypass or subvert the model's safety guidelines (jailbreak attempts). |
| `probability` | `string enum` | 是 | The probability of harm for this content. 可选值： `HARM_PROBABILITY_UNSPECIFIED`: Probability is unspecified. `NEGLIGIBLE`: Content has a negligible chance of being unsafe. `LOW`: Content has a low chance of being unsafe. `MEDIUM`: Content has a medium chance of being unsafe. `HIGH`: Content has a high chance of being unsafe. |
| `blocked` | `boolean` | 否 | Was this content blocked because of this rating? |


### SafetySetting  

Safety setting, affecting the safety-blocking behavior.

Passing a safety setting for a category changes the allowed probability that
content is blocked.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | [`HarmCategory`](/api-reference/generate-content#Resource:HarmCategory) | 是 | The category for this setting. 可选值： `HARM_CATEGORY_UNSPECIFIED`: Category is unspecified. `HARM_CATEGORY_HARASSMENT`: **Gemini** - Harassment content. `HARM_CATEGORY_HATE_SPEECH`: **Gemini** - Hate speech and content. `HARM_CATEGORY_SEXUALLY_EXPLICIT`: **Gemini** - Sexually explicit content. `HARM_CATEGORY_DANGEROUS_CONTENT`: **Gemini** - Dangerous content. `HARM_CATEGORY_JAILBREAK`: **Gemini** - Prompts attempting to bypass or subvert the model's safety guidelines (jailbreak attempts). |
| `threshold` | `string enum` | 是 | Controls the probability threshold at which harm is blocked. 可选值： `HARM_BLOCK_THRESHOLD_UNSPECIFIED`: Threshold is unspecified. `BLOCK_LOW_AND_ABOVE`: Content with NEGLIGIBLE will be allowed. `BLOCK_MEDIUM_AND_ABOVE`: Content with NEGLIGIBLE and LOW will be allowed. `BLOCK_ONLY_HIGH`: Content with NEGLIGIBLE, LOW, and MEDIUM will be allowed. `BLOCK_NONE`: All content will be allowed. `OFF`: Turn off the safety filter. |


### ServiceTier  

**Possible values:**

- `unspecified`: Default service tier, which is standard.
- `standard`: Standard service tier.
- `flex`: Flex service tier.
- `priority`: Priority service tier.

### Content  

The base structured datatype containing multi-part content of a message.

A [`Content`](/api-reference/generate-content#Resource:Content) includes a `role` field designating the producer of the [`Content`](/api-reference/generate-content#Resource:Content)
and a `parts` field containing multi-part data that contains the content of
the message turn.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parts` | `Part array` | 否 | Ordered `Parts` that constitute a single message. Parts may have different MIME types. |
| `parts.data` | `Union type` | 否 | Union field `data` can be only one of the following: |
| `parts.data.text` | `string` | 否 | Inline text. |
| `parts.data.inlineData` | `Blob` | 否 | Inline media bytes. |
| `parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples of supported types: - Images: image/png, image/jpeg, image/jpg, image/webp, image/heic, image/heif, image/gif, image/avif - Audio: audio/*, video/audio/s16le, video/audio/wav - Video: video/* - Text: text/plain, text/html, text/css, text/javascript, text/x-typescript, text/csv, text/markdown, text/x-python, text/xml, text/rtf, video/text/timestamp - Applications: application/x-javascript, application/x-typescript, application/x-python-code, application/json, application/x-ipynb+json, application/rtf, application/pdf For additional context, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `parts.data.inlineData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this blob to the model (e.g. "my_blob.png"). Used as the blob reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `parts.data.functionCall` | `FunctionCall` | 否 | A predicted `FunctionCall` returned from the model that contains a string representing the `FunctionDeclaration.name` with the arguments and their values. |
| `parts.data.functionCall.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `parts.data.functionCall.id` | `string` | 否 | Optional. Unique identifier of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `parts.data.functionCall.args` | `object` | 否 | Optional. The function parameters and values in JSON object format. |
| `parts.data.functionResponse` | `FunctionResponse` | 否 | The result output of a `FunctionCall` that contains a string representing the `FunctionDeclaration.name` and a structured JSON object containing any output from the function is used as context to the model. |
| `parts.data.functionResponse.name` | `string` | 是 | The name of the function to call. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 128. |
| `parts.data.functionResponse.response` | `object` | 是 | The function response in JSON object format. Callers can use any keys of their choice that fit the function's syntax to return the function output, e.g. "output", "result", etc. In particular, if the function call failed to execute, the response can have an "error" key to return error details to the model. Multimedia can be included by using a subobject containing a single "$ref" key whose value is the `inline_data.display_name` or `file_data.display_name` of a `FunctionResponsePart` holding the multimedia. See [Multimodal function responses](/docs/function-calling#multimodal). |
| `parts.data.functionResponse.id` | `string` | 否 | Optional. The identifier of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `parts.data.functionResponse.parts` | `FunctionResponsePart array` | 否 | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `parts.data.functionResponse.parts.data` | `Union type` | 否 | The data of the function response part. Union field `data` can be only one of the following: |
| `parts.data.functionResponse.parts.data.inlineData` | `FunctionResponseBlob` | 否 | Inline media bytes. |
| `parts.data.functionResponse.parts.data.inlineData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. Examples: - image/png - image/jpeg If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `parts.data.functionResponse.parts.data.inlineData.data` | `string` | 否 | Raw bytes for media formats. |
| `parts.data.functionResponse.parts.data.inlineData.displayName` | `string` | 否 | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `parts.data.functionResponse.parts.data.fileData` | `FunctionResponseFileData` | 否 | URI based data. |
| `parts.data.functionResponse.parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `parts.data.functionResponse.parts.data.fileData.mimeType` | `string` | 否 | The IANA standard MIME type of the source data. If an unsupported MIME type is provided, an error will be returned. For a complete list of supported types, see [Multimodal function responses](/docs/function-calling#multimodal) and [Supported file formats](/docs/file-input-methods#supported-content-types). |
| `parts.data.functionResponse.parts.data.fileData.displayName` | `string` | 否 | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": "DISPLAY_NAME"}`). |
| `parts.data.functionResponse.parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `parts.data.functionResponse.parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `parts.data.functionResponse.parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `parts.data.functionResponse.parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `parts.data.functionResponse.parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `parts.data.functionResponse.parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `parts.data.functionResponse.parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `parts.data.functionResponse.parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `parts.data.functionResponse.parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `parts.data.functionResponse.parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `parts.data.functionResponse.parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `parts.data.functionResponse.parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `parts.data.functionResponse.parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `parts.data.functionResponse.parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `parts.data.functionResponse.parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `parts.data.functionResponse.parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `parts.data.functionResponse.parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `parts.data.functionResponse.parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `parts.data.functionResponse.willContinue` | `boolean` | 否 | Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. |
| `parts.data.functionResponse.scheduling` | `string enum` | 否 | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. 可选值： `SCHEDULING_UNSPECIFIED`: This value is unused. `SILENT`: Only add the result to the conversation context, do not interrupt or trigger generation. `WHEN_IDLE`: Add the result to the conversation context, and prompt to generate output without interrupting ongoing generation. `INTERRUPT`: Add the result to the conversation context, interrupt ongoing generation and prompt to generate output. |
| `parts.data.fileData` | `FileData` | 否 | URI based data. |
| `parts.data.fileData.fileUri` | `string` | 是 | URI. |
| `parts.data.fileData.mimeType` | `string` | 否 | Optional. The IANA standard MIME type of the source data. |
| `parts.data.fileData.displayName` | `string` | 否 | Optional. Specifies the name used to refer to this file to the model (e.g. "my_file.pdf"). Used as the file reference identifier when `verbalization_mode` is set to `REFERENCE_ONLY`. |
| `parts.data.executableCode` | `ExecutableCode` | 否 | Code generated by the model that is meant to be executed. |
| `parts.data.executableCode.language` | `string enum` | 是 | Programming language of the `code`. 可选值： `LANGUAGE_UNSPECIFIED`: Unspecified language. This value should not be used. `PYTHON`: Python >= 3.10, with numpy and simpy available. Python is the default language. |
| `parts.data.executableCode.code` | `string` | 是 | The code to be executed. |
| `parts.data.executableCode.id` | `string` | 否 | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `parts.data.codeExecutionResult` | `CodeExecutionResult` | 否 | Result of executing the `ExecutableCode`. |
| `parts.data.codeExecutionResult.outcome` | `string enum` | 是 | Outcome of the code execution. 可选值： `OUTCOME_UNSPECIFIED`: Unspecified status. This value should not be used. `OUTCOME_OK`: Code execution completed successfully. `output` contains the stdout, if any. `OUTCOME_FAILED`: Code execution failed. `output` contains the stderr and stdout, if any. `OUTCOME_DEADLINE_EXCEEDED`: Code execution ran for too long, and was cancelled. There may or may not be a partial `output` present. |
| `parts.data.codeExecutionResult.id` | `string` | 否 | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `parts.data.codeExecutionResult.output` | `string` | 否 | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |
| `parts.data.toolCall` | `ToolCall` | 否 | Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `parts.data.toolCall.toolType` | `ToolType` | 是 | The type of tool that was called. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `parts.data.toolCall.id` | `string` | 否 | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `parts.data.toolCall.toolName` | `string` | 否 | Optional. The name of the tool that was called. |
| `parts.data.toolCall.args` | `object` | 否 | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `parts.data.toolResponse` | `ToolResponse` | 否 | The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `parts.data.toolResponse.toolType` | `ToolType` | 是 | The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. 可选值： `TOOL_TYPE_UNSPECIFIED`: Unspecified tool type. `GOOGLE_SEARCH_WEB`: Google search tool, maps to Tool.google_search.search_types.web_search. `GOOGLE_SEARCH_IMAGE`: Image search tool, maps to Tool.google_search.search_types.image_search. `URL_CONTEXT`: URL context tool, maps to Tool.url_context. `GOOGLE_MAPS`: Google maps tool, maps to Tool.google_maps. `FILE_SEARCH`: File search tool, maps to Tool.file_search. `MEDIA_PROCESSING`: Media processing tool types (e.g. video, audio, etc.), maps to invisible tools used for multimodal understanding like GOOGLE_UNDERSTANDING_VIDEO. |
| `parts.data.toolResponse.id` | `string` | 否 | Optional. The identifier of the tool call this response is for. |
| `parts.data.toolResponse.response` | `object` | 否 | Optional. The tool response. |
| `parts.metadata` | `Union type` | 否 | Controls extra preprocessing of data. Set this when `inline_data` or `file_data` is present to configure per-part static media preprocessing. Union field `metadata` can be only one of the following: |
| `parts.metadata.videoMetadata` | `VideoMetadata` | 否 | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |
| `parts.metadata.videoMetadata.startOffset` | `string` | 否 | Optional. The start offset of the video. |
| `parts.metadata.videoMetadata.endOffset` | `string` | 否 | Optional. The end offset of the video. |
| `parts.metadata.videoMetadata.fps` | `number` | 否 | Optional. The frame rate of the video sent to the model. If not specified, the default value will be 1.0. The fps range is (0.0, 24.0]. |
| `parts.metadata.videoMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [FRAMES, AUDIO]. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `FRAMES`: Extract video frames. `AUDIO`: Extract audio track. `TRANSCRIPT`: Extract audio transcript. |
| `parts.metadata.documentMetadata` | `DocumentMetadata` | 否 | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `parts.metadata.documentMetadata.startPage` | `integer` | 否 | Optional. 1-indexed inclusive start page. |
| `parts.metadata.documentMetadata.endPage` | `integer` | 否 | Optional. 1-indexed inclusive end page. |
| `parts.metadata.documentMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [PAGE_IMAGE] when DocumentMetadata is set. When DocumentMetadata is not set, default document processing is used (for example, page images for PDFs). 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `PAGE_IMAGE`: Rendered page images. `PAGE_TEXT`: Extracted page text. |
| `parts.metadata.spreadsheetMetadata` | `SpreadsheetMetadata` | 否 | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `parts.metadata.spreadsheetMetadata.visibleCells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `parts.metadata.spreadsheetMetadata.sheetIndex` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `parts.metadata.spreadsheetMetadata.contentLayers` | `string enum array` | 否 | Optional. Content layers to return. If empty, defaults to [DATA, FORMULAS] when SpreadsheetMetadata is set. 可选值： `CONTENT_LAYER_UNSPECIFIED`: Default value. `DATA`: Cell values, merges, and formats. `FORMULAS`: Formula expressions and their computed results. `VISUAL`: A rendered image of the sheet. |
| `parts.metadata.audioMetadata` | `AudioMetadata` | 否 | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `parts.metadata.audioMetadata.startOffset` | `string` | 否 | Optional. The start offset of the audio, relative to the start of the audio stream. |
| `parts.metadata.audioMetadata.endOffset` | `string` | 否 | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `parts.thought` | `boolean` | 否 | Optional. Indicates if the part is thought from the model. |
| `parts.thoughtSignature` | `string` | 否 | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `parts.partMetadata` | `object` | 否 | Custom metadata associated with the Part. Agents using genai.Part as content representation may need to keep track of the additional information. For example it can be name of a file/source from which the Part originates or a way to multiplex multiple Part streams. |
| `parts.mediaResolution` | `MediaResolution` | 否 | Optional. Media resolution for the input media. |
| `parts.mediaResolution.value` | `Union type` | 否 | The media resolution level. Union field `value` can be only one of the following: |
| `parts.mediaResolution.value.level` | `string enum` | 否 | The tokenization quality used for given media. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low. `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium. `MEDIA_RESOLUTION_HIGH`: Media resolution set to high. `MEDIA_RESOLUTION_ULTRA_HIGH`: Media resolution set to ultra high. |
| `parts.mediaProcessing` | `string enum` | 否 | Optional. How the model processes this part's media for understanding. Only meaningful for video parts (`inline_data` or `file_data` with video mime). Non-video parts ignore this field. 可选值： `MEDIA_PROCESSING_UNSPECIFIED`: Defaults to model-specific processing. `STATIC`: Fixed-rate frame extraction. All frames placed in context. `AGENTIC`: Model-driven dynamic navigation. Recommended for most use cases. |
| `parts.audioTranscription` | `AudioTranscription` | 否 | Optional. Audio (input or output) transcription. This is only set when this Part contains audio data. |
| `parts.audioTranscription.text` | `string` | 是 | The transcription text of this audio segment. |
| `parts.audioTranscription.speakerLabel` | `string` | 否 | Optional. A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2"). Present when diarization is set. |
| `parts.audioTranscription.words` | `WordInfo array` | 否 | Optional. Detailed word-level transcriptions and timing details. Present when word_timestamp is set. |
| `parts.audioTranscription.words.word` | `string` | 是 | Transcript of the word. |
| `parts.audioTranscription.words.startOffset` | `string` | 否 | Optional. Start offset in time of the word relative to the start of the audio. |
| `parts.audioTranscription.words.endOffset` | `string` | 否 | Optional. End offset in time of the word relative to the start of the audio. |
| `parts.audioTranscription.languageCode` | `string` | 否 | Optional. Represents the [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) language code of the detected language for this audio segment (e.g. "en", "es"). Populated automatically in `VERBATIM` transcription mode. |
| `parts.speechMetadata` | `SpeechMetadata` | 否 | Optional. Metadata applied to text parts to customize how they should be spoken or synthesized, such as specifying speaker identity or speaking style. |
| `parts.speechMetadata.speaker` | `string` | 否 | Optional. Optional speaker name for multi-speaker synthesis. |
| `parts.speechMetadata.style` | `string` | 否 | Optional. Optional style instruction for the speech synthesis. |
| `parts.imageMetadata` | `ImageMetadata` | 否 | Optional. Metadata describing how the model uses an input image. Only valid on parts that contain an image. |
| `parts.imageMetadata.referenceType` | `string enum` | 否 | Optional. How the model uses this image. 可选值： `REFERENCE_TYPE_UNSPECIFIED`: Default value. No masked-editing role is assigned to the image. `BASE_IMAGE`: The image to edit; the mask is applied to it. At most one per turn. If no image is marked, the model selects the image to edit. `MASK`: A mask over the base image. White pixels mark the area to edit. Exactly one per masked edit; must match the base image's size. |
| `role` | `string` | 否 | Optional. The producer of the content. Must be either 'user' or 'model'. Useful to set for multi-turn conversations, otherwise can be left blank or unset. |


### Environment  

An execution environment for an agent.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Output only. The ID of the environment. |
| `sources` | `Source array` | 否 | Sources to be mounted into the environment. |
| `sources.type` | `string enum` | 否 | 可选值： `TYPE_UNSPECIFIED` `GCS`: A Cloud Storage bucket. `INLINE`: Inline content. `REPOSITORY`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `sources.source` | `string` | 否 | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `sources.target` | `string` | 否 | Where the source should appear in the environment. |
| `sources.content` | `string` | 否 | The inline content if `type` is `INLINE`. |
| `sources.encoding` | `string` | 否 | Optional encoding for inline content (e.g. `base64`). |
| `created` | `string` | 否 | Output only. The time at which the environment was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `updated` | `string` | 否 | Output only. The time at which the environment was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `lastAccessed` | `string` | 否 | Output only. The time at which the environment was last accessed in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `status` | `string enum` | 否 | Output only. The status of the environment container. 可选值： `STATUS_UNSPECIFIED`: Output only. The status of the environment container. `ACTIVE`: Output only. The status of the environment container. `EXPIRED`: Output only. The status of the environment container. |
| `network` | `Union type` | 否 | Network configuration for the environment. Union field `network` can be only one of the following: |
| `network.networkAllowlist` | `EnvironmentNetworkEgressAllowlist` | 否 | Allow only specific domains. |
| `network.networkAllowlist.allowlist` | `EgressRule array` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. |
| `network.networkAllowlist.allowlist.domain` | `string` | 否 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `network.networkAllowlist.allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `network.networkAllowlist.allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |
| `network.networkAllowlist.allowlist.mode` | `string enum` | 否 | Network egress mode. Set via the `"allowlist": "disabled"` short form; must be the only rule in the allowlist and cannot be combined with `domain`, `transform` or `credential`. 可选值： `NETWORK_MODE_UNSPECIFIED`: Default value. Unused. `DISABLED`: All network egress is blocked. |
| `network.networkMode` | `string enum` | 否 | Network egress mode. 可选值： `NETWORK_MODE_UNSPECIFIED`: Default value. Unused. `DISABLED`: All network egress is blocked. |
| `fileCount` | `string` | 否 | Output only. The number of files in the environment, output only. |
| `sizeBytes` | `string` | 否 | Output only. The total size of the environment files in bytes, output only. |
| `mode` | `string enum` | 否 | Output only. The compute lifecycle mode for this environment. 可选值： `ENVIRONMENT_MODE_UNSPECIFIED`: Output only. The compute lifecycle mode for this environment. `ON_DEMAND`: Output only. The compute lifecycle mode for this environment. `SELF_HOSTED`: Output only. The compute lifecycle mode for this environment. |
| `customConfig` | `object` | 否 | Output only. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only populated for `self_hosted` environments when configured. |
| `environmentKey` | `string` | 否 | Output only. Secret token generated upon environment creation for self_hosted environments. Used by the self-hosted sandbox daemon to authenticate polling and streaming requests. Only returned when the environment is created; omitted when getting or listing environments later. |


### Schema  

The [`Schema`](/api-reference/generate-content#Resource:Schema) object allows the definition of input and output data types.
These types can be objects, but also primitives and arrays.
Represents a select subset of an [OpenAPI 3.0 schema
object](https://spec.openapis.org/oas/v3.0.3#schema).

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `Type` | 是 | Data type. 可选值： `TYPE_UNSPECIFIED`: Not specified, should not be used. `STRING`: String type. `NUMBER`: Number type. `INTEGER`: Integer type. `BOOLEAN`: Boolean type. `ARRAY`: Array type. `OBJECT`: Object type. `NULL`: Null type. |
| `format` | `string` | 否 | Optional. The format of the data. Any value is allowed, but most do not trigger any special functionality. |
| `title` | `string` | 否 | Optional. The title of the schema. |
| `description` | `string` | 否 | Optional. A brief description of the parameter. This could contain examples of use. Parameter description may be formatted as Markdown. |
| `nullable` | `boolean` | 否 | Optional. Indicates if the value may be null. |
| `enum` | `string array` | 否 | Optional. Possible values of the element of Type.STRING with enum format. For example we can define an Enum Direction as : {type:STRING, format:enum, enum:["EAST", NORTH", "SOUTH", "WEST"]} |
| `items` | [`Schema`](/api-reference/generate-content#Resource:Schema) | 否 | Optional. Schema of the elements of Type.ARRAY. |
| `maxItems` | `string` | 否 | Optional. Maximum number of the elements for Type.ARRAY. |
| `minItems` | `string` | 否 | Optional. Minimum number of the elements for Type.ARRAY. |
| `properties` | `object` | 否 | Optional. Properties of Type.OBJECT. |
| `required` | `string array` | 否 | Optional. Required properties of Type.OBJECT. |
| `minProperties` | `string` | 否 | Optional. Minimum number of the properties for Type.OBJECT. |
| `maxProperties` | `string` | 否 | Optional. Maximum number of the properties for Type.OBJECT. |
| `minimum` | `number` | 否 | Optional. SCHEMA FIELDS FOR TYPE INTEGER and NUMBER Minimum value of the Type.INTEGER and Type.NUMBER |
| `maximum` | `number` | 否 | Optional. Maximum value of the Type.INTEGER and Type.NUMBER |
| `minLength` | `string` | 否 | Optional. SCHEMA FIELDS FOR TYPE STRING Minimum length of the Type.STRING |
| `maxLength` | `string` | 否 | Optional. Maximum length of the Type.STRING |
| `pattern` | `string` | 否 | Optional. Pattern of the Type.STRING to restrict a string to a regular expression. |
| `example` | `object` | 否 | Optional. Example of the object. Will only populated when the object is the root. |
| `anyOf` | [`Schema`](/api-reference/generate-content#Resource:Schema) `array` | 否 | Optional. The value should be validated against any (one or more) of the subschemas in the list. |
| `propertyOrdering` | `string array` | 否 | Optional. The order of the properties. Not a standard field in open api spec. Used to determine the order of the properties in the response. |
| `default` | `object` | 否 | Optional. Default value of the field. Per JSON Schema, this field is intended for documentation generators and doesn't affect validation. Thus it's included here and ignored so that developers who send schemas with a `default` field don't get unknown-field errors. |


### Tool  

Tool details that the model may use to generate response.

A [`Tool`](/api-reference/generate-content#Resource:Tool) is a piece of code that enables the system to interact with
external systems to perform an action, or set of actions, outside of
knowledge and scope of the model.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionDeclarations` | `FunctionDeclaration array` | 否 | Optional. A list of `FunctionDeclarations` available to the model that can be used for function calling. The model or system does not execute the function. Instead the defined function may be returned as a FunctionCall with arguments to the client side for execution. The model may decide to call a subset of these functions by populating FunctionCall in the response. The next conversation turn may contain a FunctionResponse with the Content.role "function" generation context for the next model turn. |
| `functionDeclarations.name` | `string` | 是 | The name of the function. Must be a-z, A-Z, 0-9, or contain underscores, colons, dots, and dashes, with a maximum length of 128. |
| `functionDeclarations.description` | `string` | 是 | A brief description of the function. |
| `functionDeclarations.parameters` | [`Schema`](/api-reference/generate-content#Resource:Schema) | 否 | Optional. Describes the parameters to this function. Reflects the Open API 3.03 Parameter Object string Key: the name of the parameter. Parameter names are case sensitive. Schema Value: the Schema defining the type used for the parameter. |
| `functionDeclarations.parametersJsonSchema` | `object` | 否 | Optional. Describes the parameters to the function in JSON Schema format. The schema must describe an object where the properties are the parameters to the function. For example: `{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] }` This field is mutually exclusive with `parameters`. |
| `functionDeclarations.response` | [`Schema`](/api-reference/generate-content#Resource:Schema) | 否 | Optional. Describes the output from this function in JSON Schema format. Reflects the Open API 3.03 Response Object. The Schema defines the type used for the response value of the function. |
| `functionDeclarations.responseJsonSchema` | `object` | 否 | Optional. Describes the output from this function in JSON Schema format. The value specified by the schema is the response value of the function. This field is mutually exclusive with `response`. |
| `functionDeclarations.behavior` | `string enum` | 否 | Optional. Specifies the function Behavior. Currently only supported by the BidiGenerateContent method. 可选值： `UNSPECIFIED`: This value is unused. `BLOCKING`: If set, the system will wait to receive the function response before continuing the conversation. `NON_BLOCKING`: If set, the system will not wait to receive the function response. Instead, it will attempt to handle function responses as they become available while maintaining the conversation between the user and the model. |
| `googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | Optional. Retrieval tool that is powered by Google search. |
| `googleSearchRetrieval.dynamicRetrievalConfig` | `DynamicRetrievalConfig` | 否 | Specifies the dynamic retrieval configuration for the given source. |
| `googleSearchRetrieval.dynamicRetrievalConfig.mode` | `string enum` | 否 | The mode of the predictor to be used in dynamic retrieval. 可选值： `MODE_UNSPECIFIED`: Always trigger retrieval. `MODE_DYNAMIC`: Run retrieval only when system decides it is necessary. |
| `googleSearchRetrieval.dynamicRetrievalConfig.dynamicThreshold` | `number` | 否 | The threshold to be used in dynamic retrieval. If not set, a system default value is used. |
| `codeExecution` | `CodeExecution` | 否 | Optional. Enables the model to execute code as part of generation. |
| `googleSearch` | `GoogleSearch` | 否 | Optional. GoogleSearch tool type. Tool to support Google Search in Model. Powered by Google. |
| `googleSearch.timeRangeFilter` | `Interval` | 否 | Optional. Filter search results to a specific time range. If customers set a start time, they must set an end time (and vice versa). |
| `googleSearch.timeRangeFilter.startTime` | `string` | 否 | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `googleSearch.timeRangeFilter.endTime` | `string` | 否 | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `googleSearch.searchTypes` | `SearchTypes` | 否 | Optional. The set of search types to enable. If not set, web search is enabled by default. |
| `googleSearch.searchTypes.webSearch` | `WebSearch` | 否 | Optional. Enables web search. Only text results are returned. |
| `googleSearch.searchTypes.imageSearch` | `ImageSearch` | 否 | Optional. Enables image search. Image bytes are returned. |
| `computerUse` | `ComputerUse` | 否 | Optional. Tool to support the model interacting directly with the computer. If enabled, it automatically populates computer-use specific Function Declarations. |
| `computerUse.environment` | `string enum` | 是 | The environment being operated. 可选值： `ENVIRONMENT_UNSPECIFIED`: Defaults to browser. `ENVIRONMENT_BROWSER`: Operates in a web browser. `ENVIRONMENT_MOBILE`: Operates in a mobile environment. `ENVIRONMENT_DESKTOP`: Operates in a desktop environment. |
| `computerUse.excludedPredefinedFunctions` | `string array` | 否 | Optional. By default, predefined functions are included in the final model call. Some of them can be explicitly excluded from being automatically included. This can serve two purposes: 1. Using a more restricted / different action space. 2. Improving the definitions / instructions of predefined functions. |
| `computerUse.enablePromptInjectionDetection` | `boolean` | 否 | Optional. Whether enable the prompt injection detection check on computer-use request. |
| `computerUse.disabledSafetyPolicies` | `string enum array` | 否 | Optional. Disabled safety policies for computer use. 可选值： `SAFETY_POLICY_UNSPECIFIED`: Unspecified safety policy. `FINANCIAL_TRANSACTIONS`: Safety policy for financial transactions. `SENSITIVE_DATA_MODIFICATION`: Safety policy for sensitive data modification. `COMMUNICATION_TOOL`: Safety policy for communication tools (e.g. Gmail, Chat, Meet). `ACCOUNT_CREATION`: Safety policy for account creation. `DATA_MODIFICATION`: Safety policy for data modification. `USER_CONSENT_MANAGEMENT`: Safety policy for user consent management. `LEGAL_TERMS_AND_AGREEMENTS`: Safety policy for legal terms and agreements. |
| `urlContext` | `UrlContext` | 否 | Optional. Tool to support URL context retrieval. |
| `fileSearch` | `FileSearch` | 否 | Optional. FileSearch tool type. Tool to retrieve knowledge from Semantic Retrieval corpora. |
| `fileSearch.fileSearchStoreNames` | `string array` | 是 | The names of the file_search_stores to retrieve from. Example: `fileSearchStores/my-file-search-store-123` |
| `fileSearch.topK` | `integer` | 否 | Optional. The number of semantic retrieval chunks to retrieve. |
| `fileSearch.metadataFilter` | `string` | 否 | Optional. Metadata filter to apply to the semantic retrieval documents and chunks. |
| `mcpServers` | `McpServer array` | 否 | Optional. MCP Servers to connect to. |
| `mcpServers.transport` | `Union type` | 否 | The transport to use to connect to the MCPServer. Union field `transport` can be only one of the following: |
| `mcpServers.transport.streamableHttpTransport` | `StreamableHttpTransport` | 否 | A transport that can stream HTTP requests and responses. |
| `mcpServers.transport.streamableHttpTransport.url` | `string` | 否 | The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp" |
| `mcpServers.transport.streamableHttpTransport.headers` | `object` | 否 | Optional: Fields for authentication headers, timeouts, etc., if needed. |
| `mcpServers.transport.streamableHttpTransport.timeout` | `string` | 否 | HTTP timeout for regular operations. |
| `mcpServers.transport.streamableHttpTransport.sseReadTimeout` | `string` | 否 | Timeout for SSE read operations. |
| `mcpServers.transport.streamableHttpTransport.terminateOnClose` | `boolean` | 否 | Whether to close the client session when the transport closes. |
| `mcpServers.name` | `string` | 否 | The name of the MCPServer. |
| `googleMaps` | `GoogleMaps` | 否 | Optional. Tool that allows grounding the model's response with geospatial context related to the user's query. |
| `googleMaps.enableWidget` | `boolean` | 否 | Optional. Whether to return a widget context token in the GroundingMetadata of the response. Developers can use the widget context token to render a Google Maps widget with geospatial context related to the places that the model references in the response. |


### AuthToken  

A request to create an ephemeral authentication token.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `config` | `Union type` | 否 | The method-specific configuration for the resulting token. Union field `config` can be only one of the following: |
| `config.bidiGenerateContentSetup` | `BidiGenerateContentSetup` | 否 | Optional. Input only. Immutable. Configuration specific to `BidiGenerateContent`. |
| `config.bidiGenerateContentSetup.model` | `string` | 是 | The model's resource name. This serves as an ID for the Model to use. Format: `models/{model}` |
| `config.bidiGenerateContentSetup.generationConfig` | `GenerationConfig` | 否 | Optional. Generation config. The following fields are not supported: - `response_logprobs` - `response_mime_type` - `logprobs` - `response_schema` - `response_json_schema` - `stop_sequence` - `skip_response_cache` - `routing_config` - `audio_timestamp` |
| `config.bidiGenerateContentSetup.generationConfig.candidateCount` | `integer` | 否 | Optional. Number of generated responses to return. If unset, this will default to 1. Please note that this doesn't work for previous generation models (Gemini 1.0 family) |
| `config.bidiGenerateContentSetup.generationConfig.stopSequences` | `string array` | 否 | Optional. The set of character sequences (up to 5) that will stop output generation. If specified, the API will stop at the first appearance of a `stop_sequence`. The stop sequence will not be included as part of the response. |
| `config.bidiGenerateContentSetup.generationConfig.maxOutputTokens` | `integer` | 否 | Optional. The maximum number of tokens to include in a response candidate. Note: The default value varies by model, see the `Model.output_token_limit` attribute of the `Model` returned from the `getModel` function. |
| `config.bidiGenerateContentSetup.generationConfig.temperature` | `number` | 否 | Optional. Controls the randomness of the output. Note: The default value varies by model, see the `Model.temperature` attribute of the `Model` returned from the `getModel` function. Values can range from [0.0, 2.0]. This field is no longer supported and is silently ignored on Gemini 3.6 Flash and newer models. |
| `config.bidiGenerateContentSetup.generationConfig.topP` | `number` | 否 | Optional. The maximum cumulative probability of tokens to consider when sampling. The model uses combined Top-k and Top-p (nucleus) sampling. Tokens are sorted based on their assigned probabilities so that only the most likely tokens are considered. Top-k sampling directly limits the maximum number of tokens to consider, while Nucleus sampling limits the number of tokens based on the cumulative probability. Note: The default value varies by `Model` and is specified by the`Model.top_p` attribute returned from the `getModel` function. An empty `top_k` attribute indicates that the model doesn't apply top-k sampling and doesn't allow setting `top_k` on requests. This field is no longer supported and is silently ignored on Gemini 3.6 Flash and newer models. |
| `config.bidiGenerateContentSetup.generationConfig.topK` | `integer` | 否 | Optional. The maximum number of tokens to consider when sampling. Gemini models use Top-p (nucleus) sampling or a combination of Top-k and nucleus sampling. Top-k sampling considers the set of `top_k` most probable tokens. Models running with nucleus sampling don't allow top_k setting. Note: The default value varies by `Model` and is specified by the`Model.top_p` attribute returned from the `getModel` function. An empty `top_k` attribute indicates that the model doesn't apply top-k sampling and doesn't allow setting `top_k` on requests. This field is no longer supported and is silently ignored on Gemini 3.6 Flash and newer models. |
| `config.bidiGenerateContentSetup.generationConfig.seed` | `integer` | 否 | Optional. Seed used in decoding. If not set, the request uses a randomly generated seed. |
| `config.bidiGenerateContentSetup.generationConfig.responseMimeType` | `string` | 否 | Optional. MIME type of the generated candidate text. Supported MIME types are: `text/plain`: (default) Text output. `application/json`: JSON response in the response candidates. `text/x.enum`: ENUM as a string response in the response candidates. Refer to the [docs](/docs/file-input-methods#text-file-types) for a list of all supported text MIME types. |
| `config.bidiGenerateContentSetup.generationConfig.responseJsonSchema` | `object` | 否 | Optional. An internal detail. Use `responseJsonSchema` rather than this field. |
| `config.bidiGenerateContentSetup.generationConfig.presencePenalty` | `number` | 否 | Optional. Presence penalty applied to the next token's logprobs if the token has already been seen in the response. This penalty is binary on/off and not dependant on the number of times the token is used (after the first). Use frequency_penalty for a penalty that increases with each use. A positive penalty will discourage the use of tokens that have already been used in the response, increasing the vocabulary. A negative penalty will encourage the use of tokens that have already been used in the response, decreasing the vocabulary. |
| `config.bidiGenerateContentSetup.generationConfig.frequencyPenalty` | `number` | 否 | Optional. Frequency penalty applied to the next token's logprobs, multiplied by the number of times each token has been seen in the respponse so far. A positive penalty will discourage the use of tokens that have already been used, proportional to the number of times the token has been used: The more a token is used, the more difficult it is for the model to use that token again increasing the vocabulary of responses. Caution: A *negative* penalty will encourage the model to reuse tokens proportional to the number of times the token has been used. Small negative values will reduce the vocabulary of a response. Larger negative values will cause the model to start repeating a common token until it hits the max_output_tokens limit. |
| `config.bidiGenerateContentSetup.generationConfig.responseLogprobs` | `boolean` | 否 | Optional. If true, export the logprobs results in response. |
| `config.bidiGenerateContentSetup.generationConfig.logprobs` | `integer` | 否 | Optional. Only valid if response_logprobs=True. This sets the number of top logprobs, including the chosen candidate, to return at each decoding step in the Candidate.logprobs_result. The number must be in the range of [0, 20]. |
| `config.bidiGenerateContentSetup.generationConfig.enableEnhancedCivicAnswers` | `boolean` | 否 | Optional. Enables enhanced civic answers. It may not be available for all models. |
| `config.bidiGenerateContentSetup.generationConfig.responseModalities` | `string enum array` | 否 | Optional. The requested modalities of the response. Represents the set of modalities that the model can return, and should be expected in the response. This is an exact match to the modalities of the response. A model may have multiple combinations of supported modalities. If the requested modalities do not match any of the supported combinations, an error will be returned. An empty list is equivalent to requesting only text. 可选值： `MODALITY_UNSPECIFIED`: Default value. `TEXT`: Indicates the model should return text. `IMAGE`: Indicates the model should return images. `AUDIO`: Indicates the model should return audio. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig` | `SpeechConfig` | 否 | Optional. The speech generation config. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig` | `VoiceConfig` | 否 | The configuration in case of single-voice output. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig` | `Union type` | 否 | The configuration for the speaker to use. Union field `voiceConfig` can be only one of the following: |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | The configuration for the prebuilt voice to use. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | Optional. The name of the preset voice to use. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.voiceConfig.voiceConfig.voice` | `string` | 否 | Optional. The speaker identifier for synthesis. Supported formats: - Speaker name for prebuilt voices (for example, `Orus` or `Kore`). - Voice ID for stored voices (for example, `voice_xxx`). - Voice replication key (for example, `voicekey_xxx`). |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig` | `MultiSpeakerVoiceConfig` | 否 | Optional. The configuration for the multi-speaker setup. It is mutually exclusive with the voice_config field. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` | `SpeakerVoiceConfig array` | 是 | All the enabled speaker voices. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.speaker` | `string` | 是 | The name of the speaker to use. Should be the same as in the prompt. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig` | `VoiceConfig` | 是 | The configuration for the voice to use. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig` | `Union type` | 否 | The configuration for the speaker to use. Union field `voiceConfig` can be only one of the following: |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig` | `PrebuiltVoiceConfig` | 否 | The configuration for the prebuilt voice to use. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | `string` | 否 | Optional. The name of the preset voice to use. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs.voiceConfig.voiceConfig.voice` | `string` | 否 | Optional. The speaker identifier for synthesis. Supported formats: - Speaker name for prebuilt voices (for example, `Orus` or `Kore`). - Voice ID for stored voices (for example, `voice_xxx`). - Voice replication key (for example, `voicekey_xxx`). |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.languageCode` | `string` | 否 | Optional. The IETF [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language code that the user configured the app to use. Used for speech recognition and synthesis. Valid values are: `de-DE`, `en-AU`, `en-GB`, `en-IN`, `en-US`, `es-US`, `fr-FR`, `hi-IN`, `pt-BR`, `ar-XA`, `es-ES`, `fr-CA`, `id-ID`, `it-IT`, `ja-JP`, `tr-TR`, `vi-VN`, `bn-IN`, `gu-IN`, `kn-IN`, `ml-IN`, `mr-IN`, `ta-IN`, `te-IN`, `nl-NL`, `ko-KR`, `cmn-CN`, `pl-PL`, `ru-RU`, and `th-TH`. |
| `config.bidiGenerateContentSetup.generationConfig.speechConfig.textNormalization` | `string enum` | 否 | Optional. Controls text normalization before speech synthesis. 可选值： `TEXT_NORMALIZATION_UNSPECIFIED`: Unspecified text normalization mode. Defaults to `AUTO`. `AUTO`: Automatically determines whether to apply text normalization based on the model and speech mode. `ENABLED`: Enables text normalization for numbers, currencies, dates, and units. `DISABLED`: Disables text normalization for pre-normalized or phonetic inputs. |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig` | `ThinkingConfig` | 否 | Optional. Config for thinking features. An error will be returned if this field is set for models that don't support thinking. |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig.includeThoughts` | `boolean` | 否 | Indicates whether to include thoughts in the response. If true, thoughts are returned only when available. |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig.thinkingBudget` | `integer` | 否 | The number of thoughts tokens that the model should generate. |
| `config.bidiGenerateContentSetup.generationConfig.thinkingConfig.thinkingLevel` | `string enum` | 否 | Optional. Controls the maximum depth of the model's internal reasoning process before it produces a response. The default value is model-dependent. Refer to the [Thinking levels guide](/docs/thinking#thinking-levels) for more details. Recommended for Gemini 3 or later models. Use with earlier models results in an error. 可选值： `THINKING_LEVEL_UNSPECIFIED`: Default value. `MINIMAL`: Little to no thinking. `LOW`: Low thinking level. `MEDIUM`: Medium thinking level. `HIGH`: High thinking level. `XHIGH`: XHigh thinking level. |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig` | `ImageConfig` | 否 | Optional. Config for image generation. An error will be returned if this field is set for models that don't support these config options. |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.aspectRatio` | `string` | 否 | Optional. The aspect ratio of the image to generate. Supported aspect ratios: `1:1`, `1:4`, `4:1`, `1:8`, `8:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, or `21:9`. If not specified, the model will choose a default aspect ratio based on any reference images provided. |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.imageSize` | `string` | 否 | Optional. Specifies the size of generated images. Supported values are `512`, `1K`, `2K`, `4K`. If not specified, the model will use default value `1K`. |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.background` | `string enum` | 否 | Optional. Background transparency mode for generated images. 可选值： `BACKGROUND_UNSPECIFIED`: Default value. Treated as `AUTO`. `AUTO`: The model automatically decides whether the background is transparent or opaque based on the prompt. Supported when the output MIME type is `image/png`, `image/jpeg`, or unset (when unset, transparent images are returned as `image/png` and opaque images as `image/jpeg`). `TRANSPARENT`: Generates an image with a transparent background. Supported when the output MIME type is `image/png` or unset (unset returns `image/png`); fails with `INVALID_ARGUMENT` when the output MIME type is `image/jpeg`. `OPAQUE`: Generates an image with an opaque background. |
| `config.bidiGenerateContentSetup.generationConfig.imageConfig.task` | `string enum` | 否 | Optional. Optional image task. If not set, the model decides what to do from the prompt and input images. 可选值： `TASK_UNSPECIFIED`: The model decides what to do from the prompt and input images. `UPSCALE`: Upscales the input images to `image_size` without changing their content. Returns one image per input image, in input order. `SVG_LAYERING`: Generates an image as separate SVG layers. |
| `config.bidiGenerateContentSetup.generationConfig.mediaResolution` | `string enum` | 否 | Optional. If specified, the media resolution specified will be used. 可选值： `MEDIA_RESOLUTION_UNSPECIFIED`: Media resolution has not been set. `MEDIA_RESOLUTION_LOW`: Media resolution set to low (64 tokens). `MEDIA_RESOLUTION_MEDIUM`: Media resolution set to medium (256 tokens). `MEDIA_RESOLUTION_HIGH`: Media resolution set to high (zoomed reframing with 256 tokens). |
| `config.bidiGenerateContentSetup.generationConfig.enableAffectiveDialog` | `boolean` | 否 | Optional. If enabled, the model will detect emotions and adapt its responses accordingly. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat` | `ResponseFormatConfig` | 否 | Optional. Configuration for the response output format. Allows specifying output configuration per modality (text, audio, image) in a flat structure. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.text` | `TextResponseFormat` | 否 | Optional. Text output format configuration. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.text.mimeType` | `string enum` | 否 | Optional. The MIME type of the text output. 可选值： `MIME_TYPE_UNSPECIFIED`: Default value. This value is unused. `APPLICATION_JSON`: JSON output format. `TEXT_PLAIN`: Plain text output format. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.text.schema` | `object` | 否 | Optional. The JSON schema that the output should conform to. Only applicable when mime_type is APPLICATION_JSON. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio` | `AudioResponseFormat` | 否 | Optional. Audio output format configuration. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.mimeType` | `string enum` | 否 | Optional. The MIME type of the audio output. 可选值： `MIME_TYPE_UNSPECIFIED`: Default value. This value is unused. `AUDIO_MP3`: MP3 audio format. `AUDIO_OGG_OPUS`: OGG Opus audio format. `AUDIO_L16`: Raw PCM (L16) audio format. `AUDIO_WAV`: WAV audio format. `AUDIO_ALAW`: A-law audio format. `AUDIO_MULAW`: Mu-law audio format. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.delivery` | `string enum` | 否 | Optional. The delivery mode for the audio output. 可选值： `DELIVERY_UNSPECIFIED`: Default value. This value is unused. `INLINE`: Audio data is returned inline in the response. `URI`: Audio data is returned as a URI. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.sampleRate` | `integer` | 否 | Optional. Sample rate in Hz. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.audio.bitRate` | `integer` | 否 | Optional. Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image` | `ImageResponseFormat` | 否 | Optional. Image output format configuration. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.mimeType` | `string enum` | 否 | Optional. The MIME type of the image output. 可选值： `MIME_TYPE_UNSPECIFIED`: Default value. This value is unused. `IMAGE_JPEG`: JPEG image format. `IMAGE_PNG`: PNG image format. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.delivery` | `string enum` | 否 | Optional. The delivery mode for the image output. 可选值： `DELIVERY_UNSPECIFIED`: Default value. This value is unused. `INLINE`: Image data is returned inline in the response. `URI`: Image data is returned as a URI. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.aspectRatio` | `string enum` | 否 | Optional. The aspect ratio for the image output. 可选值： `ASPECT_RATIO_UNSPECIFIED`: Default value. This value is unused. `ASPECT_RATIO_ONE_BY_ONE`: 1:1 aspect ratio. `ASPECT_RATIO_TWO_BY_THREE`: 2:3 aspect ratio. `ASPECT_RATIO_THREE_BY_TWO`: 3:2 aspect ratio. `ASPECT_RATIO_THREE_BY_FOUR`: 3:4 aspect ratio. `ASPECT_RATIO_FOUR_BY_THREE`: 4:3 aspect ratio. `ASPECT_RATIO_FOUR_BY_FIVE`: 4:5 aspect ratio. `ASPECT_RATIO_FIVE_BY_FOUR`: 5:4 aspect ratio. `ASPECT_RATIO_NINE_BY_SIXTEEN`: 9:16 aspect ratio. `ASPECT_RATIO_SIXTEEN_BY_NINE`: 16:9 aspect ratio. `ASPECT_RATIO_TWENTY_ONE_BY_NINE`: 21:9 aspect ratio. `ASPECT_RATIO_ONE_BY_EIGHT`: 1:8 aspect ratio. `ASPECT_RATIO_EIGHT_BY_ONE`: 8:1 aspect ratio. `ASPECT_RATIO_ONE_BY_FOUR`: 1:4 aspect ratio. `ASPECT_RATIO_FOUR_BY_ONE`: 4:1 aspect ratio. |
| `config.bidiGenerateContentSetup.generationConfig.responseFormat.image.imageSize` | `string enum` | 否 | Optional. The size of the image output. 可选值： `IMAGE_SIZE_UNSPECIFIED`: Default value. This value is unused. `IMAGE_SIZE_FIVE_TWELVE`: 512px image size. `IMAGE_SIZE_ONE_K`: 1K image size. `IMAGE_SIZE_TWO_K`: 2K image size. `IMAGE_SIZE_FOUR_K`: 4K image size. |
| `config.bidiGenerateContentSetup.generationConfig.translationConfig` | `TranslationConfig` | 否 | Optional. Config for real-time speech-to-speech translation. Supported only by the Live API (`BidiGenerateContent` / `BidiGenerateContentConstrained` over WebSockets) with Live Translate models such as `gemini-4-live-translate`. Not supported by unary `generateContent`, `streamGenerateContent`, or the Batch API. |
| `config.bidiGenerateContentSetup.generationConfig.translationConfig.targetLanguageCode` | `string` | 是 | The target language for translation. Supported values are BCP-47 language codes (e.g. "en", "es", "fr"). |
| `config.bidiGenerateContentSetup.generationConfig.translationConfig.echoTargetLanguage` | `boolean` | 否 | Optional. If true, the model will generate audio when the target language is spoken, essentially it will parrot the input. If false, we will not produce audio for the target language. |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig` | `AudioTranscriptionConfig` | 否 | Optional. Config for audio transcription (speech recognition). |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.languageCodes` | `string array` | 否 | Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.customVocabulary` | `string array` | 否 | Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms (product names, proper nouns, jargon). |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.wordTimestamp` | `boolean` | 否 | Optional. Configures word-level timestamp generation. |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.diarization` | `boolean` | 否 | Optional. Configures speaker diarization. |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.sourceText` | `string` | 否 | Optional. The source text to be edited or rewritten via voice instructions. When provided in `SMART` mode, the model evaluates the audio input against this text and emits the complete replacement text in the candidate response rather than appending to it. |
| `config.bidiGenerateContentSetup.generationConfig.audioTranscriptionConfig.mode` | `string enum` | 否 | Optional. Configures transcription mode. Supported values: `VERBATIM`, `SMART`. If unspecified, defaults to `VERBATIM` transcription. In `SMART` mode, the model performs disfluency removal (eliminating filler words, repetitions, and false starts), light grammatical cleanup, automatic formatting (paragraphs, bullet points, numbered lists), and minor user edits (inline self-corrections). Timestamps and diarization are incompatible with mode `SMART`. 可选值： `MODE_UNSPECIFIED`: Unspecified transcription mode. `VERBATIM`: Verbatim transcription mode. `SMART`: Smart transcription mode. |
| `config.bidiGenerateContentSetup.systemInstruction` | [`Content`](/api-reference/generate-content#Resource:Content) | 否 | Optional. The user provided system instructions for the model. Note: Only text should be used in parts and content in each part will be in a separate paragraph. |
| `config.bidiGenerateContentSetup.tools` | [`Tool`](/api-reference/generate-content#Resource:Tool) `array` | 否 | Optional. A list of `Tools` the model may use to generate the next response. A [`Tool`](/api-reference/generate-content#Resource:Tool) is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the model. |
| `config.bidiGenerateContentSetup.realtimeInputConfig` | `RealtimeInputConfig` | 否 | Optional. Configures the handling of realtime input. |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection` | `AutomaticActivityDetection` | 否 | Optional. If not set, automatic activity detection is enabled by default. If automatic voice detection is disabled, the client must send activity signals. |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.disabled` | `boolean` | 否 | Optional. If enabled (the default), detected voice and text input count as activity. If disabled, the client must send activity signals. |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.startOfSpeechSensitivity` | `string enum` | 否 | Optional. Determines how likely speech is to be detected. 可选值： `START_SENSITIVITY_UNSPECIFIED`: The default is START_SENSITIVITY_HIGH. `START_SENSITIVITY_HIGH`: Automatic detection will detect the start of speech more often. `START_SENSITIVITY_LOW`: Automatic detection will detect the start of speech less often. |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.prefixPaddingMs` | `integer` | 否 | Optional. The duration of audio in milliseconds to include before speech is detected. This look-back ensures the model captures the full onset of speech, including the first syllable, which may start before voice activity detection triggers. A smaller value may cause the beginning of words to be clipped. |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.endOfSpeechSensitivity` | `string enum` | 否 | Optional. Determines how likely detected speech is ended. 可选值： `END_SENSITIVITY_UNSPECIFIED`: The default is END_SENSITIVITY_HIGH. `END_SENSITIVITY_HIGH`: Automatic detection ends speech more often. `END_SENSITIVITY_LOW`: Automatic detection ends speech less often. |
| `config.bidiGenerateContentSetup.realtimeInputConfig.automaticActivityDetection.silenceDurationMs` | `integer` | 否 | Optional. The required duration of detected non-speech (e.g. silence) before end-of-speech is committed. The larger this value, the longer speech gaps can be without interrupting the user's activity but this will increase the model's latency. |
| `config.bidiGenerateContentSetup.realtimeInputConfig.activityHandling` | `ActivityHandling` | 否 | Optional. Defines what effect activity has. 可选值： `ACTIVITY_HANDLING_UNSPECIFIED`: If unspecified, the default behavior is `START_OF_ACTIVITY_INTERRUPTS`. `START_OF_ACTIVITY_INTERRUPTS`: If true, start of activity will interrupt the model's response (also called "barge in"). The model's current response will be cut-off in the moment of the interruption. This is the default behavior. `NO_INTERRUPTION`: The model's response will not be interrupted. |
| `config.bidiGenerateContentSetup.realtimeInputConfig.turnCoverage` | `string enum` | 否 | Optional. Defines which input is included in the user's turn. 可选值： `TURN_COVERAGE_UNSPECIFIED`: If unspecified, a default behavior is selected based on the model. E.g., for Gemini 2.5, the default is `TURN_INCLUDES_ONLY_ACTIVITY`, while for Gemini 3.1 and onwards, it's `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`. `TURN_INCLUDES_ONLY_ACTIVITY`: Includes activity since the last turn, excluding inactivity (e.g. silence on the audio stream). `TURN_INCLUDES_ALL_INPUT`: Includes all realtime input since the last turn, including inactivity (e.g. silence on the audio stream). `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`: Includes audio activity and all video since the last turn. With automatic activity detection, audio activity means speech and excludes silence. |
| `config.bidiGenerateContentSetup.realtimeInputConfig.interimTranscriptTimestampEnabled` | `boolean` | 否 | Optional. Configures interim transcript timestamps. |
| `config.bidiGenerateContentSetup.sessionResumption` | `SessionResumptionConfig` | 否 | Optional. Configures session resumption mechanism. If included, the server will send `SessionResumptionUpdate` messages. |
| `config.bidiGenerateContentSetup.sessionResumption.handle` | `string` | 否 | The handle of a previous session. If not present then a new session is created. Session handles come from `SessionResumptionUpdate.token` values in previous connections. |
| `config.bidiGenerateContentSetup.contextWindowCompression` | `ContextWindowCompressionConfig` | 否 | Optional. Configures a context window compression mechanism. If included, the server will automatically reduce the size of the context when it exceeds the configured length. |
| `config.bidiGenerateContentSetup.contextWindowCompression.compressionMechanism` | `Union type` | 否 | The context window compression mechanism used. Union field `compressionMechanism` can be only one of the following: |
| `config.bidiGenerateContentSetup.contextWindowCompression.compressionMechanism.slidingWindow` | `SlidingWindow` | 否 | A sliding-window mechanism. |
| `config.bidiGenerateContentSetup.contextWindowCompression.compressionMechanism.slidingWindow.targetTokens` | `string` | 否 | The target number of tokens to keep. The default value is trigger_tokens/2. Discarding parts of the context window causes a temporary latency increase so this value should be calibrated to avoid frequent compression operations. |
| `config.bidiGenerateContentSetup.contextWindowCompression.triggerTokens` | `string` | 否 | The number of tokens (before running a turn) required to trigger a context window compression. This can be used to balance quality against latency as shorter context windows may result in faster model responses. However, any compression operation will cause a temporary latency increase, so they should not be triggered frequently. If not set, the default is 80% of the model's context window limit. This leaves 20% for the next user request/model response. |
| `config.bidiGenerateContentSetup.inputAudioTranscription` | `AudioTranscriptionConfig` | 否 | Optional. If set, enables transcription of voice input. The transcription aligns with the input audio language, if configured. |
| `config.bidiGenerateContentSetup.inputAudioTranscription.languageCodes` | `string array` | 否 | Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `config.bidiGenerateContentSetup.inputAudioTranscription.customVocabulary` | `string array` | 否 | Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms (product names, proper nouns, jargon). |
| `config.bidiGenerateContentSetup.inputAudioTranscription.wordTimestamp` | `boolean` | 否 | Optional. Configures word-level timestamp generation. |
| `config.bidiGenerateContentSetup.inputAudioTranscription.diarization` | `boolean` | 否 | Optional. Configures speaker diarization. |
| `config.bidiGenerateContentSetup.inputAudioTranscription.sourceText` | `string` | 否 | Optional. The source text to be edited or rewritten via voice instructions. When provided in `SMART` mode, the model evaluates the audio input against this text and emits the complete replacement text in the candidate response rather than appending to it. |
| `config.bidiGenerateContentSetup.inputAudioTranscription.mode` | `string enum` | 否 | Optional. Configures transcription mode. Supported values: `VERBATIM`, `SMART`. If unspecified, defaults to `VERBATIM` transcription. In `SMART` mode, the model performs disfluency removal (eliminating filler words, repetitions, and false starts), light grammatical cleanup, automatic formatting (paragraphs, bullet points, numbered lists), and minor user edits (inline self-corrections). Timestamps and diarization are incompatible with mode `SMART`. 可选值： `MODE_UNSPECIFIED`: Unspecified transcription mode. `VERBATIM`: Verbatim transcription mode. `SMART`: Smart transcription mode. |
| `config.bidiGenerateContentSetup.outputAudioTranscription` | `AudioTranscriptionConfig` | 否 | Optional. If set, enables transcription of the model's audio output. The transcription aligns with the language code specified for the output audio, if configured. |
| `config.bidiGenerateContentSetup.outputAudioTranscription.languageCodes` | `string array` | 否 | Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `config.bidiGenerateContentSetup.outputAudioTranscription.customVocabulary` | `string array` | 否 | Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms (product names, proper nouns, jargon). |
| `config.bidiGenerateContentSetup.outputAudioTranscription.wordTimestamp` | `boolean` | 否 | Optional. Configures word-level timestamp generation. |
| `config.bidiGenerateContentSetup.outputAudioTranscription.diarization` | `boolean` | 否 | Optional. Configures speaker diarization. |
| `config.bidiGenerateContentSetup.outputAudioTranscription.sourceText` | `string` | 否 | Optional. The source text to be edited or rewritten via voice instructions. When provided in `SMART` mode, the model evaluates the audio input against this text and emits the complete replacement text in the candidate response rather than appending to it. |
| `config.bidiGenerateContentSetup.outputAudioTranscription.mode` | `string enum` | 否 | Optional. Configures transcription mode. Supported values: `VERBATIM`, `SMART`. If unspecified, defaults to `VERBATIM` transcription. In `SMART` mode, the model performs disfluency removal (eliminating filler words, repetitions, and false starts), light grammatical cleanup, automatic formatting (paragraphs, bullet points, numbered lists), and minor user edits (inline self-corrections). Timestamps and diarization are incompatible with mode `SMART`. 可选值： `MODE_UNSPECIFIED`: Unspecified transcription mode. `VERBATIM`: Verbatim transcription mode. `SMART`: Smart transcription mode. |
| `config.bidiGenerateContentSetup.proactivity` | `ProactivityConfig` | 否 | Optional. Configures the proactivity of the model. This allows the model to respond proactively to the input and to ignore irrelevant input. |
| `config.bidiGenerateContentSetup.proactivity.proactiveAudio` | `boolean` | 否 | Optional. If enabled, the model can reject responding to the last prompt. For example, this allows the model to ignore out of context speech or to stay silent if the user did not make a request, yet. |
| `config.bidiGenerateContentSetup.proactivity.proactiveVideo` | `boolean` | 否 | Optional. If enabled, the system might trigger a generation on each received image. This requires that `proactive_audio` is enabled. The rate of generation depends on the rate of incoming images and can cause a significant increase in cost. |
| `config.bidiGenerateContentSetup.historyConfig` | `HistoryConfig` | 否 | Optional. Configures the exchange of history between the client and the server. |
| `config.bidiGenerateContentSetup.historyConfig.initialHistoryInClientContent` | `boolean` | 否 | Optional. If true, after sending `setup_complete`, the server will wait and at first process `client_content` messages until `turn_complete` is `true`. This initial history will not trigger a model call and may end with role `MODEL`. After `turn_complete` is `true`, the client can start the realtime conversation via `realtime_input`. |
| `config.bidiGenerateContentSetup.labels` | `object` | 否 | Optional. Labels with user-defined metadata for the request. Optional. Labels must follow standard unified Cloud label requirements: - Label keys must start with a letter. - Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. - International characters are allowed. Usage: - Safety identifiers from aggregators: Use the key `safety_identifier` (e.g. `{"safety_identifier": "user_session_123"}`) |
| `name` | `string` | 否 | Output only. Identifier. The token itself. |
| `expireTime` | `string` | 否 | Optional. Input only. Immutable. An optional time after which, when using the resulting token, messages in BidiGenerateContent sessions will be rejected. (Gemini may preemptively close the session after this time.) If not set then this defaults to 30 minutes in the future. If set, this value must be less than 20 hours in the future. |
| `newSessionExpireTime` | `string` | 否 | Optional. Input only. Immutable. The time after which new Live API sessions using the token resulting from this request will be rejected. If not set this defaults to 60 seconds in the future. If set, this value must be less than 20 hours in the future. |
| `uses` | `integer` | 否 | Optional. Input only. Immutable. The number of times the token can be used. If this value is zero then no limit is applied. Resuming a Live API session does not count as a use. If unspecified, the default is 1. |
| `fieldMask` | `string` | 否 | Optional. Input only. Immutable. If field_mask is empty, and `bidi_generate_content_setup` is not present, then the effective `BidiGenerateContentSetup` message is taken from the Live API connection. If field_mask is empty, and `bidi_generate_content_setup` *is* present, then the effective `BidiGenerateContentSetup` message is taken entirely from `bidi_generate_content_setup` in this request. The setup message from the Live API connection is ignored. If field_mask is not empty, then the corresponding fields from `bidi_generate_content_setup` will overwrite the fields from the setup message in the Live API connection. |
