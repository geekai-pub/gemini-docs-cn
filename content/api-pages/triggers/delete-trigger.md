---
title: 删除触发器
description: 删除指定的触发器。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段，端点位于 `/v1beta/` 下。
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/triggers/{id}`

删除触发器。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 触发器的资源名称。 |


**请求示例** 


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/triggers/$TRIGGER_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应  
