---
title: Gemini 4 Carbon
description: 
updated: 2026-12-11
---

Gemini 4 Carbon (`gemini-4-carbon`) is our most capable reasoning model, built for complex software engineering, mathematical and scientific problem solving, high factual accuracy, autonomous multi-step agents, and long decode up to 1M tokens.

[Try in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-carbon)


:::note
Use your coding agent to migrate to Gemini 4 Carbon:

```prompt
Migrate this project to gemini-4-carbon using https://aistudio.google.com/docs/models/gemini-4-carbon and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


## Documentation  

Visit the [What's new in Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon) page
for full coverage of features, API changes, and migration guidance, or read [Choosing a model](/docs/choosing-a-model) to compare Carbon against Neon, Hydrogen, and Flash-Lite.

## gemini-4-carbon  


| Property | Description |
| --- | --- |
| Model code | `gemini-4-carbon` |
| Supported data types | **Inputs** Text, Image, Video, Audio, and [Documents](/docs/document-processing) (PDF, Office, OpenDocument) **Output** Text |
| Token limits[[*]](/docs/tokens) | **Context window (unified input and output token limit)** 1,048,576 **Max output** 65,536 (default synchronous) / up to 1,048,576 (with [long decode](/docs/long-decode)) |
| Capabilities | [**Agentic video understanding**](/docs/video-understanding#agentic-video-understanding) 支持 [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 支持 [**Computer use**](/docs/computer-use) 支持 [**Context caching**](/docs/caching) 支持 Note: Explicit caching is not supported. [**File search**](/docs/file-search) 支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 支持 [**Thinking**](/docs/thinking) 支持 [**Tool retrieval**](/docs/tool-retrieval) 支持 [**URL context**](/docs/url-context) 支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 支持 [**Priority inference**](/docs/priority-inference) 支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-4-carbon` |
| Latest update | November 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-4-carbon/) |
| Pricing | See [Pricing](/docs/models/gemini-4-carbon#pricing) below. |


## Pricing  


:::note
Gemini 4 Carbon is not available on the Free tier. Every token the model processes is counted and billed, including thinking tokens and internal tool system instructions and function declarations when using grounding.
:::


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $4.00 |
| Output price (including thinking tokens) | Not available | $20.00 |
| Context caching price | Not available | $0.20 Implicit caching only (explicit caching is not supported). |
| Grounding with Google Search* | Not available | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | Not available | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $2.00 |
| Output price (including thinking tokens) | Not available | $10.00 |
| Context caching price | Not available | $0.10 Implicit caching only (explicit caching is not supported). |
| Used to improve our products | Not available | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $2.00 |
| Output price (including thinking tokens) | Not available | $10.00 |
| Context caching price | Not available | $0.10 Implicit caching only (explicit caching is not supported). |
| Used to improve our products | Not available | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $7.20 |
| Output price (including thinking tokens) | Not available | $36.00 |
| Context caching price | Not available | $0.36 Implicit caching only (explicit caching is not supported). |
| Grounding with Google Search* | Not available | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | Not available | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

:::
