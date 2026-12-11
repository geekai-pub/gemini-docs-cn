---
title: 列出凭证
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/credentials`

Lists credentials.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `page_size` | `integer` | 否 | Optional. Maximum number of credentials to return. |
| `page_token` | `string` | 否 | Optional. Pagination token. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/credentials" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `credentials` | [`Credential`](/api-reference/credentials/list-credentials#Resource:Credential) `array` | 否 | — |
| `next_page_token` | `string` | 否 | — |


**Example response** 

```json
{
  "credentials": [
    {
      "id": "string",
      "type": "bearer_token",
      "status": "active",
      "create_time": "string",
      "update_time": "string"
    }
  ],
  "next_page_token": "string"
}
```


## Resources  

### Credential  

Server-managed credential resource stored in Secret Manager.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Output only. Identifier. Unique identifier for the credential. |
| `type` | `string enum` | 是 | Output only. The type of credential. 可选值： `bearer_token`: Static token injected as header. No refresh logic. `oauth2`: Auto-refresh expired access tokens using stored refresh token. `environment_variable`: Environment variable injected into sandbox container. |
| `status` | `string enum` | 否 | Output only. Current status of the credential. 可选值： `active`: The credential is active and valid for use. `revoked`: The credential has been revoked and is no longer valid. |
| `create_time` | `string` | 否 | Output only. The timestamp when the credential was created. |
| `update_time` | `string` | 否 | Output only. The timestamp when the credential was last updated. |
