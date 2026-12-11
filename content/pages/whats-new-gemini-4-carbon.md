---
title: Gemini 4 Carbon 新特性
description: Gemini 4 Carbon 的新特性一览：模型能力、与 Neon/Hydrogen 的选型对比、思考层级、长解码、托管智能体支持、迁移清单与价格。
updated: 2026-12-11
---

Gemini 4 Carbon（`gemini-4-carbon`）是我们最强的推理模型，专为跨复杂软件工程、多模态知识工作、科学推理和网络安全防御的持续智能体工作流而打造。面对难题时，Carbon 会消耗更多思考 tokens 来探索假设、验证工作并检查边界情况，然后才作答。


:::note
使用你的编码智能体迁移到 Gemini 4 Carbon：

```prompt
Migrate this project to gemini-4-carbon using https://aistudio.google.com/docs/models/gemini-4-carbon and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


**Gemini 4 Carbon** 在 Gemini API 的付费层和 Google AI Studio 中均可用。它支持统一的 100 万 tokens 上下文窗口、最长 100 万 tokens 的长解码，以及可调节的思考层级（`low`、`medium`、`high`）。


:::cards
- [在 AI Studio 中构建](https://aistudio.google.com/apps?model=gemini-4-carbon) — 使用 Gemini 4 Carbon 构建并验证全栈 Web 应用与 3D 应用。
- [开发者指南](https://aistudio.google.com/learn/gemini-4-carbon-developer-guide) — 阅读针对 Gemini 4 Carbon 的实用提示词技巧与多智能体模式。
- [模型卡片](/docs/models/gemini-4-carbon) — 查看 token 限制、支持的能力与完整规格。
:::


**本指南**介绍 Gemini 4 Carbon 的新特性、如何在 Gemini 4 各模型间选择、API 变更、代码示例以及迁移指导。

## 新模型

| 模型 | 模型 ID | 默认思考层级 | 价格 | 说明 |
| :--- | :--- | :---: | :--- | :--- |
| Gemini 4 Carbon | `gemini-4-carbon` | `medium` | 见下方[价格](/docs/whats-new-gemini-4-carbon#pricing)。 | 我们最强的推理模型，专为持续的智能体编码、多模态知识工作、科学发现和网络安全防御而打造。 |

完整细节请参阅 [Gemini 4 Carbon 模型页面](/docs/models/gemini-4-carbon)和[最新 Gemini 模型](/docs/latest-model)。完整的价格细节请参阅本页的[价格部分](/docs/whats-new-gemini-4-carbon#pricing)或[价格页面](/docs/pricing#gemini-4-carbon)。

## 快速开始

使用以下示例向 `gemini-4-carbon` 发送请求，采用推荐的默认 `thinking_level`（`medium`）以及 64K 的输出 token 上限：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="Write a three.js script that renders a realistic 3D black hole with gravitational lensing."
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-carbon",
  input: "Write a three.js script that renders a realistic 3D black hole with gravitational lensing.",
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
    "model": "gemini-4-carbon",
    "input": "Write a three.js script that renders a realistic 3D black hole with gravitational lensing."
  }'
```

:::


## Gemini 4 Carbon 的新特性

* **扩展的验证与智能体编码：** 在复杂代码库、前端 UI 设计和 3D 场景中运行更深入的构建-验证循环，定位根本原因并对照测试检查修复。
* **多模态知识工作的更高精度：** 在密集的 PDF、电子表格、幻灯片和工作区数据中提供更强的来源依据、更少的无依据论断，并严格遵循输出 schema。
* **科学与网络安全推理：** 在形式化证明、实验数据分析、漏洞发现和根因补丁方面表现更佳。
* **统一的 100 万上下文窗口与长解码：** 输入、思考和输出 tokens 共享同一个 1,048,576 tokens 的窗口，单次响应现在可以超过 64K tokens，最多可达 100 万 tokens 减去你的输入。参见[长解码](/docs/long-decode)。
* **在 Managed Agents 中受支持：** Gemini Managed Agents 中的 [Antigravity 智能体](/docs/antigravity-agent)现在支持 `gemini-4-carbon`。

## 在 Carbon、Neon、Hydrogen 及其他模型之间选择

Gemini 4 Carbon、[Gemini 4 Neon](/docs/whats-new-gemini-4-neon)和 [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen)共享相同的 100 万统一上下文窗口、长解码架构和内置工具：

