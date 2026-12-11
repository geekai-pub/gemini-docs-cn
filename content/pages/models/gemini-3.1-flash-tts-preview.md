---
title: Gemini 3.1 Flash TTS (text-to-speech) preview
description: Gemini 3.1 Flash TTS（`gemini-3.1-flash-tts-preview`）模型规格：数据类型、token 上限、能力支持与价格。
updated: 2026-12-11
---

:::note
`gemini-3.1-flash-tts-preview` 是一款旧版预览模型。对于新工作负载和生产工作负载，请迁移到 [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)（`gemini-3.8-flash-tts`）或 [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)（`gemini-3.8-flash-lite-tts`）。参见[迁移指南](/docs/speech-generation#migration)。
:::


​Gemini 3.1 Flash TTS Preview 模型提供强大、低延迟的语音生成，具备自然的输出、可引导的提示词，以及用于精确控制旁白的富有表现力的音频标签。

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-3.1-flash-tts-preview)

## 文档

Gemini 3.1 Flash TTS Preview 模型引入了用于控制旁白的富有表现力的[音频标签](/docs/speech-generation#controllable)，并整体提升了自然度、可控性和多语言能力。

有关功能与能力的完整介绍，请参阅[文本转语音](/docs/speech-generation)指南。

## gemini-3.1-flash-tts-preview


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.1-flash-tts-preview` |
| 支持的数据类型 | **输入** 文本 **输出** 音频 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 8,192 **输出 token 上限** 16,384 |
| 能力 | [**音频生成**](/docs/speech-generation) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 不支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 不支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* `gemini-3.1-flash-tts-preview` |
| 最新更新 | 2026 年 4 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-1-flash-audio/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.1-flash-tts-preview#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $1.00（文本） |
| 输出价格 | 免费 | $20.00（音频） |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $0.50（文本） |
| 输出价格 | 不可用 | $10.00（音频） |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::
