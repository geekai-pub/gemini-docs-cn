---
title: 获取交互
description: 
updated: 2026-12-11
---

:::note
You are viewing the beta version of the Interactions API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/interactions-api/get-interaction-by-id?api-version=v1) is also available.
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/interactions/{id}`

Retrieves the full details of a single interaction based on its `Interaction.id`.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `api_version` | `string` | 是 | API version for request routing. |
| `id` | `string` | 是 | The unique identifier of the interaction to retrieve. |
| `last_event_id` | `string` | 否 | Optional. If set, resumes the interaction stream from the next chunk after the event marked by the event id. Can only be used if `stream` is true. |
| `stream` | `boolean` | 否 | If set to true, the generated content will be streamed incrementally. Default: `False` |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/interactions/$INTERACTION_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
```

@tab Python

```python
from google import genai

client = genai.Client()


interaction = client.interactions.get(id=created.id)
print(interaction.status)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});


const interaction = await ai.interactions.get(created.id);
console.log(interaction.status);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionStatus;
import com.google.genai.gaos.models.operations.GetInteractionByIdRequest;
import com.google.genai.gaos.models.operations.GetInteractionByIdResponse;

Client client = new Client();


GetInteractionByIdResponse getResponse =
    client.interactions.get(new GetInteractionByIdRequest(interactionId));
Interaction interaction =
    getResponse
        .interaction()
        .orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.status().map(InteractionStatus::value).orElse(""));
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
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }


    interaction, err := client.Interactions.Get(ctx, operations.GetInteractionByIDRequest{
        ID: *created.Interaction.ID,
    })
    if err != nil {
        log.Fatal(err)
    }

    if interaction.Interaction != nil {
        fmt.Println(interaction.Interaction.Status)
    }
}
```

:::


## Response  

