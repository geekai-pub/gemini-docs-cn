---
title: 选择模型
description: 按推理深度、响应速度与 token 价格挑选 Gemini 模型，并在多步工作流中组合使用专用模型。
updated: 2026-12-11
---

根据任务的推理深度、响应速度和 token 价格来挑选 Gemini 模型。每个通用 Gemini 模型都接受文本、图像、音频、视频和 PDF。

![](https://www.gstatic.com/cloud-cms/6821a266ea67ae8725bd6984479b0625.png)

在[通用与推理模型](/docs/choosing-a-model#reasoning-models)中对比 [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen)、[Gemini 4 Neon](/docs/models/gemini-4-neon)、[Gemini 4 Carbon](/docs/models/gemini-4-carbon) 与 [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite)。对于专用端点，例如 [`gemini-decision-1`](/docs/decisions-api)（路由与评分）、[Nano Banana](/docs/image-generation)（图像）、[Gemini Omni](/docs/omni)（视频）和 [Gemini 4 Live](/docs/live-api)（语音），请参阅[专用与媒体模型](/docs/choosing-a-model#specialized-models)。

使用 [Interactions API](/docs/interactions-overview) 发送请求，并替换 `model` 即可在你的提示词上测试任意层级：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",  # Or "gemini-4-neon", "gemini-4-carbon", "gemini-3.5-flash-lite"
    input="Design a Postgres schema for multi-tenant webhook delivery with exponential retry.",
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-hydrogen", // Or "gemini-4-neon", "gemini-4-carbon", "gemini-3.5-flash-lite"
  input: "Design a Postgres schema for multi-tenant webhook delivery with exponential retry.",
});

console.log(interaction.output_text);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Design a Postgres schema for multi-tenant webhook delivery with exponential retry."
  }'
```

:::


## 通用与推理模型

Gemini 4 Carbon、Neon 和 Hydrogen 共享 1M 的统一上下文窗口、最长 1M token 的[长解码](/docs/long-decode)，以及内置工具（[Google 搜索](/docs/google-search)、[代码执行](/docs/code-execution)、[函数调用](/docs/function-calling)、[计算机使用](/docs/computer-use)和[结构化输出](/docs/structured-output)）。它们的区别在于每轮消耗多少思考 token、响应速度以及价格。

| 模型 | 速度 | 思考级别 | 每 1M token 价格（输入 / 输出） |
| :--- | :--- | :--- | :--- |
| [`gemini-4-carbon`](/docs/models/gemini-4-carbon) | 深思熟虑 | `low`、`medium`（默认）、`high` | $4.00 / $20.00 |
| [`gemini-4-neon`](/docs/models/gemini-4-neon) | 适中 | `low`、`medium`、`high`（默认）、`xhigh` | $3.00 / $15.00 |
| [`gemini-4-hydrogen`](/docs/models/gemini-4-hydrogen) | 快速 | `low`、`medium`、`high`（默认）、`xhigh` | $1.50 / $7.50 |
| [`gemini-3.5-flash-lite`](/docs/models/gemini-3.5-flash-lite) | 最快 | `minimal`（默认）、`low`、`medium`、`high` | $0.30 / $2.50 |

表格未覆盖的几个细节：

* **AI Studio 与 API 访问：** Hydrogen 和 Flash-Lite 在免费及付费 API 层级均可用，且在 Google AI Studio 的所有方案中免费。Neon 和 Carbon 需要付费 API 层级。在 Google AI Studio 中，你还可以在 AI Pro 或 Ultra 上访问 Neon，在 AI Ultra 上访问 Carbon（参见 [Google AI 方案](/docs/google-ai-plans)）。
* **上下文与输出：** Flash-Lite 拥有 1M token 的输入窗口和独立的 64K 输出上限，而不是统一的 1M 窗口。

完整的层级详情和速率限制，请参阅[定价](/docs/pricing)和[速率限制](/docs/rate-limits)。

### 何时选择各模型

* **Gemini 4 Hydrogen（`gemini-4-hydrogen`）：** 快速且高性价比，适合日常编码和智能体工作流。与 [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8) 相比，Hydrogen 通过标记缺失上下文而不是猜测，将编造性说法减少了 5 倍以上，并会并行批量执行读取与搜索工具调用。适合交互式 Web 应用、常规代码编辑、多模态文档流水线和并行的子智能体工作进程。
* **Gemini 4 Neon（`gemini-4-neon`）：** 专为复杂、交互式软件工程、密集型知识工作和科研工作流打造。Neon 的推理比 Hydrogen 更深入，同时比 Carbon 更快完成且输出 token 更少。适合多文件重构、仓库级调试，以及开发者或编码智能体正在等待响应的分析任务。
* **Gemini 4 Carbon（`gemini-4-carbon`）：** 专为长周期异步工作和深度验证打造。Carbon 每轮消耗更多思考 token，以检验假设、在多个仓库中定位根因，并对照测试验证修复。适合持续数小时的后台运行、深度研究、形式化证明和安全审计，或在 Neon 以 `high` 或 `xhigh` 思考卡住时升级到 Carbon。
* **Gemini 3.5 Flash-Lite（`gemini-3.5-flash-lite`）：** 我们最快、成本最低的通用模型，适合高吞吐任务。适合大规模翻译、摘要和结构化 JSON 抽取，或当你需要亚秒级延迟目标时。如果你的代码只需要一个标签、一个「是/否」或一个分数来做分支（分类、路由或审核），可以考虑 [`gemini-decision-1`](/docs/decisions-api)，它会返回经过校准的答案且输出 token 为零。

## 在多步工作流中组合模型

你不必为整个应用只选一个模型。由于 Carbon、Neon 和 Hydrogen 共享相同的请求 schema、上下文窗口和工具，你可以把每一步路由给最适合的模型。

一种常见模式是将 `gemini-4-neon` 或 `gemini-4-carbon` 与 `gemini-4-hydrogen` 搭配使用。让 Carbon 或 Neon 在第一轮设计系统接口或定位一个疑难缺陷，然后把 `previous_interaction_id` 传给 Hydrogen，由它以更低的延迟和成本编写代码修改、运行并行子智能体任务并迭代测试。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

# Turn 1: Use Carbon to diagnose a concurrency bug and design the fix.
plan = client.interactions.create(
    model="gemini-4-carbon",
    input=(
        "Identify the race conditions in a Redis-backed distributed lock "
        "that renews TTL on a background thread, and outline a safe fix."
    ),
)

# Turn 2: Hand the conversation to Hydrogen to implement code and unit tests.
implementation = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=plan.id,
    input="Write the Python implementation and pytest suite for your proposed fix.",
)

print(implementation.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

// Turn 1: Use Carbon to diagnose a concurrency bug and design the fix.
const plan = await client.interactions.create({
  model: "gemini-4-carbon",
  input:
    "Identify the race conditions in a Redis-backed distributed lock " +
    "that renews TTL on a background thread, and outline a safe fix.",
});

// Turn 2: Hand the conversation to Hydrogen to implement code and unit tests.
const implementation = await client.interactions.create({
  model: "gemini-4-hydrogen",
  previous_interaction_id: plan.id,
  input: "Write the TypeScript implementation and Vitest suite for your proposed fix.",
});

console.log(implementation.output_text);
```

