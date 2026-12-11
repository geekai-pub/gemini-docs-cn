---
title: 轮换签名密钥
description: 为 Webhook 生成新的签名密钥。
updated: 2026-12-11
---

:::note
你正在查看 Webhooks API 的 beta 版本。端点位于 `/v1beta/` 下。稳定的 [v1 版本](/api-reference/webhooks/rotate-signing-secret?api-version=v1)同样可用。
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}:rotateSigningSecret`

为 Webhook 生成新的签名密钥。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 要为其生成签名密钥的 Webhook 的 ID。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID:rotateSigningSecret" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `secret` | `string` | 否 | 仅用于输出。新生成的签名密钥。 |


**示例响应**

```json
{
  "secret": "string"
}
```