Returns [`Interaction`](/api-reference/interactions-api/get-interaction-by-id#Resource:Interaction) resources.

When streaming, returns a stream of [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) (`text/event-stream`) instead, each with an [`InteractionSseEvent`](/api-reference/interactions-api/get-interaction-by-id#Resource:InteractionSseEvent) as its `data`.


**Example response** 

```json
{
  "created": "2025-11-26T12:25:15Z",
  "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
  "model": "gemini-3.8-flash",
  "object": "interaction",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "I'm doing great, thank you for asking! How can I help you today?"
        }
      ]
    }
  ],
  "updated": "2025-11-26T12:25:15Z"
}
```


## Resources  

### Interaction  

The Interaction resource.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Output only. A unique identifier for the interaction completion. |
| `status` | `string enum` | 是 | Output only. The status of the interaction. 可选值： `in_progress`: The interaction is in progress. `requires_action`: The interaction requires action/input from the user. `completed`: The interaction is completed. `failed`: The interaction failed. `cancelled`: The interaction was cancelled. `incomplete`: The interaction is completed, but contains incomplete results (e.g. hitting max_tokens). `requires_continuation`: The interaction requires at least one more request for it to be completed. The next request should set the continuation_token to the one returned by this request. |
| `created` | `string` | 是 | Output only. The time at which the response was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `updated` | `string` | 是 | Output only. The time at which the response was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `steps` | [`Step`](/api-reference/interactions-api/get-interaction-by-id#Resource:Step) `array` | 是 | Output only. The steps that make up the interaction, when included in the response. |
| `model` | `ModelOption` | 否 | The name of the `Model` used for generating the interaction. 可选值： `gemma-4-26b-a4b-it`: Gemma 4 26B A4B IT `gemma-4-31b-it`: Gemma 4 31B IT `gemini-flash-latest`: Latest release of Gemini Flash `gemini-flash-lite-latest`: Latest release of Gemini Flash-Lite `gemini-pro-latest`: Latest release of Gemini Pro `gemini-2.5-flash`: Our first hybrid reasoning model which supports a 1M token context window and has thinking budgets. `gemini-2.5-pro`: Our state-of-the-art multipurpose model, which excels at coding and complex reasoning tasks. `gemini-2.5-flash-lite`: Our smallest and most cost effective model, built for at scale usage. `gemini-3.5-flash-lite`: Gemini 3.5 Flash-Lite - Our fastest, most cost-effective 3.5 model for high-throughput execution. `gemini-2.5-flash-image`: Our native image generation model, optimized for speed, flexibility, and contextual understanding. Text input and output is priced the same as 2.5 Flash. `gemini-3-flash-preview`: Our most intelligent model built for speed, combining frontier intelligence with superior search and grounding. `gemini-3.1-pro-preview`: Our latest SOTA reasoning model with unprecedented depth and nuance, and powerful multimodal understanding and coding capabilities. `gemini-3.1-pro-preview-customtools`: Gemini 3.1 Pro Preview optimized for custom tool usage `gemini-3.1-flash-lite`: Our most cost-efficient model, optimized for high-volume agentic tasks, translation, and simple data processing. `gemini-3.1-flash-lite-image`: Gemini 3.1 Flash Lite Image. `gemini-3-pro-image`: Gemini 3 Pro Image `nano-banana-pro-preview`: Gemini 3 Pro Image Preview `gemini-3.1-flash-image`: Gemini 3.1 Flash Image. `gemini-nano-banana-2.1`: Gemini Nano Banana 2.1. `gemini-nano-banana-3`: Gemini Nano Banana 3. `gemini-3.1-flash-tts-preview`: Gemini 3.1 Flash TTS: Powerful, low-latency speech generation. Enjoy natural outputs, steerable prompts, and new expressive audio tags for precise narration control. `gemini-3.5-flash`: Gemini 3.5 Flash - Our earlier Flash model, built for speed and foundational performance across routine, high-throughput workloads. `gemini-3.6-flash`: Gemini 3.6 Flash - Our previous generation Flash model, balancing speed and multimodal capabilities across general agentic and everyday tasks. `gemini-3.7-flash`: Gemini 3.7 Flash - Our high-speed, efficient Flash model built for everyday coding, agentic tool use, and reliable multi-step execution. `gemini-3.8-flash`: Gemini 3.8 Flash - Our most intelligent Flash model, engineered for long-horizon software engineering, autonomous agents, and complex enterprise workflows. `gemini-4-argon`: Gemini 4 Argon - Our new frontier model, built to solve the hardest problems with depth and precision across real-world software engineering and knowledge work. `gemini-4-carbon`: Gemini 4 Carbon - Our most capable reasoning model, built for sustained agentic coding, multimodal knowledge work, scientific discovery, and cybersecurity defense. `gemini-4-hydrogen`: Gemini 4 Hydrogen - A model with frontier-level intelligence, built for fast, dependable execution across coding, agentic workflows, and multimodal knowledge work. `gemini-4-neon`: Gemini 4 Neon - Frontier-level intelligence with fast end-to-end task completion across complex software engineering, analytical, and science workflows. `gemini-3.8-flash-tts`: Gemini 3.8 Flash TTS - Flagship TTS model for Voice Design and dual-speaker screenplay control. Prompt custom vocal personas, direct line-by-line delivery, and add vocal bursts. `gemini-3.8-flash-lite-tts`: Gemini 3.8 Flash Lite TTS - High-speed and cost-efficient, ideal for rapid dubbing, media localization, and high-throughput voice agents. Direct replacement for gemini-3.1-flash-tts-preview. `gemini-3.5-transcribe`: Gemini 3.5 Transcribe - Low-latency speech-to-text model with utterance-based language detection, speaker diarization, word-level timestamps, and custom vocabulary biasing. `gemini-transcribe-1`: Gemini Transcribe 1 - Speech-to-text model for pre-recorded audio up to 8 hours with word-level timestamps, 8-speaker diarization, 1,000-term custom vocabulary, and Smart transcription. `lyria-3-clip-preview`: Our low-latency, music generation model optimized for high-fidelity audio clips and precise rhythmic control. `lyria-3-pro-preview`: Our advanced, full-song generative model with deep compositional understanding, optimized for precise structural control and complex transitions across diverse musical styles. `gemini-robotics-er-1.6-preview`: Gemini Robotics-ER 1.6 Preview `gemini-robotics-er-2-preview`: Gemini Robotics Embodied Reasoning 2 Preview `lyria-3.5`: Our flagship music generation model, optimized for full-length songs with complex structural coherence. `gemini-omni-1.2-flash`: Gemini Omni 1.2 Flash - Our latest multimodal model for fast, conversational video generation, editing, and cinematic control. `gemini-omni-1.1-flash`: Our high-performance multimodal model designed for fast, conversational video generation, editing, and cinematic control. `gemini-omni-flash-preview`: Preview release of our multimodal model for conversational video generation, editing, and cinematic control. |
| `generation_config` | `GenerationConfig` | 否 | Input only. Configuration parameters for the model interaction. |
| `generation_config.seed` | `integer` | 否 | Seed used in decoding for reproducibility. |
| `generation_config.stop_sequences` | `string array` | 否 | A list of character sequences that will stop output interaction. |
| `generation_config.tool_choice` | [`ToolChoiceConfig`](/api-reference/interactions-api/get-interaction-by-id#Resource:ToolChoiceConfig) or `string enum` | 否 | The tool choice configuration. **Possible Types:** |
| `generation_config.tool_choice.allowed_tools` | `AllowedTools` | 否 | The allowed tools. |
| `generation_config.tool_choice.allowed_tools.mode` | `string enum` | 否 | The mode of the tool choice. 可选值： `auto`: Auto tool choice. `any`: Any tool choice. `none`: No tool choice. `validated`: Validated tool choice. |
| `generation_config.tool_choice.allowed_tools.tools` | `string array` | 否 | The names of the allowed tools. |
| `generation_config.stream_function_call_arguments` | `boolean` | 否 | When true, the arguments of a single function call stream out in multiple `arguments_delta` pieces. Independent of the tool choice mode. |
| `generation_config.thinking_level` | `ThinkingLevel` | 否 | The level of thought tokens that the model should generate. 可选值： `minimal`: Little to no thinking. `low`: Low thinking level. `medium`: Medium thinking level. `high`: High thinking level. `xhigh`: Extra high thinking level, above `high`. |
| `generation_config.thinking_summaries` | `ThinkingSummaries` | 否 | Whether to include thought summaries in the response. 可选值： `auto`: Auto thinking summaries. `none`: No thinking summaries. |
| `generation_config.max_output_tokens` | `integer` | 否 | The maximum number of tokens to include in the response. |
| `generation_config.video_config` | `VideoConfig` | 否 | Configuration for video generation. |
| `generation_config.video_config.task` | `string enum` | 否 | Optional task mode for video generation. If not specified, the model automatically determines the appropriate mode based on the provided text prompt and input media. 可选值： `text_to_video`: Generates video solely from a text prompt. `image_to_video`: Generates video from one or two source images. The first image defines the starting frame, and the optional second image defines the ending frame. `reference_to_video`: Generates video using reference media (such as images, audio, or video). `edit`: Modifies an existing input video. `extend`: Extends an existing input video. |
| `generation_config.transcription_config` | `TranscriptionConfig` | 否 | Optional. Configuration for speech recognition (transcription). If present, ASR is enabled. |
| `generation_config.transcription_config.language_codes` | `string array` | 否 | Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `generation_config.transcription_config.custom_vocabulary` | `string array` | 否 | Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms. |
| `generation_config.transcription_config.mode` | `TranscriptionMode` or `string enum` | 否 | Discriminated transcription mode options or enum. **Possible Types:** |
| `generation_config.transcription_config.mode.type` | `object` | 是 | 值：`smart`；值：`verbatim` |
| `generation_config.transcription_config.mode.source_text` | `string` | 否 | The source text to be edited or rewritten via voice instructions. When provided, the model performs voice-driven editing and outputs the finalized replacement text. |
| `generation_config.transcription_config.mode.timestamp_granularities` | `string array` | 否 | Optional. The granularity of timestamps to include in the transcription output. Supported values: "word". If empty, no timestamps are generated. |
| `generation_config.transcription_config.mode.diarization_mode` | `string` | 否 | Optional. Configures speaker diarization. Supported values: "speaker". |
| `generation_config.structured_speech_config` | `SpeakerConfig` or `SpeechConfig array` | 否 | Speech and multi-speaker configuration. **Possible Types:** |
| `generation_config.structured_speech_config.speakers` | `SpeechConfig array` | 否 | Individual speaker configurations. |
| `generation_config.structured_speech_config.speakers.voice` | `string` | 否 | The voice of the speaker. |
| `generation_config.structured_speech_config.speakers.language` | `string` | 否 | The language of the speech. |
| `generation_config.structured_speech_config.speakers.speaker` | `string` | 否 | The speaker's name, it should match the speaker name given in the prompt. |
| `generation_config.structured_speech_config.text_normalization` | `string enum` | 否 | Controls text normalization before speech synthesis. 可选值： `auto`: Automatically determines whether to apply text normalization based on the model and speech mode. `enabled`: Enables text normalization for numbers, currencies, dates, and units. `disabled`: Disables text normalization for pre-normalized or phonetic inputs. |
| `generation_config.structured_speech_config.voice` | `string` | 否 | The voice of the speaker. |
| `generation_config.structured_speech_config.language` | `string` | 否 | The language of the speech. |
| `generation_config.structured_speech_config.speaker` | `string` | 否 | The speaker's name, it should match the speaker name given in the prompt. |
| `cache_control` | `RequestCacheControl` or `string enum` | 否 | Input only. Request-level prefix caching controls for this turn. When omitted, the project or platform default applies. Not stored or inherited across `previous_interaction_id` turns. **Possible Types:** |
| `cache_control.mode` | `string enum` | 是 | Request-level prefix caching mode. Omitting `cache_control` applies the project or platform default. 可选值： `off`: Disables all cache writes for this turn while still allowing cached-read lookups. |
| `system_instruction` | `string` | 否 | System instruction for the interaction. |
| `tools` | [`Tool`](/api-reference/interactions-api/get-interaction-by-id#Resource:Tool) `array` | 否 | A list of tool declarations the model may call during interaction. |
| `input` | [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) or [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) `array` or [`Step`](/api-reference/interactions-api/get-interaction-by-id#Resource:Step) `array` or `string` | 否 | The input for the interaction. |
| `usage` | `Usage` | 否 | Output only. Statistics on the interaction request's token usage. |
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
| `response_format` | [`ResponseFormat`](/api-reference/interactions-api/get-interaction-by-id#Resource:ResponseFormat) or [`ResponseFormat`](/api-reference/interactions-api/get-interaction-by-id#Resource:ResponseFormat) `array` | 否 | Enforces that the generated response is a JSON object that complies with the JSON schema specified in this field. **Possible Types:** |
| `previous_interaction_id` | `string` | 否 | The ID of the previous interaction, if any. |
| `environment` | [`EnvironmentConfig`](/api-reference/interactions-api/get-interaction-by-id#Resource:EnvironmentConfig) or `string` | 否 | The environment configuration for the interaction. Can be an object specifying remote environment sources or a string referencing an existing environment ID. **Possible Types:** |
| `environment.type` | `object` | 是 | 值：`remote` |
| `environment.sources` | `Source array` | 否 | — |
| `environment.sources.type` | `string enum` | 否 | 可选值： `gcs`: A Cloud Storage bucket. `inline`: Inline content. `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `environment.sources.source` | `string` | 否 | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `environment.sources.target` | `string` | 否 | Where the source should appear in the environment. |
| `environment.sources.content` | `string` | 否 | The inline content if `type` is `INLINE`. |
| `environment.sources.encoding` | `string` | 否 | Optional encoding for inline content (e.g. `base64`). |
| `environment.network` | [`EnvironmentNetworkEgressAllowlist`](/api-reference/interactions-api/get-interaction-by-id#Resource:EnvironmentNetworkEgressAllowlist) or `string enum` | 否 | Network configuration for the environment. **Possible Types:** |
| `environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. **Possible Types:** |
| `environment.network.allowlist.domain` | `string` | 是 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `environment.network.allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `environment.network.allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |
| `environment.environment_id` | `string` | 否 | Optional. The environment ID for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment. |
| `environment.env` | `object` or `string` | 否 | Environment variables to set in the sandbox environment. **Possible Types:** |
| `environment.mode` | `string enum` | 否 | The compute lifecycle mode for this environment. 可选值： `on_demand`: The compute lifecycle mode for this environment. `self_hosted`: The compute lifecycle mode for this environment. |
| `environment.custom_config` | `object` | 否 | Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`. |
| `environment_id` | `string` | 否 | Output only. The environment ID for the interaction. Only populated if environment config is set in the request. |
| `service_tier` | `ServiceTier` | 否 | The service tier for the interaction. 可选值： `flex`: Flex service tier. `standard`: Standard service tier. `priority`: Priority service tier. |
| `webhook_config` | `WebhookConfig` | 否 | Optional. Webhook configuration for receiving notifications when the interaction completes. |
| `webhook_config.uris` | `string array` | 否 | Optional. If set, these webhook URIs will be used for webhook events instead of the registered webhooks. |
| `webhook_config.user_metadata` | `object` | 否 | Optional. The user metadata that will be returned on each event emission to the webhooks. |
| `safety_settings` | `SafetySetting array` | 否 | Safety settings for the interaction. |
| `safety_settings.type` | `HarmCategory` | 是 | The type of harm category to be blocked. 可选值： `hate_speech`: Content that promotes violence or incites hatred against individuals or groups based on certain attributes. `dangerous_content`: Content that promotes, facilitates, or enables dangerous activities. `harassment`: Abusive, threatening, or content intended to bully, torment, or ridicule. `sexually_explicit`: Content that contains sexually explicit material. `jailbreak`: Prompts designed to bypass safety filters. |
| `safety_settings.threshold` | `string enum` | 是 | The threshold for blocking content. If the harm probability exceeds this threshold, the content will be blocked. 可选值： `block_low_and_above`: Block content with a low harm probability or higher. `block_medium_and_above`: Block content with a medium harm probability or higher. `block_only_high`: Block content with a high harm probability. `off`: Turn off the safety filter entirely. |
| `safety_settings.method` | `string enum` | 否 | Optional. The method for blocking content. If not specified, the default behavior is to use the probability score. 可选值： `severity`: The harm block method uses both probability and severity scores. `probability`: The harm block method uses the probability score. |
| `labels` | `object` | 否 | The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `errors` | `Error array` | 否 | Output only. Diagnostic faults / platform errors recorded on the interaction. |
| `errors.code` | `string` | 否 | A URI that identifies the error type. |
| `errors.message` | `string` | 否 | A human-readable error message. |
| `continuation_token` | `string` | 否 | Opaque token to resume a long decode. Output: set when status is REQUIRES_CONTINUATION and decoding can be resumed. Input: pass the latest token back unchanged when creating the next interaction to continue decoding. |
| `stream` | `boolean` | 否 | Input only. Whether the interaction will be streamed. |
| `store` | `boolean` | 否 | Input only. Whether to store the response and request for later retrieval. |
| `background` | `boolean` | 否 | Input only. Whether to run the model interaction in the background. |
| `agent` | `AgentOption` | 否 | The name of the `Agent` used for generating the interaction. 可选值： `deep-research-preview-04-2026`: Gemini Deep Research Agent `deep-research-max-preview-04-2026`: Gemini Deep Research Max Agent `antigravity-preview-05-2026`: Use the Antigravity managed agent to perform multi-step tasks that require reasoning, file operations, and tool use. `antigravity-preview-09-2026`: Use the Antigravity managed agent to perform multi-step tasks that require reasoning, file operations, and tool use. |
| `agent_config` | `AntigravityAgentConfig` or `DeepResearchAgentConfig` or `DynamicAgentConfig` | 否 | Configuration parameters for the agent interaction. **Possible Types:** |
| `agent_config.type` | `object` | 是 | 值：`antigravity`；值：`deep-research`；值：`dynamic` |
| `agent_config.model` | `string` | 否 | The model to use for agent reasoning. |
| `agent_config.max_total_tokens` | `string` | 否 | Max total tokens for the agent run. |
| `agent_config.thinking_summaries` | `ThinkingSummaries` | 否 | Whether to include thought summaries in the response. 可选值： `auto`: Auto thinking summaries. `none`: No thinking summaries. |
| `agent_config.visualization` | `string enum` | 否 | Whether to include visualizations in the response. 可选值： `off`: Do not include visualizations. `auto`: Automatically include visualizations. |
| `agent_config.collaborative_planning` | `boolean` | 否 | Enables human-in-the-loop planning for the Deep Research agent. If set to true, the Deep Research agent will provide a research plan in its response. The agent will then proceed only if the user confirms the plan in the next turn. |
| `max_total_tokens` | `string` | 否 | Max total tokens for the agent run. |


**Example**

```json
{
  "created": "2025-12-04T15:01:45Z",
  "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
  "model": "gemini-3.8-flash",
  "object": "interaction",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Hello! I'm doing well, functioning as expected. Thank you for asking! How are you doing today?"
        }
      ]
    }
  ],
  "updated": "2025-12-04T15:01:45Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 7
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 7,
    "total_output_tokens": 23,
    "total_thought_tokens": 49,
    "total_tokens": 79,
    "total_tool_use_tokens": 0
  }
}
```


## Data Models  

### Content  

The content of the response.

**Polymorphic Types:**


****[AudioContent](/api-reference/interactions-api/get-interaction-by-id#Resource:AudioContent)****

An audio content block.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`audio` |
| `data` | `string` | 否 | The audio content. |
| `uri` | `string` | 否 | The URI of the audio. |
| `channels` | `integer` | 否 | The number of audio channels. |
| `sample_rate` | `integer` | 否 | The sample rate of the audio. |
| `processing` | `AudioMediaProcessing` or `string enum` | 否 | How the model processes this audio for understanding. **Possible Types:** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | Optional. Segment start time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative. |
| `processing.end_offset` | `string` | 否 | Optional. Segment end time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be positive and greater than `start_offset` if `start_offset` is set. |
| `mime_type` | `string enum` | 否 | The mime type of the audio. 可选值： `audio/wav`: WAV audio format `audio/mp3`: MP3 audio format `audio/aiff`: AIFF audio format `audio/aac`: AAC audio format `audio/ogg`: OGG audio format `audio/flac`: FLAC audio format `audio/mpeg`: MPEG audio format `audio/m4a`: M4A audio format `audio/l16`: L16 audio format `audio/opus`: OPUS audio format `audio/alaw`: ALAW audio format `audio/mulaw`: MULAW audio format `audio/webm`: WEBM audio format |


**Example**

**Audio**

```json
{
  "type": "audio",
  "data": "BASE64_ENCODED_AUDIO",
  "mime_type": "audio/wav"
}
```


****[DocumentContent](/api-reference/interactions-api/get-interaction-by-id#Resource:DocumentContent)****

A document content block.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`document` |
| `data` | `string` | 否 | The document content. |
| `uri` | `string` | 否 | The URI of the document. |
| `resolution` | `MediaResolution` | 否 | The resolution of the media. Applicable when PAGE_IMAGE is selected in content_layers. 可选值： `low`: Low resolution. `medium`: Medium resolution. `high`: High resolution. `ultra_high`: Ultra high resolution. |
| `processing` | `DocumentMediaProcessing` or `string enum` | 否 | How the model processes this document for understanding. **Possible Types:** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.page_options` | `PageProcessingOptions` | 否 | Options for paginated documents. Only valid for paginated document MIME types (e.g. PDF, Office documents, and presentations). |
| `processing.page_options.start_page` | `integer` | 否 | Optional. 1-indexed start page, inclusive. |
| `processing.page_options.end_page` | `integer` | 否 | Optional. 1-indexed end page, inclusive. Must be >= `start_page` if `start_page` is set. |
| `processing.page_options.content_layers` | `string enum array` | 否 | Optional. Content layers to extract from a paginated document. 可选值： `page_image`: A rendered image of the page. `page_text`: The text of the page. |
| `processing.spreadsheet_options` | `SpreadsheetProcessingOptions` | 否 | Options for spreadsheets. Only valid for spreadsheet MIME types (.xlsx, .xls, .ods). |
| `processing.spreadsheet_options.visible_cells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `processing.spreadsheet_options.sheet_index` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `processing.spreadsheet_options.content_layers` | `string enum array` | 否 | Optional. Content layers to extract from a spreadsheet. 可选值： `visual`: A rendered image of the sheet. `data`: Cell values, merges, and formats. `formulas`: Formula expressions and their computed results. |
| `mime_type` | `string enum` | 否 | The mime type of the document. 可选值： `application/pdf`: PDF document format `text/csv`: CSV document format `application/vnd.openxmlformats-officedocument.presentationml.presentation`: PPTX presentation format `application/vnd.ms-powerpoint`: PPT presentation format `application/vnd.oasis.opendocument.presentation`: ODP presentation format `application/vnd.openxmlformats-officedocument.wordprocessingml.document`: DOCX document format `application/msword`: DOC document format `application/vnd.openxmlformats-officedocument.wordprocessingml.template`: DOTX document template format `application/vnd.oasis.opendocument.text`: ODT document format `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`: XLSX spreadsheet format `application/vnd.ms-excel`: XLS spreadsheet format `application/vnd.oasis.opendocument.spreadsheet`: ODS spreadsheet format |


**Example**

**Document**

```json
{
  "type": "document",
  "data": "BASE64_ENCODED_DOCUMENT",
  "mime_type": "application/pdf"
}
```


****[ImageContent](/api-reference/interactions-api/get-interaction-by-id#Resource:ImageContent)****

An image content block.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`image` |
| `data` | `string` | 否 | The image content. |
| `uri` | `string` | 否 | The URI of the image. |
| `resolution` | `MediaResolution` | 否 | The resolution of the media. 可选值： `low`: Low resolution. `medium`: Medium resolution. `high`: High resolution. `ultra_high`: Ultra high resolution. |
| `annotations` | `ImageAnnotation array` | 否 | Metadata and annotations for this image. **Possible Types:** |
| `annotations.type` | `object` | 是 | 值：`image_metadata`；值：`url_citation` |
| `annotations.reference_type` | `string enum` | 否 | How the model uses this image. 可选值： `base_image`: The image to edit; the mask is applied to it. At most one per turn. If no image is marked, the model selects the image to edit. `mask`: A mask over the base image. White pixels mark the area to edit. Exactly one per masked edit; must match the base image's size. |
| `annotations.url` | `string` | 否 | The URL. |
| `annotations.title` | `string` | 否 | The title of the URL. |
| `annotations.image_url` | `string` | 否 | The URL of the image from the source used for grounding. |
| `mime_type` | `string enum` | 否 | The mime type of the image. 可选值： `image/png`: PNG image format `image/jpeg`: JPEG image format `image/webp`: WebP image format `image/heic`: HEIC image format `image/heif`: HEIF image format `image/gif`: GIF image format `image/bmp`: BMP image format `image/tiff`: TIFF image format |


**Example**

**Image**

```json
{
  "type": "image",
  "data": "BASE64_ENCODED_IMAGE",
  "mime_type": "image/png"
}
```


****[TextContent](/api-reference/interactions-api/get-interaction-by-id#Resource:TextContent)****

A text content block.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `text` | `string` | 是 | The text content. |
| `type` | `object` | 是 | 值：`text` |
| `annotations` | `Annotation array` | 否 | Citation information for model-generated content. **Possible Types:** |
| `annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `annotations.document_uri` | `string` | 否 | The URI of the file. |
| `annotations.file_name` | `string` | 否 | The name of the file. |
| `annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `annotations.name` | `string` | 否 | Title of the place. |
| `annotations.url` | `string` | 否 | URI reference of the place.；The URL. |
| `annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `annotations.title` | `string` | 否 | The title of the URL. |
| `annotations.image_url` | `string` | 否 | The URL of the image from the source used for grounding. |
| `annotations.text` | `string` | 否 | The transcribed word. |
| `annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `annotations.language_code` | `string` | 否 | Optional. Represents the [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) language code of the detected language for this word or segment (e.g. "en", "es"). Populated automatically in `verbatim` transcription mode. |


**Example**

**Text**

```json
{
  "type": "text",
  "text": "Hello, how are you?"
}
```


****[VideoContent](/api-reference/interactions-api/get-interaction-by-id#Resource:VideoContent)****

A video content block.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`video` |
| `data` | `string` | 否 | The video content. |
| `uri` | `string` | 否 | The URI of the video. |
| `resolution` | `MediaResolution` | 否 | The resolution of the media. 可选值： `low`: Low resolution. `medium`: Medium resolution. `high`: High resolution. `ultra_high`: Ultra high resolution. |
| `processing` | `MediaProcessing` or `string enum` | 否 | How the model processes this video for understanding. **Possible Types:** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | Optional. Segment start time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative. |
| `processing.end_offset` | `string` | 否 | Optional. Segment end time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be non-negative and greater than `start_offset` if `start_offset` is set. |
| `processing.fps` | `number` | 否 | Optional. Video frame-rate sampling density. |
| `processing.content_layers` | `string enum array` | 否 | Optional. Content layers to extract from the video. 可选值： `frames`: Frames of the video. `audio`: Audio of the video. `transcript`: Transcript of the audio track. |
| `name` | `string` | 否 | A user-defined name for this content block. Can be referenced by the model in the final response. |
| `mime_type` | `string enum` | 否 | The mime type of the video. 可选值： `video/mp4`: MP4 video format `video/mpeg`: MPEG video format `video/mpg`: MPG video format `video/mov`: MOV video format `video/avi`: AVI video format `video/x-flv`: FLV video format `video/webm`: WebM video format `video/wmv`: WMV video format `video/3gpp`: 3GPP video format |


**Example**

**Video**

```json
{
  "type": "video",
  "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
}
```


### Tool  

A tool that can be used by the model.

**Polymorphic Types:**


****CodeExecution****

A tool that can be used by the model to execute code.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`code_execution` |


**Example**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "code_execution"
    }],
    "input": "Calculate the first 10 Fibonacci numbers"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{"type": "code_execution"}],
    input="Calculate the first 10 Fibonacci numbers",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [{type: 'code_execution'}],
  input: 'Calculate the first 10 Fibonacci numbers',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CodeExecution;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(new CodeExecution()))
        .input(InteractionsInput.of("Calculate the first 10 Fibonacci numbers"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.CodeExecution{})

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Calculate the first 10 Fibonacci numbers")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****ComputerUse****

A tool that can be used by the model to interact with the computer.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`computer_use` |
| `environment` | `string enum` | 否 | The environment being operated. 可选值： `browser`: Operates in a web browser. `mobile`: Operates in a mobile environment. `desktop`: Operates in a desktop environment. |
| `excluded_predefined_functions` | `string array` | 否 | The list of predefined functions that are excluded from the model call. |
| `enable_prompt_injection_detection` | `boolean` | 否 | Whether enable the prompt injection detection check on computer-use request. |
| `disabled_safety_policies` | `string enum array` | 否 | Optional. Disabled safety policies for computer use. 可选值： `financial_transactions`: Safety policy for financial transactions. `sensitive_data_modification`: Safety policy for sensitive data modification. `communication_tool`: Safety policy for communication tools (e.g. Gmail, Chat, Meet). `account_creation`: Safety policy for account creation. `data_modification`: Safety policy for data modification. `user_consent_management`: Safety policy for user consent management. `legal_terms_and_agreements`: Safety policy for legal terms and agreements. |


**Example**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "computer_use"
    }],
    "input": "Find a flight to Tokyo"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{"type": "computer_use"}],
    input="Find a flight to Tokyo",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [{type: 'computer_use'}],
  input: 'Find a flight to Tokyo',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.ComputerUse;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(new ComputerUse()))
        .input(InteractionsInput.of("Find a flight to Tokyo"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.ComputerUse{})

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Find a flight to Tokyo")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****FileSearch****

A tool that can be used by the model to search files.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`file_search` |
| `file_search_store_names` | `string array` | 否 | The file search store names to search. |
| `top_k` | `integer` | 否 | The number of semantic retrieval chunks to retrieve. |
| `metadata_filter` | `string` | 否 | Metadata filter to apply to the semantic retrieval documents and chunks. |


**Example**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "file_search",
      "file_search_store_names": ["fileSearchStores/m64d1sevsr4y-xfyawui3fxqg"]
    }],
    "input": "Who is the author of the book?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()

# Create a file search store so we have a valid one to use.
store = client.file_search_stores.create()

response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[
        {"type": "file_search", "file_search_store_names": [store.name]}
    ],
    input="What documents are available?",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});

// Create a file search store so we have a valid one to use.
const store = await ai.fileSearchStores.create({});
if (!store.name) {
  throw new Error('Store creation failed: Name is undefined');
}

const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'file_search',
      file_search_store_names: [store.name],
    },
  ],
  input: 'What documents are available?',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.FileSearch;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.CreateFileSearchStoreConfig;
import com.google.genai.types.FileSearchStore;
import java.util.List;

Client client = new Client();

// Create a file search store so we have a valid one to use.
FileSearchStore store =
    client.fileSearchStores.create(CreateFileSearchStoreConfig.builder().build());
String storeName = store.name().orElseThrow();

FileSearch tool = FileSearch.builder().fileSearchStoreNames(List.of(storeName)).build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(tool))
        .input(InteractionsInput.of("What documents are available?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }


    tool := gaos_interactions.NewTool(gaos_interactions.FileSearch{
        FileSearchStoreNames: []string{store.Name},
    })

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What documents are available?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****[Function](/api-reference/interactions-api/get-interaction-by-id#Resource:Function)****

A tool that can be used by the model.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`function` |
| `name` | `string` | 否 | The name of the function. |
| `description` | `string` | 否 | A description of the function. |
| `parameters` | `object` | 否 | The JSON Schema for the function's parameters. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced. |
| `defer_loading` | `boolean` | 否 | If true, the function's loading is deferred. |
| `short_description` | `string` | 否 | A brief description of the function, shown to the model as a short summary of functions with `defer_loading` set to true. |


**Example**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "function",
      "name": "get_weather",
      "description": "Get the current weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. San Francisco, CA"
          }
        },
        "required": ["location"]
      }
    }],
    "input": "What is the weather like in Boston, MA?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{
        "type": "function",
        "name": "get_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": (
                        "The city and state, e.g. San Francisco, CA"
                    ),
                }
            },
            "required": ["location"],
        },
    }],
    input="What is the weather like in Boston?",
)
print(response.steps[-1])
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'function',
      name: 'get_weather',
      description: 'Get the current weather in a given location',
      parameters: {
        type: 'object',
        properties: {
          location: {
            type: 'string',
            description: 'The city and state, e.g. San Francisco, CA',
          },
        },
        required: ['location'],
      },
    },
  ],
  input: 'What is the weather like in Boston?',
});
console.log(interaction.steps.at(-1));
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Function;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;
import java.util.Map;

Client client = new Client();
Map<String, Object> parameters =
    Map.of(
        "type", "object",
        "properties",
            Map.of(
                "location",
                Map.of(
                    "type", "string",
                    "description", "The city and state, e.g. San Francisco, CA")),
        "required", List.of("location"));
Function functionTool =
    Function.builder()
        .name("get_weather")
        .description("Get the current weather in a given location")
        .parameters(parameters)
        .build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(functionTool))
        .input(InteractionsInput.of("What is the weather like in Boston?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
List<Step> steps = interaction.steps().orElse(List.of());
if (!steps.isEmpty()) {
  System.out.println(steps.get(steps.size() - 1));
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
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    function := gaos_interactions.Function{
        Name:        genai.Ptr("get_weather"),
        Description: genai.Ptr("Get the current weather in a given location"),
        Parameters: map[string]any{
            "type": "object",
            "properties": map[string]any{
                "location": map[string]any{
                    "type":        "string",
                    "description": "The city and state, e.g. San Francisco, CA",
                },
            },
            "required": []string{"location"},
        },
    }

    tool := gaos_interactions.NewTool(function)

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the weather like in Boston, MA?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil {
        for _, step := range res.Interaction.Steps {
            if step.FunctionCallStep != nil {
                fmt.Println("Function Call:", step.FunctionCallStep.Name)
                fmt.Println("Arguments:", step.FunctionCallStep.Arguments)
            }
        }
    }
}
```

:::


****GoogleMaps****

A tool that can be used by the model to call Google Maps.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`google_maps` |
| `enable_widget` | `boolean` | 否 | Whether to return a widget context token in the tool call result of the response. |
| `latitude` | `number` | 否 | The latitude of the user's location. |
| `longitude` | `number` | 否 | The longitude of the user's location. |


**Example**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "google_maps",
      "latitude": 37.7749,
      "longitude": -122.4194
    }],
    "input": "What is the best food near me?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[
        {"type": "google_maps", "latitude": 37.7749, "longitude": -122.4194}
    ],
    input="What is the best food near me?",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'google_maps',
      latitude: 37.7749,
      longitude: -122.4194,
    },
  ],
  input: 'What is the best food near me?',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GoogleMaps;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
