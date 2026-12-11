---
title: Live 实时转写
description: 使用 Gemini Transcribe Live 1 通过 Live API 进行低延迟流式语音转文字，涵盖临时与最终转写、VAD 策略、词汇偏置与参数参考。
updated: 2026-12-11
---

Gemini Live API 基于 [`gemini-transcribe-live-1`](/docs/models/gemini-transcribe-live-1) 提供低延迟的流式语音转文字能力。你可以通过 WebSocket 或 Google Gen AI SDK 流式传输 8 kHz 或 16 kHz 的 PCM 音频，从而获得覆盖 88 种语言的临时转写与最终转写。

[在 AI Studio 中试用](https://aistudio.google.com/live?model=gemini-transcribe-live-1)[打开 Colab 示例手册](https://github.com/google-gemini/cookbook)[使用编程智能体技能](/docs/coding-agents#gemini-live-api-dev)

借助 Gemini Live API，[Agora](https://docs.agora.io/en/ai/models/asr/gemini)、
[Fishjam](https://docs.fishjam.io/tutorials/gemini-live-integration)、
[LiveKit](https://docs.livekit.io/agents/models/stt/gemini/)、
[Pipecat](https://docs.pipecat.ai/api-reference/server/services/stt/google) 与
[Vercel](https://vercel.com/docs/ai-gateway/modalities/speech-to-text) 和
[Vision Agents](https://visionagents.ai/integrations/stt/gemini)
等开发者平台让开发者可以轻松构建并部署高性能的语音驱动界面。这些平台在幕后管理复杂的实时媒体流式传输
基础设施，使开发者能够完全专注于
打磨用户体验。

## Live 智能体与实时转写的区别

虽然两者都使用 Live API 的双向流式连接，但实时转写（Live Transcription）是专用的低延迟语音识别流水线，而不是对话式智能体。

| 特性 | Live 智能体 | 实时转写 |
| :--- | :--- | :--- |
| **主要角色** | 能聆听、推理并出声回应的对话助手。 | 将传入音频转写为文字的实时语音转文字流水线。 |
| **响应模态** | 语音和文本（`response_modalities=["AUDIO"]`）。 | 流式文本转写（`response_modalities=["TEXT"]`）。 |
| **交互方式** | 基于轮次的对话，支持停顿检测与打断。 | 说话人讲话时进行连续流式处理。 |
| **支持的功能** | 函数调用、Google 搜索、系统指令，以及在 `gemini-4-live` 上支持带语音偏置（`custom_vocabulary`）的输入音频转写。 | 语音偏置（`custom_vocabulary`）、语言检测、自动/手动/混合 VAD、智能转写、语音编辑（`source_text`）。 |
| **输入流** | 多模态：音频、视频、图像、文本。 | 音频输入（8 kHz 或 16 kHz 的原始 16 位 PCM）。 |

## 快速开始

以下示例演示如何使用 `gemini-transcribe-live-1` 建立双向流式会话并接收实时转写。

:::tabs

@tab Python

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model = "gemini-transcribe-live-1"

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=[],  # Automatic language detection
    ),
)

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session established with Live Transcription")

        # Receive transcription events
        async for response in session.receive():
            server_content = response.server_content
            if server_content and server_content.input_transcription:
                print("Transcript:", server_content.input_transcription.text)

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality } from '@google/genai';

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-transcribe-live-1';

const config = {
  responseModalities: [Modality.TEXT],
  inputAudioTranscription: {
    languageCodes: [], // Automatic language detection
  },
};

async function main() {
  const session = await ai.live.connect({
    model: model,
    config: config,
    callbacks: {
      onopen: () => console.log('Connected to Live Transcription'),
      onmessage: (message) => {
        const content = message.serverContent;
        if (content?.inputTranscription) {
          console.log('Transcript:', content.inputTranscription.text);
        }
      },
      onerror: (e) => console.error('Error:', e.message),
      onclose: (e) => console.log('Connection closed:', e.reason),
    },
  });
}

await main();
```

@tab WebSockets

```javascript
const API_KEY = "YOUR_API_KEY";
const MODEL_NAME = "gemini-transcribe-live-1";
const WS_URL = `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=${API_KEY}`;

const websocket = new WebSocket(WS_URL);

websocket.onopen = () => {
  console.log('WebSocket connected');

  const setupMessage = {
    setup: {
      model: `models/${MODEL_NAME}`,
      generationConfig: {
        responseModalities: ['TEXT'],
      },
      inputAudioTranscription: {
        languageCodes: []
      }
    }
  };
  websocket.send(JSON.stringify(setupMessage));
};

websocket.onmessage = (event) => {
  const response = JSON.parse(event.data);
  const content = response.serverContent;
  if (content?.inputTranscription) {
    console.log('Transcript:', content.inputTranscription.text);
  }
};
```

:::

## 临时转写与最终转写

音频流入 Live API 时，服务器会在 `server_content` 中发出两个互补的转写字段：

*   **`interim_input_transcription`**：低延迟的推测性部分假设，在说话人讲话过程中持续更新。这些部分更新出现得很快，延迟极小。可使用 `interim_input_transcription` 渲染响应灵敏的实时界面字幕或预览字幕。
*   **`input_transcription`**：最终转写，在说话人停顿、轮次完成或语音定稿时发出。在 `"VERBATIM"` 模式下，该文本代表模型对该语音片段的权威转写（调用方会将其追加到自己的转写缓冲区）。在 `"SMART"` 模式下，它返回本会话到目前为止累计的、经过清理和格式化的完整转写（调用方用它替换自己的活动转写缓冲区）。

以下示例演示如何展示流式的临时部分转写并提交最终转写：

:::tabs

@tab Python

```python
async def receive_transcripts(session):
    async for response in session.receive():
        server_content = response.server_content
        if not server_content:
            continue

        # Real-time interim hypothesis (updates dynamically as user speaks)
        if server_content.interim_input_transcription:
            interim_text = server_content.interim_input_transcription.text
            print(f"\r[Interim] {interim_text}", end="", flush=True)

        # Finalized transcript (emitted on speech completion)
        if server_content.input_transcription:
            final_text = server_content.input_transcription.text
            print(f"\n[Final] {final_text}")
```

@tab JavaScript

```javascript
const callbacks = {
  onmessage: (message) => {
    const content = message.serverContent;
    if (!content) return;

    if (content.interimInputTranscription) {
      // Update live subtitle preview on screen
      renderInterimPreview(content.interimInputTranscription.text);
    }

    if (content.inputTranscription) {
      // Replace active transcript buffer in SMART mode, or append in VERBATIM mode
      commitFinalTranscript(content.inputTranscription.text ?? '');
    }
  },
};
```

@tab WebSockets

```javascript
websocket.onmessage = (event) => {
  const response = JSON.parse(event.data);
  const content = response.serverContent;
  if (content?.interimInputTranscription) {
    console.log('[Interim]:', content.interimInputTranscription.text);
  }
  if (content?.inputTranscription) {
    console.log('[Final]:', content.inputTranscription.text);
  }
};
```

:::

## 发送音频

以 16 kHz 或 8 kHz（电话语音）流式传输原始 16 位 PCM 音频。`gemini-transcribe-live-1` 能应对嘈杂环境、背景交谈、简短回答以及字母数字编码。

*   **音频格式：** 16 kHz 或 8 kHz 的原始 16 位 PCM（单声道，小端序）。
*   **分块大小：** 100 ms 一块（16 kHz 下为 1,024 至 2,048 帧，或 8 kHz 下为 800 帧）。
*   **MIME 类型：** `audio/pcm;rate=16000` 或 `audio/pcm;rate=8000`（与你的采样率一致）。

:::tabs

@tab Python

```python
# Stream a raw PCM audio chunk
await session.send_realtime_input(
    audio=types.Blob(
        data=audio_chunk_bytes,
        mime_type="audio/pcm;rate=16000"
    )
)

# Signal the end of the audio stream when finished
await session.send_realtime_input(audio_stream_end=True)
```

@tab JavaScript

```javascript
// Send base64-encoded PCM audio chunk
session.sendRealtimeInput({
  audio: {
    data: audioChunkBase64,
    mimeType: 'audio/pcm;rate=16000'
  }
});

// Signal stream end
session.sendRealtimeInput({
  audioStreamEnd: true
});
```

@tab WebSockets

```javascript
// Send base64-encoded PCM audio chunk
websocket.send(JSON.stringify({
  realtimeInput: {
    audio: {
      data: audioChunkBase64,
      mimeType: 'audio/pcm;rate=16000'
    }
  }
}));

// Signal stream end
websocket.send(JSON.stringify({
  realtimeInput: {
    audioStreamEnd: true
  }
}));
```

:::

## 转写功能

### 自动语言检测

省略 `language_codes` 或传入 `language_codes=[]`，即可在 88 种语言之间自动检测所说的语言，包括多语言语音和语码转换（code-switching）。

:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=[],
    ),
)
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.TEXT],
  inputAudioTranscription: {
    languageCodes: [],
  },
};
```

@tab WebSockets

```javascript
const setupMessage = {
  setup: {
    model: 'models/gemini-transcribe-live-1',
    generationConfig: {
      responseModalities: ['TEXT'],
    },
    inputAudioTranscription: {
      languageCodes: [],
    },
  },
};
websocket.send(JSON.stringify(setupMessage));
```

:::

### 指定语言提示

提供显式的 BCP-47 语言代码（例如西班牙语用 `["es-ES"]`，法语用 `["fr-FR"]`），可将识别偏向特定语言（请参阅[支持的语言](/docs/live-api/live-transcribe#supported-languages)）。

:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=["es-ES"],
    ),
)
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.TEXT],
  inputAudioTranscription: {
    languageCodes: ['es-ES'],
  },
};
```

@tab WebSockets

```javascript
const setupMessage = {
  setup: {
    model: 'models/gemini-transcribe-live-1',
    generationConfig: {
      responseModalities: ['TEXT'],
    },
    inputAudioTranscription: {
      languageCodes: ['es-ES'],
    },
  },
};
websocket.send(JSON.stringify(setupMessage));
```

:::

### 自定义词汇偏置

在 `custom_vocabulary` 中传入最多 1,000 个领域术语、品牌名称或专有名词，以提升对特定术语的识别效果。

:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=[],
        custom_vocabulary=["Gemini", "Kubernetes", "BigQuery"],
    ),
)
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.TEXT],
  inputAudioTranscription: {
    languageCodes: [],
    customVocabulary: ['Gemini', 'Kubernetes', 'BigQuery'],
  },
};
```

@tab WebSockets

```javascript
const setupMessage = {
  setup: {
    model: 'models/gemini-transcribe-live-1',
    generationConfig: {
      responseModalities: ['TEXT'],
    },
    inputAudioTranscription: {
      languageCodes: [],
      customVocabulary: ['Gemini', 'Kubernetes', 'BigQuery'],
    },
  },
};
websocket.send(JSON.stringify(setupMessage));
```

:::

### 智能转写

通过 `input_audio_transcription` 中的 `mode` 参数配置转写输出的格式：

*   **`VERBATIM`（默认）**：生成逐字精确的转写，保留原始填充词（"um"、"uh"、"like"）、重复内容和口误。
*   **`SMART`（智能转写）**：对转写进行清理和结构化，以提升可读性：
    *   **去除不流畅表达**：移除填充词、口吃和口误。
    *   **内联自我纠正**：自然地处理口头更正。
    *   **结构化格式**：自动格式化列表、项目符号、数字、日期和段落分隔。
    *   **语法与大小写**：应用自然的大写和标点打磨。
    *   **语音编辑（默认启用）**：跨轮次应用口述的编辑、重写和格式化命令，并可选择以现有 `source_text` 作为初始内容。

:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        mode="SMART",
    ),
)
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.TEXT],
  inputAudioTranscription: {
    mode: 'SMART',
  },
};
```

@tab WebSockets

```javascript
const setupMessage = {
  setup: {
    model: 'models/gemini-transcribe-live-1',
    generationConfig: {
      responseModalities: ['TEXT'],
    },
    inputAudioTranscription: {
      mode: 'SMART',
    },
  },
};
websocket.send(JSON.stringify(setupMessage));
```

:::

:::warning
切换到 `mode: "SMART"` 后，`server_content.input_transcription.text` 会在每一轮返回**到目前为止整个会话的累计转写**，而不是每个片段的增量。请更新你的客户端，让每个最终化的 `input_transcription` **替换**其活动转写缓冲区，而不是追加，否则先前的轮次会被重复。
:::

### 语音编辑

只要 `input_audio_transcription` 中启用了智能转写模式（`mode: "SMART"`），语音编辑就会默认开启。在整个会话中，服务器会维护一个活动文本上下文，对口述的编辑、格式化或重写指令应用到该文本，并在 `server_content.input_transcription` 中发出完整的替换文本。

你可以从空白文本框开始语音编辑会话（只设置 `mode: "SMART"`），也可以使用可选的 `source_text` 字段（最大 64 KiB）预填充现有的参考文本。请注意，`interim_input_transcription` 会在用户说话时流式输出字面上的口述指令；请等待 `input_transcription` 再更新你的文档缓冲区，并将未设置的 `input_transcription.text`（例如执行 "Delete everything" 之后）视为 `""`。

#### 启用语音编辑

在 `input_audio_transcription` 中将 `mode` 设置为 `"SMART"`，即可跨轮次默认启用语音编辑。如果你希望用户的口述指令从第一轮就编辑已有文本，请在会话设置期间通过 `source_text`（最大 64 KiB）传入该文本。

:::tip
将语音编辑与[手动 VAD（按住说话）](/docs/live-api/live-transcribe#manual-vad-push-to-talk)配合使用（设置 `automatic_activity_detection.disabled = True` 并显式发送 `activity_start` 与 `activity_end` 信号），这样在思考编辑指令时的自然停顿就不会让轮次提前切分。
:::

:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            disabled=True
        )
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(
        mode="SMART",  # Voice editing is enabled by default in SMART mode
        # Optional: pre-populate existing text to edit on the first turn
        source_text="The meeting is at 2:00 PM tomorrow in building 42.",
    ),
)
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.TEXT],
  realtimeInputConfig: {
    automaticActivityDetection: {
      disabled: true,
    },
  },
  inputAudioTranscription: {
    mode: 'SMART', // Voice editing is enabled by default in SMART mode
    // Optional: pre-populate existing text to edit on the first turn
    sourceText: 'The meeting is at 2:00 PM tomorrow in building 42.',
  },
};
```

