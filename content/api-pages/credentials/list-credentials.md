---
title: 列出凭证
description: 列出当前项目中的所有凭证资源，支持分页。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段，端点位于 `/v1beta/` 下。
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/credentials`

列出凭证。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `page_size` | `integer` | 否 | 可选。要返回的凭证数量上限。 |
| `page_token` | `string` | 否 | 可选。分页令牌。 |


**请求示例** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/credentials" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `credentials` | [`Credential`](/api-reference/credentials/list-credentials#Resource:Credential) `array` | 否 | — |
| `next_page_token` | `string` | 否 | — |


**响应示例** 

```json
{
  "credentials": [
    {
      "id": "string",
      "type": "bearer_token",
      "status": "active",
      "create_time": "string",
      "update_time": "string"
    }
  ],
  "next_page_token": "string"
}
```


## 资源 


### Credential  

存储在 Secret Manager 中、由服务端管理的凭证资源。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅输出。标识符。凭证的唯一标识符。 |
| `type` | `string enum` | 是 | 仅输出。凭证类型。 可选值： `bearer_token`：作为请求头注入的静态令牌，没有刷新逻辑。 `oauth2`：使用存储的刷新令牌自动刷新过期的访问令牌。 `environment_variable`：注入到沙箱容器中的环境变量。 |
| `status` | `string enum` | 否 | 仅输出。凭证的当前状态。 可选值： `active`：凭证处于活跃状态，可正常使用。 `revoked`：凭证已被撤销，不再有效。 |
| `create_time` | `string` | 否 | 仅输出。凭证的创建时间戳。 |
| `update_time` | `string` | 否 | 仅输出。凭证的最后更新时间戳。 |
