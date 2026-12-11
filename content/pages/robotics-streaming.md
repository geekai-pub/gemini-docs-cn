---
title: 机器人流式处理
description: 使用 Live API 的专用流式端点构建机器人智能体：function calling、主动心跳监控与外部 TTS 语音输出的完整示例。
updated: 2026-12-11
---

:::note
流式机器人功能需要 `gemini-robotics-er-2-streaming-preview`。它不适用于 ER 1.6 或标准的 `gemini-robotics-er-2-preview` 模型端点。
:::


`gemini-robotics-er-2-streaming-preview` 模型端点提供了一个专用的流式端点，可与 [Live API](/docs/live-api/get-started-sdk) 集成，让你的应用与机器人之间实现实时的双向交互。这使它适合需要快速反馈循环和对环境做出即时响应的智能体。

[在 Google AI Studio 中试用](https://aistudio.google.com/prompts/new_chat?model=gemini-robotics-er-2-streaming-preview)

[从 GitHub 克隆示例应用](https://github.com/google-gemini/robotics-samples/tree/main/live-api)

## 使用场景

*   **多机器人协同**：多个机器人通过共享会话互相传递任务状态并分派子任务。
*   **持续监控**：机器人观察场景，并在特定事件发生时触发动作，例如容器达到某个装满程度。
*   **仓储与物流**：拣货打包智能体通过视觉核验物品、跟踪打包进度并从错误中恢复。

## 技术规格

下表列出了 Live API 的技术规格：

| 类别 | 详情 |
| :--- | :--- |
| 输入模态 | 音频（原始 16 位 PCM 音频，16kHz，小端序）、图像（JPEG，≤ 1FPS）、文本 |
| 输出模态 | 文本 |
| 协议 | 有状态 WebSocket 连接（WSS） |

## 构建智能体式设置

每个基于 Live API 构建的机器人智能体都遵循三个步骤：

1.  **把机器人能力声明为工具。** 机器人能执行的每个动作——导航、抓取、说话——都会成为一个函数声明，包含名称、说明和参数 schema。物理动作必须使用 `"behavior": "BLOCKING"`，以便模型在机器人完成动作后、再选择下一步。
2.  **把多模态输入流式传入一个持久会话。** 打开一个 `live.connect` 会话，并在任务执行期间保持开启。随着机器人传感器产生视频帧、音频或文本，将它们发送进去。
3.  **在接收循环中处理工具调用。** 每当模型选择一个动作，它都会发送 `tool_call` 消息。你的接收循环针对你的机器人 SDK 执行该函数，并发回 `tool_response`。会话保持开启，模型根据结果选择下一个动作。


:::note
在机器人场景使用 Live API 时，仅支持阻塞式函数调用。详情请参阅 [Live API 工具指南](/docs/live-api/tools)。
:::


**以下各节**展示如何将这些步骤应用于三种常见模式：基础的智能体循环、带心跳的主动场景监控，以及把语音通过 TTS 作为工具来路由。

## 通过 function calling 编排机器人

以下示例展示了这三个步骤如何串联起来。

步骤 1——工具定义——把机器人能力声明为函数声明。`navigate` 函数使用 `"behavior": "BLOCKING"`，以便模型在机器人抵达航点后、再调用其他工具。在同一个列表中添加更多函数声明，即可暴露更多机器人能力。

步骤 2——输入辅助函数——展示了三个把不同模态输入流式传入会话的函数：用于命令的 `send_text`（`sendText`）、用于带可选文本提示词的摄像头帧的 `send_image`（`sendImage`），以及用于麦克风原始 PCM 音频的 `send_audio`（`sendAudio`）。

步骤 3——接收循环——并发运行，处理两类消息：`server_content` 消息（模型的文本输出）和 `tool_call` 消息（模型请求执行机器人动作）。当工具调用到达时，循环会调用 `execute_tool`（`executeTool`）——这是一个占位实现，你需要替换为真实的机器人 SDK——然后发回 `tool_response`，让模型可以选择下一个动作。


:::tabs

@tab Python

```python
import asyncio
from google import genai
from google.genai import types

MODEL = "gemini-robotics-er-2-streaming-preview"

# ── Tool definitions ─────────────────────────────────────────────────────────
tools = [
   {
       "function_declarations": [
           {
               "name": "navigate",
               "description": "Navigate the robot to a named waypoint.",
               "behavior": "BLOCKING",
               "parameters": {
                   "type": "OBJECT",
                   "properties": {"name": {"type": "STRING"}},
                   "required": ["name"],
               },
           },
           # Add more function definitions here
       ]
   }
]

# ── Stub tool executor (replace with real robot SDK calls) ───────────────────
def execute_tool(name: str, args: dict) -> dict:
   print(f"  [Tool] {name}({args})")
   return {"status": "success"}

# ── Input helpers ────────────────────────────────────────────────────────────
def send_text(session, text: str):
   """Send a text turn."""
   return session.send_client_content(
       turns=types.Content(role="user", parts=[types.Part(text=text)]),
       turn_complete=True,
   )

def send_image(session, image_bytes: bytes, prompt: str = ""):
   """Send a JPEG image with an optional text prompt."""
   parts = [
       types.Part(
           inline_data=types.Blob(data=image_bytes, mime_type="image/jpeg")
       )
   ]
   if prompt:
       parts.append(types.Part(text=prompt))
   return session.send_client_content(
       turns=types.Content(role="user", parts=parts),
       turn_complete=True,
   )

def send_audio(session, audio_chunk: bytes):
   """Stream a chunk of raw PCM audio (16-bit, 16 kHz, mono)."""
   return session.send_realtime_input(
       media=types.Blob(data=audio_chunk, mime_type="audio/pcm;rate=16000")
   )

# ── Receive loop ─────────────────────────────────────────────────────────────
async def receive_loop(session):
   """Print model text and handle tool calls until the session ends."""
   async for message in session.receive():
       if message.server_content:
           sc = message.server_content
           if sc.model_turn and sc.model_turn.parts:
               for part in sc.model_turn.parts:
                   if part.text:
                       print(f"Model: {part.text}", end="", flush=True)
           if sc.turn_complete:
               print("\n[Turn Complete]")
       elif message.tool_call:
           responses = []
           for call in message.tool_call.function_calls:
               print(f"\n[Tool Call] {call.name}({call.args})")
               result = execute_tool(call.name, call.args)
               responses.append(
                   types.FunctionResponse(
                       name=call.name,
                       response=result,
                       id=call.id,
                   )
               )
           await session.send_tool_response(function_responses=responses)

# ── Main ─────────────────────────────────────────────────────────────────────
async def main():
   client = genai.Client(api_key=os.environ["GEMINI_API_KEY"], http_options={"api_version": "v1beta"})
   config = types.LiveConnectConfig(
       response_modalities=["TEXT"],
       tools=tools,
       system_instruction=types.Content(
           parts=[types.Part(text="You are a robot controller. Use tools to execute commands.")]
       ),
   )
   async with client.aio.live.connect(model=MODEL, config=config) as session:
       recv_task = asyncio.create_task(receive_loop(session))
       # Connect robot perception callbacks and user inputs to the helpers above.
       recv_task.cancel()

asyncio.run(main())
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality, Behavior, Type } from "@google/genai";

const MODEL = "gemini-robotics-er-2-streaming-preview";

// ── Tool definitions ─────────────────────────────────────────────────────────
const tools = [
  {
    functionDeclarations: [
      {
        name: "navigate",
        description: "Navigate the robot to a named waypoint.",
        behavior: Behavior.BLOCKING,
        parameters: {
          type: Type.OBJECT,
          properties: { name: { type: Type.STRING } },
          required: ["name"],
        },
      },
      // Add more function definitions here
    ],
  },
];

// ── Stub tool executor (replace with real robot SDK calls) ───────────────────
function executeTool(name, args) {
  console.log(`  [Tool] ${name}(${JSON.stringify(args)})`);
  return { status: "success" };
}

// ── Input helpers ────────────────────────────────────────────────────────────
/** Send a text turn. */
function sendText(session, text) {
  session.sendClientContent({
    turns: [{ role: "user", parts: [{ text }] }],
    turnComplete: true,
  });
}

/** Send a JPEG image with an optional text prompt. */
function sendImage(session, imageBytes, prompt = "") {
  const parts = [
    {
      inlineData: {
        data: Buffer.from(imageBytes).toString("base64"),
        mimeType: "image/jpeg",
      },
    },
  ];
  if (prompt) {
    parts.push({ text: prompt });
  }
  session.sendClientContent({
    turns: [{ role: "user", parts }],
    turnComplete: true,
  });
}

/** Stream a chunk of raw PCM audio (16-bit, 16 kHz, mono). */
function sendAudio(session, audioChunk) {
  session.sendRealtimeInput({
    audio: {
      data: Buffer.from(audioChunk).toString("base64"),
      mimeType: "audio/pcm;rate=16000",
    },
  });
}

// ── Message handler ──────────────────────────────────────────────────────────
/** Print model text and handle tool calls until the session ends. */
function handleMessage(session, message) {
  if (message.serverContent) {
    const sc = message.serverContent;
    if (sc.modelTurn?.parts) {
      for (const part of sc.modelTurn.parts) {
        if (part.text) {
          process.stdout.write(`Model: ${part.text}`);
        }
      }
    }
    if (sc.turnComplete) {
      console.log("\n[Turn Complete]");
    }
  } else if (message.toolCall) {
    const responses = [];
    for (const call of message.toolCall.functionCalls) {
      console.log(`\n[Tool Call] ${call.name}(${JSON.stringify(call.args)})`);
      const result = executeTool(call.name, call.args);
      responses.push({
        id: call.id,
        name: call.name,
        response: result,
      });
    }
    session.sendToolResponse({ functionResponses: responses });
  }
}

// ── Main ─────────────────────────────────────────────────────────────────────
async function main() {
  const ai = new GoogleGenAI({
    apiKey: process.env.GEMINI_API_KEY,
    httpOptions: { apiVersion: "v1beta" },
  });
  let session;
  const pendingMessages = [];
  session = await ai.live.connect({
    model: MODEL,
    config: {
      responseModalities: [Modality.TEXT],
      tools,
      systemInstruction: {
        parts: [
          { text: "You are a robot controller. Use tools to execute commands." },
        ],
      },
    },
    callbacks: {
      onmessage: (message) => {
        if (session) {
          handleMessage(session, message);
        } else {
          pendingMessages.push(message);
        }
      },
      onerror: (e) => console.error("Error:", e.message),
    },
  });
  for (const message of pendingMessages.splice(0)) {
    handleMessage(session, message);
  }
  // Connect robot perception callbacks and user inputs to the helpers above.
  session.close();
}

await main();
```

:::


**接收循环**在每次工具响应后保持活跃。模型会自行构建并修正长期规划，而无需你预先编写完整的动作序列。

## 主动的时空推理

Live API 会流式接收视频输入，但仅凭视频帧并不会触发新的推理轮次。视频帧必须伴随文本或音频提示词，才能触发模型响应。更多细节请参阅 [Live API 能力](/docs/live-api/capabilities)。

要启用主动推理，请实现一个**心跳**：定期发送最新的摄像头帧，随后附上一段简短的文本提示词，促使模型检查场景并做出明确决策。视频输入被限制为每秒一帧。

### 实现心跳

心跳作为同一会话中的独立异步任务运行。它以机会主义的方式瞄准 1 Hz 的节奏（与视频输入速率限制相匹配），同时通过 `er_turn_done`（`waitForTurnDone`）等待每一轮完成，以避免打断正在进行的推理：


:::tabs

@tab Python

```python
async def heartbeat(session, camera, er_turn_done: asyncio.Event):
    TARGET_INTERVAL_SEC = 1.0

    while True:
        start_time = asyncio.get_running_loop().time()

        frame = await camera.latest_jpeg()
        await session.send_realtime_input(
            video=types.Blob(data=frame, mime_type="image/jpeg")
        )
        await session.send_realtime_input(
            text=(
                "[HEARTBEAT] If no task is active, call 'ack' and wait for user"
                " input. If a task is active: observe the scene. If the current"
                " step is progressing correctly, call 'ack'. If the current step"
                " is complete, call 'run_instruction' with the next step. If the"
                " overall goal is achieved, call 'reset' and inform the user."
            )
        )

        # Wait for the model to finish responding before sending the next heartbeat
        await er_turn_done.wait()
        er_turn_done.clear()

        # Sleep only the remaining time to maintain ~1 Hz cadence
        elapsed = asyncio.get_running_loop().time() - start_time
        remaining = TARGET_INTERVAL_SEC - elapsed
        if remaining > 0:
            await asyncio.sleep(remaining)
```

@tab JavaScript

```javascript
let turnDone = false;
let resolveTurnDone = null;

function waitForTurnDone() {
  if (turnDone) {
    turnDone = false;
    return Promise.resolve();
  }
  return new Promise((resolve) => {
    resolveTurnDone = resolve;
  });
}

function onTurnDone() {
  if (resolveTurnDone) {
    const resolve = resolveTurnDone;
    resolveTurnDone = null;
    resolve();
  } else {
    turnDone = true;
  }
}

async function heartbeat(session, camera) {
  const TARGET_INTERVAL_MS = 1000;

  while (true) {
    const startTime = Date.now();

    const frame = await camera.latestJpeg();
    turnDone = false;
    session.sendRealtimeInput({
      video: {
        data: Buffer.from(frame).toString("base64"),
        mimeType: "image/jpeg",
      },
    });
    session.sendRealtimeInput({
      text:
        "[HEARTBEAT] If no task is active, call 'ack' and wait for user" +
        " input. If a task is active: observe the scene. If the current" +
        " step is progressing correctly, call 'ack'. If the current step" +
        " is complete, call 'run_instruction' with the next step. If the" +
        " overall goal is achieved, call 'reset' and inform the user.",
    });

    // Wait for the model to finish responding before sending the next heartbeat
    await waitForTurnDone();

    // Sleep only the remaining time to maintain ~1 Hz cadence
    const elapsed = Date.now() - startTime;
    const remaining = TARGET_INTERVAL_MS - elapsed;
    if (remaining > 0) {
      await new Promise((resolve) => setTimeout(resolve, remaining));
    }
  }
}
```

:::


:::warning
在模型生成过程中发送新的提示词会被视为打断（barge-in），从而取消正在进行的推理和工具调用。如果你按盲目的定时器触发心跳而不等待上一轮完成，就可能让模型陷入取消循环，看起来像是无响应。更多细节请参阅 [Live API 关于打断的指南](/docs/live-api/capabilities#interruptions)。
:::


### 更新接收循环

为了在模型完成其轮次时发出信号，请更新你的接收处理器，通知心跳：


:::tabs

@tab Python

```python
# In receive_loop: signal when the model finishes its turn
if sc.turn_complete:
    er_turn_done.set()
```

@tab JavaScript

```javascript
// In handleMessage: signal when the model finishes its turn
if (sc.turnComplete) {
  onTurnDone();
}
```

:::


## 通过外部 TTS 输出音频

Gemini Robotics ER 2 返回文本。你的应用通过注入的回调，把已完成的响应路由到独立的 TTS 服务商（例如 [Gemini TTS](/docs/speech-generation)）。这样可以让语音延迟、音色选择和打断行为都处于你的掌控之中，并让你无需更改智能体逻辑即可替换 TTS 后端。

你也可以把 TTS 声明为工具，让模型把「说点什么」与「移动机械臂」同等对待。把以下函数声明添加到第一节的 `tools` 列表中：


:::tabs

@tab Python

```python
TOOLS = [
    {
        "name": "send_message",
        "description": (
            "Speak a message aloud via TTS, then deliver it to the"
            " specified target. Use target='user' to speak directly"
            " to the user, or a peer agent name (e.g., 'duo') to"
            " communicate with another robot."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "target": {
                    "type": "string",
                    "description": "Recipient: 'user' or a peer agent name.",
                },
                "message": {
                    "type": "string",
                    "description": "The message to speak and deliver.",
                },
            },
            "required": ["target", "message"],
        },
    },
]
```

@tab JavaScript

```javascript
// Add to functionDeclarations in the tools array above:
const sendMessageDeclaration = {
  name: "send_message",
  description:
    "Speak a message aloud via TTS, then deliver it to the" +
    " specified target. Use target='user' to speak directly" +
    " to the user, or a peer agent name (e.g., 'duo') to" +
    " communicate with another robot.",
  behavior: Behavior.BLOCKING,
  parameters: {
    type: Type.OBJECT,
    properties: {
      target: {
        type: Type.STRING,
        description: "Recipient: 'user' or a peer agent name.",
      },
      message: {
        type: Type.STRING,
        description: "The message to speak and deliver.",
      },
    },
    required: ["target", "message"],
  },
};
```

:::


**通过把 TTS 包装在函数声明中**，模型会像处理其他机器人动作一样，沿同一条工具调用路径来处理语音。你的应用通过注入的回调来满足该调用。

## GitHub 上的示例

包含 Spot 机器人取零食演示和 Tinybot 云台 hello world 在内的完整可运行示例，请参阅[机器人 Live API 示例](https://github.com/google-gemini/robotics-samples/tree/main/live-api)。

## 后续步骤

*   [视频理解](/docs/robotics-video-progress) — 关键时刻查找与进度分类。
*   [任务编排](/docs/robotics-orchestration) — 不使用流式传输的长程任务。
*   [Live API 概览](/docs/live-api/get-started-sdk) — 完整的 Live API 文档。