@tab WebSockets

```javascript
const setupMessage = {
  setup: {
    model: 'models/gemini-transcribe-live-1',
    generationConfig: {
      responseModalities: ['TEXT'],
    },
    realtimeInputConfig: {
      automaticActivityDetection: {
        disabled: true,
      },
    },
    inputAudioTranscription: {
      mode: 'SMART', // Voice editing is enabled by default in SMART mode
      // Optional: pre-populate existing text to edit on the first turn
      sourceText: 'The meeting is at 2:00 PM tomorrow in building 42.',
    },
  },
};
websocket.send(JSON.stringify(setupMessage));
```

:::

#### 语音编辑提示示例

语音编辑支持定向替换、语气调整、列表格式化、追加新的口述文本以及删除操作：

| 编辑类型 | 活动 `source_text` | 口述音频 prompt | 输出（`input_transcription.text`） |
| --- | --- | --- | --- |
| **定向替换** | "The meeting is at 2:00 PM tomorrow in building 42." | "Change the time to 3:30 PM and mention video conferencing is available." | "The meeting is at 3:30 PM tomorrow in building 42, with video conferencing available." |
| **语气与风格转换** | "The new park downtown is finally open, and I've heard it has some really cool features." | "Make it sound more formal." | "The new downtown park has officially opened and reportedly features several impressive amenities." |
| **结构化格式** | "We need to review the Q3 budget, finalize the launch timeline, and send the recap email." | "Format the action items as a numbered list." | We need to: 1. Review the Q3 budget 2. Finalize the launch timeline 3. Send the recap email |
| **追加口述内容** | "Hi Alex, thanks for sending over the design doc." | "Add a sentence asking if we can review the latency numbers tomorrow morning." | "Hi Alex, thanks for sending over the design doc. Can we review the latency numbers tomorrow morning?" |
| **删除** | "Let's schedule the sync for Monday afternoon. We also need to invite the security team." | "Delete the second sentence." | "Let's schedule the sync for Monday afternoon." |

