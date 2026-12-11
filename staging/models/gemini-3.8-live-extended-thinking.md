---
title: Gemini 3.8 Live Extended Thinking
description: 
updated: 2026-12-11
---

:::note
[Gemini 4 Live](/docs/models/gemini-4-live) (`gemini-4-live`) is now available,
unifying fast default mode and configurable thinking levels (`LOW`,
`MEDIUM`, `HIGH`) on a single endpoint. See the
[migration guide](/docs/models/gemini-4-live#migrating).
:::


Gemini 3.8 Live Extended Thinking (`gemini-3.8-live-extended-thinking`) is our
high-reasoning audio-to-audio Live API model for complex, multi-step problem
solving during real-time voice interactions. It processes configurable
background reasoning (`low`, `medium`, `high`), thought summaries, and
asynchronous tool calls while streaming continuous audio responses.

For low-latency conversational voice experiences without background reasoning
delays, see [Gemini 3.8 Live](/docs/models/gemini-3.8-live).

[Try in Google AI Studio](https://aistudio.google.com/live?model=gemini-3.8-live-extended-thinking)

## Documentation  

Visit the [Live API](/docs/live-api) and
[Thinking in the Live API](/docs/live-api/thinking) guides for full coverage of
reasoning configurations and asynchronous tool integrations.

## gemini-3.8-live-extended-thinking  


| Property | Description |
| --- | --- |
| Model code | `gemini-3.8-live-extended-thinking` |
| Supported data types | **Inputs** Text, images, audio **Output** Text and audio |
| Token limits[[*]](/docs/tokens) | **Input token limit** 131,072 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/thinking) 支持 [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 不支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-3.8-live-extended-thinking` |
| Latest update | September 2026 |
| Model card | [Model card](https://deepmind.google/models/model-cards/gemini-3-8-audio/) |
| Pricing | See [Pricing](/docs/models/gemini-3.8-live-extended-thinking#pricing) below. |


## Pricing  


| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price | Free of charge | $0.75 (text) $3.00 or $0.005/min (audio) $1.00 or $0.002/min (image/video) |
| Output price (including thinking tokens) | Free of charge | $4.50 (text) $12.00 or $0.018/min (audio) |
| Grounding with Google Search* | Supported | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day). |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |


* A customer-submitted request to Gemini may result in one or
more queries to Google Search. You will be charged for each individual search
query performed.

## Upgrading to Gemini 3.8 Live Extended Thinking  

Gemini 3.8 Live Extended Thinking introduces background reasoning during live
audio sessions. When integrating this model, update your client state management
to handle asynchronous reasoning signals:

*   **Asynchronous reasoning protocol**: When interacting with models that use
    asynchronous reasoning, `turnComplete: true` no longer signals that the
    model is completely idle. The server may continue processing background
    reasoning or tool calls. Keep your client listening for subsequent server
    messages (such as tool calls or audio frames) after `turnComplete: true`
    arrives.
*   **Monitoring `interaction_status`**: Check `server_content.interaction_status`
    on incoming
    [`BidiGenerateContentServerContent`](/api-reference/live#BidiGenerateContentServerContent)
    messages to determine the current server state before closing the session:
    *   `IN_PROGRESS`: The server is actively processing user input, running
        background reasoning, or awaiting responses for asynchronous tool calls.
        Additional model output or tool calls may follow.
    *   `IDLE`: The server has finished all processing, reasoning, and tool
        calls. The session is idle and waiting for user input.

*   **Function calling**: Function calling is exclusively asynchronous
    (`behavior: NON_BLOCKING`). Synchronous blocking mode returns an error, and
    function scheduling options (`SILENT`, `WHEN_IDLE`, and `INTERRUPTED`) are
    not supported. See
    [Asynchronous function calling](/docs/live-api/tools#async-function-calling).
*   **Thinking configuration**: Configure background reasoning using
    `thinking_config` in your session setup with `thinking_level` values `low`,
    `medium`, or `high`. Note that `MINIMAL` is not supported. See
    [Thinking in the Live API](/docs/live-api/thinking).
*   **Client content updates**: `send_client_content` is supported throughout
    the entire session lifecycle (both initial history seeding and mid-turn
    context updates) with explicit roles (`user` or `model`). Setting
    `turn_complete=true` immediately interrupts active generation. See
    [Incremental content updates](/docs/live-api/capabilities#incremental-updates).
*   **Proactive audio**: Permanently enabled. Setting `proactive_audio: false`
    returns an error.
*   **Affective dialogue**: Removed from the API. Remove any
    `enable_affective_dialog` configurations from your setup.
*   **Voice language and regional accents**: Set `speech_config.language_code`
    (for example, `en-GB` or `en-AU`) to preserve non-US English accents.
    Without it, voice conditioning defaults to US English. Omitting a voice uses
    the default voice (Zephyr) with your chosen locale. See
    [Change voice and language](/docs/live-api/capabilities#change-voice-and-language).

For a feature comparison across all Live API models, see the
[Model comparison](/docs/live-api/capabilities#model-comparison) table in the
capabilities guide.
