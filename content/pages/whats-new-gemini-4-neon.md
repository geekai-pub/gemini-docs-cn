---
title: Gemini 4 Neon 新特性
description: Gemini 4 Neon 的新特性、API 变更、代码示例与迁移指南：思考级别、长解码、输出上限与定价。
updated: 2026-12-11
---

Gemini 4 Neon（`gemini-4-neon`）带来前沿级别的智能，可在复杂软件工程、知识工作与科学工作流中快速完成端到端任务。它的定位介于 [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen) 与 [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon) 之间，适合高频的复杂任务。


:::note
使用你的编码智能体迁移到 Gemini 4 Neon：

```prompt
Migrate this project to gemini-4-neon using https://aistudio.google.com/docs/models/gemini-4-neon and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


**Gemini 4 Neon** 可在 Gemini API 的付费层级使用（同时支持 `generateContent` 与 Interactions API），也可在 Google AI Studio 中通过 Google AI Pro 与 Ultra 套餐使用。与其他 Gemini 4 模型一样，它具备统一的 100 万 token 上下文窗口，并支持最长 100 万 token 的长解码。它支持四个思考级别：`low`、`medium`、`high`（默认）以及 [`xhigh`](/docs/thinking#understanding-thinking-levels)。


:::cards
- [在 AI Studio 中试用](https://aistudio.google.com/prompts/new_chat?model=gemini-4-neon) — 在 Google AI Studio 中用 Gemini 4 Neon 测试提示词。
- [迁移到 Neon](/docs/whats-new-gemini-4-neon#migration-checklist) — 按照迁移清单把现有工作负载迁移到 Gemini 4 Neon。
- [模型卡片](/docs/models/gemini-4-neon) — 查看 token 上限、支持的能力与完整规格。
:::


**本指南**介绍 Gemini 4 Neon 的新特性、API 变更、代码示例与迁移指引。

## 新模型

| 模型 | 模型 ID | 思考级别 | 定价 |
| :--- | :--- | :--- | :--- |
| Gemini 4 Neon | `gemini-4-neon` | `low`、`medium`、`high`（默认）、`xhigh` | 见下方[定价](/docs/whats-new-gemini-4-neon#pricing)。 |

完整规格请参见 [Gemini 4 Neon 模型页面](/docs/models/gemini-4-neon)与[最新 Gemini 模型](/docs/latest-model)。

## 快速开始

使用 Interactions API 向 `gemini-4-neon` 发送请求。默认情况下，模型使用 `high` 思考级别，同步输出上限为 64K tokens。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-neon",
    input="Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic."
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-neon",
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
    "model": "gemini-4-neon",
    "input": "Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic."
  }'
```

:::


## Gemini 4 Neon 的新特性

