---
title: Gemini 4 Live
description: 
updated: 2026-12-11
---

Gemini 4 Live (`gemini-4-live`) is a unified real-time audio model on the
[Gemini Live API](/docs/live-api). It runs fast voice conversations by default
and adds deeper reasoning on the same endpoint when you set `thinking_level`.

*   **Fast default mode** (omit `thinking_level` or set `MINIMAL`): Cuts Time to
    First Audio by over 3x compared to Gemini 3.8 Live. Supports both
    asynchronous (`NON_BLOCKING`) and synchronous (`BLOCKING`) function calls,
    as well as function response scheduling.
*   **Deeper thinking mode** (`thinking_level` set to `LOW`, `MEDIUM`, or
    `HIGH`): Runs background reasoning for multi-step tasks while speaking
    updates. Requires `NON_BLOCKING` function declarations and
    `server_content.interaction_status` tracking. Does not support `BLOCKING`
    calls or function response scheduling.

Gemini 4 Live also adds the extended voice library (over 2,000 preset voices),
custom [voice replication](/docs/voice-replication) for
[Tier 3 projects](/docs/rate-limits#usage-tiers), Proactive Video, mid-session
instruction and tool updates (`send_context_update`), and upgraded telephony
Voice Activity Detection (VAD). Designed voices are not supported.

[Try in Google AI Studio](https://aistudio.google.com/live?model=gemini-4-live)

## Documentation  

Read the [Live API](/docs/live-api),
[Live API capabilities](/docs/live-api/capabilities), and
[Thinking in the Live API](/docs/live-api/thinking) guides for streaming setup,
voice selection, Proactive Video, and tool use.

## gemini-4-live  


| Property | Description |
| --- | --- |
| Model code | `gemini-4-live` |
| Supported data types | **Inputs** Text, images, audio, video **Output** Text and audio |
| Token limits[[*]](/docs/tokens) | **Input token limit** 131,072 **Output token limit** 65,536 |
| Capabilities | [**Audio generation**](/docs/speech-generation) 支持 [**Code execution**](/docs/code-execution) 不支持 [**Context caching**](/docs/caching) 不支持 [**File search**](/docs/file-search) 不支持 [**Function calling**](/docs/function-calling) 支持 [**Grounding with Google Maps**](/docs/maps-grounding) 不支持 [**Grounding with Google Search**](/docs/google-search) 支持 [**Image generation**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**Structured outputs**](/docs/structured-output) 不支持 [**Thinking**](/docs/live-api/thinking) 支持 [**URL context**](/docs/url-context) 不支持 |
| Consumption options | [**Batch API**](/docs/batch-api) 不支持 [**Flex inference**](/docs/flex-inference) 不支持 [**Priority inference**](/docs/priority-inference) 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Stable: `gemini-4-live` |
| Latest update | December 2026 |
| Pricing | See [Pricing](/docs/models/gemini-4-live#pricing) below and [Rate limits](/docs/rate-limits#gemini-4-live). |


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

## Migrating from Gemini 3.8 Live  

Gemini 4 Live replaces both [Gemini 3.8 Live](/docs/models/gemini-3.8-live) and
[Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking)
with a single `gemini-4-live` endpoint. Token pricing stays the same, and
paid-tier TPM limits increase.

*   **From `gemini-3.8-live`:** Change your model string to `gemini-4-live`.
    Omit `thinking_level` or set `MINIMAL` to keep the same `turnComplete`
    lifecycle and function calling behavior.
*   **From `gemini-3.8-live-extended-thinking`:** Change your model string to
    `gemini-4-live` and keep `thinking_level` set to `LOW`, `MEDIUM`, or `HIGH`.
    Keep `behavior: "NON_BLOCKING"` on function declarations and continue
    checking `server_content.interaction_status`. Note that `thinking_budget`
    and `XHIGH` are not supported.
*   **New capabilities to adopt:**
    *   **Extended voice library and custom voice replication:** Browse over
        2,000 preset voices in Google AI Studio or query
        `GET /v1beta/voices?type=prebuilt`, or use
        [Voice replication](/docs/voice-replication) (Tier 3 projects). Pass a
        preset voice name in
        `speech_config.voice_config.prebuilt_voice_config`, or pass a preset
        name, replicated `voice_...` ID, or stateless `voicekey_...` in
        `speech_config.voice_config.voice`. Designed voices are not supported.
    *   **Proactive Video:** Set `proactive_video=True` in
        `proactivity` config so the model speaks unprompted when a camera or
        screen feed changes. See
        [Proactive video](/docs/live-api/capabilities#proactive-video).
    *   **Mid-session instruction and tool updates:** Call
        `send_context_update` (`BidiGenerateContentContextUpdate`) to update
        `system_instruction` or swap `tools` without reconnecting. See
        [Mid-session updates](/docs/live-api/session-management#context-updates).


For a full comparison across Live API models, see
[Model comparison](/docs/live-api/capabilities#model-comparison).
