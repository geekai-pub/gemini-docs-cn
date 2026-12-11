---
title: Gemini 2.5 Flash
description: Gemini 2.5 Flash（`gemini-2.5-flash`）模型规格：输入输出类型、token 上限、能力支持，以及弃用与替代模型说明。
updated: 2026-12-11
---

:::warning
Gemini 2.5 Flash（`gemini-2.5-flash`）已[弃用](/docs/deprecations#gemini-2.5-flash-models)，且已无法在 Google AI Studio 中选择。对 `gemini-2.5-flash` 的 API 请求会自动路由到替代模型 [Gemini 3.5 Flash-Lite（`gemini-3.5-flash-lite`）](/docs/models/gemini-3.5-flash-lite)，并按 [Gemini 3.5 Flash-Lite 的价格](/docs/pricing#gemini-3.5-flash-lite)计费。

请将模型字符串更新为 `gemini-3.5-flash-lite`，并查阅 [Gemini 3.5 Flash-Lite 迁移指南](/docs/whats-new-gemini-3.6#migrate-to-gemini-3-5-flash-lite)。破坏性 API 变更包括函数调用与 `thought_signature` 校验、以 `thinking_level` 替代 `thinking_budget`，以及移除采样参数和预填充的模型轮次。
:::


​Gemini 2.5 Flash 是一款已弃用的早期 Flash 模型，曾为大规模处理、低延迟高吞吐任务（含思考）以及智能体用例提供均衡的性价比。

## gemini-2.5-flash


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-2.5-flash` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频 **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 1,048,576 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**优先推理**](/docs/priority-inference) 支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 已弃用：`gemini-2.5-flash`（自动路由至 `gemini-3.5-flash-lite`） * 已关停：[gemini-2.5-flash-preview-09-2025](/docs/models/gemini-2.5-flash-preview-09-2025) |
| 最新更新 | 2025 年 6 月 |
| 知识截止日期 | 2025 年 1 月 |
