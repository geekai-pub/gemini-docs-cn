---
title: Gemini 4 Live Translate
description: 基于 Gemini Live API 的实时语音到语音翻译模型，支持 70 多种语言并默认使用即时语音复刻。
updated: 2026-12-11
---

Gemini 4 Live Translate（`gemini-4-live-translate`）是 [Gemini Live API](/docs/live-api) 上的实时语音到语音翻译模型。它可跨 70 多种语言（4,900 多个语言对）翻译口语对话，并且与 Gemini 3.5 Live Translate 相比将初始等待时间缩短约一半，起步时间不到两秒。

默认情况下，模型使用即时语音复刻来模仿每位说话者的语调、节奏和音高。你也可以在 `speechConfig` 中从扩展语音库（超过 2,000 种预设语音）中选择预设语音，以便在长会话中保持固定的输出语音。不支持通过 Voices API（`POST /v1beta/voices`）创建的语音。改进的说话者回声处理还能帮助模型在扬声器和可穿戴设备上忽略自身翻译出的音频。


:::important
**Live API（WebSocket）与纯音频输入：** `gemini-4-live-translate` 仅可通过 [Live API](/docs/live-api) 使用（通过 WebSocket 的 `BidiGenerateContent` / `BidiGenerateContentConstrained`），并且**只接受音频输入**。**不支持**一元 `generateContent`、`streamGenerateContent` 以及 Interactions API，它们会返回 `400`。
:::


[在 Google AI Studio 中试用](https://aistudio.google.com/live?model=gemini-4-live-translate)

## 文档

阅读[实时翻译](/docs/live-api/live-translate)指南，了解设置、语音选择和配置细节。

## gemini-4-live-translate


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-4-live-translate` |
| 支持的数据类型 | **输入** 音频（语音） **输出** 音频（翻译后的语音）和文本（转写） |
| Token 与会话限制[[*]](/docs/tokens) | **输入 token 上限** 16,384 **输出 token 上限** 32,768 **最长会话时长** 60 分钟（断开前约 50 秒发送 [`GoAway`](/docs/live-api/session-management#goaway-message)）**客户端不活动超时** 120 秒（以 WebSocket `1008` / HTTP `409 ABORTED` 关闭，不发送 `GoAway`；请参阅[会话生命周期](/docs/live-api/live-translate#session-lifecycle)） |
| 能力 | [**音频生成**](/docs/speech-generation) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**`generateContent`**](/api-reference/generate-content) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 不支持 [**图像生成**](/docs/image-generation) 不支持 [**Interactions API**](/docs/interactions-overview) 不支持 [**Live API**](/docs/live-api) 支持 [**实时翻译**](/docs/live-api/live-translate) 支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 不支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 消费选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**Priority 推理**](/docs/priority-inference) 不支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-4-live-translate` |
| 最新更新 | 2026 年 12 月 |
| 价格 | 见下方[价格](/docs/models/gemini-4-live-translate#pricing)和[速率限制](/docs/rate-limits#gemini-4-live-translate)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $3.50 或每分钟 $0.0053*（音频） |
| 输出价格 | 免费 | $21.00 或每分钟 $0.0315*（音频） |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 计费基于输入与输出音频 token 的总消耗量，按每秒音频 25 个 token 的速率计算，相当于每分钟约 $0.0368 的实际价格。

## 从 Gemini 3.5 Live Translate 迁移

Gemini 4 Live Translate 是可直接替换 [`gemini-3.5-live-translate-preview`](/docs/models/gemini-3.5-live-translate-preview) 的升级版本。token 价格保持不变，Tier 2 和 Tier 3 的 TPM 限制有所提高。

*   **模型字符串：** 将 `gemini-3.5-live-translate-preview` 替换为 `gemini-4-live-translate`。无需其他代码更改。
*   **可选的扩展语音库：** 保留即时语音复刻（默认），或使用扩展语音库中的预设语音名称（`GET /v1beta/voices?type=prebuilt`）设置 `speechConfig`，以获得固定的输出语音。不支持通过 Voices API 创建的语音。请参阅[为翻译音频选择语音](/docs/live-api/live-translate#choosing-a-voice)。
