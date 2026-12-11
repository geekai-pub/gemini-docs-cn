---
title: Gemini 2.5 Flash live preview
description: Gemini 2.5 Flash 实时预览版（`gemini-2.5-flash-native-audio-preview-12-2025`）模型规格：数据类型、token 上限、能力支持与价格。
updated: 2026-12-11
---

Live API 让 Gemini 2.5 Flash 能够进行低延迟的实时语音与视频交互。它处理连续的音频、视频或文本流，给出即时、类人的语音回复，为用户带来自然的对话体验。

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-2.5-flash-native-audio-preview-12-2025)

## 文档

有关功能与能力的完整介绍，请参阅 [Live API](/docs/live-api) 指南。

## gemini-2.5-flash-native-audio-preview-12-2025


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-2.5-flash-native-audio-preview-12-2025` |
| 支持的数据类型 | **输入** 音频、视频、文本 **输出** 音频和文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 8,192 |
| 能力 | [**音频生成**](/docs/speech-generation) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 预览版：`gemini-2.5-flash-native-audio-preview-12-2025` |
| 最新更新 | 2025 年 9 月 |
| 知识截止日期 | 2025 年 1 月 |
| 价格 | 见下方[价格](/docs/models/gemini-2.5-flash-native-audio-preview-12-2025#pricing)。 |


## 价格


| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.50（文本） $3.00（音频 / 视频） |
| 输出价格（含思考 token） | 免费 | $2.00（文本） $12.00（音频） |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |
