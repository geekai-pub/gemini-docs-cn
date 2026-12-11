---
title: Gemini 3.5 新特性
description: 回顾 Gemini 3.5 Flash 的模型规格、默认思考级别变更、思考保留、参数更新与提示词最佳实践。
updated: 2026-12-11
---

:::warning
 **已弃用：** Gemini 3.5 Flash
(`gemini-3.5-flash`) 已弃用，并已由
[Gemini 3.6 Flash（`gemini-3.6-flash`）](/docs/whats-new-gemini-3.6)取代。它已不再
能在 Google AI Studio 中选择，发往
`gemini-3.5-flash` 的 API 请求会自动路由到 `gemini-3.6-flash`。请将
模型字符串更新为 `gemini-3.6-flash`（或
[Gemini 3.8 Flash](/docs/latest-model)），并查阅
[Gemini 3.6 Flash 指南](/docs/whats-new-gemini-3.6)。
:::


**Gemini 3.5 Flash**（`gemini-3.5-flash`）是 Gemini 3 系列中的早期 Flash 模型，
现已弃用并自动路由到
[Gemini 3.6 Flash](/docs/whats-new-gemini-3.6)。

本指南保留下来供参考，记录了 Gemini 3.5 Flash 引入的能力以及基线 Gemini 3.x 参数更新。

## 模型概览

| 模型 | 模型 ID | 说明 |
| :--- | :--- | :--- |
| Gemini 3.5 Flash（已弃用） | `gemini-3.5-flash` | 面向智能体和编码任务的早期 Flash 模型。已被 [Gemini 3.6 Flash](/docs/whats-new-gemini-3.6)取代。 |

Gemini 3.5 Flash 支持 1M token 上下文窗口、65k 最大输出 token、思考，以及和 Gemini 3 Flash 相同的一套工具和平台功能，包括[计算机使用](/docs/computer-use)。

完整规格请参阅[模型概览](/docs/models/gemini-3.5-flash)。

## 快速开始

本指南中的所有示例都使用 Interactions API。GenerateContent API 同样受支持；
相同的配置选项和建议都适用。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.6-flash",
    input="Explain how parallel agentic execution works in three sentences."
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

async function main() {
  const interaction = await client.interactions.create({
    model: "gemini-3.6-flash",
    input: "Explain how parallel agentic execution works in three sentences.",
  });
  console.log(interaction.output_text);
}

await main();
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-3.6-flash",
    "input": "Explain how parallel agentic execution works in three sentences."
  }'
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
        .model(Model.of("gemini-3.5-flash"))
        .input(
            InteractionsInput.of(
                "Explain how parallel agentic execution works in three sentences."))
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
            Model: interactions.Model("gemini-3.5-flash"),
            Input: interactions.NewInteractionsInput("Explain how parallel agentic execution works in three sentences."),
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


## 新特性

