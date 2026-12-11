---
title: 删除语音
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/voices/{voicesId}`

Deletes a custom stored voice (`store = true`) by resource name.
Prebuilt catalog voices (`VOICE_TYPE_PREBUILT`) cannot be deleted.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `voicesId` | `string` | 是 | The resource name of the custom stored voice to delete (for example, `voices/voice_abc123def456`). |


**Example request** 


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


## Response  
