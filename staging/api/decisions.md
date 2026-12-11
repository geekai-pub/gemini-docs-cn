---
title: 决策概览
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


The Decisions API evaluates a batch of structured decision questions against a shared input in a single request. Each question is one of three types: a binary (true / false) `noul` question, a single-select `choice` question over mutually exclusive options, or a quantitative `score` question over a rubric of discrete levels. The response contains a calibrated answer for each question, keyed by the question IDs from the request, including a confidence score and, for `choice` and `score` questions, the probability of each option or level.

## Methods  


| Method | HTTP request |
| --- | --- |
| [Creating a decision](/api-reference/decisions/create-decision) | `POST``/v1beta/decisions` Evaluates a batch of structured decision questions against a shared input. |


## Data Models  

### CreateDecisionResponse  

The response from evaluating a batch of decision questions.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `answers` | `object` | 否 | Output only. Decision answers keyed by the question identifiers from `questions`. |
| `usage` | `Usage` | 否 | Output only. Token usage statistics for this decision evaluation request. |
| `usage.total_input_tokens` | `integer` | 否 | Number of tokens in the prompt (context). |
| `usage.initial_input_tokens` | `integer` | 否 | Number of input tokens used in the first turn of this interaction. |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of input token usage by modality. |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_cached_tokens` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content). |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of cached token usage by modality. |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_output_tokens` | `integer` | 否 | Total number of tokens across all the generated responses. |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of output token usage by modality. |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_tool_use_tokens` | `integer` | 否 | Number of tokens present in tool-use prompt(s). |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of tool-use token usage by modality. |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_thought_tokens` | `integer` | 否 | Number of tokens of thoughts for thinking models. |
| `usage.total_tokens` | `integer` | 否 | Total token count for the interaction request (prompt + responses + other internal tokens). |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding tool count. |
| `usage.grounding_tool_count.type` | `string enum` | 否 | The grounding tool type associated with the count. 可选值： `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise. `google_maps`: Grounding with Google Maps. |
| `usage.grounding_tool_count.count` | `integer` | 否 | The number of grounding tool counts. |
| `prompt_feedback` | [`PromptFeedback`](/api-reference/decisions#Resource:PromptFeedback) | 否 | Output only. Feedback from input content filters. If `prompt_feedback.block_reason` is set, the prompt (`input` and question text) was blocked by the input policy, no decisions were evaluated, and `answers` is empty. |


### Question  

A single decision question.

**Polymorphic Types:**


****[ChoiceQuestion](/api-reference/decisions#Resource:ChoiceQuestion)****

A single-select categorical decision question over mutually exclusive
options.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `criteria` | `object` | 是 | Mutually exclusive options to choose from (between 2 and 255 options), mapping option ID to optional description or rubric criteria. Option IDs must be non-empty with no control characters or leading/trailing whitespace. |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required. **Possible Types:** |
| `instructions.text` | `string` | 是 | The text content. |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | Citation information for model-generated content. **Possible Types:** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | The URI of the file. |
| `instructions.annotations.file_name` | `string` | 否 | The name of the file. |
| `instructions.annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `instructions.annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `instructions.annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `instructions.annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `instructions.annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `instructions.annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `instructions.annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `instructions.annotations.name` | `string` | 否 | Title of the place. |
| `instructions.annotations.url` | `string` | 否 | URI reference of the place.；The URL. |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `instructions.annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `instructions.annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `instructions.annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `instructions.annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `instructions.annotations.title` | `string` | 否 | The title of the URL. |
| `instructions.annotations.text` | `string` | 否 | The transcribed word. |
| `instructions.annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `instructions.annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `type` | `object` | 是 | 值：`choice` |