#### 多轮语音编辑

当 `mode` 设置为 `"SMART"` 时，实时转写会话会默认跨轮次维护并传递活动文本上下文——无论从空白文本框开始（省略 `source_text`），还是通过 `source_text` 预置初始文本：

1.  **会话设置**：在 `input_audio_transcription` 中设置 `mode: "SMART"`。如果用户要编辑已有文本，可选择提供初始 `source_text`；如果省略 `source_text`，会话默认以空的文本上下文开始。
2.  **第一轮**：如果省略了 `source_text`，第一个口述轮次将口述出初始文本（并应用任何内联编辑）。如果提供了 `source_text`，第一个口述轮次会编辑该初始 `source_text`。无论哪种情况，服务器都会在 `server_content.input_transcription` 中发出完整的最终文本。
3.  **后续轮次**：每个最终化的轮次结束后，服务器会自动将活动文本上下文推进到上一轮最终化的 `input_transcription`。同一会话中的每个新的口述轮次都会编辑或追加到最新文本，无需重新连接或重新发送 `source_text`。请注意，`source_text` 仅在会话设置期间被接受——如果用户在会话中途手动用键盘编辑，请使用更新后的 `source_text` 重新连接以同步状态。

例如，在一个以 `source_text` 预置的多轮会话中：

