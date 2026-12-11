---
title: Gemini 3 Flash preview
description: 
updated: 2026-12-11
---

The best model in the world for multimodal understanding, and our most powerful
agentic and vibe-coding model yet, delivering richer visuals and deeper
interactivity, all built on a foundation of state-of-the-art reasoning.

[Try in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-3-flash-preview)

## Documentation  

Visit the [Gemini 3 Developer Guide](/docs/latest-model) page for full coverage
of features and capabilities.

## gemini-3-flash-preview  


| Property | Description |
| --- | --- |
| Model code | `gemini-3-flash-preview` |
| Supported data types | **Inputs** Text, Image, Video, Audio, and PDF **Output** Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 1,048,576 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 支持 [**Computer use**](/docs/computer-use) 支持 [**Context caching**](/docs/caching) 支持 [**File search**](/docs/file-search) 支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 支持 [**Priority inference**](/docs/priority-inference) 支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * `Preview: gemini-3-flash-preview` |
| Latest update | December 2025 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-flash/) |
| Pricing | See [Pricing](/docs/models/gemini-3-flash-preview#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $0.50 (text / image / video) $1.00 (audio) |
| Output price (including thinking tokens) | Free of charge | $3.00 |
| Context caching price | Free of charge | $0.05 (text / image / video) $0.10 (audio) $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $0.25 (text / image / video) $0.50 (audio) |
| Output price (including thinking tokens) | Not available | $1.50 |
| Context caching price | Not available | *Same as Standard* $0.05 (text / image / video) $0.10 (audio) $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $0.25 (text / image / video) $0.50 (audio) |
| Output price (including thinking tokens) | Not available | $1.50 |
| Context caching price | Not available | *Same as Standard* $0.05 (text / image / video) $0.10 (audio) $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $0.90 (text / image / video) $1.80 (audio) |
| Output price (including thinking tokens) | Free of charge | $5.40 |
| Context caching price | Free of charge | $0.09 (text / image / video) $0.18 (audio) $1.80 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::


* A customer-submitted request to Gemini may result in one or
more queries to Google Search. You will be charged for each individual search
query performed.

**Can be tested in Google AI Studio.
