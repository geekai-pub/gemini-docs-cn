---
title: Gemini 4 Argon 新特性
description: 回顾 Gemini 4 Argon 的模型规格、思考级别、长解码与后台执行、托管智能体集成、迁移清单与定价。
updated: 2026-12-11
---

:::warning
Gemini 4 Argon（`gemini-4-argon`）
[已弃用](/docs/deprecations#gemini-4-models)。自 2026 年 12 月 15 日起，
它将不再能在 Google AI Studio 中选择。发往
`gemini-4-argon` 的 API 请求将按
[Gemini 4 Carbon 价格](/docs/pricing#gemini-4-carbon)自动路由到
[Gemini 4 Carbon（`gemini-4-carbon`）](/docs/whats-new-gemini-4-carbon)。请将模型字符串
更新为 `gemini-4-carbon`，或使用
[Gemini 4 Neon（`gemini-4-neon`）](/docs/whats-new-gemini-4-neon)以获得更快的
响应。请在 2026 年 12 月 15 日之前查阅
[Gemini 4 Carbon 迁移指南](/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon)
或
[Gemini 4 Neon 迁移指南](/docs/whats-new-gemini-4-neon#migrate-from-gemini-4)。
:::


**Gemini 4 Argon**（`gemini-4-argon`）是一个已弃用的 Gemini 4 前沿推理模型。自 2026 年 12 月 15 日起，API 请求会自动路由到 [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)。它支持统一的 1M token 上下文窗口、最长 1M token 的长解码，以及可调节的思考级别（`low`、`medium`、`high`）。

本指南保留下来供参考，说明了 Gemini 4 Argon 的特性、API 变更、代码示例和迁移细节。

## 新模型

| 模型 | 模型 ID | 默认思考级别 | 定价 | 说明 |
| :--- | :--- | :---: | :--- | :--- |
| Gemini 4 Argon（已弃用） | `gemini-4-argon` | `medium` | 参见下文[定价](/docs/whats-new-gemini-4-argon#pricing)。 | 已弃用的 Gemini 4 前沿推理模型。自 2026 年 12 月 15 日起，API 请求会自动路由到 [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)。 |

完整详情请参阅 [Gemini 4 Argon 模型页面](/docs/models/gemini-4-argon)和[最新 Gemini 模型](/docs/latest-model)。完整定价详情，请参阅本页的[定价一节](/docs/whats-new-gemini-4-argon#pricing)或[定价页面](/docs/pricing#gemini-4-argon)。

## 快速开始

使用以下示例向 `gemini-4-argon` 发送请求，采用推荐的默认 `thinking_level`（`medium`）和 64K 输出 token 上限：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-argon",
    input="Write a three.js script that renders a realistic 3D black hole with gravitational lensing."
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-argon",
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
    "model": "gemini-4-argon",
    "input": "Write a three.js script that renders a realistic 3D black hole with gravitational lensing."
  }'
```

:::


## Gemini 4 Argon 的新特性

* **统一的 1M 输入输出 token 上限：** 输入、思考和输出共享一个 1,048,576 token 的窗口。
* **长解码：** 单次响应现在可以超过 64K token，最多可达 1M token 减去你的输入。参见[长解码](/docs/long-decode)。
* **智能体化视频理解：** [智能体化视频理解](/docs/video-understanding#agentic-video-understanding)现已正式可用。
* **托管智能体支持：** Gemini Managed Agents 中的 [Antigravity 智能体](/docs/antigravity-agent)现已支持 Gemini 4 Argon。

更多详情请参阅 [Gemini 4 Argon 模型页面](/docs/models/gemini-4-argon)。定价详情请参阅[定价一节](/docs/whats-new-gemini-4-argon#pricing)。

## 在 Carbon、Argon 与其他模型之间选择

Gemini 4 Argon 与 [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)共享相同的 1M 统一上下文窗口、内置工具和按 token 计费的价格。主要区别在于每个模型每轮消耗多少思考 token：

* **Gemini 4 Carbon（`gemini-4-carbon`）：** 为将推理深度推向极限的任务而打造。Carbon 每轮消耗更多思考 token 来深入探索并验证工作，相较于 Argon 会增加每轮 token 用量和延迟。适用于复杂的根因调试、架构设计、稠密多模态综合、科学证明和安全审计。

* **Gemini 4 Argon（`gemini-4-argon`）：** 我们高效的 Gemini 4 前沿推理模型，非常适合大多数高级软件工程和知识工作任务。在交互式编码、日常功能开发和快速生产循环中，它以比 Carbon 更快的响应和更低的每轮 token 消耗提供 Gemini 4 的智能。

* **Gemini 4 Hydrogen（`gemini-4-hydrogen`）：** 快速且高性价比（每 1M token $1.50 / $7.50，另有免费层级），适合日常编码、交互式应用、多模态文档和并行子智能体执行。


并排对比与多模型编排示例，请参阅[选择模型](/docs/choosing-a-model)和[最新 Gemini 模型](/docs/latest-model#compare-models)。

## 理解思考级别

[思考级别](/docs/thinking)是你在 Gemini 4 Argon 中控制质量、延迟和 token 用量的主要手段：

| 思考级别 | token 用量 | 适用场景 |
| :--- | :--- | :--- |
| `low` | token 最少，延迟最低 | 较简单的任务和对成本敏感的工作。也适合需要轻度思考的分析和写作任务。在困难任务上质量可能下降。 |
| `medium`（默认） | 均衡 | 推荐用于大多数任务，包括复杂代码和智能体用例。 |
| `high` | token 最多，首 token 最慢 | 复杂推理、高难度数学与科学，以及最困难的代码或智能体任务。搭配长解码可产出很长的输出。 |

在全部三个级别上运行你的评估，然后选择能满足你质量门槛的最低级别。要了解更多，请参阅[思考指南](/docs/thinking)。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-argon",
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
  model: "gemini-4-argon",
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
    "model": "gemini-4-argon",
    "input": "Analyze this payment processing pipeline for race conditions during retry attempts and rewrite the transaction locks safely.",
    "generation_config": {
      "thinking_level": "medium"
    }
  }'
```

:::


## 更长的输出与长解码

Gemini 4 Argon 可以就高难度数学、科学和编码问题进行更长时间的思考。

* **使用 `thinking_level` 控制推理深度：** `thinking_level` 设定模型作答前推理的深度。`max_output_tokens` 限制你的思考与输出 token 之和。一旦思考加输出达到 `max_output_tokens`，响应就会停止，因此请设置得足够高，为最终答案留出空间。
* **通过后台执行生成超过 64K token 的内容：** 标准的同步响应会在 65,536 token 处停止。要生成更长的响应，请设置 `background=True`，并把 `max_output_tokens` 提高到 65,536 以上（最多到统一的 1M token 上下文窗口减去你的输入 token）。我们的服务器会以 64K token 的续写跳为你生成响应。每一跳都会向 `interaction.steps` 添加一个 `model_output` 步骤，因此在交互完成后，请把所有 `model_output` 步骤中的文本拼接起来。


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-argon",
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
  model: "gemini-4-argon",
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
    "model": "gemini-4-argon",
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
如果你设置了 `background: true` 但没有定义 `max_output_tokens`，服务器会在 64K token 后停止。
:::


**后台执行**是运行长解码的推荐方式。它会在服务器端运行续写循环，直到模型完成或达到 `max_output_tokens`。如果你需要对重试、退避和错误处理进行更精细的控制（或者不想让交互被存储），可以使用 [Interactions API](/docs/long-decode#client-side-continuation) 或 [GenerateContent API](/docs/long-decode?generate-content=true) 中的客户端续写。关于流式输出、重连、token 计数以及何时使用长解码，请参阅[长解码指南](/docs/long-decode)。

### 设置输出 token 上限

`max_output_tokens` 设定一次响应中思考与输出 token 合计的最大值。请设置得足够高，以免思考截断答案；同时也要足够低，以便在困难的提示词耗尽它时限制开支。

可以把以下取值作为起点：

* **标准任务：** 保持默认的 65,536，或者不设置任何值。
* **上限低于 32K 的现有应用：** 把 `max_output_tokens` 至少提高到 32,768。Gemini 4 Argon 在思考上可能比更早的模型占用更多上限额度。要减少 token 用量，请改为降低思考级别。
* **复杂推理与编码：** 设置 `background: true`，并把 `max_output_tokens` 设为 131,072 或 262,144，最高可达 1,048,576 减去你的输入 token。

## 托管智能体中的 Gemini 4 Argon

Gemini Managed Agents 中的 [Antigravity 智能体](/docs/antigravity-agent)支持 Gemini 4 Argon。要使用它，请在 `agent_config` 中设置模型：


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
    agent_config={
        "type": "antigravity",
        "model": "gemini-4-argon",
    },
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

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
    model: "gemini-4-argon",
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
      "model": "gemini-4-argon"
    }
  }'
```

:::


**更多选项**请参阅 Antigravity 智能体指南中的[模型选择](/docs/antigravity-agent#model-selection)。

## 迁移清单


:::note
Gemini 4 Argon 已弃用，并自 2026 年 12 月 15 日起路由到 `gemini-4-carbon`。升级步骤请参阅[从 Gemini 4 Argon 迁移](/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon)。你也可以通过安装 [gemini-api-dev 技能](/docs/coding-agents#gemini-api-dev)并用编码智能体自动完成更新，运行：

```none
/gemini-api-dev migrate my app from gemini-4-argon to gemini-4-carbon
```
:::


### 迁移到 gemini-4-argon

Gemini 4 Argon 已弃用，因此本页不再列出迁移到它的步骤。请改为遵循以下指南之一：

* [从 Gemini 4 Argon 迁移到 Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon)
* [迁移到 Gemini 4 Neon](/docs/whats-new-gemini-4-neon#migrate-from-gemini-4)

## 定价


:::note
Gemini 4 Argon 不在免费层级提供。模型处理的每个 token 都会被计数并计费，包括思考 token，以及使用接地的内部工具系统指令和函数声明。
:::


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级，每 1M token（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $4.00 |
| 输出价格（含思考 token） | 不可用 | $20.00 |
| 上下文缓存价格 | 不可用 | $0.20，仅支持隐式缓存（不支持显式缓存）。 |
| 使用 Google 搜索接地* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 使用 Google 地图接地 | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能导致对 Google 搜索的一次或
   多次查询。每次单独执行的搜索
   查询都会向你收费。

@tab 标签

| 功能 | 免费层级 | 付费层级，每 1M token（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $2.00 |
| 输出价格（含思考 token） | 不可用 | $10.00 |
| 上下文缓存价格 | 不可用 | $0.10，仅支持隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级，每 1M token（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $2.00 |
| 输出价格（含思考 token） | 不可用 | $10.00 |
| 上下文缓存价格 | 不可用 | $0.10，仅支持隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级，每 1M token（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $7.20 |
| 输出价格（含思考 token） | 不可用 | $36.00 |
| 上下文缓存价格 | 不可用 | $0.36，仅支持隐式缓存（不支持显式缓存）。 |
| 使用 Google 搜索接地* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 使用 Google 地图接地 | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能导致对 Google 搜索的一次或
   多次查询。每次单独执行的搜索
   查询都会向你收费。

@tab 标签

:::note
Gemini API 贡献者层级以私密预览的形式提供，
   仅限受邀用户。其速度与可靠性等同于
   [标准层级推理](/docs/optimization)。符合条件的用户会收到
   邮件邀请，并可在 AI Studio 中看到相关提示。
:::


| 功能 | 免费层级 | 付费层级，每 1M token（美元）* |
| --- | --- | --- |
| 输入价格 | 不可用 | $2.00 |
| 输出价格（含思考 token） | 不可用 | $10.00 |
| 上下文缓存价格 | 不可用 | $0.10，仅支持隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | 不可用 | [是](/docs/logs-policy#contributor-tier) |


*折扣和模型可用性可能会发生变化。

:::


## 其他模型

* [选择模型](/docs/choosing-a-model)
* [最新 Gemini 模型](/docs/latest-model)
* [Gemini 4 Neon](/docs/whats-new-gemini-4-neon)
* [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen)
* [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)
* [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)
* [Gemini 3.6 Flash 与 3.5 Flash-Lite](/docs/whats-new-gemini-3.6)
* [查看所有模型](/docs/models)

## 后续步骤

* 阅读[长解码指南](/docs/long-decode)，了解流式输出、重连和 token 计数。
* 在[思考指南](/docs/thinking)中了解思考级别和思考摘要的工作方式。
* 在[后台执行指南](/docs/background-execution)中了解长时间运行的任务。
* 在 [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-carbon) 中用 Gemini 4 Carbon 测试并优化提示词。
