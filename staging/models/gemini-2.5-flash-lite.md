---
title: Gemini 2.5 Flash-Lite
description: 
updated: 2026-12-11
---

:::note
To ensure reliable performance for everyone, we are limiting access to the 2.5
models to users who have actively used them in the past. `gemini-2.5-flash-lite`
is not deprecated and will continue to be served until further notice through
the API. For any new projects, use our latest models: Gemini 4 Hydrogen or 3.5
Flash-Lite. This helps us maintain sufficient capacity for both ongoing legacy
workflows and new applications.
:::


Our most cost-efficient multimodal model, offering the fastest performance for
high-frequency, lightweight tasks. Gemini 2.5 Flash-Lite is best for high-volume
classification, simple data extraction, and extremely low-latency applications
where budget and speed are the primary constraints.

[Try in Google AI Studio](https://aistudio.google.com?model=gemini-2.5-flash-lite)

## gemini-2.5-flash-lite  


| Property | Description |
| --- | --- |
| Model code | `gemini-2.5-flash-lite` |
| Supported data types | **Inputs** Text, image, video, audio, PDF **Output** Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 1,048,576 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 支持 [**Context caching**](/docs/caching) 支持 [**File search**](/docs/file-search) 支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 支持 [**Priority inference**](/docs/priority-inference) 支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-2.5-flash-lite` * Shut down: [gemini-2.5-flash-lite-preview-09-2025](/docs/models/gemini-2.5-flash-lite-preview-09-2025) |
| Latest update | July 2025 |
| Knowledge cutoff | January 2025 |
| Pricing | See [Pricing](/docs/models/gemini-2.5-flash-lite#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price (text, image, video) | Free of charge | $0.10 (text / image / video) $0.30 (audio) |
| Output price (including thinking tokens) | Free of charge | $0.40 |
| Context caching price | Not available | $0.01 (text / image / video) $0.03 (audio) $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search | Free of charge, up to 500 RPD (limit shared with Flash RPD) | 1,500 RPD (free, limit shared with Flash RPD), then $35 / 1,000 grounded prompts |
| Grounding with Google Maps | 500 RPD | 1,500 RPD (free), then $25 / 1,000 grounded prompts |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price (text, image, video) | Not available | $0.05 (text / image / video) $0.15 (audio) |
| Output price (including thinking tokens) | Not available | $0.20 |
| Context caching price | Not available | $0.01 (text / image / video) $0.03 (audio) $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search | Not available | 1,500 RPD (free, limit shared with Flash RPD), then $35 / 1,000 grounded prompts |
| Grounding with Google Maps | Not available | Not available |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price (text, image, video) | Not available | $0.05 (text / image / video) $0.15 (audio) |
| Output price (including thinking tokens) | Not available | $0.20 |
| Context caching price | Not available | $0.01 (text / image / video) $0.03 (audio) $1.00 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search | Not available | 1,500 RPD (free, limit shared with Flash RPD), then $35 / 1,000 grounded prompts |
| Grounding with Google Maps | Not available | Not available |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price (text, image, video) | Free of charge | $0.18 (text / image / video) $0.54 (audio) |
| Output price (including thinking tokens) | Free of charge | $0.72 |
| Context caching price | Not available | $0.018 (text / image / video) $0.054 (audio) $1.80 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search | Free of charge, up to 500 RPD (limit shared with Flash RPD) | 1,500 RPD (free, limit shared with Flash RPD), then $35 / 1,000 grounded prompts |
| Grounding with Google Maps | 500 RPD | 1,500 RPD (free), then $25 / 1,000 grounded prompts |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::
