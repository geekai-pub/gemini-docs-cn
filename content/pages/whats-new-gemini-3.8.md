---
title: Gemini 3.8 新特性
description: 了解 Gemini 3.8 Flash 的新特性、API 变更、代码示例、推理级别、定价与迁移指南。
updated: 2026-12-11
---

Gemini 3.8 Flash（`gemini-3.8-flash`）是我们最智能的 Flash 模型，专为长时间跨度的软件工程、自主智能体和复杂企业工作流而设计。


:::note
使用你的编码智能体迁移到 Gemini 3.8 Flash：

```prompt
Migrate this project to gemini-3.8-flash using https://aistudio.google.com/docs/models/gemini-3.8-flash and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


**本指南**介绍 Gemini 3.8 Flash 的新特性、API 变更、代码示例与迁移指导。

## 新模型

| 模型 | 模型 ID | 默认思考级别 | 定价 | 说明 |
| :--- | :--- | :---: | --- | :--- |
| Gemini 3.8 Flash | `gemini-3.8-flash` | `medium` | 见下方[定价](/docs/whats-new-gemini-3.8#pricing)。 | 我们最智能的 Flash 模型，专为长时间跨度的软件工程、自主智能体和复杂企业工作流而设计。 |

Gemini 3.8 Flash 支持 1M token 的上下文窗口、64k 最大输出 tokens、可调的思考级别（`low`、`medium`、`high`），以及同一套内置工具。

完整规格请参阅 [Gemini 3.8 Flash 模型页](/docs/models/gemini-3.8-flash)。完整定价详情请参阅本页的[定价部分](/docs/whats-new-gemini-3.8#pricing)或[定价页面](/docs/pricing#gemini-3.8-flash)。

## 快速开始


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Write a three.js script that renders a realistic 3D black hole."
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-3.8-flash",
  input: "Write a three.js script that renders a realistic 3D black hole.",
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
        .model(Model.of("gemini-3.8-flash"))
        .input(
            InteractionsInput.of(
                "Write a three.js script that renders a realistic 3D black hole."))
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
            Model: interactions.Model("gemini-3.8-flash"),
            Input: interactions.NewInteractionsInput("Write a three.js script that renders a realistic 3D black hole."),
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
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Write a three.js script that renders a realistic 3D black hole."
  }'
```

:::


## Gemini 3.8 Flash 的新特性

