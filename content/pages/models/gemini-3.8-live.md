---
title: Gemini 3.8 Live
description: Gemini 3.8 Live（`gemini-3.8-live`）模型规格：数据类型、token 上限、能力支持、价格与迁移说明。
updated: 2026-12-11
---

:::note
[Gemini 4 Live](/docs/models/gemini-4-live)（`gemini-4-live`）现已可用，首个音频响应时间快 3 倍以上，可配置思考级别，提供 2,000 多种富有表现力的音色，并支持主动式视频。参见[迁移指南](/docs/models/gemini-4-live#migrating)。
:::


​Gemini 3.8 Live（`gemini-3.8-live`）是低延迟音频到音频语音智能体体验，以及不会因推理产生延迟的实时对话的默认选择。它支持交错推理、异步与同步函数调用、全会话客户端内容更新，以及内置的主动式音频。

对于需要多步推理和可配置思考预算的复杂智能体任务，请参见 [Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking)。

[在 Google AI Studio 中试用](https://aistudio.google.com/live?model=gemini-3.8-live)


:::note
使用你的编码智能体迁移到 Gemini 3.8 Live：

```prompt
Migrate this project's Live API code to gemini-3.8-live using https://aistudio.google.com/docs/models/gemini-3.8-live and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-live-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


## 文档

有关功能、流式配置与工具集成的完整介绍，请参阅 [Live API](/docs/live-api) 指南。

## gemini-3.8-live


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.8-live` |
| 支持的数据类型 | **输入** 文本、图像、音频 **输出** 文本和音频 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-3.8-live` |
| 最新更新 | 2026 年 9 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-8-audio/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.8-live#pricing)。 |


## 价格


| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.75（文本） $3.00 或 $0.005/分钟（音频） $1.00 或 $0.002/分钟（图像 / 视频） |
| 输出价格（含思考 token） | 免费 | $4.50（文本） $12.00 或 $0.018/分钟（音频） |
| Google 搜索接地* | 支持 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


* 客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

## 从 Gemini 3.1 Flash Live 迁移

Gemini 3.8 Live 提供超低延迟的音频到音频交互，并扩展了对异步工作流的支持。从 `gemini-3.1-flash-live-preview` 迁移时，请查看以下更新：

*   **模型字符串**：将模型字符串从 `gemini-3.1-flash-live-preview` 更新为 `gemini-3.8-live`。
*   **思考配置**：`gemini-3.8-live` 不支持 `thinking_level`，因为已内置交错推理。请在会话设置中省略 `thinking_level` 和 `thinking_config`。如果你的应用需要可配置的后台推理（`low`、`medium` 或 `high`），请使用 [`gemini-3.8-live-extended-thinking`](/docs/models/gemini-3.8-live-extended-thinking)。参见 [Live API 中的思考](/docs/live-api/thinking)。
*   **异步函数调用**：异步执行（`behavior: NON_BLOCKING`）是默认的函数调用模式。为保持向后兼容，你仍可在工具声明中设置 `behavior: BLOCKING` 来使用同步阻塞模式。函数调度选项（`SILENT`、`WHEN_IDLE` 和 `INTERRUPTED`）同样受支持。参见[异步函数调用](/docs/live-api/tools#async-function-calling)。
*   **客户端内容更新**：`send_client_content` 在整个会话生命周期内均受支持（包括初始历史记录写入和轮次中途的上下文更新），并可指定明确的角色（`user` 或 `model`）。无条件设置 `turn_complete=true` 会中断正在进行的模型生成。如果你发送内容时未设置 `turn_complete`，服务器会等待后续消息后再回复。参见[增量内容更新](/docs/live-api/capabilities#incremental-updates)。
*   **主动式音频**：主动式音频已永久启用。设置 `proactive_audio: false` 会返回错误，因此如果你迁移的代码中禁用了它，请省略 `proactive_audio`。
*   **情感对话**：情感对话已从 API 中移除。请从你的设置中移除所有 `enable_affective_dialog` 配置。
*   **轮次覆盖范围**：默认为 [`TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`](/api-reference/live#RealtimeInputConfig)。视频帧默认会发送给模型，因此请仅在需要时发送视频帧，以管理上下文与成本。
*   **语音语言与地区口音**：设置 `speech_config.language_code`（例如 `en-GB` 或 `en-AU`）以保留非美式英语口音。若不设置，语音条件将默认使用美式英语。省略音色时，将使用默认音色（Zephyr）并采用你选择的区域设置。参见[更改音色与语言](/docs/live-api/capabilities#change-voice-and-language)。
*   **响应模态**：音频是唯一受支持的响应模态（`response_modalities=["AUDIO"]`）。如果你的应用需要文本转录，请启用 `output_audio_transcription`。参见[音频转录](/docs/live-api/capabilities#audio-transcription)。

如需了解所有 Live API 模型的功能对比，请参阅能力指南中的[模型对比](/docs/live-api/capabilities#model-comparison)表。
