---
title: 获取凭证
description: 获取凭证：`GET /v1beta/credentials/{id}` 的参数与响应字段中文说明。
updated: 2026-12-11
---

:::note
该 API 处于 Beta 阶段，端点位于 `/v1beta/` 下。
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/credentials/{id}`

按 ID 获取凭证。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 构成资源 `name` 的 Resource ID 片段。它用于在其父级集合内标识该资源，详见 https://google.aip.dev/122。 |


**请求示例**


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/credentials/$CREDENTIAL_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅输出。标识符。该凭证的唯一标识符。 |
| `type` | `string enum` | 是 | 仅输出。凭证的类型。可选值： `bearer_token`：以请求头形式注入的静态 token，没有刷新逻辑。 `oauth2`：使用已存储的刷新 token 自动刷新过期的访问 token。 `environment_variable`：注入到沙箱容器的环境变量。 |
| `status` | `string enum` | 否 | 仅输出。凭证的当前状态。可选值： `active`：凭证有效且可用于调用。 `revoked`：凭证已被撤销，不再有效。 |
| `create_time` | `string` | 否 | 仅输出。凭证创建时的时间戳。 |
| `update_time` | `string` | 否 | 仅输出。凭证最后更新时的时间戳。 |


**响应示例**

```json
{
  "id": "string",
  "type": "bearer_token",
  "status": "active",
  "create_time": "string",
  "update_time": "string"
}
```
