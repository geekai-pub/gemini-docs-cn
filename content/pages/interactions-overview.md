---
title: Interactions API
description: Interactions API 概览：核心概念、服务端状态管理、数据保留、受支持的模型与智能体、SDK 与限制。
updated: 2026-12-11
---

Interactions API 是我们的新接口，也是使用 Gemini 模型与智能体进行构建的最直接方式。截至 2026 年 6 月，它已正式可用（Generally Available），并且是所有新项目推荐的接口。

虽然现在已被视为旧版，但原有的 [`generateContent`](/docs/text-generation?generate-content=true) API 仍完全受支持。

## 为什么使用 Interactions API？

*   **开箱即用的新能力**：通过 `previous_interaction_id` 提供可选的服务端对话状态、可用于调试与 UI 渲染的可观测执行步骤，以及通过 `background=true` 为长时间运行的任务提供后台执行。

*   **更低成本、更高缓存命中率**：服务端状态管理可在各轮次之间更高效地进行上下文缓存，从而降低多轮对话的 token 成本。

*   **为前沿模型与智能体而构建**：专为思考模型、多步骤工具使用与复杂推理流程而设计——简化智能体应用的构建、调试与编排过程。

*   **模型与智能体共用同一 API**：直接调用 Gemini 模型与 Deep Research、自定义托管智能体等智能体时使用同一个统一接口——无需学习额外的端点或模式。

*   **新功能的发布平台**：今后，核心主线家族之外的新模型与能力，以及新的智能体能力与工具，都将在 Interactions API 上发布。


默认情况下，Interactions API 会存储请求，因此你可以通过 `previous_interaction_id` 利用服务端状态管理功能。你可以通过设置 `store=false` 选择无状态行为。详情参见[数据保留](/docs/interactions-overview#data-storage-retention)一节。

## 快速开始

*   **配置你的编码智能体**：连接 **Gemini Docs MCP** 并安装 `gemini-api-dev` 技能，让你的助手直接访问最新的开发者文档与最佳实践。[配置你的编码智能体 →](/docs/coding-agents)

*   **从 `generateContent` 迁移**：如果你已有现成的集成，请按照[迁移指南](/docs/migrate-to-interactions)过渡到 Interactions API。

*   **上手体验**：从 [Interactions API 快速开始指南](/docs/get-started)开始。

*   **使用 CLI**：使用 [Gemini API CLI](/docs/cli)（`gemini-api`）在终端、shell 脚本或编码智能体子进程中运行 Interactions API。


### 功能指南

通过以下指南探索 Interactions API 的具体能力。你可以在这些页面上使用切换开关在 generateContent 与 Interactions API 之间切换：

*   [文本生成](/docs/text-generation)
*   [图像生成](/docs/image-generation)
*   [图像理解](/docs/image-understanding)
*   [音频理解](/docs/audio)
*   [视频理解](/docs/video-understanding)
*   [文档处理](/docs/document-processing)
*   [函数调用](/docs/function-calling)
*   [结构化输出](/docs/structured-output)
*   [Deep Research 智能体](/docs/deep-research)
*   [Flex 推理](/docs/flex-inference)
*   [Priority 推理](/docs/priority-inference)

## Interactions API 的工作原理

Interactions API 围绕一个核心资源：[**`Interaction`**](/api-reference/interactions-api#Resource:Interaction)。一个 `Interaction` 表示对话或任务中的一个完整轮次。它充当会话记录，以**执行步骤**（execution step）的时间顺序序列包含整个交互历史。这些步骤包括模型思考、服务端或客户端的工具调用与结果（例如 `function_call` 与 `function_result`）以及最终的 `model_output`。存储的资源（通过 `interactions.get` 获取）还包含 `user_input` 步骤以提供完整上下文，而 `interactions.create` 的响应只返回模型生成的步骤。

当你调用 [`interactions.create`](/api-reference/interactions-api/create-interaction) 时，你就是在创建一个新的 `Interaction` 资源：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Tell me a short story about a time-traveling lighthouse."
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

const interaction = await client.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Tell me a short story about a time-traveling lighthouse.",
});

console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("Tell me a short story about a time-traveling lighthouse."))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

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
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("Tell me a short story about a time-traveling lighthouse."),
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

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Tell me a short story about a time-traveling lighthouse."
  }'