* **Gemini 4 Carbon（`gemini-4-carbon`）：** 专为挑战推理深度极限的任务而打造。Carbon 每轮会消耗更多思考 tokens 来充分探索并验证工作，这会增加每轮的 token 用量和延迟。适用于复杂的根因调试、架构设计、密集的多模态综合、科学证明和安全审计。
* **Gemini 4 Neon（`gemini-4-neon`）：** 以快速完成端到端任务的方式带来前沿级智能（每 100 万 tokens $3.00 / $15.00，仅付费层可用），覆盖复杂软件工程、知识工作和科学工作流。
* **Gemini 4 Hydrogen（`gemini-4-hydrogen`）：** 快速且经济（每 100 万 tokens $1.50 / $7.50，另有免费层），适用于日常编码、交互式应用、多模态文档和并行子智能体执行。

并排对比与多模型编排示例，请参阅[选择模型](/docs/choosing-a-model)和[最新 Gemini 模型](/docs/latest-model#compare-models)。

## 理解思考层级

[思考层级](/docs/thinking)是你在 Gemini 4 Carbon 中控制质量、延迟和 token 用量的主要手段：

| 思考层级 | Token 用量 | 适用场景 |
| :--- | :--- | :--- |
| `low` | tokens 最少，延迟最低 | 较简单的任务和对成本敏感的工作。也适用于需要轻度思考的分析与写作任务。在困难任务上质量可能下降。 |
| `medium`（默认） | 均衡 | 推荐用于大多数任务，包括复杂代码和智能体用例。 |
| `high` | tokens 最多，首个 token 最慢 | 复杂推理、困难的数学和科学问题，以及最难的代码或智能体任务。与长解码搭配使用效果很好，适合长输出。 |

在三个层级上都运行你的评估，然后选择能满足质量要求的最低层级。要了解更多，请参阅[思考指南](/docs/thinking)。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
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
  model: "gemini-4-carbon",
  input: "Analyze this payment processing pipeline for race conditions during retry attempts and rewrite the transaction locks safely.",
  generation_config: {
    thinking_level: "medium", // Balanced reasoning effort for complex tasks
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
    "model": "gemini-4-carbon",
    "input": "Analyze this payment processing pipeline for race conditions during retry attempts and rewrite the transaction locks safely.",
    "generation_config": {
      "thinking_level": "medium"
    }
  }'
```

:::


## 更大的输出与长解码

Gemini 4 Carbon 可以面对困难的数学、科学和编码问题思考更久。

* **使用 `thinking_level` 控制推理深度：** `thinking_level` 决定模型在作答前推理的深度。`max_output_tokens` 限制你的思考 tokens 与输出 tokens 之和。一旦思考加输出达到 `max_output_tokens`，响应就会停止，因此请把它设得足够高，为最终答案留出空间。
* **借助后台执行生成超过 64K 的 tokens：** 标准的同步响应会在 65,536 tokens 处停止。要生成更长的响应，请设置 `background=True` 并把 `max_output_tokens` 提高到 65,536 以上（最高可到统一的 100 万 tokens 上下文窗口减去你的输入 tokens）。我们的服务器会以 64K tokens 的续写跳跃为你生成响应。每次跳跃都会在 `interaction.steps` 中增加一个 `model_output` 步骤，因此在交互完成时，请把所有 `model_output` 步骤中的文本拼接起来。


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="Write a complete, rigorous proof of the prime number theorem.",
    background=True,
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)

while interaction.status in ("in_progress", "queued"):
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)

# Each hop adds a model_output step, so join the text of all of them.
text = "".join(
    content.text
    for step in interaction.steps
    if step.type == "model_output"
    for content in step.content
    if content.type == "text"
)
print(text)
print("Status:", interaction.status)
print("Usage:", interaction.usage)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

let interaction = await client.interactions.create({
  model: "gemini-4-carbon",
  input: "Write a complete, rigorous proof of the prime number theorem.",
  background: true,
  generation_config: {
    max_output_tokens: 262144,
    thinking_level: "high",
  },
});

while (interaction.status === "in_progress" || interaction.status === "queued") {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  interaction = await client.interactions.get(interaction.id);
}

// Each hop adds a model_output step, so join the text of all of them.
const text = interaction.steps
  .filter((step) => step.type === "model_output")
  .flatMap((step) => step.content ?? [])
  .filter((content) => content.type === "text")
  .map((content) => content.text)
  .join("");
console.log(text);
console.log("Status:", interaction.status);
console.log("Usage:", interaction.usage);
```

@tab REST

```bash
ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-carbon",
    "input": "Write a complete, rigorous proof of the prime number theorem.",
    "background": true,
    "generation_config": {
      "max_output_tokens": 262144,
      "thinking_level": "high"
    }
  }' | jq -r '.id')

while true; do
  RESP=$(curl -s "https://generativelanguage.googleapis.com/v1beta/interactions/$ID" \
    -H "x-goog-api-key: $GEMINI_API_KEY")
  STATUS=$(echo "$RESP" | jq -r '.status')
  if [[ "$STATUS" != "in_progress" && "$STATUS" != "queued" ]]; then
    echo "$RESP" | jq -r '[.steps[]? | select(.type == "model_output") | .content[]? | select(.type == "text") | .text] | join("")'
    break
  fi
  sleep 5
done
```

:::


:::note
如果你设置了 `background: true` 但没有定义 `max_output_tokens`，服务器会在 64K tokens 后停止。
:::


**后台执行**是运行长解码的推荐方式。它在服务端运行续写循环，直到模型完成或达到 `max_output_tokens`。如果你需要对重试、退避和错误处理进行更细粒度的控制（或者不希望交互被存储），可以使用 [Interactions API](/docs/long-decode#client-side-continuation)或 [GenerateContent API](/docs/long-decode?generate-content=true) 中的客户端续写。关于流式传输、重连、token 计数以及何时使用长解码，请参阅[长解码指南](/docs/long-decode)。

### 设置输出 token 上限

`max_output_tokens` 设置一次响应中思考 tokens 与输出 tokens 的最大合计值。请把它设得足够高，以免思考过程把答案截断；同时也要足够低，以便在困难提示词耗尽全部额度时限制开销。

可以将以下取值作为起点：

* **标准任务：** 保持默认的 65,536，或不设置任何值。
* **现有应用的上限低于 32K：** 将 `max_output_tokens` 提高到至少 32,768。Gemini 4 Carbon 可能比早期模型在思考上消耗更多额度。若希望使用更少的 tokens，请改为降低思考层级。
* **复杂推理与编码：** 设置 `background: true`，并将 `max_output_tokens` 设为 131,072 或 262,144，最高可达 1,048,576 减去你的输入 tokens。

## Managed Agents 中的 Gemini 4 Carbon

Gemini Managed Agents 中的 [Antigravity 智能体](/docs/antigravity-agent)支持 Gemini 4 Carbon。要使用它，请在 `agent_config` 中设置模型：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input=(
        "Audit https://web.dev for performance, Core Web Vitals, and SEO. "
        "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. "
        "Check search indexing with Google Search for site:web.dev. "
        "Format the output as a side-by-side scorecard table with prioritized fixes."
    ),
    environment="remote",
    agent_config={
        "type": "antigravity",
        "model": "gemini-4-carbon",
    },
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  agent: "antigravity-preview-09-2026",
  input:
    "Audit https://web.dev for performance, Core Web Vitals, and SEO. " +
    "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. " +
    "Check search indexing with Google Search for site:web.dev. " +
    "Format the output as a side-by-side scorecard table with prioritized fixes.",
  environment: "remote",
  agent_config: {
    type: "antigravity",
    model: "gemini-4-carbon",
  },
}, { timeout: 300000 });

