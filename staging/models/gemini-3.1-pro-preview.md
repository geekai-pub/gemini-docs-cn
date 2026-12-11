---
title: Gemini 3.1 Pro preview
description: 
updated: 2026-12-11
---

Built to refine the performance and reliability of the Gemini 3 Pro series,
Gemini 3.1 Pro Preview provides better thinking, improved token
efficiency, and a more grounded, factually consistent experience. It's optimized
for software engineering behavior and usability, as well as agentic workflows
requiring precise tool usage and reliable multi-step execution across real-world
domains.

[Try in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-pro-preview)

## Documentation  

Visit the [Gemini 3 Developer Guide](/docs/latest-model) page for full coverage
of features and capabilities.

## gemini-3.1-pro-preview  


| Property | Description |
| --- | --- |
| Model code | `gemini-3.1-pro-preview` |
| Supported data types | **Inputs** Text, Image, Video, Audio, and PDF **Output** Text |
| Token limits[[*]](/docs/tokens) | **Input token limit** 1,048,576 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 支持 [**Context caching**](/docs/caching) 支持 [**File search**](/docs/file-search) 支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 支持 [**Priority inference**](/docs/priority-inference) 支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Preview: `gemini-3.1-pro-preview` * Preview: [`gemini-3.1-pro-preview-customtools`](/docs/models/gemini-3.1-pro-preview#gemini-31-pro-preview-customtools) |
| Latest update | February 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-1-pro/) |
| Pricing | See [Pricing](/docs/models/gemini-3.1-pro-preview#pricing) below. |


### gemini-3.1-pro-preview-customtools  

For those building with a mix of bash and custom tools, Gemini 3.1 Pro
Preview comes with a separate endpoint available via the API called
`gemini-3.1-pro-preview-customtools`. This endpoint is better at prioritizing
your custom tools (for example `view_file` or `search_code`).

Note that while `gemini-3.1-pro-preview-customtools` is optimized for agentic
workflows that use custom tools and bash, you may see quality fluctuations in
some use cases which don't benefit from such tools.

## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $2.00, prompts <= 200k tokens $4.00, prompts > 200k tokens |
| Output price (including thinking tokens) | Not available | $12.00, prompts <= 200k tokens $18.00, prompts > 200k |
| Context caching price | Not available | $0.20, prompts <= 200k tokens $0.40, prompts > 200k $4.50 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | Not available | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

**Can be tested in Google AI Studio.

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $1.00, prompts <= 200k tokens $2.00, prompts > 200k tokens |
| Output price (including thinking tokens) | Not available | $6.00, prompts <= 200k tokens $9.00, prompts > 200k |
| Context caching price | Not available | *Same as Standard* $0.20, prompts <= 200k tokens $0.40, prompts > 200k $4.50 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | Not available | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

**Can be tested in Google AI Studio.

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $1.00, prompts <= 200k tokens $2.00, prompts > 200k tokens |
| Output price (including thinking tokens) | Not available | $6.00, prompts <= 200k tokens $9.00, prompts > 200k |
| Context caching price | Not available | *Same as Standard* $0.20, prompts <= 200k tokens $0.40, prompts > 200k $4.50 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | Not available | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

**Can be tested in Google AI Studio.

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Not available | $3.60, prompts <= 200k tokens $7.20, prompts > 200k tokens |
| Output price (including thinking tokens) | Not available | $21.60, prompts <= 200k tokens $32.40, prompts > 200k |
| Context caching price | Not available | $0.36, prompts <= 200k tokens $0.72, prompts > 200k $8.10 / 1,000,000 tokens per hour (storage price) |
| Grounding with Google Search* | Not available** | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Grounding with Google Maps | Not available** | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | Not available | [No](/docs/terms) |


*A customer-submitted request to Gemini may result in one or
   more queries to Google Search. You will be charged for each individual search
   query performed.

**Can be tested in Google AI Studio.

:::
