---
title: 创建 Webhook
description: 创建 Webhook：`POST /v1beta/webhooks` 的参数、请求体、响应字段与 Webhook 资源模型的中文说明。
updated: 2026-12-11
---

:::note
你正在查看 Webhooks API 的 Beta 版本，接口位于 `/v1beta/` 路径下。稳定的 [v1 版本](/api-reference/webhooks/create-webhook?api-version=v1)同样可用。
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/webhooks`

创建一个新的 Webhook。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `webhook_id` | `string` | 否 | 该 Webhook 要使用的 webhook_id。如果未指定，服务器将生成一个唯一 ID。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `webhook` | [`Webhook`](/api-reference/webhooks/create-webhook#Resource:Webhook) | 是 | 要创建的 Webhook。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/webhooks" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "webhook": {
    "uri": "string",
    "subscribed_events": [
      "string"
    ]
  }
}'
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `uri` | `string` | 是 | 用于接收 Webhook 事件的 URI。 |
| `subscribed_events` | `string array` | 是 | 该 Webhook 订阅的事件。可用事件： - batch.succeeded - batch.expired - batch.failed - interaction.requires_action - interaction.completed - interaction.failed - video.generated |
| `name` | `string` | 否 | 可选。用户为该 Webhook 提供的名称。 |
| `create_time` | `string` | 否 | 仅输出。该 Webhook 创建时的时间戳。 |
| `update_time` | `string` | 否 | 仅输出。该 Webhook 最后一次更新时的时间戳。 |
| `signing_secrets` | `SigningSecret array` | 否 | 仅输出。与该 Webhook 关联的签名密钥。 |
| `signing_secrets.truncated_secret` | `string` | 否 | 仅输出。签名密钥的截断版本。 |
| `signing_secrets.expire_time` | `string` | 否 | 仅输出。签名密钥的到期时间。 |
| `state` | `string enum` | 否 | 仅输出。该 Webhook 的状态。可选值： `enabled`：该 Webhook 已启用。 `disabled`：该 Webhook 已被用户禁用。 `disabled_due_to_failed_deliveries`：由于投递失败，该 Webhook 已被禁用。 |
| `new_signing_secret` | `string` | 否 | 仅输出。该 Webhook 的新签名密钥。仅在创建时填充。 |
| `id` | `string` | 否 | 仅输出。该 Webhook 的 ID。 |


**示例响应**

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


## 资源

### Webhook

一个 Webhook 资源。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `uri` | `string` | 是 | 用于接收 Webhook 事件的 URI。 |
| `subscribed_events` | `string array` | 是 | 该 Webhook 订阅的事件。可用事件： - batch.succeeded - batch.expired - batch.failed - interaction.requires_action - interaction.completed - interaction.failed - video.generated |
| `name` | `string` | 否 | 可选。用户为该 Webhook 提供的名称。 |
| `create_time` | `string` | 否 | 仅输出。该 Webhook 创建时的时间戳。 |
| `update_time` | `string` | 否 | 仅输出。该 Webhook 最后一次更新时的时间戳。 |
| `signing_secrets` | `SigningSecret array` | 否 | 仅输出。与该 Webhook 关联的签名密钥。 |
| `signing_secrets.truncated_secret` | `string` | 否 | 仅输出。签名密钥的截断版本。 |
| `signing_secrets.expire_time` | `string` | 否 | 仅输出。签名密钥的到期时间。 |
| `state` | `string enum` | 否 | 仅输出。该 Webhook 的状态。可选值： `enabled`：该 Webhook 已启用。 `disabled`：该 Webhook 已被用户禁用。 `disabled_due_to_failed_deliveries`：由于投递失败，该 Webhook 已被禁用。 |
| `new_signing_secret` | `string` | 否 | 仅输出。该 Webhook 的新签名密钥。仅在创建时填充。 |
| `id` | `string` | 否 | 仅输出。该 Webhook 的 ID。 |