GoogleMaps tool = GoogleMaps.builder().latitude(37.7749).longitude(-122.4194).build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(tool))
        .input(InteractionsInput.of("What is the best food near me?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.GoogleMaps{
        Latitude:  genai.Ptr(37.7749),
        Longitude: genai.Ptr(-122.4194),
    })

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the best food near me?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****GoogleSearch****

A tool that can be used by the model to search Google.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`google_search` |
| `search_types` | `string enum array` | 否 | The types of search grounding to enable. 可选值： `web_search`: Setting this field enables web search. Only text results are returned. `image_search`: Setting this field enables image search. Image bytes are returned. |


**Example**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "google_search"
    }],
    "input": "Who is the current president of France?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{"type": "google_search"}],
    input="Who is the current president of France?",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [{type: 'google_search'}],
  input: 'Who is the current president of France?',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(new GoogleSearch()))
        .input(InteractionsInput.of("Who is the current president of France?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.GoogleSearch{})

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Who is the current president of France?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****McpServer****

A MCPServer is a server that can be called by the model to perform actions.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`mcp_server` |
| `name` | `string` | 否 | The name of the MCPServer. |
| `url` | `string` | 否 | The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp" |
| `headers` | `object` | 否 | Optional: Fields for authentication headers, timeouts, etc., if needed. |
| `allowed_tools` | `AllowedTools array` | 否 | The allowed tools. |
| `allowed_tools.mode` | `string enum` | 否 | The mode of the tool choice. 可选值： `auto`: Auto tool choice. `any`: Any tool choice. `none`: No tool choice. `validated`: Validated tool choice. |
| `allowed_tools.tools` | `string array` | 否 | The names of the allowed tools. |
| `defer_loading` | `boolean` | 否 | If true, loading of tools on this MCP server is deferred. |
| `credential` | `string` | 否 | Optional reference to a server-managed Credential resource by ID. |


**Example**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "mcp_server",
      "name": "weather_service",
      "url": "https://gemini-api-demos.uc.r.appspot.com/mcp"
    }],
    "input": "Today is 12-05-2025, what is the temperature today in London?"
  }'
