---
title: 思考
description: 介绍 Gemini 模型的思考过程，包括思考摘要、思考级别控制、思考签名以及计费与最佳实践。
updated: 2026-12-11
---

[Gemini 模型](/docs/models)采用“思考过程”（thinking process），可显著提升其推理与多步规划能力，使其在编码、高等数学和数据分析等复杂任务中表现出色。

使用思考模型时，Gemini 会在响应前进行内部推理。Interactions API 通过 `thought` 步骤呈现这些推理——这些专用步骤会与函数调用、用户输入或模型输出一起，按时间顺序出现在 `steps` 数组中。

每个思考步骤包含两个字段：


| 字段 | 是否必需 | 描述 |
| --- | --- | --- |
| `signature` | ✅ 是 | 模型内部推理状态的加密表示。始终存在，即使模型只进行了最少的推理。 |
| `summary` | ❌ 否 | 概述推理过程的内容数组（文本和/或图像）。它可能为空，取决于 [`thinking_summaries`](/api-reference/interactions-api) 配置、模型是否进行了足够的推理，或内容类型（例如图像潜变量可能没有文本摘要）。 |


:::note
Interactions API 对思考和签名的处理方式与 `generateContent` API 不同：

- 在 `generateContent` API 中，没有专门的思考块。因此，签名是可以附加到任意部分的元数据，例如存在于 `functionCall` 部分或响应的最后一部分中。
- 在 Interactions API 中，思考是一等表示，以专用的 `thought` 步骤呈现。因此，签名仅限于两个已知位置：`thought` 步骤，或内置工具步骤（如 `google_search_call`/ `google_search_result`）。它们绝不会出现在用户输入、模型输出或标准函数调用上。
:::


## 使用思考进行交互

发起使用思考模型的交互与其他交互请求类似。在 `model` 字段中指定一个[支持思考的模型](/docs/thinking#thinking-levels)：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain the concept of Occam's Razor and provide a simple, everyday example."
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Explain the concept of Occam's Razor and provide a simple, everyday example."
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
        .input(
            InteractionsInput.of(
                "Explain the concept of Occam's Razor and provide a simple, everyday example."))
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
            Input: interactions.NewInteractionsInput("Explain the concept of Occam's Razor and provide a simple, everyday example."),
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

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Explain the concept of Occam'\''s Razor and provide a simple example."
  }'
```

:::


## 思考摘要

思考摘要可让你洞察模型的内部推理过程。默认情况下只返回最终输出。你可以通过 `thinking_summaries` 启用思考摘要：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="What is the sum of the first 50 prime numbers?",
    generation_config={
        "thinking_summaries": "auto"
    }
)

for step in interaction.steps:
    if step.type == "thought":
        print("Thought summary:")
        if step.summary:
            for content_block in step.summary:
                if content_block.type == "text":
                    print(content_block.text)
        print()
    elif step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print("Answer:")
                print(content_block.text)
                print()
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: "What is the sum of the first 50 prime numbers?",
    generation_config: {
        thinking_summaries: "auto"
    }
});

for (const step of interaction.steps) {
    if (step.type === "thought") {
        console.log("Thought summary:");
        if (step.summary) {
            for (const contentBlock of step.summary) {
                if (contentBlock.type === "text") console.log(contentBlock.text);
            }
        }
    } else if (step.type === "model_output") {
        for (const contentBlock of step.content || []) {
            if (contentBlock.type === "text") {
                console.log("Answer:");
                console.log(contentBlock.text);
            }
        }
    }
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GenerationConfig;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.ThinkingSummaries;
import com.google.genai.gaos.models.interactions.ThoughtStep;
import com.google.genai.gaos.models.interactions.ThoughtSummaryContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Collections;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("What is the sum of the first 50 prime numbers?"))
        .generationConfig(
            GenerationConfig.builder().thinkingSummaries(ThinkingSummaries.AUTO).build())
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

for (Step step : interaction.steps().orElse(Collections.emptyList())) {
  if (step instanceof ThoughtStep thoughtStep) {
    System.out.println("Thought summary:");
    for (ThoughtSummaryContent contentBlock : thoughtStep.summary().orElse(Collections.emptyList())) {
      if (contentBlock instanceof TextContent textContent) {
        System.out.println(textContent.text().orElse(""));
      }
    }
    System.out.println();
  } else if (step instanceof ModelOutputStep outputStep) {
    for (Content contentBlock : outputStep.content().orElse(Collections.emptyList())) {
      if (contentBlock instanceof TextContent textContent) {
        System.out.println("Answer:");
        System.out.println(textContent.text().orElse(""));
        System.out.println();
      }
    }
  }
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
            Input: interactions.NewInteractionsInput("What is the sum of the first 50 prime numbers?"),
            GenerationConfig: &interactions.GenerationConfig{
                ThinkingSummaries: interactions.ThinkingSummariesAuto.ToPointer(),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if thought := step.ThoughtStep; thought != nil {
            for _, part := range thought.Summary {
                if part.TextContent != nil {
                    fmt.Printf("Thought summary:\n%s\n\n", part.TextContent.Text)
                }
            }
        }
    }

    if res.Interaction.OutputText != nil {
        fmt.Printf("Answer:\n%s\n", *res.Interaction.OutputText)
    }
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "What is the sum of the first 50 prime numbers?",
    "generation_config": {
      "thinking_summaries": "auto"
    }
  }'
```

