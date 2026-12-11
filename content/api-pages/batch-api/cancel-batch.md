---
title: 取消批处理任务
description: 取消一个长时间运行的批处理任务：说明尽力取消的语义、返回值与 `POST /v1beta/batches/{generateContentBatch}:cancel` 的参数。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/batches/{generateContentBatch}:cancel`

对一个长时间运行的操作（long-running operation）发起异步取消。服务器会尽力取消该操作，但不保证一定成功。如果服务器不支持此方法，则返回 `google.rpc.Code.UNIMPLEMENTED`。客户端可以使用 Operations.GetOperation 或其他方法来检查取消是否成功，或检查操作是否在取消后仍然完成。取消成功时，该操作不会被删除；而是变成一个带有 Operation.error 值的操作，其 google.rpc.Status.code 为 `1`，对应 `Code.CANCELLED`。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `generateContentBatch` | `string` | 是 | 批处理任务 ID。用于构成资源名 `batches/{generateContentBatch}`。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/batches/$BATCH_ID:cancel" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应
