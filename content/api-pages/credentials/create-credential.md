---
title: 创建凭证
description: 创建凭证：`POST /v1beta/credentials` 的请求体、响应字段与调用示例的中文说明。
updated: 2026-12-11
---

:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/credentials`

创建一个新凭证。


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `value` | `string` | 是 | 仅输入。环境变量的密钥值。只写；永远不会在响应中返回。 |
| `injection_location` | `InjectionLocation` or `InjectionLocation array` | 是 | 该环境变量可以注入到出站 HTTP 请求中的位置。至少必须包含一个位置。既接受单个位置（例如 "header"），也接受位置数组。**可能的类型：** |
| `id` | `string` | 是 | — |
| `type` | `object` | 是 | 值：`environment_variable`；值：`bearer_token`；值：`oauth2` |
| `trusted_domains` | `string array` | 否 | 可选。允许在 HTTP 请求中接收该环境变量值的域名列表。 |
| `token` | `string` | 是 | 仅输入。静态 bearer token。只写；永远不会在响应中返回。 |
| `header_name` | `string` | 否 | 可选。用于注入该 token 的请求头名称。默认值为 'Authorization'。 |
| `prefix` | `string` | 否 | 可选。要添加到 token 前面的前缀。默认值为 'Bearer'。设为 '' 表示不加前缀。 |
| `client_id` | `string` | 是 | OAuth2 客户端 ID。 |
| `client_secret` | `string` | 是 | 仅输入。OAuth2 客户端密钥。只写；永远不会在响应中返回。 |
| `refresh_token` | `string` | 是 | 仅输入。OAuth2 refresh token。只写；永远不会在响应中返回。 |
| `token_url` | `string` | 是 | 用于刷新 access token 的 OAuth2 token 端点 URL。 |
| `scopes` | `string array` | 否 | 可选。OAuth2 scope 列表。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/credentials" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "value": "string",
  "injection_location": "header",
  "id": "string",
  "type": "environment_variable"
}'
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅输出。标识符。该凭证的唯一标识符。 |
| `type` | `string enum` | 是 | 仅输出。凭证的类型。可选值： `bearer_token`：以请求头形式注入的静态 token，没有刷新逻辑。 `oauth2`：使用存储的 refresh token 自动刷新已过期的 access token。 `environment_variable`：注入到沙箱容器中的环境变量。 |
| `status` | `string enum` | 否 | 仅输出。该凭证的当前状态。可选值： `active`：该凭证处于活跃状态且可用于使用。 `revoked`：该凭证已被撤销，不再有效。 |
| `create_time` | `string` | 否 | 仅输出。该凭证创建时的时间戳。 |
| `update_time` | `string` | 否 | 仅输出。该凭证最后一次更新时的时间戳。 |


**示例响应**

```json
{
  "id": "string",
  "type": "bearer_token",
  "status": "active",
  "create_time": "string",
  "update_time": "string"
}
```
