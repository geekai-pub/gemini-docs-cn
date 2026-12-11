---
title: Gemini 4 Hydrogen 新特性
description: Gemini 4 Hydrogen 为日常编码与智能体工作流带来前沿智能、速度与效率，并新增 xhigh 思考等级。
updated: 2026-12-11
---

Gemini 4 Hydrogen（`gemini-4-hydrogen`）将前沿智能带给每一个人，并为日常编码与智能体工作流提供速度与效率。


:::note
使用你的编码智能体迁移到 Gemini 4 Hydrogen：

```prompt
Migrate this project to gemini-4-hydrogen using https://aistudio.google.com/docs/models/gemini-4-hydrogen and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


`gemini-4-hydrogen` 在 Google AI Studio 和 Gemini API（GenerateContent 与 Interactions API 均支持）的免费层和付费层均可使用。与其他 Gemini 4 模型（[Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon) 和 [Gemini 4 Neon](/docs/whats-new-gemini-4-neon)）一样，它具备统一的 1M token 上下文窗口，以及最高 1M token 的长解码能力。它还在 `low`、`medium` 和默认的 `high` 之外新增了第四个思考等级 [`xhigh`](/docs/thinking#understanding-thinking-levels)。


:::cards
- [在 AI Studio 中构建](https://aistudio.google.com/apps?model=gemini-4-hydrogen) — 在 AI Studio Build 中构建全栈 Web 应用。
- [从 3.8 Flash 迁移](/docs/whats-new-gemini-4-hydrogen#migrate-from-gemini-3-8-flash) — 使用 Gemini 3.8 Flash 迁移检查表升级现有工作负载。
- [模型卡片](/docs/models/gemini-4-hydrogen) — 查看 token 限制、支持的能力与完整规格。
:::


本指南介绍 Gemini 4 Hydrogen 的新特性、API 变更、代码示例与迁移指引。

## 新模型

| 模型 | 模型 ID | 思考等级 | 价格 |
| :--- | :--- | :--- | :--- |
| Gemini 4 Hydrogen | `gemini-4-hydrogen` | `low`、`medium`、`high`（默认）、`xhigh` | 见下方[价格](/docs/whats-new-gemini-4-hydrogen#pricing)。 |

完整规格请参阅 [Gemini 4 Hydrogen 模型页面](/docs/models/gemini-4-hydrogen)和[最新 Gemini 模型](/docs/latest-model)。

## 快速开始

使用 Interactions API 向 `gemini-4-hydrogen` 发送请求。默认情况下，模型使用 `high` 思考等级和 64K 的同步输出 token 上限。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic."
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic.",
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
    "input": "Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic."
  }'
```

:::


## Gemini 4 Hydrogen 的新特性

