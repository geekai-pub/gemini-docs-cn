---
title: 获取 Webhook
description: 获取指定 Webhook 的配置，包括回调 URI、订阅事件、签名密钥与启用状态。
updated: 2026-12-11
---

:::note
你正在查看 Webhooks API 的 Beta 版本。端点位于 `/v1beta/` 下。稳定的 [v1 版本](/api-reference/webhooks/get-webhook?api-version=v1)同样可用。
:::

`GET` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}`

获取指定的 Webhook。

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 要检索的 Webhook 的 ID。 |

**请求示例**

:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `uri` | `string` | 是 | Webhook 事件将要发送到的 URI。 |
| `subscribed_events` | `string array` | 是 | 该 Webhook 订阅的事件。可用事件：- batch.succeeded - batch.expired - batch.failed - interaction.requires_action - interaction.completed - interaction.failed - video.generated |
| `name` | `string` | 否 | 可选。用户为 Webhook 提供的名称。 |
| `create_time` | `string` | 否 | 仅输出。Webhook 的创建时间戳。 |
| `update_time` | `string` | 否 | 仅输出。Webhook 的最后更新时间戳。 |
| `signing_secrets` | `SigningSecret array` | 否 | 仅输出。与此 Webhook 关联的签名密钥。 |
| `signing_secrets.truncated_secret` | `string` | 否 | 仅输出。签名密钥的截断版本。 |
| `signing_secrets.expire_time` | `string` | 否 | 仅输出。签名密钥的过期日期。 |
| `state` | `string enum` | 否 | 仅输出。Webhook 的状态。可选值：`enabled`：Webhook 已启用。`disabled`：Webhook 已被用户停用。`disabled_due_to_failed_deliveries`：Webhook 因投递失败而被停用。 |
| `new_signing_secret` | `string` | 否 | 仅输出。Webhook 的新签名密钥。仅在创建时填充。 |
| `id` | `string` | 否 | 仅输出。Webhook 的 ID。 |

**响应示例**

```json
{
  "uri": "string",
  "subscribed_events": [
    "string"
  ],
  "name": "string",
  "create_time": "string",
  "update_time": "string",
  "signing_secrets": [
    {
      "truncated_secret": "string",
      "expire_time": "string"
    }
  ],
  "state": "enabled",
  "new_signing_secret": "string",
  "id": "string"
}
```
