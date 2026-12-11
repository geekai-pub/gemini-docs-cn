---
title: 测试 Webhook
description: 向 Webhook 发送一个 ping 事件，用于验证回调地址是否可达。
updated: 2026-12-11
---

:::note
你正在查看 Webhooks API 的 Beta 版本。端点位于 `/v1beta/` 下。稳定的 [v1 版本](/api-reference/webhooks/ping-webhook?api-version=v1)同样可用。
:::

`POST` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}:ping`

向 Webhook 发送一个 ping 事件。

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 要发送 ping 的 Webhook 的 ID。 |

**请求示例**

:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID:ping" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::

## 响应
