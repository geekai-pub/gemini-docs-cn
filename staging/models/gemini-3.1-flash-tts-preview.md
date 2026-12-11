---
title: Gemini 3.1 Flash TTS (text-to-speech) preview
description: 
updated: 2026-12-11
---

:::note
`gemini-3.1-flash-tts-preview` is a legacy preview model. For new and
production workloads, migrate to
[Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)
(`gemini-3.8-flash-tts`) or
[Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)
(`gemini-3.8-flash-lite-tts`). See the
[migration guide](/docs/speech-generation#migration).
:::


The Gemini 3.1 Flash TTS Preview model provides powerful, low-latency speech
generation with natural outputs, steerable prompts, and expressive audio
tags for precise narration control.

[Try in Google AI Studio](https://aistudio.google.com?model=gemini-3.1-flash-tts-preview)

## Documentation  

The Gemini 3.1 Flash TTS Preview model introduces expressive [audio tags](/docs/speech-generation#controllable)
for controlling narration, as well as overall improvements to naturalness,
controllability, and multilinguality.

Visit the [Text-to-Speech](/docs/speech-generation) guide for full
coverage of features and capabilities.

## gemini-3.1-flash-tts-preview  


| Property | Description |
| --- | --- |
| Model code | `gemini-3.1-flash-tts-preview` |
| Supported data types | **Inputs** Text **Output** Audio |
| Token limits[[*]](/docs/tokens) | **Input token limit** 8,192 **Output token limit** 16,384 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 不支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 不支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/thinking) 不支持 [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * `gemini-3.1-flash-tts-preview` |
| Latest update | April 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-1-flash-audio/) |
| Pricing | See [Pricing](/docs/models/gemini-3.1-flash-tts-preview#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $1.00 (text) |
| Output price | Free of charge | $20.00 (audio) |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $0.50 (text) |
| Output price | Not available | $10.00 (audio) |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::
