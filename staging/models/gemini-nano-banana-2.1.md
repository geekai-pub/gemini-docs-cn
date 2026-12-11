---
title: Gemini Nano Banana 2.1
description: 
updated: 2026-12-11
---

**Gemini Nano Banana 2.1** (`gemini-nano-banana-2.1`) is a high-efficiency image
generation and conversational editing model. An update to Nano Banana 2
([Gemini 3.1 Flash Image](/docs/models/gemini-3.1-flash-image)), it maintains
Flash-level speed and cost efficiency while delivering significant improvements
in visual quality, prompt adherence, multi-turn character consistency, and text
rendering. It serves as the more efficient counterpart to
[Gemini 3 Pro Image](/docs/models/gemini-3-pro-image) (Nano Banana Pro). For new
projects that need native alpha transparency, layer decomposition, or object
segmentation, use [Gemini Nano Banana 3](/docs/models/gemini-nano-banana-3)
(`gemini-nano-banana-3`).

**Key updates:**

*   Improved visual quality and realism across `1K`, `2K`, and `4K` output
    resolutions (default `1K`)
*   Fixed tiling artifacts on wide and panoramic aspect ratios (`1:4`, `4:1`,
    `1:8`, `8:1`) at `2K` and `4K` resolutions
*   Enhanced text rendering and infographic layout accuracy
*   Multi-image fusion supporting up to 14 reference images (character
    consistency for up to 4 characters and object fidelity for up to 10 objects)
*   Grounding with Google Web and Image Search
*   Configurable Thinking levels (`minimal`, `medium` default, and `high`)

[Try in Google AI Studio](https://aistudio.google.com?model=gemini-nano-banana-2.1)


:::note
Use your coding agent to migrate to Gemini Nano Banana 2.1:

```prompt
Migrate this project's image generation code to gemini-nano-banana-2.1 using https://aistudio.google.com/docs/models/gemini-nano-banana-2.1 and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


## Documentation  

Visit the [Image generation](/docs/image-generation) page for full coverage of
features and capabilities.

## gemini-nano-banana-2.1  


| Property | Description |
| --- | --- |
| Model code | `gemini-nano-banana-2.1` |
| Supported data types | **Inputs** Text, Image, Video, and PDF **Output** Image and Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 131,072 **Output token limit** 32,768 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 不支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-nano-banana-2.1` |
| Latest update | October 2026 |
| Pricing | See [Pricing](/docs/models/gemini-nano-banana-2.1#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $1.50 (text/image/video) |
| Output price | Not available | $7.50 (text and thinking) $30.00 (images) Equivalent to $0.0336 per 1K image, $0.0504 per 2K image, and $0.113 per 4K image*. |
| Grounding with Google Web and Image Search** | Not available | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests for text and image-based grounding (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $0.75 (text/image/video) |
| Output price | Not available | $3.75 (text and thinking) $15.00 (images) Equivalent to $0.0168 per 1K image, $0.0252 per 2K image, and $0.0567 per 4K image*. |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::


* Image output is priced at $30 per 1,000,000 tokens
(Standard) and $15 per 1,000,000 tokens (Batch). Output images at 1K
(1024x1024px) consume 1120 tokens and are equivalent to $0.0336 per image.
Output images at 2K (2048x2048px) consume 1680 tokens and are equivalent to
$0.0504 per image. Output images at 4K (4096x4096px) consume 3780 tokens and are
equivalent to $0.113 per image.

** A customer-submitted request to Gemini may result in one
or more queries to Google Search. You will be charged for each individual search
query performed. Retrieved context (text or images) provided by Grounding with
Google Search is not charged as input tokens.
