---
title: Gemini 2.5 Pro
description: 
updated: 2026-12-11
---

:::warning
Gemini 2.5 Pro (`gemini-2.5-pro`) is
[deprecated](/docs/deprecations#gemini-2.5-pro-models) and is no longer
available to select in Google AI Studio. API requests to `gemini-2.5-pro`
automatically route to the replacement model,
[Gemini 3.8 Flash (`gemini-3.8-flash`)](/docs/models/gemini-3.8-flash), at
[Gemini 3.8 Flash rates](/docs/pricing#gemini-3.8-flash).

Update your model string to `gemini-3.8-flash` and review the
[Gemini 3.8 Flash migration guide](/docs/whats-new-gemini-3.8#migrate-to-gemini-3-8-flash).
Breaking API changes include function calling and `thought_signature`
validation, `thinking_level` replacing `thinking_budget`, and removed sampling
parameters and prefilled model turns.
:::


Gemini 2.5 Pro is a deprecated earlier-generation thinking model that reasoned
over complex problems in code, math, and STEM. It also analyzed large datasets,
codebases, and documents using long context.

## gemini-2.5-pro  


| Property | Description |
| --- | --- |
| Model code | `gemini-2.5-pro` |
| Supported data types | **Inputs** Audio, images, video, text, and PDF **Output** Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 1,048,576 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 支持 [**Context caching**](/docs/caching) 支持 [**File search**](/docs/file-search) 支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 支持 [**Priority inference**](/docs/priority-inference) 支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Deprecated: `gemini-2.5-pro` (automatically routed to `gemini-3.8-flash`) |
| Latest update | June 2025 |
| Knowledge cutoff | January 2025 |
