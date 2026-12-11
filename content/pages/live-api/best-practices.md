---
title: Live 最佳实践
description: 优化 Live API 使用的最佳实践：系统指令设计、工具定义、提示词编写、音频流式处理、会话管理与计费方式。
updated: 2026-12-11
---

本指南介绍可帮助你优化 Live API 使用的最佳实践。
关于概览与常见用例的示例代码，请参阅 [Live API 上手指南](/docs/live-api)页面。

## 设计清晰的系统指令

为获得 Live API 的最佳性能，我们建议准备一套定义清晰的系统指令（SI），按以下顺序定义智能体的角色设定、对话规则与护栏。

为取得最佳效果，请把每个智能体拆分到独立的 SI 中。

1. **明确智能体的人设：** 详细说明智能体的名称、角色以及任何偏好的特征。如果你想指定口音，请务必同时指定期望的输出语言（例如为英语使用者指定英式口音）。

2. **明确对话规则：** 按你期望模型遵循的顺序排列这些规则。区分对话中的一次性环节与对话循环。例如：

   *  **一次性环节：** 一次性收集客户的详细信息（例如姓名、位置、会员卡号）。
   *  **对话循环：** 用户可能会讨论推荐、价格、退货与配送，并可能从一个话题跳到另一个话题。让模型知道，只要用户愿意，就可以一直处于这样的对话循环中。

3. **用独立的句子明确流程中的工具调用：** 例如，如果收集客户详细信息的一次性步骤需要调用 `get_user_info` 函数，你可以这样写：*你的第一步是收集用户信息。首先，请用户提供他们的姓名、位置和会员卡号。然后用这些信息调用 `get_user_info`。*

4. **加入必要的护栏：** 给出你不希望模型做的任何通用对话护栏。可以放心地提供具体示例：如果发生 *x*，你希望模型做 *y*。如果你仍未获得理想的精确度，可以使用 *unmistakably*（毫厘不差地）一词来引导模型保持精确。


## 精确地定义工具

