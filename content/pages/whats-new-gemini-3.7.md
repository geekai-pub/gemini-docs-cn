---
title: Gemini 3.7 新特性
description: 回顾 Gemini 3.7 Flash 的模型规格、快速开始示例、推理级别调节与 Antigravity 智能体支持。
updated: 2026-12-11
---

:::warning
 **已弃用：** Gemini 3.7 Flash
(`gemini-3.7-flash`) 已弃用，由
[Gemini 3.8 Flash（`gemini-3.8-flash`）](/docs/whats-new-gemini-3.8)取代。它已不再
能在 Google AI Studio 中选择，向
`gemini-3.7-flash` 发出的 API 请求会自动路由到 `gemini-3.8-flash`。
请将模型字符串更新为 `gemini-3.8-flash`，并查阅
[Gemini 3.8 Flash 指南](/docs/whats-new-gemini-3.8)。
:::


**Gemini 3.7 Flash**（`gemini-3.7-flash`）是 Gemini 3 系列中的上一代 Flash 模型，
现已弃用并自动路由到
[Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)。

本指南保留下来供参考，记录了 Gemini 3.7 Flash 引入的能力与变更。

## 模型概览

| 模型 | 模型 ID | 默认思考级别 | 说明 |
| :--- | :--- | :---: | :--- |
| Gemini 3.7 Flash（已弃用） | `gemini-3.7-flash` | `medium` | 为编码、智能体工作流和多步执行打造的上一代 Flash 模型。已被 [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)取代。 |

Gemini 3.7 Flash 支持 1M token 的上下文窗口、64k 最大输出 token、可调节的思考级别（`low`、`medium`、`high`），以及和 3.6 Flash 相同的一套内置工具。

完整规格请参阅
[Gemini 3.7 Flash 模型页面](/docs/models/gemini-3.7-flash)。

## 快速开始


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.7-flash",
    input="Write a responsive navigation component in React with smooth animations and dark mode toggle."
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-3.7-flash",
  input: "Write a responsive navigation component in React with smooth animations and dark mode toggle.",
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
    CreateModelInteraction req = CreateModelInteraction.builder()
        .model(Model.of("gemini-3.7-flash"))
        .input(InteractionsInput.of("Write a responsive navigation component in React with smooth animations and dark mode toggle."))
        .build();
    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(req)).interaction().get();
    System.out.println(interaction.outputText().orElse(""));
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "model": "gemini-3.7-flash",
    "input": "Write a responsive navigation component in React with smooth animations and dark mode toggle."
  }'
```

:::


## Gemini 3.7 Flash 的新特性

* **编码与智能体任务：** 在真实软件工程和智能体基准上质量显著提升，改进问题解决率并减少失败的智能体循环。
* **Web 开发与更强的设计一致性：** 可直接根据设计稿生成更高还原度的桌面端和 Web 应用代码，在设计遵从度以及对照设计稿审计现有代码库、验证 1:1 设计一致性方面都有大幅提升。

## 理解推理级别

Gemini 3.7 Flash 让开发者可以通过调整模型的思考级别，灵活控制延迟与智能程度：

* **低思考强度**：缩短对延迟敏感任务的作答时间，例如事件响应流水线、实时聊天、撰写草稿和快速数据分析。
* **中（默认）：** 对大多数任务而言质量最佳。推荐用于复杂代码和智能体用例，首次通过率更高。
* **高思考强度**：最大化模型的思考与工具使用能力。最适合复杂推理、高难度数学以及困难的编码和智能体任务。允许更长的思考与函数调用，但会带来更高的 token 消耗和成本。

在 Gemini 3.7 Flash 中配置思考级别的方法：

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.7-flash",
    input="Analyze this payment processing pipeline for race conditions during retry attempts and rewrite the transaction locks safely.",
    generation_config={
        "thinking_level": "medium"  # Balanced reasoning effort for complex tasks
    }
)

print(interaction.output_text)
```

多语言代码示例（JavaScript、Java、Go、REST）以及深入的推理概念，请参阅 [Gemini 3.8 Flash 中理解推理级别](/docs/whats-new-gemini-3.8#understanding-reasoning-levels)。

## Antigravity 智能体支持

Gemini 3.7 Flash 引入了对 Gemini Managed Agents 中 [Antigravity 智能体](/docs/antigravity-agent)以及 [Google Antigravity SDK](https://antigravity.google/docs/sdk/overview/) 的支持。

最新的代码示例与默认智能体配置，请参阅 [Antigravity 智能体指南](/docs/antigravity-agent)和 [Gemini 3.8 Flash 指南](/docs/whats-new-gemini-3.8#updated-antigravity-agent)。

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

* 在[模型概览](/docs/models)中查阅 API 规格。
* 在 [Interactions API 指南](/docs/interactions-overview)中探索多智能体编排。
* 在 [Google AI Studio](https://aistudio.google.com/) 中测试并优化提示词。
