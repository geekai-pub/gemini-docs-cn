---
title: 更新凭证
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`PATCH` `https://generativelanguage.googleapis.com/v1beta/credentials/{id}`

Updates a credential.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Resource ID segment making up resource `name`. It identifies the resource within its parent collection as described in https://google.aip.dev/122. |
| `update_mask` | `string` | 否 | Optional. The list of fields to update. |


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`environment_variable`；值：`bearer_token`；值：`oauth2` |
| `value` | `string` | 否 | Optional. Input only. Secret value of the environment variable. Write-only; never returned in responses. |
| `trusted_domains` | `string array` | 否 | Optional. List of domains allowed to receive this environment variable value in HTTP requests. |
| `injection_location` | `InjectionLocation` or `InjectionLocation array` | 否 | Optional. Locations where the environment variable can be injected in outgoing HTTP requests. Accepts either a single location (e.g. "header") or an array of locations. **Possible Types:** |
| `token` | `string` | 否 | Optional. Input only. The static bearer token. Write-only; never returned in responses. |
| `header_name` | `string` | 否 | Optional. Header name to inject the token into. Defaults to 'Authorization'. |
| `prefix` | `string` | 否 | Optional. Prefix to prepend to the token. Defaults to 'Bearer'. Set to '' for no prefix. |
| `client_id` | `string` | 否 | Optional. OAuth2 client ID. |
| `client_secret` | `string` | 否 | Optional. Input only. OAuth2 client secret. Write-only; never returned in responses. |
| `refresh_token` | `string` | 否 | Optional. Input only. OAuth2 refresh token. Write-only; never returned in responses. |
| `token_url` | `string` | 否 | Optional. OAuth2 token endpoint URL for refreshing access tokens. |
| `scopes` | `string array` | 否 | Optional. List of OAuth2 scopes. |


**Example request** 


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


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Output only. Identifier. Unique identifier for the credential. |
| `type` | `string enum` | 是 | Output only. The type of credential. 可选值： `bearer_token`: Static token injected as header. No refresh logic. `oauth2`: Auto-refresh expired access tokens using stored refresh token. `environment_variable`: Environment variable injected into sandbox container. |
| `status` | `string enum` | 否 | Output only. Current status of the credential. 可选值： `active`: The credential is active and valid for use. `revoked`: The credential has been revoked and is no longer valid. |
| `create_time` | `string` | 否 | Output only. The timestamp when the credential was created. |
| `update_time` | `string` | 否 | Output only. The timestamp when the credential was last updated. |


**Example response** 

```json
{
  "id": "string",
  "type": "bearer_token",
  "status": "active",
  "create_time": "string",
  "update_time": "string"
}
```
