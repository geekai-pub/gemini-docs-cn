---
title: 智能体凭证
description: 使用由服务器管理的凭证让智能体安全访问第三方服务：支持 Bearer 令牌、OAuth2 和环境变量三种类型，并提供创建、轮换与删除等操作。
updated: 2026-12-11
---

凭证是由服务器管理的密钥，可让你的智能体访问第三方服务，而密钥永远不会进入智能体的环境。你只需存储一次凭证，之后通过 ID 引用它，出口代理会在请求时解析并注入该凭证。

密钥值是只写的。一旦存储，任何端点都不会再返回它，因此即使智能体被攻破，也无法读回它正在使用的令牌。

使用凭证的主要位置是 [`environment.network`](/docs/agent-environment) 上的网络允许列表。请先存储密钥：


:::tabs

@tab Python

```py
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

credential = client.credentials.create(
    id="github-production",
    type="bearer_token",
    token="ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
)

print(f"Credential ID: {credential.id}, Status: {credential.status}")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const credential = await client.credentials.create({
    id: "github-production",
    type: "bearer_token",
    token: "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
});

console.log(`Credential ID: ${credential.id}, Status: ${credential.status}`);
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/credentials"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Credentials.Create(ctx, operations.CreateCredentialRequest{
        Body: credentials.NewCredentialCreateParams(credentials.HTTPBearerConfig{
            ID:    "github-production",
            Token: "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Credential ID: %s, Status: %v\n", res.Credential.ID, res.Credential.GetStatus())
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/credentials" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "id": "github-production",
    "type": "bearer_token",
    "token": "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
}'
```

@tab CLI

```bash
gemini-api credentials create --body '{
  "id": "github-production",
  "type": "bearer_token",
  "token": "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
}'
```

:::


**接下来**，将该凭证附加到它所认证的域名：


:::tabs

@tab Python

```py
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Triage the open issues in my-org/my-repo.",
    environment={
        "type": "remote",
        "network": {
            "allowlist": [
                {"domain": "api.github.com", "credential": "github-production"},
                {"domain": "*"},
            ]
        },
    },
)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    agent: "antigravity-preview-09-2026",
    input: "Triage the open issues in my-org/my-repo.",
    environment: {
        type: "remote",
        network: {
            allowlist: [
                { domain: "api.github.com", credential: "github-production" },
                { domain: "*" },
            ],
        },
    },
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent: interactions.AgentOption("antigravity-preview-09-2026"),
            Input: interactions.NewInteractionsInput("Triage the open issues in my-org/my-repo."),
            Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(interactions.Environment{
                Network: genai.Ptr(interactions.NewNetwork(interactions.EnvironmentNetworkEgressAllowlist{
                    Allowlist: genai.Ptr(interactions.NewAllowlist([]interactions.AllowlistEntry{
                        {Domain: "api.github.com", Credential: genai.Ptr("github-production")},
                        {Domain: "*"},
                    })),
                })),
            })),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println(res.Interaction.GetOutputText())
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Triage the open issues in my-org/my-repo.",
    "environment": {
        "type": "remote",
        "network": {
            "allowlist": [
                { "domain": "api.github.com", "credential": "github-production" },
                { "domain": "*" }
            ]
        }
    }
}'
```

@tab CLI

```bash
gemini-api agent run "Triage the open issues in my-org/my-repo." \
  --agent antigravity-preview-09-2026 \
  --body '{
    "environment": {
      "type": "remote",
      "network": {"allowlist": [
        {"domain": "api.github.com", "credential": "github-production"},
        {"domain": "*"}
      ]}
    }
  }'
```

:::


**现在**，智能体可以向 `api.github.com` 发出已认证的请求，而 token 永远不会存在于沙箱内部。

## 凭证类型

每个凭证都有一个 `type`，它决定凭证接受哪些字段以及代理如何应用它。

| 类型 | 使用场景 | 行为 |
| :--- | :--- | :--- |
| `bearer_token` | 个人访问令牌、机器人令牌、静态 API 密钥 | 代理将令牌作为请求头注入。无刷新逻辑。 |
| `oauth2` | OAuth 应用和用户委托流程 | 代理用刷新令牌换取访问令牌，并在其过期时刷新。 |
| `environment_variable` | 从进程环境读取密钥的客户端 SDK | 智能体的环境会收到一个占位符。代理在出站请求中替换为真实密钥。 |

