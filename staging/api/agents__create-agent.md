---
title: 创建智能体
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/agents`

Creates a new Agent (Typed version for SDK).


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parent` | `string` | 是 | The parent resource where this agent will be created. Format: `projects/{project}/locations/{location}` |


## Request Body  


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


**Example request** 


:::tabs

@tab Create Agent

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/agents \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "research-assistant-abc123",
    "base_agent": "antigravity-preview-09-2026",
    "description": "A helpful research assistant.",
    "system_instruction": "You are a helpful research assistant.",
    "base_environment": "remote",
    "tools": [{"type": "google_search"}]
  }'
```

@tab Python

```python
import uuid
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
agent = client.agents.create(
    id=f"research-assistant-{uuid.uuid4().hex[:8]}",
    base_agent="antigravity-preview-09-2026",
    description="A helpful research assistant.",
    system_instruction="You are a helpful research assistant.",
    base_environment="remote",
    tools=[{"type": "google_search"}],
)
print(agent.id)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const agentId = `research-assistant-${crypto.randomUUID().slice(0, 8)}`;
const agent = await ai.agents.create({
  id: agentId,
  base_agent: 'antigravity-preview-09-2026',
  description: 'A helpful research assistant.',
  system_instruction: 'You are a helpful research assistant.',
  base_environment: 'remote',
  tools: [{type: 'google_search'}],
});
if (!agent.id) {
  throw new Error('Agent creation failed: ID is undefined');
}
console.log(agent.id);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.BaseEnvironment;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.operations.CreateAgentResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
String agentId = "research-assistant-" + UUID.randomUUID().toString().substring(0, 8);
Agent agent =
    Agent.builder()
        .id(agentId)
        .baseAgent("antigravity-preview-09-2026")
        .description("A helpful research assistant.")
        .systemInstruction("You are a helpful research assistant.")
        .baseEnvironment(BaseEnvironment.of("remote"))
        .tools(List.of(new GoogleSearch()))
        .build();
CreateAgentResponse response = client.agents.create(agent);
System.out.println(response.agent().flatMap(Agent::id).orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "time"
    "google.golang.org/genai"
    gaos_agents "google.golang.org/genai/interactions/models/agents"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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

    agentID := fmt.Sprintf("research-assistant-%d", time.Now().UnixNano())
    req := operations.CreateAgentRequest{
        Body: gaos_agents.Agent{
            ID:                genai.Ptr(agentID),
            BaseAgent:         genai.Ptr("antigravity-preview-09-2026"),
            Description:       genai.Ptr("A helpful research assistant."),
            SystemInstruction: genai.Ptr("You are a helpful research assistant."),
            BaseEnvironment:   genai.Ptr(gaos_agents.NewBaseEnvironment("remote")),
            Tools: []gaos_agents.AgentTool{
                gaos_agents.NewAgentTool(gaos_interactions.GoogleSearch{}),
            },
        },
    }

    res, err := client.Agents.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Agent != nil && res.Agent.ID != nil {
        fmt.Println(*res.Agent.ID)
    }
}
```

:::

@tab Agent with Sources

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/agents \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "data-analyst-abc123",
    "base_agent": "antigravity-preview-09-2026",
    "system_instruction": "You are a data analyst. Always include visualizations and export results as PDF.",
    "base_environment": {
      "type": "remote",
      "sources": [
        {
          "type": "inline",
          "target": ".agents/AGENTS.md",
          "content": "Always use matplotlib for charts. Include a summary table in every report."
        },
        {
          "type": "repository",
          "source": "https://github.com/my-org/analysis-templates",
          "target": "/workspace/templates"
        }
      ]
    }
  }'
```

@tab Python

