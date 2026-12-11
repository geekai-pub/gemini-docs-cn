---
title: 删除交互
description: 
updated: 2026-12-11
---

:::note
You are viewing the beta version of the Interactions API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/interactions-api/delete-interaction?api-version=v1) is also available.
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/interactions/{id}`

Deletes the interaction by id.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `api_version` | `string` | 是 | API version for request routing. |
| `id` | `string` | 是 | The unique identifier of the interaction to delete. |
| `interactionsId` | `string` | 是 | The name of the interaction to delete. |


**Example request** 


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


## Response  

Empty response.
