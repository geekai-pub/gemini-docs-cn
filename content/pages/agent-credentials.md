---
title: 智能体凭证
description: 托管智能体的服务端密钥管理：凭证类型、白名单与 MCP 注入、环境变量占位符、轮换与字段参考。
updated: 2026-12-11
---

凭证（credential）是服务端托管的密钥，用来让智能体访问第三方服务，而不把密钥放进智能体所在的环境。你只需存储一次、按 ID 引用，出口代理会在请求发出时解析并注入。密钥值写入后不可读：任何接口都不会返回它，即便沙箱被攻破，也无法把正在使用的 token 取回。

最典型的使用位置是 [`environment.network`](/docs/agent-environment) 的出站白名单。先创建凭证：

```python
credential = client.credentials.create(
    id="github-production",
    type="bearer_token",
    token="ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
)
```

再把凭证挂到它需要认证的域名上：

```python
environment={
    "type": "remote",
    "network": {
        "allowlist": [
            {"domain": "github.com", "credential": "github-production"},
            {"domain": "api.atlassian.com", "credential": "jira-oauth"},
            {"domain": "*.googleapis.com"},
        ]
    },
}
```

白名单里可以混用带认证和不带认证的规则。代理按请求解析凭证，因此 `oauth2` 类型的 access token 过期也能透明续期，长时间运行的交互不会中断。

## 凭证类型

| `type` | 适用场景 | 行为 |
| --- | --- | --- |
| `bearer_token` | PAT、机器人 token、静态 API key | 直接作为请求头注入，无刷新逻辑 |
| `oauth2` | OAuth 应用与用户授权流程 | 用 refresh token 换取 access token 并自动续期 |
| `environment_variable` | 从进程环境读取密钥的客户端 SDK | 环境变量拿到占位符，出站时替换为真实值 |

## 与 transform 的组合

白名单规则除 `credential` 外还支持内联 `transform`，两者都在链路上生效，可同时出现在同一条规则中：

| 规则 | 行为 |
| --- | --- |
| 仅 `credential` | 代理解析凭证并在每次请求时注入 |
| 仅 `transform` | 静态头，原样发送 |
| 两者都有 | 先应用凭证，再合并 `transform`；同名头以 `transform` 为准 |
| 都没有 | 只放行域名，不注入任何头 |

需要跨环境、跨智能体复用同一密钥，并且希望一处轮换时，用凭证；只在某一份配置里使用的一次性头，用 `transform` 更直接。

## 与 MCP 服务器配合

远程 MCP 服务器接受同样的 `credential` 字段。设在 `mcp_server` 工具上，代理会为该服务器的每次请求注入认证头：

```python
tools=[{
    "type": "mcp_server",
    "name": "github",
    "url": "https://api.githubcopilot.com/mcp",
    "credential": "github-production",
}]
```

`credential` 与 `headers` 的优先级同理：凭证先应用，`headers` 后合并，同名键以显式 header 为准。要把原本写在 `headers` 里的密钥迁出，只需 `POST /credentials` 存成凭证，再把 headers 中的认证项换成 `credential`，其余头保留。

## 作为环境变量使用

部分客户端库（socket 模式、长轮询类）只从进程环境读密钥。把 `environment_variable` 类型的凭证绑定到变量名即可：

```python
environment={
    "type": "remote",
    "env": {
        "NODE_ENV": "production",
        "SLACK_BOT_TOKEN": {"credential": "slack-bot-token"},
    },
}
```

变量得到的是占位符 `__GEMINI_CRED_<credential-id>__`。代理只在目标域命中凭证 `trusted_domains` 时替换真实值；发往其他域名的请求会被拒绝，占位符也不会被送出。

:::important
务必为每个 `environment_variable` 凭证设置 `trusted_domains`，它是限定密钥可用范围的唯一开关。明文变量会被沙箱内任何进程读取，不要用于秘密。
:::

## 创建、轮换与删除

创建请求必须带 `type` 及该类型所需字段；直接调用 REST 时字段名一律 snake_case，传 camelCase 会得到 `400`。

```python
# OAuth2
credential = client.credentials.create(
    id="jira-oauth",
    type="oauth2",
    client_id="my-client-id",
    client_secret="my-client-secret",
    token_url="https://auth.atlassian.com/oauth/token",
    refresh_token="rt_xxxxxxxxxxxxxxxxxxxx",
    scopes=["read:jira-work", "write:jira-work"],
)

# 轮换：只需传要变更的字段，其他字段保持原值
credential = client.credentials.update(
    id="github-production",
    type="bearer_token",
    token="ghp_new_xxxxxxxxxxxxxxxxxxxx",
)
```

轮换不影响任何引用该凭证的白名单、工具定义或环境变量，下一次代理解析即生效。`credentials.delete` 删除凭证后，引用它的请求会失败，记得同步清理配置。

## 字段参考

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 否 | 唯一标识，省略时自动生成 UUID |
| `type` | string | 是 | `bearer_token` / `oauth2` / `environment_variable` |
| `status` | string | 只读 | 当前状态 |
| `create_time` / `update_time` | string | 只读 | RFC 3339 时间戳 |

`bearer_token` 专有字段：`token`（必填，只写）、`header_name`（默认 `Authorization`）、`prefix`（默认 `Bearer`，设为 `""` 表示无前缀）。`oauth2` 专有字段：`client_id`、`client_secret`、`refresh_token`、`token_url`（均必填）与可选 `scopes`。`environment_variable` 专有字段：`value`（必填，只写）、`injection_location`（必填，`header` / `query` / `body` 之一或多个）、`trusted_domains`。

## 错误语义

| HTTP | `code` | 原因 |
| --- | --- | --- |
| 400 | `invalid_request` | 缺少必填字段、未知字段、不支持的 `type`、OAuth2 校验失败 |
| 404 | `not_found` | 该 ID 不存在 |
| 409 | `aborted` | 该 ID 的凭证已存在 |

未知字段不会被忽略，而是报错并提示最接近的合法字段名（例如 `headerName` 会提示 `header_name`）。

## 相关页面

:::cards
- [智能体环境](/docs/agent-environment) — 白名单、来源与网络规则。
- [智能体钩子](/docs/agent-hooks) — HTTP 钩子的凭据注入。
- [智能体概览](/docs/agents) — 托管智能体安全模型。
- [构建托管智能体](/docs/custom-agents) — 把凭证写进自定义智能体。
:::
