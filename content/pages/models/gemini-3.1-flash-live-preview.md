---
title: Gemini 3.1 Flash live preview
description: Gemini 3.1 Flash live preview（`gemini-3.1-flash-live-preview`）模型规格：数据类型、token 上限、能力支持、价格与迁移说明。
updated: 2026-12-11
---

Gemini 3.1 Flash Live Preview 是我们用于实时对话和语音优先 AI 应用的旧版预览音频到音频模型。


:::note
 对于新应用和生产工作负载，我们建议迁移到 [Gemini 3.8 Live](/docs/models/gemini-3.8-live)（`gemini-3.8-live`）或 [Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking)（`gemini-3.8-live-extended-thinking`）。
:::


[在 Google AI Studio 中试用](https://aistudio.google.com/live?model=gemini-3.1-flash-live-preview)

## 文档

有关功能与能力的完整介绍，请参阅 [Live API](/docs/live-api) 指南。

## gemini-3.1-flash-live-preview


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.1-flash-live-preview` |
| 支持的数据类型 | **输入** 文本、图像、音频 **输出** 文本和音频 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* 预览版：`gemini-3.1-flash-live-preview` |
| 最新更新 | 2026 年 3 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-1-flash-audio/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.1-flash-live-preview#pricing)。 |


## 价格


| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.75（文本） $3.00 或 $0.005/分钟（音频） $1.00 或 $0.002/分钟（图像 / 视频） |
| 输出价格（含思考 token） | 免费 | $4.50（文本） $12.00 或 $0.018/分钟（音频） |
| Google 搜索接地* | 支持 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


* 客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

## 从 Gemini 2.5 Flash Live 迁移

Gemini 3.1 Flash Live Preview 针对低延迟、实时对话进行了优化。从 `gemini-2.5-flash-native-audio-preview-12-2025` 迁移时，请注意以下几点：

- **模型字符串**：将模型字符串从 `gemini-2.5-flash-native-audio-preview-12-2025` 更新为 `gemini-3.1-flash-live-preview`。

- **思考配置**：Gemini 3.1 使用 `thinkingLevel`（可取 `minimal`、`low`、`medium` 和 `high` 等设置）而不是 `thinkingBudget`。默认值为 `minimal`，以优化最低延迟。参见[思考级别与预算](/docs/thinking?generate-content=true#levels-budgets)。

- **服务器事件**：单个 [`BidiGenerateContentServerContent`](/api-reference/live#BidiGenerateContentServerContent) 事件现在可以同时包含多个内容部分（例如音频块和转录文本）。请更新你的代码以处理每个事件中的所有部分，以免遗漏内容。

-   **客户端内容**：`send_client_content` 现在支持在会话中途追加文本或结构化的上下文轮次，也支持写入初始历史记录（在 [`history_config`](/api-reference/live#BidiGenerateContentSetup) 中设置 [`initial_history_in_client_content`](/api-reference/live#HistoryConfig)）。你还可以使用 [`send_realtime_input`](/api-reference/live#BidiGenerateContentRealtimeInput) 以流式发送实时文本、音频或视频块。参见[增量内容更新](/docs/live-api/capabilities#incremental-updates)。

-   **轮次覆盖范围**：默认为 [`TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`](/api-reference/live#RealtimeInputConfig)，而不是 `TURN_INCLUDES_ONLY_ACTIVITY`。模型的轮次现在包含检测到的音频活动以及所有视频帧。如果你的应用目前持续发送视频帧流，你可能需要更新应用，仅在存在音频活动时发送视频帧，以避免产生额外费用。

- **异步函数调用**：尚不支持。函数调用仅为同步方式。在你发送工具响应之前，模型不会开始回复。参见[异步函数调用](/docs/live-api/tools#async-function-calling)。

- **主动式音频与情感对话**：Gemini 3.1 Flash Live 尚不支持这些功能。请从代码中移除这些功能的任何配置。参见[主动式音频](/docs/live-api/capabilities#proactive-audio)和[情感对话](/docs/live-api/capabilities#affective-dialog)。


有关详细的功能对比，请参阅能力指南中的[模型对比](/docs/live-api/capabilities#model-comparison)表。