console.log(interaction.output_text);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Audit https://web.dev for performance, Core Web Vitals, and SEO. Query Google'\''s PageSpeed Insights API for both Mobile and Desktop strategies. Check search indexing with Google Search for site:web.dev. Format the output as a side-by-side scorecard table with prioritized fixes.",
    "environment": "remote",
    "agent_config": {
      "type": "antigravity",
      "model": "gemini-4-carbon"
    }
  }'
```

:::


**更多选项**请参阅 Antigravity 智能体指南中的[模型选择](/docs/antigravity-agent#model-selection)。

## 迁移清单


:::note
用编码智能体自动化完成此次迁移。如果你使用的编码智能体支持技能（例如 Antigravity），请安装 [gemini-api-dev 技能](/docs/coding-agents#gemini-api-dev)并运行：

```none
/gemini-api-dev migrate my app to Gemini 4 Carbon
```
:::


### 从 Gemini 4 Argon 迁移

Gemini 4 Argon（`gemini-4-argon`）已[弃用](/docs/deprecations#gemini-4-models)。自 2026 年 12 月 15 日起，所有发往 `gemini-4-argon` 的 API 请求将自动路由到 `gemini-4-carbon`。Standard、Batch、Flex 和 Priority 费率保持一致。升级无需更改请求 schema：

* **更新模型 ID：** 将模型字符串从 `gemini-4-argon` 改为 `gemini-4-carbon`（包括 Managed Agents 中任何 `agent_config` 的模型覆盖）。
* **为更久的思考留出余量：** 在复杂任务上，Carbon 每轮消耗的思考 tokens 多于 Argon。将 `thinking_level` 保持为 `medium`（默认），或设为 `low` 以降低延迟。把 `max_output_tokens` 提高到至少 32,768，并增加 HTTP 超时（或设置 `background=True`）。
* **在对速度敏感的场景使用 Neon 或 Hydrogen：** 对于复杂的编码、知识工作和科学任务，若要更快完成端到端任务，请使用 [`gemini-4-neon`](/docs/whats-new-gemini-4-neon)（每 100 万 tokens $3.00 / $15.00）。日常编码与交互式循环请使用 [`gemini-4-hydrogen`](/docs/whats-new-gemini-4-hydrogen)。

### 从 Gemini 3 及更早版本迁移

* **更新模型 ID：** 将目标模型字符串改为 `gemini-4-carbon`。
* **检查 `max_output_tokens`：** 如果你目前显式设置了它，请考虑调高。我们建议至少设为 32,768，因为 Gemini 4 Carbon 可能在思考上消耗更多额度。
* **配置思考层级：** 选择 `low`、`medium`（默认）或 `high`，并在三个层级上测试你的工作负载。
* **停止使用显式上下文缓存：** Gemini 4 Carbon 不支持显式缓存（`cachedContents` / `caches.create`）。请从请求中移除创建或引用 `cached_content` 的调用。[隐式缓存](/docs/caching)对至少 4,096 tokens 的提示词默认启用，缓存命中时可将缓存输入 tokens 折扣 95%。
* **移除采样参数：** 从请求中移除 `temperature`、`top_p` 和 `top_k`。即使传入也会被忽略。
* **对长输出使用后台执行：** 对于需要超过 64K tokens 的任务，请将 `background` 设为 true，并将 `max_output_tokens` 设为大于 65,536。
* **增加客户端超时：** 困难提示词可能需要数分钟。请使用后台执行，或将 HTTP 客户端超时设为至少 15 分钟。
* **把对话状态保存在服务端：** 多轮对话和 function calling 对话请使用 `previous_interaction_id`。
* **重新评估成本估算：** 模型处理的每个 token 都会计费，包括使用 grounding 时的内部工具系统指令与函数声明（参见[价格](/docs/whats-new-gemini-4-carbon#pricing)）。

## 价格


:::note
Gemini 4 Carbon 不在免费层提供。模型处理的每个 token 都会计入并计费，包括思考 tokens，以及使用 grounding 时的内部工具系统指令与函数声明。
:::


:::tabs

@tab Tab

| 功能 | 免费层 | 付费层，每 100 万 tokens（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $4.00 |
| 输出价格（含思考 tokens） | 不可用 | $20.00 |
| 上下文缓存价格 | 不可用 | $0.20，仅支持隐式缓存（不支持显式缓存）。 |
| 使用 Google 搜索进行 Grounding* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)1,500 次请求/天约束）。 |
| 使用 Google 地图进行 Grounding | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户提交给 Gemini 的请求可能会产生一次或多次 Google 搜索查询。每次实际执行的搜索查询都会向你收费。

@tab Tab

| 功能 | 免费层 | 付费层，每 100 万 tokens（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $2.00 |
| 输出价格（含思考 tokens） | 不可用 | $10.00 |
| 上下文缓存价格 | 不可用 | $0.10，仅支持隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |

@tab Tab

| 功能 | 免费层 | 付费层，每 100 万 tokens（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $2.00 |
| 输出价格（含思考 tokens） | 不可用 | $10.00 |
| 上下文缓存价格 | 不可用 | $0.10，仅支持隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |

@tab Tab

| 功能 | 免费层 | 付费层，每 100 万 tokens（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $7.20 |
| 输出价格（含思考 tokens） | 不可用 | $36.00 |
| 上下文缓存价格 | 不可用 | $0.36，仅支持隐式缓存（不支持显式缓存）。 |
| 使用 Google 搜索进行 Grounding* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)1,500 次请求/天约束）。 |
| 使用 Google 地图进行 Grounding | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户提交给 Gemini 的请求可能会产生一次或多次 Google 搜索查询。每次实际执行的搜索查询都会向你收费。

:::


## 其他模型

* [选择模型](/docs/choosing-a-model)
* [最新 Gemini 模型](/docs/latest-model)
* [Gemini 4 Neon](/docs/whats-new-gemini-4-neon)
* [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen)
* [Gemini 4 Argon](/docs/whats-new-gemini-4-argon)
* [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)
* [Gemini 3.6 Flash 与 3.5 Flash-Lite](/docs/whats-new-gemini-3.6)
* [查看所有模型](/docs/models)

## 后续步骤

* 阅读 [Gemini 4 Carbon 开发者指南](https://aistudio.google.com/learn/gemini-4-carbon-developer-guide)，了解提示词技巧与多智能体模式。
* 阅读[长解码指南](/docs/long-decode)，了解流式传输、重连和 token 计数。
* 在[思考指南](/docs/thinking)中了解思考层级与思考摘要的工作方式。
* 在[后台执行指南](/docs/background-execution)中了解长时间运行的任务。
* 在[文档理解指南](/docs/document-processing#office-documents)中处理 Word、PowerPoint 和 Excel 文件。
* 在 [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-carbon) 中测试并优化提示词。
