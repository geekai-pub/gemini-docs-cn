---
title: Live 能力
description: 全面介绍 Live API 的能力与配置，包括模型对比、音视频与文本输入输出、转写、语音设置、原生音频能力、VAD、Token 计数与限制等。
updated: 2026-12-11
---

这是一份全面的指南，涵盖 Live API 提供的各项能力和配置。有关概览和常见用例的示例代码，请参阅 [Get started with Live API](/docs/live-api) 页面。

## 准备工作

- **熟悉核心概念：** 如果你还没有读过，请先阅读 [Get started with Live API ](/docs/live-api) 页面。该页面将介绍 Live API 的基本原理、工作方式以及不同的[实现方式](/docs/live-api#implementation-approach)。
-   **在 AI Studio 中试用 Live API：** 在开始构建之前，先在 [Google AI Studio](https://aistudio.google.com/app/live-api) 中试用多模态 Live API 可能会有所帮助。要在 Google AI Studio 中使用 Live API，请选择 **Stream**。

## 模型对比

下表总结了 [Gemini 4 Live](/docs/models/gemini-4-live)、[Gemini 3.8 Live](/docs/models/gemini-3.8-live)、[Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking)、[Gemini 3.1 Flash Live Preview](/docs/models/gemini-3.1-flash-live-preview) 和 [Gemini 2.5 Flash Live Preview](/docs/models/gemini-2.5-flash-native-audio-preview-12-2025) 之间的主要差异：


| 功能 | Gemini 4 Live | Gemini 3.8 Live | Gemini 3.8 Live Extended Thinking | Gemini 3.1 Flash Live Preview | Gemini 2.5 Flash Live Preview |
| --- | --- | --- | --- | --- | --- |
| **[思考](/docs/live-api/thinking)** | 由 `thinkingLevel` 控制的统一端点。省略或设置为 `MINIMAL` 可获得快速的默认响应；设置为 `LOW`、`MEDIUM` 或 `HIGH` 可启用后台推理和思考摘要（`includeThoughts`）。不支持 `thinkingBudget` 和 `XHIGH`。 | 支持（交错推理）。不支持 `thinkingLevel`；请在设置中省略。 | 支持（可配置的后台推理：`low`、`medium`、`high`；不支持 `minimal`）。支持思考摘要（`includeThoughts`）。 | 使用 `thinkingLevel`（`minimal`、`low`、`medium`、`high`）。默认为 `minimal`，以优化最低延迟。 | 使用 `thinkingBudget` 设置思考 token 预算。 |
| **[接收响应](/api-reference/live#BidiGenerateContentServerContent)** | 单个服务器事件可以包含多个内容部分。当 `thinkingLevel` 为 `LOW`、`MEDIUM` 或 `HIGH` 时，请检查 `server_content.interaction_status`（`IN_PROGRESS` 与 `IDLE`），而不要只依赖 `turnComplete: true`。 | 单个服务器事件可以同时包含多个内容部分（例如 `inlineData` 和转写文本）。请确保你的代码处理每个事件中的所有部分，以免遗漏内容。 | 单个服务器事件可以同时包含多个内容部分。当异步推理处于活动状态时，`turnComplete: true` 并不表示会话空闲；请检查 `interaction_status`（`IN_PROGRESS` 与 `IDLE`）。 | 单个服务器事件可以同时包含多个内容部分（例如 `inlineData` 和转写文本）。请确保你的代码处理每个事件中的所有部分，以免遗漏内容。 | 每个服务器事件仅包含一个内容部分。各部分会在单独的事件中传递。 |
| **[客户端内容](/docs/live-api/capabilities#incremental-updates)** | `send_client_content` 在整个会话生命周期内均受支持，并可显式指定角色（`user` 或 `model`）。还支持在会话中途通过 [`send_context_update`](/docs/live-api/session-management#context-updates) 更新 `system_instruction` 和 `tools`。 | `send_client_content` 在整个会话生命周期内均受支持，并可显式指定角色（`user` 或 `model`）。`turn_complete=true` 会无条件中断生成。 | `send_client_content` 在整个会话生命周期内均受支持，并可显式指定角色（`user` 或 `model`）。`turn_complete=true` 会无条件中断生成。 | `send_client_content` 在整个会话生命周期内均受支持，并可显式指定角色（`user` 或 `model`）。`turn_complete=true` 会无条件中断生成。 | `send_client_content` 在整个对话过程中均受支持，用于发送增量内容更新并建立上下文。 |
| **[轮次覆盖范围](/api-reference/live#RealtimeInputConfig)** | 默认为 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`。模型的轮次包含检测到的音频活动和所有视频帧。 | 默认为 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`。模型的轮次包含检测到的音频活动和所有视频帧。 | 默认为 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`。模型的轮次包含检测到的音频活动和所有视频帧。 | 默认为 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`。模型的轮次包含检测到的音频活动和所有视频帧。 | 默认为 `TURN_INCLUDES_ONLY_ACTIVITY`。模型的轮次仅包含检测到的活动。 |
| **[自定义 VAD](/docs/live-api/capabilities#disable-automatic-vad)**（`activity_start`/`activity_end`） | 支持。禁用自动 VAD，并手动发送 `activityStart` 和 `activityEnd` 消息以控制轮次边界。 | 支持。禁用自动 VAD，并手动发送 `activityStart` 和 `activityEnd` 消息以控制轮次边界。 | 支持。禁用自动 VAD，并手动发送 `activityStart` 和 `activityEnd` 消息以控制轮次边界。 | 支持。禁用自动 VAD，并手动发送 `activityStart` 和 `activityEnd` 消息以控制轮次边界。 | 支持。禁用自动 VAD，并手动发送 `activityStart` 和 `activityEnd` 消息以控制轮次边界。 |
| **[自动 VAD 配置](/docs/live-api/capabilities#configure-automatic-vad)** | 支持（针对嘈杂 8kHz 音频采用升级的电话 VAD）。可配置 `start_of_speech_sensitivity`、`end_of_speech_sensitivity`、`prefix_padding_ms` 和 `silence_duration_ms`。 | 支持。可配置 `start_of_speech_sensitivity`、`end_of_speech_sensitivity`、`prefix_padding_ms` 和 `silence_duration_ms` 等参数。 | 支持。可配置 `start_of_speech_sensitivity`、`end_of_speech_sensitivity`、`prefix_padding_ms` 和 `silence_duration_ms` 等参数。 | 支持。可配置 `start_of_speech_sensitivity`、`end_of_speech_sensitivity`、`prefix_padding_ms` 和 `silence_duration_ms` 等参数。 | 支持。可配置 `start_of_speech_sensitivity`、`end_of_speech_sensitivity`、`prefix_padding_ms` 和 `silence_duration_ms` 等参数。 |
| **[异步函数调用](/docs/live-api/tools#async-function-calling)**（`behavior: NON_BLOCKING`） | 在默认/`MINIMAL` 模式下：同时支持 `NON_BLOCKING`（默认）和 `BLOCKING` 工具，以及函数响应调度。在 `LOW`/`MEDIUM`/`HIGH` 模式下：仅支持 `NON_BLOCKING`；不支持调度。 | 支持（默认）。设置 `behavior: NON_BLOCKING` 或使用向后兼容的阻塞模式（`behavior: BLOCKING`）。支持函数调度（`SILENT`、`WHEN_IDLE`、`INTERRUPTED`）。 | 支持（仅异步）。仅支持 `NON_BLOCKING` 执行。不支持阻塞模式和函数调度。 | 不支持。函数调用仅支持同步。模型会等待工具响应后再进行响应。 | 支持（同步和异步）。 |
| **[主动音频](/docs/live-api/capabilities#proactive-audio)与[主动视频](/docs/live-api/capabilities#proactive-video)** | 主动音频永久启用。支持主动视频（`proactive_video: true`）。 | 永久启用（`proactive_audio: false` 会返回错误）。不支持主动视频。 | 永久启用（`proactive_audio: false` 会返回错误）。不支持主动视频。 | 不支持 | 主动音频可配置（`proactive_audio: true`）。不支持主动视频。 |
| **[语音](/docs/live-api/capabilities#change-voice-and-language)** | 扩展语音库（超过 2,000 种预置语音）和自定义[语音复制](/docs/voice-replication)（Tier 3 项目）。不支持设计语音。 | 30 种预置语音。 | 30 种预置语音。 | 30 种预置语音。 | 30 种预置语音。 |
| **[情感对话](/docs/live-api/capabilities#affective-dialog)** | 不支持（已移除；请省略 `enable_affective_dialog`）。 | 不支持（已移除；请省略 `enable_affective_dialog`）。 | 不支持（已移除；请省略 `enable_affective_dialog`）。 | 不支持 | 支持。在会话配置中将 `enable_affective_dialog` 设置为 `true`。 |


要从 Gemini 3.8 Live 或 Gemini 3.8 Live Extended Thinking 迁移到 Gemini 4 Live，请参阅[迁移指南](/docs/models/gemini-4-live#migrating)。如需详细了解可配置的思考级别，请参阅 [Thinking in the Live API](/docs/live-api/thinking)。

## 建立连接

以下示例展示如何使用 API key 建立连接：


:::tabs

@tab Python

```python
import asyncio
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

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

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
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


## 交互模态

以下各节提供 Live API 中可用的不同输入和输出模态的示例及相关背景说明。

### 发送音频

音频需要以原始 PCM 数据发送（原始 16 位 PCM 音频，16kHz，小端序）。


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


### 音频格式

多模态 Live API 中的音频数据始终是原始、小端序的 16 位 PCM。音频输出始终使用 24kHz 的采样率。输入音频原生为 16kHz，但多模态 Live API 会在需要时重新采样，因此可以发送任何采样率。要传达输入音频的采样率，请将每个包含音频的 [Blob](/api-reference/generate-content#Resource:Content) 的 MIME 类型设置为 `audio/pcm;rate=16000` 之类的值。

### 接收音频

模型的音频响应以数据块的形式接收。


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


### 发送文本

可以使用 `send_realtime_input`（Python）或 `sendRealtimeInput`（JavaScript）发送文本。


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


### 发送视频

视频帧以单张图像（例如 JPEG 或 PNG）的形式按特定帧率发送（最高每秒 1 帧）。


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


#### 增量内容更新

使用增量更新可以发送文本输入、建立会话上下文或恢复会话上下文。对于较短的上下文，你可以发送逐轮交互，以表示确切的事件顺序：


:::note
 对于 Gemini 3.8 和 3.1 模型，如果你想在启动实时流之前使用 `send_client_content` 预置初始对话历史，请在会话配置的 `history_config` 中将 [`initial_history_in_client_content`](/api-reference/live#HistoryConfig) 设置为 `true`。你也可以在会话中途使用 `send_client_content` 追加结构化的文本轮次。 
:::


:::tabs

@tab Python

```python
turns = [
    {"role": "user", "parts": [{"text": "What is the capital of France?"}]},
    {"role": "model", "parts": [{"text": "Paris"}]},
]

await session.send_client_content(turns=turns, turn_complete=False)

turns = [{"role": "user", "parts": [{"text": "What is the capital of Germany?"}]}]

await session.send_client_content(turns=turns, turn_complete=True)
```

@tab JavaScript

```javascript
let inputTurns = [
  { "role": "user", "parts": [{ "text": "What is the capital of France?" }] },
  { "role": "model", "parts": [{ "text": "Paris" }] },
]

session.sendClientContent({ turns: inputTurns, turnComplete: false })

inputTurns = [{ "role": "user", "parts": [{ "text": "What is the capital of Germany?" }] }]

session.sendClientContent({ turns: inputTurns, turnComplete: true })
```

:::


**对于较长的上下文**，建议提供单条消息摘要，以便为后续交互腾出上下文窗口。有关加载会话上下文的另一种方法，请参阅[会话恢复](/docs/live-api/session-management#session-resumption)。

### 音频转写

除了模型响应之外，你还可以接收音频输出和音频输入的转写文本。

要启用模型音频输出的转写，请在设置配置中发送 `output_audio_transcription`。转写语言根据模型的响应推断。


:::tabs

@tab Python

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model = "gemini-4-live"

config = {
    "response_modalities": ["AUDIO"],
    "output_audio_transcription": {}
}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        message = "Hello? Gemini are you there?"

        await session.send_client_content(
            turns={"role": "user", "parts": [{"text": message}]}, turn_complete=True
        )

        async for response in session.receive():
            if response.server_content.model_turn:
                print("Model turn:", response.server_content.model_turn)
            if response.server_content.output_transcription:
                print("Transcript:", response.server_content.output_transcription.text)

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality } from '@google/genai';

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-4-live';

const config = {
  responseModalities: [Modality.AUDIO],
  outputAudioTranscription: {}
};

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
    config: config,
  });

  const inputTurns = 'Hello how are you?';
  session.sendClientContent({ turns: inputTurns });

  const turns = await handleTurn();

  for (const turn of turns) {
    if (turn.serverContent && turn.serverContent.outputTranscription) {
      console.debug('Received output transcription: %s\n', turn.serverContent.outputTranscription.text);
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


**要启用模型音频输入的转写**，请在设置配置中发送 `input_audio_transcription`。


:::tabs

@tab Python

```python
import asyncio
from pathlib import Path
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model = "gemini-4-live"

config = {
    "response_modalities": ["AUDIO"],
    "input_audio_transcription": {},
}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        audio_data = Path("16000.pcm").read_bytes()

        await session.send_realtime_input(
            audio=types.Blob(data=audio_data, mime_type='audio/pcm;rate=16000')
        )

        async for msg in session.receive():
            if msg.server_content.input_transcription:
                print('Transcript:', msg.server_content.input_transcription.text)

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality } from '@google/genai';
import * as fs from "node:fs";
import pkg from 'wavefile';
const { WaveFile } = pkg;

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-4-live';

const config = {
  responseModalities: [Modality.AUDIO],
  inputAudioTranscription: {}
};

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
    config: config,
  });

  // Send Audio Chunk
  const fileBuffer = fs.readFileSync("16000.wav");

  // Ensure audio conforms to API requirements (16-bit PCM, 16kHz, mono)
  const wav = new WaveFile();
  wav.fromBuffer(fileBuffer);
  wav.toSampleRate(16000);
  wav.toBitDepth("16");
  const base64Audio = wav.toBase64();

  // If already in correct format, you can use this:
  // const fileBuffer = fs.readFileSync("sample.pcm");
  // const base64Audio = Buffer.from(fileBuffer).toString('base64');

  session.sendRealtimeInput(
    {
      audio: {
        data: base64Audio,
        mimeType: "audio/pcm;rate=16000"
      }
    }
  );

  const turns = await handleTurn();
  for (const turn of turns) {
    if (turn.text) {
      console.debug('Received text: %s\n', turn.text);
    }
    else if (turn.data) {
      console.debug('Received inline data: %s\n', turn.data);
    }
    else if (turn.serverContent && turn.serverContent.inputTranscription) {
      console.debug('Received input transcription: %s\n', turn.serverContent.inputTranscription.text);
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


**要改进输入转写对特定术语的识别**（例如专有名词、品牌名或技术术语），请在 `input_audio_transcription` 中添加 `custom_vocabulary` 列表。你可以提供最多 1,000 个词条，但通常最多 100 个词条即可获得最佳效果。有关更多详细信息，请参阅[自定义词汇偏置](/docs/live-api/live-transcribe#custom-vocabulary-biasing)。


:::tabs

@tab Python

```python
config = {
    "response_modalities": ["AUDIO"],
    "input_audio_transcription": {
        "custom_vocabulary": ["Gemini", "Kubernetes", "BigQuery"],
    },
}
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  inputAudioTranscription: {
    customVocabulary: ['Gemini', 'Kubernetes', 'BigQuery'],
  },
};
```

:::


### 更改语音和语言

[Gemini 4 Live](/docs/models/gemini-4-live) 支持扩展语音库（超过 2,000 种预置语音）。你可以在 [Google AI Studio](https://aistudio.google.com/live?model=gemini-4-live) 中浏览并试听预置语音，也可以通过 `client.voices.list(type_=["prebuilt"])`（`ai.voices.list({ type: ["prebuilt"] })` / `GET /v1beta/voices?type=prebuilt`）以编程方式列出它们。对于 [Tier 3 项目](/docs/rate-limits#usage-tiers)，`gemini-4-live` 还支持使用[语音复制](/docs/voice-replication)创建的自定义复制语音。不支持设计语音（[Voice design](/docs/voice-design)）。

在 `speech_config.voice_config.prebuilt_voice_config` 中传入预置语音名称（或者在 `speech_config.voice_config.voice` 中传入预置名称、复制的 `voice_...` ID 或无状态的 `voicekey_...`）。在 `gemini-4-live`、`gemini-3.8-live` 和 `gemini-3.8-live-extended-thinking` 上，你还可以将 `language_code` 设置为 BCP-47 语言区域（包括区域性英语区域设置，如 `en-US`、`en-GB`、`en-AU`、`en-IN`、`en-NG` 和 `en-SG`），以控制语音语言和口音调理：


:::tabs

@tab Python

```python
config = {
    "response_modalities": ["AUDIO"],
    "speech_config": {
        "voice_config": {"prebuilt_voice_config": {"voice_name": "Kore"}},
        "language_code": "en-GB",
    },
}
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  speechConfig: {
    voiceConfig: { prebuiltVoiceConfig: { voiceName: "Kore" } },
    languageCode: "en-GB",
  },
};
```

:::


**如果只设置 `language_code` 而未指定 `voice_config`**，API 将使用默认语音（Zephyr）并采用你选择的语言区域。如果省略 `language_code`，预置语音默认使用 `en-US` 调理，这可能会覆盖提示词中的口音指令。旧版 Gemini 2.5 原生音频模型会自动选择语言，不支持设置 `language_code`。


:::note
如果你使用的是 `generateContent` API，可用语音集合会略有不同。有关 `generateContent` 音频生成语音，请参阅[语音生成指南](/docs/speech-generation#voices)。
:::

**多模态 Live API** 支持[多种语言](/docs/live-api/capabilities#supported-languages)。

## 原生音频能力

我们最新的模型 [Gemini 4 Live](/docs/models/gemini-4-live) 提供原生音频输出，可生成自然、逼真的语音，并改善了多语言表现。

### 思考

[Gemini 4 Live](/docs/models/gemini-4-live)（`gemini-4-live`）使用 `thinkingLevel` 在单个端点上控制推理深度：

*   省略 `thinkingLevel` 或设置为 `MINIMAL`，以获得低延迟的快速默认响应。
*   设置为 `LOW`、`MEDIUM` 或 `HIGH`，为复杂的多步骤代理任务启用后台推理。

对于旧版 Gemini 3.8 模型，`gemini-3.8-live` 不支持 `thinkingLevel`，需使用 `gemini-3.8-live-extended-thinking`（`low`、`medium`、`high`）。有关完整详情和代码示例，请参阅 [Thinking in the Live API](/docs/live-api/thinking)。


:::tabs

@tab Python

```python
model = "gemini-4-live"

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    thinking_config=types.ThinkingConfig(
        thinking_level="MEDIUM",
    )
)

async with client.aio.live.connect(model=model, config=config) as session:
    # Send audio input and receive audio
```

@tab JavaScript

```javascript
const model = 'gemini-4-live';
const config = {
  responseModalities: [Modality.AUDIO],
  thinkingConfig: {
    thinkingLevel: 'MEDIUM',
  },
};

async function main() {

  const session = await ai.live.connect({
    model: model,
    config: config,
    callbacks: ...,
  });

  // Send audio input and receive audio

  session.close();
}

await main();
```

:::


**此外**，你还可以通过在配置中将 `includeThoughts` 设置为 `true` 来启用思考摘要。有关更多信息，请参阅[接收思考摘要](/docs/thinking#summaries)：


:::tabs

@tab Python

```python
model = "gemini-4-live"

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    thinking_config=types.ThinkingConfig(
        thinking_level="HIGH",
        include_thoughts=True
    )
)
```

@tab JavaScript

```javascript
const model = 'gemini-4-live';
const config = {
  responseModalities: [Modality.AUDIO],
  thinkingConfig: {
    thinkingLevel: 'HIGH',
    includeThoughts: true,
  },
};
```

:::


### 情感对话

该功能让 Gemini 根据输入的表达方式和语气调整其响应风格。


:::note
仅在 Gemini 2.5 Flash Live 上受支持。已在 Gemini 4 Live、Gemini 3.8 Live 和 Gemini 3.8 Live Extended Thinking 中移除（请省略 `enable_affective_dialog`），Gemini 3.1 Flash Live Preview 不支持。
:::


**要使用情感对话**，请将 API 版本设置为 `v1beta`，并在设置消息中将 `enable_affective_dialog` 设置为 `true`：


:::tabs

@tab Python

```python
client = genai.Client(http_options={"api_version": "v1beta"})

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    enable_affective_dialog=True
)
```

@tab JavaScript

```javascript
const ai = new GoogleGenAI({ httpOptions: {"apiVersion": "v1beta"} });

const config = {
  responseModalities: [Modality.AUDIO],
  enableAffectiveDialog: true
};
```

:::


### 主动音频

启用该功能后，如果内容不相关，Gemini 可以主动决定不予回应。


:::note
在 Gemini 4 Live、Gemini 3.8 Live 和 Gemini 3.8 Live Extended Thinking 上永久启用（设置 `proactive_audio: false` 会返回错误）。在 Gemini 2.5 Flash Live 上可配置，Gemini 3.1 Flash Live Preview 不支持。
:::


**要使用该功能**，请将 API 版本设置为 `v1beta`，在设置消息中配置 `proactivity` 字段，并将 `proactive_audio` 设置为 `true`：


:::tabs

@tab Python

```python
client = genai.Client(http_options={"api_version": "v1beta"})

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    proactivity={'proactive_audio': True}
)
```

@tab JavaScript

```javascript
const ai = new GoogleGenAI({ httpOptions: {"apiVersion": "v1beta"} });

const config = {
  responseModalities: [Modality.AUDIO],
  proactivity: { proactiveAudio: true }
}
```

:::


### 主动视频


:::note
主动视频在 [Gemini 4 Live](/docs/models/gemini-4-live)（`gemini-4-live`）上受支持，默认关闭。它要求启用 `proactive_audio`（`gemini-4-live` 上默认启用）并将 `turn_coverage` 设置为 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`（默认）或 `TURN_INCLUDES_ALL_INPUT`。生成频率会随视频帧率提高而增加，并增加 token 用量。
:::


**启用 `proactivity.proactive_video` 后**，在使用 `send_realtime_input` 流式传输摄像头帧或屏幕捕获时，Gemini 4 Live 会观看视频流，并在你工作期间保持安静。只有当场景发生变化且视觉帮助有用时（例如发现遗漏的步骤或描述进入画面的新物体），它才会主动开口。


:::tabs

@tab Python

```python
client = genai.Client(http_options={"api_version": "v1beta"})

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    proactivity=types.ProactivityConfig(
        proactive_audio=True,
        proactive_video=True,
    ),
)
```

@tab JavaScript

```javascript
const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const config = {
  responseModalities: [Modality.AUDIO],
  proactivity: {
    proactiveAudio: true,
    proactiveVideo: true,
  },
};
```

:::

## 实时翻译

Live API 支持对语音对话进行实时、低延迟的翻译。该功能让你可以构建实时的语音到语音翻译应用。

有关更多信息和示例，请参阅[实时翻译指南](/docs/live-api/live-translate)。

## 语音活动检测（VAD）

语音活动检测（VAD）使模型能够识别某人何时在说话。这对于创建自然的对话至关重要，因为它允许用户随时打断模型。

当 VAD 检测到打断时，正在进行的生成会被取消并丢弃。只有已经发送给客户端的信息会保留在会话历史中。随后服务器会发送一条 [`BidiGenerateContentServerContent`](/api-reference/live#BidiGenerateContentServerContent) 消息来报告此次打断。

接着，Gemini 服务器会丢弃所有待处理的函数调用，并发送一条包含已取消调用 ID 的 `BidiGenerateContentServerContent` 消息。


:::tabs

@tab Python

```python
async for response in session.receive():
    if response.server_content.interrupted is True:
        # The generation was interrupted

        # If realtime playback is implemented in your application,
        # you should stop playing audio and clear queued playback here.
```

@tab JavaScript

```javascript
const turns = await handleTurn();

for (const turn of turns) {
  if (turn.serverContent && turn.serverContent.interrupted) {
    // The generation was interrupted

    // If realtime playback is implemented in your application,
    // you should stop playing audio and clear queued playback here.
  }
}
```

:::


### 自动 VAD

默认情况下，模型会对连续的音频输入流自动执行 VAD。可以通过[设置配置](/api-reference/live#BidiGenerateContentSetup)中的 [`realtimeInputConfig.automaticActivityDetection`](/api-reference/live#AutomaticActivityDetection) 字段来配置 VAD。

当音频流暂停超过一秒时（例如用户关闭了麦克风），应发送 [`audioStreamEnd`](/api-reference/live#BidiGenerateContentRealtimeInput) 事件以刷新所有缓存的音频。客户端可以随时恢复发送音频数据。


:::tabs

@tab Python

```python
# example audio file to try:
# URL = "https://storage.googleapis.com/generativeai-downloads/data/hello_are_you_there.pcm"
# !wget -q $URL -O sample.pcm
import asyncio
from pathlib import Path
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model = "gemini-4-live"

config = {"response_modalities": ["AUDIO"]}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        audio_bytes = Path("sample.pcm").read_bytes()

        await session.send_realtime_input(
            audio=types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
        )

        # if stream gets paused, send:
        # await session.send_realtime_input(audio_stream_end=True)

        async for response in session.receive():
            if response.text is not None:
                print(response.text)

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
// example audio file to try:
// URL = "https://storage.googleapis.com/generativeai-downloads/data/hello_are_you_there.pcm"
// !wget -q $URL -O sample.pcm
import { GoogleGenAI, Modality } from '@google/genai';
import * as fs from "node:fs";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-4-live';
const config = { responseModalities: [Modality.AUDIO] };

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
    config: config,
  });

  // Send Audio Chunk
  const fileBuffer = fs.readFileSync("sample.pcm");
  const base64Audio = Buffer.from(fileBuffer).toString('base64');

  session.sendRealtimeInput(
    {
      audio: {
        data: base64Audio,
        mimeType: "audio/pcm;rate=16000"
      }
    }

  );

  // if stream gets paused, send:
  // session.sendRealtimeInput({ audioStreamEnd: true })

  const turns = await handleTurn();
  for (const turn of turns) {
    if (turn.text) {
      console.debug('Received text: %s\n', turn.text);
    }
    else if (turn.data) {
      console.debug('Received inline data: %s\n', turn.data);
    }
  }

  session.close();
}

async function main() {
  await live().catch((e) => console.error('got error', e));
}

await main();
```

使用 `send_realtime_input` 时，API 会根据 VAD 自动对音频做出响应。`send_client_content` 会按顺序将消息添加到模型上下文，而 `send_realtime_input` 则以牺牲确定性顺序为代价来优化响应速度。

:::


### 自动 VAD 配置

要更好地控制 VAD 活动，你可以配置以下参数。有关更多信息，请参阅 [API 参考](/api-reference/live#AutomaticActivityDetection)。


:::tabs

@tab Python

```python
from google.genai import types

config = {
    "response_modalities": ["AUDIO"],
    "realtime_input_config": {
        "automatic_activity_detection": {
            "disabled": False, # default
            "start_of_speech_sensitivity": types.StartSensitivity.START_SENSITIVITY_LOW,
            "end_of_speech_sensitivity": types.EndSensitivity.END_SENSITIVITY_LOW,
            "prefix_padding_ms": 20,
            "silence_duration_ms": 100,
        }
    }
}
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality, StartSensitivity, EndSensitivity } from '@google/genai';

const config = {
  responseModalities: [Modality.AUDIO],
  realtimeInputConfig: {
    automaticActivityDetection: {
      disabled: false, // default
      startOfSpeechSensitivity: StartSensitivity.START_SENSITIVITY_LOW,
      endOfSpeechSensitivity: EndSensitivity.END_SENSITIVITY_LOW,
      prefixPaddingMs: 20,
      silenceDurationMs: 100,
    }
  }
};
```

:::


### 混合 VAD

混合 VAD 结合了自动 VAD（稳健的语音起始检测）和手动 VAD（低延迟的响应定稿）的优点。

在此配置中：

1. **自动 VAD 在服务器端保持启用**。服务器会自动检测用户语音的开始，并使用前缀填充来避免裁掉话语的开头。
2. 客户端使用**客户端 VAD** 来检测用户何时停止说话。
3. 当客户端 VAD 检测到语音结束时，它会向服务器发送
   [`audio_stream_end`](/api-reference/live#BidiGenerateContentRealtimeInput)
   信号。
4. 服务器会将 `audio_stream_end` 信号视为立即定稿的提示，绕过默认的服务器端静音检测
   延迟，以最小延迟返回转写文本和模型响应。
5. 如果客户端 VAD 未能触发，服务器端 VAD 会作为
   后备机制来检测语音结束。

请注意，如果客户端 VAD 阈值设置得过于激进，可能会导致语音被截断。不过，这种方法可以避免手动 VAD 可能出现的开头截断问题。


:::tabs

@tab Python

```python
# Set up with automatic VAD enabled (default)
config = {
    "response_modalities": ["AUDIO"],
}

async with client.aio.live.connect(model=model, config=config) as session:
    # Send audio data normally
    await session.send_realtime_input(
        audio=types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
    )

    # When client-side VAD detects the end of speech, send:
    await session.send_realtime_input(audio_stream_end=True)
```

@tab JavaScript

```javascript
// Set up with automatic VAD enabled (default)
const config = {
  responseModalities: [Modality.AUDIO],
};

// Send audio data normally
session.sendRealtimeInput({
  audio: {
    data: base64Audio,
    mimeType: "audio/pcm;rate=16000"
  }
});

// When client-side VAD detects the end of speech, send:
session.sendRealtimeInput({ audioStreamEnd: true });
```

:::


### 禁用自动 VAD

或者，你也可以在设置消息中将 `realtimeInputConfig.automaticActivityDetection.disabled` 设置为 `true` 来禁用自动 VAD。在此配置中，客户端负责检测用户语音并在适当的时候发送 [`activityStart`](/api-reference/live#BidiGenerateContentRealtimeInput) 和 [`activityEnd`](/api-reference/live#BidiGenerateContentRealtimeInput) 消息。此配置中不发送 `audioStreamEnd`，而是由 `activityEnd` 消息标记流的任何中断。


:::tabs

@tab Python

```python
config = {
    "response_modalities": ["AUDIO"],
    "realtime_input_config": {"automatic_activity_detection": {"disabled": True}},
}

async with client.aio.live.connect(model=model, config=config) as session:
    # ...
    await session.send_realtime_input(activity_start=types.ActivityStart())
    await session.send_realtime_input(
        audio=types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
    )
    await session.send_realtime_input(activity_end=types.ActivityEnd())
    # ...
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  realtimeInputConfig: {
    automaticActivityDetection: {
      disabled: true,
    }
  }
};

session.sendRealtimeInput({ activityStart: {} })

session.sendRealtimeInput(
  {
    audio: {
      data: base64Audio,
      mimeType: "audio/pcm;rate=16000"
    }
  }

);

session.sendRealtimeInput({ activityEnd: {} })
```

:::


### 理解 VAD 参数及其对质量的影响

使用自动 VAD 时，有两个关键参数控制音频在发送给模型之前如何分割为语音轮次：

- **`prefixPaddingMs`**：在检测到语音*之前*要包含的音频量。这种“回溯”可确保模型捕捉到语音的完整起始部分，包括可能在 VAD 触发之前就开始的第一个音节。值为 `0` 可能导致词首被截断。
- **`silenceDurationMs`**：服务器在结束语音轮次之前等待静音持续的时间。这决定了系统对句子中间自然停顿（例如思考、呼吸或从句边界）的容忍程度。

#### `silenceDurationMs` 对音频质量的影响

`silenceDurationMs` 的值直接影响模型接收处理的音频块的大小和完整性：

- **推荐（500ms–800ms）：** 能取得良好的平衡——模型可以收到完整且上下文丰富的音频块，同时保持合理的延迟。服务器的内部默认值约为 800ms。
- **过低（例如 100ms–200ms）：** 系统会在自然停顿期间结束语音轮次，将单句话语拆分成多个小的音频片段。模型会单独接收这些片段，从而丢失跨片段的上下文，导致转写和响应质量下降。
- **过高（例如 2000ms+）：** 系统会在用户停止说话后等待很长时间，增加模型响应前的感知延迟。

#### 手动（客户端）VAD 的最佳实践

当你禁用自动 VAD 并通过自己的客户端语音检测来管理 `activityStart`/`activityEnd` 信号时，请注意服务器内置的音频缓冲机制将被绕过。这意味着：

1. **无语音前缓冲：** 服务器不再在检测到的语音开始之前前置音频。你的客户端应在发送 `activityStart` 之前包含足够的音频上下文。
2. **无静音容忍：** 服务器会立即响应你的 `activityEnd` 信号，不再额外等待。如果你的客户端 VAD 使用了激进的语音结束阈值（例如 200ms 静音），语音可能会在自然停顿期间被中途截断。

要在使用手动 VAD 时保持音频质量，请将客户端语音活动检测器的语音结束静音阈值设置为至少 **500ms**。低于此值的阈值通常会导致音频碎片化，从而降低转写和模型响应质量。

## Token 计数

你可以在返回的服务器消息的 [usageMetadata](/api-reference/live#LiveUsageMetadata) 字段中找到消耗的总 token 数。


:::tabs

@tab Python

```python
async for message in session.receive():
    # The server will periodically send messages that include UsageMetadata.
    if message.usage_metadata:
        usage = message.usage_metadata
        print(
            f"Used {usage.total_token_count} tokens in total. Response token breakdown:"
        )
        for detail in usage.response_tokens_details:
            match detail:
                case types.ModalityTokenCount(modality=modality, token_count=count):
                    print(f"{modality}: {count}")
```

@tab JavaScript

```javascript
const turns = await handleTurn();

for (const turn of turns) {
  if (turn.usageMetadata) {
    console.debug('Used %s tokens in total. Response token breakdown:\n', turn.usageMetadata.totalTokenCount);

    for (const detail of turn.usageMetadata.responseTokensDetails) {
      console.debug('%s\n', detail);
    }
  }
}
```

:::


## 媒体分辨率

你可以在会话配置中设置 `mediaResolution` 字段，为输入媒体指定媒体分辨率：


:::tabs

@tab Python

```python
from google.genai import types

config = {
    "response_modalities": ["AUDIO"],
    "media_resolution": types.MediaResolution.MEDIA_RESOLUTION_LOW,
}
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality, MediaResolution } from '@google/genai';

const config = {
    responseModalities: [Modality.AUDIO],
    mediaResolution: MediaResolution.MEDIA_RESOLUTION_LOW,
};
```

:::


`mediaResolution` 可应用于包含音频、视频或图像输入的多模态会话。虽然 `mediaResolution` 会调整视觉输入每帧的 token 分配，但在所有分辨率设置下，音频流都按固定的每秒速率进行 token 化。有关更多信息，请参阅[媒体分辨率](/docs/media-resolution)指南。

## 使用限制

在规划项目时，请考虑多模态 Live API 的以下限制。

### 响应模态

原生音频模型仅支持 `AUDIO` 响应模态。如果你需要以文本形式获取模型响应，请使用[输出音频转写](/docs/live-api/capabilities#audio-transcription)功能。

### 客户端身份验证

多模态 Live API 默认仅提供服务器到服务器的身份验证。如果你使用[客户端到服务器方式](/docs/live-api#implementation-approach)实现多模态 Live API 应用，则需要使用[临时 token](/docs/live-api/ephemeral-tokens) 来降低安全风险。

### 会话时长

仅音频会话限制为 15 分钟，音频加视频会话限制为 2 分钟。不过，你可以配置不同的[会话管理技术](/docs/live-api/session-management)，以无限延长会话时长。

### 上下文窗口

会话的上下文窗口限制为：

- [原生音频输出](/docs/live-api/capabilities#native-audio-output)模型为 128k token
- 其他多模态 Live API 模型为 32k token

## 支持的语言

多模态 Live API 支持以下 99 种语言。


:::note
[原生音频输出](/docs/live-api/capabilities#native-audio-output)模型可以在对话过程中自然地切换语言。你还可以在系统指令中指定语言，以限制其使用语言。
:::


| 语言 | BCP-47 代码 | 语言 | BCP-47 代码 |
| :--- | :--- | :--- | :--- |
| 南非荷兰语 | `af` | 拉脱维亚语 | `lv` |
| 阿坎语 | `ak` | 立陶宛语 | `lt` |
| 阿尔巴尼亚语 | `sq` | 马其顿语 | `mk` |
| 阿姆哈拉语 | `am` | 马来语 | `ms` |
| 阿拉伯语 | `ar` | 马拉雅拉姆语 | `ml` |
| 亚美尼亚语 | `hy` | 马耳他语 | `mt` |
| 阿萨姆语 | `as` | 毛利语 | `mi` |
| 阿塞拜疆语 | `az` | 马拉地语 | `mr` |
| 巴斯克语 | `eu` | 蒙古语 | `mn` |
| 白俄罗斯语 | `be` | 尼泊尔语 | `ne` |
| 孟加拉语 | `bn` | 挪威语 | `no`, `nb` |
| 波斯尼亚语 | `bs` | 奥里亚语 | `or` |
| 保加利亚语 | `bg` | 奥罗莫语 | `om` |
| 缅甸语 | `my` | 普什图语 | `ps` |
| 加泰罗尼亚语 | `ca` | 波斯语 | `fa` |
| 宿务语 | `ceb` | 波兰语 | `pl` |
| 中文（简体） | `zh-Hans` | 葡萄牙语（巴西） | `pt-BR` |
| 中文（繁体） | `zh-Hant` | 葡萄牙语（葡萄牙） | `pt-PT` |
| 克罗地亚语 | `hr` | 旁遮普语 | `pa` |
| 捷克语 | `cs` | 克丘亚语 | `qu` |
| 丹麦语 | `da` | 罗马尼亚语 | `ro` |
| 荷兰语 | `nl` | 罗曼什语 | `rm` |
| 英语 | `en`, `en-US`, `en-GB`, `en-AU`, `en-IN`, `en-NG`, `en-SG` | 俄语 | `ru` |
| 爱沙尼亚语 | `et` | 塞尔维亚语 | `sr` |
| 法罗语 | `fo` | 信德语 | `sd` |
| 菲律宾语 | `fil` | 僧伽罗语 | `si` |
| 芬兰语 | `fi` | 斯洛伐克语 | `sk` |
| 法语 | `fr` | 斯洛文尼亚语 | `sl` |
| 加利西亚语 | `gl` | 索马里语 | `so` |
| 格鲁吉亚语 | `ka` | 南索托语 | `st` |
| 德语 | `de` | 西班牙语 | `es` |
| 希腊语 | `el` | 斯瓦希里语 | `sw` |
| 古吉拉特语 | `gu` | 瑞典语 | `sv` |
| 豪萨语 | `ha` | 塔吉克语 | `tg` |
| 希伯来语 | `he` | 泰米尔语 | `ta` |
| 印地语 | `hi` | 泰卢固语 | `te` |
| 匈牙利语 | `hu` | 泰语 | `th` |
| 冰岛语 | `is` | 茨瓦纳语 | `tn` |
| 印尼语 | `id` | 土耳其语 | `tr` |
| 爱尔兰语 | `ga` | 土库曼语 | `tk` |
| 意大利语 | `it` | 乌克兰语 | `uk` |
| 日语 | `ja` | 乌尔都语 | `ur` |
| 卡纳达语 | `kn` | 乌兹别克语 | `uz` |
| 哈萨克语 | `kk` | 越南语 | `vi` |
| 高棉语 | `km` | 威尔士语 | `cy` |
| 基尼亚卢旺达语 | `rw` | 西弗里西亚语 | `fy` |
| 韩语 | `ko` | 沃洛夫语 | `wo` |
| 库尔德语 | `ku` | 约鲁巴语 | `yo` |
| 吉尔吉斯语 | `ky` | 祖鲁语 | `zu` |
| 老挝语 | `lo` |  |  |

## 后续步骤

-   阅读 [Thinking in the Live API](/docs/live-api/thinking)、[工具使用](/docs/live-api/tools)和[会话管理](/docs/live-api/session-management)指南，了解高效使用 Live API 的基本信息。
- 在 [Google AI Studio](https://aistudio.google.com/app/live) 中试用多模态 Live API。
-   有关 Live API 模型的更多信息，请参阅模型页面上的 [Gemini 4 Live](/docs/models/gemini-4-live) 和 [Gemini 4 Live Translate](/docs/models/gemini-4-live-translate)。
- 在 [Live API 示例手册](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_LiveAPI.ipynb)、[Live API Tools 示例手册](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_LiveAPI_tools.ipynb) 和 [Live API 入门脚本](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_started_LiveAPI.py) 中尝试更多示例。
