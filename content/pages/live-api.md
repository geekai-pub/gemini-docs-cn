---
title: Live API 概览
description: 了解 Gemini Live API：低延迟的实时语音与视觉交互、典型用例、关键特性、技术规格与接入方式选择。
updated: 2026-12-11
---

Live API 让 Gemini 能够进行低延迟的实时语音与视觉交互。它处理连续的音频、图像和文本流，即时给出类似真人的语音回复，为用户带来自然的对话体验。

![](https://www.gstatic.com/cloud-cms/995b16822e9fa0e87694e97e1da60e42.png)

[在 AI Studio 中试用](https://aistudio.google.com/live?model=gemini-4-live)[从 GitHub 克隆示例](https://github.com/google-gemini/gemini-live-api-examples)[使用编码智能体技能](/docs/coding-agents)

## 使用场景

Live API 可用于为多种行业构建实时语音智能体，包括：

* **电商与零售：** 提供个性化推荐购物助手，以及解决客户问题的支持智能体。

* **游戏：** 可交互的非玩家角色（NPC）、游戏内帮助助手以及游戏内容的实时翻译。

* **新一代交互界面：** 机器人、智能眼镜和车辆中支持语音与视频的体验。

* **医疗健康：** 为患者提供支持与教育内容的健康陪伴助手。

* **金融服务：** 用于财富管理和投资指导的 AI 顾问。

* **教育：** 提供个性化教学与反馈的 AI 导师和学习伙伴。

* **翻译与本地化：** 对口语对话进行实时、低延迟的翻译，实现无缝的多语言沟通。

* **实时转写与字幕：** 用于实时字幕、会议转写、语音听写和客户通话记录的实时语音转文本流。


## 关键特性

Live API 提供了一整套全面的功能，用于构建健壮的语音智能体：

* [**多语言支持**](/docs/live-api/capabilities#supported-languages)：
  可用 70 种受支持的语言进行对话。

* [**打断（Barge-in）**](/docs/live-api/capabilities#interruptions)：
  用户可随时打断模型，获得更及时的互动。

* [**工具使用**](/docs/live-api/tools)：
  集成 function calling 和 Google 搜索等工具，实现动态交互。

* [**音频转写**](/docs/live-api/capabilities#audio-transcription)：
  同时提供用户输入与模型输出的文本转写。

* [**主动音频（Proactive audio）**](/docs/live-api/capabilities#proactive-audio)：
  让你控制模型在何时、在何种上下文中作出响应。

* [**情感对话（Affective dialog）**](/docs/live-api/capabilities#affective-dialog)：
  根据用户的表达方式调整回复的风格与语气。

* [**实时转写（Live Transcription）**](/docs/live-api/live-transcribe)：
  实时、连续的语音转文本流，支持自动语言检测与自定义词表。

* [**实时翻译（Live Translation）**](/docs/live-api/live-translate)：
  支持 70 多种语言的实时语音对语音翻译。


## 技术规格

下表列出了 Live API 的技术规格：


| 类别 | 详情 |
| --- | --- |
| 输入模态 | 音频（原始 16 位 PCM 音频，16kHz，小端序）、图像（JPEG，≤ 1FPS）、文本 |
| 输出模态 | 音频（原始 16 位 PCM 音频，24kHz，小端序） |
| 协议 | 有状态 WebSocket 连接（WSS） |


## 选择实现方式

接入 Live API 时，你需要在以下实现方式中选择一种：

- **服务器到服务器**：你的后端使用 [WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) 连接 Live API。通常由客户端把流数据（音频、视频、文本）发送到你的服务器，再由服务器转发给 Live API。

- **客户端到服务器**：你的前端代码使用 [WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) 直接连接 Live API 来传输数据，绕过你的后端。


:::note
注意：对于流式音频和视频，客户端到服务器方式通常性能更好，因为它无需先把媒体流发送到你的后端。这种方式的配置也更简单，你不需要实现一个从客户端到服务器、再从服务器到 API 转发数据的代理。不过，在生产环境中，为降低安全风险，我们建议使用[短期 token（ephemeral tokens）](/docs/live-api/ephemeral-tokens)而不是标准 API key。
:::


## 开始使用

请选择与你的开发环境相匹配的指南：


:::cards
- [GenAI SDK 教程](/docs/live-api/get-started-sdk) — 使用 GenAI SDK 连接 Gemini Live API，构建以 Python 为后端的实时多模态应用。
- [WebSocket 教程](/docs/live-api/get-started-websocket) — 使用 WebSockets 连接 Gemini Live API，构建以 JavaScript 为前端、使用短期 token 的实时多模态应用。
- [ADK 教程](https://google.github.io/adk-docs/streaming/) — 
:::


## 合作伙伴集成

为简化实时音频与视频应用的开发，你可以使用支持通过 WebRTC 或 WebSockets 访问 Gemini Live API 的第三方集成。


:::cards
- [LiveKit](https://docs.livekit.io/agents/models/realtime/plugins/gemini/) — 通过 LiveKit Agents 使用 Gemini Live API。
- [Pipecat by Daily](https://docs.pipecat.ai/guides/features/gemini-live) — 使用 Gemini Live 与 Pipecat 创建实时 AI 聊天机器人。
- [Fishjam by Software Mansion](https://docs.fishjam.io/tutorials/gemini-live-integration) — 使用 Fishjam 创建实时视频与音频流应用。
- [Vision Agents by Stream](https://visionagents.ai/integrations/gemini) — 使用 Vision Agents 构建实时语音与视频 AI 应用。
- [Voximplant](https://voximplant.com/products/gemini-client) — 通过 Voximplant 将呼入与呼出通话接入 Live API。
- [Agora](https://docs.agora.io/en/conversational-ai/models/mllm/gemini) — 使用 Agora 构建实时对话式 AI 应用。
- [Firebase AI SDK](https://firebase.google.com/docs/ai-logic/live-api?api=dev) — 使用 Firebase AI Logic 开始使用 Gemini Live API。
:::
