---
title: Gemini Robotics ER 2
description: 
updated: 2026-12-11
---

Gemini Robotics ER 2 is a vision-language model (VLM) for robotics that
accepts text, image, video, and audio input. It supports spatial reasoning,
video understanding, agentic code execution, multi-step tool
orchestration, and multi-robot coordination.

[Try in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-robotics-er-2-preview)

## Documentation

Visit the [Robotics](/docs/robotics-overview) page for full coverage
of features and capabilities.

## gemini-robotics-er-2-preview  


:::tabs

@tab Tab

| Property | Description |
| --- | --- |
| Model code | `gemini-robotics-er-2-preview` |
| Supported data types | **Inputs** Text, images, video, audio **Output** Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 131,072 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) Not supported [**Code execution**](/docs/code-execution) Supported [**Computer use**](/docs/computer-use) Supported [**Context caching**](/docs/caching) Supported [**File search**](/docs/file-search) Supported [**Function calling**](/docs/function-calling) Supported [**Grounding with Google Maps**](/docs/maps-grounding) Supported [**Grounding with Google Search**](/docs/google-search) Supported [**Image generation**](/docs/image-generation) Not supported [**Live API**](/docs/live-api) Not supported [**Structured outputs**](/docs/structured-output) Supported [**Thinking**](/docs/thinking) Supported [**URL context**](/docs/url-context) Supported |
| Consumption options | [**Batch API**](/docs/batch-api) Supported [**Flex inference**](/docs/flex-inference) Not supported [**Priority inference**](/docs/priority-inference) Not supported |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. Preview: `gemini-robotics-er-2-preview` |
| Latest update | July 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-robotics-er-2/) |
| Pricing | See the Pricing section on this page. |

@tab Tab

| Property | Description |
| --- | --- |
| Model code | `gemini-robotics-er-2-streaming-preview` |
| Supported data types | **Inputs** Text, images, video, audio **Output** Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 131,072 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) Not supported [**Code execution**](/docs/code-execution) Not supported [**Computer use**](/docs/computer-use) Not supported [**Context caching**](/docs/caching) Not supported [**File search**](/docs/file-search) Not supported [**Function calling**](/docs/function-calling) Supported [**Grounding with Google Maps**](/docs/maps-grounding) Not supported [**Grounding with Google Search**](/docs/google-search) Supported [**Image generation**](/docs/image-generation) Not supported [**Live API**](/docs/live-api) Supported [**Structured outputs**](/docs/structured-output) Not supported [**Thinking**](/docs/thinking) Supported [**URL context**](/docs/url-context) Not supported |
| Consumption options | [**Batch API**](/docs/batch-api) Not supported [**Flex inference**](/docs/flex-inference) Not supported [**Priority inference**](/docs/priority-inference) Not supported |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. Preview: `gemini-robotics-er-2-streaming-preview` |
| Latest update | July 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-robotics-er-2/) |
| Pricing | See the Pricing section on this page. |

@tab Tab

| Property | Description |
| --- | --- |
| Model code | `gemini-robotics-er-1.6-preview` |
| Supported data types | **Inputs** Text, images, video, audio **Output** Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 131,072 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) Not supported [**Code execution**](/docs/code-execution) Supported [**Computer use**](/docs/computer-use) Supported [**Context caching**](/docs/caching) Supported [**File search**](/docs/file-search) Supported [**Function calling**](/docs/function-calling) Supported [**Grounding with Google Maps**](/docs/maps-grounding) Supported [**Grounding with Google Search**](/docs/google-search) Supported [**Image generation**](/docs/image-generation) Not supported [**Live API**](/docs/live-api) Not supported [**Structured outputs**](/docs/structured-output) Supported [**Thinking**](/docs/thinking) Supported [**URL context**](/docs/url-context) Supported |
| Consumption options | [**Batch API**](/docs/batch-api) Supported [**Flex inference**](/docs/flex-inference) Supported [**Priority inference**](/docs/priority-inference) Supported |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. Shut down: `gemini-robotics-er-1.6-preview` |
| Latest update | December 2025 |
| Knowledge cutoff | January 2025 |

:::


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $1.00 (text / image / video / audio) through December 31, 2026. \\ $2.00 (text / image / video / audio) starting January 1, 2027. |
| Output price (including thinking tokens) | Free of charge | $5.00 through December 31, 2026. \\ $10.00 starting January 1, 2027. |
| Context caching price | Not available | $0.10 through December 31, 2026. \\ $0.20 starting January 1, 2027. \\ $0.50 / 1,000,000 tokens per hour (storage price) through December 31, 2026. \\ $1.00 / 1,000,000 tokens per hour (storage price) starting January 1, 2027. |
| Grounding with Google Search | Not available | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $0.50 (text / image / video / audio) through December 31, 2026. \\ $1.00 (text / image / video / audio) starting January 1, 2027. |
| Output price (including thinking tokens) | Not available | $2.50 through December 31, 2026. \\ $5.00 starting January 1, 2027. |
| Context caching price | Not available | $0.05 through December 31, 2026. \\ $0.10 starting January 1, 2027. \\ $0.50 / 1,000,000 tokens per hour (storage price) through December 31, 2026. \\ $1.00 / 1,000,000 tokens per hour (storage price) starting January 1, 2027. |
| Grounding with Google Search | Not available | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::