* **快速的智能体执行：** 写出更整洁的代码；相比 [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)，通过指出缺失的上下文而不是猜测，将编造断言减少 5 倍以上；并行批量发起读取与搜索工具调用，并在工具调用失败时更好地适应。
* **四个可配置的思考等级：** 支持 `low`、`medium`、`high`（默认）以及全新的 `xhigh` 等级，让你能更精细地控制延迟与成本，并在任务需要时进行更深入的推理。详情请参阅[思考等级](/docs/whats-new-gemini-4-hydrogen#understanding-thinking-levels)一节。
* **为多模型编排而构建：** 既可单独用于编码和智能体工作，也可与 Carbon 和 Neon 搭配，以更低延迟驱动并行的执行与验证智能体，而不会推高 token 成本。
* **更强的多模态推理：** 以更高准确度读取并综合表格、图表、密集 PDF、图像、音频和视频，并使用[智能体式视频理解](/docs/video-understanding#agentic-video-understanding)检查特定帧与视觉细节。
* **统一的 1M 上下文窗口与长解码：** 输入、思考与输出 token 共享一个 1,048,576 token 的窗口。借助后台执行或客户端续写，响应可以超过 64K，最高达 1M token。请参阅[长解码](/docs/long-decode)。
* **托管智能体的默认模型：** [Antigravity 智能体](/docs/antigravity-agent)现在默认使用 Gemini 4 Hydrogen（`gemini-4-hydrogen`）。

## 如何在 Hydrogen、Carbon、Neon 及其他模型之间选择

Gemini 4 Hydrogen 是我们面向日常编码、交互式 Web 应用、使用工具的智能体、多模态文档工作流和并行子智能体执行的默认通用模型，也是从 [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8) 及更早的 Gemini 3 和 2.5 模型升级的推荐选择。对于困难的架构设计、调试、科学和安全验证，请使用 [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)；若需要前沿级智能并在复杂软件工程、知识工作和科学工作流中快速端到端完成任务，请使用 [Gemini 4 Neon](/docs/whats-new-gemini-4-neon)。高并发的分类、路由以及对亚秒级延迟有要求的场景，请继续使用 [Gemini 3.5 Flash-Lite](/docs/whats-new-gemini-3.6)。

你还可以在同一工作流中搭配 Carbon 与 Hydrogen：让 Carbon 规划系统接口或解决棘手阻塞，把代码编辑、并行子智能体任务和测试运行交给 Hydrogen。并排对比、专用模型建议和多模型代码示例，请参阅[选择模型](/docs/choosing-a-model)。

## 理解思考等级

[思考等级](/docs/thinking)是你在 Gemini 4 Hydrogen 中控制质量、延迟和 token 用量的主要手段。模型默认使用 `high`，并引入了 `xhigh`。

| 思考等级 | token 用量 | 适用场景 |
| :--- | :--- | :--- |
| `low` | token 最少、延迟最低 | 对成本和延迟敏感的工作负载，例如快速对话和高吞吐处理。在智能体任务上依然具备能力。 |
| `medium` | 更省 token、响应更快 | 交互式编码、实时 UI 原型设计、响应式对话以及延迟敏感的工具调用。 |
| `high`（默认） | 智能与速度平衡 | 大多数任务的推荐默认值，包括复杂编码、智能体执行、工具调用和多模态知识工作。 |
| `xhigh` | token 最多、推理最深 | 留给 `high` 不足以应对的困难多步编码与智能体问题，且你愿意接受更高的延迟和 token 用量。 |

大多数复杂任务从 `high` 开始，把 `xhigh` 留给 `high` 力有不逮的困难多步问题。使用 `xhigh` 会增加延迟和 token 用量，并可能在较简单的提示词上导致过度思考。请将 `max_output_tokens` 设得较高，在全部四个等级上运行评测，以免上限截断答案。然后选择满足你质量要求的最低 `thinking_level`。了解更多请参阅[思考指南](/docs/thinking)。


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


## 更大的输出与长解码

Gemini 4 Hydrogen 支持最高 65,536 token 的同步输出，以及最高到 1M 统一上下文窗口的长解码：

* **用 `thinking_level` 控制推理深度：** `thinking_level` 字段决定模型在回答前进行多少推理。`max_output_tokens` 字段限制思考与输出 token 的总和，因此要为最终答案留出足够空间。
* **通过后台执行或续写生成超过 64K token 的输出：** 无论流式还是非流式请求，同步响应每一跳最高支持 65,536 token。要生成更长的输出，请把 `max_output_tokens` 设为大于 65,536（最高为 1,048,576 减去输入 token 数），并将 `background` 设为 `true`，让我们的服务器以 64K token 为一跳持续生成；或在最新的 Google GenAI SDK 中使用客户端续写。


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Generate a complete multi-module migration specification and test suite for this service.",
    background=True,
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)

while interaction.status in ("in_progress", "queued"):
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)

# Join text across all 64K continuation hops.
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
  model: "gemini-4-hydrogen",
  input: "Generate a complete multi-module migration specification and test suite for this service.",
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

// Join text across all 64K continuation hops.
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
    "model": "gemini-4-hydrogen",
    "input": "Generate a complete multi-module migration specification and test suite for this service.",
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
如果只把 `background` 设为 `true` 而没有设置 `max_output_tokens`，服务器会在 65,536 token 后停止。
:::