```python
import uuid
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
agent = client.agents.create(
    id=f"data-analyst-{uuid.uuid4().hex[:8]}",
    base_agent="antigravity-preview-09-2026",
    system_instruction=(
        "You are a data analyst. Always include visualizations and export"
        " results as PDF."
    ),
    base_environment={
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/AGENTS.md",
                "content": (
                    "Always use matplotlib for charts. Include a summary"
                    " table in every report."
                ),
            },
            {
                "type": "repository",
                "source": "https://github.com/my-org/analysis-templates",
                "target": "/workspace/templates",
            },
        ],
    },
)
print(f"Created agent: {agent.id}")
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const agentId = `data-analyst-${crypto.randomUUID().slice(0, 8)}`;
const agent = await ai.agents.create({
  id: agentId,
  base_agent: 'antigravity-preview-09-2026',
  system_instruction:
    'You are a data analyst. Always include visualizations and export results as PDF.',
  base_environment: {
    type: 'remote',
    sources: [
      {
        type: 'inline',
        target: '.agents/AGENTS.md',
        content:
          'Always use matplotlib for charts. Include a summary table in every report.',
      },
      {
        type: 'repository',
        source: 'https://github.com/my-org/analysis-templates',
        target: '/workspace/templates',
      },
    ],
  },
});
console.log(`Created agent: ${agent.id}`);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.BaseEnvironment;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.gaos.models.operations.CreateAgentResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
String agentId = "data-analyst-" + UUID.randomUUID().toString().substring(0, 8);
com.google.genai.gaos.models.interactions.Environment env =
    com.google.genai.gaos.models.interactions.Environment.builder()
        .sources(
            List.of(
                Source.builder()
                    .type(SourceType.INLINE)
                    .target(".agents/AGENTS.md")
                    .content(
                        "Always use matplotlib for charts. Include a summary table in every"
                            + " report.")
                    .build(),
                Source.builder()
                    .type(SourceType.REPOSITORY)
                    .source("https://github.com/my-org/analysis-templates")
                    .target("/workspace/templates")
                    .build()))
        .build();
Agent agent =
    Agent.builder()
        .id(agentId)
        .baseAgent("antigravity-preview-09-2026")
        .systemInstruction(
            "You are a data analyst. Always include visualizations and export results as PDF.")
        .baseEnvironment(BaseEnvironment.of(env))
        .build();
CreateAgentResponse response = client.agents.create(agent);
System.out.println("Created agent: " + response.agent().flatMap(Agent::id).orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "time"
    "google.golang.org/genai"
    gaos_agents "google.golang.org/genai/interactions/models/agents"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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

    agentID := fmt.Sprintf("data-analyst-%d", time.Now().UnixNano())
    env := gaos_interactions.Environment{
        Sources: []gaos_interactions.Source{
            {
                Type:    genai.Ptr(gaos_interactions.SourceTypeInline),
                Target:  genai.Ptr(".agents/AGENTS.md"),
                Content: genai.Ptr("Always use matplotlib for charts. Include a summary table in every report."),
            },
            {
                Type:   genai.Ptr(gaos_interactions.SourceTypeRepository),
                Source: genai.Ptr("https://github.com/my-org/analysis-templates"),
                Target: genai.Ptr("/workspace/templates"),
            },
        },
    }

    req := operations.CreateAgentRequest{
        Body: gaos_agents.Agent{
            ID:                genai.Ptr(agentID),
            BaseAgent:         genai.Ptr("antigravity-preview-09-2026"),
            SystemInstruction: genai.Ptr("You are a data analyst. Always include visualizations and export results as PDF."),
            BaseEnvironment:   genai.Ptr(gaos_agents.NewBaseEnvironment(env)),
        },
    }

    res, err := client.Agents.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Agent != nil && res.Agent.ID != nil {
        fmt.Printf("Created agent: %s\n", *res.Agent.ID)
    }
}
```

:::

@tab Agent Forked from Environment

:::tabs

@tab REST

```sh
# Step 1: Set up the environment interactively
RESPONSE=$(curl -s -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Write a basic Hello World template to /workspace/template.py.",
    "environment": "remote"
  }')
ENV_ID=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin)['environment_id'])")

# Step 2: Fork that environment into a named agent
curl -X POST https://generativelanguage.googleapis.com/v1beta/agents \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"id\": \"my-data-analyst\",
    \"base_agent\": \"antigravity-preview-09-2026\",
    \"system_instruction\": \"You are a data analyst. Use the template at /workspace/template.py for all reports.\",
    \"base_environment\": \"$ENV_ID\"
  }"
```

@tab Python

