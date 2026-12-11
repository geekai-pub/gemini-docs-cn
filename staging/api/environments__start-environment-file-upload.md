---
title: 开始上传环境文件
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`PUT` `https://generativelanguage.googleapis.com/upload/v1beta/environments/{environment}/files/{path}`

Starts a resumable upload session for a file in an environment workspace.
Upload the file bytes to the URL returned in the `X-Goog-Upload-URL`
response header, using the resumable upload protocol.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `X-Goog-Upload-Command` | `string` | 是 | Command that starts the resumable upload session. Default: `start` |
| `X-Goog-Upload-Header-Content-Length` | `integer` | 是 | Total number of file bytes that will be uploaded to the session URL. |
| `X-Goog-Upload-Header-Content-Type` | `string` | 是 | MIME type of the file that will be uploaded to the session URL. |
| `X-Goog-Upload-Protocol` | `string` | 是 | Resumable upload protocol selector. Default: `resumable` |
| `extract` | `boolean` | 否 | Optional. If true, treats the uploaded file as a tar/tar.gz archive and unpacks it into `path`. |
| `overwrite` | `boolean` | 否 | Optional. Whether to overwrite the destination file if it already exists. |


**Example request** 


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


## Response  

Empty response.
