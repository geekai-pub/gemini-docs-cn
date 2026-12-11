---
title: 最新模型
description: Google 最新一代 Gemini 模型一览：推理、编码与原生媒体生成，以及快速开始代码。
updated: 2026-12-11
---

通过一个统一的 API，使用 Google 最新的模型进行推理、编码和原生媒体生成。从 `gemini-4-hydrogen` 开始，它适合快速、可靠的编码、智能体工作流和多模态知识工作。需要深度前沿推理时，请使用 `gemini-4-carbon` 或 `gemini-4-neon`，也可以在下方挑选一个专用模型。

[选择模型](/docs/choosing-a-model)[查看所有模型](/docs/models)

## 比较 Gemini 模型

下面的每个 Gemini 模型都接受文本、图像、音频、视频和 PDF。全部四个模型都支持 [Google 搜索接地](/docs/google-search)、[代码执行](/docs/code-execution)、[函数调用](/docs/function-calling)、[计算机使用](/docs/computer-use)和[结构化输出](/docs/structured-output)。


:::cards
- [Gemini 4 Carbon](#) — 
- [Gemini 4 Neon](#) — 
- [Gemini 4 Hydrogen](#) — 
- [Gemini 3.5 Flash-Lite](#) — 
:::


## 新特性指南

阅读新特性指南，了解新功能、API 变更、代码示例和迁移步骤。


:::cards
- [Gemini 4 Carbon 新特性](/docs/whats-new-gemini-4-carbon) — 我们最强的推理模型，适用于智能体编码、多模态精确处理以及科学与安全推理。
- [Gemini 4 Neon 新特性](/docs/whats-new-gemini-4-neon) — 前沿级智能，可在复杂的软件工程、知识工作和科学工作流中快速端到端完成任务。
- [Gemini 4 Hydrogen 新特性](/docs/whats-new-gemini-4-hydrogen) — 前沿智能兼具速度与效率，面向日常编码与智能体工作流，提供多达 xhigh 的四个思考级别。
- [Gemini 3.6 与 3.5 Flash-Lite 新特性](/docs/whats-new-gemini-3.6) — 最快、成本最低的 Flash-Lite 模型，适用于高吞吐子智能体、路由，以及从 Gemini 2.5 分步迁移。
:::


## 各模态的最新模型

在启动文本、图像、视频或语音项目时，请选择当前推荐的模型 ID。


:::cards
- [文本、代码与推理](#) — 多模态理解、软件工程、结构化提取和工具调用型智能体。
- [](#) — 会话式图像生成与多轮编辑，支持原生 alpha 透明、图层分解、对象分割，分辨率最高可达 8K。
- [视频](#) — 使用 Gemini Omni 生成和编辑带同步音频的 4K 视频、直播视频流，或分析长视频。
- [音频与语音](#) — 亚秒级双向语音智能体、130 种语言的富有表现力的文本转语音，以及带说话人分离的转写。
:::


## 快速开始

使用 Google GenAI SDK 和 [Interactions API](/docs/interactions-overview)发送你的第一个请求。替换 `model` 即可试用上述任意一个通用层级（`gemini-4-carbon`、`gemini-4-neon`、`gemini-4-hydrogen` 或 `gemini-3.5-flash-lite`）。Live API 模型（`gemini-4-live` 和 `gemini-4-live-translate`）需要通过 [Live API](/docs/live-api)（`BidiGenerateContent`）建立 WebSocket 连接，Interactions API 或 `generateContent` 均不支持它们。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="Explain gravity to a skeptical cat in three short sentences.",
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-carbon",
  input: "Explain gravity to a skeptical cat in three short sentences.",
});

console.log(interaction.output_text);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-carbon",
    "input": "Explain gravity to a skeptical cat in three short sentences."
  }'
```

:::


## 配置你的编程智能体

让你的编程智能体实时访问最新的 Gemini 模型、SDK 语法和文档，从而始终基于最新信息进行开发。

```bash
# Connect the live Gemini Docs MCP server
npx add-mcp "https://gemini-api-docs-mcp.dev"

# Install official Gemini API agent skills
npx skills add google-gemini/gemini-skills --skill gemini-api-dev --global

# Or install the bundled Antigravity plugin
agy plugin install https://github.com/google-gemini/gemini-skills
```

你也可以在任何文档 URL 后追加 `.md`，或将 [`llms.txt`](https://aistudio.google.com/llms.txt) 提供给智能体。编辑器配置与 `AGENTS.md` 模板请参阅[编程智能体配置](/docs/coding-agents)。

## 专用模型

除上述通用模型与媒体模型之外，Gemini API 还包含一些专用端点：

* **[托管智能体](/docs/agents)：**[`antigravity-preview-09-2026`](/docs/antigravity-agent) 用于编码与工具编排，[`deep-research-preview-04-2026`](/docs/deep-research) 用于自主多步骤研究。
* **[Decisions](/docs/decisions-api)：**[`gemini-decision-1`](/docs/models/gemini-decision-1) 用于快速、经过校准的多模态是/否、选择以及评分量表决策，且不产生输出 token。
* **[嵌入](/docs/embeddings)：**[`gemini-embedding-2`](/docs/models/gemini-embedding-2) 用于多模态文本、图像、音频、视频和 PDF 的搜索与 RAG。
* **[音乐生成](/docs/music-generation)：**[`lyria-3.5`](/docs/models/lyria-3.5) 用于录音室级的器乐与声乐曲目。
* **[机器人](/docs/robotics-overview)：**[`gemini-robotics-er-2-preview`](/docs/models/gemini-robotics-er-2-preview) 用于空间推理与具身规划。

## 后续步骤

* 在[选择模型](/docs/choosing-a-model)中确定哪种模型适合你的工作负载、延迟目标和预算。
* 在[所有模型](/docs/models)中浏览完整的端点目录。
* 在[思考指南](/docs/thinking)中调整推理深度与延迟。
* 查看[定价](/docs/pricing)、[速率限制](/docs/rate-limits)、[上下文缓存](/docs/caching)和 [Batch API（成本降低 50%）](/docs/batch-api)。
* 在[弃用](/docs/deprecations)中查看停用日期，在[发布说明](/docs/changelog)中查看最新更新。
