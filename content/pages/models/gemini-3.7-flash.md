---
title: Gemini 3.7 Flash
description: Gemini 3.7 Flash（`gemini-3.7-flash`）模型规格：数据类型、token 上限、能力支持与弃用迁移说明。
updated: 2026-12-11
---

:::warning
 **已弃用：** Gemini 3.7 Flash（`gemini-3.7-flash`）已弃用，并已被 [Gemini 3.8 Flash（`gemini-3.8-flash`）](/docs/latest-model)取代。它已无法在 Google AI Studio 中选择，对 `gemini-3.7-flash` 的 API 请求会自动路由到 `gemini-3.8-flash`。
:::


​Gemini 3.7 Flash 是 Gemini 3 系列原生多模态推理模型中的上一代模型，现已被 [Gemini 3.8 Flash](/docs/latest-model)取代。

## 文档

有关功能与能力的参考介绍，请访问 [Gemini 3.7 Flash 新特性](/docs/whats-new-gemini-3.7)页面；如需 Gemini 3.8 Flash，请访问[最新模型](/docs/latest-model)页面。

## gemini-3.7-flash


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.7-flash` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频和 PDF **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 1,048,576 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**计算机使用**](/docs/computer-use) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 注：不支持 `minimal`，会返回错误。 [**URL 上下文**](/docs/url-context) 支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**优先推理**](/docs/priority-inference) 支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 已弃用：`gemini-3.7-flash`（自动路由至 `gemini-3.8-flash`） |
| 最新更新 | 2026 年 8 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-7-flash/) |