```

@tab CLI

```bash
gemini-api generate "Tell me a short story about a time-traveling lighthouse."
```

:::


### 服务端状态管理

你可以在后续调用中使用已完成交互的 `id`，通过 `previous_interaction_id` 参数继续对话。服务器会用该 ID 取回对话历史，让你无需重新发送整个聊天历史：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

# 1. First turn
turn1 = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Hi, my name is Phil."
)

# 2. Second turn (chained using previous_interaction_id)
turn2 = client.interactions.create(
    model="gemini-4-hydrogen",
    input="What is my name?",
    previous_interaction_id=turn1.id
)

print(turn2.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

// 1. First turn
const turn1 = await client.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Hi, my name is Phil.",
});

// 2. Second turn (chained using previous_interaction_id)
const turn2 = await client.interactions.create({
  model: "gemini-4-hydrogen",
  input: "What is my name?",
  previous_interaction_id: turn1.id,
});

console.log(turn2.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = new Client();

// 1. First turn
Interaction turn1 =
    client
        .interactions
        .create(
            CreateInteractionRequestBody.of(
                CreateModelInteraction.builder()
                    .model(Model.of("gemini-4-hydrogen"))
                    .input(InteractionsInput.of("Hi, my name is Phil."))
                    .build()))
        .interaction()
        .get();

// 2. Second turn (chained using previousInteractionId)
Interaction turn2 =
    client
        .interactions
        .create(
            CreateInteractionRequestBody.of(
                CreateModelInteraction.builder()
                    .model(Model.of("gemini-4-hydrogen"))
                    .input(InteractionsInput.of("What is my name?"))
                    .previousInteractionId(turn1.id().get())
                    .build()))
        .interaction()
        .get();

System.out.println(turn2.outputText().orElse(""));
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
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    // 1. First turn
    turn1, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("Hi, my name is Phil."),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    // 2. Second turn (chained using PreviousInteractionID)
    turn2, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:                 interactions.Model("gemini-4-hydrogen"),
            Input:                 interactions.NewInteractionsInput("What is my name?"),
            PreviousInteractionID: turn1.Interaction.ID,
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if turn2.Interaction.OutputText != nil {
        fmt.Println(*turn2.Interaction.OutputText)
    }
}
```

@tab REST

```bash
# Replace PREVIOUS_INTERACTION_ID with the id returned from the first turn
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "What is my name?",
    "previous_interaction_id": "PREVIOUS_INTERACTION_ID"
  }'
```

@tab CLI

```bash
TURN1_ID=$(gemini-api generate "Hi, my name is Phil." --stream=false --jq '.id')
gemini-api generate "What is my name?" --previous-interaction-id "$TURN1_ID"
```

:::


`previous_interaction_id` 参数只保留对话历史（输入与输出）。其他参数是**交互范围（interaction-scoped）**的，只对你当前正在生成的这一次交互生效：

-   `tools`
-   `system_instruction`
-   `generation_config`（包括 `thinking_level`、`temperature` 等）

这意味着如果你希望这些参数生效，就必须在每次新的交互中重新指定它们。服务端状态管理是可选的；你也可以在每个请求中发送完整的对话历史，以无状态模式运行。

### 数据存储与保留

默认情况下，API 会存储所有 Interaction 对象（`store=true`），以便简化服务端状态管理功能（配合 `previous_interaction_id`）、后台执行（使用 `background=true`）与可观测性的使用。

-   **付费层级**：系统会保留交互 **55 天**。
-   **免费层级**：系统会保留交互 **1 天**。

如果你不需要这样做，可以在请求中设置 `store=false`。这一控制与状态管理相互独立：你可以对任何交互选择不存储。但请注意，`store=false` 与[后台执行](/docs/background-execution)不兼容，并且无法在后续轮次中使用 `previous_interaction_id`。

