---
title: 获取批处理任务
description: 获取批处理任务：`GET /v1beta/batches/{generateContentBatch}` 的参数、响应字段与调用示例的中文说明。
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/batches/{generateContentBatch}`

获取某个长时间运行操作（long-running operation）的最新状态。客户端可以按照 API 服务建议的时间间隔，使用此方法轮询操作结果。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `generateContentBatch` | `string` | 是 | 批处理任务 ID。用于构成资源名 `batches/{generateContentBatch}`。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/batches/$BATCH_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `error` | `Status` | 否 | 操作失败或取消时的错误结果。 |
| `error.code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `error.message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化，并通过 google.rpc.Status.details 字段传递，或者由客户端进行本地化。 |
| `error.details` | `object array` | 否 | 携带错误详情的一组消息。API 可以使用一组通用的消息类型。 |
| `response` | `object` | 否 | 操作正常且成功的响应。如果原始方法在成功时不返回任何数据（例如 `Delete`），则响应为 `google.protobuf.Empty`。如果原始方法是标准的 `Get`/`Create`/`Update`，则响应应为相应资源。对于其他方法，响应类型应为 `XxxResponse`，其中 `Xxx` 是原始方法名。例如，若原始方法名为 `TakeSnapshot()`，则推断的响应类型为 `TakeSnapshotResponse`。 |
| `name` | `string` | 否 | 由服务器分配的名称，仅在最初返回它的同一服务内唯一。如果使用默认的 HTTP 映射，`name` 应为以 `operations/{unique_id}` 结尾的资源名。 |
| `metadata` | `object` | 否 | 与该操作关联的服务专属元数据。它通常包含进度信息以及创建时间等通用元数据。某些服务可能不提供此类元数据。任何返回长时间运行操作的方法都应记录其元数据类型（如果有）。 |
| `done` | `boolean` | 否 | 如果该值为 `false`，表示操作仍在进行中。如果为 `true`，表示操作已完成，此时 `error` 或 `response` 之一可用。 |


**示例响应**

```json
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
```
