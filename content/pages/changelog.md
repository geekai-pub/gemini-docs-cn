---
title: 发布说明
description: 记录 Gemini API 的版本发布、模型上线与弃用、定价和速率限制等更新。
updated: 2026-12-11
---

本页面记录 Gemini API 的更新。

## 2026 年 12 月 10 日  

*   **Gemini Transcribe 1（`gemini-transcribe-1`）**：在 [Interactions API](/docs/transcribe) 和 [`generateContent`](/docs/transcribe?generate-content=true) API 上发布了 [Gemini Transcribe 1](/docs/models/gemini-transcribe-1)，作为 `gemini-3.5-transcribe` 的直接升级替代。支持最长 8 小时的音频和单词级时间戳、8 位说话人分离（最长 15 分钟）、1,000 词条的自定义词汇、多达 93 种语言，以及带语音编辑（`source_text`）的智能转写。付费层级定价比 `gemini-3.5-transcribe` 低 37%（每 100 万 token 音频输入 $1.25 / 文本输出 $7.50，约 $0.0032/分钟）。请参阅[音频转写指南](/docs/transcribe)、[定价](/docs/pricing#gemini-transcribe-1)和[速率限制](/docs/rate-limits#gemini-transcribe-1)。

*   **Gemini Transcribe Live 1（`gemini-transcribe-live-1`）**：在 [Gemini Live API](/docs/live-api/live-transcribe) 上发布了 [Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1)，作为 `gemini-3.5-transcribe-live` 的直接升级替代。提供更低的轮次切换延迟，改进了 8 kHz（`audio/pcm;rate=8000`）和 16 kHz（`audio/pcm;rate=16000`）电话语音及噪声环境下的准确率，支持 1,000 词条的自定义词汇、88 种语言，以及在最长 10 分钟的会话中进行带多轮语音编辑的智能转写。请参阅 [Live 转写指南](/docs/live-api/live-transcribe)、[定价](/docs/pricing#gemini-transcribe-live-1)和[速率限制](/docs/rate-limits#gemini-transcribe-live-1)。

*   **Gemini Omni 1.1 Flash 弃用**：`gemini-omni-1.1-flash` 已[弃用](/docs/deprecations#gemini-omni-flash-deprecated-models)，并且不再可在 Google AI Studio 中选择。自 2026 年 12 月 10 日起，对 `gemini-omni-1.1-flash` 的 API 请求将按 [Gemini Omni 1.2 Flash 费率](/docs/pricing#gemini-omni-1.2-flash)路由到 [`gemini-omni-1.2-flash`](/docs/models/gemini-omni-flash)。请将模型字符串更新为 `gemini-omni-1.2-flash`，并查阅 [Gemini Omni Flash 指南](/docs/omni)。


## 2026 年 12 月 8 日  

*   **Google AI Studio 中的托管智能体控制台**：推出了[托管智能体控制台](https://aistudio.google.com/agent-dashboard)（**Observe > Agents**），可按 Google Cloud 项目观察、配置、触发和调试通过 API 部署的 Gemini 托管智能体。您可以检查多轮 **Interactions**（包括工具调用和 token 用量），内联编辑 **Configuration**，管理 Cron 和 Webhook **Triggers**（并按需运行定时触发器），在 **Files & environment** 中浏览 `/workspace` 文件，并在 **Network & credentials** 中验证出站允许列表和绑定的凭据。请参阅 [Google AI Studio 中的智能体指南](/docs/aistudio-agents#managed-agents-dashboard)。

*   **Gemini Nano Banana 3（`gemini-nano-banana-3`）正式可用（GA）**：在[付费层级](/docs/billing)（无免费层级）发布了 [Gemini Nano Banana 3](/docs/models/gemini-nano-banana-3)（`gemini-nano-banana-3`），可通过 [Interactions API](/docs/interactions-overview) 和 `generateContent` 进行图像生成与编辑。主要新增功能包括：

    *   **[原生 Alpha 透明度](/docs/image-generation#native-alpha-transparency)**：生成和编辑透明的 RGBA PNG。
    *   **[图层分解](/docs/image-generation#layer-decomposition)**：在一次调用中将图像拆分为 3 到 6 个全画布栅格 PNG 图层。
    *   **[对象分割](/docs/image-generation#object-segmentation)**：将单个或多个对象提取到透明 PNG 上，并可选择添加可视标记。
    *   **[可提示的密集视觉感知](/docs/image-generation#promptable-dense-visual-perception)**：为密集实例分割、度量深度和 3D 表面法线生成像素对齐的映射图。
    *   **[直接上采样](/docs/image-generation#direct-upsampling)**：在保持构图的同时将现有图像放大到 `2K`、`4K` 或 `8K`。
    *   **[分层 SVG 生成](/docs/image-generation#svg-layering)**：生成自包含、可编辑的 `image/svg+xml` 文件（包含 `<text>` 和 `<g>` 分组），并附带一张扁平化的 PNG 预览图。
    *   **[基于硬掩码的编辑](/docs/image-generation#hard-mask-editing)**：将编辑限制在二值 PNG 掩码的白色区域内，同时保持未掩码的像素不变。
    *   **高达 `8K` 的输出和可配置的思考**：生成 `1K`（默认）、`2K`、`4K` 或 `8K` 图像，支持 Google Web 和 Image Search 接地以及[思考级别](/docs/thinking#understanding-thinking-levels)（`minimal`、默认 `medium` 和 `high`）。

    请参阅[图像生成指南](/docs/image-generation)、[定价](/docs/pricing#gemini-nano-banana-3)和[速率限制](/docs/rate-limits#gemini-nano-banana-3)。[`gemini-nano-banana-2.1`](/docs/models/gemini-nano-banana-2.1) 仍然可用，且未公布关停日期。

*   **Lyria RealTime 弃用**：[`lyria-realtime-exp`](/docs/models/lyria-realtime-exp) 已[弃用](/docs/deprecations#lyria-preview-models)，将于 2026 年 12 月 15 日关停。自该日期起，Lyria RealTime 将不再在 Gemini API 或 Google AI Studio 中提供。API 请求不会自动重新路由。Live Music 会话将因 WebSocket 关闭错误而失败，对 `lyria-realtime-exp` 的 REST 调用将返回 HTTP `4xx` 错误。

    `lyria-realtime-exp` 是 [Live Music API](/api-reference/live-music)（`BidiGenerateMusic` 端点）上唯一的模型。实时流式音乐生成功能和 Google GenAI SDK 的 `live.music.connect` 方法也将在同一天停用。请在 2026 年 12 月 15 日之前移除或停用 Live Music API 和 `live.music.connect` 调用。

    没有可直接替换的实时流式方案。如需非实时音乐生成，请使用 [`lyria-3.5`](/docs/models/lyria-3.5) 或 [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) 模型。请参阅[使用 Lyria 3.5 生成音乐](/docs/music-generation)。


## 2026 年 12 月 4 日  

*   **Gemini 4 模型的持久化隐式缓存（SSD）**：Gemini 4 模型现在可以将被逐出的隐式缓存前缀存储在加密的持久化存储（SSD）中，最长保留 12 小时，以提高缓存命中率，且不收取额外存储费用。已获批零数据保留（ZDR）例外情况的项目仍使用内存缓存。详情请参阅[隐式缓存](/docs/caching#implicit-caching)和[零数据保留](/docs/zdr#customer-data-retention-and-achieving-zero-data-retention)。

## 2026 年 12 月 3 日  

*   **对话中系统指令（公开预览版）**：Interactions API 现在支持 `system_input` 步骤（`v1beta`）。可以在对话中途发送新的系统指令或更新函数工具（`added_tools` 和 `removed_tools`），而不会使提示词缓存失效。

    对话中系统指令可在 Interactions API 中与 Gemini 4 模型（`gemini-4-carbon`、`gemini-4-neon` 和 `gemini-4-hydrogen`）配合使用。请参阅[对话中系统指令](/docs/mid-conversation-instructions)指南。


## 2026 年 12 月 2 日  

*   **Gemini 4 Live（`gemini-4-live`）**：在 [Gemini Live API](/docs/live-api) 上发布了 [Gemini 4 Live](/docs/models/gemini-4-live)（`gemini-4-live`）。它将快速的默认对话能力和更深入的背景推理统一在一个端点上。省略 `thinking_level`（或设置为 `MINIMAL`），首音频时间可比 Gemini 3.8 Live 快 3 倍以上。将 `thinking_level` 设置为 `LOW`、`MEDIUM` 或 `HIGH`，可进行多步推理和异步工具调用。

    新能力包括扩展语音库（超过 2,000 种预设语音）、面向 Tier 3 项目的自定义[语音复制](/docs/voice-replication)（不支持设计语音）、[主动视频](/docs/live-api/capabilities#proactive-video)、通过 [`send_context_update`](/docs/live-api/session-management#context-updates) 进行会话中途的指令和工具更新，以及升级的电话语音 VAD。Token [定价](/docs/pricing#gemini-4-live)与 Gemini 3.8 Live 一致，付费层级的[速率限制](/docs/rate-limits#gemini-4-live)更高。请参阅 [Live API 能力](/docs/live-api/capabilities)和 [Live API 中的思考](/docs/live-api/thinking)。

*   **Gemini 4 Live Translate（`gemini-4-live-translate`）**：在 [Gemini Live API](/docs/live-api) 上发布了 [Gemini 4 Live Translate](/docs/models/gemini-4-live-translate)（`gemini-4-live-translate`），用于超过 70 种语言（4,900 多个语言对）的实时语音到语音翻译。与 Gemini 3.5 Live Translate 相比，初始等待时间大约缩短了一半，起始时间低于两秒。

    此版本提高了复杂语言对的准确率和日常用语表达，改进了说话人回声处理，并新增了对扩展语音库（超过 2,000 种预设语音）的可选支持（通过 `speechConfig`），同时仍默认使用即时语音复制（说话人语音匹配）。不支持通过 Voices API 创建的语音。Token [定价](/docs/pricing#gemini-4-live-translate)与 Gemini 3.5 Live Translate 一致，Tier 2 和 Tier 3 的[速率限制](/docs/rate-limits#gemini-4-live-translate)更高。请参阅 [Live 翻译指南](/docs/live-api/live-translate)。


## 2026 年 12 月 1 日  

*   **Gemini 4 Argon 弃用**：[`gemini-4-argon`](/docs/models/gemini-4-argon) 已[弃用](/docs/deprecations#gemini-4-models)。自 2026 年 12 月 15 日起，Gemini 4 Argon 将不再可在 Google AI Studio 中选择。所有对 `gemini-4-argon` 的 API 请求将自动按 [Gemini 4 Carbon 费率](/docs/pricing#gemini-4-carbon)路由到 [`gemini-4-carbon`](/docs/models/gemini-4-carbon)。两个模型共享相同的 API 架构和速率限制，因此现有集成可继续工作。标准、批处理、Flex 和 Priority 费率也一致（标准层级每 100 万输入 token $4.00，每 100 万输出 token $20.00）。`gemini-4-carbon` 在复杂任务上可能消耗更多思考 token，从而可能增加每次请求的输出 token 开销和延迟。请在 2026 年 12 月 15 日之前检查您的 `thinking_level`、`max_output_tokens` 和客户端超时设置。请参阅 [Gemini 4 Carbon 迁移指南](/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon)。如需更快的响应和更低的每轮 token 开销，请参阅 [Gemini 4 Neon 迁移指南](/docs/whats-new-gemini-4-neon#migrate-from-gemini-4)（`gemini-4-neon`）。
*   **Gemini 2.5 Pro 弃用与自动路由**：[`gemini-2.5-pro`](/docs/models/gemini-2.5-pro) 已[弃用](/docs/deprecations#gemini-2.5-pro-models)。自 2026 年 12 月 1 日起，对 `gemini-2.5-pro` 的 API 请求将自动按 [Gemini 3.8 Flash 费率](/docs/pricing#gemini-3.8-flash)路由到 [`gemini-3.8-flash`](/docs/models/gemini-3.8-flash)。请将模型字符串更新为 `gemini-3.8-flash`，并查阅 [Gemini 3.8 Flash 迁移指南](/docs/whats-new-gemini-3.8#migrate-to-gemini-3-8-flash)了解 API 重大变更。
*   **Gemini 2.5 Flash 弃用与自动路由**：[`gemini-2.5-flash`](/docs/models/gemini-2.5-flash) 已[弃用](/docs/deprecations#gemini-2.5-flash-models)。自 2026 年 12 月 1 日起，对 `gemini-2.5-flash` 的 API 请求将自动按 [Gemini 3.5 Flash-Lite 费率](/docs/pricing#gemini-3.5-flash-lite)路由到 [`gemini-3.5-flash-lite`](/docs/models/gemini-3.5-flash-lite)。请将模型字符串更新为 `gemini-3.5-flash-lite`，并查阅 [Gemini 3.5 Flash-Lite 迁移指南](/docs/whats-new-gemini-3.6#migrate-to-gemini-3-5-flash-lite)了解 API 重大变更。[`gemini-2.5-flash-lite`](/docs/models/gemini-2.5-flash-lite) 未被弃用，仍可通过 API 使用。
*   **Gemini 4 Carbon 与 Gemini 4 Argon 标准定价**：[Gemini 4 Carbon](/docs/models/gemini-4-carbon)（`gemini-4-carbon`）和 [Gemini 4 Argon](/docs/models/gemini-4-argon)（`gemini-4-argon`）的推介定价期已于 2026 年 11 月 30 日结束。现在的标准付费层级费率为每 100 万输入 token $4.00、每 100 万输出 token $20.00（含思考 token）、每 100 万缓存输入 token $0.20，并有相应的批处理、Flex 和 Priority 费率。请参阅 [Gemini 4 Carbon 定价](/docs/pricing#gemini-4-carbon)和 [Gemini 4 Argon 定价](/docs/pricing#gemini-4-argon)。

## 2026 年 11 月 19 日  

*   **Genie 4（`genie-4`）正式可用（GA）**：在 [Interactions API](/docs/genie)（`v1beta`）上发布了 [Genie 4](/docs/models/genie-4)（`genie-4`），用于实时交互式世界生成，可通过 WebRTC 和 WebSockets 流式输出可操控的 24 fps 16:9 视频并同步 48 kHz 立体声音频。可从文本、16:9 参考图像或两者共同生成初始世界，并使用 WASD/方向键和会话中途的文本事件进行实时操控。付费层级可用，[定价](/docs/pricing#genie-4)为每 100 万输入 token $1.50、每 100 万文本输出 token $9.00、每 100 万视频输出 token $17.50（约 $0.10/秒，含立体声音频）；请参阅[使用 Genie 4 进行交互式世界生成](/docs/genie)、[Genie 4 提示词与控制指南](/docs/genie-prompting)和[速率限制](/docs/rate-limits#genie-4)。

*   **工具检索（预览版）**：Interactions API 现在可以搜索您的工具库并按需加载函数架构，因此庞大的工具集不再需要在每次请求中完整发送。用 `defer_loading: true` 标记工具并添加一个 `{"type": "tool_search"}` 工具，让 Gemini 为您检索架构；或设置 `execution: "client"` 来运行您自己的检索逻辑。远程 MCP 服务器也支持 `defer_loading`。

    工具检索可在 Interactions API 中与 Gemini 3.6 及更高版本的模型配合使用，包括所有 Gemini 4 模型。请参阅[工具检索](/docs/tool-retrieval)指南。


## 2026 年 11 月 18 日  

*   **Gemini 4 Neon（`gemini-4-neon`）正式可用（GA）**：发布了 [Gemini 4 Neon](/docs/models/gemini-4-neon)（`gemini-4-neon`），在复杂的软件工程、知识工作和科学工作流中提供前沿水平的智能与快速端到端任务完成能力。付费层级可用，[定价](/docs/pricing#gemini-4-neon)为每 100 万输入 token $3.00、每 100 万输出 token $15.00，`gemini-4-neon` 支持四个[思考级别](/docs/thinking#understanding-thinking-levels)（`low`、`medium`、默认 `high` 和 `xhigh`）、统一的 100 万 token 上下文窗口，以及最长 100 万 token 的长解码。请参阅 [Gemini 4 Neon 新特性](/docs/whats-new-gemini-4-neon)开始使用。

*   **多模态文件处理与切片**：您现在可以将 Microsoft Office 和 OpenDocument 文件（Word、PowerPoint 和 Excel）直接传给 Gemini API，并在用户提示词和[函数响应](/docs/function-calling#file-inspection-options)中对文档、电子表格、视频和音频进行切片。选择特定的页面范围、工作表标签、单元格范围、时间区间或内容层（例如页面图像、提取的文本、公式或视频转录），从而只处理和支付所需的内容。

    要开始使用，请参阅[文档理解](/docs/document-processing#customize-document-processing)、[视频理解](/docs/video-understanding#customize-video-processing)和[音频理解](/docs/audio#clipping-intervals)。


## 2026 年 11 月 17 日  

*   **Gemini 3.5 Transcribe 中的语音编辑**：[`gemini-3.5-transcribe`](/docs/models/gemini-3.5-transcribe) 和 `gemini-3.5-transcribe-live` 现在支持对听写语音或已有文本（`source_text`）进行语音驱动的编辑、改写和格式化。请参阅[音频转写](/docs/transcribe#voice-editing)和 [Live 转写](/docs/live-api/live-transcribe#voice-editing)指南。

## 2026 年 11 月 12 日  

*   **Gemini 4 Hydrogen（`gemini-4-hydrogen`）正式可用（GA）**：发布了 [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen)（`gemini-4-hydrogen`），将前沿智能带给所有人，并为日常编码和智能体工作流提供速度与效率。免费层级和付费层级均可用，付费层级[定价](/docs/pricing#gemini-4-hydrogen)为每 100 万输入 token $1.50、每 100 万输出 token $7.50；`gemini-4-hydrogen` 在 `low`、`medium` 和默认 `high` 之外引入了第四个[`xhigh`](/docs/thinking#understanding-thinking-levels) 思考级别，并成为 Gemini 托管智能体中 [Antigravity 智能体](/docs/antigravity-agent)的默认模型。请参阅 [Gemini 4 Hydrogen 新特性](/docs/whats-new-gemini-4-hydrogen)了解 API 变更和从 Gemini 3.8 Flash 迁移的指导。

## 2026 年 11 月 11 日  

*   **Gemini Decision 1 与 Decisions API**：发布了 [Gemini Decision 1](/docs/models/gemini-decision-1)（`gemini-decision-1`）和 [Decisions API](/docs/decisions-api)，可对文本、图像、音频、视频和 PDF 进行快速、校准的二分类、分类和评分标准决策，且输出 token 为零。查看[定价](/docs/pricing#gemini-decision)和[速率限制](/docs/rate-limits#gemini-decision)，或参阅 [Decisions API 指南](/docs/decisions-api)开始使用。

## 2026 年 11 月 10 日  

*   **Gemini 4 Carbon（`gemini-4-carbon`）正式可用（GA）**：发布了 [Gemini 4 Carbon](/docs/models/gemini-4-carbon)（`gemini-4-carbon`），这是我们能力最强的推理模型，专为持续的智能体编码、多模态知识工作、科学推理和网络安全防御而构建；在 2026 年 11 月 30 日之前按推介[定价](/docs/pricing#gemini-4-carbon)提供，即每 100 万输入 token $2.00、每 100 万输出 token $10.00。请参阅 [Gemini 4 Carbon 新特性](/docs/whats-new-gemini-4-carbon)开始使用。

## 2026 年 11 月 6 日  

*   **Gemini Embedding 2 Preview 弃用**：[`gemini-embedding-2-preview`](/docs/models/gemini-embedding-2-preview) 已[弃用](/docs/deprecations#embedding-deprecated-models)。自 2026 年 11 月 6 日起，对 `gemini-embedding-2-preview` 的 API 请求将按 [Gemini Embedding 2 费率](/docs/pricing#gemini-embedding-2)路由到 [`gemini-embedding-2`](/docs/models/gemini-embedding-2)。请将模型字符串更新为 `gemini-embedding-2`。`gemini-embedding-2` 使用相同的 API 架构、定价和嵌入空间，因此无需其他代码更改或向量重建索引。

## 2026 年 11 月 5 日  

*   **Gemini Omni 1.2 Flash 正式可用（GA）**：发布了 [Gemini Omni 1.2 Flash](/docs/models/gemini-omni-flash)（`gemini-omni-1.2-flash`），支持最长 15 秒的视频生成和对话式编辑（首尾帧插值为 3 到 10 秒，每轮视频扩展为 3 到 10 秒，总长度最长 30 秒），在最多 6 张参考图像之间提高了角色和主体一致性，视频输出[定价](/docs/pricing#gemini-omni-1.2-flash)降低 30%（每 100 万 token $12.00），付费层级[速率限制](/docs/rate-limits#gemini-omni-flash-rate-limits)翻倍。请参阅 [Gemini Omni Flash 指南](/docs/omni)开始使用。

*   **Gemini Omni 1.1 Flash 自动路由通知**：自 **2026 年 12 月 10 日**起，对 `gemini-omni-1.1-flash` 的 API 请求将按 [Gemini Omni 1.2 Flash 费率](/docs/pricing#gemini-omni-1.2-flash)路由到 `gemini-omni-1.2-flash`。

*   **扩展的 Office 和 OpenDocument 文件支持**：Gemini API 现在接受 PowerPoint 97-2003（PPT）、OpenDocument Presentation（ODP）和 OpenDocument Spreadsheet（ODS）文件作为输入，并为 Word 97-2003（DOC）文件新增了页面图像处理。DOC、PPT 和 ODP 文件会被渲染为页面图像。对于 ODS 文件，模型会接收第一个工作表的数据和公式。DOCX、DOTX、ODT、PPTX、XLSX 和 XLS 文件的处理方式保持不变。请参阅 [Office 和 OpenDocument 文件](/docs/document-processing#office-documents)了解每种格式的处理方式。

*   **函数响应中支持更多文件类型和文件 URI**：工具现在可以向模型返回 Office 和 OpenDocument 文件、音频和视频。

    *   **GenerateContent API**：函数响应部分现在除图像、PDF 和纯文本外，还接受音频、视频以及 Office 和 OpenDocument 文件。它们还接受 `fileData`，因此工具可以返回 Files API URI 而不是内联字节。`displayName` 现在可用于 `inlineData` 和 `fileData`，视频部分接受 `mediaProcessing`（`STATIC` 或 `AGENTIC`）。
    *   **Interactions API**：`function_result` 步骤现在除 `text` 和 `image` 外，还接受 `document`、`audio` 和 `video` 内容块，方式为内联 `data` 或 `uri`。视频块在 `v1beta` 和 `v1alpha` 中可用，并接受 `processing`。

    详情请参阅[多模态函数响应](/docs/function-calling#multimodal)。


## 2026 年 11 月 4 日  

*   **Gemini 3.8 TTS 的语音混音**：发布了[语音混音](/docs/voice-remixing)，可使用自然语言指令修改现有的预构建语音或[设计语音](/docs/voice-design)，创建新的、独立的已存储语音。使用 `POST /v1beta/voices` 配合 `gemini-3.8-flash-tts`（或在 [Google AI Studio](https://aistudio.google.com/generate-speech) 中交互式混音）生成 `voice_...` ID，然后使用 [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts) 或 [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts) 合成语音。请参阅[语音混音指南](/docs/voice-remixing)开始使用。

## 2026 年 11 月 2 日  

*   **Gemini 2.5 Pro 弃用**：[`gemini-2.5-pro`](/docs/models/gemini-2.5-pro) 已[弃用](/docs/deprecations#gemini-2.5-pro-models)，并且不再可在 Google AI Studio 中选择。自 2026 年 12 月 1 日起，所有对 `gemini-2.5-pro` 的 API 请求将自动路由到 [`gemini-3.8-flash`](/docs/models/gemini-3.8-flash)，并按 [Gemini 3.8 Flash 费率](/docs/pricing#gemini-3.8-flash)计费。请在 2026 年 12 月 1 日之前将模型字符串更新为 `gemini-3.8-flash`，并查阅 [Gemini 3.8 Flash 迁移指南](/docs/whats-new-gemini-3.8#migrate-to-gemini-3-8-flash)。API 重大变更包括函数调用和 `thought_signature` 验证、`thinking_level` 取代 `thinking_budget`，以及移除采样参数和预填的模型轮次。
*   **Gemini 2.5 Flash 弃用**：[`gemini-2.5-flash`](/docs/models/gemini-2.5-flash) 已[弃用](/docs/deprecations#gemini-2.5-flash-models)，并且不再可在 Google AI Studio 中选择。自 2026 年 12 月 1 日起，所有对 `gemini-2.5-flash` 的 API 请求将自动路由到 [`gemini-3.5-flash-lite`](/docs/models/gemini-3.5-flash-lite)，并按 [Gemini 3.5 Flash-Lite 费率](/docs/pricing#gemini-3.5-flash-lite)计费。请在 2026 年 12 月 1 日之前将模型字符串更新为 `gemini-3.5-flash-lite`，并查阅 [Gemini 3.5 Flash-Lite 迁移指南](/docs/whats-new-gemini-3.6#migrate-to-gemini-3-5-flash-lite)。API 重大变更包括函数调用和 `thought_signature` 验证、`thinking_level` 取代 `thinking_budget`，以及移除采样参数和预填的模型轮次。

## 2026 年 10 月 30 日  

*   **Computer Use 正式可用（GA）**：将 [Computer Use](/docs/computer-use) 工具在 Interactions 和 GenerateContent API 上发布为正式可用（GA）。

## 2026 年 10 月 27 日  

*   **Gemini API CLI（`gemini-api`）Beta 版**：发布了 [Gemini API CLI](/docs/cli)（`gemini-api`），这是一个面向 AI 编码智能体、脚本和 CI 流水线的无状态、零依赖命令行客户端。在 [Interactions API](/docs/interactions-overview) 上使用 `gemini-api` 生成文本和媒体、分析文件并运行 [Gemini 托管智能体](/docs/agents)。请参阅 [Gemini API CLI 指南](/docs/cli)开始使用。

## 2026 年 10 月 26 日  

*   **Generate Content API 默认开启存储**：在付费层级使用 Generate Content API（`generateContent`、`streamGenerateContent` 和 `batchGenerateContent`）的新项目现在默认存储请求（`store=true`），与 Interactions API 保持一致。现有项目保留当前设置。要退出，请在单个请求上设置 `store=false`，或在 [Logs and Datasets](/logs) 控制台的 **Settings** 面板中关闭 Generate Content API 日志记录。详情请参阅[日志与数据集](/docs/logs-datasets#configure-logging)。

## 2026 年 10 月 13 日  

*   **Gemini 4 Argon（`gemini-4-argon`）正式可用（GA）**：发布了 [Gemini 4 Argon](/docs/models/gemini-4-argon)（`gemini-4-argon`），这是我们能力最强的模型，专为复杂的编码、智能体、数学和科学任务而构建。

    有关 API 变更、定价和迁移指导，请参阅 [Gemini 4 Argon 新特性](/docs/whats-new-gemini-4-argon)。


## 2026 年 10 月 8 日  

*   **Gemini 3.7 Flash 弃用**：[`gemini-3.7-flash`](/docs/whats-new-gemini-3.7) 已弃用，并由 [`gemini-3.8-flash`](/docs/whats-new-gemini-3.8) 取代。它不再可在 Google AI Studio 中选择，对 `gemini-3.7-flash` 的 API 请求会自动路由到 `gemini-3.8-flash`。请将模型字符串更新为 `gemini-3.8-flash`，并查阅 [Gemini 3.8 Flash 指南](/docs/whats-new-gemini-3.8)。

*   **Gemini 3.5 Flash 弃用**：[`gemini-3.5-flash`](/docs/whats-new-gemini-3.5) 已弃用，并由 [`gemini-3.6-flash`](/docs/whats-new-gemini-3.6) 取代。它不再可在 Google AI Studio 中选择，对 `gemini-3.5-flash` 的 API 请求会自动路由到 `gemini-3.6-flash`。请将模型字符串更新为 `gemini-3.6-flash`（或 [`gemini-3.8-flash`](/docs/whats-new-gemini-3.8)），并查阅 [Gemini 3.6 Flash 指南](/docs/whats-new-gemini-3.6)。

*   **Deep Research 智能体 `deep-research-pro-preview-12-2025` 弃用**：`deep-research-pro-preview-12-2025` 智能体已弃用，并将于 **2026 年 10 月 23 日**[关停](/docs/deprecations#managed-agents)。

    请将您的请求迁移到较新的 [Deep Research](/docs/deep-research) 智能体版本之一：

    *   [`deep-research-preview-04-2026`](/docs/models/deep-research-preview-04-2026)：为速度与效率而设计，适合流式返回给客户端 UI。
    *   [`deep-research-max-preview-04-2026`](/docs/models/deep-research-max-preview-04-2026)：为自动化上下文收集与综合提供最大程度的全面性。

    要迁移，请将 `interactions.create` 请求中的 `agent` 参数从 `deep-research-pro-preview-12-2025` 更新为 `deep-research-preview-04-2026`（或 `deep-research-max-preview-04-2026`）。


## 2026 年 10 月 6 日  

*   **Gemini Nano Banana 2.1 正式可用（GA）**：发布了 [Gemini Nano Banana 2.1](/docs/models/gemini-nano-banana-2.1)（`gemini-nano-banana-2.1`），这是最新的高效图像生成与对话式编辑模型。作为 Nano Banana 2（[`gemini-3.1-flash-image`](/docs/models/gemini-3.1-flash-image)）的更新版本，它保持 Flash 级别的速度和成本效率，同时在视觉质量、提示词遵循度、多轮角色一致性、文本渲染以及宽幅和全景纵横比生成（`1:4`、`4:1`、`1:8`、`8:1`）方面带来显著改进，覆盖 `1K`、`2K` 和 `4K` 分辨率。

    请参阅[图像生成指南](/docs/image-generation)开始使用。

*   **弃用公告**：`gemini-3.1-flash-image` 模型已弃用（未公布关停日期）。请迁移到 [`gemini-nano-banana-2.1`](/docs/models/gemini-nano-banana-2.1)。


## 2026 年 9 月 22 日  

*   **Gemini 3.8 Flash TTS 和 Gemini 3.8 Flash-Lite TTS 正式可用（GA）**：发布了我们的新一代文本转语音（TTS）音频模型以及 Gemini API Voices 端点（`/v1beta/voices`）：

    *   **[Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)（`gemini-3.8-flash-tts`）**：旗舰创意 TTS 模型，专为录音室级语音保真度、细腻的表演、地区方言以及长篇多轮稳定性而设计。
    *   **[Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)（`gemini-3.8-flash-lite-tts`）**：快速、高性价比的 TTS 模型，用于替代 `gemini-3.1-flash-tts-preview`，适用于高吞吐量生产和实时语音智能体级联。
    *   **[语音设计](/docs/voice-design)、[语音复制](/docs/voice-replication)和[扩展语音库](/docs/speech-generation#voice-library)**：根据文本提示词创建持久化的自定义语音人物，在同意验证下复制语音，并可查询 150 多种预构建和自定义语音。

    请参阅[文本转语音指南](/docs/speech-generation)开始使用。


## 2026 年 9 月 18 日  

*   **Gemini 2.5 模型访问更新**：为确保所有人的可靠性能，我们正在将 2.5 模型的访问权限限制为过去曾主动使用过这些模型的用户。这些模型并未弃用，并将在另行通知前继续通过 API 提供。对于任何新项目，请使用我们的最新模型：3.5 Flash-Lite 或 3.8 Flash。这有助于我们为持续进行的旧版工作流和新应用维持足够的容量。

## 2026 年 9 月 17 日  

*   **Antigravity Agent 09-2026**：发布了 `antigravity-preview-09-2026`，它取代并弃用了 `antigravity-preview-05-2026`。

    如果您在远程沙箱（`environment: "remote"`）中运行，并且只读取 `output_text` 或 `model_output` 步骤，只需更新智能体字符串，其他内容均不变。

    如果您在本地（`local_environment`）运行工具或解析 `function_call` 步骤，则内置工具发生了变化。参数使用 PascalCase 而不是 snake_case，文件编辑使用按行范围替换而不是完整重写。

    | 能力 | 05-2026 | 09-2026 |
    | :--- | :--- | :--- |
    | 文件创建 | `write_file(path, content)` | `write_to_file(TargetFile, CodeContent, Overwrite, Description)` |
    | 文件编辑 | `write_file(path, content)`，完整重写 | `replace_file_content(TargetFile, StartLine, EndLine, TargetContent, ReplacementContent)` |
    | 文件读取 | `read_file(path, offset, limit)`，字节偏移 | `view_file(AbsolutePath, StartLine, EndLine, ContentOffset)` |
    | 目录列表 | `list_files(path)` | `list_dir(DirectoryPath)` |
    | 文件和代码搜索 | 无，智能体使用 shell 命令 | `find_by_name(SearchDirectory, Pattern, MaxDepth)` 和 `grep_search(SearchPath, Query, IsRegex)` |
    | Shell 执行 | `code_execution(command, timeout_seconds)` | 未更改 |
    | Web 搜索 | `google_search(queries)` | 未更改 |

    请参阅 [Antigravity Agent](/docs/antigravity-agent) 指南。`antigravity-preview-05-2026` 将于 2026 年 10 月 5 日关停，详情记录在[弃用](/docs/deprecations#managed-agents)页面。


## 2026 年 9 月 15 日  

*   **Gemini 3.8 Live 和 Gemini 3.8 Live Extended Thinking 正式可用（GA）**：发布了我们的新一代 Live API 模型，用于实时多模态对话和智能体工具调用：

    *   **[Gemini 3.8 Live](/docs/models/gemini-3.8-live)（`gemini-3.8-live`）**：专为亚秒级对话延迟而设计，具备原生音频理解、富有情感的对话、主动音频以及同步/异步函数调用能力。
    *   **[Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking)（`gemini-3.8-live-extended-thinking`）**：专为复杂推理、多步规划和长周期状态跟踪而设计，支持可配置的思考级别（`MINIMAL`、`LOW`、`MEDIUM`、`HIGH`）和异步函数调用。

    要开始使用，请参阅 [Live API 中的思考指南](/docs/live-api/thinking)和 [Live API 概览](/docs/live-api)。


## 2026 年 9 月 3 日  

*   **Lyria 3.5 正式可用（GA）**：发布了 Google 下一代音乐生成模型：

    *   [`lyria-3.5`](/docs/models/lyria-3.5)：完整歌曲生成，具有更好的音乐连贯性、自然的人声以及精细的时长和结构控制。

    该模型支持文本和图像输入，并生成高保真 44.1 kHz 立体声音频。详情和代码示例请参阅[音乐生成](/docs/music-generation)指南。


## 2026 年 9 月 2 日  

*   **Gemini 3.8 Flash 正式可用（GA）**：发布了 `gemini-3.8-flash`，这是我们最智能的 Flash 模型，专为长周期软件工程、自主智能体和复杂企业工作流而设计。

    要开始使用，请参阅 [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash) 模型页面和 [Gemini 3.8 Flash 指南](/docs/whats-new-gemini-3.8)。


## 2026 年 9 月 1 日  

*   **智能体视频理解**：为 Gemini 3.7 Flash、3.6 Flash 和 3.5 Flash-Lite 在 Interactions 和 GenerateContent API 上发布了智能体视频理解功能。模型会动态浏览视频时间线，按需请求转录、帧或音轨。与静态处理相比，这种方法对长内容最多可减少 88% 的 token 用量。

    要开始使用，请参阅[智能体视频理解](/docs/video-understanding#agentic-video-understanding)指南。


## 2026 年 8 月 27 日  

*   **Gemini Omni Flash 正式可用（GA）**：发布了 `gemini-omni-1.1-flash`，这是我们快速、对话式视频生成与编辑模型的 GA 版本。此版本包含重要的新功能：

    *   **视频扩展**：使用 `extend` 任务或直接通过提示词在片段末尾生成延续内容，无缝扩展现有视频。
    *   **插值（首帧 + 末帧）**：使用 `image_to_video` 任务并最多提供 2 张图像，生成在两张图像之间过渡的视频。
    *   **分辨率控制**：`video_config` 中新增 `resolution` 参数，支持 `360p`、`720p`（默认）、`1080p` 和 `4k` 输出。1080p 和 4K 输出通过上采样生成。

    现有的 `gemini-omni-flash-preview` 端点将于 2026 年 9 月 30 日弃用。

    要开始使用，请参阅 [Gemini Omni Flash](/docs/models/gemini-omni-flash) 模型页面和 [Omni 指南](/docs/omni)。


## 2026 年 8 月 26 日  

*   **Gemini 3.5 Transcribe 正式可用（GA）**：发布了两个基于 Gemini 音频理解的专用语音转文本模型：

    *   **Gemini 3.5 Transcribe**（`gemini-3.5-transcribe`）：高准确率、低延迟的非流式语音转文本，支持基于话语的语言检测（覆盖 80 多种语言）、说话人分离、单词级时间戳以及自定义词汇偏向（最多 1,000 个词条）。
    *   **Gemini 3.5 Transcribe Live**（`gemini-3.5-transcribe-live`）：使用 Live API 通过 WebSockets 提供低延迟的双向流式语音转文本，支持中间和最终转写事件、智能转写模式以及多种语音活动检测（VAD）策略。

    要开始使用，请参阅[音频转写指南](/docs/transcribe)、[Live 转写指南](/docs/live-api/live-transcribe)和 [Gemini 3.5 Transcribe 模型页面](/docs/models/gemini-3.5-transcribe)。


## 2026 年 8 月 13 日  

*   **Gemini 3.7 Flash 正式可用（GA）**：发布我们迄今为止面向编码和智能体的最智能主力模型：

    *   **Gemini 3.7 Flash**（`gemini-3.7-flash`）：在软件工程、Web 开发和智能体工作流方面有大幅改进，在 2026 年 12 月 31 日之前按推介价格提供。

    要开始使用，请参阅 [Gemini 3.7 Flash](/docs/models/gemini-3.7-flash) 模型页面和[最新模型指南](/docs/latest-model)。


## 2026 年 7 月 30 日  

*   **Gemini Robotics ER 2 公开预览版**：为机器人领域发布了两个新的具身推理模型端点：

    *   `gemini-robotics-er-2-preview`：高级空间推理、智能体代码执行、多步工具编排、视频时刻查找、进度分类和多机器人协调。
    *   `gemini-robotics-er-2-streaming-preview`：针对使用 Live API 的实时文本流式处理进行了优化，支持带双向音频和视频输入的低延迟机器人智能体。

    两个模型端点都接受文本、图像、视频和音频输入，并支持带阻塞行为的函数调用以执行物理机器人动作。要开始使用，请参阅 [Gemini Robotics ER 概览](/docs/robotics-overview)。有关实时流式用例，请参阅[带流式处理的机器人](/docs/robotics-streaming)。

*   **弃用公告**：`gemini-robotics-er-1.6-preview` 模型将于 2026 年 8 月 31 日[关停](/docs/deprecations)。


## 2026 年 7 月 21 日  

*   **Gemini 3.6 Flash 和 Gemini 3.5 Flash-Lite 正式可用（GA）**：发布了我们最新 3.x Flash 模型的稳定生产就绪版本：

    *   **Gemini 3.6 Flash**（`gemini-3.6-flash`）：改进了 token 效率和代码/智能体规划能力，价格低于 3.5 Flash，回应了开发者关于输出冗长的反馈。
    *   **Gemini 3.5 Flash-Lite**（`gemini-3.5-flash-lite`）：提供低延迟、高性价比的子智能体选项，专为大批量自动化而设计。

    了解更多信息，请参阅 [Gemini 3.6 Flash 指南](/docs/whats-new-gemini-3.6)。

*   **弃用的参数**：采样参数 `temperature`、`top_p` 和 `top_k` 现已弃用。详情请参阅 [Gemini 3.6 Flash 指南](/docs/whats-new-gemini-3.6#sampling-parameter-deprecation)。


## 2026 年 7 月 6 日  

*   [开发者日志](/docs/logs-datasets)现已支持 Interactions API：受支持的 Interactions API 调用日志现在可在 [AI Studio 控制台](https://aistudio.google.com/logs)中查看。

## 2026 年 6 月 30 日  

*   **Gemini Omni Flash 公开预览版**：发布了 `gemini-omni-flash-preview`，这是一个高性能多模态模型，专为高速视频生成和对话式视频编辑而设计。使用 [Interactions API](/docs/interactions-overview)，您可以根据文本描述生成 3–10 秒的 720p 视频，或让静态图像动起来，然后以对话方式编辑和优化输出。要开始使用，请参阅 [Gemini Omni Flash](/docs/omni) 指南和 [Gemini Omni Flash](/docs/models/gemini-omni-flash) 模型卡片。

*   将 `gemini-3.1-flash-lite-image`（Nano Banana 2 Lite）发布为正式可用（GA），这是我们内置的多模态模型，针对超低延迟和高性价比的图像生成与编辑进行了优化。请参阅 [Gemini 3.1 Flash Lite Image](/docs/models/gemini-3.1-flash-lite-image) 模型卡片和[图像生成](/docs/image-generation)指南。


## 2026 年 6 月 24 日  

*   **Computer Use**：在 Gemini 3.5 Flash 中推出了 [Computer Use](/docs/computer-use) 工具的公开预览版支持。此版本包括带意图的简化操作、对浏览器、移动端和桌面环境的内置支持、可配置的安全策略以及高级提示词注入检测。

## 2026 年 6 月 17 日  

*   **语音生成的流式支持**：`gemini-3.1-flash-tts-preview` 模型现在支持通过 `streamGenerateContent`（以及 Interactions API 中的 `stream: true`）进行流式输出。了解更多信息，请参阅[文本转语音](/docs/speech-generation#streaming)指南。

## 2026 年 6 月 15 日  

*   **弃用公告**：以下图像生成模型将被弃用，并于 **2026 年 8 月 17 日**[关停](/docs/deprecations)：

    *   **Imagen 4 和 Gemini 3 Image 模型**：
        *   `imagen-4.0-generate-001`
        *   `imagen-4.0-ultra-generate-001`
        *   `imagen-4.0-fast-generate-001`


    要将代码迁移到较新的稳定版或预览版端点，请参阅 [Gemini 弃用](/docs/deprecations#imagen-models)页面。

*   **弃用公告**：以下视频生成模型将被弃用，并于 **2026 年 6 月 30 日**[关停](/docs/deprecations)：

    *   **Veo 模型**：
        *   `veo-2.0-generate-001`
        *   `veo-3.0-generate-001`
        *   `veo-3.0-fast-generate-001`


    请更新您的集成，改用 Veo 3.1 预览版模型 ID（`veo-3.1-generate-preview`、`veo-3.1-fast-generate-preview`）或通过 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) 提供的 3.1 GA 模型，以避免服务中断。

*   **弃用公告**：实验性 GMP Contextual View 工具（用于 Google 地图接地的固定接口）将于 **2026 年 6 月 15 日**[关停](/docs/deprecations)：


## 2026 年 6 月 1 日  

*   以下 Gemini 2.0 模型现已[关停](/docs/deprecations)：

    *   `gemini-2.0-flash`
    *   `gemini-2.0-flash-001`
    *   `gemini-2.0-flash-lite`
    *   `gemini-2.0-flash-lite-001`

    请改用 [`gemini-3.5-flash`](/docs/models/gemini-3.5-flash) 或 [`gemini-3.1-flash-lite`](/docs/models/gemini-3.1-flash-lite)。


## 2026 年 5 月 28 日  

*   发布了 `gemini-3.1-flash-image`（Nano Banana 2）和 `gemini-3-pro-image`（Nano Banana Pro），即我们原生视觉模型的正式可用（GA）版本：[Gemini 3.1 Flash Image](/docs/models/gemini-3.1-flash-image) 和 [Gemini 3 Pro Image](/docs/models/gemini-3-pro-image)。

*   **视频到图像生成支持**：您现在可以将视频文件（通过直接上传或公开的 YouTube URL）作为多模态上下文与文本提示词一起传入，以生成高质量的缩略图、电影海报或摘要信息图。此功能仅在 `gemini-3.1-flash-image` 模型上受支持。了解更多信息，请参阅[视频到图像生成](/docs/image-generation#video-to-image)指南。

*   弃用公告：`gemini-3.1-flash-image-preview` 和 `gemini-3-pro-image-preview` 模型已弃用，并将于 2026 年 6 月 25 日[关停](/docs/deprecations)。


## 2026 年 5 月 25 日  

*   `gemini-3.1-flash-lite-preview` 模型已[关停](/docs/deprecations)。请改用 [`gemini-3.1-flash-lite`](/docs/models/gemini-3.1-flash-lite)。

## 2026 年 5 月 19 日  

*   发布了 `gemini-3.5-flash`，即 [Gemini 3.5 Flash](/docs/models/gemini-3.5-flash) 的正式可用（GA）版本，这是我们面向智能体和编码任务持续前沿表现的最智能模型。

*   推出了 **Gemini API 中的托管智能体**公开预览版。这使开发者能够构建和部署自主、有状态的智能体，它们运行在安全、隔离的 Google 托管 Linux 沙箱环境中。了解更多信息，请参阅[智能体概览](/docs/agents)页面和[快速开始](/docs/managed-agents-quickstart)。

*   发布了通用 **Antigravity 智能体**托管智能体 [`antigravity-preview-05-2026`](/docs/models/antigravity-preview-05-2026) 的公开预览版。Antigravity 智能体可以在其沙箱容器内自主规划、推理、编写和执行代码、管理文件以及浏览网页。有关代码示例和规格，请参阅 [Antigravity Agent](/docs/antigravity-agent) 指南。


## 2026 年 5 月 7 日  

*   发布了 `gemini-3.1-flash-lite`，即 [Gemini 3.1 Flash-Lite](/docs/models/gemini-3.1-flash-lite) 的正式可用（GA）版本，针对速度、规模和成本效率进行了优化。

*   弃用公告：`gemini-3.1-flash-lite-preview` 模型于 5/11/26 开始弃用，并将于 2026 年 5 月 25 日[关停](/docs/deprecations)。


## 2026 年 5 月 6 日  

*   **即将到来的重大变更**：[Interactions API](/docs/interactions-overview) 的请求和响应架构（`outputs` → `steps`）以及输出格式配置（`response_format`）正在变更。新架构将于 **5 月 26 日**成为默认，旧架构将于 **6 月 8 日**移除。详情请参阅[迁移指南](/docs/interactions-breaking-changes-may-2026)。

## 2026 年 5 月 5 日  

*   更新了 **File Search** 以支持多模态搜索。您现在可以使用 `gemini-embedding-2` 模型对图像进行原生嵌入和搜索。接地元数据现在包含用于视觉引用的 `media_id` 以及指示信息所在位置的 `page_numbers`。了解更多信息，请参阅 [File Search](/docs/file-search) 指南。


## 2026 年 5 月 4 日  

*   在 Gemini API 中推出了事件驱动的 [Webhooks](/docs/webhooks) 支持，以替代 Batch API 和长时间运行操作的轮询工作流。

## 2026 年 4 月 30 日  

*   `gemini-robotics-er-1.5-preview` 模型已[关停](/docs/deprecations)。请改用 [`gemini-robotics-er-1.6-preview`](/docs/models/gemini-robotics-er-1.6-preview)。

## 2026 年 4 月 22 日  

*   将 `gemini-embedding-2` 发布为正式可用（GA）。了解更多信息，请参阅[嵌入](/docs/embeddings)页面。

## 2026 年 4 月 21 日  

*   发布了新版 [Deep Research](/docs/deep-research) 智能体，支持协作规划、可视化、MCP 服务器集成和 File Search：

    *   [`deep-research-preview-04-2026`](/docs/models/deep-research-preview-04-2026)：为速度与效率而设计，适合流式返回给客户端 UI。

    *   [`deep-research-max-preview-04-2026`](/docs/models/deep-research-max-preview-04-2026)：为自动化上下文收集与综合提供最大程度的全面性。


## 2026 年 4 月 15 日  

*   推出了 [Gemini 3.1 Flash TTS 预览版](/docs/models/gemini-3.1-flash-tts-preview)，这是我们高性价比、富有表现力且可操控的文本转语音模型。阅读[文本转语音](/docs/speech-generation)文档了解更多信息。

## 2026 年 4 月 14 日  

*   发布了 `gemini-robotics-er-1.6-preview`，即我们更新的机器人模型。它现在具备仪表读取、改进的空间和物理推理能力等新能力。了解更多信息，请参阅 [Gemini Robotics-ER](/docs/robotics-overview) 页面和[博客](https://deepmind.google/blog/gemini-robotics-er-1-6)。

*   弃用公告：`gemini-robotics-er-1.5-preview` 模型将于 2026 年 4 月 30 日上午 9 点（太平洋标准时间）[关停](/docs/deprecations)。


## 2026 年 4 月 2 日  

*   作为 [Gemma 4](https://gemma.ai/models/gemma-4/) 发布的一部分，发布了 `gemma-4-26b-a4b-it` 和 `gemma-4-31b-it`，可在 [AI Studio](https://aistudio.google.com) 上及通过 Gemini API 使用。

## 2026 年 4 月 1 日  

*   推出了新的 [Flex](/docs/flex-inference) 和 [Priority](/docs/priority-inference) 推理层级，为优化成本或延迟提供更多选择。

## 2026 年 3 月 31 日  

*   推出了 Veo 3.1 Lite Preview（[`veo-3.1-lite-generate-preview`](/docs/models/veo-3.1-lite-generate-preview)），这是我们最具成本效率的[视频生成](/docs/video)模型，专为快速迭代和构建大批量应用而设计。

*   `gemini-2.5-flash-lite-preview-09-2025` 模型已关停。请改用 [`gemini-3.1-flash-lite-preview`](/docs/models/gemini-3.1-flash-lite-preview)。


## 2026 年 3 月 26 日  

*   发布了 [`gemini-3.1-flash-live-preview`](/docs/models/gemini-3.1-flash-live-preview)，这是最新的音频到音频（A2A）模型，专为实时对话和语音优先的 AI 应用而设计。阅读 [Live API](/docs/live-api) 文档开始使用。

## 2026 年 3 月 25 日  

*   推出了 [Lyria 3](/docs/music-generation) 音乐生成模型：[`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview)（30 秒片段）和 [`lyria-3-pro-preview`](/docs/models/lyria-3-pro-preview)（完整歌曲）。两个模型都接受文本和图像输入，并生成高质量的 48kHz 立体声音频。详情和代码示例请参阅[音乐生成](/docs/music-generation)指南。

## 2026 年 3 月 23 日  

*   在 AI Studio 中推出了[预付费和后付费计费方案](/docs/billing)。现有账户可能会受到影响；请阅读[计费](/docs/billing)文档了解更多信息。

## 2026 年 3 月 18 日  

*   发布了新的[内置工具与函数调用组合](/docs/tool-combination)功能，使单次 API 调用中可以同时使用 Gemini 的内置工具和自定义函数调用工具。

*   自现在起，[使用 Google 地图接地](/docs/maps-grounding#supported-models)支持 Gemini 3 模型。


## 2026 年 3 月 16 日  

*   推出了改版的使用层级（[Usage Tiers](/docs/billing#about-billing)）和[结算账户支出上限](/docs/billing#tier-spend-caps)，以提供更好的用户计费体验。

## 2026 年 3 月 12 日  

*   在 AI Studio 的计费中引入了[项目级支出上限](/docs/billing#project-spend-caps)。

## 2026 年 3 月 10 日  

*   发布了 `gemini-embedding-2-preview`，这是我们的首个多模态嵌入模型。它支持文本、图像、视频、音频和 PDF 输入，并将所有模态映射到统一的嵌入空间。了解更多信息，请参阅[嵌入](/docs/embeddings)。

*   弃用公告：`gemini-2.5-flash-lite-preview-09-2025` 模型将于 2026 年 3 月 31 日[关停](/docs/deprecations)。


## 2026 年 3 月 9 日  

*   Gemini 3 Pro Preview 模型已[关停](/docs/deprecations)。`gemini-3-pro-preview` 现在指向 [`gemini-3.1-pro-preview`](/docs/models/gemini-3.1-pro-preview)。

## 2026 年 3 月 3 日  

*   推出了 Gemini 3.1 Flash-Lite Preview，这是 Gemini 3 系列中的首个 Flash-Lite 模型。阅读[模型页面](/docs/models/gemini-3.1-flash-lite-preview)了解规格、具体更新和开发者指南。

## 2026 年 2 月 26 日  

*   推出了 Nano Banana 2，即 [Gemini 3.1 Flash Image 预览版](/docs/models/gemini-3.1-flash-image)，这是一个针对速度和大批量用例优化的高效模型。

*   弃用公告：Gemini 3 Pro Preview（`gemini-3-pro-preview`）将于 2026 年 3 月 9 日[关停](/docs/deprecations)。


## 2026 年 2 月 19 日  

*   发布了 [Gemini 3.1 Pro 预览版](/docs/models/gemini-3.1-pro-preview)，这是我们全新 Gemini 3 系列家族中的最新迭代。

*   推出了单独的端点 `gemini-3.1-pro-preview-customtools`，它更擅长优先处理自定义工具，适合混合使用 bash 和工具进行构建的用户。


## 2026 年 2 月 18 日  

*   弃用公告：以下模型将于 2026 年 6 月 1 日[关停](/docs/deprecations)：

    *   `gemini-2.0-flash`
    *   `gemini-2.0-flash-001`
    *   `gemini-2.0-flash-lite`
    *   `gemini-2.0-flash-lite-001`


## 2026 年 2 月 17 日  

*   以下模型已[关停](/docs/deprecations)：

    *   `gemini-2.5-flash-preview-09-25`
    *   `imagen-4.0-generate-preview-06-06`
    *   `imagen-4.0-ultra-generate-preview-06-06`


## 2026 年 1 月 29 日  

*   在 `gemini-3-pro-preview` 和 `gemini-3-flash-preview` 中推出了对 Computer Use 工具的支持。

## 2026 年 1 月 21 日  

*   更改了 `latest` 别名：

    *   `gemini-pro-latest` 切换为 `gemini-3-pro-preview`
    *   `gemini-flash-latest` 切换为 `gemini-3-flash-preview`


## 2026 年 1 月 15 日  

*   弃用公告：以下模型将于 2026 年 2 月 17 日[关停](/docs/deprecations)：

    *   `gemini-2.5-flash-preview-09-25`
    *   `imagen-4.0-generate-preview-06-06`
    *   `imagen-4.0-ultra-generate-preview-06-06`

*   `gemini-2.5-flash-image-preview` 模型已关停。


## 2026 年 1 月 14 日  

*   `text-embedding-004` 模型已[关停](/docs/deprecations)。

## 2026 年 1 月 13 日  

*   为 [Veo](/docs/video) 新增了 4k 输出分辨率，并在所有分辨率下增加了对竖屏视频的更多支持。

## 2026 年 1 月 12 日  

*   推出了模型生命周期功能。部分模型现在会标明生命周期阶段和弃用时间表。更多信息请参阅以下文档：

    *   [模型阶段](/api-reference/generate-content)


## 2026 年 1 月 8 日  

*   推出了对 Cloud Storage 存储桶以及任何公有和私有数据库预签名 URL 作为 Gemini API 数据输入源的支持。文件大小限制也从 20MB 提高到 100MB。详情请参阅[文件输入方式指南](/docs/file-input-methods)。

## 2025 年 12 月 19 日  

*   在 v1beta 中为 Interactions API 引入了一项重大变更。`total_reasoning_tokens` 字段已重命名为 `total_thought_tokens`，以更好地契合思考模型中"思考（thoughts）"的概念。

## 2025 年 12 月 17 日  

*   推出了 Gemini 3 Flash Preview（`gemini-3-flash-preview`），以极低的成本提供可与更大型模型媲美的快速前沿级性能，并升级了视觉和空间推理以及智能体编码能力。阅读文档了解一些新功能，包括：

    *   [多模态函数响应](/docs/function-calling#multimodal)
    *   [带图像的代码执行](/docs/code-execution#images)


## 2025 年 12 月 12 日  

*   发布了 `gemini-2.5-flash-native-audio-preview-12-2025`，这是面向 Live API 的新原生音频模型。此更新提高了模型处理复杂工作流的能力。了解更多信息，请参阅 [Live API 指南](/docs/live-api/capabilities)和 [Gemini 2.5 Flash Native Audio](/docs/models/gemini-2.5-flash-native-audio-preview-12-2025)。

## 2025 年 12 月 11 日  

*   推出了 Interactions API。该 API 提供与 Gemini 模型和智能体交互的统一接口。了解更多信息，请参阅 [Interactions API](/docs/interactions-overview)指南。

*   推出了 Gemini Deep Research 智能体的预览版。它可以自主规划、执行并综合多步研究任务的结果。详情请参阅 [Deep Research](/docs/deep-research) 指南。


## 2025 年 12 月 10 日  

*   推出了对[文本转语音模型](/docs/speech-generation)的增强，包括 Gemini 2.5 Flash TTS 预览版（针对低延迟优化）和 Gemini 2.5 Pro TTS 预览版（针对质量优化），新增更强的表现力、精准的节奏控制和流畅的对话能力。

## 2025 年 12 月 9 日  

*   以下 Gemini Live API 模型现已关停：
    -   `gemini-2.0-flash-live-001`
    -   `gemini-live-2.5-flash-preview`


## 2025 年 12 月 5 日  

*   Gemini 3 的[使用 Google 搜索接地](/docs/google-search)计费将于 2026 年 1 月 5 日开始。

## 2025 年 12 月 4 日  

*   弃用公告：`gemini-2.5-flash-image-preview` 模型将于 2026 年 1 月 15 日关停。

## 2025 年 12 月 3 日  

*   弃用公告：`text-embedding-004` 模型将于 2026 年 1 月 14 日关停。

## 2025 年 11 月 20 日  

*   发布了 Gemini 3 Pro Image Preview（`gemini-3-pro-image-preview`），这是 Nano Banana 模型的下一次迭代。更多详情请阅读[图像生成](/docs/image-generation)页面。

## 2025 年 11 月 18 日  

*   推出了 Gemini 3 系列的首个模型 `gemini-3-pro-preview`，这是我们最先进的推理与多模态理解模型，具备强大的智能体和编码能力。

    除智能和性能方面的改进外，Gemini 3 Pro Preview 还引入了以下方面的新行为：

    *   [媒体分辨率](/docs/media-resolution)
    *   [思考签名](/docs/thinking#signatures)
    *   [思考级别](/docs/thinking#thinking-levels)

    阅读 Gemini 3 开发者指南了解迁移、新功能和规格。


## 2025 年 11 月 11 日  

*   弃用公告：以下模型将关停：

    *   11 月 12 日：

        -   `veo-3.0-fast-generate-preview`
        -   `veo-3.0-generate-preview`

    *   11 月 14 日：

        -   `gemini-2.0-flash-exp-image-generation`
        -   `gemini-2.0-flash-preview-image-generation`


## 2025 年 11 月 10 日  

*   以下模型已关停：

    -   `imagen-3.0-generate-002`

    请改用 [Imagen 4](/docs/image-generation)。更多详情请参阅 [Gemini 弃用表](/docs/deprecations)。


## 2025 年 11 月 6 日  

*   将 File Search API 发布为公开预览版，使开发者能够基于自己的数据为响应提供接地。阅读新的 [File Search](/docs/file-search) 页面了解更多信息。

## 2025 年 11 月 4 日  

*   对于 [Gemini 2.5 Flash Image](/docs/image-generation)，图像的输入 token 数已从 1290 减少到 258，降低了图像编辑的成本。

*   弃用公告：以下模型将关停：

    *   11 月 18 日：

        -   `gemini-2.5-flash-lite-preview-06-17`
        -   `gemini-2.5-flash-preview-05-20`

    *   12 月 2 日：

        -   `gemini-2.0-flash-thinking-exp`
        -   `gemini-2.0-flash-thinking-exp-01-21`
        -   `gemini-2.0-flash-thinking-exp-1219`
        -   `gemini-2.5-pro-preview-03-25`
        -   `gemini-2.5-pro-preview-05-06`
        -   `gemini-2.5-pro-preview-06-05`

    *   12 月 9 日：

        -   `gemini-2.0-flash-lite-preview`
        -   `gemini-2.0-flash-lite-preview-02-05`
        -   `gemini-2.0-flash-exp`
        -   `gemini-2.0-pro-exp`
        -   `gemini-2.0-pro-exp-02-05`


## 2025 年 10 月 29 日  

*   推出了面向 Gemini API 的新[日志和数据集](/docs/logs-datasets)工具。

## 2025 年 10 月 20 日  

*   以下 Gemini Live API 模型现已关停：

    -   `gemini-2.5-flash-preview-native-audio-dialog`
    -   `gemini-2.5-flash-exp-native-audio-thinking-dialog`

    您可以改用 `gemini-2.5-flash-native-audio-preview-09-2025`。

*   弃用公告：`gemini-2.0-flash-live-001` 和 `gemini-live-2.5-flash-preview` 将于 2025 年 12 月 9 日关停。


## 2025 年 10 月 17 日  

*   **使用 Google 地图接地**现已正式可用。更多信息请参阅[使用 Google 地图接地](/docs/maps-grounding)文档。

## 2025 年 10 月 15 日  

*   发布了 [Veo 3.1 和 3.1 Fast](/docs/video) 模型的公开预览版，新功能包括：

    -   扩展 Veo 生成的视频。
    -   引用最多三张图像来生成视频。
    -   提供首帧和末帧图像作为生成视频的起点和终点。

    此次发布还为 Veo 3 输出视频时长增加了更多选项：4 秒、6 秒和 8 秒。

*   弃用公告：`veo-3.0-generate-preview` 和 `veo-3.0-fast-generate-preview` 将于 2025 年 11 月 12 日关停。


## 2025 年 10 月 7 日  

*   推出了 [Gemini 2.5 Computer Use 预览版](/docs/computer-use)

## 2025 年 10 月 2 日  

*   推出了 Gemini 2.5 Flash Image GA：[使用 Gemini 进行图像生成](/docs/image-generation)

## 2025 年 9 月 29 日  

*   以下 Gemini 1.5 模型现已关停：
    -   `gemini-1.5-pro`
    -   `gemini-1.5-flash-8b`
    -   `gemini-1.5-flash`


## 2025 年 9 月 25 日  

*   发布了 Gemini Robotics-ER 1.5 模型的预览版。请参阅[机器人概览](/docs/robotics-overview)了解如何在您的机器人应用中使用该模型。

*   推出了以下预览版模型：

    -   `gemini-2.5-flash-preview-09-2025`
    -   `gemini-2.5-flash-lite-preview-09-2025`

    详情请参阅[模型](/docs/models)页面。


## 2025 年 9 月 23 日  

*   发布了 `gemini-2.5-flash-native-audio-preview-09-2025`，这是面向 Live API 的新原生音频模型，改进了函数调用和语音截断处理。了解更多信息，请参阅 [Live API 指南](/docs/live-api/capabilities)和 [Gemini 2.5 Flash Native Audio](/docs/models)。

## 2025 年 9 月 16 日  

*   弃用公告：以下模型将于 2025 年 10 月关停：

    -   `embedding-001`
    -   `embedding-gecko-001`
    -   `gemini-embedding-exp-03-07`（`gemini-embedding-exp`）

    有关最新嵌入模型的详情，请参阅[嵌入](/docs/embeddings)页面。


## 2025 年 9 月 10 日  

*   发布了 [Batch API 中的嵌入模型](/docs/batch-api#batch-embedding)支持，并将 Batch API 添加到 [OpenAI 兼容库](/docs/openai#batch)，以更简便的方式开始使用批处理查询。

## 2025 年 9 月 9 日  

*   推出了 Veo 3 和 Veo 3 Fast GA，带来更低的定价以及纵横比、分辨率和种子设置的新选项。更多信息请阅读 [Veo 文档](/docs/video)。

## 2025 年 8 月 26 日  

*   推出了 [Gemini 2.5 Image Preview](/docs/models)，这是我们最新的原生图像生成模型。

## 2025 年 8 月 18 日  

*   将 [URL 上下文工具](/docs/url-context)发布为正式可用（GA），该工具用于为提示词提供 URL 作为附加上下文。对 `gemini-2.0-flash` 模型使用 URL 上下文的支持（在实验性发布期间提供）将在一周后停止。

## 2025 年 8 月 14 日  

*   将 Imagen 4 Ultra、Standard 和 Fast 模型发布为正式可用（GA）。了解更多信息，请参阅 [Imagen](/docs/image-generation) 页面。

## 2025 年 8 月 7 日  

*   视频转图像生成中的 `allow_adult` 设置现已在受限地区提供。详情请参阅 [Veo](/docs/video?example=dialogue) 页面。

## 2025 年 7 月 31 日  

*   为 Veo 3 Preview 模型推出了图像转视频生成功能。
*   发布了 Veo 3 Fast Preview 模型。
*   了解更多关于 Veo 3 的信息，请访问 [Veo](/docs/video) 页面。

## 2025 年 7 月 22 日  

*   发布了 `gemini-2.5-flash-lite`，这是我们快速、低成本、高性能的 Gemini 2.5 模型。了解更多信息，请参阅 [Gemini 2.5 Flash-Lite](/docs/models#gemini-25-flash-lite)。

## 2025 年 7 月 17 日  

*   推出了 `veo-3.0-generate-preview`，这是 Veo 的最新更新，引入了带音频的视频生成。了解更多关于 Veo 3 的信息，请访问 [Veo](/docs/video) 页面。

*   提高了 Imagen 4 Standard 和 Ultra 的速率限制。详情请访问[速率限制](/docs/rate-limits)页面。


## 2025 年 7 月 14 日  

*   发布了 `gemini-embedding-001`，这是我们文本嵌入模型的稳定版本。了解更多信息，请参阅[嵌入](/docs/embeddings)。`gemini-embedding-exp-03-07` 模型将于 2025 年 8 月 14 日弃用。

## 2025 年 7 月 7 日  

*   推出了 Gemini API 批处理模式。将请求批量提交并异步处理。了解更多信息，请参阅[批处理模式](/docs/batch-api)。

## 2025 年 6 月 26 日  

*   预览版模型 `gemini-2.5-pro-preview-05-06` 和 `gemini-2.5-pro-preview-03-25` 现已重定向到最新稳定版本 `gemini-2.5-pro`。

*   `gemini-2.5-pro-exp-03-25` 已关停。


## 2025 年 6 月 24 日  

*   发布了 Imagen 4 Ultra 和 Standard 预览版模型。了解更多信息，请参阅[图像生成](/docs/image-generation)页面。

## 2025 年 6 月 17 日  

*   发布了 `gemini-2.5-pro`，这是我们最强大模型的稳定版本，现已具备自适应思考能力。了解更多信息，请参阅 [Gemini 2.5 Pro](/docs/models#gemini-25-pro) 和[思考](/docs/thinking)。`gemini-2.5-pro-preview-05-06` 将于 2025 年 6 月 26 日重定向到 `gemini-2.5-pro`。

*   发布了 `gemini-2.5-flash`，这是我们首个稳定的 2.5 Flash 模型。了解更多信息，请参阅 [Gemini 2.5 Flash](/docs/models#gemini-25-flash)。`gemini-2.5-flash-preview-04-17` 将于 2025 年 7 月 15 日弃用。

*   发布了 `gemini-2.5-flash-lite-preview-06-17`，这是一个低成本、高性能的 Gemini 2.5 模型。了解更多信息，请参阅 [Gemini 2.5 Flash-Lite 预览版](/docs/models#gemini-25-flash-lite)。


## 2025 年 6 月 05 日  

*   发布了 `gemini-2.5-pro-preview-06-05`，这是我们最强大模型的新版本，现已具备自适应思考能力。了解更多信息，请参阅 [Gemini 2.5 Pro 预览版](/docs/models)和[思考](/docs/thinking)。`gemini-2.5-pro-preview-05-06` 将于 2025 年 6 月 26 日重定向到 `gemini-2.5-pro`。

## 2025 年 5 月 27 日  

*   最后一个可用的调优模型 Gemini 1.5 Flash 001 已关停。任何模型都不再支持调优。请参阅[使用 Gemini API 进行微调](/docs/model-tuning)。

## 2025 年 5 月 20 日  

**API 更新：**

*   推出了对[自定义视频预处理](/docs/video-understanding#customize-video-processing)的支持，可使用裁剪区间和可配置的帧率采样。

*   推出了多工具使用功能，支持在同一 `generateContent` 请求中配置[代码执行](/docs/code-execution)和[使用 Google 搜索接地](/docs/google-search)。

*   推出了 Live API 中对[异步函数调用](/docs/live-api/tools#async-function-calling)的支持。

*   推出了实验性的 [URL 上下文工具](/docs/url-context)，用于为提示词提供 URL 作为附加上下文。


**模型更新：**

*   发布了 `gemini-2.5-flash-preview-05-20`，这是一个针对性价比和自适应思考优化的 Gemini [预览版](/docs/models#model-versions)模型。了解更多信息，请参阅 [Gemini 2.5 Flash 预览版](/docs/models)和[思考](/docs/thinking)。

*   发布了 [`gemini-2.5-pro-preview-tts`](/docs/models)和 [`gemini-2.5-flash-preview-tts`](/docs/models)模型，它们能够以一位或两位说话人生成[语音](/docs/speech-generation)。

*   发布了 `lyria-realtime-exp` 模型，可实时[生成音乐](/docs/music-generation)。

*   发布了 `gemini-2.5-flash-preview-native-audio-dialog` 和 `gemini-2.5-flash-exp-native-audio-thinking-dialog`，这是面向 Live API 的新 Gemini 模型，具备原生音频输出能力。了解更多信息，请参阅 [Live API 指南](/docs/live-api/capabilities#native-audio-output)和 [Gemini 2.5 Flash Native Audio](/docs/models)。

*   发布了 `gemma-3n-e4b-it` 预览版，可在 [AI Studio](https://aistudio.google.com) 上及通过 Gemini API 使用，这是 [Gemma 3n](https://gemma.ai/models/gemma-3n/) 发布的一部分。


## 2025 年 5 月 7 日  

*   发布了 `gemini-2.0-flash-preview-image-generation`，这是一个用于生成和编辑图像的预览版模型。了解更多信息，请参阅[图像生成](/docs/image-generation)和 [Gemini 2.0 Flash Preview Image Generation](/docs/models)。

## 2025 年 5 月 6 日  

*   发布了 `gemini-2.5-pro-preview-05-06`，这是我们最强大模型的新版本，在代码和函数调用方面有所改进。`gemini-2.5-pro-preview-03-25` 将自动指向该模型的新版本。

## 2025 年 4 月 17 日  

*   发布了 `gemini-2.5-flash-preview-04-17`，这是一个针对性价比和自适应思考优化的 Gemini [预览版](/docs/models#model-versions)模型。了解更多信息，请参阅 [Gemini 2.5 Flash 预览版](/docs/models)和[思考](/docs/thinking)。

## 2025 年 4 月 16 日  

*   为 [Gemini 2.0 Flash](/docs/models) 推出了上下文缓存。

## 2025 年 4 月 9 日  

**模型更新：**

*   发布了 `veo-2.0-generate-001`，这是一个正式可用（GA）的文本和图像转视频模型，能够生成细节丰富、富有艺术表现力的视频。了解更多信息，请参阅 [Veo 文档](/docs/video)。

*   发布了 `gemini-2.0-flash-live-001`，这是 [Live API](/docs/live-api) 模型的公开预览版，已启用计费。

    *   **增强的会话管理与可靠性**

        *   **会话恢复：** 在临时网络中断期间保持会话存活。API 现在支持服务器端会话状态存储（最长 24 小时），并提供句柄（session_resumption）以重新连接并从上次中断处继续。

        *   **通过上下文压缩延长会话：** 支持超出先前时间限制的扩展交互。使用滑动窗口机制配置上下文窗口压缩，自动管理上下文长度，避免因上下文限制而突然终止。

        *   **优雅断开通知：** 接收 `GoAway` 服务器消息，指示连接即将关闭，从而在终止前进行优雅处理。


    *   **对交互动态的更多控制**

    *   **可配置的语音活动检测（VAD）：** 选择灵敏度级别，或完全禁用自动 VAD，并使用新的客户端事件（`activityStart`、`activityEnd`）手动控制轮次。

    *   **可配置的中断处理：** 决定用户输入是否应中断模型的响应。

    *   **可配置的轮次覆盖范围：** 选择 API 是持续处理所有音频和视频输入，还是仅在检测到最终用户说话时采集。

    *   **可配置的媒体分辨率：** 通过选择输入媒体的分辨率，在质量或 token 用量之间进行优化。

    *   **更丰富的输出与功能**

    *   **扩展的语音与语言选项：** 音频输出可选择两种新语音和 30 种新语言。输出语言现在可在 `speechConfig` 中配置。

    *   **文本流式输出：** 在文本响应生成时增量接收，从而更快地呈现给用户。

    *   **Token 用量报告：** 通过服务器消息的 `usageMetadata` 字段中提供的详细 token 计数了解用量，并按模态以及提示词或响应阶段细分。


## 2025 年 4 月 4 日  

*   发布了 `gemini-2.5-pro-preview-03-25`，这是一个已启用计费的 Gemini 2.5 Pro 公开预览版本。您可以继续在免费层级使用 `gemini-2.5-pro-exp-03-25`。

## 2025 年 3 月 25 日  

*   发布了 `gemini-2.5-pro-exp-03-25`，这是一个公开实验性 Gemini 模型，默认始终开启思考模式。了解更多信息，请参阅 [Gemini 2.5 Pro 实验版](/docs/models)。

## 2025 年 3 月 12 日  

**模型更新：**

*   推出了一个能够生成和编辑图像的实验性 [Gemini 2.0 Flash](/docs/image-generation) 模型。

*   发布了 `gemma-3-27b-it`，可在 [AI Studio](https://aistudio.google.com) 上及通过 Gemini API 使用，这是 [Gemma 3](https://gemma.ai/models/gemma-3/) 发布的一部分。


**API 更新：**

*   新增了对 [YouTube URL](/docs/image-understanding) 作为媒体源的支持。

*   新增了对包含小于 20MB 的[内联视频](/docs/image-understanding)的支持。


## 2025 年 3 月 11 日  

**SDK 更新：**

*   发布了 [Google Gen AI SDK for TypeScript and JavaScript](https://googleapis.github.io/js-genai)公开预览版。

## 2025 年 3 月 7 日  

**模型更新：**

*   发布了 `gemini-embedding-exp-03-07`，这是一个基于 Gemini 的[实验性](/docs/models)嵌入模型公开预览版。

## 2025 年 2 月 28 日  

**API 更新：**

*   为 `gemini-2.0-pro-exp-02-05` 新增了[将搜索作为工具](/docs/google-search)的支持，该模型是基于 Gemini 2.0 Pro 的实验性模型。

## 2025 年 2 月 25 日  

**模型更新：**

*   发布了 `gemini-2.0-flash-lite`，即 [Gemini 2.0 Flash-Lite](/docs/models) 的正式可用（GA）版本，针对速度、规模和成本效率进行了优化。

## 2025 年 2 月 19 日  

**AI Studio 更新：**

*   支持[更多地区](/docs/available-regions)（科索沃、格陵兰和法罗群岛）。

**API 更新：**

*   支持[更多地区](/docs/available-regions)（科索沃、格陵兰和法罗群岛）。

## 2025 年 2 月 18 日  

**模型更新：**

*   Gemini 1.0 Pro 不再受支持。受支持模型的列表请参阅 [Gemini 模型](/docs/models)。

## 2025 年 2 月 11 日  

**API 更新：**

*   [OpenAI 库兼容性](/docs/openai)方面的更新。

## 2025 年 2 月 6 日  

**模型更新：**

*   发布了 `imagen-3.0-generate-002`，即 [Gemini API 中的 Imagen 3](/docs/image-generation) 的正式可用（GA）版本。

**SDK 更新：**

*   发布了 [Google Gen AI SDK for Java](https://github.com/googleapis/java-genai)公开预览版。

## 2025 年 2 月 5 日  

**模型更新：**

*   发布了 `gemini-2.0-flash-001`，即 [Gemini 2.0 Flash](/docs/models) 的正式可用（GA）版本，支持纯文本输出。

*   发布了 `gemini-2.0-pro-exp-02-05`，这是 Gemini 2.0 Pro 的[实验性](/docs/models)公开预览版本。

*   发布了 `gemini-2.0-flash-lite-preview-02-05`，这是一个针对成本效率优化的实验性公开预览[模型](/docs/models)。


**API 更新：**

*   为代码执行新增了[文件输入和图形输出](/docs/code-execution#input-output)支持。

**SDK 更新：**

*   将 [Google Gen AI SDK for Python](https://googleapis.github.io/python-genai/)发布为正式可用（GA）。

## 2025 年 1 月 21 日  

**模型更新：**

*   发布了 `gemini-2.0-flash-thinking-exp-01-21`，这是 [Gemini 2.0 Flash Thinking 模型](/docs/thinking)背后模型的最新预览版本。

## 2024 年 12 月 19 日  

**模型更新：**

*   发布了 Gemini 2.0 Flash Thinking Mode 公开预览版。Thinking Mode 是一种测试时计算模型，可让您在模型生成响应时查看其思考过程，并生成推理能力更强的响应。

    在我们的[概览页面](/docs/thinking)中阅读更多关于 Gemini 2.0 Flash Thinking Mode 的内容。


## 2024 年 12 月 11 日  

**模型更新：**

*   发布了 [Gemini 2.0 Flash Experimental](/docs/models) 公开预览版。Gemini 2.0 Flash Experimental 的部分功能列表包括：

    *   速度是 Gemini 1.5 Pro 的两倍
    *   通过我们的 Live API 实现双向流式传输
    *   以文本、图像和语音形式进行多模态响应生成
    *   具有多轮推理的内置工具调用，可使用代码执行、搜索、函数调用等功能


在我们的[概览页面](/docs/models)中阅读更多关于 Gemini 2.0 Flash 的内容。

## 2024 年 11 月 21 日  

**模型更新：**

*   发布了 `gemini-exp-1121`，这是一个更强大的实验性 Gemini API 模型。

**模型更新：**

*   将 `gemini-1.5-flash-latest` 和 `gemini-1.5-flash` 模型别名更新为使用 `gemini-1.5-flash-002`。

    *   `top_k` 参数变更：`gemini-1.5-flash-002` 模型支持 1 到 41（不含）之间的 `top_k` 值。大于 40 的值将被改为 40。


## 2024 年 11 月 14 日  

**模型更新：**

*   发布了 `gemini-exp-1114`，这是一个强大的实验性 Gemini API 模型。

## 2024 年 11 月 8 日  

**API 更新：**

*   在 OpenAI 库 / REST API 中新增了[对 Gemini 的支持](/docs/openai)。

## 2024 年 10 月 31 日  

**API 更新：**

*   新增了[对使用 Google 搜索接地的支持](/docs/google-search)。

## 2024 年 10 月 3 日  

**模型更新：**

*   发布了 `gemini-1.5-flash-8b-001`，这是我们最小的 Gemini API 模型的稳定版本。

## 2024 年 9 月 24 日  

**模型更新：**

*   发布了 `gemini-1.5-pro-002` 和 `gemini-1.5-flash-002`，这是 Gemini 1.5 Pro 和 1.5 Flash 的两个新稳定版本，已正式可用。

*   将 `gemini-1.5-pro-latest` 模型代码更新为使用 `gemini-1.5-pro-002`，将 `gemini-1.5-flash-latest` 模型代码更新为使用 `gemini-1.5-flash-002`。

*   发布了 `gemini-1.5-flash-8b-exp-0924`，以替代 `gemini-1.5-flash-8b-exp-0827`。

*   为 Gemini API 和 AI Studio 发布了[公民诚信安全过滤器](/docs/safety-settings#safety-filters)。

*   在 Python 和 NodeJS 中为 Gemini 1.5 Pro 和 1.5 Flash 新增了两个参数的支持：[`frequencyPenalty`](/api-reference/generate-content/generate-content#request-body) 和 [`presencePenalty`](/api-reference/generate-content/generate-content#request-body)。


## 2024 年 9 月 19 日  

**AI Studio 更新：**

*   为模型响应添加了点赞和点踩按钮，使用户可以对响应质量提供反馈。

**API 更新：**

*   新增了对 Google Cloud 赠金的支持，赠金现在可用于抵扣 Gemini API 用量。

## 2024 年 9 月 17 日  

**AI Studio 更新：**

*   添加了 **Open in Colab** 按钮，可将提示词（以及运行它的代码）导出到 Colab 笔记本。该功能尚不支持带工具的提示（JSON 模式、函数调用或代码执行）。

## 2024 年 9 月 13 日  

**AI Studio 更新：**

*   新增了对比较模式的支持，可让您跨模型和提示词比较响应，找到最适合您用例的选项。

## 2024 年 8 月 30 日  

**模型更新：**

*   Gemini 1.5 Flash 支持[通过模型配置提供 JSON 架构](/docs/structured-output)。

## 2024 年 8 月 27 日  

**模型更新：**

*   发布了以下[实验性模型](/docs/models)：

    *   `gemini-1.5-pro-exp-0827`
    *   `gemini-1.5-flash-exp-0827`
    *   `gemini-1.5-flash-8b-exp-0827`


## 2024 年 8 月 9 日  

**API 更新：**

*   新增了对 [PDF 处理](/docs/document-processing)的支持。

## 2024 年 8 月 5 日  

**模型更新：**

*   为 Gemini 1.5 Flash 发布了微调支持。

## 2024 年 8 月 1 日  

**模型更新：**

*   发布了 `gemini-1.5-pro-exp-0801`，这是 [Gemini 1.5 Pro](/docs/models) 的新实验性版本。

## 2024 年 7 月 12 日  

**模型更新：**

*   从 Google AI 服务和工具中移除了对 Gemini 1.0 Pro Vision 的支持。

## 2024 年 6 月 27 日  

**模型更新：**

*   Gemini 1.5 Pro 的 200 万上下文窗口正式可用。

**API 更新：**

*   新增了对[代码执行](/docs/code-execution)的支持。

## 2024 年 6 月 18 日  

**API 更新：**

*   新增了对[上下文缓存](/docs/caching)的支持。

## 2024 年 6 月 12 日  

**模型更新：**

*   Gemini 1.0 Pro Vision 已弃用。

## 2024 年 5 月 23 日  

**模型更新：**

*   [Gemini 1.5 Pro](/docs/models)（`gemini-1.5-pro-001`）正式可用（GA）。

*   [Gemini 1.5 Flash](/docs/models)（`gemini-1.5-flash-001`）正式可用（GA）。


## 2024 年 5 月 14 日  

**API 更新：**

*   为 Gemini 1.5 Pro 引入了 200 万上下文窗口（等候名单）。

*   为 Gemini 1.0 Pro 引入了按需付费[计费](/docs/billing)，Gemini 1.5 Pro 和 Gemini 1.5 Flash 的计费即将推出。

*   为即将推出的 Gemini 1.5 Pro 付费层级引入了更高的速率限制。

*   为 [File API](/api-reference/files) 新增了内置视频支持。

*   为 [File API](/api-reference/files) 新增了纯文本支持。

*   新增了对并行函数调用的支持，可一次返回多个调用。


## 2024 年 5 月 10 日  

**模型更新：**

*   发布了 [Gemini 1.5 Flash](/docs/models)（`gemini-1.5-flash-latest`）预览版。

## 2024 年 4 月 9 日  

**模型更新：**

*   发布了 [Gemini 1.5 Pro](/docs/models)（`gemini-1.5-pro-latest`）预览版。

*   发布了新的文本嵌入模型 `text-embeddings-004`，支持 768 以下的[弹性嵌入](/docs/embeddings)尺寸。


**API 更新：**

*   发布了 [File API](/api-reference/files)，用于临时存储媒体文件以供提示使用。

*   新增了对使用文本、图像和音频数据进行提示的支持，也称为*多模态*提示。了解更多信息，请参阅[使用媒体进行提示](/docs/files#prompt-guide)。

*   发布了 Beta 版的[系统指令](/docs/text-generation)。

*   新增了[函数调用模式](/docs/function-calling#function_calling_modes)，用于定义函数调用的执行行为。

*   新增了对 `response_mime_type` 配置选项的支持，可让您请求 [JSON 格式](/api-reference/generate-content/generate-content#request-body)的响应。


## 2024 年 3 月 19 日  

**模型更新：**

*   新增了对[在 Google AI Studio 中或使用 Gemini API 调优 Gemini 1.0 Pro](https://developers.googleblog.com/en/tune-gemini-pro-in-google-ai-studio-or-with-the-gemini-api/) 的支持。

## 2023 年 12 月 13 日  

**模型更新：**

*   gemini-pro：适用于各种任务的新文本模型。在能力与效率之间取得平衡。

*   gemini-pro-vision：适用于各种任务的新多模态模型。在能力与效率之间取得平衡。

*   embedding-001：新的嵌入模型。

*   aqa：一个新的经过专门调优的模型，经过训练可使用文本段落为生成的答案提供接地来回答问题。


详情请参阅 [Gemini 模型](/docs/models)。

**API 版本更新：**

*   v1：稳定的 API 渠道。
*   v1beta：Beta 渠道。该渠道包含可能仍在开发中的功能。

详情请参阅 [API 版本主题](/api-reference/api-versions)。

**API 更新：**

*   `GenerateContent` 是用于对话和文本的单一统一端点。

*   可通过 `StreamGenerateContent` 方法进行流式输出。

*   多模态能力：图像是新增支持的模态

*   新的 Beta 功能：

    *   [函数调用](/docs/function-calling)
    *   Semantic Retriever
    *   带归属的问答（AQA）

*   更新了候选数量：Gemini 模型仅返回 1 个候选。

*   不同的安全设置和 SafetyRating 类别。详情请参阅[安全设置](/docs/safety-settings)。

*   Gemini 模型尚不支持调优模型（进行中）。