*   **持续的前沿性能：** 我们最智能的 Flash 模型，针对大规模智能体和编码任务进行了优化。
*   **智能体执行：** 子智能体部署、问题求解，以及大规模、快速的智能体循环。
*   **编码：** 迭代式编码周期、快速探索，以及用于测试不同路径、动态探索解决方案的原型开发。
*   **长周期任务：** 大规模的多步工作流与工具调用。
*   **思考保留：** 模型会在多轮对话中自动保留中间推理。无需改动 API。
*   **新的默认强度级别：** 默认思考强度从 `high` 改为 `medium`。详情请参阅[新的默认强度级别](/docs/whats-new-gemini-3.5#default-effort-level)。
*   **改进的 `low` 思考：** 对于需要较少步骤的代码和智能体任务，`low` 现在有显著改进，以更低的延迟和成本提供出色质量。
*   **正式版发布：** 面向规模化生产使用的稳定模型。

### 如何选择合适的 Flash 模型

Gemini 3.5 Flash 已弃用并自动路由到
[Gemini 3.6 Flash](/docs/whats-new-gemini-3.6)。根据你的成本、延迟
和能力需求，我们推荐以下模型：

*   **Gemini 3.8 Flash**：我们最新、最智能的 Flash 模型，适用于
    复杂编码和智能体工作流。参见
    [Gemini 3.8 Flash 指南](/docs/latest-model)。
*   **Gemini 3.6 Flash**：Gemini 3.5 Flash 的直接替代品，token 用量更低、
    输出价格更便宜。参见
    [Gemini 3.6 Flash 与 3.5 Flash-Lite 指南](/docs/whats-new-gemini-3.6)。
*   **Gemini 3.5 Flash-Lite / Gemini 3.1 Flash-Lite**：对于不需要完整 Flash 推理深度的低成本、
    高吞吐任务，请使用
    [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite) 或
    [Gemini 3.1 Flash-Lite](/docs/models/gemini-3.1-flash-lite)。

## 行为变更

### 新的默认强度级别：`medium`

默认思考强度现在是 **`medium`**，在 Gemini 3
Flash 预览版中为 `high`。`medium` 在各类任务上都能给出很好的结果，
同时更快、更具成本效益。对于复杂问题，`high`
会促使模型思考得更深入。

| 强度级别 | 适用场景 |
| :--- | :--- |
| `minimal` | 针对响应速度优化。聊天类用例、快速事实回答、较简单的工具调用。 |
| `low` | 需要较低延迟和较少步骤的代码及智能体任务。也适合需要一定思考的分析和写作任务。 |
| **`medium`（默认）** | **大多数任务的最佳质量。推荐用于复杂代码和智能体用例。** |
| `high` | 最大化模型的思考与工具使用能力。最适合复杂推理、高难度数学以及最困难的代码或智能体任务。允许更长的思考和函数调用。 |

要覆盖默认值，请在配置中设置 `thinking_level`：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.6-flash",
    input="Prove that the square root of 2 is irrational.",
    generation_config={"thinking_level": "high"},
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

async function main() {
  const interaction = await client.interactions.create({
    model: "gemini-3.6-flash",
    input: "Prove that the square root of 2 is irrational.",
    generation_config: { thinking_level: "high" },
  });
  console.log(interaction.output_text);
}

await main();
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-3.6-flash",
    "input": "Prove that the square root of 2 is irrational.",
    "generation_config": {"thinking_level": "high"}
  }'
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GenerationConfig;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ThinkingLevel;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.5-flash"))
        .input(InteractionsInput.of("Prove that the square root of 2 is irrational."))
        .generationConfig(GenerationConfig.builder().thinkingLevel(ThinkingLevel.HIGH).build())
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
            Model: interactions.Model("gemini-3.5-flash"),
            Input: interactions.NewInteractionsInput("Prove that the square root of 2 is irrational."),
            GenerationConfig: &interactions.GenerationConfig{
                ThinkingLevel: interactions.ThinkingLevelHigh.ToPointer(),
            },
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


:::note
从 `medium` 开始，它为绝大多数任务提供最佳质量。想要更快、更便宜但仍然高质量
的体验，可尝试 `low`。对于复杂推理、高难度数学或困难的编码挑战，切换到
`high`。可以用 `minimal` 为简单查询优化速度。
:::


**下表**列出了各模型支持哪些思考级别：


| 思考级别 | Gemini 3.5 Flash | Gemini 3.1 Pro | Gemini 3.1 Flash-Lite | Gemini 3 Flash | 说明 |
| --- | --- | --- | --- | --- | --- |
| **`minimal`** | 支持 | 不支持 | 支持（默认） | 支持 | 对大多数查询相当于「不思考」设置。注意，`minimal` 并不保证思考完全关闭，模型可能对复杂任务进行极少量推理。 |
| **`low`** | 支持 | 支持 | 支持 | 支持 | 最小化延迟和成本。 |
| **`medium`** | 支持（默认） | 支持 | 支持 | 支持 | 为大多数任务提供均衡的思考。 |
| **`high`** | 支持（动态） | 支持（默认，动态） | 支持（动态） | 支持（默认，动态） | 最大化推理深度。 |