```

@tab Python

```python
import os

from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{
        "type": "mcp_server",
        "name": "weather_service",
        "url": "https://gemini-api-demos.uc.r.appspot.com/mcp",
    }],
    input="Today is 12-05-2025, what is the temperature today in London?",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'mcp_server',
      name: 'weather_service',
      url: 'https://gemini-api-demos.uc.r.appspot.com/mcp',
    },
  ],
  input: 'Today is 12-05-2025, what is the temperature today in London?',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.MCPServer;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
MCPServer mcpTool =
    MCPServer.builder()
        .name("weather_service")
        .url("https://gemini-api-demos.uc.r.appspot.com/mcp")
        .build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(mcpTool))
        .input(
            InteractionsInput.of(
                "Today is 12-05-2025, what is the temperature today in London?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "os"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    mcpServer := gaos_interactions.MCPServer{
        Name: genai.Ptr("weather_service"),
        URL:  genai.Ptr("https://gemini-api-demos.uc.r.appspot.com/mcp"),
    }
    tool := gaos_interactions.NewTool(mcpServer)

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Today is 12-05-2025, what is the temperature today in London?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****ToolSearch****

A tool that allows the model to dynamically search for and load tools into
the model’s context on demand. This allows clients to avoid loading all tool
definitions up front and may help reduce overall token usage and cost.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`tool_search` |
| `name` | `string` | 否 | The name of the function. To be set only for client-side execution. |
| `description` | `string` | 否 | A description of the function. To be set only for client-side execution. |
| `parameters` | `object` | 否 | The JSON Schema for the function's parameters. To be set only for client-side execution. |
| `execution` | `string enum` | 否 | The execution mode of the tool search. 可选值： `server`: Server-side execution mode. Default. `client`: Client-side execution mode. |


****UrlContext****

A tool that can be used by the model to fetch URL context.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`url_context` |


**Example**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "url_context"
    }],
    "input": "Summarize https://www.example.com"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{"type": "url_context"}],
    input="Summarize https://www.example.com",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [{type: 'url_context'}],
  input: 'Summarize https://www.example.com',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.URLContext;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(new URLContext()))
        .input(InteractionsInput.of("Summarize https://www.example.com"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.URLContext{})

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Summarize https://www.example.com")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


### InteractionSseEvent  

**Polymorphic Types:**


****ErrorEvent****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `event_type` | `object` | 是 | 值：`error` |
| `error` | `Error` | 否 | — |
| `error.code` | `string` | 否 | A URI that identifies the error type. |
| `error.message` | `string` | 否 | A human-readable error message. |
| `event_id` | `string` | 否 | The event_id token to be used to resume the interaction stream, from this event. |


**Example**

**Error Event**

```json
{
  "error": {
    "code": "not_found",
    "message": "Failed to get completed interaction: Result not found."
  },
  "event_type": "error"
}
```


****InteractionCompletedEvent****

Signals that the Interaction completed. Sent when the Interaction receives
Complete/Cancel or naturally terminates. No more input can be sent to the
Interaction after this.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `interaction` | `InteractionSseEventInteraction` | 是 | Partial completed interaction resource emitted at the end of the stream. |
| `interaction.id` | `string` | 是 | Output only. A unique identifier for the interaction completion. |
| `interaction.status` | `string enum` | 是 | Output only. The status of the interaction. 可选值： `in_progress`: The interaction is in progress. `requires_action`: The interaction requires action/input from the user. `completed`: The interaction is completed. `failed`: The interaction failed. `cancelled`: The interaction was cancelled. `incomplete`: The interaction is completed, but contains incomplete results (e.g. hitting max_tokens). |
| `interaction.model` | `string` | 否 | The model that will complete your prompt. |
| `interaction.created` | `string` | 否 | Output only. The time at which the response was created in ISO 8601 format. |
| `interaction.updated` | `string` | 否 | Output only. The time at which the response was last updated in ISO 8601 format. |
| `interaction.usage` | `Usage` | 否 | Output only. Statistics on the interaction request's token usage. |
| `interaction.usage.total_input_tokens` | `integer` | 否 | Number of tokens in the prompt (context). |
| `interaction.usage.initial_input_tokens` | `integer` | 否 | Number of input tokens used in the first turn of this interaction. |
| `interaction.usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of input token usage by modality. |
| `interaction.usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `interaction.usage.input_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `interaction.usage.total_cached_tokens` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content). |
| `interaction.usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of cached token usage by modality. |
| `interaction.usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `interaction.usage.cached_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `interaction.usage.total_output_tokens` | `integer` | 否 | Total number of tokens across all the generated responses. |
| `interaction.usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of output token usage by modality. |
| `interaction.usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `interaction.usage.output_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `interaction.usage.total_tool_use_tokens` | `integer` | 否 | Number of tokens present in tool-use prompt(s). |
| `interaction.usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of tool-use token usage by modality. |
| `interaction.usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `interaction.usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `interaction.usage.total_thought_tokens` | `integer` | 否 | Number of tokens of thoughts for thinking models. |
| `interaction.usage.total_tokens` | `integer` | 否 | Total token count for the interaction request (prompt + responses + other internal tokens). |
| `interaction.usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding tool count. |
| `interaction.usage.grounding_tool_count.type` | `string enum` | 否 | The grounding tool type associated with the count. 可选值： `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise. `google_maps`: Grounding with Google Maps. |
| `interaction.usage.grounding_tool_count.count` | `integer` | 否 | The number of grounding tool counts. |
| `interaction.service_tier` | `ServiceTier` | 否 | The service tier for the interaction. 可选值： `flex`: Flex service tier. `standard`: Standard service tier. `priority`: Priority service tier. |
| `interaction.steps` | [`Step`](/api-reference/interactions-api/get-interaction-by-id#Resource:Step) `array` | 否 | Output only. The steps that make up the interaction, if included in this event. |
| `interaction.continuation_token` | `string` | 否 | Opaque token to resume a long decode. Output: set when status is INCOMPLETE and decoding can be resumed. Input: pass the latest token back unchanged when creating the next interaction to continue decoding. |
| `interaction.agent` | `string` | 否 | The agent to interact with. |
| `interaction.object` | `string` | 否 | Output only. The resource type. |
| `event_type` | `object` | 是 | 值：`interaction.completed` |
| `event_id` | `string` | 否 | The event_id token to be used to resume the interaction stream, from this event. |


**Example**

**Interaction Completed**

```json
{
  "event_id": "evt_123",
  "event_type": "interaction.completed",
  "interaction": {
    "created": "2025-12-04T15:01:45Z",
    "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
    "model": "gemini-3.8-flash",
    "status": "completed",
    "updated": "2025-12-04T15:01:45Z"
  }
}
```


****InteractionCreatedEvent****

Server response confirming that a new interaction was created.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `interaction` | `InteractionSseEventInteraction` | 是 | Partial interaction resource emitted when the stream is created. |
| `interaction.id` | `string` | 是 | Output only. A unique identifier for the interaction completion. |
| `interaction.status` | `string enum` | 是 | Output only. The status of the interaction. 可选值： `in_progress`: The interaction is in progress. `requires_action`: The interaction requires action/input from the user. `completed`: The interaction is completed. `failed`: The interaction failed. `cancelled`: The interaction was cancelled. `incomplete`: The interaction is completed, but contains incomplete results (e.g. hitting max_tokens). |
| `interaction.model` | `string` | 否 | The model that will complete your prompt. |
| `interaction.created` | `string` | 否 | Output only. The time at which the response was created in ISO 8601 format. |
| `interaction.updated` | `string` | 否 | Output only. The time at which the response was last updated in ISO 8601 format. |
| `interaction.usage` | `Usage` | 否 | Output only. Statistics on the interaction request's token usage. |
| `interaction.usage.total_input_tokens` | `integer` | 否 | Number of tokens in the prompt (context). |
| `interaction.usage.initial_input_tokens` | `integer` | 否 | Number of input tokens used in the first turn of this interaction. |
| `interaction.usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of input token usage by modality. |
| `interaction.usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `interaction.usage.input_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `interaction.usage.total_cached_tokens` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content). |
| `interaction.usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of cached token usage by modality. |
| `interaction.usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `interaction.usage.cached_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `interaction.usage.total_output_tokens` | `integer` | 否 | Total number of tokens across all the generated responses. |
| `interaction.usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of output token usage by modality. |
| `interaction.usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `interaction.usage.output_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `interaction.usage.total_tool_use_tokens` | `integer` | 否 | Number of tokens present in tool-use prompt(s). |
| `interaction.usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of tool-use token usage by modality. |
| `interaction.usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `interaction.usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `interaction.usage.total_thought_tokens` | `integer` | 否 | Number of tokens of thoughts for thinking models. |
| `interaction.usage.total_tokens` | `integer` | 否 | Total token count for the interaction request (prompt + responses + other internal tokens). |
| `interaction.usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding tool count. |
| `interaction.usage.grounding_tool_count.type` | `string enum` | 否 | The grounding tool type associated with the count. 可选值： `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise. `google_maps`: Grounding with Google Maps. |
| `interaction.usage.grounding_tool_count.count` | `integer` | 否 | The number of grounding tool counts. |
| `interaction.service_tier` | `ServiceTier` | 否 | The service tier for the interaction. 可选值： `flex`: Flex service tier. `standard`: Standard service tier. `priority`: Priority service tier. |
| `interaction.steps` | [`Step`](/api-reference/interactions-api/get-interaction-by-id#Resource:Step) `array` | 否 | Output only. The steps that make up the interaction, if included in this event. |
| `interaction.continuation_token` | `string` | 否 | Opaque token to resume a long decode. Output: set when status is INCOMPLETE and decoding can be resumed. Input: pass the latest token back unchanged when creating the next interaction to continue decoding. |
| `interaction.agent` | `string` | 否 | The agent to interact with. |
| `interaction.object` | `string` | 否 | Output only. The resource type. |
| `event_type` | `object` | 是 | 值：`interaction.created` |
| `event_id` | `string` | 否 | The event_id token to be used to resume the interaction stream, from this event. |


**Example**

**Interaction Created**

```json
{
  "event_id": "evt_123",
  "event_type": "interaction.created",
  "interaction": {
    "created": "2025-12-04T15:01:45Z",
    "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
    "model": "gemini-3.8-flash",
    "status": "in_progress",
    "updated": "2025-12-04T15:01:45Z"
  }
}
```


****InteractionStatusUpdate****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `interaction_id` | `string` | 是 | — |
| `status` | `string enum` | 是 | 可选值： `in_progress`: The interaction is in progress. `requires_action`: The interaction requires action/input from the user. `completed`: The interaction is completed. `failed`: The interaction failed. `cancelled`: The interaction was cancelled. `incomplete`: The interaction is completed, but contains incomplete results (e.g. hitting max_tokens). `requires_continuation`: The interaction requires at least one more request for it to be completed. The next request should set the continuation_token to the one returned by this request. |
| `event_type` | `object` | 是 | 值：`interaction.status_update` |
| `continuation_token` | `string` | 否 | An optional opaque continuation token used to resume decoding from the latest checkpoint after a disconnected stream. |
| `usage` | `Usage` | 否 | Model usage statistics up to this checkpoint. |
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
| `event_id` | `string` | 否 | The event_id token to be used to resume the interaction stream, from this event. |


**Example**

**Interaction Status Update**

```json
{
  "event_type": "interaction.status_update",
  "interaction_id": "v1_ChdTMjQ0YWJ5TUF1TzcxZThQdjRpcnFRcxIXUzI0NGFieU1BdU83MWU4UHY0aXJxUXM",
  "status": "in_progress"
}
```


****StepDelta****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 是 | The 0-based index of the step to which this delta applies. |
| `delta` | `StepDeltaData` | 是 | **Possible Types:** |
| `delta.type` | `object` | 是 | 值：`arguments_delta`；值：`audio`；值：`code_execution_call`；值：`code_execution_result`；值：`document`；值：`file_search_call`；值：`file_search_result`；值：`function_result`；值：`google_maps_call`；值：`google_maps_result`；值：`google_search_call`；值：`google_search_result`；值：`image_annotation_delta`；值：`image`；值：`mcp_server_tool_call`；值：`mcp_server_tool_result`；值：`processing_call`；值：`processing_result`；值：`text_annotation_delta`；值：`text`；值：`thought_signature`；值：`thought_summary`；值：`tool_search_call`；值：`tool_search_result`；值：`url_context_call`；值：`url_context_result`；值：`video` |
| `delta.arguments` | `string` | 是 | The arguments to pass to the Google Maps tool. |
| `delta.mime_type` | `string enum` | 否 | 可选值： `audio/wav`: WAV audio format `audio/mp3`: MP3 audio format `audio/aiff`: AIFF audio format `audio/aac`: AAC audio format `audio/ogg`: OGG audio format `audio/flac`: FLAC audio format `audio/mpeg`: MPEG audio format `audio/m4a`: M4A audio format `audio/l16`: L16 audio format `audio/opus`: OPUS audio format `audio/alaw`: ALAW audio format `audio/mulaw`: MULAW audio format `audio/webm`: WEBM audio format；可选值： `application/pdf`: PDF document format `text/csv`: CSV document format `application/vnd.openxmlformats-officedocument.presentationml.presentation`: PPTX presentation format `application/vnd.ms-powerpoint`: PPT presentation format `application/vnd.oasis.opendocument.presentation`: ODP presentation format `application/vnd.openxmlformats-officedocument.wordprocessingml.document`: DOCX document format `application/msword`: DOC document format `application/vnd.openxmlformats-officedocument.wordprocessingml.template`: DOTX document template format `application/vnd.oasis.opendocument.text`: ODT document format `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`: XLSX spreadsheet format `application/vnd.ms-excel`: XLS spreadsheet format `application/vnd.oasis.opendocument.spreadsheet`: ODS spreadsheet format；可选值： `image/png`: PNG image format `image/jpeg`: JPEG image format `image/webp`: WebP image format `image/heic`: HEIC image format `image/heif`: HEIF image format `image/gif`: GIF image format `image/bmp`: BMP image format `image/tiff`: TIFF image format；可选值： `video/mp4`: MP4 video format `video/mpeg`: MPEG video format `video/mpg`: MPG video format `video/mov`: MOV video format `video/avi`: AVI video format `video/x-flv`: FLV video format `video/webm`: WebM video format `video/wmv`: WMV video format `video/3gpp`: 3GPP video format `video/jpeg2000`: JPEG 2000 video format |
| `delta.data` | `string` | 否 | — |
| `delta.uri` | `string` | 否 | — |
| `delta.sample_rate` | `integer` | 否 | The sample rate of the audio. |
| `delta.channels` | `integer` | 否 | The number of audio channels. |
| `delta.arguments.language` | `string enum` | 否 | Programming language of the `code`. 可选值： `python`: Python >= 3.10, with numpy and simpy available. `bash`: Bash. Only available for Gemini 3.0 model or above. |
| `delta.arguments.code` | `string` | 否 | The code to be executed. |
| `delta.signature` | `string` | 否 | A signature hash for backend validation.；Signature to match the backend source to be part of the generation. |
| `delta.result` | `string` | 是 | **Possible Types:**；The results of the Google Maps. |
| `delta.is_error` | `boolean` | 否 | — |
| `delta.name` | `string` | 是 | — |
| `delta.arguments.queries` | `string array` | 否 | The queries to be executed.；Web search queries for the following-up web search. |
| `delta.result.places` | `Places array` | 否 | The places that were found. |
| `delta.result.places.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `delta.result.places.name` | `string` | 否 | Title of the place. |
| `delta.result.places.url` | `string` | 否 | URI reference of the place. |
| `delta.result.places.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `delta.result.places.review_snippets.title` | `string` | 否 | Title of the review. |
| `delta.result.places.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `delta.result.places.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `delta.result.widget_context_token` | `string` | 否 | Resource name of the Google Maps widget context token. |
| `delta.result.search_suggestions` | `string` | 否 | Web content snippet that can be embedded in a web page or an app webview. |
| `delta.annotations` | `ImageAnnotation array` | 否 | Citation information for model-generated image content. **Possible Types:**；Citation information for model-generated content. **Possible Types:** |
| `delta.annotations.type` | `object` | 是 | 值：`image_metadata`；值：`url_citation`；值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`word_info` |
| `delta.annotations.reference_type` | `string enum` | 否 | How the model uses this image. 可选值： `base_image`: The image to edit; the mask is applied to it. At most one per turn. If no image is marked, the model selects the image to edit. `mask`: A mask over the base image. White pixels mark the area to edit. Exactly one per masked edit; must match the base image's size. |
| `delta.annotations.url` | `string` | 否 | The URL.；URI reference of the place. |
| `delta.annotations.title` | `string` | 否 | The title of the URL. |
| `delta.annotations.image_url` | `string` | 否 | The URL of the image from the source used for grounding. |
| `delta.resolution` | `MediaResolution` | 否 | The resolution of the media. 可选值： `low`: Low resolution. `medium`: Medium resolution. `high`: High resolution. `ultra_high`: Ultra high resolution. |
| `delta.server_name` | `string` | 是 | — |
| `delta.annotations.document_uri` | `string` | 否 | The URI of the file. |
| `delta.annotations.file_name` | `string` | 否 | The name of the file. |
| `delta.annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `delta.annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `delta.annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `delta.annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `delta.annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `delta.annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `delta.annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `delta.annotations.name` | `string` | 否 | Title of the place. |
| `delta.annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `delta.annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `delta.annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `delta.annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `delta.annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `delta.annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `delta.annotations.text` | `string` | 否 | The transcribed word. |
| `delta.annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `delta.annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `delta.annotations.language_code` | `string` | 否 | Optional. Represents the [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) language code of the detected language for this word or segment (e.g. "en", "es"). Populated automatically in `verbatim` transcription mode. |
| `delta.text` | `string` | 是 | — |
| `delta.content` | [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) | 否 | A new summary item to be added to the thought. |
| `delta.arguments.function_names` | `string array` | 否 | List of function names to load explicitly. |
| `delta.arguments.urls` | `string array` | 否 | The URLs to fetch. |
| `delta.result.url` | `string` | 否 | The URL that was fetched. |
| `delta.result.status` | `string enum` | 否 | The status of the URL retrieval. 可选值： `success`: Url retrieval is successful. `error`: Url retrieval is failed due to error. `paywall`: Url retrieval is failed because the content is behind paywall. `unsafe`: Url retrieval is failed because the content is unsafe. |
| `event_type` | `object` | 是 | 值：`step.delta` |
| `event_id` | `string` | 否 | The event_id token to be used to resume the interaction stream, from this event. |
| `metadata` | `StepDeltaMetadata` | 否 | — |
| `metadata.total_usage` | `Usage` | 否 | Statistics on the interaction request's token usage. |
| `metadata.total_usage.total_input_tokens` | `integer` | 否 | Number of tokens in the prompt (context). |
| `metadata.total_usage.initial_input_tokens` | `integer` | 否 | Number of input tokens used in the first turn of this interaction. |
| `metadata.total_usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of input token usage by modality. |
| `metadata.total_usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `metadata.total_usage.input_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `metadata.total_usage.total_cached_tokens` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content). |
| `metadata.total_usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of cached token usage by modality. |
| `metadata.total_usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `metadata.total_usage.cached_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `metadata.total_usage.total_output_tokens` | `integer` | 否 | Total number of tokens across all the generated responses. |
| `metadata.total_usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of output token usage by modality. |
| `metadata.total_usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `metadata.total_usage.output_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `metadata.total_usage.total_tool_use_tokens` | `integer` | 否 | Number of tokens present in tool-use prompt(s). |
| `metadata.total_usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of tool-use token usage by modality. |
| `metadata.total_usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `metadata.total_usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `metadata.total_usage.total_thought_tokens` | `integer` | 否 | Number of tokens of thoughts for thinking models. |
| `metadata.total_usage.total_tokens` | `integer` | 否 | Total token count for the interaction request (prompt + responses + other internal tokens). |
| `metadata.total_usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding tool count. |
| `metadata.total_usage.grounding_tool_count.type` | `string enum` | 否 | The grounding tool type associated with the count. 可选值： `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise. `google_maps`: Grounding with Google Maps. |
| `metadata.total_usage.grounding_tool_count.count` | `integer` | 否 | The number of grounding tool counts. |


**Example**

**Step Delta**

```json
{
  "delta": {
    "type": "text",
    "text": "Hello"
  },
  "event_type": "step.delta",
  "index": 0
}
```


****StepStart****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 是 | The 0-based index of the step. |
| `step` | [`Step`](/api-reference/interactions-api/get-interaction-by-id#Resource:Step) | 是 | — |
| `event_type` | `object` | 是 | 值：`step.start` |
| `event_id` | `string` | 否 | The event_id token to be used to resume the interaction stream, from this event. |


**Example**

**Step Start**

```json
{
  "event_type": "step.start",
  "index": 0,
  "step": {
    "type": "model_output"
  }
}
```


****StepStop****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 是 | The 0-based index of the step that stopped. |
| `event_type` | `object` | 是 | 值：`step.stop` |
| `usage` | `Usage` | 否 | Cumulative model usage stats from the start of the session. |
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
| `step_usage` | `Usage` | 否 | Model usage stats for this specific step. |
| `step_usage.total_input_tokens` | `integer` | 否 | Number of tokens in the prompt (context). |
| `step_usage.initial_input_tokens` | `integer` | 否 | Number of input tokens used in the first turn of this interaction. |
| `step_usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of input token usage by modality. |
| `step_usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `step_usage.input_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `step_usage.total_cached_tokens` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content). |
| `step_usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of cached token usage by modality. |
| `step_usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `step_usage.cached_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `step_usage.total_output_tokens` | `integer` | 否 | Total number of tokens across all the generated responses. |
| `step_usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of output token usage by modality. |
| `step_usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `step_usage.output_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `step_usage.total_tool_use_tokens` | `integer` | 否 | Number of tokens present in tool-use prompt(s). |
| `step_usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of tool-use token usage by modality. |
| `step_usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `step_usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `step_usage.total_thought_tokens` | `integer` | 否 | Number of tokens of thoughts for thinking models. |
| `step_usage.total_tokens` | `integer` | 否 | Total token count for the interaction request (prompt + responses + other internal tokens). |
| `step_usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding tool count. |
| `step_usage.grounding_tool_count.type` | `string enum` | 否 | The grounding tool type associated with the count. 可选值： `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise. `google_maps`: Grounding with Google Maps. |
| `step_usage.grounding_tool_count.count` | `integer` | 否 | The number of grounding tool counts. |
| `event_id` | `string` | 否 | The event_id token to be used to resume the interaction stream, from this event. |


**Example**

**Step Stop**

```json
{
  "event_type": "step.stop",
  "index": 0
}
```


### ResponseFormat  

**Polymorphic Types:**


****AudioResponseFormat****

Configuration for audio output format.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`audio` |
| `mime_type` | `string enum` | 否 | The MIME type of the audio output. 可选值： `audio/mp3`: MP3 audio format. `audio/ogg_opus`: OGG Opus audio format. `audio/l16`: Raw PCM (L16) audio format. `audio/wav`: WAV audio format. `audio/alaw`: A-law audio format. `audio/mulaw`: Mu-law audio format. |
| `delivery` | `string enum` | 否 | The delivery mode for the audio output. 可选值： `inline`: Audio data is returned inline in the response. `uri`: Audio data is returned as a URI. |
| `sample_rate` | `integer` | 否 | Sample rate in Hz. |
| `bit_rate` | `integer` | 否 | Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |


**Example**

**Audio Output**

```json
{
  "type": "audio",
  "sample_rate": 24000
}
```


****ImageResponseFormat****

Configuration for image output format.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`image` |
| `mime_type` | `string enum` | 否 | The MIME type of the image output. 可选值： `image/jpeg`: JPEG image format. `image/png`: PNG image format. |
| `delivery` | `string enum` | 否 | The delivery mode for the image output. 可选值： `inline`: Image data is returned inline in the response. `uri`: Image data is returned as a URI. |
| `aspect_ratio` | `string enum` | 否 | The aspect ratio for the image output. 可选值： `1:1`: 1:1 aspect ratio. `2:3`: 2:3 aspect ratio. `3:2`: 3:2 aspect ratio. `3:4`: 3:4 aspect ratio. `4:3`: 4:3 aspect ratio. `4:5`: 4:5 aspect ratio. `5:4`: 5:4 aspect ratio. `9:16`: 9:16 aspect ratio. `16:9`: 16:9 aspect ratio. `21:9`: 21:9 aspect ratio. `1:8`: 1:8 aspect ratio. `8:1`: 8:1 aspect ratio. `1:4`: 1:4 aspect ratio. `4:1`: 4:1 aspect ratio. |
| `image_size` | `string enum` | 否 | The size of the image output. 可选值： `512`: 512px image size. `1K`: 1K image size. `2K`: 2K image size. `4K`: 4K image size. `8K`: 8K image size. |
| `background` | `string enum` | 否 | Background transparency mode for the image output. 可选值： `auto`: The model automatically decides whether the background is transparent or opaque based on the prompt. Supported when the output MIME type is `image/png`, `image/jpeg`, or unset (when unset, transparent images are returned as `image/png` and opaque images as `image/jpeg`). `transparent`: Generates an image with a transparent background. Supported when the output MIME type is `image/png` or unset (unset returns `image/png`); fails with `INVALID_ARGUMENT` when the output MIME type is `image/jpeg`. `opaque`: Generates an image with an opaque background. |


**Example**

**Image Output**

```json
{
  "type": "image",
  "aspect_ratio": "16:9",
  "image_size": "1K",
  "mime_type": "image/jpeg"
}
```


****TextResponseFormat****

Configuration for text output format.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`text` |
| `mime_type` | `string enum` | 否 | The MIME type of the text output. 可选值： `application/json`: JSON output format. `text/plain`: Plain text output format. |
| `schema` | `object` | 否 | The JSON schema that the output should conform to. Only applicable when mime_type is application/json. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced; validate these in your application. `minItems` and `maxItems` are enforced. Schemas that are too complex to enforce (for example, large `maxItems` on nested arrays) return a 400 INVALID_ARGUMENT error. |


**Example**

**Text Output (JSON Schema)**

```json
{
  "type": "text",
  "mime_type": "application/json",
  "schema": {
    "type": "object",
    "properties": {
      "ingredients": {
        "type": "array",
        "items": {
          "type": "string"
        }
      },
      "recipe_name": {
        "type": "string"
      }
    },
    "required": [
      "ingredients",
      "recipe_name"
    ]
  }
}
```


****VideoResponseFormat****

Configuration for video output format.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`video` |
| `delivery` | `string enum` | 否 | The delivery mode for the video output. 可选值： `inline`: Video data is returned inline in the response. `uri`: Video data is returned as a URI. |
| `aspect_ratio` | `string enum` | 否 | The aspect ratio for the video output. 可选值： `16:9`: 16:9 aspect ratio. `9:16`: 9:16 aspect ratio. |
| `duration` | `string` | 否 | The duration for the video output. |
| `resolution` | `string enum` | 否 | The video output resolution. Defaults to 720p. 可选值： `360p`: 360p resolution. `720p`: 720p resolution. `1080p`: 1080p resolution. `4k`: 4K resolution. |


**Example**

**Video Output**

```json
{
  "type": "video",
  "aspect_ratio": "16:9",
  "delivery": "inline"
}
```


### Step  

A step in the interaction.

**Polymorphic Types:**


****CodeExecutionCallStep****

Code execution call step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `arguments` | `CodeExecutionCallStepArguments` | 是 | The arguments to pass to the code execution. |
| `arguments.language` | `string enum` | 否 | Programming language of the `code`. 可选值： `python`: Python >= 3.10, with numpy and simpy available. `bash`: Bash. Only available for Gemini 3.0 model or above. |
| `arguments.code` | `string` | 否 | The code to be executed. |
| `id` | `string` | 是 | A unique ID for this specific tool call. |
| `type` | `object` | 是 | 值：`code_execution_call` |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**CodeExecutionCallStep**

```json
{
  "type": "code_execution_call",
  "arguments": {
    "code": "print(sum(range(1, 11)))"
  },
  "id": "code_call_71021"
}
```


****CodeExecutionResultStep****

Code execution result step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) `array` or `string` | 是 | The output of the code execution. **Possible Types:** |
| `call_id` | `string` | 是 | ID to match the ID from the function call block. |
| `type` | `object` | 是 | 值：`code_execution_result` |
| `is_error` | `boolean` | 否 | Whether the code execution resulted in an error. |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**CodeExecutionResultStep**

```json
{
  "type": "code_execution_result",
  "call_id": "code_call_71021",
  "result": "55\n"
}
```


****FileSearchCallStep****

File Search call step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | A unique ID for this specific tool call. |
| `type` | `object` | 是 | 值：`file_search_call` |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**FileSearchCallStep**

```json
{
  "type": "file_search_call",
  "id": "file_call_88192"
}
```


****FileSearchResultStep****

File Search result step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `call_id` | `string` | 是 | ID to match the ID from the function call block. |
| `type` | `object` | 是 | 值：`file_search_result` |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**FileSearchResultStep**

```json
{
  "type": "file_search_result",
  "call_id": "file_call_88192"
}
```


****FunctionCallStep****

A function tool call step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 是 | The name of the tool to call. |
| `arguments` | `object` | 是 | The arguments to pass to the function. |
| `id` | `string` | 是 | A unique ID for this specific tool call. |
| `type` | `object` | 是 | 值：`function_call` |


**Example**

**FunctionCallStep**

```json
{
  "name": "get_weather",
  "type": "function_call",
  "arguments": {
    "location": "Boston, MA"
  },
  "id": "call_98231"
}
```


****FunctionResultStep****

Result of a function tool call.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | ([`AudioContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:AudioContent) or [`DocumentContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:DocumentContent) or [`Function`](/api-reference/interactions-api/get-interaction-by-id#Resource:Function) or [`ImageContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:ImageContent) or [`TextContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:TextContent) or [`VideoContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:VideoContent)) `array` or `object` or `string` | 是 | The result of the tool call. **Possible Types:** |
| `call_id` | `string` | 是 | ID to match the ID from the function call block. |
| `type` | `object` | 是 | 值：`function_result` |
| `name` | `string` | 否 | The name of the tool that was called. |
| `is_error` | `boolean` | 否 | Whether the tool call resulted in an error. |