后台执行是运行长解码的推荐方式。如需自定义重试控制或不想存储交互，可在 [Interactions API](/docs/long-decode#client-side-continuation)或 [GenerateContent API](/docs/long-decode?generate-content=true) 中使用客户端续写。流式输出与 token 计数的细节请参阅[长解码指南](/docs/long-decode)。

### 设置输出 token 上限

`max_output_tokens` 字段限制一次响应的思考与输出 token 总和。可使用以下起始值，在控制费用的同时避免答案被截断：

* **标准任务：** 保留 65,536 的默认值，或省略 `max_output_tokens`。
* **设置了过低上限的现有应用：** 移除写死的过低上限（例如 8,192），或把 `max_output_tokens` 提高到 65,536。若想减少 token 用量，请改为降低思考等级。
* **长输出与多步任务：** 将 `background` 设为 `true`，并把 `max_output_tokens` 设为 131,072 或 262,144，最高为 1,048,576 减去输入 token 数。

## 更新后的 Antigravity 智能体

得益于性能与推理能力的提升，Gemini 托管智能体中的 [Antigravity 智能体](/docs/antigravity-agent)现在默认基于 Gemini 4 Hydrogen（`gemini-4-hydrogen`）构建。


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
  input:
    "Audit https://web.dev for performance, Core Web Vitals, and SEO. " +
    "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. " +
    "Check search indexing with Google Search for site:web.dev. " +
    "Format the output as a side-by-side scorecard table with prioritized fixes.",
  environment: "remote",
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
    "environment": "remote"
  }'
