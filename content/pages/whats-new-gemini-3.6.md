---
title: Gemini 3.6 与 3.5 Flash-Lite 新特性
description: 介绍 Gemini 3.6 Flash 与 3.5 Flash-Lite 的新特性、API 变更、迁移步骤与价格。
updated: 2026-12-11
---

Gemini 3.6 Flash（`gemini-3.6-flash`）与 Gemini 3.5 Flash-Lite
（`gemini-3.5-flash-lite`）是 Gemini 3 系列中的上一代版本，仍可用于生产环境。如需了解我们最新的 Flash 模型，请参阅
[Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)。

* **Gemini 3.6 Flash**：在复杂的智能体任务与多模态任务上表现更强，同时降低 token 用量，价格低于 3.5 Flash。
* **Gemini 3.5 Flash-Lite**：3.5 系列中速度最快、成本最低的模型。在高吞吐执行方面优于前几代 Flash-Lite。

本指南介绍每个模型引入的新特性、哪些 API 变更会影响你的代码，以及如何迁移。


:::note
你可以使用支持[技能（skills）](/docs/coding-agents#gemini-api-dev)的编程智能体（例如 Antigravity）来自动完成这次迁移。
:::


:::tabs

@tab 标签

1. 安装技能：

   ```bash
   npx skills add google-gemini/gemini-skills --skill gemini-interactions-api --global
   ```

2. 应用技能：

   ```bash
   /gemini-interactions-api migrate my app to Gemini 3.6 Flash
   ```

@tab 标签

1. 安装技能：

   ```bash
   npx skills add google-gemini/gemini-skills --skill gemini-interactions-api --global
   ```

2. 应用技能：

   ```bash
   /gemini-interactions-api migrate my app to Gemini 3.5 Flash-Lite
   ```

:::


## 新模型

| 模型 | 模型 ID | 默认思考级别 | 价格 | 说明 |
| :--- | :--- | :---: | --- | :--- |
| Gemini 3.6 Flash | `gemini-3.6-flash` | `medium` | 见下方 [Gemini 3.6 Flash 价格](/docs/whats-new-gemini-3.6#pricing-gemini-3.6-flash)。 | 在智能体与多模态任务中兼顾速度与智能。 |
| Gemini 3.5 Flash-Lite | `gemini-3.5-flash-lite` | `minimal` | 见下方 [Gemini 3.5 Flash-Lite 价格](/docs/whats-new-gemini-3.6#pricing-gemini-3.5-flash-lite)。 | 3.5 系列中速度最快、成本最低的模型，适合高吞吐执行。 |

两个模型都支持 1M token 上下文窗口、最大 64k 输出 token、思考功能，以及包括 [Computer Use](/docs/computer-use) 在内的全套内置工具。

完整的规格请参阅模型页面：

* [Gemini 3.6 Flash 模型页面](/docs/models/gemini-3.6-flash)
* [Gemini 3.5 Flash-Lite 模型页面](/docs/models/gemini-3.5-flash-lite)

完整的定价详情，请参阅下方[定价部分](/docs/whats-new-gemini-3.6#pricing)或[价格页面](/docs/pricing)。

## 快速开始


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.6-flash",
    input="Write a three.js script that renders an interactive 3D robot."
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
  const interaction = await ai.interactions.create({
    model: "gemini-3.6-flash",
    input: "Write a three.js script that renders an interactive 3D robot.",
  });
  console.log(interaction.output_text);
}

await main();
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions"   -H "x-goog-api-key: $GEMINI_API_KEY"   -H 'Content-Type: application/json'   -X POST   -d '{
    "model": "gemini-3.6-flash",
    "input": {
      "parts": [{"text": "Write a three.js script that renders an interactive 3D robot."}]
    }
  }'
```

:::


## Gemini 3.6 Flash 的新特性

* **减少 token 与轮次：**相比 Gemini 3.5，以更少的推理步骤、对话轮次和工具调用完成多步骤工作流。它还减少了执行循环的螺旋式失控。
* **改进的代码生成：**生成更高质量、可直接用于生产的代码，减少不必要的修改和调试循环。
* **更好的指令遵循**：在诊断任务中减少不必要的文件更改。
* **强大的多模态与空间推理：**在图表解读、可视化蓝图转换和多元素网页布局生成方面表现更好。
* **前置的程序化检查：**比 Gemini 3.5 Flash 更频繁地倾向于在做出修改之前先运行诊断代码脚本。这能提高复杂任务的准确性，但在常规前端工作中可能增加额外的探索步骤。
* **支持 Computer Use：**作为内置工具支持智能体式 UI 自动化。
* **UI 样式偏好**：更擅长编写功能性代码，不过人工评估者在视觉布局与样式方面更偏爱早期模型。你可以通过提供明确的设计指南来缓解这一问题。
* **默认思考强度（medium）：**使用与 Gemini 3.5 Flash 相同的 `medium` 默认思考级别。
* **更低的价格**：输出 token 成本低于 3.5 Flash（见 [Gemini 3.6 Flash 价格](/docs/whats-new-gemini-3.6#pricing-gemini-3.6-flash)）。

## Gemini 3.5 Flash-Lite 的新特性

* **降低的任务执行延迟：**在 3.5 系列中拥有最高的吞吐量，适合大批量数据解析与文档抽取。
* **增强的推理与多模态表现：**从 Gemini 2.5 Flash 迁移的有力路径，在 HLE 等推理任务（18.0% 对比 11.0%）和 CharXIV 等多模态基准（74.5% 对比 63.7%）上得分更高。
* **子智能体编排与工具可靠性：**提高代码执行、搜索和 MCP 工作流中工具执行的可靠性。对于自主规划与复杂子智能体任务，请提高思考级别。
* **改进的文档理解：**提高文档解析与结构化数据抽取的准确性。可根据文档复杂度尝试 minimal 与 high 两种思考级别。
* **交互式 Web 编码与表格数据处理：**通过使用轻量代码执行进行规划，在前端 JavaScript 和表格数据处理方面表现强劲。
* **聊天机器人与角色持续性：**相比 Gemini 3.1 Flash-Lite，多轮指令遵循与角色一致性更强。
* **支持 Computer Use：**作为内置工具支持智能体式 UI 自动化。

## 选择合适的 Flash 或 Flash-Lite 模型

使用下表为你的工作负载选择合适的模型与迁移路径。

两个模型都要求移除已弃用的采样参数（`temperature`、`top_p`、`top_k`）以及预填充的模型轮次。详情请参阅 [API 变更](/docs/whats-new-gemini-3.6#api-changes-and-parameter-updates)。

| 模型 | 主要用例 | 建议迁移目标 |
| :--- | :--- | :--- |
| **Gemini 3.6 Flash**（`gemini-3.6-flash`） | 代码生成、空间/多模态推理、多步骤智能体工作流 | **Gemini 3.5 Flash**、**Gemini 3 Flash（预览版）** 或 **Gemini 3.1 Pro** |
| **Gemini 3.5 Flash-Lite**（`gemini-3.5-flash-lite`） | 自主子智能体执行、大批量数据分析与文档抽取、结构化 JSON 解析 | **Gemini 3.1 Flash-Lite** 或 **Gemini 2.5 Flash** |

## Antigravity 智能体支持

Gemini 3.6 Flash 在 Gemini Managed Agents 中引入了对 [Antigravity 智能体](/docs/antigravity-agent)的支持。

如需最新的代码示例和默认智能体配置，请参阅 [Antigravity 智能体指南](/docs/antigravity-agent)和 [Gemini 3.8 Flash 指南](/docs/whats-new-gemini-3.8#updated-antigravity-agent)。

## API 变更与参数更新

从 Gemini 3.6 Flash 与 Gemini 3.5 Flash-Lite 开始，以下 API 变更适用于这些模型以及未来所有 Gemini 模型版本。

* **采样参数弃用**：`temperature`、`top_p` 和 `top_k` 已弃用。API 会忽略这些参数，并在未来的模型版本中返回错误。
* **预填充模型轮次校验**：不再支持预填充模型轮次。如果请求中最后一个非空轮次是 `model` 轮次，API 会返回 `400` 错误。

以下各节为每项 API 变更提供详细说明和代码示例。

### 1. 采样参数弃用（temperature、top_p、top_k）

`temperature`、`top_p` 和 `top_k` 已弃用并被忽略。在未来的模型版本中，提供这些参数会返回 HTTP 400 错误。**请从所有请求中移除这些参数。**

```python
# ⚠️ Remove these parameters (deprecated)
generation_config = {
     "temperature": 0.7,
     "top_p": 0.9,
     "top_k": 40,
}
```

为了提高确定性，请为你的具体用例定义系统指令，写明明确的规则。

### 2. 预填充模型轮次校验

以非空的 model 角色轮次结尾的 API 请求不被允许，会返回 **HTTP 400 错误**。

#### ⚠️ 应避免

在旧版 `generateContent` 或原始 REST 请求体中，现在不允许以 model 角色轮次结尾：

```json
/* ❌ DO NOT: End payload contents with a 'model' role turn */
{
  "contents": [
    {"role": "user", "parts": [{"text": "Translate 'Hello world' to Spanish."}]},
    {"role": "model", "parts": [{"text": "Translation:"}]}  /* ❌ Returns error */
  ]
}
```

#### ✅ 推荐的迁移方式（Interactions API）

在 Interactions API 中，模型轮次不会被手动预填充。如果你的应用此前通过预填充模型轮次来抑制开场白或强制 JSON 格式化，请改用 system_instruction 或[结构化输出](/docs/structured-output)。

```python
# ✅ RECOMMENDED: Use system_instruction in the Interactions API to specify output format
interaction = client.interactions.create(
    model="gemini-3.6-flash",
    input="Translate 'Hello world' to Spanish.",
    system_instruction="Output only the translation without introductory text.",
)
```

## 迁移清单


:::note
你可以使用支持[技能（skills）](/docs/coding-agents#gemini-api-dev)的编程智能体（例如 Antigravity）来自动完成这次迁移。
:::


:::tabs

@tab 标签

1. 安装技能：

   ```bash
   npx skills add google-gemini/gemini-skills --skill gemini-interactions-api --global
   ```

2. 应用技能：

   ```bash
   /gemini-interactions-api migrate my app to Gemini 3.6 Flash
   ```

@tab 标签

1. 安装技能：

   ```bash
   npx skills add google-gemini/gemini-skills --skill gemini-interactions-api --global
   ```

2. 应用技能：

   ```bash
   /gemini-interactions-api migrate my app to Gemini 3.5 Flash-Lite
   ```

:::


### 迁移到 gemini-3.6-flash

* **更新模型 ID：**将目标模型字符串改为 `gemini-3.6-flash`。
* **应用参数更新：**移除已弃用的采样参数（`temperature`、`top_p`、`top_k`）、`candidate_count`（Gemini 3 及更高版本不支持）以及预填充的模型轮次，详见 [API 变更与参数更新](/docs/whats-new-gemini-3.6#api-changes-and-parameter-updates)。
* **配置思考级别：**用 `thinking_level`（`"medium"` 或 `"high"`）替换 `thinking_budget`。
* **检查函数调用：**
  * 将多模态资产放在响应负载中。
  * 使用 `\n\n` 格式化内联指令。
  * 如果你看到与工具前文本相关的 `Malformed_Function_Call` 错误，请参阅[工具前文本要求的变通方案](/docs/function-calling#workarounds-for-pre-tool-text-requirements)。

*   **Gemini 3.x 基础要求：**关于 SDK 更新与思考签名保留，请参阅[思考签名](/docs/thinking#signatures)。

### 迁移到 gemini-3.5-flash-lite

* **更新模型 ID：**将目标模型字符串改为 `gemini-3.5-flash-lite`。
* **配置思考强度级别：**
  * 对于大批量抽取、路由或分类：将 `thinking_level` 保持为 `"minimal"`（默认），以获得最大吞吐量。
  * 对于带工具调用、代码执行或多步推理的自主子智能体：将 `thinking_level` 设为 `"medium"` 或 `"high"`，以防止工具被过早终止。

* **移除已弃用参数并校验函数调用：**应用[与 3.6 Flash 相同的规则](/docs/whats-new-gemini-3.6#migrate-to-gemini-3-6-flash)。
*   **Gemini 3.x 基础要求：**请参阅
    [思考签名](/docs/thinking#signatures)。

## 价格

### Gemini 3.6 Flash


:::tabs

@tab 标签

| 功能 | 免费层 | 付费层，每 100 万 token（美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 2026 年 12 月 31 日前 $0.75。2027 年 1 月 1 日起 $1.50。 |
| 输出价格（含思考 token） | 免费 | 2026 年 12 月 31 日前 $3.75。2027 年 1 月 1 日起 $7.50。 |
| 上下文缓存价格 | 免费 | 2026 年 12 月 31 日前 $0.075。2027 年 1 月 1 日起 $0.15。存储价格：2026 年 12 月 31 日前每 100 万 token 每小时 $0.50；2027 年 1 月 1 日起每 100 万 token 每小时 $1.00。 |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每日 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)限制）。 |
| Google Maps 接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层 | 付费层，每 100 万 token（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | 2026 年 12 月 31 日前 $0.375。2027 年 1 月 1 日起 $0.75。 |
| 输出价格（含思考 token） | 不可用 | 2026 年 12 月 31 日前 $1.875。2027 年 1 月 1 日起 $3.75。 |
| 上下文缓存价格 | 不可用 | 2026 年 12 月 31 日前 $0.0375。2027 年 1 月 1 日起 $0.075。存储价格：2026 年 12 月 31 日前每 100 万 token 每小时 $0.50；2027 年 1 月 1 日起每 100 万 token 每小时 $1.00。 |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每日 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)限制）。 |
| Google Maps 接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层 | 付费层，每 100 万 token（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | 2026 年 12 月 31 日前 $0.375。2027 年 1 月 1 日起 $0.75。 |
| 输出价格（含思考 token） | 不可用 | 2026 年 12 月 31 日前 $1.875。2027 年 1 月 1 日起 $3.75。 |
| 上下文缓存价格 | 不可用 | 2026 年 12 月 31 日前 $0.0375。2027 年 1 月 1 日起 $0.075。存储价格：2026 年 12 月 31 日前每 100 万 token 每小时 $0.50；2027 年 1 月 1 日起每 100 万 token 每小时 $1.00。 |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每日 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)限制）。 |
| Google Maps 接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层 | 付费层，每 100 万 token（美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 2026 年 12 月 31 日前 $1.35。2027 年 1 月 1 日起 $2.70。 |
| 输出价格（含思考 token） | 免费 | 2026 年 12 月 31 日前 $6.75。2027 年 1 月 1 日起 $13.50。 |
| 上下文缓存价格 | 免费 | 2026 年 12 月 31 日前 $0.135。2027 年 1 月 1 日起 $0.27。存储价格：2026 年 12 月 31 日前每 100 万 token 每小时 $0.50；2027 年 1 月 1 日起每 100 万 token 每小时 $1.00。 |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每日 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)限制）。 |
| Google Maps 接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 客户向 Gemini 提交的一次请求可能会产生一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

** 可在 Google AI Studio 中测试。

### Gemini 3.5 Flash-Lite


:::tabs

@tab 标签

| 功能 | 免费层 | 付费层，每 100 万 token（美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.30（文本 / 图像 / 视频 / 音频） |
| 输出价格（含思考 token） | 免费 | $2.50 |
| 上下文缓存价格 | 不可用 | $0.03；每 100 万 token 每小时 $1.00（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每日 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)限制）。 |
| Google Maps 接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会产生一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**可在 Google AI Studio 中测试。

@tab 标签

| 功能 | 免费层 | 付费层，每 100 万 token（美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.15（文本 / 图像 / 视频 / 音频） |
| 输出价格（含思考 token） | 免费 | $1.25 |
| 上下文缓存价格 | 不可用 | $0.015；每 100 万 token 每小时 $1.00（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每日 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)限制）。 |
| Google Maps 接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会产生一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**可在 Google AI Studio 中测试。

@tab 标签

| 功能 | 免费层 | 付费层，每 100 万 token（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.15（文本 / 图像 / 视频 / 音频） |
| 输出价格（含思考 token） | 不可用 | $1.25 |
| 上下文缓存价格 | 不可用 | $0.02；每 100 万 token 每小时 $1.00（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每日 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)限制）。 |
| Google Maps 接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会产生一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**可在 Google AI Studio 中测试。

@tab 标签

| 功能 | 免费层 | 付费层，每 100 万 token（美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.54（文本 / 图像 / 视频 / 音频） |
| 输出价格（含思考 token） | 免费 | $4.50 |
| 上下文缓存价格 | 不可用 | $0.05；每 100 万 token 每小时 $1.00（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受每日 1,500 次请求的[每日上限](/docs/pricing#pricing-for-tools)限制）。 |
| Google Maps 接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


*客户向 Gemini 提交的一次请求可能会产生一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

**可在 Google AI Studio 中测试。

:::


## 其他模型

*   [选择模型](/docs/choosing-a-model)
*   [最新 Gemini 模型](/docs/latest-model)
*   [Gemini 4 Neon](/docs/whats-new-gemini-4-neon)
*   [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen)
*   [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon)
*   [Gemini 4 Argon](/docs/whats-new-gemini-4-argon)
*   [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8)
*   [查看所有模型](/docs/models)

## 下一步

* 在[模型概览](/docs/models)查看 API 规格。
* 在 [Interactions API 指南](/docs/interactions-overview)中探索多智能体编排。
* 在 [Google AI Studio](https://aistudio.google.com/) 中测试并优化提示词。
