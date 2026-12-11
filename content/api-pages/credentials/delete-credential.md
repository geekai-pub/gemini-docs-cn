---
title: 删除凭证
description: 删除凭证（credentials.delete）接口说明：路径参数与示例请求的中文翻译。
updated: 2026-12-11
---


:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/credentials/{id}`

删除一个凭证。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 组成资源 `name` 的资源 ID 片段。它按照 https://google.aip.dev/122 中的说明在父集合内标识该资源。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/credentials/$CREDENTIAL_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应
