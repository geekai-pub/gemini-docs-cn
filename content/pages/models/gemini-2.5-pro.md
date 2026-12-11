---
title: Gemini 2.5 Pro
description: Gemini 2.5 Pro（`gemini-2.5-pro`）模型规格：输入输出类型、token 上限、能力支持，以及弃用与替代模型说明。
updated: 2026-12-11
---

:::warning
Gemini 2.5 Pro（`gemini-2.5-pro`）已[弃用](/docs/deprecations#gemini-2.5-pro-models)，且已无法在 Google AI Studio 中选择。对 `gemini-2.5-pro` 的 API 请求会自动路由到替代模型 [Gemini 3.8 Flash（`gemini-3.8-flash`）](/docs/models/gemini-3.8-flash)，并按 [Gemini 3.8 Flash 的价格](/docs/pricing#gemini-3.8-flash)计费。

请将模型字符串更新为 `gemini-3.8-flash`，并查阅 [Gemini 3.8 Flash 迁移指南](/docs/whats-new-gemini-3.8#migrate-to-gemini-3-8-flash)。破坏性 API 变更包括函数调用与 `thought_signature` 校验、以 `thinking_level` 替代 `thinking_budget`，以及移除采样参数和预填充的模型轮次。
:::


​Gemini 2.5 Pro 是一款已弃用的早期思考模型，能够对代码、数学和 STEM 领域的复杂问题进行推理。它还能利用长上下文分析大型数据集、代码库和文档。

## gemini-2.5-pro


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-2.5-pro` |
| 支持的数据类型 | **输入** 音频、图像、视频、文本和 PDF **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 1,048,576 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**优先推理**](/docs/priority-inference) 支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 已弃用：`gemini-2.5-pro`（自动路由至 `gemini-3.8-flash`） |
| 最新更新 | 2025 年 6 月 |
| 知识截止日期 | 2025 年 1 月 |