```python
import uuid
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# Step 1: Set up the environment interactively.
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Write a basic Hello World template to /workspace/template.py.",
    environment="remote",
)

# Step 2: Fork that environment into a named agent.
agent_id = f"my-data-analyst-{uuid.uuid4().hex[:8]}"
agent = client.agents.create(
    id=agent_id,
    base_agent="antigravity-preview-09-2026",
    system_instruction=(
        "You are a data analyst. Use the template at /workspace/template.py"
        " for all reports."
    ),
    base_environment=interaction.environment_id,
)
print(f"Forked agent: {agent.id}")
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});

// Step 1: Set up the environment interactively.
const interaction = await ai.interactions.create({
  agent: 'antigravity-preview-09-2026',
  input: 'Write a basic Hello World template to /workspace/template.py.',
  environment: 'remote',
});

// Step 2: Fork that environment into a named agent.
const agentId = `my-data-analyst-${crypto.randomUUID().slice(0, 8)}`;
const agent = await ai.agents.create({
  id: agentId,
  base_agent: 'antigravity-preview-09-2026',
  system_instruction:
    'You are a data analyst. Use the template at /workspace/template.py for all reports.',
  base_environment: interaction.environment_id,
});
console.log(`Forked agent: ${agent.id}`);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.BaseEnvironment;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.operations.CreateAgentResponse;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

// Step 1: Set up the environment interactively.
CreateAgentInteraction params =
    CreateAgentInteraction.builder()
        .agent(AgentOption.of("antigravity-preview-09-2026"))
        .input(
            InteractionsInput.of(
                "Write a basic Hello World template to /workspace/template.py."))
        .environment(CreateAgentInteractionEnvironment.of("remote"))
        .build();
CreateInteractionResponse interactionResponse =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    interactionResponse
        .interaction()
        .orElseThrow(() -> new RuntimeException("No interaction returned"));

// Step 2: Fork that environment into a named agent.
String agentId = "my-data-analyst-" + UUID.randomUUID().toString().substring(0, 8);
Agent agent =
    Agent.builder()
        .id(agentId)
        .baseAgent("antigravity-preview-09-2026")
        .systemInstruction(
            "You are a data analyst. Use the template at /workspace/template.py for all"
                + " reports.")
        .baseEnvironment(BaseEnvironment.of(interaction.environmentId().orElse("")))
        .build();
CreateAgentResponse agentResponse = client.agents.create(agent);
System.out.println("Forked agent: " + agentResponse.agent().flatMap(Agent::id).orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "time"
    "google.golang.org/genai"
    gaos_agents "google.golang.org/genai/interactions/models/agents"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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

    // Step 1: Set up the environment interactively.
    interactionReq := operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(gaos_interactions.CreateAgentInteraction{
            Agent:       gaos_interactions.AgentOption("antigravity-preview-09-2026"),
            Input:       genai.Ptr(gaos_interactions.NewInteractionsInput("Write a basic Hello World template to /workspace/template.py.")),
            Environment: genai.Ptr(gaos_interactions.NewCreateAgentInteractionEnvironment("remote")),
        }),
    }
    interactionRes, err := client.Interactions.Create(ctx, interactionReq)
    if err != nil {
        log.Fatal(err)
    }
    envID := ""
    if interactionRes.Interaction != nil && interactionRes.Interaction.EnvironmentID != nil {
        envID = *interactionRes.Interaction.EnvironmentID
    }

    // Step 2: Fork that environment into a named agent.
    agentID := fmt.Sprintf("my-data-analyst-%d", time.Now().UnixNano())
    req := operations.CreateAgentRequest{
        Body: gaos_agents.Agent{
            ID:                genai.Ptr(agentID),
            BaseAgent:         genai.Ptr("antigravity-preview-09-2026"),
            SystemInstruction: genai.Ptr("You are a data analyst. Use the template at /workspace/template.py for all reports."),
            BaseEnvironment:   genai.Ptr(gaos_agents.NewBaseEnvironment(envID)),
        },
    }
    res, err := client.Agents.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }
    if res.Agent != nil && res.Agent.ID != nil {
        fmt.Printf("Forked agent: %s\n", *res.Agent.ID)
    }
}
```

:::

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


:::tabs

@tab Create Agent

```json
{
  "description": "A helpful research assistant.",
  "base_agent": "antigravity-preview-09-2026",
  "base_environment": "remote",
  "id": "research-assistant-abc123",
  "system_instruction": "You are a helpful research assistant.",
  "tools": [
    {
      "type": "google_search"
    }
  ]
}
```

@tab Agent with Sources

```json
{
  "base_agent": "antigravity-preview-09-2026",
  "base_environment": {
    "type": "remote",
    "sources": [
      {
        "type": "inline",
        "content": "Always use matplotlib for charts. Include a summary table in every report.",
        "target": ".agents/AGENTS.md"
      },
      {
        "type": "repository",
        "source": "https://github.com/my-org/analysis-templates",
        "target": "/workspace/templates"
      }
    ]
  },
  "id": "data-analyst-abc123",
  "system_instruction": "You are a data analyst. Always include visualizations and export results as PDF."
}
```

@tab Agent Forked from Environment

```json
{
  "base_agent": "antigravity-preview-09-2026",
  "base_environment": "env_abc123",
  "id": "my-data-analyst-abc123",
  "system_instruction": "You are a data analyst. Use the template at /workspace/template.py for all reports."
}
```

:::
