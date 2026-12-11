---
title: Live 开始（WebSocket）
description: 直接使用原生 WebSocket 接入 Gemini Live API：鉴权、发送文本/音频/视频、接收响应与处理工具调用。
updated: 2026-12-11
---

Gemini Live API 支持与 Gemini 模型进行实时的双向交互，
支持音频、视频和文本输入以及原生音频输出。本
指南讲解如何使用原生 WebSocket 直接与 API 集成。

[在 AI Studio 中试用](https://aistudio.google.com/live?model=gemini-4-live)[从 GitHub 克隆示例](https://github.com/google-gemini/gemini-live-api-examples/tree/main/gemini-live-ephemeral-tokens-websocket)[使用编程智能体技能](/docs/coding-agents)

## 概览

Gemini Live API 使用 WebSocket 进行实时通信。与使用
SDK 不同，这种方式需要你直接管理 WebSocket 连接，并以 API 定义的特定 JSON 格式
收发消息。

关键概念：

* **WebSocket 端点**：用于连接的具体 URL。
* **消息格式**：所有通信都通过符合 [`BidiGenerateContentClientMessage`](/api-reference/live/bidi-generate-content#client-messages) 和 [`BidiGenerateContentServerMessage`](/api-reference/live#BidiGenerateContentServerMessage) 结构的 JSON 消息进行。
* **会话管理**：由你负责维护 WebSocket 连接。

## 鉴权

鉴权通过将 API 密钥作为查询参数包含在
WebSocket URL 中来完成。

端点格式为：

```none
wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=YOUR_API_KEY
```

将 `YOUR_API_KEY` 替换为你的实际 API 密钥。

## 使用临时 token 鉴权

如果你使用[临时 token（ephemeral tokens）](/docs/live-api/ephemeral-tokens)，则需要连接到 `v1beta` 端点。
临时 token 需以 `access_token` 查询参数的形式传入。

临时密钥的端点格式为：

```none
wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContentConstrained?access_token={short-lived-token}
```

将 `{short-lived-token}` 替换为实际的临时 token。

## 连接到 Live API

要启动实时会话，请与已鉴权的端点建立 WebSocket 连接。
通过 WebSocket 发送的第一条消息必须是
包含 `config` 的
[`BidiGenerateContentSetup`](/api-reference/live#BidiGenerateContentSetup)。完整的配置选项请参阅
[Live API - WebSockets API 参考](/api-reference/live)。

:::warning
**客户端 120 秒无活动超时：** 不要在未发送输入的情况下保持 Live API WebSocket 打开。
如果服务器在 **120 秒**内没有收到 setup 之后的客户端消息（或活跃的模型输出），
它会以代码
`1008`（`POLICY_VIOLATION` / HTTP `409 ABORTED`）关闭连接，且不会发送 `GoAway` 消息。
WebSocket Ping/Pong 控制帧不会重置该计时器。请在 `setupComplete` 之后始终及时发送输入，并在完成时干净地关闭套接字（`1000`）。
请参阅[客户端无活动超时](/docs/live-api/session-management#inactivity-timeout)。
:::

:::tabs

@tab Python

```python
import asyncio
import json
import os
import websockets

API_KEY = os.environ["GEMINI_API_KEY"]
MODEL_NAME = "gemini-4-live"
WS_URL = f"wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key={API_KEY}"

async def connect_and_configure():
    async with websockets.connect(WS_URL) as websocket:
        print("WebSocket Connected")

        # 1. Send the initial configuration
        setup_message = {
            "setup": {
                "model": f"models/{MODEL_NAME}",
                "generationConfig": {
                    "responseModalities": ["AUDIO"]
                },
                "outputAudioTranscription": {},
                "systemInstruction": {
                    "parts": [{"text": "You are a helpful assistant."}]
                }
            }
        }
        await websocket.send(json.dumps(setup_message))
        print("Configuration sent")

        # 2. Wait for setupComplete before sending input
        setup_response = json.loads(await websocket.recv())
        print("Setup response:", setup_response)

        # 3. Send a message so the session does not sit idle
        await websocket.send(json.dumps({
            "realtimeInput": {"text": "Hello! Introduce yourself in one sentence."}
        }))

        # 4. Read responses until the turn completes, then exit cleanly (WS 1000)
        async for raw_message in websocket:
            response = json.loads(raw_message)
            if "goAway" in response:
                print("Server GoAway:", response["goAway"])
                break
            server_content = response.get("serverContent", {})
            transcript = server_content.get("outputTranscription", {}).get("text")
            if transcript:
                print("Gemini:", transcript)
            if server_content.get("turnComplete"):
                break

async def main():
    await connect_and_configure()

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
const API_KEY = process.env.GEMINI_API_KEY;
const MODEL_NAME = 'gemini-4-live';
const WS_URL = `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=${API_KEY}`;

const websocket = new WebSocket(WS_URL);

websocket.onopen = () => {
  console.log('WebSocket Connected');

  // 1. Send the initial configuration
  const setupMessage = {
    setup: {
      model: `models/${MODEL_NAME}`,
      generationConfig: {
        responseModalities: ['AUDIO'],
      },
      outputAudioTranscription: {},
      systemInstruction: {
        parts: [{ text: 'You are a helpful assistant.' }],
      },
    },
  };
  websocket.send(JSON.stringify(setupMessage));
  console.log('Configuration sent');
};

websocket.onmessage = async (event) => {
  const raw = typeof event.data === 'string' ? event.data : await event.data.text();
  const response = JSON.parse(raw);

  if (response.setupComplete) {
    // 2. Send input promptly after setup completes
    websocket.send(JSON.stringify({
      realtimeInput: { text: 'Hello! Introduce yourself in one sentence.' },
    }));
    return;
  }

  if (response.goAway) {
    console.warn('Server GoAway:', response.goAway);
    websocket.close(1000, 'Reconnecting');
    return;
  }

  const serverContent = response.serverContent;
  if (serverContent?.outputTranscription?.text) {
    console.log('Gemini:', serverContent.outputTranscription.text);
  }
  if (serverContent?.turnComplete) {
    // 3. Close cleanly when done
    websocket.close(1000, 'Done');
  }
};

websocket.onerror = (error) => {
  console.error('WebSocket Error:', error.message ?? error);
};

websocket.onclose = (event) => {
  console.log(`WebSocket Closed (code=${event.code}, reason=${event.reason})`);
};
```

:::

## 发送文本

要发送文本输入，请构造带 `text` 字段的 [`BidiGenerateContentRealtimeInput`](/api-reference/live#BidiGenerateContentRealtimeInput) 消息。

:::tabs

@tab Python

```python
# Inside the websocket context
async def send_text(websocket, text):
    text_message = {
        "realtimeInput": {
            "text": text
        }
    }
    await websocket.send(json.dumps(text_message))
    print(f"Sent text: {text}")

# Example usage: await send_text(websocket, "Hello, how are you?")
```

@tab JavaScript

```javascript
function sendTextMessage(text) {
  if (websocket.readyState === WebSocket.OPEN) {
    const textMessage = {
      realtimeInput: {
        text: text
      }
    };
    websocket.send(JSON.stringify(textMessage));
    console.log('Text message sent:', text);
  } else {
    console.warn('WebSocket not open.');
  }
}

// Example usage:
sendTextMessage("Hello, how are you?");
```

:::

## 发送音频

音频需要以原始 PCM 数据的形式发送（原始 16 位 PCM 音频，16kHz，小端序）。请构造带音频数据的 [`BidiGenerateContentRealtimeInput`](/api-reference/live#BidiGenerateContentRealtimeInput) 消息。`mimeType` 至关重要。

:::tabs

@tab Python

```python
# Inside the websocket context
async def send_audio_chunk(websocket, chunk_bytes):
    import base64
    encoded_data = base64.b64encode(chunk_bytes).decode('utf-8')
    audio_message = {
        "realtimeInput": {
            "audio": {
                "data": encoded_data,
                "mimeType": "audio/pcm;rate=16000"
            }
        }
    }
    await websocket.send(json.dumps(audio_message))
    # print("Sent audio chunk") # Avoid excessive logging

# Assuming 'chunk' is your raw PCM audio bytes
# await send_audio_chunk(websocket, chunk)
```

@tab JavaScript

```javascript
// Assuming 'chunk' is a Buffer of raw PCM audio
function sendAudioChunk(chunk) {
  if (websocket.readyState === WebSocket.OPEN) {
    const audioMessage = {
      realtimeInput: {
        audio: {
          data: chunk.toString('base64'),
          mimeType: 'audio/pcm;rate=16000'
        }
      }
    };
    websocket.send(JSON.stringify(audioMessage));
    // console.log('Sent audio chunk');
  }
}
// Example usage: sendAudioChunk(audioBuffer);
```

:::

[GitHub](https://github.com/google-gemini/gemini-live-api-examples/blob/main/gemini-live-ephemeral-tokens-websocket/frontend/mediaUtils.js#L38-L74)上的端到端示例展示了如何从客户端设备（例如浏览器）获取音频。

## 发送视频

视频帧以单张图片的形式发送（例如 JPEG 或 PNG）。与
音频类似，使用带 `Blob` 的 `realtimeInput`，并指定正确的 `mimeType`。

:::tabs

@tab Python

```python
# Inside the websocket context
async def send_video_frame(websocket, frame_bytes, mime_type="image/jpeg"):
    import base64
    encoded_data = base64.b64encode(frame_bytes).decode('utf-8')
    video_message = {
        "realtimeInput": {
            "video": {
                "data": encoded_data,
                "mimeType": mime_type
            }
        }
    }
    await websocket.send(json.dumps(video_message))
    # print("Sent video frame")

# Assuming 'frame' is your JPEG-encoded image bytes
# await send_video_frame(websocket, frame)
```

@tab JavaScript

```javascript
// Assuming 'frame' is a Buffer of JPEG-encoded image data
function sendVideoFrame(frame, mimeType = 'image/jpeg') {
  if (websocket.readyState === WebSocket.OPEN) {
    const videoMessage = {
      realtimeInput: {
        video: {
          data: frame.toString('base64'),
          mimeType: mimeType
        }
      }
    };
    websocket.send(JSON.stringify(videoMessage));
    // console.log('Sent video frame');
  }
}
// Example usage: sendVideoFrame(jpegBuffer);
```

:::

[GitHub](https://github.com/google-gemini/gemini-live-api-examples/blob/main/gemini-live-ephemeral-tokens-websocket/frontend/mediaUtils.js#L185-L222)上的端到端示例展示了如何从客户端设备（例如浏览器）获取视频。

## 接收响应

WebSocket 会返回 [`BidiGenerateContentServerMessage`](/api-reference/live#BidiGenerateContentServerMessage) 消息。你需要解析这些 JSON 消息，并处理不同类型的内容。

:::tabs

@tab Python

```python
# Inside the websocket context, in a receive loop
async def receive_loop(websocket):
    async for message in websocket:
        response = json.loads(message)
        print("Received:", response)

        if "serverContent" in response:
            server_content = response["serverContent"]
            # Receiving Audio
            if "modelTurn" in server_content and "parts" in server_content["modelTurn"]:
                for part in server_content["modelTurn"]["parts"]:
                    if "inlineData" in part:
                        audio_data_b64 = part["inlineData"]["data"]
                        # Process or play the base64 encoded audio data
                        # audio_data = base64.b64decode(audio_data_b64)
                        print(f"Received audio data (base64 len: {len(audio_data_b64)})")

            # Receiving Text Transcriptions
            if "inputTranscription" in server_content:
                print(f"User: {server_content['inputTranscription']['text']}")
            if "outputTranscription" in server_content:
                print(f"Gemini: {server_content['outputTranscription']['text']}")

        # Handling Tool Calls
        if "toolCall" in response:
            await handle_tool_call(websocket, response["toolCall"])

# Example usage: await receive_loop(websocket)
```

@tab JavaScript

```javascript
websocket.onmessage = (event) => {
  const response = JSON.parse(event.data);
  console.log('Received:', response);

  if (response.serverContent) {
    const serverContent = response.serverContent;
    // Receiving Audio
    if (serverContent.modelTurn?.parts) {
      for (const part of serverContent.modelTurn.parts) {
        if (part.inlineData) {
          const audioData = part.inlineData.data; // Base64 encoded string
          // Process or play audioData
          console.log(`Received audio data (base64 len: ${audioData.length})`);
        }
      }
    }

    // Receiving Text Transcriptions
    if (serverContent.inputTranscription) {
      console.log('User:', serverContent.inputTranscription.text);
    }
    if (serverContent.outputTranscription) {
      console.log('Gemini:', serverContent.outputTranscription.text);
    }
  }

  // Handling Tool Calls
  if (response.toolCall) {
    handleToolCall(response.toolCall);
  }
};
```

:::

[GitHub](https://github.com/google-gemini/gemini-live-api-examples/blob/main/gemini-live-ephemeral-tokens-websocket/frontend/geminilive.js#L22-L75)上的端到端示例展示了如何处理响应。

## 处理工具调用

当模型请求工具调用时，
[`BidiGenerateContentServerMessage`](/api-reference/live#BidiGenerateContentServerMessage)
会包含 `toolCall` 字段。你必须在本地执行该函数，并使用
[`BidiGenerateContentToolResponse`](/api-reference/live#BidiGenerateContentToolResponse)
消息将结果发送回 WebSocket。

:::tabs

@tab Python

```python
# Placeholder for your tool function
def my_tool_function(args):
    print(f"Executing tool with args: {args}")
    # Implement your tool logic here
    return {"status": "success", "data": "some result"}

async def handle_tool_call(websocket, tool_call):
    function_responses = []
    for fc in tool_call["functionCalls"]:
        # 1. Execute the function locally
        try:
            result = my_tool_function(fc.get("args", {}))
            response_data = {"result": result}
        except Exception as e:
            print(f"Error executing tool {fc['name']}: {e}")
            response_data = {"error": str(e)}

        # 2. Prepare the response
        function_responses.append({
            "name": fc["name"],
            "id": fc["id"],
            "response": response_data
        })

    # 3. Send the tool response back to the session
    tool_response_message = {
        "toolResponse": {
            "functionResponses": function_responses
        }
    }
    await websocket.send(json.dumps(tool_response_message))
    print("Sent tool response")

# This function is called within the receive_loop when a toolCall is detected.
```

@tab JavaScript

```javascript
// Placeholder for your tool function
function myToolFunction(args) {
  console.log(`Executing tool with args:`, args);
  // Implement your tool logic here
  return { status: 'success', data: 'some result' };
}

function handleToolCall(toolCall) {
  const functionResponses = [];
  for (const fc of toolCall.functionCalls) {
    // 1. Execute the function locally
    let result;
    try {
      result = myToolFunction(fc.args || {});
    } catch (e) {
      console.error(`Error executing tool ${fc.name}:`, e);
      result = { error: e.message };
    }

    // 2. Prepare the response
    functionResponses.push({
      name: fc.name,
      id: fc.id,
      response: { result }
    });
  }

  // 3. Send the tool response back to the session
  if (websocket.readyState === WebSocket.OPEN) {
    const toolResponseMessage = {
      toolResponse: {
        functionResponses: functionResponses
      }
    };
    websocket.send(JSON.stringify(toolResponseMessage));
    console.log('Sent tool response');
  } else {
    console.warn('WebSocket not open to send tool response.');
  }
}
// This function is called within websocket.onmessage when a toolCall is detected.
```

:::

## 后续步骤

* 阅读完整的 Live API [能力](/docs/live-api/capabilities)指南，了解关键的
  能力与配置；包括语音活动检测（Voice Activity Detection）和原生
  音频功能。
* 阅读[工具使用](/docs/live-api/tools)指南，学习如何将 Live API
  与工具和函数调用集成。
* 阅读[会话管理](/docs/live-api/session-management)指南，了解如何管理长时间
  运行的对话。
* 阅读[临时 token](/docs/live-api/ephemeral-tokens)指南，了解在
  [客户端到服务器](/docs/live-api#implementation-approach)应用中安全
  鉴权的方法。
* 如需了解底层 WebSockets API 的更多信息，请参阅
  [WebSockets API 参考](/api-reference/live)。
