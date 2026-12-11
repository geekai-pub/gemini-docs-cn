---
title: 删除批处理任务
description: 
updated: 2026-12-11
---

`DELETE` `https://generativelanguage.googleapis.com/v1beta/batches/{generateContentBatch}`

Deletes a long-running operation. This method indicates that the client is
no longer interested in the operation result. It does not cancel the
operation. If the server doesn't support this method, it returns
`google.rpc.Code.UNIMPLEMENTED`.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `generateContentBatch` | `string` | 是 | The batch ID. Forms the resource name `batches/{generateContentBatch}`. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/batches/$BATCH_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  
