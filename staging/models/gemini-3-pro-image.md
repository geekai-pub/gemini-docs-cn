---
title: Gemini 3 Pro image
description: 
updated: 2026-12-11
---

**Nano Banana Pro** is a sophisticated reasoning-driven engine for
professional-grade image editing and generation, offering studio-quality
precision and advanced creative control. Nano Banana Pro is best for complex
graphic design, high-fidelity product mockups, and factual data visualizations
that require accurate text rendering and real-world grounding via Google Search.

[Try in Google AI Studio](https://aistudio.google.com?model=gemini-3-pro-image)

## Documentation  

Visit the [Image generation](/docs/image-generation) page for full
coverage of features and capabilities.

## gemini-3-pro-image  


| Property | Description |
| --- | --- |
| Model code | `gemini-3-pro-image` |
| Supported data types | **Inputs** Image and Text **Output** Image and Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 65,536 **Output token limit** 32,768 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 不支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-3-pro-image` |
| Latest update | November 2025 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-pro-image/) |
| Pricing | See [Pricing](/docs/models/gemini-3-pro-image#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $2.00 (text/image), equivalent to $0.0011 per image* |
| Output price | Not available | $12.00 (text and thinking) $120.00 (images) Equivalent to $0.134 per 1K/2K image and $0.24 per 4K image |
| Grounding with Google Search*** | Not available**** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Used to improve our products | N/A | [No](/docs/terms) |

:::


*Image input is set at 560 tokens or $0.0011 per image.

** Image output is priced at $120 per 1,000,000 tokens.
Output images from 1024x1024px (1K) and up to 2048x2048px (2K) consume 1120
tokens and are equivalent to $0.134 per image. Output images up to 4096x4096px
(4K) consume 2000 tokens and are equivalent to $0.24 per image.

*** A customer-submitted request to Gemini may result in one
or more queries to Google Search. You will be charged for each individual search
query performed.

****Can be tested in Google AI Studio.
