---
title: 获取环境文件列表
description: 从环境快照中获取文件元数据或目录内容，并可借助响应中的下载 URL 下载文件内容。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段。端点位于 `/v1beta/` 下。
:::

`GET` `https://generativelanguage.googleapis.com/v1beta/environments/{environment}/files/{path}`

从环境的快照中获取文件元数据或目录内容。如需下载文件内容，请使用响应中返回的下载 URL。

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `page_size` | `integer` | 否 | 可选。每页返回的条目数上限（用于目录列表）。 |
| `page_token` | `string` | 否 | 可选。用于目录列表的分页令牌。 |
| `recursive` | `boolean` | 否 | 可选。若为 true 且路径是目录，则递归列出所有文件。 |

**请求示例**

:::tabs

@tab 列出文件

:::tabs

@tab REST

```sh
curl -X GET 'https://generativelanguage.googleapis.com/v1beta/environments/env_abc123/files/src' \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


response = client.environments.files.list(
    environment=created.id,
    path="src",
)
for file in response.files or []:
  print(file.name, file.type, file.size_bytes)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


const response = await ai.environments.files.list({
  environment: created.id,
  path: 'src',
});
for (const file of response.files ?? []) {
  console.log(file.name, file.type, file.size_bytes);
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.EnvironmentFile;
import com.google.genai.gaos.models.environments.GetEnvironmentFilesResponse;
import com.google.genai.gaos.models.operations.GetEnvironmentFilesRequest;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


com.google.genai.gaos.models.operations.GetEnvironmentFilesResponse response =
    client
        .environments
        .files()
        .list(GetEnvironmentFilesRequest.builder().environment(envId).path("src").build());
GetEnvironmentFilesResponse filesResponse =
    response.getEnvironmentFilesResponse().orElseThrow();
for (EnvironmentFile file : filesResponse.files().orElse(List.of())) {
  System.out.println(
      file.name().orElse("")
          + " "
          + file.type().map(Object::toString).orElse("")
          + " "
          + file.sizeBytes().orElse(""));
}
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


    res, err := client.Environments.Files.List(ctx, operations.GetEnvironmentFilesRequest{
        Environment: envID,
        Path:        "src",
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.GetEnvironmentFilesResponse != nil {
        for _, file := range res.GetEnvironmentFilesResponse.Files {
            name := ""
            if file.Name != nil {
                name = *file.Name
            }
            fileType := ""
            if file.Type != nil {
                fileType = string(*file.Type)
            }
            var size int64
            if file.SizeBytes != nil {
                size = *file.SizeBytes
            }
            fmt.Println(name, fileType, size)
        }
    }
}
```

:::

@tab 获取文件

:::tabs

@tab REST

```sh
curl -X GET 'https://generativelanguage.googleapis.com/v1beta/environments/env_abc123/files/main.py' \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


response = client.environments.files.get(
    environment=created.id,
    path="main.py",
)
for file in response.files or []:
  print(file.name, file.size_bytes)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


const response = await ai.environments.files.list({
  environment: created.id,
  path: 'main.py',
});
for (const file of response.files ?? []) {
  console.log(file.name, file.size_bytes);
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.EnvironmentFile;
import com.google.genai.gaos.models.environments.GetEnvironmentFilesResponse;
import com.google.genai.gaos.models.operations.GetEnvironmentFilesRequest;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


com.google.genai.gaos.models.operations.GetEnvironmentFilesResponse response =
    client
        .environments
        .files()
        .list(GetEnvironmentFilesRequest.builder().environment(envId).path("main.py").build());
GetEnvironmentFilesResponse filesResponse =
    response.getEnvironmentFilesResponse().orElseThrow();
for (EnvironmentFile file : filesResponse.files().orElse(List.of())) {
  System.out.println(file.name().orElse("") + " " + file.sizeBytes().orElse(""));
}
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


    res, err := client.Environments.Files.List(ctx, operations.GetEnvironmentFilesRequest{
        Environment: envID,
        Path:        "main.py",
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.GetEnvironmentFilesResponse != nil {
        for _, file := range res.GetEnvironmentFilesResponse.Files {
            name := ""
            if file.Name != nil {
                name = *file.Name
            }
            var size int64
            if file.SizeBytes != nil {
                size = *file.SizeBytes
            }
            fmt.Println(name, size)
        }
    }
}
```

:::

@tab 下载文件

:::tabs

@tab REST

```sh
curl -X GET 'https://generativelanguage.googleapis.com/v1beta/environments/env_abc123/files/src/main.py?alt=media' \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  --output main.py
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


content = client.environments.files.download(
    environment=created.id,
    path="src/main.py",
)
print(content.decode("utf-8"))
```

:::

:::

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `files` | `EnvironmentFile array` | 否 | 若请求的路径是目录，则包含该目录的内容。若请求的路径是文件，则包含一个带有该文件元数据的条目。若指定了 alt=media，则此字段为空（内容通过 `blob` 提供）。 |
| `files.name` | `string` | 否 | 仅输出。文件或目录的名称（例如 "main.py" 或 "src"）。 |
| `files.path` | `string` | 否 | 仅输出。环境内的完整相对路径（例如 "workspace/src/main.py"）。 |
| `files.type` | `string enum` | 否 | 仅输出。条目的类型。可选值：`file`：普通文件。`directory`：目录。 |
| `files.size_bytes` | `string` | 否 | 仅输出。文件/目录的大小（字节）。NOLINT |
| `files.mime_type` | `string` | 否 | 仅输出。文件的 MIME 类型（例如 "text/python"、"image/png"）。目录则为空。NOLINT |
| `files.created` | `string` | 否 | 仅输出。文件/目录的创建时间。 |
| `files.modified` | `string` | 否 | 仅输出。文件/目录的修改时间。 |
| `next_page_token` | `string` | 否 | 用于目录列表的分页令牌。NOLINT |
