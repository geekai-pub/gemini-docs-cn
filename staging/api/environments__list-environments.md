---
title: 列出环境
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/environments`

Lists environments.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `mode` | `string enum` | 否 | Optional. Filter environments by compute lifecycle mode. 可选值： `on_demand` `self_hosted` |
| `page_size` | `integer` | 否 | Optional. Maximum number of environments to return. If unspecified, defaults to 50. Maximum is 1000. |
| `page_token` | `string` | 否 | Optional. Pagination token. |


**Example request** 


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


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `environments` | [`Environment`](/api-reference/environments/list-environments#Resource:Environment) `array` | 否 | Environments belonging to the provided project. |
| `next_page_token` | `string` | 否 | Pagination token. |


## Resources  

### Environment  

An execution environment for an agent.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Output only. The ID of the environment. |
| `sources` | `Source array` | 否 | Sources to be mounted into the environment. |
| `sources.type` | `string enum` | 否 | 可选值： `gcs`: A Cloud Storage bucket. `inline`: Inline content. `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `sources.source` | `string` | 否 | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `sources.target` | `string` | 否 | Where the source should appear in the environment. |
| `sources.content` | `string` | 否 | The inline content if `type` is `INLINE`. |
| `sources.encoding` | `string` | 否 | Optional encoding for inline content (e.g. `base64`). |
| `created` | `string` | 否 | Output only. The time at which the environment was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `updated` | `string` | 否 | Output only. The time at which the environment was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `last_accessed` | `string` | 否 | Output only. The time at which the environment was last accessed in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `status` | `string enum` | 否 | Output only. The status of the environment container. 可选值： `active`: Output only. The status of the environment container. `expired`: Output only. The status of the environment container. |
| `network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | Network configuration for the environment. **Possible Types:** |
| `network.allowlist` | `EgressRule array` or `string enum` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. **Possible Types:** |
| `network.allowlist.domain` | `string` | 是 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `network.allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `network.allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |
| `file_count` | `string` | 否 | Output only. The number of files in the environment, output only. |
| `size_bytes` | `string` | 否 | Output only. The total size of the environment files in bytes, output only. |
| `mode` | `string enum` | 否 | Output only. The compute lifecycle mode for this environment. 可选值： `on_demand`: Output only. The compute lifecycle mode for this environment. `self_hosted`: Output only. The compute lifecycle mode for this environment. |
| `custom_config` | `object` | 否 | Output only. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only populated for `self_hosted` environments when configured. |
| `environment_key` | `string` | 否 | Output only. Secret token generated upon environment creation for self_hosted environments. Used by the self-hosted sandbox daemon to authenticate polling and streaming requests. Only returned when the environment is created; omitted when getting or listing environments later. |