*   **设置中的初始 `source_text`**：`"The new park downtown is finally open, and I've heard it has some really cool features."`（如果设置时省略了 `source_text`，则由用户在初始轮次中口述这句话。）
*   **第 1 轮口述音频**：`"Make it more professional."`
    *   **第 1 轮 `input_transcription.text`**：`"The new downtown park has officially opened and features several impressive amenities."`

*   **第 2 轮口述音频**：`"Add a sentence inviting the team to visit on Friday."`
    *   **第 2 轮 `input_transcription.text`**：`"The new downtown park has officially opened and features several impressive amenities. Please join the team for a visit this Friday."`

:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            disabled=True
        )
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(
        mode="SMART",
        source_text="The new park downtown is finally open, and I've heard it has some really cool features.",
    ),
)

async with client.aio.live.connect(model=model, config=config) as session:
    # Turn 1: edits the initial source_text ("Make it more professional.")
    await session.send_realtime_input(activity_start=types.ActivityStart())
    for chunk in turn1_pcm_chunks:
        await session.send_realtime_input(
            audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
        )
    await session.send_realtime_input(activity_end=types.ActivityEnd())

    async for response in session.receive():
        sc = response.server_content
        if sc and sc.input_transcription:
            print("Turn 1 result:", sc.input_transcription.text or "")
        if sc and (sc.generation_complete or sc.turn_complete):
            break

    # Turn 2: automatically edits Turn 1's finalized output
    # ("Add a sentence inviting the team to visit on Friday.")
    await session.send_realtime_input(activity_start=types.ActivityStart())
    for chunk in turn2_pcm_chunks:
        await session.send_realtime_input(
            audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
        )
    await session.send_realtime_input(activity_end=types.ActivityEnd())

    async for response in session.receive():
        sc = response.server_content
        if sc and sc.input_transcription:
            print("Turn 2 result:", sc.input_transcription.text or "")
        if sc and (sc.generation_complete or sc.turn_complete):
            break