**Example**

**FunctionResultStep**

```json
{
  "name": "get_weather",
  "type": "function_result",
  "call_id": "call_98231",
  "result": [
    {
      "type": "text",
      "text": "{\"weather\":\"sunny\"}"
    }
  ]
}
```


****GoogleMapsCallStep****

Google Maps call step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | A unique ID for this specific tool call. |
| `type` | `object` | 是 | 值：`google_maps_call` |
| `arguments` | `GoogleMapsCallStepArguments` | 否 | The arguments to pass to the Google Maps tool. |
| `arguments.queries` | `string array` | 否 | The queries to be executed. |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**GoogleMapsCallStep**

```json
{
  "type": "google_maps_call",
  "arguments": {
    "latitude": 37.7749,
    "longitude": -122.4194
  },
  "id": "maps_call_39201"
}
```


****GoogleMapsResultStep****

Google Maps result step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | `GoogleMapsResultItem array` | 是 | — |
| `result.places` | `GoogleMapsResultPlaces array` | 否 | — |
| `result.places.place_id` | `string` | 否 | — |
| `result.places.name` | `string` | 否 | — |
| `result.places.url` | `string` | 否 | — |
| `result.places.review_snippets` | `ReviewSnippet array` | 否 | — |
| `result.places.review_snippets.title` | `string` | 否 | Title of the review. |
| `result.places.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `result.places.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `result.widget_context_token` | `string` | 否 | — |
| `call_id` | `string` | 是 | ID to match the ID from the function call block. |
| `type` | `object` | 是 | 值：`google_maps_result` |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**GoogleMapsResultStep**