:::warning
你不能在同一请求中同时使用 `thinking_level` 和旧版的 `thinking_budget` 参数。
同时使用会返回 400 错误。
:::


### 思考保留

模型会在多轮对话中自动保留中间推理。当对话历史中存在推理上下文时，
它会继续传递下去，从而提升迭代式调试、代码重构等复杂多步任务的表现。无需改动 API：

*   **Interactions API**：思考已经自动保留。行为无变化。
*   **GenerateContent API**：从 Gemini 3.5 Flash 起，当对话历史中存在思考签名时，模型会使用之前所有轮次的推理上下文。要启用这一点，请在 `contents` 中传入完整、未经修改的对话历史（包括[思考签名](/docs/thinking#signatures)）。SDK 会自动处理。

## Gemini 3.x 的参数更新与最佳实践

以下内容适用于**所有 Gemini 3.x 模型**，包括 Gemini 3.5 Flash。

*   **`temperature`、`top_p`、`top_k`**：我们强烈建议不要修改默认值。Gemini 3 的推理能力针对默认设置进行了优化。
*   使用 `thinking_level` 而不是 `thinking_budget`。
*   **函数调用响应匹配**：`id`、`name` 和响应数量必须与之前的调用匹配。
*   **多模态函数响应**：把多模态内容放在函数响应内部，而不是外部。
*   **函数响应中的内联指令**：追加到函数响应文本中，而不是作为单独的 part。
*   **减少不必要的工具调用**：使用更低的思考级别，或尝试调整系统指令，以减少智能体工作流中的工具调用。

如何更新代码，请参阅以下小节。

### 采样参数（不再推荐）

对于所有 Gemini 3.x 模型，不再推荐使用 `temperature`、`top_p` 和 `top_k`。
Gemini 3 的推理能力针对默认设置进行了优化。**请从所有请求中移除这些参数。**

```python
# ⚠️ Remove these parameters (not recommended)
generation_config = {
    "temperature": 0.7,
    "top_p": 0.9,
    "top_k": 40,
}
```

为确保确定性，我们建议针对你的具体用例定义带有明确规则的系统指令。

### `thinking_budget`（不再推荐）

在所有 Gemini 3.x 模型中，不再推荐使用原始数值型 `thinking_budget` 参数。
请改用 `thinking_level` 字符串枚举。

```python
# ⚠️ Before (not recommended)
generation_config = {
    "thinking": {"thinking_budget": 7500},
}

# ✅ After
generation_config = {
    "thinking": {"thinking_level": "medium"},
}
```

可用值：`minimal`、`low`、`medium`（默认）和 `high`。

### 函数调用：严格的响应匹配

Interactions API 已经会对不匹配的函数响应报错。GenerateContent API 尚未报错，
但不匹配的响应在大多数情况下会导致模型返回带 `finish_reason: STOP` 的空响应。
请始终遵循以下约定：

| 要求 | 详情 |
| :--- | :--- |
| 包含 `id` | 每个 `FunctionResponse` 都必须包含对应 `FunctionCall` 中的 `id` |
| 匹配 `name` | 响应中的 `name` 必须与调用中的 `name` 匹配 |
| 匹配数量 | 每收到一个 `FunctionCall`，就应恰好返回一个 `FunctionResponse` |


:::tabs

@tab Python

```python
# ✅ Include matching call_id and name in the function_result
final_interaction = client.interactions.create(
    model="gemini-3.6-flash",
    previous_interaction_id=interaction.id,
    tools=[my_tool],
    input=[{
        "type": "function_result",
        "name": fc_step.name,
        "call_id": fc_step.id,
        "result": [{"type": "text", "text": json.dumps(result)}],
    }],
)
```

@tab JavaScript

```javascript
// ✅ Include matching call_id and name in the function_result
const finalInteraction = await client.interactions.create({
  model: "gemini-3.6-flash",
  previousInteractionId: interaction.id,
  tools: [myTool],
  input: [{
    type: "function_result",
    name: fcStep.name,
    call_id: fcStep.id,
    result: [{ type: "text", text: JSON.stringify(result) }],
  }],
});
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-3.6-flash",
    "previous_interaction_id": "<INTERACTION_ID>",
    "tools": [...],
    "input": [{
      "type": "function_result",
      "name": "my_function",
      "call_id": "<CALL_ID>",
      "result": [{"type": "text", "text": "..."}]
    }]
  }'
```

@tab Java

```java
import java.util.Arrays;
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Function;
import com.google.genai.gaos.models.interactions.FunctionResultStep;
import com.google.genai.gaos.models.interactions.FunctionResultStepResultUnion;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client = new Client();

// Assumes interactionId, callId, functionName, myTool, and resultJson from previous step
String interactionId = "interaction-id-123";
String callId = "call-id-123";
String functionName = "get_weather";
Function myTool = Function.builder().name(functionName).build();
String resultJson = "{\"temperature\": \"72F\"}";

// ✅ Include matching callId and name in the FunctionResultStep
FunctionResultStep functionResult =
    FunctionResultStep.builder()
        .name(functionName)
        .callId(callId)
        .result(
            FunctionResultStepResultUnion.of(
                Arrays.asList(TextContent.builder().text(resultJson).build())))
        .build();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.5-flash"))
        .previousInteractionId(interactionId)
        .tools(Arrays.asList(myTool))
        .input(InteractionsInput.ofStep(Arrays.asList(functionResult)))
        .build();

Interaction finalInteraction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    // Assumes interactionID, callID, functionName, myTool, and resultJSON from previous step
    interactionID := "interaction-id-123"
    callID := "call-id-123"
    functionName := "get_weather"
    myTool := interactions.NewTool(interactions.Function{Name: genai.Ptr(functionName)})
    resultJSON := `{"temperature": "72F"}`

    // ✅ Include matching CallID and Name in the FunctionResultStep
    functionResult := interactions.NewStep(interactions.FunctionResultStep{
        Name:   genai.Ptr(functionName),
        CallID: callID,
        Result: interactions.NewFunctionResultStepResultUnion([]interactions.FunctionResultSubcontent{
            interactions.NewFunctionResultSubcontent(interactions.TextContent{Text: resultJSON}),
        }),
    })

    finalRes, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:                 interactions.Model("gemini-3.5-flash"),
            PreviousInteractionID: genai.Ptr(interactionID),
            Tools:                 []interactions.Tool{myTool},
            Input:                 interactions.NewInteractionsInput([]interactions.Step{functionResult}),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    _ = finalRes
}
```

:::


### 多模态函数响应

我们经常看到客户端把图像放在函数响应之外。这可能导致意想不到的模型行为（例如思考泄漏），
并导致输出质量下降。请遵循[多模态函数响应 API 文档](/docs/function-calling?example=meeting#multimodal)中的建议，
把多模态内容包含在你发给模型的函数响应 parts 中。模型可以在下一轮处理这些多模态内容，从而给出更有依据的响应。


:::tabs

@tab Python

```python
# ✅ Include multimodal content in the function response
final_interaction = client.interactions.create(
    model="gemini-3.6-flash",
    previous_interaction_id=interaction.id,
    input=[
        {
            "type": "function_result",
            "name": tool_call.name,
            "call_id": tool_call.id,
            "result": [
                {"type": "text", "text": "instrument.jpg"},
                {
                    "type": "image",
                    "mime_type": "image/jpeg",
                    "data": base64_image_data,
                },
            ],
        }
    ],
)
```

@tab JavaScript

```javascript
// ✅ Include multimodal content in the function response
const finalInteraction = await client.interactions.create({
  model: "gemini-3.6-flash",
  previousInteractionId: interaction.id,
  input: [{
    type: "function_result",
    name: toolCall.name,
    call_id: toolCall.id,
    result: [
      { type: "text", text: "instrument.jpg" },
      {
        type: "image",
        mime_type: "image/jpeg",
        data: base64ImageData,
      },
    ],
  }],
});
```

@tab Java

```java
import java.util.Arrays;
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.FunctionResultStep;
import com.google.genai.gaos.models.interactions.FunctionResultStepResultUnion;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client = new Client();

// Assumes interactionId, callId, functionName, and base64ImageData from previous step
String interactionId = "interaction-id-123";
String callId = "call-id-123";
String functionName = "get_instrument_image";
String base64ImageData = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=";

// ✅ Include multimodal content in the function response
FunctionResultStep functionResult =
    FunctionResultStep.builder()
        .name(functionName)
        .callId(callId)
        .result(
            FunctionResultStepResultUnion.of(
                Arrays.asList(
                    TextContent.builder().text("instrument.jpg").build(),
                    ImageContent.builder()
                        .mimeType(ImageContentMimeType.IMAGE_JPEG)
                        .data(base64ImageData)
                        .build())))
        .build();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.5-flash"))
        .previousInteractionId(interactionId)
        .input(InteractionsInput.ofStep(Arrays.asList(functionResult)))
        .build();

Interaction finalInteraction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    // Assumes interactionID, callID, functionName, and base64ImageData from previous step
    interactionID := "interaction-id-123"
    callID := "call-id-123"
    functionName := "get_instrument_image"
    base64ImageData := "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="

    // ✅ Include multimodal content in the function response
    functionResult := interactions.NewStep(interactions.FunctionResultStep{
        Name:   genai.Ptr(functionName),
        CallID: callID,
        Result: interactions.NewFunctionResultStepResultUnion([]interactions.FunctionResultSubcontent{
            interactions.NewFunctionResultSubcontent(interactions.TextContent{
                Text: "instrument.jpg",
            }),
            interactions.NewFunctionResultSubcontent(interactions.ImageContent{
                MimeType: interactions.ImageContentMimeType("image/jpeg").ToPointer(),
                Data:     genai.Ptr(base64ImageData),
            }),
        }),
    })

    finalRes, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:                 interactions.Model("gemini-3.5-flash"),
            PreviousInteractionID: genai.Ptr(interactionID),
            Input:                 interactions.NewInteractionsInput([]interactions.Step{functionResult}),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    _ = finalRes
}
```

:::


### 函数响应中的内联指令

我们经常看到客户端把额外的指令作为后续 `Parts` 与函数响应一起提供。
这可能导致意想不到的模型行为（例如思考泄漏），并导致输出质量下降。取而代之的做法是，
把任何额外指令追加到函数响应文本末尾，并用两个换行分隔。


:::tabs

@tab Python

```python
# ✅ Append inline instructions to the end of the function response separated by two newlines
result_text = f"{json.dumps(result)}\n\n<your inline instructions>"

final_interaction = client.interactions.create(
    model="gemini-3.6-flash",
    previous_interaction_id=interaction.id,
    tools=[my_tool],
    input=[{
        "type": "function_result",
        "name": fc_step.name,
        "call_id": fc_step.id,
        "result": [{"type": "text", "text": result_text}],
    }],
)
```

@tab JavaScript

```javascript
// ✅ Append inline instructions to the end of the function response separated by two newlines
const resultText = `${JSON.stringify(result)}\n\n<your inline instructions>`;

const finalInteraction = await client.interactions.create({
  model: "gemini-3.6-flash",
  previousInteractionId: interaction.id,
  tools: [myTool],
  input: [{
    type: "function_result",
    name: fcStep.name,
    call_id: fcStep.id,
    result: [{ type: "text", text: resultText }],
  }],
});
```

@tab Java

```java
import java.util.Arrays;
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Function;
import com.google.genai.gaos.models.interactions.FunctionResultStep;
import com.google.genai.gaos.models.interactions.FunctionResultStepResultUnion;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client = new Client();

// Assumes interactionId, callId, functionName, myTool, and resultJson from previous step
String interactionId = "interaction-id-123";
String callId = "call-id-123";
String functionName = "get_weather";
Function myTool = Function.builder().name(functionName).build();
String resultJson = "{\"temperature\": \"72F\"}";

// ✅ Append inline instructions to the end of the function response separated by two newlines
String resultText = resultJson + "\n\n<your inline instructions>";

FunctionResultStep functionResult =
    FunctionResultStep.builder()
        .name(functionName)
        .callId(callId)
        .result(
            FunctionResultStepResultUnion.of(
                Arrays.asList(TextContent.builder().text(resultText).build())))
        .build();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.5-flash"))
        .previousInteractionId(interactionId)
        .tools(Arrays.asList(myTool))
        .input(InteractionsInput.ofStep(Arrays.asList(functionResult)))
        .build();

Interaction finalInteraction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    // Assumes interactionID, callID, functionName, myTool, and resultJSON from previous step
    interactionID := "interaction-id-123"
    callID := "call-id-123"
    functionName := "get_weather"
    myTool := interactions.NewTool(interactions.Function{Name: genai.Ptr(functionName)})
    resultJSON := `{"temperature": "72F"}`

    // ✅ Append inline instructions to the end of the function response separated by two newlines
    resultText := resultJSON + "\n\n<your inline instructions>"

    functionResult := interactions.NewStep(interactions.FunctionResultStep{
        Name:   genai.Ptr(functionName),
        CallID: callID,
        Result: interactions.NewFunctionResultStepResultUnion([]interactions.FunctionResultSubcontent{
            interactions.NewFunctionResultSubcontent(interactions.TextContent{Text: resultText}),
        }),
    })

    finalRes, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:                 interactions.Model("gemini-3.5-flash"),
            PreviousInteractionID: genai.Ptr(interactionID),
            Tools:                 []interactions.Tool{myTool},
            Input:                 interactions.NewInteractionsInput([]interactions.Step{functionResult}),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    _ = finalRes
}
```

:::


### 减少不必要的工具调用

如果你遇到工具调用过多的情况，有两种技巧可以帮助减少：

1.  **先降低思考级别**（`medium`、`low` 或 `minimal`）：
    更高的思考级别会促使模型使用更多工具去探索和
    验证，因此降低级别可以减少工具调用。

2.  **添加系统指令：** 如果调整思考级别后仍然过多，
    可以考虑用提示词限制工具使用。例如：

    ```text
    You have a limited action budget of <n> tool calls. Use them efficiently.
    ```


:::warning
 **我们强烈建议升级到 `google-genai`
SDK v2.0.0 或更高版本。** 该版本对
Interactions API 引入了破坏性变更。详情请参阅
[破坏性变更迁移指南](/docs/interactions-breaking-changes-may-2026)。
:::


## Gemini 3 家族特性

Gemini 3.5 Flash 继承 Gemini 3 家族的全部能力，包括计算机使用。
Gemini 3 中引入并延续下来的特性：

*   [**思考**](/docs/thinking)**：** 加密的推理上下文可跨 API 调用保留。在 Interactions API 中自动进行；在 GenerateContent 中隐式进行。
*   [**结合工具的结构化输出**](/docs/structured-output)**：** 将 JSON 模式与内置工具（搜索、URL 上下文、代码执行、函数调用）结合使用。
*   [**多模态函数响应**](/docs/function-calling#multimodal)**：** 在函数调用结果中返回图像、音频和其他媒体。
*   [**带图像的代码执行**](/docs/code-execution#images)**：** 执行可处理并生成图像的代码。
*   [**组合工具使用**](/docs/tool-combination)**：** 在同一请求中同时使用内置工具和自定义函数调用。
*   [**媒体分辨率**](/docs/media-resolution)**：** 对图像、视频和 PDF 输入的 token 分配进行细粒度控制。Gemini 3 模型支持针对混合保真度提示词的逐内容项分辨率设置（`low`、`medium`、`high`、`ultra_high`）。
*   [**思考签名**](/docs/thinking#signatures)**：** 模型内部推理的加密
    表示。在无状态模式下的多轮
    函数调用中必须提供；由 Interactions API 和官方 SDK 自动管理。

## 提示词最佳实践

Gemini 3.x 模型是推理模型，这会改变你编写提示词的方式。

*   **指令要精确：** 保持简洁。Gemini 3.x 对直接、
    清晰的指令响应最好。为旧模型设计的冗长或复杂的提示词工程技巧
    可能导致模型过度分析。
*   **输出详细程度：** 默认情况下，Gemini 3 和 3.1 的输出较为简洁，
    偏好直接、高效的答案。如果你的用例需要
    对话式语气，请在提示词中明确引导模型（例如
    「请像一位友好、健谈的助手那样解释」）。
*   **上下文管理：** 处理大型数据集（例如整本
    书、代码库或长视频）时，把你的具体指令或
    问题放在提示词末尾、数据上下文之后。可以通过「基于
    前面的信息……」这样的表述来引出问题，为模型的推理
    提供锚点。

在
[提示词工程指南](/docs/prompting-strategies)中进一步了解提示词设计策略。

## 局限

*   Gemini 3.x 不支持图像分割。对于分割
    工作负载，请使用 [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen) 或
    [Gemini Robotics ER 2](/docs/robotics-overview)。

## 常见问题

1.  **Gemini 3.5 Flash 的知识截止日期是什么时候？** Gemini 3.5 Flash 的
    知识截止日期是 2025 年 1 月。要获取更新的信息，请使用
    [搜索接地](/docs/google-search)工具。
2.  **上下文窗口限制是多少？** Gemini 3.5 Flash 支持 1
    百万 token 的输入上下文窗口，以及最多 65k 输出 token。
3.  **我旧的 `thinking_budget` 代码还能用吗？** 能，`thinking_budget`
    出于向后兼容仍然受支持，但我们建议迁移到
    `thinking_level`，以获得更可预测的性能。不要在同一请求中同时使用两者。
4.  **Gemini 3.5 Flash 支持 Batch API 吗？** 支持。详情请参阅
    [Batch API](/docs/batch-api) 指南。
5.  **支持上下文缓存吗？** 支持，[上下文缓存](/docs/caching)
    受支持。
6.  **支持哪些工具？** Gemini 3.5 Flash 支持
    [Google 搜索](/docs/google-search)、
    [使用 Google 地图接地](/docs/maps-grounding)、
    [文件搜索](/docs/file-search)、[代码执行](/docs/code-execution)、
    [URL 上下文](/docs/url-context)以及标准的
    [函数调用](/docs/function-calling)（包括
    [组合工具使用](/docs/tool-combination)），还有
    [计算机使用](/docs/computer-use)。

## 其他模型

*   [最新 Gemini 模型](/docs/latest-model)
*   [Gemini 4 Neon](/docs/whats-new-gemini-4-neon)
*   [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen)
*   [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)
*   [Gemini 4 Argon](/docs/whats-new-gemini-4-argon)
*   [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)
*   [Gemini 3.6 Flash 与 3.5 Flash-Lite](/docs/whats-new-gemini-3.6)
*   [查看所有模型](/docs/models)

## 后续步骤

*   在
    [提示词工程指南](/docs/prompting-strategies)中进一步了解提示词设计策略。
*   从
    [Gemini 3 Cookbook](https://github.com/google-gemini/cookbook) 开始实践
*   了解 [Gemini API 优化与推理](/docs/optimization)
