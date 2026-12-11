---
title: 开始上传环境文件
description: 为环境工作区中的文件启动可续传上传会话，并通过上传 URL 写入文件字节。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段。端点位于 `/v1beta/` 下。
:::

`PUT` `https://generativelanguage.googleapis.com/upload/v1beta/environments/{environment}/files/{path}`

为环境工作区中的文件启动可续传上传会话。请使用可续传上传协议，将文件字节上传到响应头 `X-Goog-Upload-URL` 返回的 URL。

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `X-Goog-Upload-Command` | `string` | 是 | 用于启动可续传上传会话的命令。默认值：`start` |
| `X-Goog-Upload-Header-Content-Length` | `integer` | 是 | 将要上传到会话 URL 的文件总字节数。 |
| `X-Goog-Upload-Header-Content-Type` | `string` | 是 | 将要上传到会话 URL 的文件的 MIME 类型。 |
| `X-Goog-Upload-Protocol` | `string` | 是 | 可续传上传协议选择器。默认值：`resumable` |
| `extract` | `boolean` | 否 | 可选。若为 true，则将上传的文件视为 tar/tar.gz 归档包，并解压到 `path`。 |
| `overwrite` | `boolean` | 否 | 可选。目标文件已存在时是否覆盖。 |

**请求示例**

:::tabs

@tab REST

```sh
curl -i -X PUT \
  'https://generativelanguage.googleapis.com/upload/v1beta/environments/env_abc123/files/main.py?overwrite=true' \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'X-Goog-Upload-Protocol: resumable' \
  -H 'X-Goog-Upload-Command: start' \
  -H "X-Goog-Upload-Header-Content-Length: $(wc -c < main.py)" \
  -H 'X-Goog-Upload-Header-Content-Type: text/x-python'
```

:::

## 响应

空响应。
