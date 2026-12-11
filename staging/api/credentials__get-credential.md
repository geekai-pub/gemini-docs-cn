---
title: 获取凭证
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/credentials/{id}`

Gets a credential by ID.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Resource ID segment making up resource `name`. It identifies the resource within its parent collection as described in https://google.aip.dev/122. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/credentials/$CREDENTIAL_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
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
