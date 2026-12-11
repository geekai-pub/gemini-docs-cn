---
title: 创建智能体
description: 创建智能体（Agent）资源并将其注册到项目中，包含参数、请求体与响应字段说明。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段，端点位于 `/v1beta/` 下。
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/agents`

创建一个新的 Agent（供 SDK 使用的强类型版本）。


## 请求参数  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parent` | `string` | 是 | 将在其中创建此智能体的父资源。格式：`projects/{project}/locations/{location}` |


## 请求体  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 否 | 智能体的唯一标识符。 |
| `base_agent` | `string` | 否 | 要扩展的基础智能体。 |
| `system_instruction` | `string` | 否 | 智能体的系统指令。 |
| `description` | `string` | 否 | 智能体描述，便于开发者快速阅读和理解。 |
| `agent_config` | `AntigravityAgentConfig` | 否 | 智能体的配置参数。 |
| `agent_config.type` | `object` | 是 | 值：`antigravity` |
| `agent_config.model` | `string` | 否 | 用于智能体推理的模型。 |
| `agent_config.max_total_tokens` | `string` | 否 | 智能体运行的最大总令牌数。 |
| `base_environment` | `EnvironmentConfig` or `string` | 否 | 智能体的环境配置。 **可能的类型：** |
| `base_environment.type` | `object` | 是 | 值：`remote` |
| `base_environment.sources` | `Source array` | 否 | — |
| `base_environment.sources.type` | `string enum` | 否 | 可选值： `gcs`：Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `base_environment.sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，此处为 Cloud Storage 路径；对于 GitHub，此处为 GitHub 路径。 |
| `base_environment.sources.target` | `string` | 否 | 来源应出现在环境中的位置。 |
| `base_environment.sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `base_environment.sources.encoding` | `string` | 否 | 内联内容的可选编码（例如 `base64`）。 |
| `base_environment.network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | 环境的网络配置。 **可能的类型：** |
| `base_environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设为 `"disabled"` 可阻止所有网络出站流量。 **可能的类型：** |
| `base_environment.network.allowlist.domain` | `string` | 是 | 允许接收出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 表示允许所有域名。 |
| `base_environment.network.allowlist.transform` | `object` | 否 | 注入到与该规则匹配的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头值（例如 "Bearer your-token"）。 |
| `base_environment.network.allowlist.credential` | `string` | 否 | 可选。按 ID 引用由服务端管理的 Credential 资源。 |
| `base_environment.environment_id` | `string` | 否 | 可选。交互的环境 ID。若指定，请求将更新现有环境而不是创建新环境；恢复现有环境时，仅创建时可用的字段（`env` 和 `sources`）无法更新。 |
| `base_environment.env` | `object` or `string` | 否 | 要在沙箱环境中设置的环境变量。 **可能的类型：** |
| `base_environment.mode` | `string enum` | 否 | 此环境的计算生命周期模式。 可选值： `on_demand`：此环境的计算生命周期模式。 `self_hosted`：此环境的计算生命周期模式。 |
| `base_environment.custom_config` | `object` | 否 | 可选。透传给自托管环境轮询器的、由客户定义的任意 JSON 配置。仅当 `mode` 为 `SELF_HOSTED` 时受支持。 |
| `tools` | `AgentTool array` | 否 | 智能体可用的工具。 **可能的类型：** |
| `tools.type` | `object` | 是 | 值：`code_execution`；值：`function`；值：`google_search`；值：`mcp_server`；值：`url_context` |
| `tools.name` | `string` | 否 | 函数的名称。；MCPServer 的名称。 |
| `tools.description` | `string` | 否 | 函数的说明。 |
| `tools.parameters` | `object` | 否 | 函数参数的 JSON Schema。支持 JSON Schema 的一个子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 会被忽略且不强制执行。 |
| `tools.defer_loading` | `boolean` | 否 | 若为 true，则延迟加载该函数。；若为 true，则延迟加载此 MCP 服务器上的工具。 |
| `tools.short_description` | `string` | 否 | 函数的简短说明，作为 `defer_loading` 设为 true 的函数的简短概要展示给模型。 |
| `tools.search_types` | `string enum array` | 否 | 要启用的搜索接地类型。 可选值： `web_search`：设置此字段将启用网页搜索，仅返回文本结果。 `image_search`：设置此字段将启用图片搜索，返回图片字节。 |
| `tools.url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `tools.headers` | `object` | 否 | 可选：如有需要，用于认证请求头、超时等设置的字段。 |
| `tools.allowed_tools` | `AllowedTools array` | 否 | 允许使用的工具。 |
| `tools.allowed_tools.mode` | `string enum` | 否 | 工具选择的模式。 可选值： `auto`：自动选择工具。 `any`：可选择任意工具。 `none`：不选择工具。 `validated`：经过验证的工具选择。 |
| `tools.allowed_tools.tools` | `string array` | 否 | 允许使用的工具名称。 |
| `tools.credential` | `string` | 否 | 按 ID 引用由服务端管理的 Credential 资源的可选引用。 |


**请求示例** 


:::tabs

@tab 创建智能体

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

@tab 带来源的智能体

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

@tab 从环境派生的智能体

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


## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 否 | 智能体的唯一标识符。 |
| `base_agent` | `string` | 否 | 要扩展的基础智能体。 |
| `system_instruction` | `string` | 否 | 智能体的系统指令。 |
| `description` | `string` | 否 | 智能体描述，便于开发者快速阅读和理解。 |
| `agent_config` | `AntigravityAgentConfig` | 否 | 智能体的配置参数。 |
| `agent_config.type` | `object` | 是 | 值：`antigravity` |
| `agent_config.model` | `string` | 否 | 用于智能体推理的模型。 |
| `agent_config.max_total_tokens` | `string` | 否 | 智能体运行的最大总令牌数。 |
| `base_environment` | `EnvironmentConfig` or `string` | 否 | 智能体的环境配置。 **可能的类型：** |
| `base_environment.type` | `object` | 是 | 值：`remote` |
| `base_environment.sources` | `Source array` | 否 | — |
| `base_environment.sources.type` | `string enum` | 否 | 可选值： `gcs`：Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `base_environment.sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，此处为 Cloud Storage 路径；对于 GitHub，此处为 GitHub 路径。 |
| `base_environment.sources.target` | `string` | 否 | 来源应出现在环境中的位置。 |
| `base_environment.sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `base_environment.sources.encoding` | `string` | 否 | 内联内容的可选编码（例如 `base64`）。 |
| `base_environment.network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | 环境的网络配置。 **可能的类型：** |
| `base_environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设为 `"disabled"` 可阻止所有网络出站流量。 **可能的类型：** |
| `base_environment.network.allowlist.domain` | `string` | 是 | 允许接收出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 表示允许所有域名。 |
| `base_environment.network.allowlist.transform` | `object` | 否 | 注入到与该规则匹配的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头值（例如 "Bearer your-token"）。 |
| `base_environment.network.allowlist.credential` | `string` | 否 | 可选。按 ID 引用由服务端管理的 Credential 资源。 |
| `base_environment.environment_id` | `string` | 否 | 可选。交互的环境 ID。若指定，请求将更新现有环境而不是创建新环境；恢复现有环境时，仅创建时可用的字段（`env` 和 `sources`）无法更新。 |
| `base_environment.env` | `object` or `string` | 否 | 要在沙箱环境中设置的环境变量。 **可能的类型：** |
| `base_environment.mode` | `string enum` | 否 | 此环境的计算生命周期模式。 可选值： `on_demand`：此环境的计算生命周期模式。 `self_hosted`：此环境的计算生命周期模式。 |
| `base_environment.custom_config` | `object` | 否 | 可选。透传给自托管环境轮询器的、由客户定义的任意 JSON 配置。仅当 `mode` 为 `SELF_HOSTED` 时受支持。 |
| `tools` | `AgentTool array` | 否 | 智能体可用的工具。 **可能的类型：** |
| `tools.type` | `object` | 是 | 值：`code_execution`；值：`function`；值：`google_search`；值：`mcp_server`；值：`url_context` |
| `tools.name` | `string` | 否 | 函数的名称。；MCPServer 的名称。 |
| `tools.description` | `string` | 否 | 函数的说明。 |
| `tools.parameters` | `object` | 否 | 函数参数的 JSON Schema。支持 JSON Schema 的一个子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 会被忽略且不强制执行。 |
| `tools.defer_loading` | `boolean` | 否 | 若为 true，则延迟加载该函数。；若为 true，则延迟加载此 MCP 服务器上的工具。 |
| `tools.short_description` | `string` | 否 | 函数的简短说明，作为 `defer_loading` 设为 true 的函数的简短概要展示给模型。 |
| `tools.search_types` | `string enum array` | 否 | 要启用的搜索接地类型。 可选值： `web_search`：设置此字段将启用网页搜索，仅返回文本结果。 `image_search`：设置此字段将启用图片搜索，返回图片字节。 |
| `tools.url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `tools.headers` | `object` | 否 | 可选：如有需要，用于认证请求头、超时等设置的字段。 |
| `tools.allowed_tools` | `AllowedTools array` | 否 | 允许使用的工具。 |
| `tools.allowed_tools.mode` | `string enum` | 否 | 工具选择的模式。 可选值： `auto`：自动选择工具。 `any`：可选择任意工具。 `none`：不选择工具。 `validated`：经过验证的工具选择。 |
| `tools.allowed_tools.tools` | `string array` | 否 | 允许使用的工具名称。 |
| `tools.credential` | `string` | 否 | 按 ID 引用由服务端管理的 Credential 资源的可选引用。 |


**响应示例** 


:::tabs

@tab 创建智能体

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

@tab 带来源的智能体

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

@tab 从环境派生的智能体

```json
{
  "base_agent": "antigravity-preview-09-2026",
  "base_environment": "env_abc123",
  "id": "my-data-analyst-abc123",
  "system_instruction": "You are a data analyst. Use the template at /workspace/template.py for all reports."
}
```

:::
