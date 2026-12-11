---
title: 删除 Webhook
description: 删除 Webhook：`DELETE /v1beta/webhooks/{id}` 的参数说明。
updated: 2026-12-11
---

:::note
你正在查看 Webhooks API 的 Beta 版本。端点位于 `/v1beta/` 下。稳定的 [v1 版本](/api-reference/webhooks/delete-webhook?api-version=v1) 同样可用。
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}`

删除 Webhook。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 要删除的 Webhook 的 ID。 |


**请求示例**


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应