****[NoulQuestion](/api-reference/decisions#Resource:NoulQuestion)****

A binary (true / false) decision question.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required. **Possible Types:** |
| `instructions.text` | `string` | 是 | The text content. |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | Citation information for model-generated content. **Possible Types:** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | The URI of the file. |
| `instructions.annotations.file_name` | `string` | 否 | The name of the file. |
| `instructions.annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `instructions.annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `instructions.annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `instructions.annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `instructions.annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `instructions.annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `instructions.annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `instructions.annotations.name` | `string` | 否 | Title of the place. |
| `instructions.annotations.url` | `string` | 否 | URI reference of the place.；The URL. |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `instructions.annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `instructions.annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `instructions.annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `instructions.annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `instructions.annotations.title` | `string` | 否 | The title of the URL. |
| `instructions.annotations.text` | `string` | 否 | The transcribed word. |
| `instructions.annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `instructions.annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `type` | `object` | 是 | 值：`noul` |
| `criteria` | `Criteria` | 否 | Optional. Optional criteria for the `true` and `false` outcomes. |
| `criteria.true_description` | `string` | 否 | Optional. Optional criteria or description for the `true` outcome. |
| `criteria.false_description` | `string` | 否 | Optional. Optional criteria or description for the `false` outcome. |


****[ScoreQuestion](/api-reference/decisions#Resource:ScoreQuestion)****

A quantitative rubric scoring question over discrete numeric levels.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `criteria` | `string array` | 是 | Discrete score levels in the rubric (between 2 and 255 non-empty levels), where 0-based index `i` corresponds to numeric level value `i` and rubric description `criteria[i]`. |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required. **Possible Types:** |
| `instructions.text` | `string` | 是 | The text content. |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | Citation information for model-generated content. **Possible Types:** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | The URI of the file. |
| `instructions.annotations.file_name` | `string` | 否 | The name of the file. |
| `instructions.annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `instructions.annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `instructions.annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `instructions.annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `instructions.annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `instructions.annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `instructions.annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `instructions.annotations.name` | `string` | 否 | Title of the place. |
| `instructions.annotations.url` | `string` | 否 | URI reference of the place.；The URL. |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `instructions.annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `instructions.annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `instructions.annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `instructions.annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `instructions.annotations.title` | `string` | 否 | The title of the URL. |
| `instructions.annotations.text` | `string` | 否 | The transcribed word. |
| `instructions.annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `instructions.annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `type` | `object` | 是 | 值：`score` |


### NoulQuestion  

A binary (true / false) decision question.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required. **Possible Types:** |
| `instructions.text` | `string` | 是 | The text content. |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | Citation information for model-generated content. **Possible Types:** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | The URI of the file. |
| `instructions.annotations.file_name` | `string` | 否 | The name of the file. |
| `instructions.annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `instructions.annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `instructions.annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `instructions.annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `instructions.annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `instructions.annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `instructions.annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `instructions.annotations.name` | `string` | 否 | Title of the place. |
| `instructions.annotations.url` | `string` | 否 | URI reference of the place.；The URL. |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `instructions.annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `instructions.annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `instructions.annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `instructions.annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `instructions.annotations.title` | `string` | 否 | The title of the URL. |
| `instructions.annotations.text` | `string` | 否 | The transcribed word. |
| `instructions.annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `instructions.annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `type` | `object` | 是 | 值：`noul` |
| `criteria` | `Criteria` | 否 | Optional. Optional criteria for the `true` and `false` outcomes. |
| `criteria.true_description` | `string` | 否 | Optional. Optional criteria or description for the `true` outcome. |
| `criteria.false_description` | `string` | 否 | Optional. Optional criteria or description for the `false` outcome. |


### ChoiceQuestion  

A single-select categorical decision question over mutually exclusive
options.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `criteria` | `object` | 是 | Mutually exclusive options to choose from (between 2 and 255 options), mapping option ID to optional description or rubric criteria. Option IDs must be non-empty with no control characters or leading/trailing whitespace. |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required. **Possible Types:** |
| `instructions.text` | `string` | 是 | The text content. |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | Citation information for model-generated content. **Possible Types:** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | The URI of the file. |
| `instructions.annotations.file_name` | `string` | 否 | The name of the file. |
| `instructions.annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `instructions.annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `instructions.annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `instructions.annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `instructions.annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `instructions.annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `instructions.annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `instructions.annotations.name` | `string` | 否 | Title of the place. |
| `instructions.annotations.url` | `string` | 否 | URI reference of the place.；The URL. |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `instructions.annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `instructions.annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `instructions.annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `instructions.annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `instructions.annotations.title` | `string` | 否 | The title of the URL. |
| `instructions.annotations.text` | `string` | 否 | The transcribed word. |
| `instructions.annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `instructions.annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `type` | `object` | 是 | 值：`choice` |


### ScoreQuestion  

A quantitative rubric scoring question over discrete numeric levels.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `criteria` | `string array` | 是 | Discrete score levels in the rubric (between 2 and 255 non-empty levels), where 0-based index `i` corresponds to numeric level value `i` and rubric description `criteria[i]`. |
| `instructions` | `DecisionInstructionContent` or `DecisionInstructionContent array` or `string` | 是 | Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required. **Possible Types:** |
| `instructions.text` | `string` | 是 | The text content. |
| `instructions.type` | `object` | 是 | 值：`text` |
| `instructions.annotations` | `Annotation array` | 否 | Citation information for model-generated content. **Possible Types:** |
| `instructions.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `instructions.annotations.document_uri` | `string` | 否 | The URI of the file. |
| `instructions.annotations.file_name` | `string` | 否 | The name of the file. |
| `instructions.annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `instructions.annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `instructions.annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `instructions.annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `instructions.annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `instructions.annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `instructions.annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `instructions.annotations.name` | `string` | 否 | Title of the place. |
| `instructions.annotations.url` | `string` | 否 | URI reference of the place.；The URL. |
| `instructions.annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `instructions.annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `instructions.annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `instructions.annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `instructions.annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `instructions.annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `instructions.annotations.title` | `string` | 否 | The title of the URL. |
| `instructions.annotations.text` | `string` | 否 | The transcribed word. |
| `instructions.annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `instructions.annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `type` | `object` | 是 | 值：`score` |


### Answer  

Decision answer for a single question.

**Polymorphic Types:**


****[ChoiceAnswer](/api-reference/decisions#Resource:ChoiceAnswer)****

Calibrated result for a [`ChoiceQuestion`](/api-reference/decisions#Resource:ChoiceQuestion).


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `choice` | `string` | 是 | Output only. The option ID with the highest probability. |
| `probabilities` | `object` | 是 | Output only. Closed-world normalized probability in `[0, 1]` for each option ID. |
| `confidence` | `number` | 是 | Output only. Closed-world confidence score in `[0, 1]`, equal to the calibrated probability of the winning outcome: - [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`) - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): `p_max` (the highest probability in `probabilities`). |
| `type` | `object` | 是 | 值：`choice` |


****[NoulAnswer](/api-reference/decisions#Resource:NoulAnswer)****

Calibrated result for a [`NoulQuestion`](/api-reference/decisions#Resource:NoulQuestion).


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `noul` | `number` | 是 | Output only. Calibrated probability `P(true)` in `[0.01, 0.99]`. |
| `confidence` | `number` | 是 | Output only. Closed-world confidence score in `[0, 1]`, equal to the calibrated probability of the winning outcome: - [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`) - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): `p_max` (the highest probability in `probabilities`). |
| `type` | `object` | 是 | 值：`noul` |


****[ScoreAnswer](/api-reference/decisions#Resource:ScoreAnswer)****

Calibrated result for a [`ScoreQuestion`](/api-reference/decisions#Resource:ScoreQuestion).


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `score` | `number` | 是 | Output only. Probability-weighted expected score (`sum_k k * probability_k`). |
| `probabilities` | `object` | 是 | Output only. Closed-world normalized probability in `[0, 1]` for each 0-based level index. |
| `legend` | `object` | 是 | Output only. Rubric description for each non-empty 0-based level index. |
| `confidence` | `number` | 是 | Output only. Closed-world confidence score in `[0, 1]`, equal to the calibrated probability of the winning outcome: - [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`) - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): `p_max` (the highest probability in `probabilities`). |
| `type` | `object` | 是 | 值：`score` |


### NoulAnswer  

Calibrated result for a [`NoulQuestion`](/api-reference/decisions#Resource:NoulQuestion).

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `noul` | `number` | 是 | Output only. Calibrated probability `P(true)` in `[0.01, 0.99]`. |
| `confidence` | `number` | 是 | Output only. Closed-world confidence score in `[0, 1]`, equal to the calibrated probability of the winning outcome: - [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`) - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): `p_max` (the highest probability in `probabilities`). |
| `type` | `object` | 是 | 值：`noul` |


### ChoiceAnswer  

Calibrated result for a [`ChoiceQuestion`](/api-reference/decisions#Resource:ChoiceQuestion).

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `choice` | `string` | 是 | Output only. The option ID with the highest probability. |
| `probabilities` | `object` | 是 | Output only. Closed-world normalized probability in `[0, 1]` for each option ID. |
| `confidence` | `number` | 是 | Output only. Closed-world confidence score in `[0, 1]`, equal to the calibrated probability of the winning outcome: - [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`) - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): `p_max` (the highest probability in `probabilities`). |
| `type` | `object` | 是 | 值：`choice` |


### ScoreAnswer  

Calibrated result for a [`ScoreQuestion`](/api-reference/decisions#Resource:ScoreQuestion).

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `score` | `number` | 是 | Output only. Probability-weighted expected score (`sum_k k * probability_k`). |
| `probabilities` | `object` | 是 | Output only. Closed-world normalized probability in `[0, 1]` for each 0-based level index. |
| `legend` | `object` | 是 | Output only. Rubric description for each non-empty 0-based level index. |
| `confidence` | `number` | 是 | Output only. Closed-world confidence score in `[0, 1]`, equal to the calibrated probability of the winning outcome: - [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)` - [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`) - [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): `p_max` (the highest probability in `probabilities`). |
| `type` | `object` | 是 | 值：`score` |


### PromptFeedback  

Feedback from input content filters.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `block_reason` | `string enum` | 否 | Optional. If set, the input was blocked and no answers are returned. 可选值： `safety`: Prompt was blocked due to safety reasons. `other`: Prompt was blocked due to unknown reasons. `blocklist`: Prompt was blocked due to terms from the terminology blocklist. `prohibited_content`: Prompt was blocked due to prohibited content. `image_safety`: Prompt was blocked due to unsafe image content. |
| `block_reason_message` | `string` | 否 | Optional. Optional message detailing the reason for blocking. |