:::


**在以下情况下**，思考块可能**只包含签名而没有摘要**：

* 简单请求，模型推理不足，未生成摘要
* `thinking_summaries: "none"`，即显式禁用了摘要
* 某些思考内容类型（如图像）可能没有文本摘要

你的代码应始终处理 `summary` 为空或缺失的思考块。

## 流式传输与思考

使用流式传输，可在生成过程中以增量方式接收思考摘要。思考块通过服务器发送事件（SSE）传递，包含两种不同的增量类型：

| 增量类型 | 包含内容 | 发送时机 |
| --- | --- | --- |
| `thought_summary` | 文本或图像摘要内容 | 一个或多个携带增量摘要的 delta |
| `thought_signature` | 加密签名 | `step.stop` 之前的最后一个 delta |


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

prompt = """
Alice, Bob, and Carol each live in a different house on the same street: red, green, and blue.
Alice does not live in the red house.
Bob does not live in the green house.
Carol does not live in the red or green house.
Which house does each person live in?
"""

thoughts = ""
answer = ""

stream = client.interactions.create(
    model="gemini-4-hydrogen",
    input=prompt,
    generation_config={
        "thinking_summaries": "auto"
    },
    stream=True
)

for event in stream:
    if event.event_type == "step.delta":
        if event.delta.type == "thought_summary":
            if not thoughts:
                print("Thinking...")
            summary_text = event.delta.content.text
            print(f"[Thought] {summary_text}", end="")
            thoughts += summary_text
        elif event.delta.type == "text" and event.delta.text:
            if not answer:
                print("\nAnswer:")
            print(event.delta.text, end="")
            answer += event.delta.text
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const prompt = `Alice, Bob, and Carol each live in a different house on the same
street: red, green, and blue. Alice does not live in the red house.
Bob does not live in the green house.
Carol does not live in the red or green house.
Which house does each person live in?`;

let thoughts = "";
let answer = "";

const stream = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: prompt,
    generation_config: {
        thinking_summaries: "auto"
    },
    stream: true
});

