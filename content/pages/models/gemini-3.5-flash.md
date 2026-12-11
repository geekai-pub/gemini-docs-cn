---
title: Gemini 3.5 Flash
description: Gemini 3.5 Flash（`gemini-3.5-flash`）模型规格：数据类型、token 上限、能力支持与弃用迁移说明。
updated: 2026-12-11
---

:::warning
 **已弃用：** Gemini 3.5 Flash（`gemini-3.5-flash`）已弃用，并已被 [Gemini 3.6 Flash（`gemini-3.6-flash`）](/docs/models/gemini-3.6-flash)取代。它已无法在 Google AI Studio 中选择，对 `gemini-3.5-flash` 的 API 请求会自动路由到 `gemini-3.6-flash`。请将模型字符串更新为 `gemini-3.6-flash`（或 [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash)）。
:::


​Gemini 3.5 Flash 是一款已弃用的早期 Flash 模型，曾以更高的速度和更低的成本，为真实世界的任务提供持续的前沿级智能。

## 文档

有关功能与能力的完整介绍，请访问 [Gemini 3.5 Flash 新特性](/docs/whats-new-gemini-3.5)页面。

## gemini-3.5-flash


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.5-flash` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频和 PDF **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 1,048,576 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**计算机使用**](/docs/computer-use) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**优先推理**](/docs/priority-inference) 支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 已弃用：`gemini-3.5-flash`（自动路由至 `gemini-3.6-flash`） * 预览版：`gemini-3-flash-preview` |
| 最新更新 | 2026 年 5 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-5-flash/) |
