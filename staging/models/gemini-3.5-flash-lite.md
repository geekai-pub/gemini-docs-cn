---
title: Gemini 3.5 Flash-Lite
description: 
updated: 2026-12-11
---

Gemini 3.5 Flash-Lite is a low-latency, cost-effective multimodal model
optimized for high-throughput, low-cost execution for subagent tasks and document parsing. The model supports text, image,
video, audio, and PDF inputs, and is designed for high-volume agentic workflows,
simple data extraction, and applications where latency and API cost are the
primary constraints.

[Try in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-3.5-flash-lite)

## Documentation  

Visit the
[What's new in Gemini 3.6 Flash and 3.5 Flash-Lite](/docs/whats-new-gemini-3.6)
page for full coverage of features and capabilities.

## gemini-3.5-flash-lite  


| Property | Description |
| --- | --- |
| Model code | `gemini-3.5-flash-lite` |
| Supported data types | **Inputs** Text, Image, Video, Audio, and PDF **Output** Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 1,048,576 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 支持 [**Computer use**](/docs/computer-use) 支持 [**Context caching**](/docs/caching) 支持 [**File search**](/docs/file-search) 支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 支持 [**Priority inference**](/docs/priority-inference) 支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-3.5-flash-lite` |
| Latest update | July 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/) |
| Pricing | See [Pricing](/docs/models/gemini-3.5-flash-lite#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $0.30 (text / image / video / audio) |
| Output price (including thinking tokens) | Free of charge | $2.50 |
| Context caching price | Not available | $0.03 $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

**Can be tested in Google AI Studio.

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $0.15 (text / image / video / audio) |
| Output price (including thinking tokens) | Free of charge | $1.25 |
| Context caching price | Not available | $0.015 $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

**Can be tested in Google AI Studio.

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $0.15 (text / image / video / audio) |
| Output price (including thinking tokens) | Not available | $1.25 |
| Context caching price | Not available | $0.02 $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

**Can be tested in Google AI Studio.

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $0.54 (text / image / video / audio) |
| Output price (including thinking tokens) | Free of charge | $4.50 |
| Context caching price | Not available | $0.05 $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

**Can be tested in Google AI Studio.

:::
