---
title: Live 开始（GenAI SDK）
description: 用 Google GenAI SDK 在服务器端接入 Live API：建立会话、收发文本与音视频、处理转写与工具调用。
updated: 2026-12-11
---

Gemini Live API 支持与 Gemini 模型进行实时双向交互，可接受音频、视频和文本输入，并输出原生音频。本指南介绍如何在你的服务器上使用 Google GenAI SDK 与该 API 集成。

[在 AI Studio 中试用](https://aistudio.google.com/live?model=gemini-4-live)[从 GitHub 克隆示例](https://github.com/google-gemini/gemini-live-api-examples/tree/main/gemini-live-genai-python-sdk)[使用编程智能体技能](/docs/coding-agents)

## 概览

Gemini Live API 使用 WebSockets 进行实时通信。`google-genai` SDK 提供高层的异步接口来管理这些连接。

核心概念：

* **Session**：与模型保持的持久连接。
* **Config**：设置输出模态（音频/文本）、音色和系统指令。
* **Real-time Input**：以 blob 形式发送音频和视频帧。

## 连接 Live API

使用 API 密钥启动一个 Live API 会话：


:::tabs

@tab Python

```python
import asyncio
from google import genai

client = genai.Client(api_key="YOUR_API_KEY", http_options={"api_version": "v1beta"})

model = "gemini-4-live"
config = {"response_modalities": ["AUDIO"]}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session started")
        # Send content...

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality } from '@google/genai';

const ai = new GoogleGenAI({ apiKey: "YOUR_API_KEY", httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-4-live';
const config = { responseModalities: [Modality.AUDIO] };

async function main() {

  const session = await ai.live.connect({
    model: model,
    callbacks: {
      onopen: function () {
        console.debug('Opened');
      },
      onmessage: function (message) {
        console.debug(message);
      },
      onerror: function (e) {
        console.debug('Error:', e.message);
      },
      onclose: function (e) {
        console.debug('Close:', e.reason);
      },
    },
    config: config,
  });

  console.debug("Session started");
  // Send content...

  session.close();
}

await main();
```

:::


## 发送文本

文本可以通过 `send_realtime_input`（Python）或 `sendRealtimeInput`（JavaScript）发送。


:::tabs

@tab Python

```python
await session.send_realtime_input(text="Hello, how are you?")
```

@tab JavaScript

```javascript
session.sendRealtimeInput({
  text: 'Hello, how are you?'
});
```

:::


## 发送音频

音频需要以原始 PCM 数据发送（原始 16 位 PCM 音频，16kHz，小端字节序）。关于如何从客户端设备（例如浏览器）获取音频的示例，请参阅 [GitHub](https://github.com/google-gemini/gemini-live-api-examples/blob/main/gemini-live-genai-python-sdk/frontend/media-handler.js#L31-L70) 上的端到端示例。


:::tabs

@tab Python

```python
# Assuming 'chunk' is your raw PCM audio bytes
await session.send_realtime_input(
    audio=types.Blob(
        data=chunk,
        mime_type="audio/pcm;rate=16000"
    )
)
```

@tab JavaScript

```javascript
// Assuming 'chunk' is a Buffer of raw PCM audio
session.sendRealtimeInput({
  audio: {
    data: chunk.toString('base64'),
    mimeType: 'audio/pcm;rate=16000'
  }
});
```

:::


## 发送视频

视频帧以单张图像（例如 JPEG 或 PNG）按特定帧率（最高每秒 1 帧）发送。关于如何从客户端设备（例如浏览器）获取视频的示例，请参阅 [GitHub](https://github.com/google-gemini/gemini-live-api-examples/blob/main/gemini-live-genai-python-sdk/frontend/media-handler.js#L84-L120) 上的端到端示例。


:::tabs

@tab Python

```python
# Assuming 'frame' is your JPEG-encoded image bytes
await session.send_realtime_input(
    video=types.Blob(
        data=frame,
        mime_type="image/jpeg"
    )
)
```

@tab JavaScript

```javascript
// Assuming 'frame' is a Buffer of JPEG-encoded image data
session.sendRealtimeInput({
  video: {
    data: frame.toString('base64'),
    mimeType: 'image/jpeg'
  }
});
```

:::


## 接收音频

模型的音频响应以数据块的形式接收。要了解如何在你的服务器上[接收音频](https://github.com/google-gemini/gemini-live-api-examples/blob/main/gemini-live-genai-python-sdk/gemini_live.py#L86-L98)并在[浏览器中播放](https://github.com/google-gemini/gemini-live-api-examples/blob/main/gemini-live-genai-python-sdk/frontend/media-handler.js#L145-L174)，请参阅 GitHub 上的示例应用。


:::tabs

@tab Python

```python
async for response in session.receive():
    if response.server_content and response.server_content.model_turn:
        for part in response.server_content.model_turn.parts:
            if part.inline_data:
                audio_data = part.inline_data.data
                # Process or play the audio data
```

@tab JavaScript

```javascript
// Inside the onmessage callback
const content = response.serverContent;
if (content?.modelTurn?.parts) {
  for (const part of content.modelTurn.parts) {
    if (part.inlineData) {
      const audioData = part.inlineData.data;
      // Process or play audioData (base64 encoded string)
    }
  }
}
```

:::


## 接收文本

用户输入和模型输出的转写文本都可以在服务器内容中获取。


:::tabs

@tab Python

```python
async for response in session.receive():
    content = response.server_content
    if content:
        if content.input_transcription:
            print(f"User: {content.input_transcription.text}")
        if content.output_transcription:
            print(f"Gemini: {content.output_transcription.text}")
```

@tab JavaScript

```javascript
// Inside the onmessage callback
const content = response.serverContent;
if (content?.inputTranscription) {
  console.log('User:', content.inputTranscription.text);
}
if (content?.outputTranscription) {
  console.log('Gemini:', content.outputTranscription.text);
}
```

:::


## 处理工具调用

该 API 支持工具调用（函数调用）。当模型请求工具调用时，你必须执行该函数并把响应发送回去。


:::tabs

@tab Python

```python
async for response in session.receive():
    if response.tool_call:
        function_responses = []
        for fc in response.tool_call.function_calls:
            # 1. Execute the function locally
            result = my_tool_function(**fc.args)

            # 2. Prepare the response
            function_responses.append(types.FunctionResponse(
                name=fc.name,
                id=fc.id,
                response={"result": result}
            ))

        # 3. Send the tool response back to the session
        await session.send_tool_response(function_responses=function_responses)
```

@tab JavaScript

```javascript
// Inside the onmessage callback
if (response.toolCall) {
  const functionResponses = [];
  for (const fc of response.toolCall.functionCalls) {
    const result = myToolFunction(fc.args);
    functionResponses.push({
      name: fc.name,
      id: fc.id,
      response: { result }
    });
  }
  session.sendToolResponse({ functionResponses });
}
```

:::


## 后续步骤

* 阅读完整的 Live API [能力](/docs/live-api/capabilities)指南，了解关键能力和配置，包括语音活动检测和原生音频功能。
* 阅读[工具使用](/docs/live-api/tools)指南，学习如何将 Live API 与工具和函数调用集成。
* 阅读[会话管理](/docs/live-api/session-management)指南，了解如何管理长时间运行的对话。
* 阅读[临时 token](/docs/live-api/ephemeral-tokens)指南，了解 [client-to-server](/docs/live-api#implementation-approach) 应用中的安全认证。
* 有关底层 WebSockets API 的更多信息，请参阅 [WebSockets API 参考](/api-reference/live)。
