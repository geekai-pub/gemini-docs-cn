---
title: 删除交互
description: 按 ID 删除一个交互（Interaction）：说明 `DELETE /v1beta/interactions/{id}` 的参数、各语言示例以及空的响应体。
updated: 2026-12-11
---

:::note
你正在查看 Interactions API 的 Beta 版本，接口位于 `/v1beta/` 路径下。稳定的 [v1 版本](/api-reference/interactions-api/delete-interaction?api-version=v1)同样可用。
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/interactions/{id}`

按 id 删除该交互。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `api_version` | `string` | 是 | 用于请求路由的 API 版本。 |
| `id` | `string` | 是 | 要删除的交互的唯一标识符。 |
| `interactionsId` | `string` | 是 | 要删除的交互名称。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/interactions/$INTERACTION_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client()


client.interactions.delete(id=created.id)
print("Interaction deleted successfully.")
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});


await ai.interactions.delete(created.id);
console.log('Interaction deleted successfully.');
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Interaction;

Client client = new Client();


client.interactions.delete(interactionId);
System.out.println("Interaction deleted successfully.");
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }


    req := operations.DeleteInteractionRequest{
        ID: interactionID,
    }

    _, err = client.Interactions.Delete(
        ctx,
        req,
    )
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println("Interaction deleted successfully.")
}
```

:::


## 响应


空响应。