```

@tab JavaScript

```javascript
let resolveTurnDone;
const waitForTurn = () => new Promise((resolve) => { resolveTurnDone = resolve; });

const session = await ai.live.connect({
  model,
  config: {
    responseModalities: [Modality.TEXT],
    realtimeInputConfig: {
      automaticActivityDetection: {
        disabled: true,
      },
    },
    inputAudioTranscription: {
      mode: 'SMART',
      sourceText:
        "The new park downtown is finally open, and I've heard it has some really cool features.",
    },
  },
  callbacks: {
    onmessage: (message) => {
      const sc = message.serverContent;
      if (sc?.inputTranscription) {
        console.log('Result:', sc.inputTranscription.text ?? '');
      }
      if (sc?.generationComplete || sc?.turnComplete) {
        resolveTurnDone?.();
      }
    },
  },
});

// Turn 1: edits the initial sourceText ("Make it more professional.")
let turnDone = waitForTurn();
session.sendRealtimeInput({ activityStart: {} });
for (const chunkBase64 of turn1Chunks) {
  session.sendRealtimeInput({
    audio: { data: chunkBase64, mimeType: 'audio/pcm;rate=16000' },
  });
}
session.sendRealtimeInput({ activityEnd: {} });
await turnDone;

// Turn 2: after Turn 1 completes, Turn 2 automatically edits Turn 1's
// finalized transcript without resending sourceText
turnDone = waitForTurn();
session.sendRealtimeInput({ activityStart: {} });
for (const chunkBase64 of turn2Chunks) {
  session.sendRealtimeInput({
    audio: { data: chunkBase64, mimeType: 'audio/pcm;rate=16000' },
  });
}
session.sendRealtimeInput({ activityEnd: {} });
await turnDone;
```

@tab WebSockets

```javascript
let resolveTurnDone;
const waitForTurn = () => new Promise((resolve) => { resolveTurnDone = resolve; });

websocket.onmessage = (event) => {
  const sc = JSON.parse(event.data).serverContent;
  if (sc?.inputTranscription) {
    console.log('Result:', sc.inputTranscription.text ?? '');
  }
  if (sc?.generationComplete || sc?.turnComplete) {
    resolveTurnDone?.();
  }
};

// 1. Seed initial sourceText once in the setup message
websocket.send(JSON.stringify({
  setup: {
    model: 'models/gemini-transcribe-live-1',
    generationConfig: {
      responseModalities: ['TEXT'],
    },
    realtimeInputConfig: {
      automaticActivityDetection: {
        disabled: true,
      },
    },
    inputAudioTranscription: {
      mode: 'SMART',
      sourceText:
        "The new park downtown is finally open, and I've heard it has some really cool features.",
    },
  },
}));

// 2. Turn 1: edits the initial sourceText
let turnDone = waitForTurn();
websocket.send(JSON.stringify({ realtimeInput: { activityStart: {} } }));
websocket.send(JSON.stringify({
  realtimeInput: {
    audio: { data: turn1ChunkBase64, mimeType: 'audio/pcm;rate=16000' },
  },
}));
websocket.send(JSON.stringify({ realtimeInput: { activityEnd: {} } }));
await turnDone;