```

:::


[底层 Gemini 模型](/docs/antigravity-agent#model-selection)可通过 `agent_config` 进行配置。

## 迁移检查表


:::note
如果你使用支持技能的编码智能体（例如 Antigravity），请安装 [gemini-api-dev 技能](/docs/coding-agents#gemini-api-dev)以自动完成本次升级：

```none
/gemini-api-dev migrate my app to Gemini 4 Hydrogen
```
:::


### 从 Gemini 3.8 Flash 及更早版本迁移

Gemini 4 Hydrogen 采用与 Carbon 和 Argon 相同的 Gemini 4 API 设计。从 `gemini-3.8-flash` 或更早的 Gemini 3 模型升级时，请检查以下变更：

* **更新模型 ID：** 将模型字符串从 `gemini-3.8-flash` 改为 `gemini-4-hydrogen`。
* **考虑统一的 1M 上下文窗口：** Gemini 3.8 Flash 将 1M 输入预算与 64K 输出预算分开。Hydrogen 则在输入、思考和输出 token 之间共享一个 1,048,576 token 的窗口，同时无论流式还是非流式调用，都保持 65,536 的单次请求默认值与上限。请移除写死的过低 `max_output_tokens` 上限，或将其提高到 65,536。
* **配置 `thinking_level`：** Hydrogen 默认使用 `high` 而非 `medium`，新增了 `xhigh`，并会拒绝 `minimal` 并返回错误。请在你的评测集上测试 `medium` 和 `high`，以平衡速度与成本。
* **不再使用显式上下文缓存：** Gemini 4 Hydrogen 不支持显式缓存（`cachedContents` 和 `caches.create`）。请从请求中移除 `cached_content` 字段。[隐式缓存](/docs/caching)对至少 4,096 token 的提示词默认启用，并在缓存命中时对缓存输入 token 提供 95% 的折扣。
* **移除采样参数：** 从请求中移除 `temperature`、`top_p` 和 `top_k`。即使发送了，服务器也会忽略范围内的自定义值。超出范围的值会返回 `400` 校验错误。
* **以原生方式声明工具或结构化输出架构：** 不要在未声明任何工具的情况下，通过系统指令提示模型输出自定义的原始文本 JSON 工具调用，这可能会返回 `MALFORMED_FUNCTION_CALL`。请始终通过[函数调用](/docs/function-calling)原生声明工具，或用[结构化输出](/docs/structured-output)约束 JSON 响应。
* **保留对话状态与思考签名：** 在多轮和工具调用会话中，使用 Interactions API 的 `previous_interaction_id`。在客户端管理的 `generateContent` 历史中，每一轮都要原样回传此前的模型轮次和思考签名。不要把同一个思考签名复制到多个并行的 `functionCall` 部分上。
* **超过 64K 的输出使用后台执行：** 对于超过 64K token 的响应，将 `background` 设为 `true`，并把 `max_output_tokens` 设为大于 65,536（或在最新的 SDK 中使用客户端续写）。
* **审查 token 计费估算：** 模型处理的每个 token 都会被计数并计费，包括思考 token，以及接地功能内部的系统指令和函数声明。

### 从其他 Gemini 4 模型迁移或与之搭配

如果你目前运行的是 `gemini-4-carbon`、`gemini-4-neon` 或 `gemini-4-argon`，新增或切换到 `gemini-4-hydrogen` 无需更改请求架构：

* **更新模型 ID：** 对于独立请求或子智能体轮次，将 `model` 设为 `gemini-4-hydrogen`。
* **检查默认思考等级：** Hydrogen 和 Neon 默认使用 `high` 且支持 `xhigh`，而 Carbon 和 Argon 默认使用 `medium` 且最高为 `high`。当你需要 `medium` 或 `xhigh` 的行为时，请显式设置 `thinking_level`。
* **64K 非流式跳：** 无论 REST 还是 SDK 调用，Hydrogen 和 Neon 的每个非流式跳最高支持 65,536 token，而 Carbon 和 Argon 的每个非流式 REST 跳为 32,768 token。
* **跨轮次切换模型：** 在一个多轮会话中使用 `previous_interaction_id`，将规划轮次路由到 `gemini-4-carbon`，执行轮次路由到 `gemini-4-hydrogen`（参见[在多步工作流中搭配模型](/docs/choosing-a-model#pair-models)，或在[无状态模式下保留思考步骤](/docs/thinking#stateless-mode)；另见[多轮模型兼容性](/docs/interactions-overview#limitations)）。

## 价格


:::note
模型处理的每个 token 都会被计数并计费，包括思考 token，以及使用接地时内部的工具系统指令和函数声明。
:::


:::tabs

@tab 标签

| 功能 | 免费层 | 付费层，每 1M token（USD） |
| --- | --- | --- |
| 输入价格 | 免费 | $1.50 |
| 输出价格（含思考 token） | 免费 | $7.50 |
| 上下文缓存价格 | 免费 | $0.075 仅隐式缓存（不支持显式缓存）。 |
| 使用 Google 搜索接地* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每天 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)约束）。 |
| 使用 Google 地图接地 | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会产生一次或多次 Google 搜索查询。每执行一次搜索查询都会向你收费。

@tab 标签

| 功能 | 免费层 | 付费层，每 1M token（USD） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.75 |
| 输出价格（含思考 token） | 不可用 | $3.75 |
| 上下文缓存价格 | 不可用 | $0.0375 仅隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层 | 付费层，每 1M token（USD） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.75 |
| 输出价格（含思考 token） | 不可用 | $3.75 |
| 上下文缓存价格 | 不可用 | $0.0375 仅隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层 | 付费层，每 1M token（USD） |
| --- | --- | --- |
| 输入价格 | 免费 | $2.70 |
| 输出价格（含思考 token） | 免费 | $13.50 |
| 上下文缓存价格 | 免费 | $0.135 仅隐式缓存（不支持显式缓存）。 |
| 使用 Google 搜索接地* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每天 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)约束）。 |
| 使用 Google 地图接地 | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会产生一次或多次 Google 搜索查询。每执行一次搜索查询都会向你收费。

@tab 标签

:::note
Gemini API 贡献者层级以仅限受邀的私密预览版形式提供。其速度与可靠性与[标准层级推理](/docs/optimization)相当。符合条件的用户将收到邮件邀请，并会在 AI Studio 中看到提示。
:::


| 功能 | 免费层 | 付费层，每 1M token（USD）* |
| --- | --- | --- |
| 输入价格 | 免费 | $0.75 |
| 输出价格（含思考 token） | 免费 | $3.75 |
| 上下文缓存价格 | 免费 | $0.0375 仅隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [是](/docs/logs-policy#contributor-tier) |


*折扣与模型可用性可能发生变化。

:::


关于速率限制，请参阅[速率限制页面](/docs/rate-limits)。

## 其他模型

* [选择模型](/docs/choosing-a-model)
* [最新 Gemini 模型](/docs/latest-model)
* [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)
* [Gemini 4 Argon](/docs/whats-new-gemini-4-argon)
* [Gemini 4 Neon](/docs/whats-new-gemini-4-neon)
* [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)
* [Gemini 3.6 Flash 与 3.5 Flash-Lite](/docs/whats-new-gemini-3.6)
* [查看所有模型](/docs/models)

## 后续步骤

* 阅读[长解码指南](/docs/long-decode)，了解流式输出、重连和 token 计数。
* 在[思考指南](/docs/thinking)中了解思考等级与思考摘要的工作方式。
* 在[后台执行指南](/docs/background-execution)中了解异步作业。
* 在 [Antigravity 智能体指南](/docs/antigravity-agent)中配置托管的编码工作流。
* 在 [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-hydrogen) 中测试和优化提示词。
