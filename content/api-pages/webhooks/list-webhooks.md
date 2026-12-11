---
title: 列出 Webhook
description: 列出当前项目中的所有 Webhook，支持分页。
updated: 2026-12-11
---

:::note
你正在查看 Webhooks API 的 Beta 版本。端点位于 `/v1beta/` 下。稳定的 [v1 版本](/api-reference/webhooks/list-webhooks?api-version=v1)同样可用。
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/webhooks`

列出所有 Webhook。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `page_size` | `integer` | 否 | 可选。要返回的 Webhook 数量上限。服务返回的数量可能少于该值。若未指定，最多返回 50 个 Webhook，最大值为 1000。 |
| `page_token` | `string` | 否 | 可选。分页令牌，取自先前一次列出 Webhook 的调用。提供该令牌可获取后续页面。 |


**请求示例** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/webhooks" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `webhooks` | [`Webhook`](/api-reference/webhooks/list-webhooks#Resource:Webhook) `array` | 否 | Webhook 列表。 |
| `next_page_token` | `string` | 否 | 分页令牌，可作为 `page_token` 发送以获取下一页。若省略此字段，则没有后续页面。 |


**响应示例** 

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


## 资源 


### Webhook  

Webhook 资源。

**属性：**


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
| `state` | `string enum` | 否 | 仅输出。Webhook 的状态。 可选值： `enabled`：Webhook 已启用。 `disabled`：Webhook 已被用户停用。 `disabled_due_to_failed_deliveries`：Webhook 因投递失败而被停用。 |
| `new_signing_secret` | `string` | 否 | 仅输出。Webhook 的新签名密钥。仅在创建时填充。 |
| `id` | `string` | 否 | 仅输出。Webhook 的 ID。 |
