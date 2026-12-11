---
title: Gemini 4 Live
description: 统一的实时音频模型，默认提供低延迟语音对话，并可在同一端点上启用更深入的思考模式。
updated: 2026-12-11
---

Gemini 4 Live（`gemini-4-live`）是 [Gemini Live API](/docs/live-api) 上的统一实时音频模型。它默认运行快速语音对话，并且当你设置 `thinking_level` 时，会在同一端点上增加更深入的推理。

*   **快速默认模式**（省略 `thinking_level` 或设置为 `MINIMAL`）：与 Gemini 3.8 Live 相比，首音频延迟（Time to First Audio）降低 3 倍以上。同时支持异步（`NON_BLOCKING`）和同步（`BLOCKING`）函数调用，以及函数响应调度。
*   **更深入的思考模式**（`thinking_level` 设为 `LOW`、`MEDIUM` 或 `HIGH`）：在播放更新语音的同时为多步骤任务运行后台推理。需要 `NON_BLOCKING` 函数声明和 `server_content.interaction_status` 跟踪。不支持 `BLOCKING` 调用或函数响应调度。

Gemini 4 Live 还新增了扩展语音库（超过 2,000 种预设语音）、面向 [Tier 3 项目](/docs/rate-limits#usage-tiers)的自定义[语音复刻](/docs/voice-replication)、主动视频（Proactive Video）、会话中途的指令与工具更新（`send_context_update`），以及升级的电话语音活动检测（VAD）。不支持设计语音（Designed voices）。

[在 Google AI Studio 中试用](https://aistudio.google.com/live?model=gemini-4-live)

## 文档

阅读 [Live API](/docs/live-api)、[Live API 能力](/docs/live-api/capabilities)和 [Live API 中的思考](/docs/live-api/thinking)指南，了解流式设置、语音选择、主动视频和工具使用。

## gemini-4-live


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-4-live` |
| 支持的数据类型 | **输入** 文本、图像、音频、视频 **输出** 文本和音频 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/live-api/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 消费选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**Priority 推理**](/docs/priority-inference) 不支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-4-live` |
| 最新更新 | 2026 年 12 月 |
| 价格 | 见下方[价格](/docs/models/gemini-4-live#pricing)和[速率限制](/docs/rate-limits#gemini-4-live)。 |


## 价格


| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.75（文本）$3.00 或每分钟 $0.005（音频）$1.00 或每分钟 $0.002（图像/视频） |
| 输出价格（含思考 token） | 免费 | $4.50（文本）$12.00 或每分钟 $0.018（音频） |
| 使用 Google 搜索接地* | 支持 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |


* 客户提交给 Gemini 的请求可能会产生一个或多个 Google 搜索查询。你将按实际执行的每次单独搜索查询付费。

## 从 Gemini 3.8 Live 迁移

Gemini 4 Live 以单一的 `gemini-4-live` 端点取代 [Gemini 3.8 Live](/docs/models/gemini-3.8-live)和 [Gemini 3.8 Live 扩展思考](/docs/models/gemini-3.8-live-extended-thinking)。token 价格保持不变，付费层级的 TPM 限制有所提高。

*   **从 `gemini-3.8-live` 迁移：** 将你的模型字符串改为 `gemini-4-live`。省略 `thinking_level` 或设置为 `MINIMAL`，以保持相同的 `turnComplete` 生命周期和函数调用行为。
*   **从 `gemini-3.8-live-extended-thinking` 迁移：** 将你的模型字符串改为 `gemini-4-live`，并保持 `thinking_level` 设为 `LOW`、`MEDIUM` 或 `HIGH`。在函数声明上保留 `behavior: "NON_BLOCKING"`，并继续检查 `server_content.interaction_status`。请注意，不支持 `thinking_budget` 和 `XHIGH`。
*   **可新增采用的能力：**
    *   **扩展语音库与自定义语音复刻：** 在 Google AI Studio 中浏览超过 2,000 种预设语音，或查询 `GET /v1beta/voices?type=prebuilt`，或使用[语音复刻](/docs/voice-replication)（Tier 3 项目）。在 `speech_config.voice_config.prebuilt_voice_config` 中传入预设语音名称，或在 `speech_config.voice_config.voice` 中传入预设名称、复刻的 `voice_...` ID 或无状态的 `voicekey_...`。不支持设计语音（Designed voices）。
    *   **主动视频（Proactive Video）：** 在 `proactivity` 配置中设置 `proactive_video=True`，使模型在摄像头或屏幕画面发生变化时主动发声。请参阅[主动视频](/docs/live-api/capabilities#proactive-video)。
    *   **会话中途的指令与工具更新：** 调用 `send_context_update`（`BidiGenerateContentContextUpdate`）即可在不重新连接的情况下更新 `system_instruction` 或替换 `tools`。请参阅[会话中途更新](/docs/live-api/session-management#context-updates)。


有关 Live API 各模型的完整比较，请参阅[模型比较](/docs/live-api/capabilities#model-comparison)。
