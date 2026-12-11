---
title: 删除 Webhook
description: 
updated: 2026-12-11
---

:::note
You are viewing the beta version of the Webhooks API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/webhooks/delete-webhook?api-version=v1) is also available.
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}`

Deletes a Webhook.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | The ID of the webhook to delete. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  
