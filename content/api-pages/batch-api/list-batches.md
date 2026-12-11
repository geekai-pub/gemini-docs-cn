---
title: 列出批处理任务
description: 列出批处理任务（batches.list）接口说明：请求参数、响应字段与示例的中文翻译。
updated: 2026-12-11
---


`GET` `https://generativelanguage.googleapis.com/v1beta/batches`

列出请求中与指定过滤条件匹配的操作。
如果服务端不支持该方法，则返回 `UNIMPLEMENTED`。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `filter` | `string` | 否 | 标准的列表过滤条件。 |
| `pageSize` | `integer` | 否 | 标准的列表分页大小。 |
| `pageToken` | `string` | 否 | 标准的列表分页 token。 |
| `returnPartialSuccess` | `boolean` | 否 | 当设为 `true` 时，可达的操作会正常返回，不可达的操作则在 ListOperationsResponse.unreachable 字段中返回。仅当跨集合读取时才可为 `true`，例如当 `parent` 设为 `"projects/example/locations/-"` 时。该字段默认不受支持，除非服务或产品专属文档中另有明确说明，否则设置它会返回 `UNIMPLEMENTED` 错误。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/batches" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `operations` | `Operation array` | 否 | 请求中与指定过滤条件匹配的操作列表。 |
| `operations.error` | `Status` | 否 | 操作失败或被取消时的错误结果。 |
| `operations.error.code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `operations.error.message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化后放在 google.rpc.Status.details 字段中发送，或由客户端自行本地化。 |
| `operations.error.details` | `object array` | 否 | 一组携带错误详情的 message。API 有一套通用的 message 类型可供使用。 |
| `operations.response` | `object` | 否 | 操作正常且成功时的响应。如果原方法在成功时不返回数据（例如 `Delete`），则响应为 `google.protobuf.Empty`。如果原方法是标准的 `Get`/`Create`/`Update`，响应应为该资源。对于其他方法，响应类型应为 `XxxResponse`，其中 `Xxx` 是原方法名。例如，若原方法名为 `TakeSnapshot()`，推断出的响应类型为 `TakeSnapshotResponse`。 |
| `operations.name` | `string` | 否 | 服务端指定的名称，仅在最初返回它的同一服务内唯一。若使用默认的 HTTP 映射，`name` 应为以 `operations/{unique_id}` 结尾的资源名。 |
| `operations.metadata` | `object` | 否 | 与该操作关联的服务专属元数据。它通常包含进度信息以及创建时间等通用元数据。部分服务可能不提供此类元数据。任何返回长时间运行操作的方法都应记录其元数据类型（若有）。 |
| `operations.done` | `boolean` | 否 | 若值为 `false`，表示操作仍在进行中；若为 `true`，表示操作已完成，并且 `error` 或 `response` 之一可用。 |
| `nextPageToken` | `string` | 否 | 标准的 List 下一页 token。 |
| `unreachable` | `string array` | 否 | 无序列表。不可达的资源。当请求设置了 `ListOperationsRequest.return_partial_success` 并跨集合读取时会填写。例如尝试列出所有受支持位置中的全部资源时。 |


**示例响应**

```json
{
  "operations": [
    {
      "error": {
        "code": 0,
        "message": "string",
        "details": [
          {}
        ]
      },
      "response": {},
      "name": "string",
      "metadata": {},
      "done": true
    }
  ],
  "nextPageToken": "string",
  "unreachable": [
    "string"
  ]
}
```