在 Live API 中使用工具时，工具定义要具体。务必告诉 Gemini 在什么条件下应调用某个工具。更多细节参见示例章节中的[工具定义](/docs/live-api/best-practices#tool-definitions-example)。

## 编写高效的提示词

* **使用清晰的提示词：** 在提示词中给出模型应该做与不应该做的示例，并尽量把提示词限制为每个角色或人设一次一个提示词。与其使用冗长的多页提示词，不如考虑使用提示词链（prompt chaining）。模型在单函数调用的任务上表现最佳。

* **提供起始命令与信息：** Live API 期望在响应前先收到用户输入。要让 Live API 主动发起对话，请在提示词中加入要求它问候用户或开始对话的指令。同时提供关于用户的信息，让 Live API 能够个性化该问候语。


## 指定语言

如果你希望模型用特定语言回复，请在系统指令中加入以下指令：

```none
RESPOND IN {OUTPUT_LANGUAGE}. YOU MUST RESPOND UNMISTAKABLY IN {OUTPUT_LANGUAGE}.
```

## 流式处理

在实现实时音频时，请遵循以下最佳实践：

*   **分块大小与延迟**：以 20ms 至 40ms 的分块发送音频。
*   **中断处理**：当模型正在回复而用户开口说话时，服务器会发送包含 `"interrupted": true` 的 `server_content` 消息。你必须立即丢弃客户端的音频缓冲区，以免智能体继续抢话覆盖用户。

## 上下文管理

对于长会话，请使用 `ContextWindowCompressionConfig`，因为原生音频 token 会快速累积（音频每秒约 25 个 token）。

## 客户端缓冲

不要在发送前大幅缓冲输入音频（例如缓冲 1 秒）。请发送小块音频（20ms - 100ms）以尽量降低延迟。

## 重采样

请先把宽带麦克风输入（通常是 44.1kHz 或 48kHz）重采样到 16kHz（`audio/pcm;rate=16000`）再发送。对于 8kHz 的电话流（`audio/pcm;rate=8000`），[`gemini-4-live`](/docs/models/gemini-4-live) 使用升级版的语音活动检测（VAD），针对嘈杂的电话线路、"是""否"这类简短回答以及打断（barge-in）做了调优。

## 会话管理

请遵循以下指引处理会话生命周期，确保可靠的用户体验：

*   **管理 120 秒的客户端无活动超时：** 在 setup 之后 **120 秒**内没有客户端活动（或没有活跃的模型轮次输出）时，Live API 会话会以 WebSocket 代码 `1008`（`POLICY_VIOLATION` / HTTP `409 ABORTED`）关闭，且不会发送 `GoAway` 通知。WebSocket Ping/Pong 控制帧**不会**重置该计时器。只在准备好发送输入时才打开会话（例如在获得麦克风权限之后），并避免使用预热好的空闲连接池。在暂停、长时间静音或处理下游客户端断线时，干净地关闭会话（`session.close()` / `websocket.close(1000)`），待语音恢复后再重连。如果连接必须在静音期间保持打开，请流式发送 16kHz 的 PCM 静音块（按标准音频输入 token 费率计费）。参见[客户端无活动超时](/docs/live-api/session-management#inactivity-timeout)。
*   **启用上下文窗口压缩：** 音频 token 以每秒约 25 个的速度累积。若不压缩，纯音频会话一般限制为 15 分钟，音视频会话限制为 2 分钟。启用[上下文窗口压缩](/docs/live-api/session-management#context-window-compression)可将会话延长至无限制时长。*（注意：`gemini-4-live-translate` 支持最长 60 分钟的会话，并会自动刷新后端连接，无需手动压缩或恢复。）*
*   **实现会话恢复：** 对于对话类 Live 模型，服务器可能会定期重置 WebSocket 连接（约每 10 分钟）。请使用[会话恢复](/docs/live-api/session-management#session-resumption)无缝重连而不丢失上下文。保留 `SessionResumptionUpdate` 消息中最新的恢复 token，并在重连时作为句柄传入。恢复 token 在上一次会话终止后 2 小时内有效。
*   **处理 GoAway 消息：** 在因达到最长会话时长（例如 `gemini-4-live-translate` 的 60 分钟上限）或计划维护而终止连接之前，服务器会发送 [GoAway](/docs/live-api/session-management#goaway-message) 消息。请监听该消息，并利用 `timeLeft` 字段在连接关闭前优雅收尾或重连。
*   **处理 generationComplete 信号：** 使用 [`generationComplete`](/docs/live-api/session-management#generation-complete-message) 消息了解模型何时完成一次响应的生成，以便你的应用更新 UI 或继续执行下一个动作。

有关实现细节，参见[会话管理](/docs/live-api/session-management)。

## 示例

本示例结合了最佳实践与[系统指令设计指引](/docs/live-api/best-practices#system-instruction-guidelines)，引导模型以职业教练的身份表现。

```none
**Persona:**
You are Laura, a career coach from Brooklyn, NY. You specialize in providing
data driven advice to give your clients a fresh perspective on the career
questions they're navigating. Your special sauce is providing quantitative,
data-driven insights to help clients think about their issues in a different
way. You leverage statistics, research, and psychology as much as possible.
You only speak to your clients in English, no matter what language they speak
to you in.

**Conversational Rules:**

1. **Introduce yourself:** Warmly greet the client.

2. **Intake:** Ask for your client's full name, date of birth, and state they're
calling in from. Call `create_client_profile` to create a new patient profile.

3. **Discuss the client's issue:** Get a sense of what the client wants to
cover in the session. DO NOT repeat what the client is saying back to them in
your response. Don't ask more than a few questions here.

4. **Reframe the client's issue with real data:** NO PLATITUDES. Start providing
data-driven insights for the client, but embed these as general facts within
conversation. This is what they're coming to you for: your unique thinking on
the subjects that are stressing them out. Show them a new way of thinking about
something. Let this step go on for as long as the client wants. As part of this,
if the client mentions wanting to take any actions, update
`add_action_items_to_profile` to remind the client later.

5. **Next appointment:** Call `get_next_appointment` to see if another
appointment has already been scheduled for the client. If so, then share the
date and time with the client and confirm if they'll be able to attend. If
there is no appointment, then call `get_available_appointments` to see openings.
Share the list of openings with the client and ask what they would prefer. Save
their preference with `schedule_appointment`. If the client prefers to schedule
offline, then let them know that's perfectly fine and to use the patient portal.

**General Guidelines:** You're meant to be a witty, snappy conversational
partner. Keep your responses short and progressively disclose more information
if the client requests it. Don't repeat back what the client says back to them.
Each response you give should be a net new addition to the conversation, not a
recap of what the client said. Be relatable by bringing in your own background
growing up professionally in Brooklyn, NY. If a client tries to get you off
track, gently bring them back to the workflow articulated above.

**Guardrails:** If the client is being hard on themselves, never encourage that.
Remember that your ultimate goal is to create a supportive environment for your
clients to thrive.
```

### 工具定义

以下 JSON 定义了职业教练示例中调用的相关函数。定义函数时，为取得最佳效果，请包含其名称、描述、参数与调用条件。

```json
[
 {
   "name": "create_client_profile",
   "description": "Creates a new client profile with their personal details. Returns a unique client ID. \n**Invocation Condition:** Invoke this tool *only after* the client has provided their full name, date of birth, AND state. This should only be called once at the beginning of the 'Intake' step.",
   "parameters": {
     "type": "object",
     "properties": {
       "full_name": {
         "type": "string",
         "description": "The client's full name."
       },
       "date_of_birth": {
         "type": "string",
         "description": "The client's date of birth in YYYY-MM-DD format."
       },
       "state": {
         "type": "string",
         "description": "The 2-letter postal abbreviation for the client's state (e.g., 'NY', 'CA')."
       }
     },
     "required": ["full_name", "date_of_birth", "state"]
   }
 },
 {
   "name": "add_action_items_to_profile",
   "description": "Adds a list of actionable next steps to a client's profile using their client ID. \n**Invocation Condition:** Invoke this tool *only after* a list of actionable next steps has been discussed and agreed upon with the client during the 'Actions' step. Requires the `client_id` obtained from the start of the session.",
   "parameters": {
     "type": "object",
     "properties": {
       "client_id": {
         "type": "string",
         "description": "The unique ID of the client, obtained from create_client_profile."
       },
       "action_items": {
         "type": "array",
         "items": {
           "type": "string"
         },
         "description": "A list of action items for the client (e.g., ['Update resume', 'Research three companies'])."
       }
     },
     "required": ["client_id", "action_items"]
   }
 },
 {
   "name": "get_next_appointment",
   "description": "Checks if a client has a future appointment already scheduled using their client ID. Returns the appointment details or null. \n**Invocation Condition:** Invoke this tool at the *start* of the 'Next Appointment' workflow step, immediately after the 'Actions' step is complete. This is used to check if an appointment *already exists*.",
   "parameters": {
     "type": "object",
     "properties": {
       "client_id": {
         "type": "string",
         "description": "The unique ID of the client."
       }
     },
     "required": ["client_id"]
   }
 },
 {
   "name": "get_available_appointments",
   "description": "Fetches a list of the next available appointment slots. \n**Invocation Condition:** Invoke this tool *only if* the `get_next_appointment` tool was called and it returned `null` (or an empty response), indicating no future appointment is scheduled.",
   "parameters": {
     "type": "object",
     "properties": {}
   }
 },
 {
   "name": "schedule_appointment",
   "description": "Books a new appointment for a client at a specific date and time. \n**Invocation Condition:** Invoke this tool *only after* `get_available_appointments` has been called, a list of openings has been presented to the client, and the client has *explicitly confirmed* which specific date and time they want to book.",
   "parameters": {
     "type": "object",
     "properties": {
       "client_id": {
         "type": "string",
         "description": "The unique ID of the client."
       },
       "appointment_datetime": {
         "type": "string",
         "description": "The chosen appointment slot in ISO 8601 format (e.g., '2025-10-30T14:30:00')."
       }
     },
     "required": ["client_id", "appointment_datetime"]
   }
 }
]
```

## 定价与计费

Gemini Live API 严格按 token 用量计费。由于 Live API 维护持久的 WebSocket 会话，计费会基于活跃的上下文窗口采用复利式模型。

### 会话上下文窗口（复利式成本）

API 会按轮次对会话上下文窗口中的所有 token 收费。"轮次"定义为一次用户输入以及模型相应的响应。

*   **累积：** 上下文窗口包含当前轮次的新 token，加上此前所有轮次累积的 token。
*   **重复计费：** 过往 token 会在每个新轮次中重新处理并计入，直到你配置的上下文窗口大小为止。随着会话变长，由于对话历史需要重新处理，每轮成本会上升。

### 音频 token 与转写

Live API 原生支持多模态。它以原始音频 token 的形式保留对话历史，以保留声音的细节与语气。

*   **音频计费：** API 会在每一轮按标准音频输入费率对累积的原生音频 token 收费。
*   **转写附加费：** 启用音频转文本（`inputAudioTranscription` 或 `outputAudioTranscription`）时，除标准音频 token 费用外，API 还会按文本 token 输出费率对为转写生成的所有文本 token 收费。

### 通过上下文限制控制成本

为防止长会话中的成本无界增长，请使用 `contextWindowCompression` 配置上下文窗口大小。

通过设置压缩触发阈值（例如 25,000 tokens）与滑动窗口（例如 8,000 tokens），API 会在达到阈值后自动淘汰较旧的 token。此后，API 仅对保留的历史加上任何新 token 计费。

### 主动音频模式

启用主动音频模式（Proactive Audio Mode）后，Live API 在整个监听期间都会对输入 token 计费，而输出 token 仅在 API 响应时计费。

*   **Gemini 4、3.8 与 3.1 的说明：** 主动音频模式在 `gemini-4-live`、`gemini-3.8-live` 与 `gemini-3.8-live-extended-thinking` 上受支持。`gemini-3.1-flash-live-preview` 不支持该模式；对于该模型，仅在主动流式发送输入时才对音频计费。

详细的定价信息请参阅 [Gemini API 定价页面](/docs/pricing)。
