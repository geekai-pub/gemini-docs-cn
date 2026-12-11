---
title: Webhooks 概览
description: Webhooks 允许 Gemini API 在异步操作或长时间运行操作完成时向你的服务器推送实时通知，无需轮询状态。
updated: 2026-12-11
---

:::note
你正在查看 Webhooks API 的 beta 版本。端点位于 `/v1beta/` 下。稳定的 [v1 版本](/api-reference/webhooks?api-version=v1)同样可用。
:::


Webhooks 允许 Gemini API 在异步操作或长时间运行操作（LRO）完成时向你的服务器推送实时通知。这取代了轮询 API 获取状态更新的需要，从而降低延迟和开销。

## 方法


| 方法 | HTTP 请求 |
| --- | --- |
| [创建 Webhook](/api-reference/webhooks/create-webhook) | `POST``/v1beta/webhooks` 创建一个新的 Webhook。 |
| [对 Webhook 执行 ping](/api-reference/webhooks/ping-webhook) | `POST``/v1beta/webhooks/{id}:ping` 向 Webhook 发送一个 ping 事件。 |
| [轮换 Webhook 签名密钥](/api-reference/webhooks/rotate-signing-secret) | `POST``/v1beta/webhooks/{id}:rotateSigningSecret` 为 Webhook 生成新的签名密钥。 |
| [列出 Webhook](/api-reference/webhooks/list-webhooks) | `GET``/v1beta/webhooks` 列出所有 Webhook。 |
| [获取 Webhook](/api-reference/webhooks/get-webhook) | `GET``/v1beta/webhooks/{id}` 获取指定的 Webhook。 |
| [更新 Webhook](/api-reference/webhooks/update-webhook) | `PATCH``/v1beta/webhooks/{id}` 更新现有的 Webhook。 |
| [删除 Webhook](/api-reference/webhooks/delete-webhook) | `DELETE``/v1beta/webhooks/{id}` 删除 Webhook。 |


## 资源

### Webhook

一个 Webhook 资源。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `uri` | `string` | 是 | Webhook 事件将发送到的 URI。 |
| `subscribed_events` | `string array` | 是 | Webhook 订阅的事件。可用事件： - batch.succeeded - batch.expired - batch.failed - interaction.requires_action - interaction.completed - interaction.failed - video.generated |
| `name` | `string` | 否 | 可选。用户提供的 Webhook 名称。 |
| `create_time` | `string` | 否 | 仅用于输出。Webhook 的创建时间戳。 |
| `update_time` | `string` | 否 | 仅用于输出。Webhook 的最后更新时间戳。 |
| `signing_secrets` | `SigningSecret array` | 否 | 仅用于输出。与此 Webhook 关联的签名密钥。 |
| `signing_secrets.truncated_secret` | `string` | 否 | 仅用于输出。签名密钥的截断版本。 |
| `signing_secrets.expire_time` | `string` | 否 | 仅用于输出。签名密钥的过期日期。 |
| `state` | `string enum` | 否 | 仅用于输出。Webhook 的状态。可选值： `enabled`：Webhook 已启用。 `disabled`：Webhook 已被用户禁用。 `disabled_due_to_failed_deliveries`：Webhook 因投递失败而被禁用。 |
| `new_signing_secret` | `string` | 否 | 仅用于输出。Webhook 的新签名密钥。仅在创建时填充。 |
| `id` | `string` | 否 | 仅用于输出。Webhook 的 ID。 |
