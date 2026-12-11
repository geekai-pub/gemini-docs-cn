---
title: 智能体概览
description: 了解 Gemini API 上的托管智能体：可用智能体、仪表盘、安全最佳实践、计费、限制与主流智能体框架。
updated: 2026-12-11
---

Gemini API 上的托管智能体为你提供了一个可配置的智能体执行框架（agent harness）。一次 API 调用即可置备一台 Linux 沙箱，智能体在其中自主推理、执行代码、管理文件并浏览网页。


:::cards
- [快速开始](/docs/managed-agents-quickstart) — 发出你的第一个智能体请求、以流式接收响应，并构建自定义智能体。
- [Antigravity 智能体](/docs/antigravity-agent) — 默认智能体的能力、工具、多模态输入与定价。
- [AI Studio 中的智能体](/docs/aistudio-agents) — 在仪表盘中观测和管理已部署的智能体，或在 Playground 中快速原型验证。
:::


:::tip
**以可视方式观测和管理已部署的智能体：** 请参阅下文的[托管智能体仪表盘](/docs/agents#managed-agents-dashboard)一节，或阅读 [Google AI Studio 中的智能体指南](/docs/aistudio-agents#managed-agents-dashboard)。
:::


## 可用的托管智能体

* **[Antigravity 智能体](/docs/antigravity-agent)**：基于 Gemini 4 Hydrogen 构建的通用托管智能体。它可以在 Google 托管的安全 Linux 沙箱中运行代码、管理文件并搜索网页。你可以用自己的指令、技能和数据扩展它，以[构建自定义智能体](/docs/custom-agents)。

* **[Deep Research](/docs/deep-research)**：自主研究智能体，能够规划、执行并综合多步骤的研究任务，适用于市场分析、尽职调查和文献综述等场景。


如果你希望直接从 shell 或 CI 流水线中调用和管理 Gemini 托管智能体，而不引入 SDK 依赖，可使用 [Gemini API CLI](/docs/cli)（`gemini-api`）。

## 托管智能体仪表盘

你通过 API 或 CLI 创建的每个托管智能体都会出现在 Google AI Studio 中 **Observe > Agents** 下的[托管智能体仪表盘](https://aistudio.google.com/agent-dashboard)上。使用该仪表盘即可管理和观测已部署的智能体，无需编写自定义工具：

*   **Configuration（配置）**：就地编辑智能体的显示名称、描述、模型、系统指令、内置工具和自定义函数工具，并查看已配置的 MCP 服务器。
*   **Triggers（触发器）**：创建、编辑和删除定时（Cron）触发器与 Webhook 触发器，并按需运行定时（Cron）触发器以测试端到端执行。
*   **Interactions（交互）**：查看最近的智能体运行记录，包括结构化的轮次、工具调用、token 用量以及关联的触发器。
*   **Files & environment（文件与环境）**：浏览智能体沙箱 Linux 环境中持久化的 `/workspace` 文件。
*   **Network & credentials（网络与凭据）**：核查出站网络允许列表以及绑定的只写凭据。

如需了解每个标签页的完整操作演练，请参阅 [Google AI Studio 中的智能体](/docs/aistudio-agents#managed-agents-dashboard)。

## 安全与最佳实践


:::note
注意：托管智能体处于 **Public Preview（公开预览）** 阶段。在敏感工作流中依赖智能体的行为与输出之前，请先审查它们。
:::


**每个智能体**都运行在操作系统级别隔离的沙箱环境中。默认情况下，该沙箱具有不受限制的出站网络访问。你可以使用允许列表（allowlist）限制或禁用网络访问。

### 网络访问

默认情况下，环境具有不受限制的出站网络访问。可使用 `network` 允许列表将出站流量限制到特定域名或通配符模式。有关配置细节，请参阅[网络允许列表](/docs/aistudio-agents#network-allow-list)（AI Studio）或[网络规则](/docs/custom-agents#with-network-rules)（API）。

### 外部工具与 API

你可以连接外部工具和 API 来扩展智能体。请仅使用来自可信来源的工具，并将权限限制在最小必要范围。将密钥存储为托管凭据并以 ID 引用，这样出站代理会在请求时注入它们，密钥永远不会在沙箱内部暴露。智能体可以使用它有权访问的任何凭据，因此请只提供你愿意授予完整权限范围的凭据。

* 使用最小权限的服务账号或 API key。
* 优先使用短期有效的 token，而非长期有效的密钥。
* 只提供你愿意授予完整权限范围的凭据。
* 按固定周期轮换凭据。

有关凭据类型和管理操作，请参阅[凭据](/docs/agent-credentials)。你也可以在允许列表规则中就地设置请求头，参见[网络配置](/docs/agent-environment#network-configuration)。

### 人工监督

在部署输出（生成的代码、数据转换、配置变更）之前务必进行验证，尤其是对于会修改数据或与外部系统交互的任务。

## 计费

托管智能体采用按用量付费的模式，依据 Gemini 模型的 token 用量与工具使用情况计费。一次交互可能触发多个推理循环，通常消耗 10 万到 300 万个 tokens。在预览期间，环境计算**不计费**。各项任务的费用明细请参阅[预估费用](/docs/antigravity-agent#availability-and-pricing)。


| 功能 | 模型 | 工具 |
| --- | --- | --- |
| [Gemini Deep Research 智能体](/docs/deep-research) | 所有模型推理均按 Gemini 标准目录价格计费，包括输入、输出以及智能体循环中产生的中间输入/推理 tokens。 | 工具使用费按现有定价结构收取，并保留标准区分：Search Grounding（检索到的 tokens 不计入）与 Url_context / File Search（检索到的 tokens 计入所有其他工具）。 |
| [Gemini API 中的托管智能体](/docs/agents) | 所有模型推理均按 Gemini 标准目录价格计费，包括输入、输出以及智能体循环中产生的中间输入/推理 tokens。 | 在预览期内，环境计算（CPU、内存、沙箱执行）不计费。 |
| [Antigravity 智能体](/docs/antigravity-agent) | 所有模型推理均按 Gemini 标准目录价格计费，包括输入、输出以及智能体循环中产生的中间输入/推理 tokens。 | 在预览期内，环境计算（CPU、内存、沙箱执行）不计费。 |


## 限制

| 限制项 | 说明 |
| :--- | :--- |
| **环境生命周期** | 环境在闲置 7 天后会被永久删除。 |
| **VM 关机** | 为节省资源，VM 在一段短暂的闲置后会被关机。下一次请求会恢复状态（伴随冷启动）。 |
| **预装软件** | 基于 Ubuntu 的环境，预装 Python 3.12 与 Node.js 22。有关环境基础镜像的更多信息，请参阅[预装软件](/docs/agent-environment#pre-installed-software)。 |
| **智能体数量上限** | 最多可拥有 1,000 个托管智能体。 |

## 智能体框架

你还可以使用以下框架和 SDK 基于 Gemini 构建智能体：

* [**LangChain / LangGraph**](/docs/langgraph-example)：使用图结构构建有状态的复杂应用流程与多智能体系统。

* [**LlamaIndex**](/docs/llama-index)：将 Gemini 智能体连接到你自己的私有数据，实现 RAG 增强的工作流。

* [**CrewAI**](/docs/crewai-example)：编排协作式、角色扮演的自主 AI 智能体。

* [**Vercel AI SDK**](/docs/vercel-ai-sdk-example)：使用 JavaScript/TypeScript 构建 AI 驱动的用户界面与智能体。

* [**Google ADK**](https://google.github.io/adk-docs/get-started/python/)：用于构建和编排可互操作 AI 智能体的开源框架。

*   [**Genkit**](https://genkit.dev)：使用 TypeScript、Go、Python 和 Dart 构建全栈 AI 应用与智能体。

* [**Antigravity SDK**](https://antigravity.google/product/antigravity-sdk)：使用驱动 Google Antigravity 的同一套工具、智能体循环与上下文管理来构建自主 AI 智能体，可用 Python 编程。
