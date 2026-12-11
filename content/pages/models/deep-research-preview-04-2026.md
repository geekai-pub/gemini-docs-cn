---
title: Deep Research preview
description: Deep Research preview（`deep-research-preview-04-2026`）智能体规格：数据类型、token 上限与定价说明。
updated: 2026-12-11
---

一款强大的智能体式研究员，专为自主的多步骤调研而设计，能够将复杂信息综合为全面的、带引用的报告。该模型支持协作式规划、可视化、MCP 服务器和 File Search。它提供两个版本：侧重速度与效率的 Deep Research，以及侧重最大化全面性的 Deep Research Max。

## 文档

有关功能与能力的完整介绍，请访问 [Deep Research](/docs/deep-research) 页面。

## deep-research-preview-04-2026


| 属性 | 说明 |
| --- | --- |
| 智能体代码 | **Interactions API** `deep-research-preview-04-2026` |
| 支持的数据类型 | **输入** 文本、图像、PDF、音频、视频 **输出** 文本（带引用的报告）、图像 |
| Token 限制[[*]](/docs/tokens) | **输入上下文窗口** 1,048,576 **输出 token 上限** 65,536 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。预览版：`deep-research-preview-04-2026` Max：`deep-research-max-preview-04-2026` |
| 最新更新 | 2026 年 4 月 |
| 价格 | 见下方[价格](/docs/models/deep-research-preview-04-2026#pricing)。 |


## 价格


| 功能 | 模型 | 工具 |
| --- | --- | --- |
| [Gemini Deep Research 智能体](/docs/deep-research) | 所有模型推理均按 Gemini 标准价目表计费，包括输入、输出，以及智能体循环过程中产生的中间输入 / 推理 token。 | 工具使用费按现行定价结构收取，并保持标准区分：搜索接地（检索到的 token 不计入）与 Url_context / File Search（检索到的 token 计入其他所有工具）。 |
| [Gemini API 中的托管智能体](/docs/agents) | 所有模型推理均按 Gemini 标准价目表计费，包括输入、输出，以及智能体循环过程中产生的中间输入 / 推理 token。 | 预览期内，环境计算（CPU、内存、沙箱执行）不计费。 |
| [Antigravity Agent](/docs/antigravity-agent) | 所有模型推理均按 Gemini 标准价目表计费，包括输入、输出，以及智能体循环过程中产生的中间输入 / 推理 token。 | 预览期内，环境计算（CPU、内存、沙箱执行）不计费。 |
