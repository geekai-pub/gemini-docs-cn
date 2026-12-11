---
title: 创建 Webhook
description: 
updated: 2026-12-11
---

:::note
You are viewing the beta version of the Webhooks API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/webhooks/create-webhook?api-version=v1) is also available.
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/webhooks`

Creates a new Webhook.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `webhook_id` | `string` | 否 | The webhook_id to use for the webhook. If not specified, the server will generate a unique ID. |


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `webhook` | [`Webhook`](/api-reference/webhooks/create-webhook#Resource:Webhook) | 是 | The webhook to create. |


**Example request** 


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


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `uri` | `string` | 是 | The URI to which webhook events will be sent. |
| `subscribed_events` | `string array` | 是 | The events that the webhook is subscribed to. Available events: - batch.succeeded - batch.expired - batch.failed - interaction.requires_action - interaction.completed - interaction.failed - video.generated |
| `name` | `string` | 否 | Optional. The user-provided name of the webhook. |
| `create_time` | `string` | 否 | Output only. The timestamp when the webhook was created. |
| `update_time` | `string` | 否 | Output only. The timestamp when the webhook was last updated. |
| `signing_secrets` | `SigningSecret array` | 否 | Output only. The signing secrets associated with this webhook. |
| `signing_secrets.truncated_secret` | `string` | 否 | Output only. The truncated version of the signing secret. |
| `signing_secrets.expire_time` | `string` | 否 | Output only. The expiration date of the signing secret. |
| `state` | `string enum` | 否 | Output only. The state of the webhook. 可选值： `enabled`: The webhook is enabled. `disabled`: The webhook is disabled by the user. `disabled_due_to_failed_deliveries`: The webhook is disabled due to failed deliveries. |
| `new_signing_secret` | `string` | 否 | Output only. The new signing secret for the webhook. Only populated on create. |
| `id` | `string` | 否 | Output only. The ID of the webhook. |


**Example response** 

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


## Resources  

### Webhook  

A Webhook resource.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `uri` | `string` | 是 | The URI to which webhook events will be sent. |
| `subscribed_events` | `string array` | 是 | The events that the webhook is subscribed to. Available events: - batch.succeeded - batch.expired - batch.failed - interaction.requires_action - interaction.completed - interaction.failed - video.generated |
| `name` | `string` | 否 | Optional. The user-provided name of the webhook. |
| `create_time` | `string` | 否 | Output only. The timestamp when the webhook was created. |
| `update_time` | `string` | 否 | Output only. The timestamp when the webhook was last updated. |
| `signing_secrets` | `SigningSecret array` | 否 | Output only. The signing secrets associated with this webhook. |
| `signing_secrets.truncated_secret` | `string` | 否 | Output only. The truncated version of the signing secret. |
| `signing_secrets.expire_time` | `string` | 否 | Output only. The expiration date of the signing secret. |
| `state` | `string enum` | 否 | Output only. The state of the webhook. 可选值： `enabled`: The webhook is enabled. `disabled`: The webhook is disabled by the user. `disabled_due_to_failed_deliveries`: The webhook is disabled due to failed deliveries. |
| `new_signing_secret` | `string` | 否 | Output only. The new signing secret for the webhook. Only populated on create. |
| `id` | `string` | 否 | Output only. The ID of the webhook. |
