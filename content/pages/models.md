---
title: 全部模型
description: Gemini API 可用模型的完整清单：Gemini 4、Gemini 3、Gemini 2.5 系列，以及音频、生成式媒体、音乐、工具与专用任务模型和模型版本命名规则。
updated: 2026-12-11
---

不确定从哪里开始？请阅读[选择模型](/docs/choosing-a-model)，比较各 Gemini 模型的推理深度、速度与成本，或查看[最新 Gemini 模型](/docs/latest-model)。

## Gemini 4


:::cards
- [Gemini 4 Carbon](#) — 我们最强的推理模型，为复杂软件工程、多模态知识工作、科学推理与网络安全防护而构建。
- [Gemini 4 Neon](#) — 前沿级别的智能，可在复杂软件工程、知识工作与科学工作流中快速完成端到端任务。
- [Gemini 4 Hydrogen](#) — 把前沿智能带给所有人，为日常编码与智能体工作流提供速度与效率。
- [Gemini 4 Live](#) — 实时多模态音频模型，默认响应快速，可选可配置的思考级别，拥有 2,000 多种富有表现力的音色，并支持 Proactive Video。
- [Gemini 4 Live Translate](#) — 覆盖 70 多种语言的实时语音到语音翻译，能在两秒内开始，支持即时音色复刻或 2,000 多种预设音色。
:::


## 全部 Gemini 4 模型


:::warning
`gemini-4-argon` 已[弃用](/docs/deprecations#gemini-4-models)。自 2026 年 12 月 15 日起，它将无法在 Google AI Studio 中选择。对 `gemini-4-argon` 的 API 请求会自动路由到 [`gemini-4-carbon`](/docs/models/gemini-4-carbon)，并按 [Gemini 4 Carbon 的价格](/docs/pricing#gemini-4-carbon)计费。请把模型字符串更新为 `gemini-4-carbon`，或使用 [`gemini-4-neon`](/docs/models/gemini-4-neon) 以获得更快的响应。请在 2026 年 12 月 15 日之前阅读 [Gemini 4 Carbon 迁移指南](/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon)或 [Gemini 4 Neon 迁移指南](/docs/whats-new-gemini-4-neon#migrate-from-gemini-4)。
:::


| 模型 | 端点 |
| --- | --- |
| [Gemini 4 Carbon](/docs/models/gemini-4-carbon) | `gemini-4-carbon` |
| [Gemini 4 Neon](/docs/models/gemini-4-neon) | `gemini-4-neon` |
| [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen) | `gemini-4-hydrogen` |
| [Gemini 4 Argon](/docs/models/gemini-4-argon)（已弃用） | `gemini-4-argon` |
| [Gemini 4 Live](/docs/models/gemini-4-live)（仅 Live API / WebSocket） | `gemini-4-live` |
| [Gemini 4 Live Translate](/docs/models/gemini-4-live-translate)（仅 Live API / WebSocket；音频输入） | `gemini-4-live-translate` |


## Gemini 3


:::cards
- [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash) — 我们的上一代 Flash 模型，适用于软件工程、自主智能体与复杂企业工作流。
- [Gemini 3.8 Live](/docs/models/gemini-3.8-live) — 上一代 Live API 模型，用于低延迟语音智能体体验。
- [Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking) — 上一代 Live API 模型，带后台推理能力，用于语音交互。
- [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts) — 旗舰级创意文本转语音模型，提供录音棚级别的音色保真度、富有表现力的演绎、音色设计与音色复刻。
- [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts) — 快速、经济的文本转语音模型，适用于大批量生产、实时语音智能体级联以及音色复刻。
- [Gemini 3.6 Flash](/docs/models/gemini-3.6-flash) — 我们的上一代 Flash 模型，在通用智能体任务与日常任务中兼顾速度与多模态能力。
- [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite) — 我们最快、最具成本效益的 3.5 模型，适合高吞吐量执行。
- [Gemini 3.1 Flash-Lite](/docs/models/gemini-3.1-flash-lite) — 前沿级性能，以极低的成本媲美更大的模型。
- [Nano Banana 3](/docs/models/gemini-nano-banana-3) — 图像生成与编辑模型，支持原生 Alpha 透明、图层分解与对象分割，涵盖 1K、2K、4K 与 8K 分辨率。
- [Nano Banana 2.1](/docs/models/gemini-nano-banana-2.1) — 高效图像生成与编辑模型，视觉质量、文字排版与多轮一致性均有提升。
- [Nano Banana 2](/docs/models/gemini-3.1-flash-image) — 强大而高效的图像生成与编辑能力，针对速度与大批量场景优化。
- [Nano Banana 2 Lite](/docs/models/gemini-3.1-flash-lite-image) — 超低延迟且高性价比的图像生成与编辑，面向大批量交互场景。
- [Nano Banana Pro](/docs/models/gemini-3-pro-image) — 最先进的图像生成与编辑模型，用于高度贴合上下文的原生图像创作。
- [Gemini Transcribe 1](/docs/models/gemini-transcribe-1) — 面向最长 8 小时录音的语音转文本模型，支持词级时间戳、说话人分离、1,000 词的自定义词汇表以及 Smart 转写。
- [Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1) — Live API 上的低延迟实时流式语音转文本模型，支持 8 kHz 电话音频、自定义词汇表与 Smart 转写。
- [Gemini 3.5 Transcribe](/docs/models/gemini-3.5-transcribe) — 上一代语音转文本模型。我们建议升级到 Gemini Transcribe 1 或 Gemini Transcribe Live 1。
- [Gemini Omni Flash](/docs/models/gemini-omni-flash) — 生成并编辑最长 15 秒、带原生音频的视频，支持关键帧插值与视频延长，以及角色一致性。
- [Genie 4](/docs/models/genie-4) — 通过 WebRTC 与 WebSocket 流式传输实时、可操控的 24 fps 交互式世界，并带有同步的 48 kHz 立体声音频。
- [Gemini 3 Flash](/docs/models/gemini-3-flash-preview) — 前沿级性能，以极低的成本媲美更大的模型。
- [Gemini 3.5 Live Translate](/docs/models/gemini-3.5-live-translate-preview) — 上一代实时语音到语音翻译模型。我们建议升级到 Gemini 4 Live Translate。
- [Gemini 3.1 Flash Live](/docs/models/gemini-3.1-flash-live-preview) — 旧版 Live API 预览模型。我们建议升级到 Gemini 4 Live。
- [Gemini 3.1 Flash TTS](/docs/models/gemini-3.1-flash-tts-preview) — 旧版 TTS 预览模型。我们建议升级到 Gemini 3.8 Flash TTS 或 Gemini 3.8 Flash-Lite TTS。
:::


## 全部 Gemini 3 模型


| 模型 | 端点 |
| --- | --- |
| [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash) | `gemini-3.8-flash` |
| [Gemini 3.8 Live](/docs/models/gemini-3.8-live) | `gemini-3.8-live` |
| [Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking) | `gemini-3.8-live-extended-thinking` |
| [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts) | `gemini-3.8-flash-tts` |
| [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts) | `gemini-3.8-flash-lite-tts` |
| [Gemini 3.6 Flash](/docs/models/gemini-3.6-flash) | `gemini-3.6-flash` |
| [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite) | `gemini-3.5-flash-lite` |
| [Gemini 3.1 Flash-Lite](/docs/models/gemini-3.1-flash-lite) | `gemini-3.1-flash-lite` |
| [Nano Banana 3](/docs/models/gemini-nano-banana-3) | `gemini-nano-banana-3` |
| [Nano Banana 2.1](/docs/models/gemini-nano-banana-2.1) | `gemini-nano-banana-2.1` |
| [Nano Banana 2](/docs/models/gemini-3.1-flash-image) | `gemini-3.1-flash-image` |
| [Nano Banana 2 Lite](/docs/models/gemini-3.1-flash-lite-image) | `gemini-3.1-flash-lite-image` |
| [Nano Banana Pro](/docs/models/gemini-3-pro-image) | `gemini-3-pro-image` |
| [Gemini 3.5 Transcribe](/docs/models/gemini-3.5-transcribe) | `gemini-3.5-transcribe` `gemini-3.5-transcribe-live` |
| [Gemini Omni Flash](/docs/models/gemini-omni-flash) | `gemini-omni-1.2-flash` |
| [Gemini 3.1 Pro](/docs/models/gemini-3.1-pro-preview) | `gemini-3.1-pro-preview` |
| [Gemini 3 Flash](/docs/models/gemini-3-flash-preview) | `gemini-3-flash-preview` |
| [Gemini 3.5 Live Translate](/docs/models/gemini-3.5-live-translate-preview) | `gemini-3.5-live-translate-preview` |
| [Gemini 3.1 Flash Live](/docs/models/gemini-3.1-flash-live-preview) | `gemini-3.1-flash-live-preview` |
| [Gemini 3.1 Flash TTS](/docs/models/gemini-3.1-flash-tts-preview) | `gemini-3.1-flash-tts-preview` |


## Gemini 2.5 Flash


:::warning
 `gemini-2.5-flash` 已[弃用](/docs/deprecations#gemini-2.5-flash-models)，且无法再在 Google AI Studio 中选择。对 `gemini-2.5-flash` 的 API 请求会自动路由到其替代模型 [`gemini-3.5-flash-lite`](/docs/models/gemini-3.5-flash-lite)。请把模型字符串更新为 `gemini-3.5-flash-lite`，并阅读 [Gemini 3.5 Flash-Lite 迁移指南](/docs/whats-new-gemini-3.6#migrate-to-gemini-3-5-flash-lite)。
:::


| 模型 | 说明 | 端点 |
| --- | --- | --- |
| [Nano Banana](/docs/models/gemini-2.5-flash-image) | 最先进的原生图像生成与编辑，专为快速、创意的工作流而设计。 | `gemini-2.5-flash-image` |
| [Gemini 2.5 Flash Live](/docs/models/gemini-2.5-flash-native-audio-preview-12-2025) | 面向实时对话智能体优化，支持亚秒级的原生音频流。 | `gemini-2.5-flash-native-audio-preview-12-2025` |
| [Gemini 2.5 Flash TTS](/docs/models/gemini-2.5-flash-preview-tts) | 可控的文本转语音音频生成，可精细控制风格与节奏。 | `gemini-2.5-flash-preview-tts` |


## Gemini 2.5 Flash-Lite


:::note
 为确保所有人都能获得可靠的性能，我们正把 2.5 模型的访问权限限制在过去曾积极使用过这些模型的用户范围内。`gemini-2.5-flash-lite` 并未弃用，并会在另行通知之前继续通过 API 提供服务。对于任何新项目，请使用我们的最新模型：Gemini 4 Hydrogen 或 3.5 Flash-Lite。这有助于我们为持续的旧版工作流与新应用维持足够的容量。
:::


| 模型 | 说明 | 端点 |
| --- | --- | --- |
| [Gemini 2.5 Flash-Lite](/docs/models/gemini-2.5-flash-lite) | 2.5 系列中最快、最经济实惠的多模态模型。 | `gemini-2.5-flash-lite` |


## Gemini 2.5 Pro


:::warning
 `gemini-2.5-pro` 已[弃用](/docs/deprecations#gemini-2.5-pro-models)，且无法再在 Google AI Studio 中选择。对 `gemini-2.5-pro` 的 API 请求会自动路由到其替代模型 [`gemini-3.8-flash`](/docs/models/gemini-3.8-flash)。请把模型字符串更新为 `gemini-3.8-flash`，并阅读 [Gemini 3.8 Flash 迁移指南](/docs/whats-new-gemini-3.8#migrate-to-gemini-3-8-flash)。
:::


| 模型 | 说明 | 端点 |
| --- | --- | --- |
| [Gemini 2.5 Pro TTS](/docs/models/gemini-2.5-pro-preview-tts) | 高保真语音合成，针对播客、有声书等结构化工作流的质量进行优化。 | `gemini-2.5-pro-preview-tts` |


## 音频模型

*本节包含所有音频模型，其中包括可能已在其他小节中列出的模型*


| 模型 | 说明 | 端点 |
| --- | --- | --- |
| [Gemini 4 Live](/docs/models/gemini-4-live) | 统一的实时多模态音频模型，默认响应快速，可配置思考级别，拥有 2,000 多种富有表现力的音色，并支持 Proactive Video。**仅 Live API（WebSocket）**（`BidiGenerateContent`；不支持 `generateContent` 或 Interactions API）。 | `gemini-4-live` |
| [Gemini 4 Live Translate](/docs/models/gemini-4-live-translate) | 覆盖 70 多种语言的实时语音到语音翻译，能在两秒内开始，支持即时音色复刻或 2,000 多种预设音色。**仅 Live API（WebSocket）**（`BidiGenerateContent`）且**仅支持音频输入**；不支持 `generateContent` 或 Interactions API。 | `gemini-4-live-translate` |
| [Gemini Transcribe 1](/docs/models/gemini-transcribe-1) | 面向最长 8 小时录音的语音转文本模型，支持词级时间戳、8 人说话人分离、1,000 词的自定义词汇表，以及覆盖多达 93 种语言的 Smart 转写。 | `gemini-transcribe-1` |
| [Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1) | Live API 上的低延迟流式语音转文本模型，支持 8 kHz 与 16 kHz PCM 音频、1,000 词的自定义词汇表，以及覆盖 88 种语言的 Smart 转写。 | `gemini-transcribe-live-1` |
| [Gemini 3.8 Live](/docs/models/gemini-3.8-live) | 上一代 Live API 模型，用于低延迟语音智能体体验。我们建议升级到 Gemini 4 Live。 | `gemini-3.8-live` |
| [Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking) | 上一代 Live API 模型，带后台推理能力，用于语音交互。我们建议升级到 Gemini 4 Live。 | `gemini-3.8-live-extended-thinking` |
| [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts) | 旗舰级创意文本转语音模型，提供录音棚级别的音色保真度、富有表现力的演绎，并覆盖 130 种语言的地区方言。 | `gemini-3.8-flash-tts` |
| [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts) | 快速、经济的文本转语音模型，面向覆盖 101 种语言的高吞吐量生产工作负载。 | `gemini-3.8-flash-lite-tts` |
| [Gemini 3.1 Flash Live](/docs/models/gemini-3.1-flash-live-preview) | 旧版音频到音频预览模型。我们建议升级到 Gemini 4 Live。 | `gemini-3.1-flash-live-preview` |
| [Gemini 3.1 Flash TTS](/docs/models/gemini-3.1-flash-tts-preview) | 旧版文本转语音预览模型。我们建议升级到 Gemini 3.8 Flash TTS 或 Gemini 3.8 Flash-Lite TTS。 | `gemini-3.1-flash-tts-preview` |
| [Gemini 2.5 Flash Live](/docs/models/gemini-2.5-flash-native-audio-preview-12-2025) | 我们的旗舰 Live API 模型，用于低延迟、双向的语音与视频智能体，具备原生音频推理能力。 | `gemini-2.5-flash-native-audio-preview-12-2025` |
| [Gemini 2.5 Flash TTS](/docs/models/gemini-2.5-flash-preview-tts) | 快速且可控的文本转语音，适用于低延迟、高性价比的应用与实时助手。 | `gemini-2.5-flash-preview-tts` |
| [Gemini 2.5 Pro TTS](/docs/models/gemini-2.5-pro-preview-tts) | 高保真语音合成，针对播客、有声书等结构化工作流的质量进行优化。 | `gemini-2.5-pro-preview-tts` |


## 生成式媒体模型

*本节包含所有生成式媒体模型，其中包括可能已在其他小节中列出的模型*


| 模型 | 说明 | 端点 |
| --- | --- | --- |
| [Nano Banana 3](/docs/models/gemini-nano-banana-3) | 图像生成与编辑模型，支持原生 Alpha 透明、图层分解与对象分割，涵盖 1K、2K、4K 与 8K 分辨率。 | `gemini-nano-banana-3` |
| [Nano Banana 2.1](/docs/models/gemini-nano-banana-2.1) | 高效的图像生成与编辑模型，视觉质量、文字排版与多轮一致性均有提升。 | `gemini-nano-banana-2.1` |
| [Nano Banana 2](/docs/models/gemini-3.1-flash-image) | 生产规模的高效视觉创作，融合 Gemini 3 系列的智能与极快的生成速度。 | `gemini-3.1-flash-image` |
| [Nano Banana 2 Lite](/docs/models/gemini-3.1-flash-lite-image) | 我们最快、最便宜的 Gemini 图像模型，专为速度与成本是首要运营约束的场景而设计。未针对多参考输入或多轮连续编辑进行优化。 | `gemini-3.1-flash-lite-image` |
| [Nano Banana Pro](/docs/models/gemini-3-pro-image) | 带有推理内核的专业设计引擎，可产出录音棚质量的 4K 视觉、复杂布局与精准文字渲染。 | `gemini-3-pro-image` |
| [Genie 4](/docs/models/genie-4) | 实时交互式世界生成，通过 WebRTC 与 WebSocket 流式传输 24 fps 的 16:9 视频，并带有同步的 48 kHz 立体声音频。 | `genie-4` |
| [Gemini Omni Flash](/docs/models/gemini-omni-flash) | 快速的视频生成与编辑，最长 15 秒，带原生音频、关键帧插值与视频延长。 | `gemini-omni-1.2-flash` |
| [Nano Banana](/docs/models/gemini-2.5-flash-image) | 最先进的原生图像生成与编辑，专为快速、创意的工作流而设计。 | `gemini-2.5-flash-image` |
| Imagen 4（已停止服务） | 文本转图像模型，提供快速与超快生成（已停止服务）。 | `imagen-4.0-generate` |


## 音乐生成模型

*本节包含所有音乐生成模型，其中包括可能已在其他小节中列出的模型*


:::warning
`lyria-realtime-exp` 与 [Live Music API](/api-reference/live-music)（`BidiGenerateMusic` 端点）已[弃用](/docs/deprecations#lyria-preview-models)，并将于 2026 年 12 月 15 日停止服务。自该日起，`lyria-realtime-exp` 将无法在 Gemini API 或 Google AI Studio 中使用。对 `lyria-realtime-exp` 的 API 请求将失败，且不会自动改路由。

请在 2026 年 12 月 15 日之前移除或停用对 `lyria-realtime-exp` 与 Live Music API 的调用。对于非实时的音乐生成，请使用 [`lyria-3.5`](/docs/models/lyria-3.5) 或 [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) 模型。参见[使用 Lyria 3.5 生成音乐](/docs/music-generation)。
:::


| 模型 | 说明 | 端点 |
| --- | --- | --- |
| [Lyria 3.5](/docs/models/lyria-3.5) | 我们的旗舰音乐生成模型，针对具备复杂结构连贯性的完整歌曲进行优化。 | `lyria-3.5` |
| [Lyria 3 Clip](/docs/models/lyria-3-clip-preview) | 针对生成最长 30 秒的短音乐片段、循环段与预览进行优化。 | `lyria-3-clip-preview` |
| [Lyria 3 Pro](/docs/models/lyria-3-pro-preview) | 上一代用于完整歌曲的音乐生成模型。 | `lyria-3-pro-preview` |
| [Lyria RealTime](/docs/models/lyria-realtime-exp)（已弃用） | 已弃用的实验性实时流式音乐生成模型。该模型将于 2026 年 12 月 15 日停止服务，且不会自动改路由。 | `lyria-realtime-exp` |


## 工具与智能体模型


| 模型 | 说明 | 端点 |
| --- | --- | --- |
| [Gemini Deep Research](/docs/models/deep-research-preview-04-2026) | 智能体化模型，能够自主规划并执行跨数百个来源的多步骤研究，产出带引用的交互式报告。 | `deep-research-preview-04-2026` |
| [Gemini Deep Research Max](/docs/models/deep-research-max-preview-04-2026) | 最大程度的全面性，用于跨数百个来源自动收集并综合上下文。 | `deep-research-max-preview-04-2026` |
| [Antigravity Agent](/docs/models/antigravity-preview-09-2026) | 通用托管智能体，可在安全隔离的 Linux 沙箱内自主规划、推理、运行代码、管理文件并浏览网页。 | `antigravity-preview-09-2026` |


## 专用任务模型


| 模型 | 说明 | 端点 |
| --- | --- | --- |
| [Gemini Decision 1](/docs/models/gemini-decision-1) | 通过 [Decisions API](/docs/decisions-api) 以零输出 tokens 快速给出经过校准的多模态是/否、选择与评分决策。 | `gemini-decision-1` |
| [Gemini Embedding 2](/docs/models/gemini-embedding-2) | 我们的首个多模态嵌入模型，把文本、图像、视频、音频与 PDF 映射到统一的嵌入空间，用于高级语义搜索与 RAG 系统。 | `gemini-embedding-2` |
| [Gemini Embedding](/docs/models/gemini-embedding-001) | 高维向量表示，用于高级语义搜索、文本分类与 RAG 系统。 | `gemini-embedding-001` |
| [Gemini Robotics ER 2](/docs/robotics-overview) | 具身推理模型，为机器人任务提供高级视频理解、空间推理、多步骤工具编排与多机器人协作。 | `gemini-robotics-er-2-preview` |


## 旧版模型


:::warning
 这些模型已[弃用](/docs/deprecations)，即将停止服务；请迁移到更新的模型，以免服务中断。
:::


| 模型 | 说明 | 端点 |
| --- | --- | --- |
| [Gemini Robotics ER 1.6](/docs/models/gemini-robotics-er-1.6-preview)（已停止服务） | 高级具身推理模型，能够理解物理空间并为机器人智能体规划多步骤任务，具备仪表读数、改进的空间与物理推理等新能力。 | `gemini-robotics-er-1.6-preview` |
| [Computer Use](/docs/models/gemini-2.5-computer-use-preview-10-2025)（已停止服务） | 专用模型，可以"看到"数字屏幕并执行点击、输入、导航等 UI 动作，以自动化复杂的浏览器任务。 | `gemini-2.5-computer-use-preview-10-2025` |
| [Gemini 2.0 Flash](/docs/models/gemini-2.0-flash)（已停止服务） | 我们的第二代主力模型，具备新一代特性与改进的能力，包括更快的速度、原生工具使用以及 100 万 token 的上下文窗口。 | `gemini-2.0-flash` |
| [Gemini 2.0 Flash-Lite](/docs/models/gemini-2.0-flash-lite)（已停止服务） | 我们最快的第二代模型，针对成本效率与低延迟优化。 | `gemini-2.0-flash-lite` |
| [Gemini 3.1 Flash-Lite Preview](/docs/models/gemini-3.1-flash-lite-preview)（已停止服务） | 我们最具成本效益的多模态模型，为高频轻量任务提供最快的性能。 | `gemini-3.1-flash-lite-preview` |
| [Gemini 3 Pro Preview](/docs/models/gemini-3-pro-preview)（已停止服务） | 我们最先进的推理模型，具备高级多模态理解能力。 | `gemini-3-pro-preview` |


## 模型版本命名模式

Gemini 模型提供*稳定版*（stable）、*预览版*（preview）、*最新版*（latest）或*实验版*（experimental）四种版本。


:::note
 注意：以下列表指的是截至 2025 年 9 月的模型字符串命名约定。早于此发布的模型可能采用不同的命名约定。如果你使用的是较旧的模型，请参考具体的模型字符串。
:::


### 稳定版

指向某个特定的稳定模型。稳定模型通常不会变化。大多数生产应用应使用特定的稳定模型。

例如：`gemini-3.6-flash`。

### 预览版

指向可用于生产的预览模型。预览模型通常会启用计费，可能带有更严格的速率限制，并会提前至少 2 周通知弃用。

例如：`gemini-2.5-flash-preview-09-2025`。

### 最新版

指向某个特定模型变体的最新发布版本。它可能是稳定版、预览版或实验版。每次发布某个模型变体的新版本时，该别名都会被热切换。在更新 latest 背后的版本之前，我们会通过电子邮件提供**提前 2 周的通知**。

例如：`gemini-flash-latest`。

### 实验版

指向实验性模型，通常不适合生产使用，并带有更严格的速率限制。我们发布实验性模型，是为了收集反馈并快速把最新更新交到开发者手中。

实验性模型并不稳定，其端点可用性也可能发生变化。

## 模型弃用

有关模型弃用的信息，请访问 [Gemini 弃用](/docs/deprecations)页面。