## 在网络允许列表中使用凭证

在允许列表规则中添加 `credential`，代理就会对该域名的每个出站请求进行认证。这是让智能体访问私有 API、私有仓库或私有存储桶的推荐方式。

你可以在同一个允许列表中混合已认证和未认证的规则：


:::tabs

@tab Python

```py
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Sync the open Jira issues into the tracking sheet in my repo.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "repository",
                "source": "https://github.com/your-org/backend",
                "target": "/backend-app",
            }
        ],
        "network": {
            "allowlist": [
                {"domain": "github.com", "credential": "github-production"},
                {"domain": "api.atlassian.com", "credential": "jira-oauth"},
                {"domain": "*.googleapis.com"},
            ]
        },
    },
)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    agent: "antigravity-preview-09-2026",
    input: "Sync the open Jira issues into the tracking sheet in my repo.",
    environment: {
        type: "remote",
        sources: [
            {
                type: "repository",
                source: "https://github.com/your-org/backend",
                target: "/backend-app",
            },
        ],
        network: {
            allowlist: [
                { domain: "github.com", credential: "github-production" },
                { domain: "api.atlassian.com", credential: "jira-oauth" },
                { domain: "*.googleapis.com" },
            ],
        },
    },
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent: interactions.AgentOption("antigravity-preview-09-2026"),
            Input: interactions.NewInteractionsInput("Sync the open Jira issues into the tracking sheet in my repo."),
            Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(interactions.Environment{
                Sources: []interactions.Source{
                    {
                        Type:   interactions.SourceTypeRepository.ToPointer(),
                        Source: genai.Ptr("https://github.com/your-org/backend"),
                        Target: genai.Ptr("/backend-app"),
                    },
                },
                Network: genai.Ptr(interactions.NewNetwork(interactions.EnvironmentNetworkEgressAllowlist{
                    Allowlist: genai.Ptr(interactions.NewAllowlist([]interactions.AllowlistEntry{
                        {Domain: "github.com", Credential: genai.Ptr("github-production")},
                        {Domain: "api.atlassian.com", Credential: genai.Ptr("jira-oauth")},
                        {Domain: "*.googleapis.com"},
                    })),
                })),
            })),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println(res.Interaction.GetOutputText())
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Sync the open Jira issues into the tracking sheet in my repo.",
    "environment": {
        "type": "remote",
        "sources": [
            {
                "type": "repository",
                "source": "https://github.com/your-org/backend",
                "target": "/backend-app"
            }
        ],
        "network": {
            "allowlist": [
                { "domain": "github.com", "credential": "github-production" },
                { "domain": "api.atlassian.com", "credential": "jira-oauth" },
                { "domain": "*.googleapis.com" }
            ]
        }
    }
}'
```

:::


**由于代理按请求解析凭证**，`oauth2` 凭证会透明地刷新其访问令牌。即使访问令牌过期，长时间运行的交互也不会中断。

### 组合使用 `credential` 与 `transform`

