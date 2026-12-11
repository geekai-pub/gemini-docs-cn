---
title: 取消批处理任务
description: 
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/batches/{generateContentBatch}:cancel`

Starts asynchronous cancellation on a long-running operation. The server
makes a best effort to cancel the operation, but success is not
guaranteed. If the server doesn't support this method, it returns
`google.rpc.Code.UNIMPLEMENTED`. Clients can use
Operations.GetOperation or
other methods to check whether the cancellation succeeded or whether the
operation completed despite cancellation. On successful cancellation,
the operation is not deleted; instead, it becomes an operation with
an Operation.error value with a google.rpc.Status.code of `1`,
corresponding to `Code.CANCELLED`.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `generateContentBatch` | `string` | 是 | The batch ID. Forms the resource name `batches/{generateContentBatch}`. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/batches/$BATCH_ID:cancel" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  
