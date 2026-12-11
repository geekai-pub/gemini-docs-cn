---
title: 删除批处理任务
description: 删除批处理任务：`DELETE /v1beta/batches/{generateContentBatch}` 的参数与调用示例的中文说明。
updated: 2026-12-11
---

`DELETE` `https://generativelanguage.googleapis.com/v1beta/batches/{generateContentBatch}`

删除一个长时间运行的操作（long-running operation）。此方法表示客户端已不再关心该操作的结果，但并不会取消该操作。如果服务器不支持此方法，则返回 `google.rpc.Code.UNIMPLEMENTED`。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `generateContentBatch` | `string` | 是 | 批处理任务 ID。用于构成资源名 `batches/{generateContentBatch}`。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/batches/$BATCH_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应
