---
title: 列出环境
description: 列出指定项目下的全部环境：说明过滤与分页参数、响应字段以及 Environment 资源的属性。
updated: 2026-12-11
---

:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/environments`

列出环境。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `mode` | `string enum` | 否 | 可选。按计算生命周期模式过滤环境。可选值： `on_demand` `self_hosted` |
| `page_size` | `integer` | 否 | 可选。要返回的环境数量上限。未指定时默认 50，最大为 1000。 |
| `page_token` | `string` | 否 | 可选。分页令牌。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET https://generativelanguage.googleapis.com/v1beta/environments \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.environments.list()
for environment in response.environments or []:
  print(environment.id)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.environments.list();
for (const env of response.environments ?? []) {
  console.log(env.id);
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.gaos.models.operations.ListEnvironmentsResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
ListEnvironmentsResponse response = client.environments.listEnvironmentsDirect();
for (com.google.genai.gaos.models.environments.Environment env :
    response.listEnvironmentsResponse().flatMap(res -> res.environments()).orElse(List.of())) {
  System.out.println(env.id().orElse(""));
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

    res, err := client.Environments.ListEnvironments(ctx, operations.ListEnvironmentsRequest{})
    if err != nil {
        log.Fatal(err)
    }

    if res.ListEnvironmentsResponse != nil {
        for _, env := range res.ListEnvironmentsResponse.Environments {
            if env.ID != "" {
                fmt.Println(env.ID)
            }
        }
    }
}
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `environments` | [`Environment`](/api-reference/environments/list-environments#Resource:Environment) `array` | 否 | 属于所提供项目的环境。 |
| `next_page_token` | `string` | 否 | 分页令牌。 |


## 资源


### Environment


一个供智能体使用的执行环境。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅用于输出。该环境的 ID。 |
| `sources` | `Source array` | 否 | 要挂载到该环境中的来源。 |
| `sources.type` | `string enum` | 否 | 可选值： `gcs`：一个 Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：一个通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，这里是 Cloud Storage 路径；对于 GitHub，这里是 GitHub 路径。 |
| `sources.target` | `string` | 否 | 该来源应出现在环境中的位置。 |
| `sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `sources.encoding` | `string` | 否 | 内联内容可选的编码方式（例如 `base64`）。 |
| `created` | `string` | 否 | 仅用于输出。该环境的创建时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `updated` | `string` | 否 | 仅用于输出。该环境最后一次更新的时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `last_accessed` | `string` | 否 | 仅用于输出。该环境最后一次被访问的时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `status` | `string enum` | 否 | 仅用于输出。环境容器的状态。可选值： `active`：仅用于输出。环境容器的状态。 `expired`：仅用于输出。环境容器的状态。 |
| `network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | 该环境的网络配置。**可能的类型：** |
| `network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设置为 `"disabled"` 可阻断所有网络的出站流量。**可能的类型：** |
| `network.allowlist.domain` | `string` | 是 | 允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 允许所有域名。 |
| `network.allowlist.transform` | `object` | 否 | 要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头的值（例如 "Bearer your-token"）。 |
| `network.allowlist.credential` | `string` | 否 | 可选。通过 ID 引用由服务端托管的 Credential 资源。 |
| `file_count` | `string` | 否 | 仅用于输出。该环境中的文件数量，仅用于输出。 |
| `size_bytes` | `string` | 否 | 仅用于输出。环境文件的总大小（字节数），仅用于输出。 |
| `mode` | `string enum` | 否 | 仅用于输出。该环境的计算生命周期模式。可选值： `on_demand`：仅用于输出。该环境的计算生命周期模式。 `self_hosted`：仅用于输出。该环境的计算生命周期模式。 |
| `custom_config` | `object` | 否 | 仅用于输出。由客户自定义的任意 JSON 配置，会透传给自托管环境的轮询器。仅在配置了 `self_hosted` 环境时才会填充。 |
| `environment_key` | `string` | 否 | 仅用于输出。为 self_hosted 环境创建时生成的密钥令牌。自托管沙箱守护进程用它来对轮询和流式请求进行身份认证。仅在创建环境时返回；之后获取或列出环境时会省略。 |
