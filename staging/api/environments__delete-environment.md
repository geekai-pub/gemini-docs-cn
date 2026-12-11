---
title: 删除环境
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`DELETE` `https://generativelanguage.googleapis.com/v1beta/environments/{id}`

Deletes an environment.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Resource ID segment making up resource `name`. It identifies the resource within its parent collection as described in https://google.aip.dev/122. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X DELETE https://generativelanguage.googleapis.com/v1beta/environments/env_abc123 \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


client.environments.delete(id=created.id)
print("Environment deleted successfully.")
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


await ai.environments.delete(created.id);
console.log('Environment deleted successfully.');
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


client.environments.deleteEnvironment(envId);
System.out.println(
    "com.google.genai.gaos.models.environments.Environment deleted successfully.");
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }


    _, err = client.Environments.DeleteEnvironment(ctx, operations.DeleteEnvironmentRequest{
        ID: envID,
    })
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println("Environment deleted successfully.")
}
```

:::


## Response  
