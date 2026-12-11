---
title: Live 会话管理
description: 了解 Live API 的会话生命周期、客户端无活动超时、上下文窗口压缩、会话恢复、GoAway 消息与会话中途更新指令等管理策略。
updated: 2026-12-11
---

在 Live API 中，会话（session）指的是一条持久连接，输入和输出都在这同一条连接上持续流式传输（进一步了解[其工作原理](/docs/live-api)）。这种独特的会话设计带来了低延迟并支持一些独特功能，但也会带来挑战，例如会话时长限制和提前终止。本指南介绍在使用 Live API 时可能出现的会话管理挑战及应对策略。

## 会话生命周期

在未启用压缩的情况下，一般的纯音频会话（例如 `gemini-4-live`）最长限制为 15 分钟，音视频会话最长限制为 2 分钟。超过这些限制会终止会话（因而也会终止连接），但你可以使用[上下文窗口压缩](/docs/live-api/session-management#context-window-compression)将会话延长到不限时长。

单条 WebSocket 连接的生命周期同样有限，对于对话式 Live 模型约为 10 分钟。连接终止时，会话也会随之终止。在这种情况下，你可以使用[会话恢复](/docs/live-api/session-management#session-resumption)让同一会话在多次连接之间保持活跃。在连接结束之前，你还会收到一条 [GoAway 消息](/docs/live-api/session-management#goaway-message)，以便采取后续操作。


:::note
**Gemini 4 Live Translate（`gemini-4-live-translate`）：** Live Translate 会话支持最长 **60 分钟**的连续流式传输，会话期间服务端会透明地刷新连接——无需手动启用 `sessionResumption` 和 `contextWindowCompression`。在接近 60 分钟上限之前（或在服务端维护期间），服务端会发送一条带 `timeLeft` 的 [`GoAway`](/docs/live-api/session-management#goaway-message) 消息（通常约为 50 秒），让你可以干净地开启一个新会话。参见 [Live 翻译会话生命周期](/docs/live-api/live-translate#session-lifecycle)。
:::


## 客户端无活动超时

Live API 会话强制执行 **120 秒的客户端无活动超时**。如果服务端在 120 秒内未收到设置完成后的任何客户端消息（或客户端输入之后模型轮次的活跃输出），它就会自动关闭会话：

*   **关闭代码与状态：** 服务端以关闭代码 **`1008`**（`POLICY_VIOLATION`，原因 `"Session closed due to client inactivity."`）终止 WebSocket，并在 API 日志和服务端错误中记录为 HTTP **`409 ABORTED`**。
*   **不会发送 `GoAway` 消息：** 与达到最大时长或服务端维护导致的断开不同，无活动超时会立即关闭，不会事先发送 `GoAway` 消息。
*   **WebSocket Ping/Pong 不会重置计时器：** 协议层面的 WebSocket Ping/Pong 控制帧不计为会话活动，也无法让空闲会话保持存活。
*   **设置完成后立即开始计时：** 打开会话后未发送任何设置后输入（`realtimeInput` 或 `clientContent`），120 秒后就会超时。不要在用户授予媒体权限（例如麦克风访问权限）之前预热空闲连接池或打开会话。
*   **暂停与静音指引：** 发送 `audio_stream_end=True`（`audioStreamEnd: true`）表示语音结束，但此后若让会话空闲超过 120 秒，仍会触发 `1008` 关闭。当需要长时间暂停或静音时，请干净地关闭会话（`session.close()` / `websocket.close(1000)`），并在输入恢复时重新连接——如果必须保持连接打开，也可以持续发送 16kHz PCM 静音数据块（按标准音频输入 token 费率计费）。
*   **客户端断开时关闭上游会话：** 在服务端代理架构中，务必要在下游客户端 WebSocket 关闭时立即关闭上游的 Gemini Live 会话，以免空闲会话一直滞留到 120 秒超时。

## 上下文窗口压缩

为了支持更长的会话并避免连接被突然终止，你可以在会话配置中设置 [contextWindowCompression](/api-reference/live#BidiGenerateContentSetup) 字段来启用上下文窗口压缩。

在 [ContextWindowCompressionConfig](/api-reference/live#ContextWindowCompressionConfig) 中，你可以配置[滑动窗口机制](/api-reference/live#ContextWindowCompressionConfig)以及触发压缩的 [token 数量](/api-reference/live#ContextWindowCompressionConfig)。


:::tabs

@tab Python

```python
from google.genai import types

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    context_window_compression=(
        # Configures compression with default parameters.
        types.ContextWindowCompressionConfig(
            sliding_window=types.SlidingWindow(),
        )
    ),
)
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  contextWindowCompression: { slidingWindow: {} }
};
```

:::


## 会话恢复

为防止服务端周期性重置 WebSocket 连接导致会话终止，请在[设置配置](/api-reference/live#BidiGenerateContentSetup)中配置 [sessionResumption](/api-reference/live#BidiGenerateContentSetup) 字段。

传入该配置后，服务端会发送 [SessionResumptionUpdate](/api-reference/live#SessionResumptionUpdate) 消息；你可以将最新的恢复令牌作为后续连接的 [`SessionResumptionConfig.handle`](/api-reference/live#SessionResumptionConfig)，从而恢复会话。

恢复令牌在最近一次会话终止后 2 小时内有效。


:::tabs

@tab Python

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model = "gemini-4-live"

async def main():
    print(f"Connecting to the service with handle {previous_session_handle}...")
    async with client.aio.live.connect(
        model=model,
        config=types.LiveConnectConfig(
            response_modalities=["AUDIO"],
            session_resumption=types.SessionResumptionConfig(
                # The handle of the session to resume is passed here,
                # or else None to start a new session.
                handle=previous_session_handle
            ),
        ),
    ) as session:
        while True:
            await session.send_client_content(
                turns=types.Content(
                    role="user", parts=[types.Part(text="Hello world!")]
                )
            )
            async for message in session.receive():
                # Periodically, the server will send update messages that may
                # contain a handle for the current state of the session.
                if message.session_resumption_update:
                    update = message.session_resumption_update
                    if update.resumable and update.new_handle:
                        # The handle should be retained and linked to the session.
                        return update.new_handle

                # For the purposes of this example, placeholder input is continually fed
                # to the model. In non-sample code, the model inputs would come from
                # the user.
                if message.server_content and message.server_content.turn_complete:
                    break

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality } from '@google/genai';

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-4-live';

async function live() {
  const responseQueue = [];

  async function waitMessage() {
    let done = false;
    let message = undefined;
    while (!done) {
      message = responseQueue.shift();
      if (message) {
        done = true;
      } else {
        await new Promise((resolve) => setTimeout(resolve, 100));
      }
    }
    return message;
  }

  async function handleTurn() {
    const turns = [];
    let done = false;
    while (!done) {
      const message = await waitMessage();
      turns.push(message);
      if (message.serverContent && message.serverContent.turnComplete) {
        done = true;
      }
    }
    return turns;
  }

console.debug('Connecting to the service with handle %s...', previousSessionHandle)
const session = await ai.live.connect({
  model: model,
  callbacks: {
    onopen: function () {
      console.debug('Opened');
    },
    onmessage: function (message) {
      responseQueue.push(message);
    },
    onerror: function (e) {
      console.debug('Error:', e.message);
    },
    onclose: function (e) {
      console.debug('Close:', e.reason);
    },
  },
  config: {
    responseModalities: [Modality.AUDIO],
    sessionResumption: { handle: previousSessionHandle }
    // The handle of the session to resume is passed here, or else null to start a new session.
  }
});

const inputTurns = 'Hello how are you?';
session.sendClientContent({ turns: inputTurns });

const turns = await handleTurn();
for (const turn of turns) {
  if (turn.sessionResumptionUpdate) {
    if (turn.sessionResumptionUpdate.resumable && turn.sessionResumptionUpdate.newHandle) {
      let newHandle = turn.sessionResumptionUpdate.newHandle
      // ...Store newHandle and start new session with this handle here
    }
  }
}

  session.close();
}

async function main() {
  await live().catch((e) => console.error('got error', e));
}

await main();
```

:::


## 在会话断开前接收消息

在计划内断开（例如接近最大会话时长或服务端维护）之前，服务端会发送 [GoAway](/api-reference/live#GoAway) 消息。该消息包含 [`timeLeft`](/api-reference/live#GoAway)，指示剩余时间，以便你在连接终止前收尾或开启新会话。请注意，[120 秒客户端无活动超时](/docs/live-api/session-management#inactivity-timeout)会以 WebSocket `1008`（`409 ABORTED`）立即关闭，并且**不会**发送 `GoAway` 消息。


:::tabs

@tab Python

```python
while True:
    async for response in session.receive():
        if response.go_away is not None:
            # The connection will soon be terminated; reconnect before time_left expires
            print(response.go_away.time_left)
```

@tab JavaScript

```javascript
const turns = await handleTurn();

for (const turn of turns) {
  if (turn.goAway) {
    console.debug('Time left: %s\n', turn.goAway.timeLeft);
  }
}
```

:::


## 生成完成时接收消息

服务端会发送 [generationComplete](/api-reference/live#BidiGenerateContentServerContent) 消息，表示模型已完成响应生成。


:::tabs

@tab Python

```python
async for response in session.receive():
    if response.server_content.generation_complete is True:
        # The generation is complete
```

@tab JavaScript

```javascript
const turns = await handleTurn();

for (const turn of turns) {
  if (turn.serverContent && turn.serverContent.generationComplete) {
    // The generation is complete
  }
}
```

:::


## 会话中更新指令与工具

借助 [`gemini-4-live`](/docs/models/gemini-4-live)，你可以在会话保持打开期间更新 `system_instruction` 或替换当前生效的 `tools`，而无需重新连接。只有你提供的字段会被更新，且更新会与你的其他消息按顺序执行。

*   **更新系统指令（`system_instruction`）：** 覆盖会话设置时的初始 `system_instruction`。
*   **替换或清空工具（`tools`）：** 替换当前生效的工具声明。传入空列表（Python 中为 `[]`，JavaScript 和 WebSockets 中为 `{ tools: [] }`）即可清空所有工具。


:::note
`system_instruction` 和 `tools` 属于模型的前导内容（preamble），因此仅在需要时更新它们。若要在不修改前导内容、也不触发轮次的情况下追加背景上下文，请以 `turn_complete=False` 调用 `send_client_content`。
:::


:::tabs

@tab Python

```python
# Update system instructions
await session.send_context_update(
    system_instruction="You are a concise VIP concierge."
)

# Replace active tools (pass tools=[] to clear all tools)
await session.send_context_update(tools=[booking_tools])
```

@tab JavaScript

```javascript
// Update system instructions
session.sendContextUpdate({
  systemInstruction: 'You are a concise VIP concierge.',
});

// Replace active tools (pass { tools: [] } to clear all tools)
session.sendContextUpdate({
  tools: { tools: [bookingTools] },
});
```

@tab WebSockets

```json
{
  "contextUpdate": {
    "systemInstruction": {
      "parts": [
        {
          "text": "You are a concise VIP concierge."
        }
      ]
    },
    "tools": {
      "tools": [
        {
          "functionDeclarations": [
            {
              "name": "confirm_booking",
              "description": "Confirms the customer reservation time."
            }
          ]
        }
      ]
    }
  }
}
```

:::


## 接下来

想了解更多使用 Live API 的方式，请参阅完整的[能力](/docs/live-api)指南、[工具使用](/docs/live-api/tools)页面，或 [Live API cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_LiveAPI.ipynb)。
