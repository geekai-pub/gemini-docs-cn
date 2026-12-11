---
title: 创建触发器
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/triggers`

Creates a new trigger that will invoke the specified agent on the given
cron schedule.


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `schedule` | `string` | 是 | The cron schedule on which the trigger should run. Standard cron format. |
| `time_zone` | `string` | 是 | Time zone in which the schedule should be interpreted. |
| `interaction` | `CreateAgentInteractionParams` | 是 | The interaction request template to be executed. |
| `interaction.agent` | `AgentOption` | 是 | The name of the `Agent` used for generating the interaction. 可选值： `deep-research-preview-04-2026`: Gemini Deep Research Agent `deep-research-max-preview-04-2026`: Gemini Deep Research Max Agent `antigravity-preview-05-2026`: Use the Antigravity managed agent to perform multi-step tasks that require reasoning, file operations, and tool use. `antigravity-preview-09-2026`: Use the Antigravity managed agent to perform multi-step tasks that require reasoning, file operations, and tool use. |
| `interaction.input` | `Content` or `Content array` or `Step array` or `string` | 是 | The input for the interaction. |
| `interaction.agent_config` | `AntigravityAgentConfig` or `DeepResearchAgentConfig` or `DynamicAgentConfig` | 否 | Configuration parameters for the agent interaction. **Possible Types:** |
| `interaction.agent_config.type` | `object` | 是 | 值：`antigravity`；值：`deep-research`；值：`dynamic` |
| `interaction.agent_config.model` | `string` | 否 | The model to use for agent reasoning. |
| `interaction.agent_config.max_total_tokens` | `string` | 否 | Max total tokens for the agent run. |
| `interaction.agent_config.thinking_summaries` | `ThinkingSummaries` | 否 | Whether to include thought summaries in the response. 可选值： `auto`: Auto thinking summaries. `none`: No thinking summaries. |
| `interaction.agent_config.visualization` | `string enum` | 否 | Whether to include visualizations in the response. 可选值： `off`: Do not include visualizations. `auto`: Automatically include visualizations. |
| `interaction.agent_config.collaborative_planning` | `boolean` | 否 | Enables human-in-the-loop planning for the Deep Research agent. If set to true, the Deep Research agent will provide a research plan in its response. The agent will then proceed only if the user confirms the plan in the next turn. |
| `interaction.id` | `string` | 否 | Required. Output only. A unique identifier for the interaction completion. |
| `interaction.status` | `string enum` | 否 | Required. Output only. The status of the interaction. 可选值： `in_progress`: The interaction is in progress. `requires_action`: The interaction requires action/input from the user. `completed`: The interaction is completed. `failed`: The interaction failed. `cancelled`: The interaction was cancelled. `incomplete`: The interaction is completed, but contains incomplete results (e.g. hitting max_tokens). `requires_continuation`: The interaction requires at least one more request for it to be completed. The next request should set the continuation_token to the one returned by this request. |
| `interaction.created` | `string` | 否 | Required. Output only. The time at which the response was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `interaction.updated` | `string` | 否 | Required. Output only. The time at which the response was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `interaction.system_instruction` | `string` | 否 | System instruction for the interaction. |
| `interaction.tools` | `Tool array` | 否 | A list of tool declarations the model may call during interaction. **Possible Types:** |
| `interaction.tools.type` | `object` | 是 | 值：`code_execution`；值：`computer_use`；值：`file_search`；值：`function`；值：`google_maps`；值：`google_search`；值：`mcp_server`；值：`tool_search`；值：`url_context` |
| `interaction.tools.environment` | `string enum` | 否 | The environment being operated. 可选值： `browser`: Operates in a web browser. `mobile`: Operates in a mobile environment. `desktop`: Operates in a desktop environment. |
| `interaction.tools.excluded_predefined_functions` | `string array` | 否 | The list of predefined functions that are excluded from the model call. |
| `interaction.tools.enable_prompt_injection_detection` | `boolean` | 否 | Whether enable the prompt injection detection check on computer-use request. |
| `interaction.tools.disabled_safety_policies` | `string enum array` | 否 | Optional. Disabled safety policies for computer use. 可选值： `financial_transactions`: Safety policy for financial transactions. `sensitive_data_modification`: Safety policy for sensitive data modification. `communication_tool`: Safety policy for communication tools (e.g. Gmail, Chat, Meet). `account_creation`: Safety policy for account creation. `data_modification`: Safety policy for data modification. `user_consent_management`: Safety policy for user consent management. `legal_terms_and_agreements`: Safety policy for legal terms and agreements. |
| `interaction.tools.file_search_store_names` | `string array` | 否 | The file search store names to search. |
| `interaction.tools.top_k` | `integer` | 否 | The number of semantic retrieval chunks to retrieve. |
| `interaction.tools.metadata_filter` | `string` | 否 | Metadata filter to apply to the semantic retrieval documents and chunks. |
| `interaction.tools.name` | `string` | 否 | The name of the function.；The name of the MCPServer.；The name of the function. To be set only for client-side execution. |
| `interaction.tools.description` | `string` | 否 | A description of the function.；A description of the function. To be set only for client-side execution. |
| `interaction.tools.parameters` | `object` | 否 | The JSON Schema for the function's parameters. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced.；The JSON Schema for the function's parameters. To be set only for client-side execution. |
| `interaction.tools.defer_loading` | `boolean` | 否 | If true, the function's loading is deferred.；If true, loading of tools on this MCP server is deferred. |
| `interaction.tools.short_description` | `string` | 否 | A brief description of the function, shown to the model as a short summary of functions with `defer_loading` set to true. |
| `interaction.tools.enable_widget` | `boolean` | 否 | Whether to return a widget context token in the tool call result of the response. |
| `interaction.tools.latitude` | `number` | 否 | The latitude of the user's location. |
| `interaction.tools.longitude` | `number` | 否 | The longitude of the user's location. |
| `interaction.tools.search_types` | `string enum array` | 否 | The types of search grounding to enable. 可选值： `web_search`: Setting this field enables web search. Only text results are returned. `image_search`: Setting this field enables image search. Image bytes are returned. |
| `interaction.tools.url` | `string` | 否 | The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp" |
| `interaction.tools.headers` | `object` | 否 | Optional: Fields for authentication headers, timeouts, etc., if needed. |
| `interaction.tools.allowed_tools` | `AllowedTools array` | 否 | The allowed tools. |
| `interaction.tools.allowed_tools.mode` | `string enum` | 否 | The mode of the tool choice. 可选值： `auto`: Auto tool choice. `any`: Any tool choice. `none`: No tool choice. `validated`: Validated tool choice. |
| `interaction.tools.allowed_tools.tools` | `string array` | 否 | The names of the allowed tools. |
| `interaction.tools.credential` | `string` | 否 | Optional reference to a server-managed Credential resource by ID. |
| `interaction.tools.execution` | `string enum` | 否 | The execution mode of the tool search. 可选值： `server`: Server-side execution mode. Default. `client`: Client-side execution mode. |
| `interaction.response_format` | `ResponseFormat` or `ResponseFormat array` | 否 | Enforces that the generated response is a JSON object that complies with the JSON schema specified in this field. **Possible Types:** |
| `interaction.response_format.type` | `object` | 是 | 值：`audio`；值：`image`；值：`text`；值：`video` |
| `interaction.response_format.mime_type` | `string enum` | 否 | The MIME type of the audio output. 可选值： `audio/mp3`: MP3 audio format. `audio/ogg_opus`: OGG Opus audio format. `audio/l16`: Raw PCM (L16) audio format. `audio/wav`: WAV audio format. `audio/alaw`: A-law audio format. `audio/mulaw`: Mu-law audio format.；The MIME type of the image output. 可选值： `image/jpeg`: JPEG image format. `image/png`: PNG image format.；The MIME type of the text output. 可选值： `application/json`: JSON output format. `text/plain`: Plain text output format. |
| `interaction.response_format.delivery` | `string enum` | 否 | The delivery mode for the audio output. 可选值： `inline`: Audio data is returned inline in the response. `uri`: Audio data is returned as a URI.；The delivery mode for the image output. 可选值： `inline`: Image data is returned inline in the response. `uri`: Image data is returned as a URI.；The delivery mode for the video output. 可选值： `inline`: Video data is returned inline in the response. `uri`: Video data is returned as a URI. |
| `interaction.response_format.sample_rate` | `integer` | 否 | Sample rate in Hz. |
| `interaction.response_format.bit_rate` | `integer` | 否 | Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |
| `interaction.response_format.aspect_ratio` | `string enum` | 否 | The aspect ratio for the image output. 可选值： `1:1`: 1:1 aspect ratio. `2:3`: 2:3 aspect ratio. `3:2`: 3:2 aspect ratio. `3:4`: 3:4 aspect ratio. `4:3`: 4:3 aspect ratio. `4:5`: 4:5 aspect ratio. `5:4`: 5:4 aspect ratio. `9:16`: 9:16 aspect ratio. `16:9`: 16:9 aspect ratio. `21:9`: 21:9 aspect ratio. `1:8`: 1:8 aspect ratio. `8:1`: 8:1 aspect ratio. `1:4`: 1:4 aspect ratio. `4:1`: 4:1 aspect ratio.；The aspect ratio for the video output. 可选值： `16:9`: 16:9 aspect ratio. `9:16`: 9:16 aspect ratio. |
| `interaction.response_format.image_size` | `string enum` | 否 | The size of the image output. 可选值： `512`: 512px image size. `1K`: 1K image size. `2K`: 2K image size. `4K`: 4K image size. `8K`: 8K image size. |
| `interaction.response_format.background` | `string enum` | 否 | Background transparency mode for the image output. 可选值： `auto`: The model automatically decides whether the background is transparent or opaque based on the prompt. Supported when the output MIME type is `image/png`, `image/jpeg`, or unset (when unset, transparent images are returned as `image/png` and opaque images as `image/jpeg`). `transparent`: Generates an image with a transparent background. Supported when the output MIME type is `image/png` or unset (unset returns `image/png`); fails with `INVALID_ARGUMENT` when the output MIME type is `image/jpeg`. `opaque`: Generates an image with an opaque background. |
| `interaction.response_format.schema` | `object` | 否 | The JSON schema that the output should conform to. Only applicable when mime_type is application/json. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced; validate these in your application. `minItems` and `maxItems` are enforced. Schemas that are too complex to enforce (for example, large `maxItems` on nested arrays) return a 400 INVALID_ARGUMENT error. |
| `interaction.response_format.duration` | `string` | 否 | The duration for the video output. |
| `interaction.response_format.resolution` | `string enum` | 否 | The video output resolution. Defaults to 720p. 可选值： `360p`: 360p resolution. `720p`: 720p resolution. `1080p`: 1080p resolution. `4k`: 4K resolution. |
| `interaction.previous_interaction_id` | `string` | 否 | The ID of the previous interaction, if any. |
| `interaction.environment` | `EnvironmentConfig` or `string` | 否 | The environment configuration for the interaction. Can be an object specifying remote environment sources or a string referencing an existing environment ID. **Possible Types:** |
| `interaction.environment.type` | `object` | 是 | 值：`remote` |
| `interaction.environment.sources` | `Source array` | 否 | — |
| `interaction.environment.sources.type` | `string enum` | 否 | 可选值： `gcs`: A Cloud Storage bucket. `inline`: Inline content. `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `interaction.environment.sources.source` | `string` | 否 | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `interaction.environment.sources.target` | `string` | 否 | Where the source should appear in the environment. |
| `interaction.environment.sources.content` | `string` | 否 | The inline content if `type` is `INLINE`. |
| `interaction.environment.sources.encoding` | `string` | 否 | Optional encoding for inline content (e.g. `base64`). |
| `interaction.environment.network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | Network configuration for the environment. **Possible Types:** |
| `interaction.environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. **Possible Types:** |
| `interaction.environment.network.allowlist.domain` | `string` | 是 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `interaction.environment.network.allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `interaction.environment.network.allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |
| `interaction.environment.environment_id` | `string` | 否 | Optional. The environment ID for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment. |
| `interaction.environment.env` | `object` or `string` | 否 | Environment variables to set in the sandbox environment. **Possible Types:** |
| `interaction.environment.mode` | `string enum` | 否 | The compute lifecycle mode for this environment. 可选值： `on_demand`: The compute lifecycle mode for this environment. `self_hosted`: The compute lifecycle mode for this environment. |
| `interaction.environment.custom_config` | `object` | 否 | Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`. |
| `interaction.environment_id` | `string` | 否 | Output only. The environment ID for the interaction. Only populated if environment config is set in the request. |
| `interaction.service_tier` | `ServiceTier` | 否 | The service tier for the interaction. 可选值： `flex`: Flex service tier. `standard`: Standard service tier. `priority`: Priority service tier. |
| `interaction.webhook_config` | `WebhookConfig` | 否 | Optional. Webhook configuration for receiving notifications when the interaction completes. |
| `interaction.webhook_config.uris` | `string array` | 否 | Optional. If set, these webhook URIs will be used for webhook events instead of the registered webhooks. |
| `interaction.webhook_config.user_metadata` | `object` | 否 | Optional. The user metadata that will be returned on each event emission to the webhooks. |
| `interaction.safety_settings` | `SafetySetting array` | 否 | Safety settings for the interaction. |
| `interaction.safety_settings.type` | `HarmCategory` | 是 | The type of harm category to be blocked. 可选值： `hate_speech`: Content that promotes violence or incites hatred against individuals or groups based on certain attributes. `dangerous_content`: Content that promotes, facilitates, or enables dangerous activities. `harassment`: Abusive, threatening, or content intended to bully, torment, or ridicule. `sexually_explicit`: Content that contains sexually explicit material. `jailbreak`: Prompts designed to bypass safety filters. |
| `interaction.safety_settings.threshold` | `string enum` | 是 | The threshold for blocking content. If the harm probability exceeds this threshold, the content will be blocked. 可选值： `block_low_and_above`: Block content with a low harm probability or higher. `block_medium_and_above`: Block content with a medium harm probability or higher. `block_only_high`: Block content with a high harm probability. `off`: Turn off the safety filter entirely. |
| `interaction.safety_settings.method` | `string enum` | 否 | Optional. The method for blocking content. If not specified, the default behavior is to use the probability score. 可选值： `severity`: The harm block method uses both probability and severity scores. `probability`: The harm block method uses the probability score. |
| `interaction.labels` | `object` | 否 | The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `interaction.continuation_token` | `string` | 否 | Opaque token to resume a long decode. Output: set when status is REQUIRES_CONTINUATION and decoding can be resumed. Input: pass the latest token back unchanged when creating the next interaction to continue decoding. |
| `interaction.stream` | `boolean` | 否 | Input only. Whether the interaction will be streamed. |
| `interaction.store` | `boolean` | 否 | Input only. Whether to store the response and request for later retrieval. |
| `interaction.background` | `boolean` | 否 | Input only. Whether to run the model interaction in the background. |
| `display_name` | `string` | 否 | Optional. The display name of the trigger. |
| `environment_id` | `string` | 否 | Optional. The environment ID for the trigger execution. |
| `max_consecutive_failures` | `integer` | 否 | Optional. The maximum number of consecutive failures allowed before the trigger is automatically paused (status becomes ERROR). |
| `execution_timeout_seconds` | `integer` | 否 | Optional. The execution timeout for the triggered interaction. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/triggers \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "schedule": "0 9 * * *",
    "time_zone": "America/New_York",
    "interaction": {
      "agent": "antigravity-preview-09-2026",
      "input": "Summarize top news stories.",
      "environment": "remote"
    }
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
trigger = client.triggers.create(
    schedule="0 9 * * *",
    time_zone="America/New_York",
    interaction={
        "agent": "antigravity-preview-09-2026",
        "input": "Summarize top news stories.",
        "environment": "remote",
    },
)
print(trigger.id, trigger.interaction.agent)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const trigger = await ai.triggers.create({
  schedule: '0 9 * * *',
  time_zone: 'America/New_York',
  interaction: {
    agent: 'antigravity-preview-09-2026',
    input: 'Summarize top news stories.',
    environment: 'remote',
  },
});
console.log(trigger.id, trigger.interaction.agent);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateTriggerResponse;
import com.google.genai.gaos.models.triggers.Trigger;
import com.google.genai.gaos.models.triggers.TriggerCreateParams;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
CreateAgentInteraction interaction =
    CreateAgentInteraction.builder()
        .agent(AgentOption.of("antigravity-preview-09-2026"))
        .input(InteractionsInput.of("Summarize top news stories."))
        .environment(CreateAgentInteractionEnvironment.of("remote"))
        .build();
TriggerCreateParams params =
    TriggerCreateParams.builder()
        .schedule("0 9 * * *")
        .timeZone("America/New_York")
        .interaction(interaction)
        .build();
CreateTriggerResponse response = client.triggers.create(params);
Trigger trigger =
    response.trigger().orElseThrow(() -> new RuntimeException("No trigger returned"));
System.out.println(
    trigger.id().orElse("")
        + " "
        + trigger.interaction().flatMap(CreateAgentInteraction::agent).orElse(null));
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `schedule` | `string` | 是 | The cron schedule on which the trigger should run. Standard cron format. |
| `time_zone` | `string` | 是 | Time zone in which the schedule should be interpreted. |
| `interaction` | `CreateAgentInteractionParams` | 是 | The interaction request template to be executed. |
| `interaction.agent` | `AgentOption` | 是 | The name of the `Agent` used for generating the interaction. 可选值： `deep-research-preview-04-2026`: Gemini Deep Research Agent `deep-research-max-preview-04-2026`: Gemini Deep Research Max Agent `antigravity-preview-05-2026`: Use the Antigravity managed agent to perform multi-step tasks that require reasoning, file operations, and tool use. `antigravity-preview-09-2026`: Use the Antigravity managed agent to perform multi-step tasks that require reasoning, file operations, and tool use. |
| `interaction.input` | `Content` or `Content array` or `Step array` or `string` | 是 | The input for the interaction. |
| `interaction.agent_config` | `AntigravityAgentConfig` or `DeepResearchAgentConfig` or `DynamicAgentConfig` | 否 | Configuration parameters for the agent interaction. **Possible Types:** |
| `interaction.agent_config.type` | `object` | 是 | 值：`antigravity`；值：`deep-research`；值：`dynamic` |
| `interaction.agent_config.model` | `string` | 否 | The model to use for agent reasoning. |
| `interaction.agent_config.max_total_tokens` | `string` | 否 | Max total tokens for the agent run. |
| `interaction.agent_config.thinking_summaries` | `ThinkingSummaries` | 否 | Whether to include thought summaries in the response. 可选值： `auto`: Auto thinking summaries. `none`: No thinking summaries. |
| `interaction.agent_config.visualization` | `string enum` | 否 | Whether to include visualizations in the response. 可选值： `off`: Do not include visualizations. `auto`: Automatically include visualizations. |
| `interaction.agent_config.collaborative_planning` | `boolean` | 否 | Enables human-in-the-loop planning for the Deep Research agent. If set to true, the Deep Research agent will provide a research plan in its response. The agent will then proceed only if the user confirms the plan in the next turn. |
| `interaction.id` | `string` | 否 | Required. Output only. A unique identifier for the interaction completion. |
| `interaction.status` | `string enum` | 否 | Required. Output only. The status of the interaction. 可选值： `in_progress`: The interaction is in progress. `requires_action`: The interaction requires action/input from the user. `completed`: The interaction is completed. `failed`: The interaction failed. `cancelled`: The interaction was cancelled. `incomplete`: The interaction is completed, but contains incomplete results (e.g. hitting max_tokens). `requires_continuation`: The interaction requires at least one more request for it to be completed. The next request should set the continuation_token to the one returned by this request. |
| `interaction.created` | `string` | 否 | Required. Output only. The time at which the response was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `interaction.updated` | `string` | 否 | Required. Output only. The time at which the response was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `interaction.system_instruction` | `string` | 否 | System instruction for the interaction. |
| `interaction.tools` | `Tool array` | 否 | A list of tool declarations the model may call during interaction. **Possible Types:** |
| `interaction.tools.type` | `object` | 是 | 值：`code_execution`；值：`computer_use`；值：`file_search`；值：`function`；值：`google_maps`；值：`google_search`；值：`mcp_server`；值：`tool_search`；值：`url_context` |
| `interaction.tools.environment` | `string enum` | 否 | The environment being operated. 可选值： `browser`: Operates in a web browser. `mobile`: Operates in a mobile environment. `desktop`: Operates in a desktop environment. |
| `interaction.tools.excluded_predefined_functions` | `string array` | 否 | The list of predefined functions that are excluded from the model call. |
| `interaction.tools.enable_prompt_injection_detection` | `boolean` | 否 | Whether enable the prompt injection detection check on computer-use request. |
| `interaction.tools.disabled_safety_policies` | `string enum array` | 否 | Optional. Disabled safety policies for computer use. 可选值： `financial_transactions`: Safety policy for financial transactions. `sensitive_data_modification`: Safety policy for sensitive data modification. `communication_tool`: Safety policy for communication tools (e.g. Gmail, Chat, Meet). `account_creation`: Safety policy for account creation. `data_modification`: Safety policy for data modification. `user_consent_management`: Safety policy for user consent management. `legal_terms_and_agreements`: Safety policy for legal terms and agreements. |
| `interaction.tools.file_search_store_names` | `string array` | 否 | The file search store names to search. |
| `interaction.tools.top_k` | `integer` | 否 | The number of semantic retrieval chunks to retrieve. |
| `interaction.tools.metadata_filter` | `string` | 否 | Metadata filter to apply to the semantic retrieval documents and chunks. |
| `interaction.tools.name` | `string` | 否 | The name of the function.；The name of the MCPServer.；The name of the function. To be set only for client-side execution. |
| `interaction.tools.description` | `string` | 否 | A description of the function.；A description of the function. To be set only for client-side execution. |
| `interaction.tools.parameters` | `object` | 否 | The JSON Schema for the function's parameters. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced.；The JSON Schema for the function's parameters. To be set only for client-side execution. |
| `interaction.tools.defer_loading` | `boolean` | 否 | If true, the function's loading is deferred.；If true, loading of tools on this MCP server is deferred. |
| `interaction.tools.short_description` | `string` | 否 | A brief description of the function, shown to the model as a short summary of functions with `defer_loading` set to true. |
| `interaction.tools.enable_widget` | `boolean` | 否 | Whether to return a widget context token in the tool call result of the response. |
| `interaction.tools.latitude` | `number` | 否 | The latitude of the user's location. |
| `interaction.tools.longitude` | `number` | 否 | The longitude of the user's location. |
| `interaction.tools.search_types` | `string enum array` | 否 | The types of search grounding to enable. 可选值： `web_search`: Setting this field enables web search. Only text results are returned. `image_search`: Setting this field enables image search. Image bytes are returned. |
| `interaction.tools.url` | `string` | 否 | The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp" |
| `interaction.tools.headers` | `object` | 否 | Optional: Fields for authentication headers, timeouts, etc., if needed. |
| `interaction.tools.allowed_tools` | `AllowedTools array` | 否 | The allowed tools. |
| `interaction.tools.allowed_tools.mode` | `string enum` | 否 | The mode of the tool choice. 可选值： `auto`: Auto tool choice. `any`: Any tool choice. `none`: No tool choice. `validated`: Validated tool choice. |
| `interaction.tools.allowed_tools.tools` | `string array` | 否 | The names of the allowed tools. |
| `interaction.tools.credential` | `string` | 否 | Optional reference to a server-managed Credential resource by ID. |
| `interaction.tools.execution` | `string enum` | 否 | The execution mode of the tool search. 可选值： `server`: Server-side execution mode. Default. `client`: Client-side execution mode. |
| `interaction.response_format` | `ResponseFormat` or `ResponseFormat array` | 否 | Enforces that the generated response is a JSON object that complies with the JSON schema specified in this field. **Possible Types:** |
| `interaction.response_format.type` | `object` | 是 | 值：`audio`；值：`image`；值：`text`；值：`video` |
| `interaction.response_format.mime_type` | `string enum` | 否 | The MIME type of the audio output. 可选值： `audio/mp3`: MP3 audio format. `audio/ogg_opus`: OGG Opus audio format. `audio/l16`: Raw PCM (L16) audio format. `audio/wav`: WAV audio format. `audio/alaw`: A-law audio format. `audio/mulaw`: Mu-law audio format.；The MIME type of the image output. 可选值： `image/jpeg`: JPEG image format. `image/png`: PNG image format.；The MIME type of the text output. 可选值： `application/json`: JSON output format. `text/plain`: Plain text output format. |
| `interaction.response_format.delivery` | `string enum` | 否 | The delivery mode for the audio output. 可选值： `inline`: Audio data is returned inline in the response. `uri`: Audio data is returned as a URI.；The delivery mode for the image output. 可选值： `inline`: Image data is returned inline in the response. `uri`: Image data is returned as a URI.；The delivery mode for the video output. 可选值： `inline`: Video data is returned inline in the response. `uri`: Video data is returned as a URI. |
| `interaction.response_format.sample_rate` | `integer` | 否 | Sample rate in Hz. |
| `interaction.response_format.bit_rate` | `integer` | 否 | Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |
| `interaction.response_format.aspect_ratio` | `string enum` | 否 | The aspect ratio for the image output. 可选值： `1:1`: 1:1 aspect ratio. `2:3`: 2:3 aspect ratio. `3:2`: 3:2 aspect ratio. `3:4`: 3:4 aspect ratio. `4:3`: 4:3 aspect ratio. `4:5`: 4:5 aspect ratio. `5:4`: 5:4 aspect ratio. `9:16`: 9:16 aspect ratio. `16:9`: 16:9 aspect ratio. `21:9`: 21:9 aspect ratio. `1:8`: 1:8 aspect ratio. `8:1`: 8:1 aspect ratio. `1:4`: 1:4 aspect ratio. `4:1`: 4:1 aspect ratio.；The aspect ratio for the video output. 可选值： `16:9`: 16:9 aspect ratio. `9:16`: 9:16 aspect ratio. |
| `interaction.response_format.image_size` | `string enum` | 否 | The size of the image output. 可选值： `512`: 512px image size. `1K`: 1K image size. `2K`: 2K image size. `4K`: 4K image size. `8K`: 8K image size. |
| `interaction.response_format.background` | `string enum` | 否 | Background transparency mode for the image output. 可选值： `auto`: The model automatically decides whether the background is transparent or opaque based on the prompt. Supported when the output MIME type is `image/png`, `image/jpeg`, or unset (when unset, transparent images are returned as `image/png` and opaque images as `image/jpeg`). `transparent`: Generates an image with a transparent background. Supported when the output MIME type is `image/png` or unset (unset returns `image/png`); fails with `INVALID_ARGUMENT` when the output MIME type is `image/jpeg`. `opaque`: Generates an image with an opaque background. |
| `interaction.response_format.schema` | `object` | 否 | The JSON schema that the output should conform to. Only applicable when mime_type is application/json. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced; validate these in your application. `minItems` and `maxItems` are enforced. Schemas that are too complex to enforce (for example, large `maxItems` on nested arrays) return a 400 INVALID_ARGUMENT error. |
| `interaction.response_format.duration` | `string` | 否 | The duration for the video output. |
| `interaction.response_format.resolution` | `string enum` | 否 | The video output resolution. Defaults to 720p. 可选值： `360p`: 360p resolution. `720p`: 720p resolution. `1080p`: 1080p resolution. `4k`: 4K resolution. |
| `interaction.previous_interaction_id` | `string` | 否 | The ID of the previous interaction, if any. |
| `interaction.environment` | `EnvironmentConfig` or `string` | 否 | The environment configuration for the interaction. Can be an object specifying remote environment sources or a string referencing an existing environment ID. **Possible Types:** |
| `interaction.environment.type` | `object` | 是 | 值：`remote` |
| `interaction.environment.sources` | `Source array` | 否 | — |
| `interaction.environment.sources.type` | `string enum` | 否 | 可选值： `gcs`: A Cloud Storage bucket. `inline`: Inline content. `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `interaction.environment.sources.source` | `string` | 否 | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `interaction.environment.sources.target` | `string` | 否 | Where the source should appear in the environment. |
| `interaction.environment.sources.content` | `string` | 否 | The inline content if `type` is `INLINE`. |
| `interaction.environment.sources.encoding` | `string` | 否 | Optional encoding for inline content (e.g. `base64`). |
| `interaction.environment.network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | Network configuration for the environment. **Possible Types:** |
| `interaction.environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. **Possible Types:** |
| `interaction.environment.network.allowlist.domain` | `string` | 是 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `interaction.environment.network.allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `interaction.environment.network.allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |
| `interaction.environment.environment_id` | `string` | 否 | Optional. The environment ID for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment. |
| `interaction.environment.env` | `object` or `string` | 否 | Environment variables to set in the sandbox environment. **Possible Types:** |
| `interaction.environment.mode` | `string enum` | 否 | The compute lifecycle mode for this environment. 可选值： `on_demand`: The compute lifecycle mode for this environment. `self_hosted`: The compute lifecycle mode for this environment. |
| `interaction.environment.custom_config` | `object` | 否 | Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`. |
| `interaction.environment_id` | `string` | 否 | Output only. The environment ID for the interaction. Only populated if environment config is set in the request. |
| `interaction.service_tier` | `ServiceTier` | 否 | The service tier for the interaction. 可选值： `flex`: Flex service tier. `standard`: Standard service tier. `priority`: Priority service tier. |
| `interaction.webhook_config` | `WebhookConfig` | 否 | Optional. Webhook configuration for receiving notifications when the interaction completes. |
| `interaction.webhook_config.uris` | `string array` | 否 | Optional. If set, these webhook URIs will be used for webhook events instead of the registered webhooks. |
| `interaction.webhook_config.user_metadata` | `object` | 否 | Optional. The user metadata that will be returned on each event emission to the webhooks. |
| `interaction.safety_settings` | `SafetySetting array` | 否 | Safety settings for the interaction. |
| `interaction.safety_settings.type` | `HarmCategory` | 是 | The type of harm category to be blocked. 可选值： `hate_speech`: Content that promotes violence or incites hatred against individuals or groups based on certain attributes. `dangerous_content`: Content that promotes, facilitates, or enables dangerous activities. `harassment`: Abusive, threatening, or content intended to bully, torment, or ridicule. `sexually_explicit`: Content that contains sexually explicit material. `jailbreak`: Prompts designed to bypass safety filters. |
| `interaction.safety_settings.threshold` | `string enum` | 是 | The threshold for blocking content. If the harm probability exceeds this threshold, the content will be blocked. 可选值： `block_low_and_above`: Block content with a low harm probability or higher. `block_medium_and_above`: Block content with a medium harm probability or higher. `block_only_high`: Block content with a high harm probability. `off`: Turn off the safety filter entirely. |
| `interaction.safety_settings.method` | `string enum` | 否 | Optional. The method for blocking content. If not specified, the default behavior is to use the probability score. 可选值： `severity`: The harm block method uses both probability and severity scores. `probability`: The harm block method uses the probability score. |
| `interaction.labels` | `object` | 否 | The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `interaction.continuation_token` | `string` | 否 | Opaque token to resume a long decode. Output: set when status is REQUIRES_CONTINUATION and decoding can be resumed. Input: pass the latest token back unchanged when creating the next interaction to continue decoding. |
| `interaction.stream` | `boolean` | 否 | Input only. Whether the interaction will be streamed. |
| `interaction.store` | `boolean` | 否 | Input only. Whether to store the response and request for later retrieval. |
| `interaction.background` | `boolean` | 否 | Input only. Whether to run the model interaction in the background. |
| `id` | `string` | 是 | Output only. Identifier. The ID of the trigger. |
| `display_name` | `string` | 否 | Optional. The display name of the trigger. |
| `environment_id` | `string` | 否 | Optional. The environment ID for the trigger execution. |
| `max_consecutive_failures` | `integer` | 否 | Optional. The maximum number of consecutive failures allowed before the trigger is automatically paused (status becomes ERROR). |
| `execution_timeout_seconds` | `integer` | 否 | Optional. The execution timeout for the triggered interaction. |
| `consecutive_failure_count` | `integer` | 否 | Output only. The number of consecutive failures that have occurred since the last successful execution. |
| `create_time` | `string` | 否 | Output only. The time when the trigger was created. |
| `update_time` | `string` | 否 | Output only. The time when the trigger was last updated. |
| `last_run_time` | `string` | 否 | Output only. The time when the trigger was last run. |
| `next_run_time` | `string` | 否 | Output only. The time when the trigger is scheduled to run next. |
| `last_pause_time` | `string` | 否 | Output only. The time when the trigger was last paused. |
| `last_resume_time` | `string` | 否 | Output only. The time when the trigger was last resumed. |
| `previous_interaction_id` | `string` | 否 | Output only. The ID of the last interaction created by this trigger. |
| `status` | `string enum` | 否 | Output only. The current status of the trigger. 可选值： `active`: The trigger is active and will fire on schedule. `paused`: The trigger is paused and will not fire. `error`: The trigger has entered an error state due to consecutive failures. |