@tab REST

```bash
PLAN_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-carbon",
    "input": "Identify the race conditions in a Redis-backed distributed lock that renews TTL on a background thread, and outline a safe fix."
  }' | jq -r '.id')

curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"gemini-4-hydrogen\",
    \"previous_interaction_id\": \"$PLAN_ID\",
    \"input\": \"Write the Python implementation and pytest suite for your proposed fix.\"
  }"
```

:::


[Gemini Managed Agents](/docs/agents) 中的 [Antigravity 智能体](/docs/antigravity-agent)默认运行在 `gemini-4-hydrogen` 上，你可以为需要 `gemini-4-carbon` 或 `gemini-4-neon` 的任务，在 [`agent_config`](/docs/antigravity-agent#model-selection) 中覆盖 `model`。如果你在客户端使用 [`generateContent` API](/docs/text-generation?generate-content=true) 管理对话历史，跨轮切换模型时请原样返回先前的模型轮次和[思考签名](/docs/thought-signatures?generate-content=true)。

## 调节速度、成本与推理深度

在切换更大或更小的模型之前，先调节 [`thinking_level`](/docs/thinking#thinking-levels)。思考级别决定模型在作答前进行多少内部推理，从而控制延迟和 token 消耗。

| 思考级别 | 支持的模型 | token 用量 | 适用场景 |
| :--- | :--- | :--- | :--- |
| `minimal` | `gemini-3.5-flash-lite`（默认） | 近乎零思考，延迟最低 | 高吞吐抽取、翻译和摘要。Gemini 4 模型不支持。 |
| `low` | 所有 Gemini 4 模型、`gemini-3.5-flash-lite` | token 最少，首 token 快 | 对成本和延迟敏感的聊天、摘要以及简单的工具调用。 |
| `medium` | `gemini-4-carbon`（默认）、`gemini-4-neon`、`gemini-4-hydrogen`、`gemini-3.5-flash-lite` | 均衡 | Carbon 的默认值。在 Neon 和 Hydrogen 上适合交互式编码和实时 UI 原型开发。 |
| `high` | `gemini-4-neon`（默认）、`gemini-4-hydrogen`（默认）、`gemini-4-carbon`、`gemini-3.5-flash-lite` | 更深的多步推理 | Neon 和 Hydrogen 上编码、智能体和多模态工作的默认值。Carbon 上的最大深度。 |
| `xhigh` | `gemini-4-neon`、`gemini-4-hydrogen` | token 最多，推理最深 | `high` 不够用的高难度多步编码和智能体问题。 |

在所有支持的级别上运行你的评估，并把 `max_output_tokens` 设为至少 65,536，以免上限截断答案。然后选择能通过你质量门槛的最低 `thinking_level`。对于 `high` 不够用的高难度多步问题，保留 `xhigh`（在 `gemini-4-neon` 和 `gemini-4-hydrogen` 上），因为 `xhigh` 会增加延迟和 token 用量。

### 借助推理选项降低成本与延迟

选好模型和思考级别后，可以使用以下 API 选项来匹配你的生产预算和延迟目标：

* **[隐式上下文缓存](/docs/caching)：** 对至少 4,096 token 的 Gemini 4 提示词默认启用，并对缓存输入 token 打 95% 的折扣。把共享的系统指令、工具定义和参考文档放在提示词开头，以最大化缓存命中。
* **[弹性推理](/docs/flex-inference)与 [Batch API](/docs/batch-api)：** 为离线评估、数据集处理和非紧急的多步智能体运行节省 50% 的 token 成本。
* **[优先级推理](/docs/priority-inference)：** 将面向用户的生产流量路由到不可削减的计算队列，在峰值负载下获得稳定的低延迟。

服务层级的并排对比请参阅[优化与推理](/docs/optimization)。

## 专用与媒体模型

对于评分、媒体生成、实时音频、嵌入或机器人场景，请使用专门打造的模型。各指南会介绍其模型选项。

| 工作负载 | 起步选择 |
| :--- | :--- |
| 分类、路由与评分 | [`gemini-decision-1`](/docs/decisions-api) |
| 图像生成与编辑 | [`gemini-nano-banana-3`](/docs/image-generation) |
| 视频生成与编辑 | [`gemini-omni-1.2-flash`](/docs/omni) |
| 实时语音与视频智能体 | [`gemini-4-live`](/docs/live-api) |
| 实时语音到语音翻译 | [`gemini-4-live-translate`](/docs/live-api/live-translate) |
| 文本转语音 | [`gemini-3.8-flash-tts`](/docs/speech-generation) |
| 语音转文本 | [`gemini-transcribe-1`](/docs/transcribe)、[`gemini-transcribe-live-1`](/docs/live-api/live-transcribe) |
| 多模态嵌入 | [`gemini-embedding-2`](/docs/embeddings) |
| 音乐生成 | [`lyria-3.5`](/docs/music-generation) |
| 机器人 | [`gemini-robotics-er-2-preview`](/docs/robotics-overview) |
| 托管智能体 | [Antigravity](/docs/antigravity-agent)、[Deep Research](/docs/deep-research) |

完整列表请参阅[所有模型](/docs/models)。

## 从早期 Gemini 模型升级

从已弃用或早期 Gemini 模型升级时，请参考以下目标模型。关停日期和自动路由日期请查看[弃用](/docs/deprecations)。

| 当前模型 | 建议升级到 | 迁移指南 |
| :--- | :--- | :--- |
| `gemini-4-argon` | `gemini-4-carbon`（如需更快响应，可用 `gemini-4-neon`） | [从 Gemini 4 Argon 迁移](/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon) |
| `gemini-3.8-flash`、`gemini-3.6-flash`、`gemini-3-flash-preview` | `gemini-4-hydrogen` | [从 Gemini 3.8 Flash 及更早模型迁移](/docs/whats-new-gemini-4-hydrogen#migrate-from-gemini-3-8-flash) |
| `gemini-3.1-pro-preview` | `gemini-4-neon`（最难的问题可用 `gemini-4-carbon`） | [Gemini 4 Neon 迁移清单](/docs/whats-new-gemini-4-neon#migration-checklist) |
| `gemini-3.1-flash-lite` | `gemini-3.5-flash-lite` | [迁移到 Gemini 3.5 Flash-Lite](/docs/whats-new-gemini-3.6#migrate-to-gemini-3-5-flash-lite) |
| `gemini-2.5-pro` | `gemini-4-hydrogen`（最难的问题可用 `gemini-4-carbon`） | [从 Gemini 3.8 Flash 及更早模型迁移](/docs/whats-new-gemini-4-hydrogen#migrate-from-gemini-3-8-flash) |
| `gemini-2.5-flash`、`gemini-2.5-flash-lite` | `gemini-4-hydrogen` 或 `gemini-3.5-flash-lite` | [从 Gemini 3.8 Flash 及更早模型迁移](/docs/whats-new-gemini-4-hydrogen#migrate-from-gemini-3-8-flash) |
| `gemini-3.5-transcribe`、`gemini-3.5-transcribe-live` | `gemini-transcribe-1` 或 `gemini-transcribe-live-1` | [Gemini Transcribe 1](/docs/models/gemini-transcribe-1#migrating)、[Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1#migrating) |

## 后续步骤

* 在[最新 Gemini 模型](/docs/latest-model)中对比模型规格并启动 AI Studio Playground。
* 在[所有模型](/docs/models)中浏览完整的端点目录。
* 在[思考指南](/docs/thinking)中配置 `thinking_level` 和思考摘要。
* 查阅[优化与推理](/docs/optimization)、[定价](/docs/pricing)和[速率限制](/docs/rate-limits)。
