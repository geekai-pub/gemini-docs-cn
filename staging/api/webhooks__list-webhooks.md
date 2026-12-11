---
title: 列出 Webhook
description: 
updated: 2026-12-11
---

:::note
You are viewing the beta version of the Webhooks API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/webhooks/list-webhooks?api-version=v1) is also available.
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/webhooks`

Lists all Webhooks.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `page_size` | `integer` | 否 | Optional. The maximum number of webhooks to return. The service may return fewer than this value. If unspecified, at most 50 webhooks will be returned. The maximum value is 1000. |
| `page_token` | `string` | 否 | Optional. A page token, received from a previous call to list webhooks. Provide this to retrieve the subsequent page. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/webhooks" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `webhooks` | [`Webhook`](/api-reference/webhooks/list-webhooks#Resource:Webhook) `array` | 否 | The webhooks. |
| `next_page_token` | `string` | 否 | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. |


**Example response** 

```json
{
  "webhooks": [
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
  ],
  "next_page_token": "string"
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
