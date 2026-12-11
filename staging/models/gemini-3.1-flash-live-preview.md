---
title: Gemini 3.1 Flash live preview
description: 
updated: 2026-12-11
---

Gemini 3.1 Flash Live Preview is our legacy preview audio-to-audio model for
real-time dialogue and voice-first AI applications.


:::note
 For new applications and production workloads, we
recommend migrating to [Gemini 3.8 Live](/docs/models/gemini-3.8-live)
(`gemini-3.8-live`) or
[Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking)
(`gemini-3.8-live-extended-thinking`). 
:::


[Try in Google AI Studio](https://aistudio.google.com/live?model=gemini-3.1-flash-live-preview)

## Documentation  

Visit the [Live API](/docs/live-api) guide for full coverage
of features and capabilities.

## gemini-3.1-flash-live-preview  


| Property | Description |
| --- | --- |
| Model code | `gemini-3.1-flash-live-preview` |
| Supported data types | **Inputs** Text, images, audio **Output** Text and audio |
| Token limits[[*]](/docs/tokens) | **Input token limit** 131,072 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 不支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Preview: `gemini-3.1-flash-live-preview` |
| Latest update | March 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-1-flash-audio/) |
| Pricing | See [Pricing](/docs/models/gemini-3.1-flash-live-preview#pricing) below. |


## Pricing  


| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $0.75 (text) $3.00 or $0.005/min (audio) $1.00 or $0.002/min (image/video) |
| Output price (including thinking tokens) | Free of charge | $4.50 (text) $12.00 or $0.018/min (audio) |
| Grounding with Google Search* | Supported | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |


* A customer-submitted request to Gemini may result in one or
more queries to Google Search. You will be charged for each individual search
query performed.

## Migrating from Gemini 2.5 Flash Live  

Gemini 3.1 Flash Live Preview is optimized for low-latency, real-time dialogue.
When migrating from `gemini-2.5-flash-native-audio-preview-12-2025`, consider
the following:

- **Model string**: Update your model string from
  `gemini-2.5-flash-native-audio-preview-12-2025` to
  `gemini-3.1-flash-live-preview`.

- **Thinking configuration**: Gemini 3.1 uses `thinkingLevel` (with settings
  like `minimal`, `low`, `medium`, and `high`) instead of `thinkingBudget`.
  The default is `minimal` to optimize for lowest latency. See
  [Thinking levels and budgets](/docs/thinking?generate-content=true#levels-budgets).

- **Server events**: A single
  [`BidiGenerateContentServerContent`](/api-reference/live#BidiGenerateContentServerContent)
  event can now contain multiple content parts simultaneously (for example,
  audio chunks and transcript). Update your code to process all parts in each
  event to avoid missing content.

-   **Client content**: `send_client_content` is supported for appending text or
    structured context turns mid-session as well as seeding initial history
    (setting
    [`initial_history_in_client_content`](/api-reference/live#HistoryConfig)
    in
    [`history_config`](/api-reference/live#BidiGenerateContentSetup)).
    You can also use
    [`send_realtime_input`](/api-reference/live#BidiGenerateContentRealtimeInput)
    to stream realtime text, audio, or video chunks. See
    [Incremental content updates](/docs/live-api/capabilities#incremental-updates).

-   **Turn coverage**: Defaults to
    [`TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`](/api-reference/live#RealtimeInputConfig)
    instead of `TURN_INCLUDES_ONLY_ACTIVITY`. The model's turn now includes
    detected audio activity and all video frames. If your application currently
    sends a constant stream of video frames, you may want to update your
    application to only send video frames when there is audio activity to avoid
    incurring additional costs.

- **Async function calling**: Not yet supported. Function calling is
  synchronous only. The model will not start responding until you've sent
  the tool response. See
  [Async function calling](/docs/live-api/tools#async-function-calling).

- **Proactive audio and affective dialogue**: These features are not yet
  supported in Gemini 3.1 Flash Live. Remove any configuration for these
  features from your code. See
  [Proactive audio](/docs/live-api/capabilities#proactive-audio) and
  [Affective dialogue](/docs/live-api/capabilities#affective-dialog).


For a detailed feature comparison, see the
[Model comparison](/docs/live-api/capabilities#model-comparison) table in the capabilities
guide.