// 3. Turn 2: after Turn 1 completes, the next spoken turn
// automatically operates on Turn 1's finalized output
turnDone = waitForTurn();
websocket.send(JSON.stringify({ realtimeInput: { activityStart: {} } }));
websocket.send(JSON.stringify({
  realtimeInput: {
    audio: { data: turn2ChunkBase64, mimeType: 'audio/pcm;rate=16000' },
  },
}));
websocket.send(JSON.stringify({ realtimeInput: { activityEnd: {} } }));
await turnDone;
```

:::

## 语音活动检测（VAD）策略

### 自动 VAD（默认）

服务端自动语音活动检测会识别说话人开始和停止讲话的时刻，同时过滤背景噪音和杂谈。

### 混合 VAD

[混合 VAD](/docs/live-api/capabilities#hybrid-vad)将服务端的自动语音起始检测与客户端的语音结束检测相结合，实现零延迟的轮次定稿：

1.  **服务端自动 VAD 保持启用**，以准确检测语音起始并加上前置音频填充，防止句首词被截断。
2.  **客户端 VAD 检测静音**：当本地设备上的 VAD 检测到说话人已停止讲话时，客户端立即发送 `audio_stream_end` 信号。
3.  **快速定稿**：服务器将 `audio_stream_end` 视为立即定稿轮次的提示，绕过服务端默认的静音等待时间，以极低的延迟返回最终转写。
4.  **回退机制**：如果客户端 VAD 未能触发，服务端 VAD 会作为自动回退机制生效。

:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(),
)

async with client.aio.live.connect(model=model, config=config) as session:
    # Stream audio chunks...
    await session.send_realtime_input(
        audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
    )

    # When client-side VAD detects end of speech, send audio_stream_end:
    await session.send_realtime_input(audio_stream_end=True)
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.TEXT],
  inputAudioTranscription: {},
};

// Stream audio...
session.sendRealtimeInput({
  audio: { data: chunkBase64, mimeType: 'audio/pcm;rate=16000' }
});

// When client VAD detects end of speech, send audioStreamEnd:
session.sendRealtimeInput({
  audioStreamEnd: true
});
```

@tab WebSockets

```javascript
const setupMessage = {
  setup: {
    model: 'models/gemini-transcribe-live-1',
    generationConfig: {
      responseModalities: ['TEXT'],
    },
    inputAudioTranscription: {},
  },
};
websocket.send(JSON.stringify(setupMessage));

// Stream audio...
websocket.send(JSON.stringify({
  realtimeInput: {
    audio: { data: chunkBase64, mimeType: 'audio/pcm;rate=16000' }
  }
}));

// When client VAD detects end of speech, send audioStreamEnd:
websocket.send(JSON.stringify({
  realtimeInput: {
    audioStreamEnd: true
  }
}));
```

:::

### 手动 VAD（按住说话）

对于对讲机式界面或按住说话按钮，请完全禁用自动 VAD，并使用 `activity_start` 和 `activity_end` 显式控制轮次边界：

:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            disabled=True
        )
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(),
)

async with client.aio.live.connect(model=model, config=config) as session:
    # Button pressed: signal speech start
    await session.send_realtime_input(activity_start=types.ActivityStart())

    # Stream audio chunks...
    await session.send_realtime_input(audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000"))

    # Button released: signal speech end
    await session.send_realtime_input(activity_end=types.ActivityEnd())
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.TEXT],
  realtimeInputConfig: {
    automaticActivityDetection: {
      disabled: true,
    },
  },
  inputAudioTranscription: {},
};

// Signal speech start
session.sendRealtimeInput({ activityStart: {} });

// Stream audio...

// Signal speech end
session.sendRealtimeInput({ activityEnd: {} });
```

@tab WebSockets

```javascript
const setupMessage = {
  setup: {
    model: 'models/gemini-transcribe-live-1',
    generationConfig: {
      responseModalities: ['TEXT'],
    },
    realtimeInputConfig: {
      automaticActivityDetection: {
        disabled: true,
      },
    },
    inputAudioTranscription: {},
  },
};
websocket.send(JSON.stringify(setupMessage));

// Button pressed: signal speech start
websocket.send(JSON.stringify({
  realtimeInput: {
    activityStart: {},
  },
}));

// Stream audio...
websocket.send(JSON.stringify({
  realtimeInput: {
    audio: { data: chunkBase64, mimeType: 'audio/pcm;rate=16000' },
  },
}));

// Button released: signal speech end
websocket.send(JSON.stringify({
  realtimeInput: {
    activityEnd: {},
  },
}));
```

:::

## 客户端应用中的临时 token

对于客户端到服务器类应用（例如直接从麦克风流式传输的移动应用或 Web 应用），请使用[临时 token](/docs/live-api/ephemeral-tokens)，以免在客户端代码中暴露 API 密钥。

在发起客户端连接之前，先在服务器上创建一个受约束的临时 token：

:::tabs

@tab Python

```python
import datetime
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
expire_time = datetime.datetime.now(tz=datetime.timezone.utc) + datetime.timedelta(minutes=30)

token = client.auth_tokens.create(
    config={
        "uses": 1,
        "expire_time": expire_time,
        "live_connect_constraints": {
            "model": "gemini-transcribe-live-1",
            "config": {
                "response_modalities": ["TEXT"],
                "input_audio_transcription": {
                    "language_codes": [],
                },
            },
        },
    }
)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from '@google/genai';

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const expireTime = new Date(Date.now() + 30 * 60 * 1000).toISOString();