```json
{
  "type": "google_maps_result",
  "call_id": "maps_call_39201",
  "result": [
    {
      "name": "Golden Gate Park",
      "place_id": "ChIJIQBpAG2ahYAR9R7bNdTLg8M",
      "rating": 4.8
    }
  ]
}
```


****GoogleSearchCallStep****

Google Search call step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `arguments` | `GoogleSearchCallStepArguments` | 是 | The arguments to pass to Google Search. |
| `arguments.queries` | `string array` | 否 | Web search queries for the following-up web search. |
| `id` | `string` | 是 | A unique ID for this specific tool call. |
| `type` | `object` | 是 | 值：`google_search_call` |
| `search_type` | `string enum` | 否 | The type of search grounding enabled. 可选值： `web_search`: Setting this field enables web search. Only text results are returned. `image_search`: Setting this field enables image search. Image bytes are returned. |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**GoogleSearchCallStep**

```json
{
  "type": "google_search_call",
  "arguments": {
    "query": "Who won the men's 100m in Paris 2024?"
  },
  "id": "search_call_19201"
}
```


****GoogleSearchResultStep****

Google Search result step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | `GoogleSearchResultItem array` | 是 | The results of the Google Search. |
| `result.search_suggestions` | `string` | 否 | Web content snippet that can be embedded in a web page or an app webview. |
| `call_id` | `string` | 是 | ID to match the ID from the function call block. |
| `type` | `object` | 是 | 值：`google_search_result` |
| `is_error` | `boolean` | 否 | Whether the Google Search resulted in an error. |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**GoogleSearchResultStep**

