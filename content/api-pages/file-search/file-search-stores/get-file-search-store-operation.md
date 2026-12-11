---
title: 获取存储操作状态
description: 获取存储操作状态：轮询 `fileSearchStores/{fileSearchStore}/operations/{operation}` 的操作结果字段说明。
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}/operations/{operation}`

获取长时间运行操作的最新状态。客户端可以按 API 服务建议的间隔轮询该方法的操作结果。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | 文件搜索存储的 ID。构成资源名 `fileSearchStores/{fileSearchStore}`。 |
| `operation` | `string` | 是 | 操作 ID。 |


**请求示例**


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID/operations/$OPERATION_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `error` | `Status` | 否 | 操作在失败或被取消时的错误结果。 |
| `error.code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `error.message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化后通过 google.rpc.Status.details 字段发送，或由客户端进行本地化。 |
| `error.details` | `object array` | 否 | 携带错误详情的消息列表。API 有一组通用的消息类型可供使用。 |
| `response` | `object` | 否 | 操作的正常成功响应。如果原始方法在成功时不返回数据（例如 `Delete`），则响应为 `google.protobuf.Empty`。如果原始方法是标准的 `Get`/`Create`/`Update`，则响应应为对应资源。对于其他方法，响应类型应为 `XxxResponse`，其中 `Xxx` 是原始方法名。例如，如果原始方法名为 `TakeSnapshot()`，则推断出的响应类型为 `TakeSnapshotResponse`。 |
| `name` | `string` | 否 | 由服务器分配的名称，仅在同一服务内唯一（即最初返回该名称的服务）。如果使用默认 HTTP 映射，`name` 应为以 `operations/{unique_id}` 结尾的资源名。 |
| `metadata` | `object` | 否 | 与该操作关联的服务专属元数据。它通常包含进度信息以及创建时间等通用元数据。某些服务可能不提供此类元数据。任何返回长时间运行操作的方法都应记录其元数据类型（若有）。 |
| `done` | `boolean` | 否 | 如果值为 `false`，表示操作仍在进行中；如果为 `true`，表示操作已完成，并且 `error` 或 `response` 之一可用。 |


**响应示例**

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
