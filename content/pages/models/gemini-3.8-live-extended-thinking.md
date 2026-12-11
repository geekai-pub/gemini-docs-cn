---
title: Gemini 3.8 Live Extended Thinking
description: Gemini 3.8 Live Extended Thinking（`gemini-3.8-live-extended-thinking`）模型规格：数据类型、token 上限、能力支持、价格与升级说明。
updated: 2026-12-11
---

:::note
[Gemini 4 Live](/docs/models/gemini-4-live)（`gemini-4-live`）现已可用，在单一端点上统一了快速默认模式与可配置的思考级别（`LOW`、`MEDIUM`、`HIGH`）。参见[迁移指南](/docs/models/gemini-4-live#migrating)。
:::


​Gemini 3.8 Live Extended Thinking（`gemini-3.8-live-extended-thinking`）是我们的高推理音频到音频 Live API 模型，用于在实时语音交互中解决复杂的多步问题。它可处理可配置的后台推理（`low`、`medium`、`high`）、思考摘要和异步工具调用，同时以流式方式输出连续的音频响应。

如需无后台推理延迟的低延迟对话式语音体验，请参见 [Gemini 3.8 Live](/docs/models/gemini-3.8-live)。

[在 Google AI Studio 中试用](https://aistudio.google.com/live?model=gemini-3.8-live-extended-thinking)

## 文档

有关推理配置与异步工具集成的完整介绍，请参阅 [Live API](/docs/live-api) 和 [Live API 中的思考](/docs/live-api/thinking)指南。

## gemini-3.8-live-extended-thinking


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.8-live-extended-thinking` |
| 支持的数据类型 | **输入** 文本、图像、音频 **输出** 文本和音频 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-3.8-live-extended-thinking` |
| 最新更新 | 2026 年 9 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-8-audio/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.8-live-extended-thinking#pricing)。 |


## 价格


| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.75（文本） $3.00 或 $0.005/分钟（音频） $1.00 或 $0.002/分钟（图像 / 视频） |
| 输出价格（含思考 token） | 免费 | $4.50（文本） $12.00 或 $0.018/分钟（音频） |
| Google 搜索接地* | 支持 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


* 客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

## 升级到 Gemini 3.8 Live Extended Thinking

Gemini 3.8 Live Extended Thinking 在实时音频会话中引入了后台推理。集成该模型时，请更新你的客户端状态管理，以处理异步推理信号：

*   **异步推理协议**：与使用异步推理的模型交互时，`turnComplete: true` 不再表示模型完全空闲。服务器可能会继续处理后台推理或工具调用。请让客户端在收到 `turnComplete: true` 之后继续监听后续的服务器消息（例如工具调用或音频帧）。
*   **监控 `interaction_status`**：在关闭会话之前，检查传入的 [`BidiGenerateContentServerContent`](/api-reference/live#BidiGenerateContentServerContent) 消息上的 `server_content.interaction_status`，以确定当前服务器状态：
    *   `IN_PROGRESS`：服务器正在积极处理用户输入、运行后台推理，或等待异步工具调用的响应。可能还会有更多模型输出或工具调用。
    *   `IDLE`：服务器已完成所有处理、推理和工具调用。会话处于空闲状态，等待用户输入。

*   **函数调用**：函数调用仅支持异步方式（`behavior: NON_BLOCKING`）。同步阻塞模式会返回错误，并且不支持函数调度选项（`SILENT`、`WHEN_IDLE` 和 `INTERRUPTED`）。参见[异步函数调用](/docs/live-api/tools#async-function-calling)。
*   **思考配置**：在会话设置中使用 `thinking_config` 配置后台推理，`thinking_level` 取值为 `low`、`medium` 或 `high`。注意不支持 `MINIMAL`。参见 [Live API 中的思考](/docs/live-api/thinking)。
*   **客户端内容更新**：`send_client_content` 在整个会话生命周期内均受支持（包括初始历史记录写入和轮次中途的上下文更新），并可指定明确的角色（`user` 或 `model`）。设置 `turn_complete=true` 会立即中断正在进行的生成。参见[增量内容更新](/docs/live-api/capabilities#incremental-updates)。
*   **主动式音频**：已永久启用。设置 `proactive_audio: false` 会返回错误。
*   **情感对话**：已从 API 中移除。请从你的设置中移除所有 `enable_affective_dialog` 配置。
*   **语音语言与地区口音**：设置 `speech_config.language_code`（例如 `en-GB` 或 `en-AU`）以保留非美式英语口音。若不设置，语音条件将默认使用美式英语。省略音色时，将使用默认音色（Zephyr）并采用你选择的区域设置。参见[更改音色与语言](/docs/live-api/capabilities#change-voice-and-language)。

如需了解所有 Live API 模型的功能对比，请参阅能力指南中的[模型对比](/docs/live-api/capabilities#model-comparison)表。
