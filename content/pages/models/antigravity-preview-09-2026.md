---
title: Antigravity preview
description: Antigravity preview（`antigravity-preview-09-2026`）托管智能体规格：数据类型、token 上限与定价说明。
updated: 2026-12-11
---

这是一款强大的通用型托管智能体，专为自主的多步骤工作流而设计。该模型在 Google 托管的、安全隔离的 Linux 沙箱内进行规划、推理、运行代码、管理文件并搜索网页。

2026 年 9 月发布的版本（`antigravity-preview-09-2026`）升级了运行时框架，带来改进的提示缓存、原生代码搜索工具，以及高效的行范围文件编辑。

## 文档

有关功能、能力与代码示例的完整介绍，请访问 [Antigravity Agent](/docs/antigravity-agent) 页面。

## antigravity-preview-09-2026


| 属性 | 说明 |
| --- | --- |
| 智能体代码 | **Interactions API** `antigravity-preview-09-2026` |
| 支持的数据类型 | **输入** 文本、图像 **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入上下文窗口** 1,048,576（在约 135k 时压缩） **输出 token 上限** 65,536 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。预览版：`antigravity-preview-09-2026` |
| 最新更新 | 2026 年 9 月 |
| 价格 | 见下方[价格](/docs/models/antigravity-preview-09-2026#pricing)。 |


## 价格


| 功能 | 模型 | 工具 |
| --- | --- | --- |
| [Gemini Deep Research 智能体](/docs/deep-research) | 所有模型推理均按 Gemini 标准价目表计费，包括输入、输出，以及智能体循环过程中产生的中间输入 / 推理 token。 | 工具使用费按现行定价结构收取，并保持标准区分：搜索接地（检索到的 token 不计入）与 Url_context / File Search（检索到的 token 计入其他所有工具）。 |
| [Gemini API 中的托管智能体](/docs/agents) | 所有模型推理均按 Gemini 标准价目表计费，包括输入、输出，以及智能体循环过程中产生的中间输入 / 推理 token。 | 预览期内，环境计算（CPU、内存、沙箱执行）不计费。 |
| [Antigravity Agent](/docs/antigravity-agent) | 所有模型推理均按 Gemini 标准价目表计费，包括输入、输出，以及智能体循环过程中产生的中间输入 / 推理 token。 | 预览期内，环境计算（CPU、内存、沙箱执行）不计费。 |
