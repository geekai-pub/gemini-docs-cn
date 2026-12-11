---
title: API 版本
description: 概览 Gemini API 的 v1 与 v1beta 两个版本在能力、功能支持与 SDK 配置方式上的差异。
updated: 2026-12-11
---

本文从较高层面概述 Gemini API 的 `v1` 与 `v1beta` 两个版本之间的差异。

* **v1**：API 的稳定版本。稳定版本中的功能在该大版本的生命周期内得到完全支持。如果出现破坏性变更，将会创建新的 API 大版本，而现有版本会在合理的期限之后被弃用。非破坏性变更可能在不更改大版本的前提下引入。**Interactions API** 及其核心功能在 `v1` 中已正式可用。
* **v1beta**：该版本包含正在积极开发的早期功能与能力。虽然 `v1beta` 中的功能在我们根据反馈对其进行完善的过程中可能会发生变化，但它让你能够在新能力晋升为稳定版之前先行试用。


:::warning
**最新的 SDK 默认使用 `v1`。** 从 2026 年 11 月的大版本发布开始，Google Gen AI SDK 会在你未设置版本时调用 `v1`。更早的版本默认使用 `v1beta`。如果你升级后使用了[下表中](/api-reference/api-versions#feature-support)任何仅限 `v1beta` 的功能（例如 Live API、显式上下文缓存或托管智能体），这些调用都会失败，直到你把 API 版本设置为 `v1beta`。参见[在 SDK 中配置 API 版本](/api-reference/api-versions#configure-api-version)。
:::


## 能力与功能支持

下表详细列出了各项能力在 `v1`（GA）与 `v1beta`（Beta）中的可用情况。除非另有说明，核心 API 能力与工具同时适用于 Interactions API 和 `generateContent`：


:::note
大多数模型在 `v1` 与 `v1beta` 中均受支持。依赖仅限 `v1beta` 功能的模型可能无法在 `v1` 上使用。详情请参阅[模型卡片](/docs/models)。本表跟踪各项功能在 `v1` 与 `v1beta` **API 版本**中的可用性（端点路由与 schema 参数）。
:::


| 功能 | v1 | v1beta |
| :--- | :---: | :---: |
| **核心 API 能力** |  |  |
| [Interactions API](/docs/get-started) | 支持| 支持 |
| [函数调用（Function Calling）](/docs/function-calling) | 支持| 支持 |
| 媒体处理选项：[文档](/docs/document-processing#customize-document-processing)、[音频](/docs/audio#clipping-intervals)、[视频](/docs/video-understanding#customize-video-processing) | 支持| 支持 |
| [结构化输出](/docs/structured-output) | 支持| 支持 |
| [思考 / 推理](/docs/thinking) | 支持| 支持 |
| [系统指令](/docs/text-generation#system-instructions) | 支持| 支持 |
| [音频输出（Speech Config）](/docs/speech-generation) |  | 支持 |
| [音频转录（Transcription Config）](/docs/transcribe) |  | 支持 |
| [服务层级（Priority / Flex）](/docs/optimization#inference-tiers) | 支持| 支持 |
| **工具** |  |  |
| [代码执行工具](/docs/code-execution) | 支持| 支持 |
| [Google 搜索 Grounding](/docs/google-search) | 支持| 支持 |
| [Google 地图 Grounding](/docs/maps-grounding) | 支持| 支持 |
| [URL Context 工具](/docs/url-context) | 支持| 支持 |
| [File Search 工具](/docs/file-search) | 支持| 支持 |
| [Computer Use 工具](/docs/computer-use) | 支持| 支持 |
| [MCP Servers 工具](/docs/function-calling#mcp) | 支持| 支持 |
| **实时 API** |  |  |
| [Live API（WebSockets）](/docs/live-api) |  | 支持 |
| [Live Music API](/docs/realtime-music-generation)（[已弃用](/docs/deprecations#lyria-preview-models)，将于 2026 年 12 月 15 日关停） |  | 支持 |
| [临时令牌（Live API）](/docs/live-api/ephemeral-tokens) |  | 支持 |
| **平台 API** |  |  |
| [Models API](/docs/models) | 支持| 支持 |
| [Files 服务路由](/docs/files) | 支持| 支持 |
| [File Search Stores 路由](/docs/file-search#file-search-stores) | 支持| 支持 |
| [Agents API](/docs/agents) |  | 支持 |
| [Webhooks API](/docs/webhooks) | 支持| 支持 |
| [显式上下文缓存](/docs/caching?generate-content=true#explicit-caching) |  | 支持 |

## 在 SDK 中配置 API 版本

最新的 Gemini API SDK 默认使用 `v1`。较早的 SDK 版本默认使用 `v1beta`。如需使用仅限 `v1beta` 的功能，请按下述代码示例显式设置 API 版本。你也可以设置 `GOOGLE_GENAI_API_VERSION` 环境变量（例如 `GOOGLE_GENAI_API_VERSION=v1beta`）。代码中设置的版本优先于环境变量。


:::note
与最新的 Google GenAI SDK 不同，[Gemini API CLI](/docs/cli)（`gemini-api`）默认使用 **`v1beta`**。可通过 `--api-version` 或 `GEMINI_API_VERSION` 覆盖。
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
