---
title: Gemini 3.5 Live translate
description: Gemini 3.5 Live Translate（`gemini-3.5-live-translate-preview`）模型规格：数据类型、token 上限、能力支持与价格。
updated: 2026-12-11
---

:::note
[Gemini 4 Live Translate](/docs/models/gemini-4-live-translate)（`gemini-4-live-translate`）现已可用，初始等待时间约为原来的一半，提供 2,000 多种可选预设音色，并改进了回声处理。参见[迁移指南](/docs/models/gemini-4-live-translate#migrating)。
:::


​Gemini 3.5 Live Translate 是我们的低延迟音频到音频模型，针对口语对话的实时翻译进行了优化。它可以实现无缝的双向翻译，具备高准确度和自然的语音输出。

[在 Google AI Studio 中试用](https://aistudio.google.com/live?model=gemini-3.5-live-translate-preview)

## 文档

有关功能与能力的完整介绍，请参阅[实时翻译](/docs/live-api/live-translate)指南。

## gemini-3.5-live-translate-preview


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.5-live-translate-preview` |
| 支持的数据类型 | **输入** 音频（语音） **输出** 音频（翻译后的语音）和文本（转录） |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 不支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**实时翻译**](/docs/live-api/live-translate) 支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 不支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 预览版：`gemini-3.5-live-translate-preview` |
| 最新更新 | 2026 年 6 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-5-audio/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.5-live-translate-preview#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $3.50 或 $0.0053/分钟*（音频） |
| 输出价格（含思考 token） | 免费 | $21.00 或 $0.0315/分钟*（音频） |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 计费基于输入与输出音频 token 的总消耗量，按每秒音频 25 tokens 的速率计算，折合每分钟约 $0.0368 的实际价格。
