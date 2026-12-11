---
title: 更新 Webhook
description: 更新 Webhook：`PATCH /v1beta/webhooks/{id}` 的参数、请求体与响应字段说明。
updated: 2026-12-11
---

:::note
你正在查看 Webhooks API 的 Beta 版本。端点位于 `/v1beta/` 下。稳定的 [v1 版本](/api-reference/webhooks/update-webhook?api-version=v1) 同样可用。
:::


`PATCH` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}`

更新已有的 Webhook。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 要更新的 Webhook 的 ID。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `webhook` | `WebhookUpdate` | 是 | 要更新的 Webhook。 |
| `webhook.name` | `string` | 否 | 可选。用户提供的 Webhook 名称。 |
| `webhook.uri` | `string` | 否 | 可选。Webhook 事件将发送到的 URI。 |
| `webhook.subscribed_events` | `string array` | 否 | 可选。该 Webhook 订阅的事件。可用事件：- batch.succeeded - batch.expired - batch.failed - interaction.requires_action - interaction.completed - interaction.failed - video.generated |
| `webhook.state` | `string enum` | 否 | 可选。Webhook 的状态。可选值： `enabled`：Webhook 已启用。 `disabled`：Webhook 已被用户禁用。 `disabled_due_to_failed_deliveries`：由于投递失败，Webhook 已被禁用。 |
| `id` | `string` | 是 | 要更新的 Webhook 的 ID。 |
| `update_mask` | `string` | 否 | 可选。要更新的字段列表。 |


**请求示例**


:::tabs

@tab REST

```sh
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "webhook": {
    "name": "string"
  },
  "id": "string"
}'
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `uri` | `string` | 是 | Webhook 事件将发送到的 URI。 |
| `subscribed_events` | `string array` | 是 | 该 Webhook 订阅的事件。可用事件：- batch.succeeded - batch.expired - batch.failed - interaction.requires_action - interaction.completed - interaction.failed - video.generated |
| `name` | `string` | 否 | 可选。用户提供的 Webhook 名称。 |
| `create_time` | `string` | 否 | 仅输出。Webhook 创建时的时间戳。 |
| `update_time` | `string` | 否 | 仅输出。Webhook 最后更新时的时间戳。 |
| `signing_secrets` | `SigningSecret array` | 否 | 仅输出。与该 Webhook 关联的签名密钥。 |
| `signing_secrets.truncated_secret` | `string` | 否 | 仅输出。签名密钥的截断版本。 |
| `signing_secrets.expire_time` | `string` | 否 | 仅输出。签名密钥的过期日期。 |
| `state` | `string enum` | 否 | 仅输出。Webhook 的状态。可选值： `enabled`：Webhook 已启用。 `disabled`：Webhook 已被用户禁用。 `disabled_due_to_failed_deliveries`：由于投递失败，Webhook 已被禁用。 |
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