for await (const event of stream) {
    if (event.event_type === "step.delta") {
        if (event.delta.type === "thought_summary") {
            if (!thoughts) console.log("Thinking...");
            if (event.delta.content?.type === "text") {
                const text = event.delta.content.text;
                process.stdout.write(`[Thought] ${text}`);
                thoughts += text;
            }
        } else if (event.delta.type === "text" && event.delta.text) {
            if (!answer) console.log("\nAnswer:");
            process.stdout.write(event.delta.text);
            answer += event.delta.text;
        }
    }
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GenerationConfig;
import com.google.genai.gaos.models.interactions.InteractionSSEEvent;
import com.google.genai.gaos.models.interactions.InteractionSSEStreamEvent;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.StepDelta;
import com.google.genai.gaos.models.interactions.StepDeltaData;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.TextDelta;
import com.google.genai.gaos.models.interactions.ThinkingSummaries;
import com.google.genai.gaos.models.interactions.ThoughtSummaryDelta;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.gaos.utils.EventStream;

Client client = new Client();

String prompt =
    "Alice, Bob, and Carol each live in a different house on the same street: red, green, and blue.\n"
        + "Alice does not live in the red house.\n"
        + "Bob does not live in the green house.\n"
        + "Carol does not live in the red or green house.\n"
        + "Which house does each person live in?";

StringBuilder thoughts = new StringBuilder();
StringBuilder answer = new StringBuilder();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of(prompt))
        .generationConfig(
            GenerationConfig.builder().thinkingSummaries(ThinkingSummaries.AUTO).build())
        .stream(true)
        .build();

CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));

try (EventStream<InteractionSSEStreamEvent> stream = response.events()) {
  for (InteractionSSEStreamEvent streamEvent : stream) {
    InteractionSSEEvent event = streamEvent.data().orElse(null);
    if (event instanceof StepDelta stepDelta) {
      StepDeltaData delta = stepDelta.delta().orElse(null);
      if (delta instanceof ThoughtSummaryDelta thoughtDelta) {
        Content content = thoughtDelta.content().orElse(null);
        if (content instanceof TextContent textContent) {
          if (thoughts.length() == 0) {
            System.out.println("Thinking...");
          }
          String summaryText = textContent.text().orElse("");
          System.out.print("[Thought] " + summaryText);
          thoughts.append(summaryText);
        }
      } else if (delta instanceof TextDelta textDelta) {
        String text = textDelta.text().orElse("");
        if (!text.isEmpty()) {
          if (answer.length() == 0) {
            System.out.println("\nAnswer:");
          }
          System.out.print(text);
          answer.append(text);
        }
      }
    }
  }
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
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

const prompt = `Alice, Bob, and Carol each live in a different house on the same street: red, green, and blue.
Alice does not live in the red house.
Bob does not live in the green house.
Carol does not live in the red or green house.
Which house does each person live in?`

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput(prompt),
            GenerationConfig: &interactions.GenerationConfig{
                ThinkingSummaries: interactions.ThinkingSummariesAuto.ToPointer(),
            },
            Stream: genai.Ptr(true),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    stream := res.InteractionSSEStreamEvent
    defer stream.Close()

    for stream.Next() {
        event := stream.Value()
        if stepDelta := event.GetDataStepDelta(); stepDelta != nil {
            if thoughtDelta := stepDelta.GetDeltaThoughtSummary(); thoughtDelta != nil {
                if textContent := thoughtDelta.GetContentText(); textContent != nil {
                    fmt.Printf("[Thought] %s", textContent.Text)
                }
            }
            if textDelta := stepDelta.GetDeltaText(); textDelta != nil {
                fmt.Print(textDelta.GetText())
            }
        }
    }
    if err := stream.Err(); err != nil {
        log.Fatal(err)
    }
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20" \
  -H 'Content-Type: application/json' \
  --no-buffer \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Alice, Bob, and Carol each live in a different house on the same street: red, green, and blue. Alice does not live in the red house. Bob does not live in the green house. Carol does not live in the red or green house. Which house does each person live in?",
    "generation_config": {
      "thinking_summaries": "auto"
    },
    "stream": true
  }'
```

:::


**流式响应**使用服务器发送事件（SSE），由步骤和事件组成，例如：

```none
event: interaction.created
data: {"interaction":{"id":"v1_xxx","status":"in_progress","object":"interaction","model":"gemini-4-hydrogen"},"event_type":"interaction.created"}

event: step.start
data: {"index":0,"step":{"signature":"","summary":[{"text":"**Evaluating the clues**\n\nI'm considering...","type":"text"}],"type":"thought"},"event_type":"step.start"}

