---
title: Gemini 3.5 Live translate
description: 
updated: 2026-12-11
---

:::note
[Gemini 4 Live Translate](/docs/models/gemini-4-live-translate)
(`gemini-4-live-translate`) is now available with roughly half the initial wait
time, over 2,000 selectable preset voices, and improved echo handling. See the
[migration guide](/docs/models/gemini-4-live-translate#migrating).
:::


Gemini 3.5 Live Translate is our low-latency, audio-to-audio model optimized for
real-time translation of spoken conversations. It enables seamless,
bidirectional translation with high accuracy and natural voice output.

[Try in Google AI Studio](https://aistudio.google.com/live?model=gemini-3.5-live-translate-preview)

## Documentation  

Visit the [Live Translation](/docs/live-api/live-translate) guide for full
coverage of features and capabilities.

## gemini-3.5-live-translate-preview  


| Property | Description |
| --- | --- |
| Model code | `gemini-3.5-live-translate-preview` |
| Supported data types | **Inputs** Audio (speech) **Output** Audio (translated speech) and Text (transcript) |
| Token limits[[*]](/docs/tokens) | **Input token limit** 131,072 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 不支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 不支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**Live translation**](/docs/live-api/live-translate) 支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/thinking) 不支持 [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 不支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Preview: `gemini-3.5-live-translate-preview` |
| Latest update | June 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-5-audio/) |
| Pricing | See [Pricing](/docs/models/gemini-3.5-live-translate-preview#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $3.50 or $0.0053/min*(audio) |
| Output price (including thinking tokens) | Free of charge | $21.00 or $0.0315/min*(audio) |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::


* Billing is based on total input and output audio token
consumption, calculated at a rate of 25 tokens per second of audio, equating to
an effective price of approximately $0.0368 per minute.
