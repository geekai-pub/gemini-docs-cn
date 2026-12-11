---
title: 列出语音
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/voices`

Lists custom stored voices owned by the caller (ordered newest first)
followed by prebuilt system voices from Google's voice catalog.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `accent` | `string array` | 否 | Optional. Filter by accent description (e.g. "American", "British"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified accents (OR). |
| `context` | `string array` | 否 | Optional. Filter by intended context or domain (e.g. "News, Commercial"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified contexts (OR). |
| `gender` | `string array` | 否 | Optional. Filter by gender presentation (e.g. "female", "male", "neutral"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified genders (OR). |
| `language_code` | `string array` | 否 | Optional. Filter by BCP-47 language code (e.g. "en-US"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified language codes (OR). |
| `page_size` | `integer` | 否 | Optional. The maximum number of voices to return per page. The service may return fewer than this value. If unspecified, at most 50 voices are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `page_token` | `string` | 否 | Optional. A page token received from a previous call to list voices. Provide this to retrieve the subsequent page. When paginating, all filter query parameters (`language_code`, `region_code`, `accent`, `persona`, `context`, `gender`, `pitch`, `type`, and `search`) must match the call that returned this token; otherwise the request fails with `INVALID_ARGUMENT`. `page_size` may change between pages. |
| `persona` | `string array` | 否 | Optional. Filter by vocal persona (e.g. "Warm, Friendly"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified personas (OR). |
| `pitch` | `string array` | 否 | Optional. Filter by vocal pitch. Accepts `"low"`, `"medium"`, `"high"` (case-insensitive). If multiple values are specified, matches voices with any of the specified pitches (OR). |
| `region_code` | `string array` | 否 | Optional. Filter by ISO 3166-1 alpha-2 or UN M.49 region code (e.g. "US", "001"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified region codes (OR). |
| `search` | `string` | 否 | Optional. Free-text substring search query matched case-insensitively against both `display_name` and `description`. Maximum 2048 bytes. |
| `type` | `string array` | 否 | Optional. Filter by voice type. Accepts `"prebuilt"`, `"replicated"`, `"prompted"` (case-insensitive). If multiple values are specified, matches voices with any of the specified types (OR). |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET https://generativelanguage.googleapis.com/v1beta/voices \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.voices.list()
for voice in response.voices or []:
  print(voice.id, voice.display_name)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.voices.list();
for (const voice of response.voices ?? []) {
  console.log(voice.id, voice.display_name);
}
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Voices.List(ctx, operations.ListVoicesRequest{})
    if err != nil {
        log.Fatal(err)
    }

    if res.ListVoicesResponse != nil {
        for _, voice := range res.ListVoicesResponse.Voices {
            if voice.ID != nil && voice.DisplayName != nil {
                fmt.Println(*voice.ID, *voice.DisplayName)
            }
        }
    }
}
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `voices` | [`Voice`](/api-reference/voices/list-voices#Resource:Voice) `array` | 否 | The voices from the specified collection. |
| `next_page_token` | `string` | 否 | A token that can be sent as `page_token` to retrieve the next page. If empty, there are no subsequent pages. |


## Resources  

### Voice  

A voice resource representing either a custom voice that you create or a
prebuilt system voice (returned when listing voices).

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `VoiceType` | 是 | The type of the voice. When creating a voice, must be `"replicated"` or `"prompted"`. When listing voices, may also be `"prebuilt"`. 可选值： `replicated`: A custom voice replicated from a reference audio sample and speaker consent recording. `prompted`: A custom voice generated from a natural-language text prompt (optionally editing or remixing a `base_voice`). `prebuilt`: A built-in system voice from Google's voice catalog (e.g., `Puck`, `Charon`). Returned in responses; cannot be specified as the type when creating a voice. |
| `id` | `string` | 否 | Output only. The unique identifier of the voice. - For Google-managed custom voices (`store = true`), this is a generated ID with prefix `voice_` (for example, `voice_abc123def456`). Pass `voices/{id}` as the `name` when getting or deleting the voice, and pass `{id}` directly to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis. - For prebuilt catalog voices (`"prebuilt"` returned when listing voices), this is the speaker name (for example, `Puck` or `Charon`). - Unset when the voice is created with `store = false`. |
| `model` | `string` | 否 | Optional. The model used to design or replicate the voice. If omitted when creating a voice, defaults to the latest supported voice design model. Returned when creating, getting, or listing custom voices (`"prompted"` and `"replicated"`); unset for `"prebuilt"` voices. Created voices can be synthesized across any supported TTS synthesis model. |
| `key` | `string` | 否 | Output only. The client-managed voice replication key (with prefix `voicekey_`). Returned only when creating a voice with `type` `"replicated"` and `store` `false`. Pass this key to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis. |
| `replicated` | `ReplicatedVoice` | 否 | Input only. Parameters for replicated voice generation. Required on input when `type` is `"replicated"`. Not returned in responses. |
| `replicated.source_audio` | `AudioData` | 是 | The reference audio sample of the speaker's voice to replicate. Must be an unmodified recording of an adult human voice. |
| `replicated.source_audio.mime_type` | `string` | 是 | The IANA MIME type of the audio data (for example, `audio/wav` or `audio/mpeg`). |
| `replicated.source_audio.data` | `string` | 是 | The raw audio bytes. |
| `replicated.consent_audio` | `AudioData` | 是 | Audio recording of the same speaker reading the required consent phrase, confirming authorization to replicate the voice. |
| `replicated.consent_audio.mime_type` | `string` | 是 | The IANA MIME type of the audio data (for example, `audio/wav` or `audio/mpeg`). |
| `replicated.consent_audio.data` | `string` | 是 | The raw audio bytes. |
| `expire_time` | `string` | 否 | Output only. The timestamp at which a custom stored voice (`store = true`) or replicated voice key (`store = false`) expires. For custom stored voices (`store = true`), this expiration time is extended when the voice is used for speech synthesis or as a `base_voice` when creating another voice. Unset for prebuilt catalog voices (`"prebuilt"`), which do not expire. |
| `display_name` | `string` | 否 | Optional. User-provided display name for a stored voice (`store = true`), or the catalog name for a prebuilt voice. |
| `prompted` | `PromptedVoice` | 否 | Parameters for prompted voice generation. Required when creating a voice with `type` `"prompted"`. Returned when creating, getting, or listing prompted voices. |
| `prompted.input` | `string` | 是 | The natural-language prompt describing the desired voice, e.g. "A deep, booming male voice of a massive evil ogre in his middle years." |
| `prompted.base_voice` | `string` | 否 | Optional. The name or ID of an existing base voice to edit or remix. Use the voice name for prebuilt voices (e.g., `Puck`) or the voice ID for previously created voices (e.g., `voice_abc123`). This can be any prompted or replicated voice that the user has access to. When present, `input` describes relative alterations to make to the base voice. |
| `language_code` | `string` | 否 | Optional. Primary BCP-47 language tag (e.g. "en-US", "fr-FR"). |
| `region_code` | `string` | 否 | Optional. ISO 3166-1 alpha-2 or UN M.49 geographic region code (e.g. "US", "GB", "001"). |
| `accent` | `string` | 否 | Optional. Regional accent descriptor (e.g. "American", "British"). |
| `persona` | `string` | 否 | Optional. Intended persona or character archetype (e.g. "Warm, Friendly", "Narrator"). |
| `context` | `string` | 否 | Optional. Optimal usage context or domain (e.g. "Conversational", "Audiobook", "News"). |
| `gender` | `string` | 否 | Optional. Perceived voice gender presentation (e.g. "female", "male", "neutral"). |
| `pitch` | `Pitch` | 否 | Optional. Voice pitch classification. 可选值： `low`: Lower pitch voice. `medium`: Medium pitch voice. `high`: Higher pitch voice. |
| `description` | `string` | 否 | Optional. Descriptive summary of vocal timbre, personality, and tone. |
| `usage` | `Usage` | 否 | Output only. Token usage statistics for the voice creation request. Populated only in the response when creating a voice with `type` `"prompted"`; unset for `"replicated"` and when getting or listing voices. |
| `usage.total_input_tokens` | `integer` | 否 | Number of tokens in the prompt (context). |
| `usage.initial_input_tokens` | `integer` | 否 | Number of input tokens used in the first turn of this interaction. |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of input token usage by modality. |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_cached_tokens` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content). |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of cached token usage by modality. |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_output_tokens` | `integer` | 否 | Total number of tokens across all the generated responses. |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of output token usage by modality. |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_tool_use_tokens` | `integer` | 否 | Number of tokens present in tool-use prompt(s). |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of tool-use token usage by modality. |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_thought_tokens` | `integer` | 否 | Number of tokens of thoughts for thinking models. |
| `usage.total_tokens` | `integer` | 否 | Total token count for the interaction request (prompt + responses + other internal tokens). |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding tool count. |
| `usage.grounding_tool_count.type` | `string enum` | 否 | The grounding tool type associated with the count. 可选值： `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise. `google_maps`: Grounding with Google Maps. |
| `usage.grounding_tool_count.count` | `integer` | 否 | The number of grounding tool counts. |
| `sample_audio` | `AudioData` | 否 | Output only. Sample audio (synthesizer prompt audio) generated for a prompted voice. Populated only when creating or getting a voice with `type` `"prompted"`; unset when listing voices and for `"replicated"` or `"prebuilt"` voices. |
| `sample_audio.mime_type` | `string` | 是 | The IANA MIME type of the audio data (for example, `audio/wav` or `audio/mpeg`). |
| `sample_audio.data` | `string` | 是 | The raw audio bytes. |