event: step.delta
data: {"index":0,"delta":{"signature":"EpoGCpcGAXLI2nx/...","type":"thought_signature"},"event_type":"step.delta"}

event: step.stop
data: {"index":0,"event_type":"step.stop"}

event: step.start
data: {"index":1,"step":{"content":[{"text":"Based on the clues provided, here","type":"text"}],"type":"model_output"},"event_type":"step.start"}

event: step.delta
data: {"index":1,"delta":{"text":" is the answer to your question...","type":"text"},"event_type":"step.delta"}

event: step.stop
data: {"index":1,"event_type":"step.stop"}

event: interaction.completed
data: {"interaction":{"id":"v1_xxx","status":"completed","usage":{"total_tokens":530,"total_input_tokens":62,"total_output_tokens":171,"total_thought_tokens":297}},"event_type":"interaction.completed"}

event: done
data: [DONE]
```

## 控制思考

Gemini 模型默认进行动态思考，会根据请求的复杂程度自动调整推理投入。你可以使用 `thinking_level` 参数来控制这一行为。如需从推理深度、速度和成本等维度比较模型，请参阅[选择模型](/docs/choosing-a-model)。

| 模型 | 默认思考 | 支持的级别 |
| --- | --- | --- |
| gemini-4-carbon | 开启（medium） | low、medium、high |
| gemini-4-argon | 开启（medium） | low、medium、high |
| gemini-4-neon | 开启（high） | low、medium、high、xhigh |
| gemini-4-hydrogen | 开启（high） | low、medium、high、xhigh |
| gemini-3.8-flash | 开启（medium） | low、medium、high |
| gemini-3.6-flash | 开启（medium） | minimal、low、medium、high |
| gemini-3.5-flash-lite | 开启（minimal） | minimal、low、medium、high |
| gemini-3.1-pro-preview | 开启（high） | low、medium、high |
| gemini-3.1-flash-lite | 开启（minimal） | minimal、low、medium、high |
| gemini-nano-banana-3 | 开启（medium） | minimal、medium、high |
| gemini-3.1-flash-lite-image | 开启（minimal） | minimal、high |
| gemini-3-flash-preview | 开启（high） | minimal、low、medium、high |
| gemini-3-pro-preview | 开启（high） | low、high |
| gemini-2.5-flash-lite | 关闭 | low、medium、high |
| gemini-robotics-er-2-preview | 开启（high） | minimal、low、medium、high |

### 理解思考级别

在 [Gemini 4 Neon](/docs/whats-new-gemini-4-neon)和 [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen)中，`thinking_level` 是控制质量、延迟和 token 用量的主要手段。两个模型默认使用 `high`，并支持 `xhigh`：

| 思考级别 | Token 用量 | 适用场景 |
| :--- | :--- | :--- |
| `low` | 最少 token，最低延迟 | 对成本和延迟敏感的工作负载，例如快速聊天和高吞吐处理。在智能体任务上仍有能力。 |
| `medium` | 更低的 token 用量，更快的响应 | 交互式编码、实时 UI 原型制作、响应式聊天以及对延迟敏感的工具调用。（`gemini-4-carbon`、`gemini-4-argon`、`gemini-3.8-flash` 和 `gemini-3.6-flash` 的默认值。） |
| `high`（`gemini-4-neon` 和 `gemini-4-hydrogen` 的默认值） | 智能与速度平衡 | 在 `gemini-4-neon` 和 `gemini-4-hydrogen` 上，大多数任务（包括复杂编码、智能体执行、工具调用和多模态知识工作）的推荐默认值。在 `gemini-4-carbon`、`gemini-4-argon` 和 Gemini 3 模型上为最大推理深度。 |
| `xhigh` | 最多 token，最深推理 | 保留给 `high` 难以应对的高难度多步编码和智能体问题，前提是你能够接受更高的延迟和 token 用量（在 `gemini-4-neon` 和 `gemini-4-hydrogen` 上支持）。 |
| `minimal` | 近似关闭思考，最低延迟 | 在 `gemini-3.6-flash`、`gemini-3.5-flash-lite`（默认）、`gemini-3.1-flash-lite`、`gemini-3-flash-preview` 和 `gemini-robotics-er-2-preview` 上，对大多数查询相当于近似关闭思考。Gemini 4 模型和 `gemini-3.8-flash` 不支持该级别。 |

对大多数复杂任务，请从 `high` 开始，并将 `xhigh` 保留给 `high` 难以应对的高难度多步问题。使用 `xhigh` 会增加延迟和 token 用量，并且可能在文本或 JSON 提取等较简单的提示词上导致过度思考或耗尽 `max_output_tokens`。请使用较高的 `max_output_tokens` 在所有四个级别上运行评估，以免上限截断答案，然后选择能满足你质量门槛的最低 `thinking_level`。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
    generation_config={
        "thinking_level": "xhigh"
    }
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
  generation_config: {
    thinking_level: "xhigh",
  },
});

console.log(interaction.output_text);
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
    "generation_config": {
      "thinking_level": "xhigh"
    }
  }'
```

