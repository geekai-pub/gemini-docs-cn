---
title: Gemini 4 Live Translate
description: 
updated: 2026-12-11
---

Gemini 4 Live Translate (`gemini-4-live-translate`) is a real-time
speech-to-speech translation model on the [Gemini Live API](/docs/live-api). It
translates spoken conversations across more than 70 languages (4,900+ language
pairs) and cuts initial wait time roughly in half compared to Gemini 3.5 Live
Translate, starting in under two seconds.

By default, the model uses instant voice replication to mirror each speaker's
tone, pacing, and pitch. You can instead select a preset voice from the extended
voice library (over 2,000 preset voices) in `speechConfig` for a fixed output
voice across long sessions. Voices created via the Voices API
(`POST /v1beta/voices`) are not supported. Improved speaker echo handling also
helps the model ignore its own translated audio on speakers and wearables.


:::important
**Live API (WebSocket) and audio-only input:** `gemini-4-live-translate` is only
available through the [Live API](/docs/live-api) (`BidiGenerateContent` /
`BidiGenerateContentConstrained` over WebSockets) and accepts **audio input
only**. Unary `generateContent`, `streamGenerateContent`, and the Interactions
API are **not supported** and return `400`.
:::


[Try in Google AI Studio](https://aistudio.google.com/live?model=gemini-4-live-translate)

## Documentation  

Read the [Live translation](/docs/live-api/live-translate) guide for setup,
voice selection, and configuration details.

## gemini-4-live-translate  


| Property | Description |
| --- | --- |
| Model code | `gemini-4-live-translate` |
| Supported data types | **Inputs** Audio (speech) **Output** Audio (translated speech) and Text (transcript) |
| Token and session limits[[*]](/docs/tokens) | **Input token limit** 16,384 **Output token limit** 32,768 **Maximum session duration** 60 minutes (sends [`GoAway`](/docs/live-api/session-management#goaway-message) ~50 seconds before disconnect) **Client inactivity timeout** 120 seconds (closes with WebSocket `1008` / HTTP `409 ABORTED`, no `GoAway`; see [Session lifecycle](/docs/live-api/live-translate#session-lifecycle)) |
| Capabilities | [**Audio generation**](/docs/speech-generation) 支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 不支持 [**`generateContent`**](/api-reference/generate-content) 不支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 不支持 [**Image generation**](/docs/image-generation) 不支持 [**Interactions API**](/docs/interactions-overview) 不支持 [**Live API**](/docs/live-api) 支持 [**Live translation**](/docs/live-api/live-translate) 支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/thinking) 不支持 [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 不支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-4-live-translate` |
| Latest update | December 2026 |
| Pricing | See [Pricing](/docs/models/gemini-4-live-translate#pricing) below and [Rate limits](/docs/rate-limits#gemini-4-live-translate). |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $3.50 or $0.0053/min*(audio) |
| Output price | Free of charge | $21.00 or $0.0315/min*(audio) |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::


* Billing is based on total input and output audio token
consumption, calculated at a rate of 25 tokens per second of audio, equating to
an effective price of approximately $0.0368 per minute.

## Migrating from Gemini 3.5 Live Translate  

Gemini 4 Live Translate is a drop-in upgrade from
[`gemini-3.5-live-translate-preview`](/docs/models/gemini-3.5-live-translate-preview).
Token pricing is unchanged, and Tier 2 and Tier 3 TPM limits increase.

*   **Model string:** Replace `gemini-3.5-live-translate-preview` with
    `gemini-4-live-translate`. No other code changes are required.
*   **Optional extended voice library:** Keep instant voice replication
    (default) or set `speechConfig` with a preset voice name from the extended
    voice library (`GET /v1beta/voices?type=prebuilt`) for a fixed output voice.
    Voices created via the Voices API are not supported. See
    [Choosing a voice for translated audio](/docs/live-api/live-translate#choosing-a-voice).
