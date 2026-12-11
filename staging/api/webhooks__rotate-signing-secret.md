---
title: 轮换签名密钥
description: 
updated: 2026-12-11
---

:::note
You are viewing the beta version of the Webhooks API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/webhooks/rotate-signing-secret?api-version=v1) is also available.
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}:rotateSigningSecret`

Generates a new signing secret for a Webhook.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | The ID of the webhook for which to generate a signing secret. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID:rotateSigningSecret" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `secret` | `string` | 否 | Output only. The newly generated signing secret. |


**Example response** 

```json
{
  "secret": "string"
}
```
