---
title: Webhooks 概览
description: 
updated: 2026-12-11
---

:::note
You are viewing the beta version of the Webhooks API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/webhooks?api-version=v1) is also available.
:::


Webhooks allow the Gemini API to push real-time notifications to your server when asynchronous or Long-Running Operations (LROs) complete. This replaces the need to poll the API for status updates, reducing latency and overhead.

## Methods  


| Method | HTTP request |
| --- | --- |
| [Creating a webhook](/api-reference/webhooks/create-webhook) | `POST``/v1beta/webhooks` Creates a new Webhook. |
| [Pinging a webhook](/api-reference/webhooks/ping-webhook) | `POST``/v1beta/webhooks/{id}:ping` Sends a ping event to a Webhook. |
| [Rotating a webhook signing secret](/api-reference/webhooks/rotate-signing-secret) | `POST``/v1beta/webhooks/{id}:rotateSigningSecret` Generates a new signing secret for a Webhook. |
| [Listing webhooks](/api-reference/webhooks/list-webhooks) | `GET``/v1beta/webhooks` Lists all Webhooks. |
| [Getting a webhook](/api-reference/webhooks/get-webhook) | `GET``/v1beta/webhooks/{id}` Gets a specific Webhook. |
| [Updating a webhook](/api-reference/webhooks/update-webhook) | `PATCH``/v1beta/webhooks/{id}` Updates an existing Webhook. |
| [Deleting a webhook](/api-reference/webhooks/delete-webhook) | `DELETE``/v1beta/webhooks/{id}` Deletes a Webhook. |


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
