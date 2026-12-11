---
title: API 版本
description: 
updated: 2026-12-11
---

This document provides a high-level overview of the differences between the `v1`
and `v1beta` versions of the Gemini API.

* **v1**: Stable version of the API. Features in the stable version are
  fully supported over the lifetime of the major version. If there are any
  breaking changes, a new major version of the API will be created and the
  existing version will be deprecated after a reasonable period of time.
  Non-breaking changes may be introduced to the API without changing the
  major version. The **Interactions API** and its core features are
  generally available in `v1`.
* **v1beta**: This version includes early features and capabilities that are
  actively being developed. While features in `v1beta` may be subject to
  changes as we refine them based on feedback, it lets you try new
  capabilities before they are promoted to stable.


:::warning
**The latest SDKs default to `v1`.** Starting with the November 2026 major
releases, the Google Gen AI SDKs call `v1` unless you set a version. Earlier
releases defaulted to `v1beta`. If you upgrade and use any `v1beta`-only feature in the
[table below](/api-reference/api-versions#feature-support), such as the Live API, explicit context
caching, or managed agents, those calls fail until you set the API version to
`v1beta`. See [Configure API version in an SDK](/api-reference/api-versions#configure-api-version).
:::


## Capability and feature support  

The following table details the availability of capabilities across `v1` (GA)
and `v1beta` (Beta). Core API capabilities and tools apply to both
the Interactions API and `generateContent` unless specified otherwise:


:::note
Most models are supported in both `v1` and `v1beta`. Models that depend on
`v1beta`-only features may not be available on `v1`. Refer to the
[model cards](/docs/models) for details. This table tracks the availability of
features across the `v1` and `v1beta` **API versions** (endpoint routes and
schema parameters).
:::


| Feature | v1 | v1beta |
| :--- | :---: | :---: |
| **Core API capabilities** |  |  |
| [Interactions API](/docs/get-started) | 支持| 支持 |
| [Function Calling](/docs/function-calling) | 支持| 支持 |
| Media Processing Options: [documents](/docs/document-processing#customize-document-processing), [audio](/docs/audio#clipping-intervals), [video](/docs/video-understanding#customize-video-processing) | 支持| 支持 |
| [Structured Output](/docs/structured-output) | 支持| 支持 |
| [Thinking / Reasoning](/docs/thinking) | 支持| 支持 |
| [System Instructions](/docs/text-generation#system-instructions) | 支持| 支持 |
| [Audio Output (Speech Config)](/docs/speech-generation) |  | 支持 |
| [Audio Transcription (Transcription Config)](/docs/transcribe) |  | 支持 |
| [Service Tier (Priority / Flex)](/docs/optimization#inference-tiers) | 支持| 支持 |
| **Tools** |  |  |
| [Code Execution Tool](/docs/code-execution) | 支持| 支持 |
| [Google Search Grounding](/docs/google-search) | 支持| 支持 |
| [Google Maps Grounding](/docs/maps-grounding) | 支持| 支持 |
| [URL Context Tool](/docs/url-context) | 支持| 支持 |
| [File Search Tool](/docs/file-search) | 支持| 支持 |
| [Computer Use Tool](/docs/computer-use) | 支持| 支持 |
| [MCP Servers Tool](/docs/function-calling#mcp) | 支持| 支持 |
| **Realtime APIs** |  |  |
| [Live API (WebSockets)](/docs/live-api) |  | 支持 |
| [Live Music API](/docs/realtime-music-generation) ([Deprecated](/docs/deprecations#lyria-preview-models), shuts down on December 15, 2026) |  | 支持 |
| [Ephemeral Tokens (Live API)](/docs/live-api/ephemeral-tokens) |  | 支持 |
| **Platform APIs** |  |  |
| [Models API](/docs/models) | 支持| 支持 |
| [Files Service Route](/docs/files) | 支持| 支持 |
| [File Search Stores Route](/docs/file-search#file-search-stores) | 支持| 支持 |
| [Agents API](/docs/agents) |  | 支持 |
| [Webhooks API](/docs/webhooks) | 支持| 支持 |
| [Explicit Context Caching](/docs/caching?generate-content=true#explicit-caching) |  | 支持 |

## Configure API version in an SDK  

The latest Gemini API SDKs default to `v1`. Earlier SDK releases defaulted to
`v1beta`. To use `v1beta`-only features, set the API version explicitly, as
shown in the following code samples. You can also set the
`GOOGLE_GENAI_API_VERSION` environment variable (for example,
`GOOGLE_GENAI_API_VERSION=v1beta`). A version set in code takes precedence
over the environment variable.


:::note
Unlike the latest Google GenAI SDKs, the [Gemini API CLI](/docs/cli)
(`gemini-api`) defaults to **`v1beta`**. Override it with `--api-version` or
`GEMINI_API_VERSION`.
:::


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain how AI works",
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  httpOptions: { apiVersion: "v1beta" },
});

async function main() {
  const interaction = await ai.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Explain how AI works",
  });
  console.log(interaction.output_text);
}

await main();
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Explain how AI works"
  }'
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.HttpOptions;

Client client = Client.builder()
    .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
    .build();

CreateModelInteraction req = CreateModelInteraction.builder()
    .model(Model.of("gemini-3.6-flash"))
    .input(InteractionsInput.of("Explain how AI works"))
    .build();
var interaction = client.interactions.create(CreateInteractionRequestBody.of(req)).interaction().get();
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{
            APIVersion: "v1beta",
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-3.6-flash"),
            Input: interactions.NewInteractionsInput("Explain how AI works"),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::