允许列表规则还接受内联的 [`transform`](/docs/agent-environment#private-sources) 对象，用于直接在规则上设置请求头。这两种机制都由出口代理在网络传输层应用，因此在两种情况下，请求头的值都不会存在于沙箱内部。两个字段可以出现在同一条规则上。

| 规则配置 | 行为 |
| :--- | :--- |
| 仅 `credential` | 代理解析凭证，并在对该域名的每个请求中注入其请求头。 |
| 仅 `transform` | 静态请求头注入。你写入的请求头会按原样发送。 |
| 两者 | 先应用凭证，然后在其上合并 `transform`。如果两者设置了相同的键，显式的 `transform` 请求头优先。 |
| 都不设置 | 允许该域名，但不注入任何请求头。 |

当你希望只存储一次密钥并在项目的每个环境、智能体和触发器中引用它，且希望访问令牌的刷新和轮换由系统代劳时，凭证是值得使用的方案。内联 `transform` 则适用于值只属于单次调用的情况，例如你在创建交互之前刚刚自行生成的令牌。

将两者结合使用很常见。由凭证携带认证请求头，`transform` 则在同一请求中补充上游服务期望的其他内容：

```json
{
    "domain": "api.atlassian.com",
    "credential": "jira-oauth",
    "transform": {
        "X-Atlassian-Workspace": "my-workspace-id"
    }
}
```

要将密钥从内联 `transform` 迁移到凭证中，请使用 `POST /credentials` 存储该密钥，将 `transform` 中的认证请求头替换为 `"credential": "<id>"`，并保持 `transform` 对象的其余部分不变。

## 在 MCP 服务器中使用凭证

远程 MCP 服务器也接受相同的 `credential` 字段。在 `mcp_server` 工具上设置该字段后，代理会向该服务器的每个请求注入认证请求头：


:::tabs

@tab Python

```py
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Create a new issue in my-org/my-repo",
    environment="remote",
    tools=[{
        "type": "mcp_server",
        "name": "github",
        "url": "https://api.githubcopilot.com/mcp",
        "credential": "github-production",
    }],
)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    agent: "antigravity-preview-09-2026",
    input: "Create a new issue in my-org/my-repo",
    environment: "remote",
    tools: [{
        type: "mcp_server",
        name: "github",
        url: "https://api.githubcopilot.com/mcp",
        credential: "github-production",
    }],
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent: interactions.AgentOption("antigravity-preview-09-2026"),
            Input: interactions.NewInteractionsInput("Create a new issue in my-org/my-repo"),
            Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment("remote")),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.MCPServer{
                    Name:       genai.Ptr("github"),
                    URL:        genai.Ptr("https://api.githubcopilot.com/mcp"),
                    Credential: genai.Ptr("github-production"),
                }),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println(res.Interaction.GetOutputText())
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Create a new issue in my-org/my-repo",
    "environment": "remote",
    "tools": [
        {
            "type": "mcp_server",
            "name": "github",
            "url": "https://api.githubcopilot.com/mcp",
            "credential": "github-production"
        }
    ]
}'
```

:::


`credential` 和 `headers` 遵循与允许列表相同的优先级规则。先应用凭证，再在其上合并 `headers`，因此如果两者设置了相同的键，显式请求头优先：

```json
{
    "type": "mcp_server",
    "name": "jira",
    "url": "https://jira.atlassian.com/mcp",
    "credential": "jira-oauth",
    "headers": {
        "X-Atlassian-Workspace": "my-workspace-id"
    }
}
```

要将密钥从内联 `headers` 迁移到凭证中，请使用 `POST /credentials` 存储该密钥，并将 `headers` 中的认证条目替换为 `credential`。保持其他请求头不变。

## 将凭证用作环境变量

有些客户端库从进程环境读取密钥，而不是将其作为请求头接受。Socket 模式和长轮询客户端就是常见例子。

将 `environment_variable` 凭证绑定到 `environment.env` 下的变量名：


:::tabs

@tab Python

```py
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Run the sync script and check notifications.",
    environment={
        "type": "remote",
        "env": {
            "NODE_ENV": "production",
            "SLACK_BOT_TOKEN": {"credential": "slack-bot-token"},
        },
    },
)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    agent: "antigravity-preview-09-2026",
    input: "Run the sync script and check notifications.",
    environment: {
        type: "remote",
        env: {
            NODE_ENV: "production",
            SLACK_BOT_TOKEN: { credential: "slack-bot-token" },
        },
    },
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent: interactions.AgentOption("antigravity-preview-09-2026"),
            Input: interactions.NewInteractionsInput("Run the sync script and check notifications."),
            Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(interactions.Environment{
                Env: genai.Ptr(interactions.NewEnv(map[string]interactions.EnvVar{
                    "NODE_ENV":        {Value: genai.Ptr("production")},
                    "SLACK_BOT_TOKEN": {Credential: genai.Ptr("slack-bot-token")},
                })),
            })),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println(res.Interaction.GetOutputText())
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Run the sync script and check notifications.",
    "environment": {
        "type": "remote",
        "env": {
            "NODE_ENV": "production",
            "SLACK_BOT_TOKEN": { "credential": "slack-bot-token" }
        }
    }
}'
```

@tab CLI

```bash
gemini-api agent run "Run the sync script and check notifications." \
  --agent antigravity-preview-09-2026 \
  --body '{
    "environment": {
      "type": "remote",
      "env": {"NODE_ENV": "production", "SLACK_BOT_TOKEN": {"credential": "slack-bot-token"}}
    }
  }'
```

:::


`env` 可以同时接受字面量字符串和凭证引用。字面量字符串会作为普通明文变量注入容器。

凭证引用则不是这样。该变量会收到占位符 `__GEMINI_CRED_<credential-id>__`，代理仅在发往凭证 `trusted_domains` 中域名的出站请求中替换为真实密钥。发往其他任何域名的请求都会被拒绝，因此密钥永远不会离开边界，占位符也不会被发送出去。

**注意：** 字面量值以明文注入，沙箱中运行的任何内容（包括智能体本身）都可以读取它们。请将它们用于 `NODE_ENV` 之类的配置，而不是密钥。密钥应放在凭证中，因为凭证是唯一能获得占位符和网络传输层替换的形式。

请为每个 `environment_variable` 凭证设置 `trusted_domains`。它是限定密钥可用范围的机制。

## 创建凭证

每个创建请求都需要一个 `type`，以及该类型所需的字段。

直接调用 REST 时，所有字段名都使用 snake_case。发送 camelCase 字段会返回 `400`。

### Bearer 令牌

Bearer 令牌凭证只需要 `token`：


:::tabs

@tab Python

```py
credential = client.credentials.create(
    id="github-production",
    type="bearer_token",
    token="ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
)
```

@tab JavaScript

```javascript
const credential = await client.credentials.create({
    id: "github-production",
    type: "bearer_token",
    token: "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/credentials"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Credentials.Create(ctx, operations.CreateCredentialRequest{
        Body: credentials.NewCredentialCreateParams(credentials.HTTPBearerConfig{
            ID:    "github-production",
            Token: "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Created credential: %s\n", res.Credential.ID)
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/credentials" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "id": "github-production",
    "type": "bearer_token",
    "token": "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
}'
```

@tab CLI

```bash
gemini-api credentials create --body '{
  "id": "github-production",
  "type": "bearer_token",
  "token": "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
}'
```

:::


**响应只返回元数据**，绝不会返回令牌：

```json
{
  "id": "github-production",
  "type": "bearer_token",
  "status": "active",
  "create_time": "2026-07-15T10:00:00.000000000Z",
  "update_time": "2026-07-15T10:00:00.000000000Z"
}
```

默认情况下，代理发送 `Authorization: Bearer <token>`。可以覆盖 `header_name` 和 `prefix`，以适配期望其他形式的目标服务：


:::tabs

@tab Python

```py
credential = client.credentials.create(
    id="my-api-key",
    type="bearer_token",
    token="key_xxxxxxxxxxxx",
    header_name="x-goog-api-key",
    prefix="",
)
```

@tab JavaScript

```javascript
const credential = await client.credentials.create({
    id: "my-api-key",
    type: "bearer_token",
    token: "key_xxxxxxxxxxxx",
    header_name: "x-goog-api-key",
    prefix: "",
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/credentials"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Credentials.Create(ctx, operations.CreateCredentialRequest{
        Body: credentials.NewCredentialCreateParams(credentials.HTTPBearerConfig{
            ID:         "my-api-key",
            Token:      "key_xxxxxxxxxxxx",
            HeaderName: genai.Ptr("x-goog-api-key"),
            Prefix:     genai.Ptr(""),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Created credential: %s\n", res.Credential.ID)
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/credentials" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "id": "my-api-key",
    "type": "bearer_token",
    "token": "key_xxxxxxxxxxxx",
    "header_name": "x-goog-api-key",
    "prefix": ""
}'
```

@tab CLI

```bash
gemini-api credentials create --body '{
  "id": "my-api-key",
  "type": "bearer_token",
  "token": "key_xxxxxxxxxxxx",
  "header_name": "x-goog-api-key",
  "prefix": ""
}'
```

:::


**此配置会生成请求头** `x-goog-api-key: key_xxxxxxxxxxxx`。

下表展示了 `header_name` 和 `prefix` 如何组合：

| 配置 | 注入的请求头 |
| :--- | :--- |
| `{"token": "ghp_xxx"}` | `Authorization: Bearer ghp_xxx` |
| `{"token": "sk_live_xxx"}` | `Authorization: Bearer sk_live_xxx` |
| `{"token": "key_xxx", "header_name": "x-goog-api-key", "prefix": ""}` | `x-goog-api-key: key_xxx` |
| `{"token": "mytoken", "header_name": "X-API-Token", "prefix": ""}` | `X-API-Token: mytoken` |

### OAuth2

OAuth2 凭证需要 `client_id`、`client_secret`、`refresh_token` 和 `token_url`。`scopes` 字段是可选的：


:::tabs

@tab Python

```py
credential = client.credentials.create(
    id="jira-oauth",
    type="oauth2",
    client_id="my-client-id",
    client_secret="my-client-secret",
    token_url="https://auth.atlassian.com/oauth/token",
    refresh_token="rt_xxxxxxxxxxxxxxxxxxxx",
    scopes=["read:jira-work", "write:jira-work"],
)
```

@tab JavaScript

```javascript
const credential = await client.credentials.create({
    id: "jira-oauth",
    type: "oauth2",
    client_id: "my-client-id",
    client_secret: "my-client-secret",
    token_url: "https://auth.atlassian.com/oauth/token",
    refresh_token: "rt_xxxxxxxxxxxxxxxxxxxx",
    scopes: ["read:jira-work", "write:jira-work"],
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/credentials"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Credentials.Create(ctx, operations.CreateCredentialRequest{
        Body: credentials.NewCredentialCreateParams(credentials.OAuth2Config{
            ID:           "jira-oauth",
            ClientID:     "my-client-id",
            ClientSecret: "my-client-secret",
            TokenURL:     "https://auth.atlassian.com/oauth/token",
            RefreshToken: "rt_xxxxxxxxxxxxxxxxxxxx",
            Scopes:       []string{"read:jira-work", "write:jira-work"},
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Created OAuth2 credential: %s\n", res.Credential.ID)
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/credentials" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "id": "jira-oauth",
    "type": "oauth2",
    "client_id": "my-client-id",
    "client_secret": "my-client-secret",
    "token_url": "https://auth.atlassian.com/oauth/token",
    "refresh_token": "rt_xxxxxxxxxxxxxxxxxxxx",
    "scopes": ["read:jira-work", "write:jira-work"]
}'
```

@tab CLI

```bash
gemini-api credentials create --body '{
  "id": "jira-oauth",
  "type": "oauth2",
  "client_id": "my-client-id",
  "client_secret": "my-client-secret",
  "token_url": "https://auth.atlassian.com/oauth/token",
  "refresh_token": "rt_xxxxxxxxxxxxxxxxxxxx",
  "scopes": ["read:jira-work", "write:jira-work"]
}'
```

:::


**创建 OAuth2 凭证会**针对 `token_url` 执行一次真实的令牌交换，以确认配置可用。只有当提供方返回包含 `access_token` 的成功令牌响应时，凭证才会被存储。JSON 和 form-urlencoded 两种响应格式都会被接受。

这意味着创建时必须提供一个有效且未过期的刷新令牌。如果提供方拒绝该交换，错误会返回给你：

```json
{
  "error": {
    "message": "OAuth token validation failed with HTTP 403: {\"error\":\"unauthorized_client\",\"error_description\":\"refresh_token is invalid\"}",
    "code": "invalid_request"
  }
}
```

凭证存储后，代理会在访问令牌过期时进行刷新。如果提供方会轮换刷新令牌并在刷新期间返回新令牌，新令牌会自动替换已存储的令牌。

### 环境变量

`environment_variable` 凭证需要 `value` 和 `injection_location`：


:::tabs

@tab Python

```py
credential = client.credentials.create(
    id="slack-bot-token",
    type="environment_variable",
    value="xoxb-xxxxxxxxxxxx-xxxxxxxxxxxx",
    trusted_domains=["*.slack.com", "slack.com"],
    injection_location="header",
)
```

@tab JavaScript

```javascript
const credential = await client.credentials.create({
    id: "slack-bot-token",
    type: "environment_variable",
    value: "xoxb-xxxxxxxxxxxx-xxxxxxxxxxxx",
    trusted_domains: ["*.slack.com", "slack.com"],
    injection_location: "header",
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/credentials"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Credentials.Create(ctx, operations.CreateCredentialRequest{
        Body: credentials.NewCredentialCreateParams(credentials.EnvironmentVariableConfig{
            ID:                "slack-bot-token",
            Value:             "xoxb-xxxxxxxxxxxx-xxxxxxxxxxxx",
            TrustedDomains:    []string{"*.slack.com", "slack.com"},
            InjectionLocation: credentials.NewEnvironmentVariableConfigInjectionLocation(credentials.InjectionLocationEnumHeader),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Created environment variable credential: %s\n", res.Credential.ID)
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/credentials" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "id": "slack-bot-token",
    "type": "environment_variable",
    "value": "xoxb-xxxxxxxxxxxx-xxxxxxxxxxxx",
    "trusted_domains": ["*.slack.com", "slack.com"],
    "injection_location": "header"
}'
```

@tab CLI

```bash
gemini-api credentials create --body '{
  "id": "slack-bot-token",
  "type": "environment_variable",
  "value": "xoxb-xxxxxxxxxxxx-xxxxxxxxxxxx",
  "trusted_domains": ["*.slack.com", "slack.com"],
  "injection_location": "header"
}'
```

:::


**`injection_location` 字段**用于告诉代理在出站请求的哪个位置替换密钥。它接受 `header`、`query` 或 `body`，既可以是单个字符串，也可以在服务需要多个位置时使用数组：

```json
"injection_location": ["header", "query"]
```

替换只会在你列出的位置进行。如果占位符出现在其他任何位置，该请求会被拒绝，而不会被转发。

要将凭证绑定到变量名，请参阅[将凭证用作环境变量](/docs/agent-credentials#environment-variables)。

### 生成的 ID

`id` 字段是可选的。省略它，服务会生成一个 UUID：

```json
{
  "id": "9e545973-4330-49bb-9a44-930cea9fbe3c",
  "type": "bearer_token",
  "status": "active",
  "create_time": "2026-07-15T10:00:00.000000000Z",
  "update_time": "2026-07-15T10:00:00.000000000Z"
}
```

当你希望使用一个稳定、可读的引用在多个交互之间复用时，可以自行提供 ID。由于 ID 会出现在资源路径中，建议使用小写字母数字并搭配连字符或下划线。

## 列出凭证

列出属于你的项目的凭证。使用分页参数控制响应的批次大小。


:::tabs

@tab Python

```py
response = client.credentials.list(page_size=10)
for credential in response.credentials:
    print(f"Credential ID: {credential.id}, Type: {credential.type}")
```

@tab JavaScript

```javascript
const response = await client.credentials.list({ page_size: 10 });
for (const credential of response.credentials) {
    console.log(`Credential ID: ${credential.id}, Type: ${credential.type}`);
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Credentials.List(ctx, operations.ListCredentialsRequest{
        PageSize: genai.Ptr(10),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, cred := range res.CredentialListResponse.Credentials {
        fmt.Printf("Credential ID: %s, Type: %v\n", cred.ID, cred.GetType())
    }
}
```

@tab REST

```shell
curl -X GET "https://generativelanguage.googleapis.com/v1beta/credentials?page_size=10" \
-H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab CLI

```bash
gemini-api credentials list --page-size 10
```

:::


**响应只包含元数据**：

```json
{
  "credentials": [
    {
      "id": "github-production",
      "type": "bearer_token",
      "status": "active",
      "create_time": "2026-07-15T10:00:00.000000000Z",
      "update_time": "2026-07-15T10:00:00.000000000Z"
    },
    {
      "id": "jira-oauth",
      "type": "oauth2",
      "status": "active",
      "create_time": "2026-07-15T10:05:00.000000000Z",
      "update_time": "2026-07-15T10:05:00.000000000Z"
    }
  ],
  "next_page_token": "Cj...5aE="
}
```

将 `next_page_token` 作为 `page_token` 传回，以获取下一页。没有更多结果时，该字段会被省略。

| 参数 | 类型 | 描述 |
| :--- | :--- | :--- |
| `page_size` | integer | 每页凭证的最大数量。 |
| `page_token` | string | 来自上一次响应 `next_page_token` 的令牌。 |

## 获取凭证

按 ID 检索指定凭证的元数据。


:::tabs

@tab Python

```py
credential = client.credentials.get(id="github-production")
print(f"Credential ID: {credential.id}, Status: {credential.status}")
```

@tab JavaScript

```javascript
const credential = await client.credentials.get("github-production");
console.log(`Credential ID: ${credential.id}, Status: ${credential.status}`);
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Credentials.Get(ctx, operations.GetCredentialRequest{
        ID: "github-production",
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Credential ID: %s, Status: %v\n", res.Credential.ID, res.Credential.GetStatus())
}
```

@tab REST

```shell
curl -X GET "https://generativelanguage.googleapis.com/v1beta/credentials/github-production" \
-H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab CLI

```bash
gemini-api credentials get github-production
```

:::


**响应**大致如下：

```json
{
  "id": "github-production",
  "type": "bearer_token",
  "status": "active",
  "create_time": "2026-07-15T10:00:00.000000000Z",
  "update_time": "2026-08-01T14:30:00.000000000Z"
}
```

请求不存在的凭证会返回 `404`：

```json
{
  "error": {
    "message": "Result not found.; GetCredential call failed",
    "code": "not_found"
  }
}
```

## 轮换凭证

替换密钥，而无需改动任何引用它的允许列表规则、工具定义或环境变量。轮换会在下一次代理解析时生效。

请求必须包含 `type`，以及你希望更改的字段。省略的字段会保留当前值。

轮换 Bearer 令牌：


:::tabs

@tab Python

```py
credential = client.credentials.update(
    id="github-production",
    type="bearer_token",
    token="ghp_new_xxxxxxxxxxxxxxxxxxxx",
)
```

@tab JavaScript

```javascript
const credential = await client.credentials.update("github-production", {
    type: "bearer_token",
    token: "ghp_new_xxxxxxxxxxxxxxxxxxxx",
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/credentials"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Credentials.Update(ctx, operations.UpdateCredentialRequest{
        ID: "github-production",
        Body: credentials.NewCredentialUpdate(credentials.HTTPBearerUpdateConfig{
            Token: genai.Ptr("ghp_new_xxxxxxxxxxxxxxxxxxxx"),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Updated credential %s at %v\n", res.Credential.ID, res.Credential.GetUpdateTime())
}
```

@tab REST

```shell
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/credentials/github-production" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "type": "bearer_token",
    "token": "ghp_new_xxxxxxxxxxxxxxxxxxxx"
}'
```

@tab CLI

```bash
gemini-api credentials update github-production --body '{"type": "bearer_token", "token": "ghp_new_xxxxxxxxxxxxxxxxxxxx"}'
```

:::


**轮换 OAuth2 刷新令牌**：


:::tabs

@tab Python

```py
credential = client.credentials.update(
    id="jira-oauth",
    type="oauth2",
    refresh_token="rt_new_xxxxxxxxxxxxxxxxxxxx",
)
```

@tab JavaScript

```javascript
const credential = await client.credentials.update("jira-oauth", {
    type: "oauth2",
    refresh_token: "rt_new_xxxxxxxxxxxxxxxxxxxx",
});
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/credentials"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Credentials.Update(ctx, operations.UpdateCredentialRequest{
        ID: "jira-oauth",
        Body: credentials.NewCredentialUpdate(credentials.OAuth2UpdateConfig{
            RefreshToken: genai.Ptr("rt_new_xxxxxxxxxxxxxxxxxxxx"),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Updated credential %s at %v\n", res.Credential.ID, res.Credential.GetUpdateTime())
}
```

@tab REST

```shell
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/credentials/jira-oauth" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "type": "oauth2",
    "refresh_token": "rt_new_xxxxxxxxxxxxxxxxxxxx"
}'
```

@tab CLI

```bash
gemini-api credentials update jira-oauth --body '{"type": "oauth2", "refresh_token": "rt_new_xxxxxxxxxxxxxxxxxxxx"}'
```

:::


**响应**会反映新的 `update_time`：

```json
{
  "id": "jira-oauth",
  "type": "oauth2",
  "status": "active",
  "create_time": "2026-07-15T10:05:00.000000000Z",
  "update_time": "2026-08-01T14:30:00.000000000Z"
}
```

凭证的 `type` 在创建时固定。要更改类型，请删除该凭证并新建一个。

## 删除凭证

当不再需要时，删除凭证及其存储的密钥。


:::tabs

@tab Python

```py
client.credentials.delete(id="github-production")
```

@tab JavaScript

```javascript
await client.credentials.delete("github-production");
```

@tab Go

```go
package main

import (
    "context"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    _, err = client.Credentials.Delete(ctx, operations.DeleteCredentialRequest{
        ID: "github-production",
    })
    if err != nil {
        log.Fatal(err)
    }
}
```

@tab REST

```shell
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/credentials/github-production" \
-H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab CLI

```bash
gemini-api credentials delete github-production
```

:::


**删除成功**会返回一个空对象：

```json
{}
```

任何仍在引用该 ID 的允许列表规则、工具或环境变量都将无法解析，因此请先更新它们。

## 字段参考

所有凭证的通用字段：

| 字段 | 类型 | 是否必需 | 描述 |
| :--- | :--- | :--- | :--- |
| `id` | string | 否 | 唯一标识符。省略时自动生成 UUID。 |
| `type` | string | 是 | `bearer_token`、`oauth2`、`environment_variable` 之一。 |
| `status` | string | 只读 | 凭证的当前状态。 |
| `create_time` | string | 只读 | RFC 3339 格式的创建时间戳。 |
| `update_time` | string | 只读 | RFC 3339 格式的最后更新时间戳。 |

`bearer_token` 的字段：

| 字段 | 类型 | 是否必需 | 描述 |
| :--- | :--- | :--- | :--- |
| `token` | string | 是 | 只写。令牌值。 |
| `header_name` | string | 否 | 要注入的请求头。默认为 `Authorization`。 |
| `prefix` | string | 否 | 值前缀。默认为 `Bearer`。设为 `""` 表示无前缀。 |

`oauth2` 的字段：

| 字段 | 类型 | 是否必需 | 描述 |
| :--- | :--- | :--- | :--- |
| `client_id` | string | 是 | OAuth2 客户端 ID。 |
| `client_secret` | string | 是 | 只写。OAuth2 客户端密钥。 |
| `refresh_token` | string | 是 | 只写。用于获取访问令牌的刷新令牌。 |
| `token_url` | string | 是 | 提供方的令牌端点。 |
| `scopes` | array | 否 | 要请求的 OAuth 范围。 |

`environment_variable` 的字段：

| 字段 | 类型 | 是否必需 | 描述 |
| :--- | :--- | :--- | :--- |
| `value` | string | 是 | 只写。密钥值。 |
| `injection_location` | string or array | 是 | 替换密钥的位置。`header`、`query`、`body` 中的一个或多个。 |
| `trusted_domains` | array | 否 | 授权进行替换的域名模式。 |

## 错误

错误会返回包含 `message` 和 `code` 的 JSON 对象：

```json
{
  "error": {
    "message": "Credential 'github-production' already exists.; CreateCredential call failed",
    "code": "aborted"
  }
}
```

| HTTP 状态码 | `code` | 原因 |
| :--- | :--- | :--- |
| 400 | `invalid_request` | 缺少必需字段、未知字段、不支持的 `type`，或 OAuth2 校验失败。 |
| 404 | `not_found` | 没有该 ID 的凭证。 |
| 409 | `aborted` | 该 ID 的凭证已存在。 |

未知字段会被拒绝而不是忽略，并且错误信息会指出该字段：

```json
{
  "error": {
    "message": "Unknown parameter 'headerName'. Did you mean 'header_name'?",
    "code": "invalid_request"
  }
}
```

## 后续步骤

*   [快速入门](/docs/managed-agents-quickstart)：发起你的第一次智能体调用、流式获取响应并下载文件。
*   [环境](/docs/agent-environment)：了解智能体如何运行代码和持久化文件。
*   [钩子](/docs/agent-hooks)：使用确定性的命令钩子和 HTTP 钩子拦截工具调用。
*   [智能体概览](/docs/agents)：了解托管智能体的核心概念。
*   [构建自定义智能体](/docs/custom-agents)：使用 `AGENTS.md` 和 `SKILL.md` 定义你自己的智能体。
