---
title: 删除语音
description: 删除语音：`DELETE /v1beta/voices/{voicesId}` 的参数与多语言调用示例的中文说明。
updated: 2026-12-11
---

:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/voices/{voicesId}`

按资源名删除一个自定义的已存储语音（`store = true`）。预置的目录语音（`VOICE_TYPE_PREBUILT`）无法被删除。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `voicesId` | `string` | 是 | 要删除的自定义已存储语音的资源名（例如 `voices/voice_abc123def456`）。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X DELETE https://generativelanguage.googleapis.com/v1beta/voices/voice_abc123 \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
client.voices.delete(id="voice_abc123")
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
await ai.voices.delete('voice_abc123');
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }

    _, err = client.Voices.Delete(ctx, operations.DeleteVoiceRequest{
        ID: "voice_abc123",
    })
    if err != nil {
        log.Fatal(err)
    }
}
```

:::


## 响应
