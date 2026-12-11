---
title: 更新凭证
description: 更新一个凭证（Credential）：说明 `PATCH /v1beta/credentials/{id}` 的请求参数、请求体与响应字段。
updated: 2026-12-11
---

:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


`PATCH` `https://generativelanguage.googleapis.com/v1beta/credentials/{id}`

更新一个凭证。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 构成资源 `name` 的 ID 片段。它在其父级集合内标识该资源，规则见 https://google.aip.dev/122。 |
| `update_mask` | `string` | 否 | 可选。要更新的字段列表。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`environment_variable`；值：`bearer_token`；值：`oauth2` |
| `value` | `string` | 否 | 可选。仅用于输入。环境变量的密钥值。只写，永远不会在响应中返回。 |
| `trusted_domains` | `string array` | 否 | 可选。允许在 HTTP 请求中接收该环境变量取值的域名列表。 |
| `injection_location` | `InjectionLocation` or `InjectionLocation array` | 否 | 可选。该环境变量可注入到出站 HTTP 请求中的位置。接受单个位置（例如 "header"）或位置数组。**可能的类型：** |
| `token` | `string` | 否 | 可选。仅用于输入。静态 bearer token。只写，永远不会在响应中返回。 |
| `header_name` | `string` | 否 | 可选。用于注入 token 的请求头名称。默认为 'Authorization'。 |
| `prefix` | `string` | 否 | 可选。添加到 token 前面的前缀。默认为 'Bearer'。设为 '' 表示不加前缀。 |
| `client_id` | `string` | 否 | 可选。OAuth2 客户端 ID。 |
| `client_secret` | `string` | 否 | 可选。仅用于输入。OAuth2 客户端密钥。只写，永远不会在响应中返回。 |
| `refresh_token` | `string` | 否 | 可选。仅用于输入。OAuth2 刷新令牌。只写，永远不会在响应中返回。 |
| `token_url` | `string` | 否 | 可选。用于刷新访问令牌的 OAuth2 token 端点 URL。 |
| `scopes` | `string array` | 否 | 可选。OAuth2 scope 列表。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/credentials/$CREDENTIAL_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "type": "environment_variable"
}'
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅用于输出。标识符。该凭证的唯一标识符。 |
| `type` | `string enum` | 是 | 仅用于输出。凭证的类型。可选值： `bearer_token`：以请求头形式注入的静态 token，没有刷新逻辑。 `oauth2`：使用已存储的刷新令牌自动刷新过期的访问令牌。 `environment_variable`：注入到沙箱容器中的环境变量。 |
| `status` | `string enum` | 否 | 仅用于输出。凭证的当前状态。可选值： `active`：该凭证处于活跃状态且可正常使用。 `revoked`：该凭证已被撤销，不再有效。 |
| `create_time` | `string` | 否 | 仅用于输出。该凭证的创建时间戳。 |
| `update_time` | `string` | 否 | 仅用于输出。该凭证最后一次更新的时间戳。 |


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
