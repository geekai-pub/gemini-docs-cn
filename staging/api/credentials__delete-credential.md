---
title: 删除凭证
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/credentials/{id}`

Deletes a credential.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Resource ID segment making up resource `name`. It identifies the resource within its parent collection as described in https://google.aip.dev/122. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/credentials/$CREDENTIAL_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  