* **前沿级智能与快速的端到端任务完成：** 在复杂软件工程、知识工作与科学工作流中提供前沿级质量，同时 token 用量更精简、端到端任务完成更快，价格为每 100 万输入 tokens $3.00、每 100 万输出 tokens $15.00。
* **为复杂软件工程与智能体化执行而构建：** 以更少的步骤完成仓库级调试与多文件重构，且改动干净。在包含大量工具调用的长会话中，Neon 可减少冗余的文件读取、可靠地处理上下文压缩（context compaction），并尽量减少编造的说法与任务取巧。
* **知识工作、科学与分析推理：** 能在 100 万 token 的上下文窗口中综合密集文档、电子表格、图表与多步骤工具输出，产出结构化的交付物，在法律、金融、科学与定量任务上表现出色。
* **网络安全与可靠性：** 编写的代码安全漏洞更少，改进根本原因级漏洞修补，并减少多步骤工作流中智能体的越界行为与敷衍应付。两用的攻击性网络防御能力可通过 [Fairwind Program](https://deepmind.google/fairwind-program/) 提供给防御方。
* **四个可配置的思考级别：** 支持 `low`、`medium`、`high`（默认）与 `xhigh`，让你针对每种工作负载调整推理深度、延迟与 token 开销。详情参见[思考级别](/docs/whats-new-gemini-4-neon#understanding-thinking-levels)一节。
* **统一的 100 万上下文窗口与长解码：** 输入、思考与输出 tokens 共享一个 1,048,576 token 的窗口。借助后台执行或客户端续写，响应可以超过 64K，最长可达 100 万 tokens。参见[长解码](/docs/long-decode)。
* **在 Managed Agents 中受支持：** Gemini Managed Agents 中的 [Antigravity 智能体](/docs/antigravity-agent)支持 `gemini-4-neon`，可以单独使用，也可以在多模型工作流中与 Hydrogen 搭配使用。

## 在 Neon、Carbon、Hydrogen 及其他模型之间选择

Gemini 4 Neon 的定位介于 [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen) 与 [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon) 之间。对于需要前沿级智能且要求快速端到端任务完成的复杂软件工程、知识工作与科学工作流，请使用 Neon。对于最困难的架构、调试、科学与安全问题，请使用 Carbon。日常编码与智能体工作流继续以 Hydrogen 为默认选择，而高频、低延迟任务则使用 [Gemini 3.5 Flash-Lite](/docs/whats-new-gemini-3.6)。

关于并排对比、专项模型推荐以及多模型代码示例，请参见[选择模型](/docs/choosing-a-model)。

## 理解思考级别

[思考级别](/docs/thinking)是你在 Gemini 4 Neon 中控制质量、延迟与 token 用量的主要手段。模型默认为 `high`，并支持 `xhigh`。

| 思考级别 | Token 用量 | 适用场景 |
| :--- | :--- | :--- |
| `low` | token 最少、延迟最低 | 对成本与延迟敏感的工作负载，例如快速聊天与高吞吐处理。在智能体任务上仍具备能力。 |
| `medium` | token 用量更低、响应更快 | 交互式编码、实时的 UI 原型验证、响应式聊天，以及对延迟敏感的工具调用。 |
| `high`（默认） | 智能与速度均衡 | 大多数任务的推荐默认值，包括复杂编码、智能体化执行、工具调用与多模态知识工作。 |
| `xhigh` | token 最多、推理最深 | 留给艰难的、多步骤的工程、分析与科学问题，即在 `high` 表现不足、且你可以接受更高延迟与 token 用量时使用。 |

对于大多数复杂任务，请从 `high` 开始；把 `xhigh` 留给 `high` 表现不足的艰难多步骤问题。使用 `xhigh` 会增加延迟与 token 用量。请把 `max_output_tokens` 设得足够高，在全部四个级别上运行评测，以免上限截断回答。然后选择能满足你质量要求的最低 `thinking_level`。更多信息参见[思考指南](/docs/thinking)。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-neon",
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
  model: "gemini-4-neon",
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
    "model": "gemini-4-neon",
    "input": "Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
    "generation_config": {
      "thinking_level": "xhigh"
    }
  }'
```

:::


## 更大的输出与长解码

Gemini 4 Neon 支持最高 65,536 tokens 的同步输出，并支持长解码直到 100 万 token 的统一上下文窗口：

* **用 `thinking_level` 控制推理深度：** `thinking_level` 字段决定模型在回答之前进行多少推理。`max_output_tokens` 字段限制思考与输出 tokens 的总和，因此请为最终答案留出足够空间。
* **通过后台执行或续写生成超过 64K tokens 的内容：** 同步响应在流式与非流式请求中都支持每次最高 65,536 tokens。要生成更长的输出，请把 `max_output_tokens` 设为高于 65,536（最高为 1,048,576 减去你的输入 tokens），并把 `background` 设为 `true`，让我们的服务器以 64K token 为步长继续生成；或者使用最新 Google GenAI SDK 中的客户端续写。


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-neon",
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
  model: "gemini-4-neon",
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
    "model": "gemini-4-neon",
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
如果你把 `background` 设为 `true` 但没有设置 `max_output_tokens`，服务器会在 65,536 tokens 之后停止。
:::


**后台执行**是运行长解码的推荐方式。如需自定义重试控制或非存储式交互，请使用 [Interactions API](/docs/long-decode#client-side-continuation) 或 [`generateContent` API](/docs/long-decode?generate-content=true) 中的客户端续写。关于流式与 token 计数的细节，请参见[长解码指南](/docs/long-decode)。

### 设置输出 token 上限

`max_output_tokens` 字段限制一次响应中思考与输出 tokens 的总和。可参考以下起手值，既能防止回答被截断，又能约束开销：

* **标准任务：** 保持 65,536 的默认值，或省略 `max_output_tokens`。
* **设置了较低上限的现有应用：** 移除硬编码的低上限（例如 8,192），或把 `max_output_tokens` 提高到 65,536。如果想用更少的 token，请改为降低思考级别。
* **长输出与多步骤任务：** 把 `background` 设为 `true`，并把 `max_output_tokens` 设为 131,072 或 262,144，最高可到 1,048,576 减去你的输入 tokens。

## 迁移清单


:::note
如果你使用的编码智能体支持技能（例如 Antigravity），请安装 [gemini-api-dev 技能](/docs/coding-agents#gemini-api-dev)以自动化这次升级：

```none
/gemini-api-dev migrate my app to Gemini 4 Neon
```
:::


### 从 Gemini 4 Carbon、Argon 或 Hydrogen 迁移

如果你目前运行其他 Gemini 4 模型，切换到 `gemini-4-neon` 无需改动请求结构：

* **更新模型 ID：** 把 `model` 设为 `gemini-4-neon`。
* **检查默认思考级别：** Neon 默认为 `high` 并支持 `xhigh`，与 Hydrogen 相同。Carbon 与 Argon 默认为 `medium` 且最高只到 `high`。如需不同行为，请设置 `thinking_level`。
* **使用付费层级项目：** Neon 仅在付费层级提供（免费层级不提供）。

### 从 Gemini 3 及更早版本迁移

Gemini 4 Neon 采用与 Carbon、Argon 和 Hydrogen 相同的 Gemini 4 API 设计。从 `gemini-3.8-flash` 或更早的 Gemini 3 模型升级时，请留意以下变更：

* **更新模型 ID：** 把模型字符串改为 `gemini-4-neon`。
* **考虑统一的 100 万上下文窗口：** Gemini 3.8 Flash 把输入与输出预算分别设为 100 万与 64K。Neon 在输入、思考与输出 tokens 之间共享同一个 1,048,576 token 窗口，同时在流式与非流式调用中都保持 65,536 的单次请求默认值与上限。请移除硬编码的低 `max_output_tokens` 上限，或把它们提高到 65,536。
* **配置 `thinking_level`：** Neon 默认使用 `high` 而非 `medium`，新增了 `xhigh`，并会以错误拒绝 `minimal`。请在你的评测集上测试 `medium` 与 `high`，以平衡速度与成本。
* **停用显式缓存：** Gemini 4 Neon 不支持显式缓存（`cachedContents` 与 `caches.create`）。请从请求中移除 `cached_content` 字段。[隐式缓存](/docs/caching)默认在至少 4,096 tokens 的提示词上运行，并在缓存命中时为缓存的输入 tokens 提供 95% 的折扣。
* **移除采样参数：** 从请求中移除 `temperature`、`top_p` 与 `top_k`。若发送范围内的自定义值，服务器会忽略；超出范围的值会返回 `400` 校验错误。
* **以原生方式声明工具或结构化输出 schema：** 不要通过系统指令要求模型在未声明任何工具的情况下输出自定义的原始文本 JSON 工具调用，这可能导致 `MALFORMED_FUNCTION_CALL`。请始终用[函数调用](/docs/function-calling)原生声明工具，或用[结构化输出](/docs/structured-output)约束 JSON 响应。
* **保留对话状态与 thought signature：** 在 Interactions API 中，多轮对话与工具调用会话请使用 `previous_interaction_id`。在客户端管理的 `generateContent` 历史中，请在每一轮都原样回传此前的模型轮次与 thought signature。不要在并行的 `functionCall` 部分之间复制 thought signature。
* **输出超过 64K 时使用后台执行：** 对于长于 64K tokens 的响应，请把 `background` 设为 `true`，并把 `max_output_tokens` 设为高于 65,536（或使用最新 SDK 中的客户端续写）。
* **调高客户端超时：** 困难提示词可能需要数分钟。请使用后台执行，或把 HTTP 客户端超时设为至少 15 分钟。
* **复核 token 计费估算：** 我们会统计并对模型处理的每个 token 计费，包括思考 tokens，以及内部的 Grounding 系统指令与函数声明。

## 定价


:::note
Gemini 4 Neon 不在免费层级提供。模型处理的每个 token 都会被统计并计费，包括思考 tokens，以及使用 Grounding 时内部的工具系统指令与函数声明。
:::


:::tabs

@tab Tab

| 项目 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $3.00 |
| 输出价格（含思考 tokens） | 不可用 | $15.00 |
| 上下文缓存价格 | 不可用 | $0.15 仅支持隐式缓存（不支持显式缓存）。 |
| 基于 Google 搜索的 Grounding* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每[日上限](/docs/pricing#pricing-for-tools) 1,500 次请求约束）。 |
| 基于 Google Maps 的 Grounding | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户提交给 Gemini 的一次请求可能会触发对 Google 搜索的一次或多次查询。
   实际执行的每一次搜索查询都会被计费。

@tab Tab

| 项目 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $1.50 |
| 输出价格（含思考 tokens） | 不可用 | $7.50 |
| 上下文缓存价格 | 不可用 | $0.075 仅支持隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |

@tab Tab

| 项目 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $1.50 |
| 输出价格（含思考 tokens） | 不可用 | $7.50 |
| 上下文缓存价格 | 不可用 | $0.075 仅支持隐式缓存（不支持显式缓存）。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |

@tab Tab

| 项目 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $5.40 |
| 输出价格（含思考 tokens） | 不可用 | $27.00 |
| 上下文缓存价格 | 不可用 | $0.27 仅支持隐式缓存（不支持显式缓存）。 |
| 基于 Google 搜索的 Grounding* | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每[日上限](/docs/pricing#pricing-for-tools) 1,500 次请求约束）。 |
| 基于 Google Maps 的 Grounding | 不可用 | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |


*客户提交给 Gemini 的一次请求可能会触发对 Google 搜索的一次或多次查询。
   实际执行的每一次搜索查询都会被计费。

:::


**速率限制：**请参阅[速率限制页面](/docs/rate-limits)。

## 其他模型

* [最新 Gemini 模型](/docs/latest-model)
* [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)
* [Gemini 4 Argon](/docs/whats-new-gemini-4-argon)
* [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen)
* [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)
* [Gemini 3.6 Flash 与 3.5 Flash-Lite](/docs/whats-new-gemini-3.6)
* [查看全部模型](/docs/models)

## 下一步

* 在[选择模型](/docs/choosing-a-model)中比较各模型与多模型模式。
* 阅读[长解码指南](/docs/long-decode)，了解流式、重连与 token 计数。
* 在[思考指南](/docs/thinking)中了解思考级别与思考摘要的工作原理。
* 在[后台执行指南](/docs/background-execution)中了解异步任务。
* 在 [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-neon) 中测试并优化提示词。