:::


**以下示例**将 `thinking_level` 设为 `low`：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Provide a list of 3 famous physicists and their key contributions",
    generation_config={
        "thinking_level": "low"
    }
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Provide a list of 3 famous physicists and their key contributions",
    generation_config: {
        thinking_level: "low"
    }
});
console.log(interaction.output_text);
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
        .model(Model.of("gemini-4-hydrogen"))
        .input(
            InteractionsInput.of(
                "Provide a list of 3 famous physicists and their key contributions"))
        .generationConfig(GenerationConfig.builder().thinkingLevel(ThinkingLevel.LOW).build())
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
            Input: interactions.NewInteractionsInput("Provide a list of 3 famous physicists and their key contributions"),
            GenerationConfig: &interactions.GenerationConfig{
                ThinkingLevel: interactions.ThinkingLevelLow.ToPointer(),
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

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Provide a list of 3 famous physicists and their key contributions",
    "generation_config": {
      "thinking_level": "low"
    }
  }'
```

:::


### Token 限制与 `max_output_tokens`

[`max_output_tokens`](/api-reference/interactions-api/create-interaction#request-body) 生成参数用于设置响应可生成的最大 token 数量，其中包括思考 token。

设置后，该参数是基础设施强制执行的硬性截断，并不会改变模型分配思考预算（`thinking_level`）的方式。

如果模型在推理过程中达到此限制，它会以 `"incomplete"` 状态停止生成，并返回被截断或空的输出（同时仍会计费已生成的思考 token）。若要在不截断响应的前提下降低成本或延迟，请降低 `thinking_level`（`low` 或 `medium`），而不是设置很小的 `max_output_tokens`。


:::note
[Nano Banana 图像生成模型](/docs/image-generation)不支持 `max_output_tokens`，因此请在图像生成请求中省略该参数。该参数不会限制图像 token 或计费输出，设置它可能导致请求不完整或失败。在支持该参数的模型上，请调整 `thinking_level` 和 `image_size` 来控制延迟与输出 token。
:::


**对于 Gemini 4 模型**（`gemini-4-carbon`、`gemini-4-argon`、`gemini-4-neon` 和 `gemini-4-hydrogen`），请留意以下上下文与输出限制：

* **共享 1M 上下文窗口：**输入、思考和输出 token 共享同一个 1M token 的上下文窗口（`1,048,576` 个 token）。如果你的输入 token 加上 `max_output_tokens` 超过 1,048,576 个 token，API 会自动将输出上限限制为上下文窗口的剩余空间（`1,048,576` 减去你的输入 token）。
* **默认同步输出上限（64K）：**当 `background=False` 时，默认的 `max_output_tokens` 上限为 65,536 个 token。在 `gemini-4-neon` 和 `gemini-4-hydrogen` 上，单次前台跳转可为流式调用和非流式调用生成最多 65,536 个 token；在 `gemini-4-carbon` 和 `gemini-4-argon` 上，非流式调用最多生成 32,768 个 token。
* **长解码（最长 1M token）：**要让 Gemini 4 在 `65,536` 个 token 之外继续推理和生成（最多 `1,048,576` 个 token），请在 `background=True` 或客户端续接的情况下将 `max_output_tokens` 配置为大于 `65,536`。详情请参阅[长解码](/docs/long-decode)。

## 思考签名

思考签名是模型内部推理的加密表示。它们是在多轮交互中保持推理连续性所必需的。

与 `generateContent` API 相比，Interactions API 让思考签名的处理简单得多。

### 有状态模式（推荐）

默认情况下，当你在有状态模式下使用 Interactions API（设置 `store: true` 并在后续轮次中传入 `previous_interaction_id`）时，服务器会自动管理对话状态，包括所有思考块和签名。在此模式下，你无需对签名做任何处理，它们完全在服务端处理。

### 无状态模式

如果你自行管理对话状态（无状态模式），并在每次请求中传入完整的输入和输出历史：

* 你**必须**始终按从模型收到的原样重新发送所有 `thought` 块。
* 你**不应**从历史中删除或修改思考块，因为它们包含模型继续推理所需的签名。
* 在同一会话中切换模型时，你仍应重新发送先前模型的思考块。后端会处理兼容性。


:::note
注意：Google Search 等内置工具可以在调用/结果块上携带自己特有的签名。在无状态模式下，你还必须在后续轮次中重新发送这些工具结果签名。
:::


## 定价

开启思考后，响应定价为输出 token 与思考 token 之和。你可以从 `total_thought_tokens` 字段获取生成的思考 token 总数。


:::tabs

@tab Python

```python
print("Thoughts tokens:", interaction.usage.total_thought_tokens)
print("Output tokens:", interaction.usage.total_output_tokens)
```

@tab JavaScript

```javascript
console.log(`Thoughts tokens: ${interaction.usage.total_thought_tokens}`);
console.log(`Output tokens: ${interaction.usage.total_output_tokens}`);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.Usage;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("Explain the concept of Occam's Razor."))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.usage().isPresent()) {
  Usage usage = interaction.usage().get();
  System.out.println("Thoughts tokens: " + usage.totalThoughtTokens().orElse(0));
  System.out.println("Output tokens: " + usage.totalOutputTokens().orElse(0));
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
            Input: interactions.NewInteractionsInput("Explain the concept of Occam's Razor."),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if usage := res.Interaction.Usage; usage != nil {
        if usage.TotalThoughtTokens != nil {
            fmt.Println("Thoughts tokens:", *usage.TotalThoughtTokens)
        }
        if usage.TotalOutputTokens != nil {
            fmt.Println("Output tokens:", *usage.TotalOutputTokens)
        }
    }
}
```

:::


**思考模型**会生成完整的思考以提升最终响应质量，然后输出[摘要](/docs/thinking#summaries)，以便洞察思考过程。定价基于模型需要生成的完整思考 token，尽管 API 只输出摘要。


:::note
由于 `max_output_tokens` 同时作用于思考 token 与输出 token 的合计总量，设置过低的上限可能导致响应被截断。详情请参阅 [Token 限制与 `max_output_tokens`](/docs/thinking#token-limits)。
:::


**更多关于 token 的内容**，请参阅 [Token 计数](/docs/tokens)指南。

## 最佳实践

遵循以下准则，高效使用思考模型。

- **审查推理**：分析思考摘要，以理解失败原因并改进提示词。
- **控制思考预算**：对于冗长的输出，提示模型减少思考以节省 token。
- **简单任务**：对事实检索或分类使用最小化思考（例如“DeepMind 在哪里成立？”）。
- **中等任务**：对概念比较或创造性推理使用默认思考（例如比较电动汽车与混合动力汽车）。
- **复杂任务**：对高级编码、数学或多步规划使用最大化思考（例如求解 AIME 数学题）。

## 下一步

- [文本生成](/docs/text-generation)：基础文本响应
- [函数调用](/docs/function-calling)：连接工具
- [最新的 Gemini 模型](/docs/latest-model)：比较模型并阅读新特性指南
