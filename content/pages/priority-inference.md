---
title: 优先推理
description: Gemini 优先推理层级：以更高价格换取更低延迟与最高可靠性，流量优先于标准与 Flex 层级。
updated: 2026-12-11
---

:::note
此功能处于[预览版](/docs/models#preview)。
:::


​Gemini Priority API 是一个高级推理层级，专为需要更低延迟与最高可靠性、且愿意支付更高价格的业务关键型工作负载而设计。优先级层级的流量会优先于标准 API 与 Flex 层级的流量处理。

优先推理在所有 Interactions API 端点上可用。

## 如何使用优先推理

要使用优先级层级，请在请求中把 `service_tier` 字段设置为 `priority`。如果省略该字段，默认层级为标准层级。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Triage this critical customer support ticket immediately.",
    service_tier='priority'
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from '@google/genai';

const ai = new GoogleGenAI({});

async function main() {
    const interaction = await ai.interactions.create({
        model: "gemini-4-hydrogen",
        input: "Triage this critical customer support ticket immediately.",
        service_tier: "priority"
    });
    console.log(interaction.output_text);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ServiceTier;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("Perform a priority inference task."))
        .serviceTier(ServiceTier.PRIORITY)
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
            Model:       interactions.Model("gemini-4-hydrogen"),
            Input:       interactions.NewInteractionsInput("Perform a priority inference task."),
            ServiceTier: interactions.ServiceTierPriority.ToPointer(),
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
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Triage this critical customer support ticket immediately.",
    "service_tier": "priority"
  }'
```

:::


## 优先推理如何工作

优先推理会把请求路由到高优先级计算队列，为用户侧应用提供可预测的快速性能。它的核心机制是：当流量超过动态限额时，服务端会优雅地将其降级为标准处理，从而确保应用稳定，而不是让请求失败。

| 特性 | 优先 | 标准 | Flex | 批处理 |
| :--- | :--- | :--- | :--- | :--- |
| **价格** | 比标准高 75-100% | 全价 | 5 折 | 5 折 |
| **延迟** | 秒级 | 数秒至数分钟 | 数分钟（目标 1-15 分钟） | 最长 24 小时 |
| **可靠性** | 高（不可丢弃） | 高 / 中高 | 尽力而为（可丢弃） | 高（针对吞吐量） |
| **接口** | 同步 | 同步 | 同步 | 异步 |

### 主要优势

* **低延迟**：专为交互式、面向用户的 AI 工具实现秒级响应时间而设计。

* **高可靠性**：流量以最高优先级处理，且严格不可丢弃。

* **优雅降级**：超过动态限额的流量峰值会被自动降级到标准层级处理，而不是失败，从而避免服务中断。

* **低摩擦**：使用与标准层级和 Flex 层级相同的同步 `create` 方法。


### 适用场景

当性能与可靠性至关重要时，优先处理是业务关键型工作流的理想选择。

* **交互式 AI 应用**：客服聊天机器人与 Copilot 类应用，用户支付了更高费用，期望快速且一致的响应。

* **实时决策引擎**：需要高度可靠、低延迟结果的系统，例如实时工单分诊或欺诈检测。

* **高级客户功能**：需要为付费客户保证更高服务级别目标（SLO）的开发者。


### 速率限制

尽管优先层级的消耗会计入[交互式流量总速率限制](https://aistudio.google.com/rate-limit)，但它拥有独立的速率限制。优先推理的默认速率限制为 **模型 / 层级标准速率限制的 0.3 倍**。

### 优雅降级逻辑

如果因拥塞而超出优先层级限制，溢出请求会**自动且优雅地**降级为标准处理，而不是以 503 或 429 错误失败。被降级的请求按标准费率计费，而不是优先层级的溢价费率。

### 客户端责任

* **响应监控**：开发者应监控 API 响应中的 `x-gemini-service-tier` 响应头，以判断请求是否正被频繁降级为 `standard`。

* **重试**：客户端必须为标准错误（例如 `DEADLINE_EXCEEDED`）实现重试逻辑 / 指数退避。


## 价格

优先推理的价格比[标准 API](/docs/pricing)高 75-100%，并按 token 计费。

## 支持的模型

以下模型支持优先推理：

| 模型 | 优先推理 |
| --- | :---: |
| [Gemini 4 Carbon](/docs/models/gemini-4-carbon) | ✔️ |
| [Gemini 4 Argon](/docs/models/gemini-4-argon) | ✔️ |
| [Gemini 4 Neon](/docs/models/gemini-4-neon) | ✔️ |
| [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen) | ✔️ |
| [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash) | ✔️ |
| [Gemini 3.6 Flash](/docs/models/gemini-3.6-flash) | ✔️ |
| [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite) | ✔️ |
| [Gemini 3.1 Flash-Lite](/docs/models/gemini-3.1-flash-lite) | ✔️ |
| [Gemini 3.1 Pro Preview](/docs/models/gemini-3.1-pro-preview) | ✔️ |
| [Gemini 3 Flash Preview](/docs/models/gemini-3-flash-preview) | ✔️ |
| [Gemini 2.5 Flash-Lite](/docs/models/gemini-2.5-flash-lite) | ✔️ |

## 下一步

* [Flex 推理](/docs/flex-inference)，用于降低成本。
* [Tokens](/docs/tokens)：了解 token。
