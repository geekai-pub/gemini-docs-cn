---
title: 获取智能体
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/agents/{agentsId}`

Gets a specific Agent.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `agentsId` | `string` | 是 | The name of the agent to retrieve. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET https://generativelanguage.googleapis.com/v1beta/agents/ag_abc123 \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
import uuid
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


agent = client.agents.get(agent_id)
print(agent.id)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


const agent = await ai.agents.get(agentId);
if (!agent.id) {
  throw new Error('Agent retrieval failed: ID is undefined');
}
console.log(agent.id);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.operations.GetAgentResponse;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


GetAgentResponse response = client.agents.get(agentId);
Agent agent = response.agent().orElseThrow(() -> new RuntimeException("No agent returned"));
System.out.println(agent.id().orElse(""));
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


    res, err := client.Agents.Get(ctx, operations.GetAgentRequest{ID: agentID})
    if err != nil {
        log.Fatal(err)
    }

    if res.Agent != nil && res.Agent.ID != nil {
        fmt.Println(*res.Agent.ID)
    }
}
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 否 | The unique identifier for the agent. |
| `base_agent` | `string` | 否 | The base agent to extend. |
| `system_instruction` | `string` | 否 | System instruction for the agent. |
| `description` | `string` | 否 | Agent description for developers to quickly read and understand. |
| `agent_config` | `AntigravityAgentConfig` | 否 | Configuration parameters for the agent. |
| `agent_config.type` | `object` | 是 | 值：`antigravity` |
| `agent_config.model` | `string` | 否 | The model to use for agent reasoning. |
| `agent_config.max_total_tokens` | `string` | 否 | Max total tokens for the agent run. |
| `base_environment` | `EnvironmentConfig` or `string` | 否 | The environment configuration for the agent. **Possible Types:** |
| `base_environment.type` | `object` | 是 | 值：`remote` |
| `base_environment.sources` | `Source array` | 否 | — |
| `base_environment.sources.type` | `string enum` | 否 | 可选值： `gcs`: A Cloud Storage bucket. `inline`: Inline content. `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `base_environment.sources.source` | `string` | 否 | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `base_environment.sources.target` | `string` | 否 | Where the source should appear in the environment. |
| `base_environment.sources.content` | `string` | 否 | The inline content if `type` is `INLINE`. |
| `base_environment.sources.encoding` | `string` | 否 | Optional encoding for inline content (e.g. `base64`). |
| `base_environment.network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | Network configuration for the environment. **Possible Types:** |
| `base_environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. **Possible Types:** |
| `base_environment.network.allowlist.domain` | `string` | 是 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `base_environment.network.allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `base_environment.network.allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |
| `base_environment.environment_id` | `string` | 否 | Optional. The environment ID for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment. |
| `base_environment.env` | `object` or `string` | 否 | Environment variables to set in the sandbox environment. **Possible Types:** |
| `base_environment.mode` | `string enum` | 否 | The compute lifecycle mode for this environment. 可选值： `on_demand`: The compute lifecycle mode for this environment. `self_hosted`: The compute lifecycle mode for this environment. |
| `base_environment.custom_config` | `object` | 否 | Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`. |
| `tools` | `AgentTool array` | 否 | The tools available to the agent. **Possible Types:** |
| `tools.type` | `object` | 是 | 值：`code_execution`；值：`function`；值：`google_search`；值：`mcp_server`；值：`url_context` |
| `tools.name` | `string` | 否 | The name of the function.；The name of the MCPServer. |
| `tools.description` | `string` | 否 | A description of the function. |
| `tools.parameters` | `object` | 否 | The JSON Schema for the function's parameters. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced. |
| `tools.defer_loading` | `boolean` | 否 | If true, the function's loading is deferred.；If true, loading of tools on this MCP server is deferred. |
| `tools.short_description` | `string` | 否 | A brief description of the function, shown to the model as a short summary of functions with `defer_loading` set to true. |
| `tools.search_types` | `string enum array` | 否 | The types of search grounding to enable. 可选值： `web_search`: Setting this field enables web search. Only text results are returned. `image_search`: Setting this field enables image search. Image bytes are returned. |
| `tools.url` | `string` | 否 | The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp" |
| `tools.headers` | `object` | 否 | Optional: Fields for authentication headers, timeouts, etc., if needed. |
| `tools.allowed_tools` | `AllowedTools array` | 否 | The allowed tools. |
| `tools.allowed_tools.mode` | `string enum` | 否 | The mode of the tool choice. 可选值： `auto`: Auto tool choice. `any`: Any tool choice. `none`: No tool choice. `validated`: Validated tool choice. |
| `tools.allowed_tools.tools` | `string array` | 否 | The names of the allowed tools. |
| `tools.credential` | `string` | 否 | Optional reference to a server-managed Credential resource by ID. |


**Example response** 

```json
{
  "created": "2025-11-26T12:25:15Z",
  "display_name": "My Research Agent",
  "id": "ag_abc123",
  "object": "agent",
  "system_instruction": "You are a helpful research assistant.",
  "tools": [
    {
      "type": "google_search"
    }
  ],
  "updated": "2025-11-26T12:25:15Z"
}
```