```json
{
  "type": "google_search_result",
  "call_id": "search_call_19201",
  "result": [
    {
      "title": "Paris 2024 Olympics: Noah Lyles wins men's 100m gold",
      "url": "https://olympics.com/en/news/paris-2024-noah-lyles-wins-mens-100m-gold",
      "snippet": "American Noah Lyles won the Olympic men's 100m gold medal in a photo finish."
    }
  ]
}
```


****McpServerToolCallStep****

MCPServer tool call step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 是 | The name of the tool which was called. |
| `server_name` | `string` | 是 | The name of the used MCP server. |
| `arguments` | `object` | 是 | The JSON object of arguments for the function. |
| `id` | `string` | 是 | A unique ID for this specific tool call. |
| `type` | `object` | 是 | 值：`mcp_server_tool_call` |


**Example**

**McpServerToolCallStep**

```json
{
  "name": "calculate_tax",
  "type": "mcp_server_tool_call",
  "arguments": {
    "income": 120000,
    "state": "CA"
  },
  "id": "mcp_call_29012",
  "server_name": "financial_mcp_server"
}
```


****McpServerToolResultStep****

MCPServer tool result step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | ([`AudioContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:AudioContent) or [`DocumentContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:DocumentContent) or [`Function`](/api-reference/interactions-api/get-interaction-by-id#Resource:Function) or [`ImageContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:ImageContent) or [`TextContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:TextContent) or [`VideoContent`](/api-reference/interactions-api/get-interaction-by-id#Resource:VideoContent)) `array` or `object` or `string` | 是 | The output from the MCP server call. Can be simple text or rich content. **Possible Types:** |
| `call_id` | `string` | 是 | ID to match the ID from the function call block. |
| `type` | `object` | 是 | 值：`mcp_server_tool_result` |
| `name` | `string` | 否 | Name of the tool which is called for this specific tool call. |
| `server_name` | `string` | 否 | The name of the used MCP server. |


**Example**

**McpServerToolResultStep**

```json
{
  "name": "calculate_tax",
  "type": "mcp_server_tool_result",
  "call_id": "mcp_call_29012",
  "result": {
    "tax_due": 32400
  },
  "server_name": "financial_mcp_server"
}
```


****ModelOutputStep****

Output generated by the model.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`model_output` |
| `content` | [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) `array` | 否 | — |


**Example**

**ModelOutputStep**

```json
{
  "type": "model_output",
  "content": [
    {
      "type": "text",
      "text": "The capital of France is Paris."
    }
  ]
}
```


****ProcessingCallStep****

A server-initiated processing step for media analysis (e.g. video
understanding).


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | A unique ID for this specific tool call. |
| `type` | `object` | 是 | 值：`processing_call` |
| `signature` | `string` | 否 | A signature hash for backend validation. |


****ProcessingResultStep****

The result of a server-initiated media processing step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `call_id` | `string` | 是 | ID to match the ID from the function call block. |
| `type` | `object` | 是 | 值：`processing_result` |
| `signature` | `string` | 否 | A signature hash for backend validation. |


****SystemInputStep****

A step representing mid-conversation developer instructions.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`system_input` |
| `content` | [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) `array` | 否 | The content of the system input step. |
| `added_tools` | [`Tool`](/api-reference/interactions-api/get-interaction-by-id#Resource:Tool) `array` | 否 | Optional. Tools dynamically added at this point in the conversation. |
| `removed_tools` | [`Tool`](/api-reference/interactions-api/get-interaction-by-id#Resource:Tool) `array` | 否 | Optional. Tools dynamically removed at this point in the conversation. |


**Example**

**SystemInputStep**

```json
{
  "type": "system_input",
  "content": [
    {
      "type": "text",
      "text": "Respond in French."
    }
  ]
}
```


****ThoughtStep****

A thought step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`thought` |
| `signature` | `string` | 否 | A signature hash for backend validation. |
| `summary` | [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) `array` | 否 | A summary of the thought. |


**Example**

**ThoughtStep**

```json
{
  "type": "thought",
  "signature": "thought_sig_abcd1234",
  "summary": [
    {
      "type": "text",
      "text": "The model is searching Google for the capital of France."
    }
  ]
}
```


****ToolSearchCallStep****

Tool search call step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `arguments` | `ToolSearchCallStepArguments` | 是 | The arguments for tool search. |
| `arguments.function_names` | `string array` | 否 | List of function names to load explicitly. |
| `id` | `string` | 是 | A unique ID for this specific tool call. |
| `type` | `object` | 是 | 值：`tool_search_call` |
| `signature` | `string` | 否 | A signature hash for backend validation. |


****ToolSearchResultStep****

Tool search result step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `call_id` | `string` | 是 | ID to match the ID from the function call block. |
| `type` | `object` | 是 | 值：`tool_search_result` |
| `result` | [`Function`](/api-reference/interactions-api/get-interaction-by-id#Resource:Function) `array` | 否 | The retrieved function definitions. |
| `signature` | `string` | 否 | A signature hash for backend validation. |


****UrlContextCallStep****

URL context call step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `arguments` | `UrlContextCallArguments` | 是 | The arguments to pass to the URL context. |
| `arguments.urls` | `string array` | 否 | The URLs to fetch. |
| `id` | `string` | 是 | A unique ID for this specific tool call. |
| `type` | `object` | 是 | 值：`url_context_call` |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**UrlContextCallStep**

```json
{
  "type": "url_context_call",
  "arguments": {
    "urls": [
      "https://www.example.com"
    ]
  },
  "id": "url_call_10219"
}
```


****UrlContextResultStep****

URL context result step.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | `UrlContextResult array` | 是 | The results of the URL context. |
| `result.url` | `string` | 否 | The URL that was fetched. |
| `result.status` | `string enum` | 否 | The status of the URL retrieval. 可选值： `success`: Url retrieval is successful. `error`: Url retrieval is failed due to error. `paywall`: Url retrieval is failed because the content is behind paywall. `unsafe`: Url retrieval is failed because the content is unsafe. |
| `call_id` | `string` | 是 | ID to match the ID from the function call block. |
| `type` | `object` | 是 | 值：`url_context_result` |
| `is_error` | `boolean` | 否 | Whether the URL context resulted in an error. |
| `signature` | `string` | 否 | A signature hash for backend validation. |


**Example**

**UrlContextResultStep**

```json
{
  "type": "url_context_result",
  "call_id": "url_call_10219",
  "result": [
    {
      "title": "Example Domain",
      "url": "https://www.example.com",
      "snippet": "This domain is for use in illustrative examples in documents."
    }
  ]
}
```


****UserInputStep****

Input provided by the user.


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`user_input` |
| `content` | [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) `array` | 否 | — |


**Example**

**UserInputStep**

```json
{
  "type": "user_input",
  "content": [
    {
      "type": "text",
      "text": "What is the capital of France?"
    }
  ]
}
```


### EnvironmentConfig  

Configuration for a custom environment.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`remote` |
| `sources` | `Source array` | 否 | — |
| `sources.type` | `string enum` | 否 | 可选值： `gcs`: A Cloud Storage bucket. `inline`: Inline content. `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `sources.source` | `string` | 否 | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `sources.target` | `string` | 否 | Where the source should appear in the environment. |
| `sources.content` | `string` | 否 | The inline content if `type` is `INLINE`. |
| `sources.encoding` | `string` | 否 | Optional encoding for inline content (e.g. `base64`). |
| `network` | [`EnvironmentNetworkEgressAllowlist`](/api-reference/interactions-api/get-interaction-by-id#Resource:EnvironmentNetworkEgressAllowlist) or `string enum` | 否 | Network configuration for the environment. **Possible Types:** |
| `network.allowlist` | `EgressRule array` or `string enum` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. **Possible Types:** |
| `network.allowlist.domain` | `string` | 是 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `network.allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `network.allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |
| `environment_id` | `string` | 否 | Optional. The environment ID for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment. |
| `env` | `object` or `string` | 否 | Environment variables to set in the sandbox environment. **Possible Types:** |
| `mode` | `string enum` | 否 | The compute lifecycle mode for this environment. 可选值： `on_demand`: The compute lifecycle mode for this environment. `self_hosted`: The compute lifecycle mode for this environment. |
| `custom_config` | `object` | 否 | Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`. |


**Example**


:::tabs

@tab Inline Sources

```json
{
  "type": "remote",
  "sources": [
    {
      "type": "inline",
      "content": "You are a data analyst. Always include visualizations and export results as PDF.",
      "target": ".agents/AGENTS.md"
    },
    {
      "type": "inline",
      "content": "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html",
      "target": ".agents/skills/slide-maker/SKILL.md"
    }
  ]
}
```

@tab External Sources

```json
{
  "type": "remote",
  "sources": [
    {
      "type": "repository",
      "source": "https://github.com/my-org/my-skills.git",
      "target": ".agents/skills"
    },
    {
      "type": "gcs",
      "source": "gs://my-bucket/my-folder",
      "target": "/workspace/data"
    }
  ]
}
```

@tab Network Allowlist

```json
{
  "type": "remote",
  "network": {
    "allowlist": [
      {
        "domain": "pypi.org"
      },
      {
        "domain": "*.github.com"
      }
    ]
  }
}
```

@tab Proxy Credentials

```json
{
  "type": "remote",
  "network": {
    "allowlist": [
      {
        "domain": "api.github.com",
        "transform": {
          "Authorization": "Bearer YOUR_GITHUB_TOKEN"
        }
      }
    ]
  }
}
```

:::


### EnvironmentNetworkEgressAllowlist  

Network egress configuration for the environment.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `allowlist` | `EgressRule array` or `string enum` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. **Possible Types:** |
| `allowlist.domain` | `string` | 是 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |


**Example**

**Network Allowlist**

```json
{
  "allowlist": [
    {
      "domain": "github.com",
      "transform": [
        {
          "Authorization": "Bearer your-token"
        }
      ]
    },
    {
      "domain": "*.googleapis.com"
    }
  ]
}
```


### ToolChoiceConfig  

The tool choice configuration containing allowed tools.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `allowed_tools` | `AllowedTools` | 否 | The allowed tools. |
| `allowed_tools.mode` | `string enum` | 否 | The mode of the tool choice. 可选值： `auto`: Auto tool choice. `any`: Any tool choice. `none`: No tool choice. `validated`: Validated tool choice. |
| `allowed_tools.tools` | `string array` | 否 | The names of the allowed tools. |


**Example**

```json
{
  "allowed_tools": {
    "mode": "any",
    "tools": [
      "my_tool"
    ]
  }
}
```


### AudioContent  

An audio content block.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`audio` |
| `data` | `string` | 否 | The audio content. |
| `uri` | `string` | 否 | The URI of the audio. |
| `channels` | `integer` | 否 | The number of audio channels. |
| `sample_rate` | `integer` | 否 | The sample rate of the audio. |
| `processing` | `AudioMediaProcessing` or `string enum` | 否 | How the model processes this audio for understanding. **Possible Types:** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | Optional. Segment start time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative. |
| `processing.end_offset` | `string` | 否 | Optional. Segment end time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be positive and greater than `start_offset` if `start_offset` is set. |
| `mime_type` | `string enum` | 否 | The mime type of the audio. 可选值： `audio/wav`: WAV audio format `audio/mp3`: MP3 audio format `audio/aiff`: AIFF audio format `audio/aac`: AAC audio format `audio/ogg`: OGG audio format `audio/flac`: FLAC audio format `audio/mpeg`: MPEG audio format `audio/m4a`: M4A audio format `audio/l16`: L16 audio format `audio/opus`: OPUS audio format `audio/alaw`: ALAW audio format `audio/mulaw`: MULAW audio format `audio/webm`: WEBM audio format |


**Example**

**Audio**

```json
{
  "type": "audio",
  "data": "BASE64_ENCODED_AUDIO",
  "mime_type": "audio/wav"
}
```


### DocumentContent  

A document content block.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`document` |
| `data` | `string` | 否 | The document content. |
| `uri` | `string` | 否 | The URI of the document. |
| `resolution` | `MediaResolution` | 否 | The resolution of the media. Applicable when PAGE_IMAGE is selected in content_layers. 可选值： `low`: Low resolution. `medium`: Medium resolution. `high`: High resolution. `ultra_high`: Ultra high resolution. |
| `processing` | `DocumentMediaProcessing` or `string enum` | 否 | How the model processes this document for understanding. **Possible Types:** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.page_options` | `PageProcessingOptions` | 否 | Options for paginated documents. Only valid for paginated document MIME types (e.g. PDF, Office documents, and presentations). |
| `processing.page_options.start_page` | `integer` | 否 | Optional. 1-indexed start page, inclusive. |
| `processing.page_options.end_page` | `integer` | 否 | Optional. 1-indexed end page, inclusive. Must be >= `start_page` if `start_page` is set. |
| `processing.page_options.content_layers` | `string enum array` | 否 | Optional. Content layers to extract from a paginated document. 可选值： `page_image`: A rendered image of the page. `page_text`: The text of the page. |
| `processing.spreadsheet_options` | `SpreadsheetProcessingOptions` | 否 | Options for spreadsheets. Only valid for spreadsheet MIME types (.xlsx, .xls, .ods). |
| `processing.spreadsheet_options.visible_cells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `processing.spreadsheet_options.sheet_index` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `processing.spreadsheet_options.content_layers` | `string enum array` | 否 | Optional. Content layers to extract from a spreadsheet. 可选值： `visual`: A rendered image of the sheet. `data`: Cell values, merges, and formats. `formulas`: Formula expressions and their computed results. |
| `mime_type` | `string enum` | 否 | The mime type of the document. 可选值： `application/pdf`: PDF document format `text/csv`: CSV document format `application/vnd.openxmlformats-officedocument.presentationml.presentation`: PPTX presentation format `application/vnd.ms-powerpoint`: PPT presentation format `application/vnd.oasis.opendocument.presentation`: ODP presentation format `application/vnd.openxmlformats-officedocument.wordprocessingml.document`: DOCX document format `application/msword`: DOC document format `application/vnd.openxmlformats-officedocument.wordprocessingml.template`: DOTX document template format `application/vnd.oasis.opendocument.text`: ODT document format `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`: XLSX spreadsheet format `application/vnd.ms-excel`: XLS spreadsheet format `application/vnd.oasis.opendocument.spreadsheet`: ODS spreadsheet format |


**Example**

**Document**

```json
{
  "type": "document",
  "data": "BASE64_ENCODED_DOCUMENT",
  "mime_type": "application/pdf"
}
```


### Function  

A tool that can be used by the model.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`function` |
| `name` | `string` | 否 | The name of the function. |
| `description` | `string` | 否 | A description of the function. |
| `parameters` | `object` | 否 | The JSON Schema for the function's parameters. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced. |
| `defer_loading` | `boolean` | 否 | If true, the function's loading is deferred. |
| `short_description` | `string` | 否 | A brief description of the function, shown to the model as a short summary of functions with `defer_loading` set to true. |


**Example**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "function",
      "name": "get_weather",
      "description": "Get the current weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. San Francisco, CA"
          }
        },
        "required": ["location"]
      }
    }],
    "input": "What is the weather like in Boston, MA?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{
        "type": "function",
        "name": "get_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": (
                        "The city and state, e.g. San Francisco, CA"
                    ),
                }
            },
            "required": ["location"],
        },
    }],
    input="What is the weather like in Boston?",
)
print(response.steps[-1])
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'function',
      name: 'get_weather',
      description: 'Get the current weather in a given location',
      parameters: {
        type: 'object',
        properties: {
          location: {
            type: 'string',
            description: 'The city and state, e.g. San Francisco, CA',
          },
        },
        required: ['location'],
      },
    },
  ],
  input: 'What is the weather like in Boston?',
});
console.log(interaction.steps.at(-1));
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Function;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;
import java.util.Map;

