---
title: 创建环境
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/environments`

Creates an environment.


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | Network configuration for the environment. **Possible Types:** |
| `network.allowlist` | `EgressRule array` or `string enum` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. **Possible Types:** |
| `network.allowlist.domain` | `string` | 是 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `network.allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `network.allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |
| `sources` | `Source array` | 否 | Sources to be mounted into the environment. |
| `sources.type` | `string enum` | 否 | 可选值： `gcs`: A Cloud Storage bucket. `inline`: Inline content. `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `sources.source` | `string` | 否 | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `sources.target` | `string` | 否 | Where the source should appear in the environment. |
| `sources.content` | `string` | 否 | The inline content if `type` is `INLINE`. |
| `sources.encoding` | `string` | 否 | Optional encoding for inline content (e.g. `base64`). |
| `env` | `object` or `string` | 否 | Environment variables to set in the sandbox environment. **Possible Types:** |
| `mode` | `string enum` | 否 | The compute lifecycle mode for this environment. 可选值： `on_demand`: The compute lifecycle mode for this environment. `self_hosted`: The compute lifecycle mode for this environment. |
| `custom_config` | `object` | 否 | Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`. |
| `from_environment` | `string` | 否 | Optional. The source environment to copy/fork from. Format: `environments/{environment_id}` or `{environment_id}`. When specified, `sources` and `env` must be empty. |
| `system_instruction` | `string` | 否 | Optional. System instruction applied to interactions running in this environment. Only supported for `SELF_HOSTED` environments, where it is recommended. |


**Example request** 


:::tabs

@tab Create

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/environments \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "sources": [{
      "type": "inline",
      "target": "main.py",
      "content": "print(\"Hello, World!\")"
    }]
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
environment = client.environments.create(
    sources=[{
        "type": "inline",
        "target": "main.py",
        "content": "print('Hello, World!')",
    }]
)
print(environment.id)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const environment = await ai.environments.create({
  sources: [
    {
      type: 'inline',
      target: 'main.py',
      content: "print('Hello, World!')",
    },
  ],
});
if (!environment.id) {
  throw new Error('Environment creation failed: ID is undefined');
}
console.log(environment.id);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.CreateEnvironmentRequest;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
CreateEnvironmentRequest request =
    CreateEnvironmentRequest.builder()
        .sources(
            List.of(
                Source.builder()
                    .type(SourceType.INLINE)
                    .target("main.py")
                    .content("print('Hello, World!')")
                    .build()))
        .build();
com.google.genai.gaos.models.environments.Environment environment =
    client.environments.createEnvironment(request).environment().orElseThrow();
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
    gaos_environments "google.golang.org/genai/interactions/models/environments"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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

    req := operations.CreateEnvironmentRequest{
        Body: gaos_environments.CreateEnvironmentRequest{
            Sources: []gaos_interactions.Source{
                {
                    Type:    genai.Ptr(gaos_interactions.SourceTypeInline),
                    Target:  genai.Ptr("main.py"),
                    Content: genai.Ptr("print('Hello, World!')"),
                },
            },
        },
    }

    res, err := client.Environments.CreateEnvironment(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Environment != nil && res.Environment.ID != "" {
        fmt.Println(res.Environment.ID)

    }
}
```

:::

@tab Copy

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/environments \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "from_environment": "environments/env_abc123"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


environment = client.environments.create(
    from_environment=source_env.id,
)
print(environment.id)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


const environment = await ai.environments.create({
  from_environment: sourceEnv.id,
});
if (!environment.id) {
  throw new Error('Environment creation failed: ID is undefined');
}
console.log(environment.id);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.CreateEnvironmentRequest;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


CreateEnvironmentRequest request =
    CreateEnvironmentRequest.builder().fromEnvironment(sourceEnvId).build();
com.google.genai.gaos.models.environments.Environment environment =
    client.environments.createEnvironment(request).environment().orElseThrow();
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
    gaos_environments "google.golang.org/genai/interactions/models/environments"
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


    res, err := client.Environments.CreateEnvironment(ctx, operations.CreateEnvironmentRequest{
        Body: gaos_environments.CreateEnvironmentRequest{
            FromEnvironment: genai.Ptr(sourceEnvID),
        },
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

:::


## Response  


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