* **长时间跨度的软件工程：** 在真实世界的编码基准、复杂的多文件重构以及确定性的工具执行方面表现优异。详情参见[评估方法](https://deepmind.google/models/evals-methodology/gemini-3-8-flash/)。
* **自主智能体：** 让你构建健壮的多步骤规划与工具编排工作流，大幅减少失败的循环和错误。
* **复杂的企业工作流：** 在高要求的领域任务和大规模数据管道中，提供卓越的准确性、深度推理和高度的事实严谨性。
* **托管智能体的默认模型：** 托管智能体的默认智能体——[Antigravity 智能体](/docs/antigravity-agent)——现已改用 Gemini 3.8 Flash。[Antigravity SDK](https://antigravity.google/docs/sdk/overview/) 也默认使用 Gemini 3.8 Flash。
* **尝鲜定价：** Gemini 3.8 Flash 在 2026 年 12 月 31 日之前采用尝鲜定价，标准定价自 2027 年 1 月 1 日起生效。费率参见[定价](/docs/whats-new-gemini-3.8#pricing)。

根据设计，Gemini 3.8 Flash 在运行时间较长和复杂的任务上会使用更多 tokens。为了在困难的多步骤目标上交付更高质量的结果，模型会采取更小的推理步骤、迭代地调用工具，并在过程中不断验证自己的工作。并非每个工作流都需要这种级别的验证。对于日常任务，你可以降低[推理](/docs/whats-new-gemini-3.8#understanding-reasoning-levels)强度以减少 token 消耗。或者，Gemini 3.6 Flash 仍受支持。

## 理解推理级别

通过调整模型的思考级别，Gemini 3.8 Flash 让你能够灵活地控制延迟与智能程度：

* **低思考强度**：缩短对延迟敏感任务的应答时间，例如事件响应流水线、实时聊天、撰写草稿和快速数据分析。
* **中（默认）：** 对大多数任务而言质量最佳。推荐用于复杂代码和智能体用例，可提供更高的首次通过准确率。
* **高思考强度**：最大化模型的推理与工具编排能力。最适合深度推理、数学和困难的多步骤任务。

注意：Gemini 3.8 Flash 不支持 `minimal` 思考级别，使用时会返回错误。

以下示例针对一个复杂的代码分析请求将 `thinking_level` 设为 `medium`：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Analyze this payment processing pipeline for race conditions during retry attempts and rewrite the transaction locks safely.",
    generation_config={
        "thinking_level": "medium"  # Balanced reasoning effort for complex tasks
    }
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-3.8-flash",
  input: "Analyze this payment processing pipeline for race conditions during retry attempts and rewrite the transaction locks safely.",
  generation_config: {
    thinking_level: "medium"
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
        .model(Model.of("gemini-3.8-flash"))
        .input(
            InteractionsInput.of(
                "Analyze this payment processing pipeline for race conditions during retry attempts and rewrite the transaction locks safely."))
        .generationConfig(
            GenerationConfig.builder()
                .thinkingLevel(ThinkingLevel.MEDIUM) // Balanced reasoning effort for complex tasks
                .build())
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
            Model: interactions.Model("gemini-3.8-flash"),
            Input: interactions.NewInteractionsInput("Analyze this payment processing pipeline for race conditions during retry attempts and rewrite the transaction locks safely."),
            GenerationConfig: &interactions.GenerationConfig{
                ThinkingLevel: interactions.ThinkingLevelMedium.ToPointer(), // Balanced reasoning effort for complex tasks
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

```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Analyze this payment processing pipeline for race conditions during retry attempts and rewrite the transaction locks safely.",
    "generation_config": {
      "thinking_level": "medium"
    }
  }'
```

:::


## 更新的 Antigravity 智能体

得益于性能与推理能力的提升，Gemini 托管智能体中的 [Antigravity 智能体](/docs/antigravity-agent)现已默认基于 Gemini 3.8 Flash 构建。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input=(
        "Audit https://web.dev for performance, Core Web Vitals, and SEO. "
        "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. "
        "Check search indexing with Google Search for site:web.dev. "
        "Format the output as a side-by-side scorecard table with prioritized fixes."
    ),
    environment="remote",
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const interaction = await client.interactions.create({
  agent: "antigravity-preview-09-2026",
  input: "Audit https://web.dev for performance, Core Web Vitals, and SEO. Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. Check search indexing with Google Search for site:web.dev. Format the output as a side-by-side scorecard table with prioritized fixes.",
  environment: "remote",
}, { timeout: 300000 });

console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

CreateAgentInteraction params =
    CreateAgentInteraction.builder()
        .agent(AgentOption.of("antigravity-preview-09-2026"))
        .input(
            InteractionsInput.of(
                "Audit https://web.dev for performance, Core Web Vitals, and SEO. "
                    + "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. "
                    + "Check search indexing with Google Search for site:web.dev. "
                    + "Format the output as a side-by-side scorecard table with prioritized fixes."))
        .environment(CreateAgentInteractionEnvironment.of("remote"))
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent: interactions.AgentOption("antigravity-preview-09-2026"),
            Input: interactions.NewInteractionsInput(
                "Audit https://web.dev for performance, Core Web Vitals, and SEO. " +
                    "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. " +
                    "Check search indexing with Google Search for site:web.dev. " +
                    "Format the output as a side-by-side scorecard table with prioritized fixes.",
            ),
            Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment("remote")),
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
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Audit https://web.dev for performance, Core Web Vitals, and SEO. Query Google'\''s PageSpeed Insights API for both Mobile and Desktop strategies. Check search indexing with Google Search for site:web.dev. Format the output as a side-by-side scorecard table with prioritized fixes.",
    "environment": "remote"
}'
```

:::


**底层的 Gemini 模型**可通过 `agent_config` [进行配置](/docs/antigravity-agent#model-selection)。

## 迁移检查清单


:::note
**用编码智能体自动完成此次迁移。** 如果你使用的编码智能体支持技能（如 Antigravity），请安装 [gemini-api-dev 技能](/docs/coding-agents#gemini-api-dev)并运行：

`/gemini-api-dev migrate my app to Gemini 3.8 Flash`
:::


### 迁移到 gemini-3.8-flash

* **更新模型 ID：** 将目标模型字符串改为 `gemini-3.8-flash`。
* **配置思考级别：** 用字符串枚举 `thinking_level` 替换 `thinking_budget`。请注意 Gemini 3.8 Flash 不支持 `minimal`；请选择 `low`、`medium`（默认）或 `high`。
* **应用 Gemini 3 的 API 参数变更：** 移除已弃用的采样参数（`temperature`、`top_p`、`top_k`）、`candidate_count`（Gemini 3 及之后版本不支持）以及预填的模型轮次。参见 [Gemini 3.6 API 变更与参数更新](/docs/whats-new-gemini-3.6#api-changes-and-parameter-updates)。
* **强制执行轮次校验规则：** 多轮对话统一使用服务端的 `previous_interaction_id`，并移除预填的模型轮次。
* **审查函数调用：**
  * 将多模态资源放在响应负载内部。
  * 使用 `\n\n` 格式化内联指令。
  * 如果遇到与工具调用前文本相关的 `Malformed_Function_Call` 错误，参见[工具调用前文本要求的变通方案](/docs/function-calling#workarounds-for-pre-tool-text-requirements)。
  * 仅在使用 generateContent API 时：确保所有 `FunctionResponse` 对象都包含 `call_id` 和 `name`。

* **对齐 Gemini 3 的基础要求：** 有关 SDK 更新与思考签名保留，参见[思考签名](/docs/thinking#signatures)。

## 定价


:::tabs

@tab Tab

| 功能 | 免费层级 | 付费层级，每 100 万 tokens（美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 2026 年 12 月 31 日前为 $0.75；2027 年 1 月 1 日起为 $1.50。 |
| 输出价格（含思考 tokens） | 免费 | 2026 年 12 月 31 日前为 $3.75；2027 年 1 月 1 日起为 $7.50。 |
| 上下文缓存价格 | 免费 | 2026 年 12 月 31 日前为 $0.075；2027 年 1 月 1 日起为 $0.15。存储价格：2026 年 12 月 31 日前为每小时每 1,000,000 tokens $0.50；2027 年 1 月 1 日起为每小时每 1,000,000 tokens $1.00。 |
| 使用 Google 搜索进行 Grounding | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 使用 Google Maps 进行 Grounding | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab Tab

| 功能 | 免费层级 | 付费层级，每 100 万 tokens（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | 2026 年 12 月 31 日前为 $0.375；2027 年 1 月 1 日起为 $0.75。 |
| 输出价格（含思考 tokens） | 不可用 | 2026 年 12 月 31 日前为 $1.875；2027 年 1 月 1 日起为 $3.75。 |
| 上下文缓存价格 | 不可用 | 2026 年 12 月 31 日前为 $0.0375；2027 年 1 月 1 日起为 $0.075。存储价格：2026 年 12 月 31 日前为每小时每 1,000,000 tokens $0.50；2027 年 1 月 1 日起为每小时每 1,000,000 tokens $1.00。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab Tab

| 功能 | 免费层级 | 付费层级，每 100 万 tokens（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | 2026 年 12 月 31 日前为 $0.375；2027 年 1 月 1 日起为 $0.75。 |
| 输出价格（含思考 tokens） | 不可用 | 2026 年 12 月 31 日前为 $1.875；2027 年 1 月 1 日起为 $3.75。 |
| 上下文缓存价格 | 不可用 | 2026 年 12 月 31 日前为 $0.0375；2027 年 1 月 1 日起为 $0.075。存储价格：2026 年 12 月 31 日前为每小时每 1,000,000 tokens $0.50；2027 年 1 月 1 日起为每小时每 1,000,000 tokens $1.00。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab Tab

| 功能 | 免费层级 | 付费层级，每 100 万 tokens（美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 2026 年 12 月 31 日前为 $1.35；2027 年 1 月 1 日起为 $2.70。 |
| 输出价格（含思考 tokens） | 免费 | 2026 年 12 月 31 日前为 $6.75；2027 年 1 月 1 日起为 $13.50。 |
| 上下文缓存价格 | 免费 | 2026 年 12 月 31 日前为 $0.135；2027 年 1 月 1 日起为 $0.27。存储价格：2026 年 12 月 31 日前为每小时每 1,000,000 tokens $0.50；2027 年 1 月 1 日起为每小时每 1,000,000 tokens $1.00。 |
| 使用 Google 搜索进行 Grounding* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 使用 Google Maps 进行 Grounding | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 客户向 Gemini 提交的一次请求可能会产生一次或多次 Google 搜索查询。你将按实际执行的每次搜索查询计费。

** 可在 Google AI Studio 中测试。

## 其他模型

* [选择模型](/docs/choosing-a-model)
* [最新 Gemini 模型](/docs/latest-model)
* [Gemini 4 Neon](/docs/whats-new-gemini-4-neon)
* [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen)
* [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)
* [Gemini 4 Argon](/docs/whats-new-gemini-4-argon)
* [Gemini 3.6 Flash 与 3.5 Flash-Lite](/docs/whats-new-gemini-3.6)
* [查看所有模型](/docs/models)

## 接下来

* 在[模型概览](/docs/models)中查看 API 规格。
* 在 [Interactions API 概览](/docs/interactions-overview)中探索多智能体编排。
* 在 [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-3.8-flash) 中测试并完善提示词。