Client client = new Client();
Map<String, Object> parameters =
    Map.of(
        "type", "object",
        "properties",
            Map.of(
                "location",
                Map.of(
                    "type", "string",
                    "description", "The city and state, e.g. San Francisco, CA")),
        "required", List.of("location"));
Function functionTool =
    Function.builder()
        .name("get_weather")
        .description("Get the current weather in a given location")
        .parameters(parameters)
        .build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(functionTool))
        .input(InteractionsInput.of("What is the weather like in Boston?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
List<Step> steps = interaction.steps().orElse(List.of());
if (!steps.isEmpty()) {
  System.out.println(steps.get(steps.size() - 1));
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
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    function := gaos_interactions.Function{
        Name:        genai.Ptr("get_weather"),
        Description: genai.Ptr("Get the current weather in a given location"),
        Parameters: map[string]any{
            "type": "object",
            "properties": map[string]any{
                "location": map[string]any{
                    "type":        "string",
                    "description": "The city and state, e.g. San Francisco, CA",
                },
            },
            "required": []string{"location"},
        },
    }

    tool := gaos_interactions.NewTool(function)

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the weather like in Boston, MA?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil {
        for _, step := range res.Interaction.Steps {
            if step.FunctionCallStep != nil {
                fmt.Println("Function Call:", step.FunctionCallStep.Name)
                fmt.Println("Arguments:", step.FunctionCallStep.Arguments)
            }
        }
    }
}
```

:::


### ImageContent  

An image content block.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`image` |
| `data` | `string` | 否 | The image content. |
| `uri` | `string` | 否 | The URI of the image. |
| `resolution` | `MediaResolution` | 否 | The resolution of the media. 可选值： `low`: Low resolution. `medium`: Medium resolution. `high`: High resolution. `ultra_high`: Ultra high resolution. |
| `annotations` | `ImageAnnotation array` | 否 | Metadata and annotations for this image. **Possible Types:** |
| `annotations.type` | `object` | 是 | 值：`image_metadata`；值：`url_citation` |
| `annotations.reference_type` | `string enum` | 否 | How the model uses this image. 可选值： `base_image`: The image to edit; the mask is applied to it. At most one per turn. If no image is marked, the model selects the image to edit. `mask`: A mask over the base image. White pixels mark the area to edit. Exactly one per masked edit; must match the base image's size. |
| `annotations.url` | `string` | 否 | The URL. |
| `annotations.title` | `string` | 否 | The title of the URL. |
| `annotations.image_url` | `string` | 否 | The URL of the image from the source used for grounding. |
| `mime_type` | `string enum` | 否 | The mime type of the image. 可选值： `image/png`: PNG image format `image/jpeg`: JPEG image format `image/webp`: WebP image format `image/heic`: HEIC image format `image/heif`: HEIF image format `image/gif`: GIF image format `image/bmp`: BMP image format `image/tiff`: TIFF image format |


**Example**

**Image**

```json
{
  "type": "image",
  "data": "BASE64_ENCODED_IMAGE",
  "mime_type": "image/png"
}
```


### TextContent  

A text content block.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `text` | `string` | 是 | The text content. |
| `type` | `object` | 是 | 值：`text` |
| `annotations` | `Annotation array` | 否 | Citation information for model-generated content. **Possible Types:** |
| `annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `annotations.document_uri` | `string` | 否 | The URI of the file. |
| `annotations.file_name` | `string` | 否 | The name of the file. |
| `annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `annotations.name` | `string` | 否 | Title of the place. |
| `annotations.url` | `string` | 否 | URI reference of the place.；The URL. |
| `annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `annotations.title` | `string` | 否 | The title of the URL. |
| `annotations.image_url` | `string` | 否 | The URL of the image from the source used for grounding. |
| `annotations.text` | `string` | 否 | The transcribed word. |
| `annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `annotations.language_code` | `string` | 否 | Optional. Represents the [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) language code of the detected language for this word or segment (e.g. "en", "es"). Populated automatically in `verbatim` transcription mode. |


**Example**

**Text**

```json
{
  "type": "text",
  "text": "Hello, how are you?"
}
```


### VideoContent  

A video content block.


**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`video` |
| `data` | `string` | 否 | The video content. |
| `uri` | `string` | 否 | The URI of the video. |
| `resolution` | `MediaResolution` | 否 | The resolution of the media. 可选值： `low`: Low resolution. `medium`: Medium resolution. `high`: High resolution. `ultra_high`: Ultra high resolution. |
| `processing` | `MediaProcessing` or `string enum` | 否 | How the model processes this video for understanding. **Possible Types:** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | Optional. Segment start time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative. |
| `processing.end_offset` | `string` | 否 | Optional. Segment end time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be non-negative and greater than `start_offset` if `start_offset` is set. |
| `processing.fps` | `number` | 否 | Optional. Video frame-rate sampling density. |
| `processing.content_layers` | `string enum array` | 否 | Optional. Content layers to extract from the video. 可选值： `frames`: Frames of the video. `audio`: Audio of the video. `transcript`: Transcript of the audio track. |
| `name` | `string` | 否 | A user-defined name for this content block. Can be referenced by the model in the final response. |
| `mime_type` | `string enum` | 否 | The mime type of the video. 可选值： `video/mp4`: MP4 video format `video/mpeg`: MPEG video format `video/mpg`: MPG video format `video/mov`: MOV video format `video/avi`: AVI video format `video/x-flv`: FLV video format `video/webm`: WebM video format `video/wmv`: WMV video format `video/3gpp`: 3GPP video format |


**Example**

**Video**

```json
{
  "type": "video",
  "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
}
```
