---
title: 删除环境
description: 删除指定 ID 的环境及其运行资源。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段。端点位于 `/v1beta/` 下。
:::

`DELETE` `https://generativelanguage.googleapis.com/v1beta/environments/{id}`

删除一个环境。

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 构成资源 `name` 的资源 ID 片段。它按照 https://google.aip.dev/122 的说明，在其父集合内标识该资源。 |

**请求示例**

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

## 响应
