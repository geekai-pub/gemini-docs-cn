---
title: Gemini 3.1 Flash image
description: 
updated: 2026-12-11
---

**Nano Banana 2** provides high-quality image generation and conversational
editing at a mainstream price point and low latency. It serves as the
high-efficiency counterpart to [Gemini 3 Pro Image](/docs/models/gemini-3-pro-image), optimized for speed and
high-volume developer use cases.

**Key updates:**

* New output resolution options:
  * New support for 0.5K, 2K and 4K, default 1K

* New Image Search Grounding:
  * Integration of both text and image search results to inform generation with
    real-time web data

  * Supported with Thinking on or off


* New 1:4, 4:1, 1:8 and 8:1 aspect ratios
* Improved aspect ratio adherence
* Improved image quality and consistency
* Improved i18n text rendering

[Try in Google AI Studio](https://aistudio.google.com?model=gemini-3.1-flash-image)

## Documentation  

Visit the [Image generation](/docs/image-generation) page for full
coverage of features and capabilities.

## gemini-3.1-flash-image  


| Property | Description |
| --- | --- |
| Model code | `gemini-3.1-flash-image` |
| Supported data types | **Inputs** Text, Image, Video, and PDF **Output** Image and Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 131,072 **Output token limit** 32,768 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 不支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-3.1-flash-image` |
| Latest update | February 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-1-flash-image/) |
| Pricing | See [Pricing](/docs/models/gemini-3.1-flash-image#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $0.50 (text/image) |
| Output price | Not available | $3 (text and thinking) $60.00 (images) Equivalent to $0.045 per 0.5K image $0.067 per 1K image, $0.101 per 2K image, and $0.151 per 4K image. |
| Grounding with Google Web and Image Search** | Not available*** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests for text and image-based grounding (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::


* Image output is priced at $60 per 1,000,000 tokens. Output
images at 0.5K (512px) consume 747 tokens and are equivalent to $0.045 per
image. Output images at 1K (1024x1024px) consume 1120 tokens and are equivalent
to $0.067 per image. Output images at 2K (2048x2048px) consume 1680 tokens and
are equivalent to $0.101 per image. Output images at 4K (4096x4096px) consume
2520 tokens and are equivalent to $0.151 per image.

** A customer-submitted request to Gemini may result in one
or more queries to Google Search. You will be charged for each individual search
query performed. Retrieved context (text or images) provided by Grounding with
Google Search is not charged as input tokens.

***Can be tested in Google AI Studio.
