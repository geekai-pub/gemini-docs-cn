---
title: 获取环境
description: 获取环境（environments.get）接口说明：参数、示例与响应字段（来源挂载、网络配置、状态等）的中文翻译。
updated: 2026-12-11
---


:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/environments/{id}`

获取一个环境。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 组成资源 `name` 的资源 ID 片段。它按照 https://google.aip.dev/122 中的说明在父集合内标识该资源。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET https://generativelanguage.googleapis.com/v1beta/environments/env_abc123 \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


environment = client.environments.get(id=created.id)
print(environment.id)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


const environment = await ai.environments.get(created.id);
console.log(environment.id);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


com.google.genai.gaos.models.environments.Environment environment =
    client.environments.getEnvironment(envId).environment().orElseThrow();
System.out.println(environment.id().orElse(""));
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


    res, err := client.Environments.GetEnvironment(ctx, operations.GetEnvironmentRequest{
        ID: envID,
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Environment != nil && res.Environment.ID != "" {
        fmt.Println(res.Environment.ID)
    }
}
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅输出。该环境的 ID。 |
| `sources` | `Source array` | 否 | 要挂载到环境中的来源。 |
| `sources.type` | `string enum` | 否 | 可选值： `gcs`：一个 Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：一个通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，这里是 Cloud Storage 路径；对于 GitHub，这里是 GitHub 路径。 |
| `sources.target` | `string` | 否 | 该来源应出现在环境中的位置。 |
| `sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `sources.encoding` | `string` | 否 | 内联内容可选的编码方式（例如 `base64`）。 |
| `created` | `string` | 否 | 仅输出。该环境的创建时间，使用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `updated` | `string` | 否 | 仅输出。该环境的最后更新时间，使用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `last_accessed` | `string` | 否 | 仅输出。该环境的最后访问时间，使用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `status` | `string enum` | 否 | 仅输出。环境容器的状态。可选值： `active`：仅输出。环境容器的状态。 `expired`：仅输出。环境容器的状态。 |
| `network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | 该环境的网络配置。**可能的类型：** |
| `network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设置为 `"disabled"` 可阻断所有网络的出站流量。**可能的类型：** |
| `network.allowlist.domain` | `string` | 是 | 允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 允许所有域名。 |
| `network.allowlist.transform` | `object` | 否 | 要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头的值（例如 "Bearer your-token"）。 |
| `network.allowlist.credential` | `string` | 否 | 可选。通过 ID 引用由服务端托管的 Credential 资源。 |
| `file_count` | `string` | 否 | 仅输出。该环境中的文件数量，仅输出。 |
| `size_bytes` | `string` | 否 | 仅输出。该环境文件的总大小（字节），仅输出。 |
| `mode` | `string enum` | 否 | 仅输出。该环境的计算生命周期模式。可选值： `on_demand`：仅输出。该环境的计算生命周期模式。 `self_hosted`：仅输出。该环境的计算生命周期模式。 |
| `custom_config` | `object` | 否 | 仅输出。由客户自定义的任意 JSON 配置，会透传给自托管环境的轮询器。仅在配置了 `self_hosted` 环境时才会填写。 |
| `environment_key` | `string` | 否 | 仅输出。创建自托管（self_hosted）环境时生成的安全 token，供自托管沙箱守护进程用于认证轮询与流式请求。仅在创建环境时返回；之后获取或列出环境时不再包含。 |
