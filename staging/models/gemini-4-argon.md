---
title: Gemini 4 Argon
description: 
updated: 2026-12-11
---

:::warning
Gemini 4 Argon (`gemini-4-argon`) is
[deprecated](/docs/deprecations#gemini-4-models). Effective December 15, 2026,
it will no longer be available to select in Google AI Studio. API requests to
`gemini-4-argon` will automatically route to
[Gemini 4 Carbon (`gemini-4-carbon`)](/docs/models/gemini-4-carbon) at
[Gemini 4 Carbon rates](/docs/pricing#gemini-4-carbon).

Both models share the same API schema, rate limits, and Standard, Batch, Flex,
and Priority rates. `gemini-4-carbon` can spend more thinking tokens. Review the
[Gemini 4 Carbon migration guide](/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon)
or the
[Gemini 4 Neon migration guide](/docs/whats-new-gemini-4-neon#migrate-from-gemini-4)
before December 15, 2026. Update your model string to `gemini-4-carbon`, or use
[Gemini 4 Neon (`gemini-4-neon`)](/docs/models/gemini-4-neon) for faster
responses.
:::


Gemini 4 Argon (`gemini-4-argon`) is a deprecated Gemini 4 frontier reasoning model. Starting December 15, 2026, API requests automatically route to [Gemini 4 Carbon](/docs/models/gemini-4-carbon). Like Carbon, it supports a unified 1M-token context window and [long decode](/docs/long-decode) up to 1M tokens.

## Documentation  

Visit [What's new in Gemini 4 Argon](/docs/whats-new-gemini-4-argon) for reference coverage of features and API details. For upgrade options, see the [Gemini 4 Carbon migration guide](/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon) or [Choosing a model](/docs/choosing-a-model).

## gemini-4-argon  


| Property | Description |
| --- | --- |
| Model code | `gemini-4-argon` |
| Supported data types | **Inputs** Text, Image, Video, Audio, and [Documents](/docs/document-processing) (PDF, Office, OpenDocument) **Output** Text |
| Token limits[[*]](/docs/tokens) | **Context window (unified input and output token limit)** 1,048,576 **Max output** 65,536 (default synchronous) / up to 1,048,576 (with [long decode](/docs/long-decode)) |
| Capabilities | [**Agentic video understanding**](/docs/video-understanding#agentic-video-understanding) 支持 [**Audio generation**](/docs/speech-generation) 不支持 [**Code execution**](/docs/code-execution) 支持 [**Computer use**](/docs/computer-use) 支持 [**Context caching**](/docs/caching) 支持 Note: Explicit caching is not supported. [**File search**](/docs/file-search) 支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**Structured outputs**](/docs/structured-output) 支持 [**Thinking**](/docs/thinking) 支持 [**Tool retrieval**](/docs/tool-retrieval) 支持 [**URL context**](/docs/url-context) 支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 支持 [**Flex inference**](/docs/flex-inference) 支持 [**Priority inference**](/docs/priority-inference) 支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Deprecated: `gemini-4-argon` (effective December 15, 2026, automatically routed to `gemini-4-carbon`) |
| Latest update | October 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-4-argon/) |
| Pricing | See [Pricing](/docs/models/gemini-4-argon#pricing) below. |


## Pricing  


:::note
Gemini 4 Argon is not available on the Free tier. Every token the model processes is counted and billed, including thinking tokens and internal tool system instructions and function declarations when using grounding.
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

@tab Tab

:::note
The Gemini API Contributor Tier is offered as a private preview on an
    invite-only basis. Speed and reliability are equivalent to
    [Standard Tier inference](/docs/optimization). Eligible users will be invited by
    email and see a callout in AI Studio.
:::


| Feature | Free Tier | Paid Tier, per 1M tokens in USD* |
| --- | --- | --- |
| Input price | Not available | $2.00 |
| Output price (including thinking tokens) | Not available | $10.00 |
| Context caching price | Not available | $0.10 Implicit caching only (explicit caching is not supported). |
| Used to improve our products | Not available | [Yes](/docs/logs-policy#contributor-tier) |


*Discounts and model availability are subject to change.

:::