const token = await client.authTokens.create({
  config: {
    uses: 1,
    expireTime: expireTime,
    liveConnectConstraints: {
      model: 'gemini-transcribe-live-1',
      config: {
        responseModalities: ['TEXT'],
        inputAudioTranscription: {
          languageCodes: [],
        },
      },
    },
  },
});
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/auth_tokens" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "uses": 1,
    "expireTime": "YYYY-MM-DDTHH:MM:SSZ",
    "bidiGenerateContentSetup": {
      "model": "models/gemini-transcribe-live-1",
      "generationConfig": {
        "responseModalities": ["TEXT"]
      },
      "inputAudioTranscription": {
        "languageCodes": []
      }
    }
  }'
```

:::

:::important
使用临时 token 连接的原生 WebSocket 客户端必须使用 `BidiGenerateContentConstrained` 端点（连接到 `BidiGenerateContent` 会失败并返回 `WS 1008`）：

**端点：**`wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContentConstrained?access_token=${EPHEMERAL_TOKEN}`
:::

## 支持的语言

Gemini Transcribe Live 1 支持 88 种语言的自动语言检测和语码转换，包括以下 BCP-47 区域设置：

| 语言 | BCP-47 代码 | 语言 | BCP-47 代码 |
| :--- | :--- | :--- | :--- |
| 南非荷兰语 | `af-ZA` | 日语 | `ja-JP` |
| 阿姆哈拉语 | `am-ET` | 爪哇语 | `jv-ID` |
| 阿拉伯语（埃及） | `ar-EG` | 佛得角克里奥尔语 | `kea-CV` |
| 亚美尼亚语 | `hy-AM` | 卡纳达语 | `kn-IN` |
| 阿萨姆语 | `as-IN` | 哈萨克语 | `kk-KZ` |
| 阿塞拜疆语 | `az-AZ` | 韩语 | `ko-KR` |
| 白俄罗斯语 | `be-BY` | 吉尔吉斯语 | `ky-KG` |
| 孟加拉语（孟加拉国） | `bn-BD` | 拉脱维亚语 | `lv-LV` |
| 孟加拉语（印度） | `bn-IN` | 林加拉语 | `ln-CD` |
| 波斯尼亚语 | `bs-BA` | 立陶宛语 | `lt-LT` |
| 保加利亚语 | `bg-BG` | 马其顿语 | `mk-MK` |
| 阿罗蒙语（保加利亚） | `rup-BG` | 马来语 | `ms-MY` |
| 缅甸语 | `my-MM` | 马拉雅拉姆语 | `ml-IN` |
| 粤语（繁体） | `yue-Hant-HK` | 马耳他语 | `mt-MT` |
| 加泰罗尼亚语 | `ca-ES` | 普通话（简体中文） | `cmn-Hans-CN` |
| 宿务语 | `ceb` | 马拉地语 | `mr-IN` |
| 中高棉语 | `km-KH` | 蒙古语 | `mn-MN` |
| 克罗地亚语 | `hr-HR` | 尼泊尔语 | `ne-NP` |
| 捷克语 | `cs-CZ` | 挪威语 | `nb-NO` |
| 丹麦语 | `da-DK` | 奥里亚语 | `or-IN` |
| 荷兰语 | `nl-NL` | 波兰语 | `pl-PL` |
| 英语（英国） | `en-GB` | 葡萄牙语（巴西） | `pt-BR` |
| 英语（印度） | `en-IN` | 葡萄牙语（葡萄牙） | `pt-PT` |
| 英语（美国） | `en-US` | 旁遮普语 | `pa-IN` |
| 爱沙尼亚语 | `et-EE` | 旁遮普语（古木基文） | `pa-Guru-IN` |
| 波斯语 | `fa-IR` | 罗马尼亚语 | `ro-RO` |
| 菲律宾语 | `fil-PH` | 俄语 | `ru-RU` |
| 芬兰语 | `fi-FI` | 塞尔维亚语 | `sr-RS` |
| 法语 | `fr-FR` | 信德语（阿拉伯文） | `sd-Arab-IN` |
| 加利西亚语 | `gl-ES` | 斯洛伐克语 | `sk-SK` |
| 格鲁吉亚语 | `ka-GE` | 斯洛文尼亚语 | `sl-SI` |
| 德语 | `de-DE` | 西班牙语（拉丁美洲） | `es-419` |
| 希腊语 | `el-GR` | 西班牙语（美国） | `es-US` |
| 古吉拉特语 | `gu-IN` | 斯瓦希里语（肯尼亚） | `sw-KE` |
| 豪萨语 | `ha-NG` | 瑞典语 | `sv-SE` |
| 希伯来语 | `he-IL` | 塔吉克语 | `tg-TJ` |
| 印地语 | `hi-IN` | 泰卢固语 | `te-IN` |
| 匈牙利语 | `hu-HU` | 泰语 | `th-TH` |
| 冰岛语 | `is-IS` | 土耳其语 | `tr-TR` |
| 印度尼西亚语 | `id-ID` | 乌克兰语 | `uk-UA` |
| 意大利语 | `it-IT` | 乌兹别克语 | `uz-UZ` |
| 越南语 | `vi-VN` |  |  |

## 参数参考

使用 `input_audio_transcription` 和 `realtime_input_config` 中的字段配置实时转写：

| 参数 | 类型 | 说明 |
| :--- | :--- | :--- |
| `language_codes` | 字符串数组 | BCP-47 语言代码（例如 `["en-US"]`）。如果省略或为空（`[]`），模型会自动检测语言并处理多语言语音。 |
| `custom_vocabulary` | 字符串数组 | 最多 1,000 个自定义术语、缩写、品牌名称或专有名词，用于对语音识别进行偏置。 |
| `mode` | 字符串 | 转写模式：`"VERBATIM"`（默认）或 `"SMART"`（智能转写）。设置为 `"SMART"` 时，模型会移除填充词、格式化列表、纠正不流畅表达，并默认跨轮次启用语音编辑。 |
| `source_text` | 字符串 | *（仅智能模式）* 可选的初始参考文本（最大 64 KiB），可通过口述语音指令对其进行编辑、重写或格式化。要求 `mode` 设置为 `"SMART"`。在多轮会话中会自动更新为上一轮最终化的转写。 |
| `automatic_activity_detection.disabled` | 布尔值 | 设为 `true` 可禁用自动语音活动检测，并手动发送 `activityStart` 和 `activityEnd` 信号。 |

### 服务器响应字段

| 字段 | 说明 |
| :--- | :--- |
| `server_content.interim_input_transcription` | 低延迟的临时部分转写假设，在用户活跃讲话期间持续发出。在 `"SMART"` 模式下，它流式输出的是字面上的口述指令，而不是编辑后的文档，因此不要用临时文本覆盖你的活动文档缓冲区。 |
| `server_content.input_transcription` | 语音轮次结束时发出的最终、权威的输入转写，并在可用时附带检测到的 BCP-47 `language_code`。在 `"SMART"` 模式下，它包含本会话到目前为止完整的更新后替换文本（替换先前轮次的文本；而 `"VERBATIM"` 只发出当前语音片段）。如果一次语音编辑清空了所有文本，`text` 将不被设置（请视为 `""`）。 |

## 限制

*   **会话时长：** 实时转写会话支持最长 10 分钟的连续流式传输。
*   **说话人分离：** 实时流式会话不支持说话人分离（speaker diarization）。如需说话人分离，请使用非流式的[音频转写](/docs/transcribe#speaker-diarization)端点。
*   **词级时间戳：** Live API 不支持词级时间戳。Live API 流式输出临时和最终的语句转写（`interim_input_transcription` 和 `input_transcription`），不包含时间戳偏移。如需词级时间戳，请使用 [Gemini Transcribe 1](/docs/transcribe#word-timestamps)。
*   **自定义词汇：** `custom_vocabulary` 最多支持 1,000 个术语。
*   **不支持的参数：** 在 Live API 的 `input_audio_transcription` 中设置 `word_timestamp=true` 或 `diarization=true`，在所有模式下都会返回 `400 INVALID_ARGUMENT`。
*   **语音编辑（`source_text`）：** 当 `mode` 设置为 `"SMART"` 时，跨轮次语音编辑默认启用。仅当 `mode` 显式设为 `"SMART"` 时，才支持在 `input_audio_transcription` 中传入初始 `source_text`，且 `source_text` 最大为 64 KiB（65,536 字节）。实时 `"SMART"` 语音编辑每轮输出实际上限为 8,192 个 token，因此编辑长文档（约 30+ KiB）时输出可能会被静默截断。

## 后续步骤

*   查看 [Gemini Transcribe Live 1 模型页面](/docs/models/gemini-transcribe-live-1)，了解规格、定价和迁移说明。
*   阅读 [Gemini Transcribe 文档](/docs/transcribe)，了解非流式音频文件。
*   阅读 [Live API 概览](/docs/live-api)，了解对话式语音智能体。
*   阅读 [Live 翻译指南](/docs/live-api/live-translate)，了解实时语音到语音翻译。
*   查看[定价页面](/docs/pricing#gemini-transcribe-live-1)，了解 Live API 流式传输定价。
*   浏览 [Live API 能力指南](/docs/live-api/capabilities)。
