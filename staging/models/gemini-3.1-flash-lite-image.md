---
title: Gemini 3.1 Flash Lite image
description: 
updated: 2026-12-11
---

**Nano Banana 2 Lite** is designed as the efficiency specialist of the image
generation family, offering ultra-low latency and cost-effective image
generation and editing. By targeting a sub-2 second latency and significantly
reduced TPU compute costs, this model enables high-volume interactive developer
use cases and real-time consumer applications.

**Key capabilities:**

*   **Sub-2 second end-to-end latency**
*   **Interleaved generation and editing** with native support for Text -> Text + Image(s) and Image + Text -> Text + Image(s).
*   **Optimized for lower resolutions** of 1K (1024x1024px).
*   Supports a discrete set of **14 aspect ratios** including standard formats.
*   **Fast multi-turn local edits** (swapping colors, sticker creation, background adjustments).
*   Maintains high character alignment matching original Nano Banana standards.
*   New `1:1`, `3:2`, `2:3`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `21:9` aspect ratios.
*   Supported `image_size` values: `1024px` (1K). *(Note: 2K and 4K are unsupported).*
*   **SynthID watermarking (Always On) + C2PA**.

[Try in Google AI Studio](https://aistudio.google.com?model=gemini-3.1-flash-lite-image)

## Documentation  

Visit the [Image generation](/docs/image-generation) page for full
coverage of features and capabilities.

## gemini-3.1-flash-lite-image  


| Property | Description |
| --- | --- |
| Model code | `gemini-3.1-flash-lite-image` |
| Supported data types | **Inputs** Text, Image, Video, and PDF **Output** Image and Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 65,536 **Output token limit** 4,096 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 不支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 不支持 [**Image generation**](/docs/image-generation) 支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/thinking) 支持Supported (minimal and high) [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-3.1-flash-lite-image` |
| Latest update | June 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-1-flash-lite-image/) |
| Pricing | See [Pricing](/docs/models/gemini-3.1-flash-lite-image#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $0.25 (text/image/video) |
| Output price | Not available | $1.50 (text and thinking) $30.00 (images) Equivalent to $0.0336 per 1K resolution image* |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $0.125 (text/image/video) |
| Output price | Not available | $0.75 (text and thinking) $15.00 (images) Equivalent to $0.0168 per 1K resolution image* |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::


* Image output is priced at $30 per 1,000,000 tokens. Output
images at 1K (1024x1024px) consume 1120 tokens and are equivalent to $0.0336 per
image.