对于付费层级的项目，你可以在 [AI Studio](https://aistudio.google.com/logs) 中配置保留窗口，使日志在 7、14、28 或 55 天后自动标记为从项目存储中删除。较短的保留期可能会影响对历史对话的取回。

你可以随时以编程方式使用 [`delete`](/api-reference/interactions-api/delete-interaction) 方法删除已存储的交互，这需要交互 ID。你也可以在 [AI Studio](https://aistudio.google.com/logs) 中查看并管理已存储的交互日志，包括从项目存储中删除。

保留期到期后，你的数据会被自动删除。

Interactions 对象按照[条款](/docs/terms)处理。

### 在 AI Studio 中查看交互

对于付费层级的项目，API 会存储以 `store=true` 执行的 Interactions API 请求。你可以直接在 [Google AI Studio 的日志页面](https://aistudio.google.com/logs)查看它们。更多内容请参见[日志指南](/docs/logs-datasets)。

## 最佳实践

*   **缓存命中率**：有状态与无状态模式都支持隐式缓存（参见[快速开始](/docs/get-started#4-multi-turn-conversations)）。使用 `previous_interaction_id`（有状态）继续对话，可以让系统更容易对对话历史使用隐式缓存，从而提升性能并降低成本。
*   **混合使用交互**：你可以灵活地在同一对话中混用 Agent 与 Model 交互。例如，可以先用 Deep Research 智能体这样的专用智能体完成初始数据收集，再用标准 Gemini 模型执行总结或重新格式化等后续任务，并通过 `previous_interaction_id` 把这些步骤串联起来。

## 支持的模型与智能体

| 模型名称 | 类型 | 模型 ID |
| :--- | :--- | :--- |
| Gemini 4 Carbon | Model | `gemini-4-carbon` |
| Gemini 4 Neon | Model | `gemini-4-neon` |
| Gemini 4 Hydrogen | Model | `gemini-4-hydrogen` |
| Gemini 3.8 Flash | Model | `gemini-3.8-flash` |
| Gemini 3.6 Flash | Model | `gemini-3.6-flash` |
| Gemini 3.1 Pro Preview | Model | `gemini-3.1-pro-preview` |
| Gemini 3.5 Flash-Lite | Model | `gemini-3.5-flash-lite` |
| Gemini 3.1 Flash-Lite | Model | `gemini-3.1-flash-lite` |
| Gemini 3 Flash Preview | Model | `gemini-3-flash-preview` |
| Gemini 2.5 Flash-lite | Model | `gemini-2.5-flash-lite` |
| Gemini Nano Banana 3 | Model | `gemini-nano-banana-3` |
| Gemini 3 Pro Image | Model | `gemini-3-pro-image` |
| Gemini 3.1 Flash Image | Model | `gemini-3.1-flash-image` |
| Gemini 3.1 Flash TTS Preview | Model | `gemini-3.1-flash-tts-preview` |
| Gemini Transcribe 1 | Model | `gemini-transcribe-1` |
| Gemma 4 31B IT | Model | `gemma-4-31b-it` |
| Gemma 4 26B MoE IT | Model | `gemma-4-26b-a4b-it` |
| Lyria 3.5 | Model | `lyria-3.5` |
| Lyria 3 Clip Preview | Model | `lyria-3-clip-preview` |
| Lyria 3 Pro Preview | Model | `lyria-3-pro-preview` |
| Deep Research Preview | Agent | `deep-research-preview-04-2026` |
| Deep Research Preview | Agent | `deep-research-max-preview-04-2026` |
| Antigravity Preview | Agent | `antigravity-preview-09-2026` |

## SDK

你可以使用最新版本的 Google GenAI SDK 访问 Interactions API。

*   Python 上为 `google-genai` 包，版本 `2.3.0` 及以上。
*   JavaScript 上为 `@google/genai` 包，版本 `2.3.0` 及以上。
*   Go 上为 `google.golang.org/genai` 包。
*   Java 上为 `com.google.genai:google-genai` 包。

你可以在[库](/docs/libraries)页面进一步了解如何安装这些 SDK。

## 限制

*   **远程 MCP**：Gemini 3 尚不支持远程 MCP，此功能即将推出。
*   **多轮模型兼容性**：在同一对话中混用不同模型时（无论有状态还是无状态），后续模型必须支持把前序模型的输出模态作为输入。例如，如果你使用 `gemini-nano-banana-3` 生成了图像，就不能用不接受图像输入的模型（例如纯文本模型或像 Lyria 这样的音乐生成模型）继续该对话。

以下功能在 [`generateContent`](/docs/text-generation?generate-content=true) API 中受支持，但在 Interactions API 中**尚不可用**：

*   **[Batch API](/docs/batch-api)**
*   **[自动函数调用（Python）](/docs/function-calling?example=meeting&generate-content=true#automatic_function_calling_python_only)**
    *   **[显式缓存](/docs/caching)**：注意，Interactions API 中可通过 `previous_interaction_id` 使用服务端隐式缓存。


## 反馈

你的反馈对 Interactions API 的发展至关重要。请在 [Google AI 开发者社区论坛](https://discuss.ai.google.dev/c/gemini-api/4)分享你的想法、报告缺陷或提出功能需求。

## 下一步

*   试用 [Interactions API 快速开始 notebook](https://colab.sandbox.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_interactions_api.ipynb)。
    *   进一步了解 [Gemini Deep Research 智能体](/docs/deep-research)。

*   使用 [Gemini API CLI](/docs/cli) 直接从 shell 调用 API。
