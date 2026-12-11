---
title: 列出智能体
description: 列出项目与位置下的全部智能体（Agent），返回智能体定义及其配置字段的完整说明。
updated: 2026-12-11
---

:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/agents`

列出所有 Agent。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parent` | `string` | 是 | 要从中列出智能体的父资源，格式为 `projects/{project}/locations/{location}` |
| `page_size` | `integer` | 否 | — |
| `page_token` | `string` | 否 | — |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET https://generativelanguage.googleapis.com/v1beta/agents \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.agents.list()
for agent in response.agents or []:
  print(agent.id)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const agents = await ai.agents.list();
for (const agent of agents.agents ?? []) {
  console.log(agent.id);
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.AgentListResponse;
import com.google.genai.gaos.models.operations.ListAgentsResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
ListAgentsResponse response = client.agents.list().call();
List<Agent> agents =
    response.agentListResponse().flatMap(AgentListResponse::agents).orElse(List.of());
for (Agent agent : agents) {
  agent.id().ifPresent(System.out::println);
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

    res, err := client.Agents.List(ctx, operations.ListAgentsRequest{})
    if err != nil {
        log.Fatal(err)
    }

    if res.AgentListResponse != nil {
        for _, agent := range res.AgentListResponse.Agents {
            if agent.ID != nil {
                fmt.Println(*agent.ID)
            }
        }
    }
}
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `agents` | [`Agent`](/api-reference/agents/list-agents#Resource:Agent) `array` | 否 | 智能体列表。 |
| `next_page_token` | `string` | 否 | 用于获取下一页结果的令牌。 |


**示例响应**

```json
{
  "agents": [
    {
      "description": "A helpful research assistant.",
      "base_agent": "antigravity-preview-09-2026",
      "id": "research-assistant-abc123",
      "system_instruction": "You are a helpful research assistant.",
      "tools": [
        {
          "type": "google_search"
        }
      ]
    }
  ]
}
```


## 资源


### Agent


一个智能体定义，在创建智能体时使用。
该 message 是基于 annotation-parser 的 JSON 解析的目标对象。
新格式：

```json
{
  "id": "customer-sentinel",
  "base_agent": "",
  "system_instruction": "...",
  "base_environment": { "type": "remote", "sources": [...] },
  "tools": [ {"type": "code_execution"} ]
}
```

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 否 | 该智能体的唯一标识符。 |
| `base_agent` | `string` | 否 | 要扩展的基础智能体。 |
| `system_instruction` | `string` | 否 | 该智能体的系统指令。 |
| `description` | `string` | 否 | 智能体描述，便于开发者快速阅读和理解。 |
| `agent_config` | `AntigravityAgentConfig` | 否 | 该智能体的配置参数。 |
| `agent_config.type` | `object` | 是 | 值：`antigravity` |
| `agent_config.model` | `string` | 否 | 用于智能体推理的模型。 |
| `agent_config.max_total_tokens` | `string` | 否 | 智能体运行期间的最大总 tokens 数。 |
| `base_environment` | `EnvironmentConfig` or `string` | 否 | 该智能体使用的环境配置。**可能的类型：** |
| `base_environment.type` | `object` | 是 | 值：`remote` |
| `base_environment.sources` | `Source array` | 否 | — |
| `base_environment.sources.type` | `string enum` | 否 | 可选值： `gcs`：一个 Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：一个通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `base_environment.sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，这里是 Cloud Storage 路径；对于 GitHub，这里是 GitHub 路径。 |
| `base_environment.sources.target` | `string` | 否 | 该来源应出现在环境中的位置。 |
| `base_environment.sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `base_environment.sources.encoding` | `string` | 否 | 内联内容可选的编码方式（例如 `base64`）。 |
| `base_environment.network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | 该环境的网络配置。**可能的类型：** |
| `base_environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设置为 `"disabled"` 可阻断所有网络的出站流量。**可能的类型：** |
| `base_environment.network.allowlist.domain` | `string` | 是 | 允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 允许所有域名。 |
| `base_environment.network.allowlist.transform` | `object` | 否 | 要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头的值（例如 "Bearer your-token"）。 |
| `base_environment.network.allowlist.credential` | `string` | 否 | 可选。通过 ID 引用由服务端托管的 Credential 资源。 |
| `base_environment.environment_id` | `string` | 否 | 可选。该交互的环境 ID。若指定，请求将更新已有环境而非创建新环境；在恢复已有环境时，仅用于创建的字段（`env` 与 `sources`）无法更新。 |
| `base_environment.env` | `object` or `string` | 否 | 要在沙箱环境中设置的环境变量。**可能的类型：** |
| `base_environment.mode` | `string enum` | 否 | 该环境的计算生命周期模式。可选值： `on_demand`：该环境的计算生命周期模式。 `self_hosted`：该环境的计算生命周期模式。 |
| `base_environment.custom_config` | `object` | 否 | 可选。由客户自定义的任意 JSON 配置，会透传给自托管环境的轮询器。仅在 `mode` 为 `SELF_HOSTED` 时受支持。 |
| `tools` | `AgentTool array` | 否 | 该智能体可用的工具。**可能的类型：** |
| `tools.type` | `object` | 是 | 值：`code_execution`；值：`function`；值：`google_search`；值：`mcp_server`；值：`url_context` |
| `tools.name` | `string` | 否 | 函数的名称。；MCPServer 的名称。 |
| `tools.description` | `string` | 否 | 对该函数的描述。 |
| `tools.parameters` | `object` | 否 | 该函数参数的 JSON Schema。支持 JSON Schema 的一个子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 会被忽略且不强制执行。 |
| `tools.defer_loading` | `boolean` | 否 | 若为 true，则该函数的加载会被延迟。；若为 true，则该 MCP server 上工具的加载会被延迟。 |
| `tools.short_description` | `string` | 否 | 对该函数的简短描述，会作为 `defer_loading` 设为 true 的函数的摘要展示给模型。 |
| `tools.search_types` | `string enum array` | 否 | 要启用的搜索 grounding 类型。可选值： `web_search`：设置该字段将启用网页搜索，仅返回文本结果。 `image_search`：设置该字段将启用图片搜索，会返回图片字节。 |
| `tools.url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `tools.headers` | `object` | 否 | 可选：如需使用，用于认证请求头、超时等设置的字段。 |
| `tools.allowed_tools` | `AllowedTools array` | 否 | 允许使用的工具。 |
| `tools.allowed_tools.mode` | `string enum` | 否 | 工具选择模式。可选值： `auto`：自动选择工具。 `any`：任选工具。 `none`：不选择工具。 `validated`：经验证的工具选择。 |
| `tools.allowed_tools.tools` | `string array` | 否 | 允许使用的工具名称。 |
| `tools.credential` | `string` | 否 | 可选，通过 ID 引用由服务端托管的 Credential 资源。 |
