---
title: Live 实时翻译
description: 使用 gemini-4-live-translate 在 70 多种语言之间进行低延迟实时语音到语音翻译，并了解配置、临时令牌与超时处理。
updated: 2026-12-11
---

Gemini Live API 借助 [`gemini-4-live-translate`](/docs/models/gemini-4-live-translate) 模型，支持 70 多种语言之间的低延迟实时语音到语音翻译。通过为 Live API 配置翻译设置，你可以用一种语言流式发送音频，并以另一种语言接收翻译后的音频输出，实现无缝的实时语音到语音翻译。

[在 AI Studio 中试用](https://aistudio.google.com/live?model=gemini-4-live-translate)[从 GitHub 克隆示例](https://github.com/google-gemini/gemini-live-api-examples)[使用编码智能体技能](/docs/coding-agents#gemini-live-api-dev)

## Live 智能体与 Live 实时翻译

尽管两者都使用 Live API，但实时翻译的心智模型与对话式实时智能体交互不同。

| Live 智能体 | Live 实时翻译 |
| :--- | :--- |
| **模型充当助手。** 它会倾听、推理并代表你采取行动。 | **模型充当口译员。** 它的行为像一个实时翻译流水线。 |
| **使用基于轮次的交互。** 依赖停顿、意图检测，并处理打断。 | **使用持续的流式处理。** 说话人说话时即进行翻译，无需等待轮次。 |
| **支持工具与智能体。** 原生支持函数调用、Google 搜索和指令。 | **仅支持翻译。** 纯低延迟翻译；支持用系统指令引导翻译，但不支持工具。 |
| **完全多模态。** 支持文本、音频、视频和图像输入。 | **音频受限。** 输入仅限音频，以确保严格的实时延迟阈值。 |
| **细粒度配置。** 使用生成、语音、工具和系统指令。 | **简化配置。** 设置 `target_language_code`、`echo_target_language`、可选的 `speech_config`（用于预置语音）以及可选的 `system_instruction`。 |

## 入门

以下示例展示如何初始化客户端、使用翻译配置连接 Live API、从文件（`sample_16k.pcm`）流式发送 16kHz 16 位单声道 PCM 音频、接收翻译后的音频与转写文本，并干净地关闭会话。


:::note
Live API 会话在**客户端不活动 120 秒**后会自动关闭（WebSocket `1008`，HTTP `409 ABORTED`）。请在 setup 完成后始终尽快开始流式发送音频，并在完成后关闭会话。参见[会话生命周期与不活动超时](/docs/live-api/live-translate#session-lifecycle)。
:::


:::tabs

@tab Python

```python
import asyncio
import contextlib
from pathlib import Path
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})

model = "gemini-4-live-translate"
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    input_audio_transcription=types.AudioTranscriptionConfig(),
    output_audio_transcription=types.AudioTranscriptionConfig(),
    translation_config=types.TranslationConfig(
        target_language_code="pl",
        echo_target_language=True,
    ),
)

# 16kHz, 16-bit (2 bytes/sample), mono PCM: 100ms = 3,200 bytes
CHUNK_SIZE = 3200
CHUNK_DURATION_SECONDS = 0.1


async def receive_loop(session):
    # Wrap session.receive() in a loop so the task continues receiving across
    # multiple turns or pauses until cancelled or the session closes.
    while True:
        async for response in session.receive():
            if response.go_away:
                print(f"Server GoAway received; time left: {response.go_away.time_left}")
            if response.server_content:
                if (
                    response.server_content.input_transcription
                    and response.server_content.input_transcription.text
                ):
                    print(f"Input transcript: {response.server_content.input_transcription.text}")
                if (
                    response.server_content.output_transcription
                    and response.server_content.output_transcription.text
                ):
                    print(f"Output transcript: {response.server_content.output_transcription.text}")
                if response.server_content.model_turn:
                    for part in response.server_content.model_turn.parts:
                        if part.inline_data:
                            audio_data = part.inline_data.data
                            # Play or process the 24kHz PCM translated audio chunk
                            print(f"Received audio chunk ({len(audio_data)} bytes)")


async def main():
    pcm_data = Path("sample_16k.pcm").read_bytes()

    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session started with translation")
        receiver = asyncio.create_task(receive_loop(session))
        try:
            for i in range(0, len(pcm_data), CHUNK_SIZE):
                if receiver.done():
                    break
                chunk = pcm_data[i : i + CHUNK_SIZE]
                await session.send_realtime_input(
                    audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
                )
                await asyncio.sleep(CHUNK_DURATION_SECONDS)

            if not receiver.done():
                # Signal end of the current audio stream and allow final output to arrive
                await session.send_realtime_input(audio_stream_end=True)
                await asyncio.sleep(5)
        finally:
            receiver.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await receiver
        # Exiting the async context manager closes the WebSocket cleanly (1000)


if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import fs from 'node:fs';
import { GoogleGenAI, Modality } from '@google/genai';

const ai = new GoogleGenAI({ httpOptions: { apiVersion: 'v1beta' } });
const model = 'gemini-4-live-translate';
const config = {
  responseModalities: [Modality.AUDIO],
  inputAudioTranscription: {},
  outputAudioTranscription: {},
  translationConfig: {
    targetLanguageCode: 'pl',
    echoTargetLanguage: true,
  },
};

// 16kHz, 16-bit (2 bytes/sample), mono PCM: 100ms = 3,200 bytes
const CHUNK_SIZE = 3200;
const CHUNK_DURATION_MS = 100;
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function main() {
  const pcmData = fs.readFileSync('sample_16k.pcm');
  let closed = false;

  const session = await ai.live.connect({
    model,
    config,
    callbacks: {
      onopen: () => console.debug('Opened'),
      onmessage: (message) => {
        if (message.goAway) {
          console.warn('Server GoAway received; time left:', message.goAway.timeLeft);
        }
        const content = message.serverContent;
        if (content?.inputTranscription?.text) {
          console.log('Input transcript:', content.inputTranscription.text);
        }
        if (content?.outputTranscription?.text) {
          console.log('Output transcript:', content.outputTranscription.text);
        }
        if (content?.modelTurn?.parts) {
          for (const part of content.modelTurn.parts) {
            if (part.inlineData) {
              const audioBytes = Buffer.from(part.inlineData.data, 'base64');
              // Play or process the 24kHz PCM translated audio chunk
              console.debug(`Received audio chunk (${audioBytes.length} bytes)`);
            }
          }
        }
      },
      onerror: (e) => console.error('Error:', e.message),
      onclose: (e) => {
        closed = true;
        console.debug(`Closed (code=${e.code}, reason=${e.reason})`);
      },
    },
  });

  console.debug('Session started with translation');
  try {
    for (let offset = 0; offset < pcmData.length; offset += CHUNK_SIZE) {
      if (closed) {
        break;
      }
      const chunk = pcmData.subarray(offset, offset + CHUNK_SIZE);
      session.sendRealtimeInput({
        audio: {
          data: chunk.toString('base64'),
          mimeType: 'audio/pcm;rate=16000',
        },
      });
      await sleep(CHUNK_DURATION_MS);
    }

    if (!closed) {
      // Signal end of the current audio stream and allow final output to arrive
      session.sendRealtimeInput({ audioStreamEnd: true });
      await sleep(5000);
    }
  } finally {
    if (!closed) {
      session.close();
    }
  }
}

await main();
```

@tab WebSockets

```javascript
import fs from 'node:fs';

const API_KEY = process.env.GEMINI_API_KEY;
const MODEL_NAME = 'gemini-4-live-translate';
const WS_URL = `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=${API_KEY}`;

// 16kHz, 16-bit (2 bytes/sample), mono PCM: 100ms = 3,200 bytes
const CHUNK_SIZE = 3200;
const CHUNK_DURATION_MS = 100;
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const pcmData = fs.readFileSync('sample_16k.pcm');
const websocket = new WebSocket(WS_URL);

async function streamAudioAndClose() {
  for (let offset = 0; offset < pcmData.length; offset += CHUNK_SIZE) {
    if (websocket.readyState !== WebSocket.OPEN) {
      return;
    }
    const chunk = pcmData.subarray(offset, offset + CHUNK_SIZE);
    websocket.send(JSON.stringify({
      realtimeInput: {
        audio: {
          data: chunk.toString('base64'),
          mimeType: 'audio/pcm;rate=16000',
        },
      },
    }));
    await sleep(CHUNK_DURATION_MS);
  }

  if (websocket.readyState === WebSocket.OPEN) {
    websocket.send(JSON.stringify({ realtimeInput: { audioStreamEnd: true } }));
    await sleep(5000);
    websocket.close(1000, 'Done');
  }
}

websocket.onopen = () => {
  console.log('WebSocket Connected');

  const setupMessage = {
    setup: {
      model: `models/${MODEL_NAME}`,
      inputAudioTranscription: {},
      outputAudioTranscription: {},
      generationConfig: {
        responseModalities: ['AUDIO'],
        translationConfig: {
          targetLanguageCode: 'pl',
          echoTargetLanguage: true,
        },
      },
    },
  };
  websocket.send(JSON.stringify(setupMessage));
};

websocket.onmessage = async (event) => {
  const raw = typeof event.data === 'string' ? event.data : await event.data.text();
  const response = JSON.parse(raw);

  if (response.setupComplete) {
    streamAudioAndClose().catch((err) => {
      console.error('Streaming error:', err);
      if (websocket.readyState === WebSocket.OPEN) {
        websocket.close(1000, 'Streaming error');
      }
    });
    return;
  }

  if (response.goAway) {
    console.warn('Server GoAway received; time left:', response.goAway.timeLeft);
  }

  if (response.serverContent) {
    const content = response.serverContent;
    if (content.inputTranscription?.text) {
      console.log('Input transcript:', content.inputTranscription.text, `(${content.inputTranscription.languageCode ?? 'unknown'})`);
    }
    if (content.outputTranscription?.text) {
      console.log('Output transcript:', content.outputTranscription.text, `(${content.outputTranscription.languageCode ?? 'unknown'})`);
    }
    if (content.modelTurn?.parts) {
      for (const part of content.modelTurn.parts) {
        if (part.inlineData) {
          const audioBytes = Buffer.from(part.inlineData.data, 'base64');
          // Play or process the 24kHz PCM translated audio chunk
          console.debug(`Received audio chunk (${audioBytes.length} bytes)`);
        }
      }
    }
  }
};

websocket.onerror = (event) => {
  console.error('WebSocket error:', event.message ?? event);
};

websocket.onclose = (event) => {
  console.log(`WebSocket closed (code=${event.code}, reason=${event.reason})`);
};
```

:::


## 发送音频

要流式发送用于翻译的语音输入，请发送原始的小端序 16 位 PCM 音频。

* **输入音频格式**：16kHz 的原始 16 位 PCM（单声道，小端序）。
* **输出音频格式**：24kHz 的原始 16 位 PCM（单声道，小端序）。
* **块大小与延迟**：以 100ms 的块发送音频。


:::note
翻译仅支持音频输入，不支持文本输入。
:::


以下示例展示如何向会话发送音频块。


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

@tab WebSockets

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
  }
}
```

:::


## 配置

要启用翻译，你必须在会话设置期间的 `generationConfig` 中指定 `translationConfig`。

### setup 消息配置

`setup` 消息支持 [`systemInstruction`](/docs/live-api/live-translate#system-instructions)，以便在会话开始时提供自定义翻译上下文（例如术语表、术语和语体）。

`setup` 消息还支持以下字段以启用转写：

* **`inputAudioTranscription`**：一个对象，存在时会让模型发送输入音频的文本转写。
* **`outputAudioTranscription`**：一个对象，存在时会让模型发送输出（翻译后）音频的文本转写。

`translationConfig` 支持以下字段：

* **`targetLanguageCode`**：希望模型翻译成的语言的 [BCP-47 语言代码](/docs/live-api/live-translate#supported-languages)（例如 `"pl"` 表示波兰语，`"es"` 表示西班牙语）。默认为 `"en"`。
* **`echoTargetLanguage`**：布尔值，指示应如何处理已经是目标语言的输入音频。若设为 `true`，模型会复述（跟读）已经是目标语言的输入音频。若设为 `false`，当输入语音已是目标语言时，模型会保持沉默。默认为 `false`。

在 `generationConfig` 内与 `translationConfig` 同级，你还可以设置 `speechConfig`：

* **`speechConfig.voiceConfig.prebuiltVoiceConfig.voiceName`**（可选）：来自扩展语音库（超过 2,000 种预置语音）的预置语音名称，用于会话中所有翻译音频。省略时，模型默认使用即时语音复刻来模仿每位说话人的音色、语速和音高。不支持通过 Voices API（`POST /v1beta/voices`）创建的语音。

以下是 setup 消息结构的示例：

```json
{
  "setup": {
    "model": "models/gemini-4-live-translate",
    "systemInstruction": {
      "parts": [
        {
          "text": "Translate for a conference audience using formal Spanish (usted/ustedes). Always translate 'deployment pipeline' as 'canalización de despliegue' and keep product names like 'Cloud Run' untranslated."
        }
      ]
    },
    "inputAudioTranscription": {},
    "outputAudioTranscription": {},
    "generationConfig": {
      "responseModalities": [
        "AUDIO"
      ],
      "translationConfig": {
        "targetLanguageCode": "es",
        "echoTargetLanguage": false
      }
    }
  }
}
```

### 为翻译音频选择语音

默认情况下，Gemini 4 Live Translate 使用即时语音复刻来模仿每位说话人的音色、语速和音高。若要在长会话中保持一致的语音，请在设置期间在 `speech_config`（`speechConfig`）中从扩展语音库（超过 2,000 种预置语音）选择一个预置语音。你可以在 [Google AI Studio](https://aistudio.google.com/live?model=gemini-4-live-translate)中浏览预置语音，或使用 `client.voices.list(type_=["prebuilt"])`（`ai.voices.list({ type: ["prebuilt"] })` / `GET /v1beta/voices?type=prebuilt`）以编程方式列出它们。必须按 `prebuilt` 进行筛选，因为未筛选的 `voices.list()` 还会返回通过 Voices API（`POST /v1beta/voices`）创建的自定义语音，而 `gemini-4-live-translate` 不支持这些语音（传入 `voice_...` ID 或 `voicekey_...` 会在会话设置时以 `400 INVALID_ARGUMENT` 失败）。

设置预置语音后，模型会在会话中对每位说话人都使用它。你无法在流中途更换语音。当你需要靠声音区分多位说话人时，请保留默认的即时语音复刻。转写、`echo_target_language` 和价格保持不变。


:::tabs

@tab Python

```python
import asyncio
import contextlib
from pathlib import Path
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})

model = "gemini-4-live-translate"
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    input_audio_transcription=types.AudioTranscriptionConfig(),
    output_audio_transcription=types.AudioTranscriptionConfig(),
    translation_config=types.TranslationConfig(
        target_language_code="es",
        echo_target_language=False,
    ),
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Kore")
        )
    ),
)

CHUNK_SIZE = 3200  # 100ms of 16kHz, 16-bit mono PCM
CHUNK_DURATION_SECONDS = 0.1


async def receive_loop(session):
    while True:
        async for response in session.receive():
            if response.go_away:
                print(f"Server GoAway received; time left: {response.go_away.time_left}")
            if response.server_content and response.server_content.model_turn:
                for part in response.server_content.model_turn.parts:
                    if part.inline_data:
                        audio_data = part.inline_data.data  # 24 kHz PCM in the selected voice
                        print(f"Received audio chunk ({len(audio_data)} bytes)")


async def main():
    pcm_data = Path("sample_16k.pcm").read_bytes()

    async with client.aio.live.connect(model=model, config=config) as session:
        receiver = asyncio.create_task(receive_loop(session))
        try:
            for i in range(0, len(pcm_data), CHUNK_SIZE):
                if receiver.done():
                    break
                chunk = pcm_data[i : i + CHUNK_SIZE]
                await session.send_realtime_input(
                    audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
                )
                await asyncio.sleep(CHUNK_DURATION_SECONDS)

            if not receiver.done():
                await session.send_realtime_input(audio_stream_end=True)
                await asyncio.sleep(5)
        finally:
            receiver.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await receiver


if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import fs from 'node:fs';
import { GoogleGenAI, Modality } from '@google/genai';

const ai = new GoogleGenAI({ httpOptions: { apiVersion: 'v1beta' } });
const model = 'gemini-4-live-translate';
const config = {
  responseModalities: [Modality.AUDIO],
  inputAudioTranscription: {},
  outputAudioTranscription: {},
  translationConfig: {
    targetLanguageCode: 'es',
    echoTargetLanguage: false,
  },
  speechConfig: {
    voiceConfig: {
      prebuiltVoiceConfig: { voiceName: 'Kore' },
    },
  },
};

const CHUNK_SIZE = 3200; // 100ms of 16kHz, 16-bit mono PCM
const CHUNK_DURATION_MS = 100;
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function main() {
  const pcmData = fs.readFileSync('sample_16k.pcm');
  let closed = false;

  const session = await ai.live.connect({
    model,
    config,
    callbacks: {
      onopen: () => console.debug('Opened'),
      onmessage: (message) => {
        if (message.goAway) {
          console.warn('Server GoAway received; time left:', message.goAway.timeLeft);
        }
        const parts = message.serverContent?.modelTurn?.parts ?? [];
        for (const part of parts) {
          if (part.inlineData) {
            const audioBytes = Buffer.from(part.inlineData.data, 'base64');
            // 24 kHz PCM translated audio in the selected voice
            console.debug(`Received audio chunk (${audioBytes.length} bytes)`);
          }
        }
      },
      onerror: (e) => console.error('Error:', e.message),
      onclose: (e) => {
        closed = true;
        console.debug(`Closed (code=${e.code}, reason=${e.reason})`);
      },
    },
  });

  try {
    for (let offset = 0; offset < pcmData.length; offset += CHUNK_SIZE) {
      if (closed) {
        break;
      }
      const chunk = pcmData.subarray(offset, offset + CHUNK_SIZE);
      session.sendRealtimeInput({
        audio: {
          data: chunk.toString('base64'),
          mimeType: 'audio/pcm;rate=16000',
        },
      });
      await sleep(CHUNK_DURATION_MS);
    }

    if (!closed) {
      session.sendRealtimeInput({ audioStreamEnd: true });
      await sleep(5000);
    }
  } finally {
    if (!closed) {
      session.close();
    }
  }
}

await main();
```

@tab WebSockets

```json
{
  "setup": {
    "model": "models/gemini-4-live-translate",
    "inputAudioTranscription": {},
    "outputAudioTranscription": {},
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {
          "prebuiltVoiceConfig": {
            "voiceName": "Kore"
          }
        }
      },
      "translationConfig": {
        "targetLanguageCode": "es",
        "echoTargetLanguage": false
      }
    }
  }
}
```

:::


### 系统指令

你可以在会话设置期间传入 `system_instruction`（WebSockets 中为 `systemInstruction`），以引导模型的语音翻译方式。使用系统指令可以指定：

* **自定义术语与术语表**：定义特定行业术语、品牌名或技术行话应如何翻译（例如把 `"deployment pipeline"` 译为 `"canalización de despliegue"`，或让 `"Cloud Run"` 之类的产品名保持不译）。
* **正式程度与语体**：指定目标语气、代词形式或受众设定（例如在演讲中使用正式的敬称单数或复数）。
* **说话人与受话人上下文**：提供场景和参与者信息，以便模型准确保留直接称呼。


:::note
系统指令只能在初始 `setup` 消息中设置。不支持在会话中途更新系统指令（包括通过 `clientContent` 或 `realtimeInput` 文本消息）。如需更改系统指令，请开始新会话。此外，仅支持引导翻译行为且与 `target_language_code` 一致的指令——与 `target_language_code` 冲突、改变输出格式或要求模型执行非翻译任务的指令不受支持，可能被忽略或降低翻译输出质量。
:::


:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    system_instruction=(
        "You are translating a live conference presentation into Spanish. "
        "Use formal address (usted/ustedes), always translate "
        "'deployment pipeline' as 'canalización de despliegue', and keep "
        "product names like 'Cloud Run' untranslated."
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(),
    output_audio_transcription=types.AudioTranscriptionConfig(),
    translation_config=types.TranslationConfig(
        target_language_code="es",
        echo_target_language=False,
    ),
)
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  systemInstruction:
    "You are translating a live conference presentation into Spanish. " +
    "Use formal address (usted/ustedes), always translate " +
    "'deployment pipeline' as 'canalización de despliegue', and keep " +
    "product names like 'Cloud Run' untranslated.",
  inputAudioTranscription: {},
  outputAudioTranscription: {},
  translationConfig: {
    targetLanguageCode: 'es',
    echoTargetLanguage: false,
  },
};
```

@tab WebSockets

```javascript
const setupMessage = {
  setup: {
    model: `models/${MODEL_NAME}`,
    systemInstruction: {
      parts: [
        {
          text:
            "You are translating a live conference presentation into Spanish. " +
            "Use formal address (usted/ustedes), always translate " +
            "'deployment pipeline' as 'canalización de despliegue', and keep " +
            "product names like 'Cloud Run' untranslated.",
        },
      ],
    },
    inputAudioTranscription: {},
    outputAudioTranscription: {},
    generationConfig: {
      responseModalities: ['AUDIO'],
      translationConfig: {
        targetLanguageCode: 'es',
        echoTargetLanguage: false,
      },
    },
  },
};
websocket.send(JSON.stringify(setupMessage));
```

:::


## 在客户端应用中使用临时令牌

对于客户端到服务器的应用，你可以使用[临时令牌](/docs/live-api/ephemeral-tokens)（目前处于 `v1beta`）来避免暴露 API 密钥。

在将临时令牌与 Live 实时翻译配合使用时：

1. 你必须使用 `v1beta` 端点。
2. **锁定配置：** 默认情况下，你应在服务器端创建令牌的约束中指定 `translationConfig`（以及可选的 `systemInstruction`）。当设置了 `live_connect_constraints` 而没有 `lock_additional_fields` 时，服务器会锁定整个 `setup` 配置，并忽略客户端在连接时传入的任何 `system_instruction` 或 `translationConfig` 字段。
3. **解锁配置：** 如果你想在客户端设置 `translationConfig` 或 `system_instruction`（例如让用户选择自己的目标语言或自定义术语），请从令牌创建请求中省略这些字段，并改为设置 `"lock_additional_fields": []`。这样只锁定服务器端指定的字段，其余字段则解锁，允许在客户端设置。

### 创建带约束的临时令牌

以下示例展示如何创建带翻译约束的临时令牌。


:::tabs

@tab Python

```python
import datetime
from google import genai

now = datetime.datetime.now(tz=datetime.timezone.utc)

client = genai.Client(http_options={"api_version": "v1beta"})

token = client.auth_tokens.create(
    config={
        'uses': 1,
        'expire_time': now + datetime.timedelta(minutes=30),
        'live_connect_constraints': {
            'model': 'gemini-4-live-translate',
            'config': {
                'response_modalities': ['AUDIO'],
                'input_audio_transcription': {},
                'output_audio_transcription': {},
                'translation_config': {
                    'target_language_code': 'pl',
                    'echo_target_language': True,
                },
            },
        },
    }
)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const expireTime = new Date(Date.now() + 30 * 60 * 1000).toISOString();

const token = await client.authTokens.create({
    config: {
        uses: 1,
        expireTime: expireTime,
        liveConnectConstraints: {
            model: 'gemini-4-live-translate',
            config: {
                responseModalities: ['AUDIO'],
                inputAudioTranscription: {},
                outputAudioTranscription: {},
                translationConfig: {
                    targetLanguageCode: 'pl',
                    echoTargetLanguage: true
                }
            }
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
      "model": "models/gemini-4-live-translate",
      "inputAudioTranscription": {},
      "outputAudioTranscription": {},
      "generationConfig": {
        "responseModalities": ["AUDIO"],
        "translationConfig": {
          "targetLanguageCode": "pl",
          "echoTargetLanguage": true
        }
      }
    }
  }'
```

:::


## 会话生命周期与不活动超时

Live 实时翻译会话有特定的空闲超时和生命周期行为，你应在生产应用中处理这些情况。

### 客户端不活动超时（120 秒）

如果服务器在 **120 秒**内未收到会话设置后的任何客户端消息（或客户端输入后的活跃模型输出），就会以 WebSocket 关闭码 **`1008`** 终止会话（`POLICY_VIOLATION`，原因 `"Session closed due to client inactivity."`；API 日志中为 HTTP **`409 ABORTED`**）。

*   **没有 `GoAway` 警告：** 不活动超时会立即关闭会话，之前不会有 [`GoAway`](/api-reference/live#GoAway) 消息。
*   **WebSocket Ping/Pong 不会重置计时器：** 协议层的 WebSocket Ping/Pong 控制帧不计为客户端活动，不会保持空闲会话开启。
*   **避免预热空闲连接：** 只在你准备好流式发送音频时才打开 Live API 会话（例如在获得麦克风权限之后）。
*   **处理暂停和静音麦克风：** 发送 `audio_stream_end=True`（`audioStreamEnd: true`）会冲刷当前话语，但之后让会话空闲超过 120 秒仍会触发 `1008` 断开。对于长时间暂停或静音麦克风，请干净地关闭会话（`session.close()` 或 `websocket.close(1000)`），并在恢复说话时打开新会话——或者，如果必须保持连接开启，可流式发送 16kHz PCM 静音块（按标准音频输入 token 费率计费）。
*   **服务器代理清理：** 如果你的后端代理浏览器或移动客户端连接 Live API，请在下游客户端断开时立即关闭上游 Gemini 会话（例如 `clientWs.on('close', () => session.close())`）。

### 会话生命周期（60 分钟）与 GoAway 处理

*   **60 分钟会话限制：** `gemini-4-live-translate` 会话支持最长 **60 分钟** 的连续流式传输。服务器会在会话期间透明地管理内部连接刷新，因此无需手动使用 `sessionResumption` 和 `contextWindowCompression`。
*   **处理 `GoAway` 通知：** 在会话达到 60 分钟限制之前（或服务器维护期间），服务器会发送带有 `timeLeft` 的 [`GoAway`](/api-reference/live#GoAway) 消息（通常在断开前约 50 秒）。请监听 `go_away`（JavaScript/WebSockets 中为 `goAway`），并在 `timeLeft` 到期前建立新会话。

更多指引请参阅[会话管理](/docs/live-api/session-management#inactivity-timeout)和 [Live API 最佳实践](/docs/live-api/best-practices#session-management)。

## 限制

* **仅限 Live API（WebSocket）**：`gemini-4-live-translate` 仅支持 Live API（通过 WebSocket 的 `BidiGenerateContent` / `BidiGenerateContentConstrained`）。不支持一元 `generateContent`、`streamGenerateContent` 和 Interactions API。
* **输入模态**：翻译仅支持音频输入。不支持文本输入。
* **不活动超时与会话生命周期**：会话在客户端不活动 **120 秒**后关闭（WebSocket `1008` / HTTP `409 ABORTED`，无 `GoAway`），并支持最长 **60 分钟** 的连续流式传输（硬断开前会发送 `GoAway` 通知）。参见[会话生命周期与不活动超时](/docs/live-api/live-translate#session-lifecycle)。
* **系统指令**：系统指令只能在初始 `setup` 消息中设置。不支持在会话中途更新系统指令（包括通过 `clientContent` 或 `realtimeInput` 文本消息）；要更改指令请开始新会话。仅支持引导翻译行为且与 `target_language_code` 一致的指令——与 `target_language_code` 冲突、改变输出格式或要求执行非翻译任务的指令不受支持，可能被忽略或降低翻译输出质量。
* **即时语音复刻**：在长时间停顿后或快速的多说话人轮换期间，即时匹配的说话人声音可能会有所变化。如果你需要在整个会话中保持一致的语音，请在 [`speechConfig`](/docs/live-api/live-translate#choosing-a-voice) 中从扩展语音库设置一个预置语音。


:::note
提醒一下，开发者在有要求时有责任获得所有相关方的同意。开发者不得以违反适用法律、法规或第三方权利的方式使用该 API。
:::


* **语言检测**：语言检测在浓重口音、相似语言（例如西班牙语与葡萄牙语）或快速切换语言时会出错。**注意：** 这应只会影响输入转写。语言代码和最终翻译仍应准确。
* **背景音频**：模型旨在过滤噪声和音乐以产生干净的语音，但并非所有背景音频都会被忽略。
* **回显目标语言**：当 `echoTargetLanguage: true` 时，如果输入音频已经是目标语言，背景噪声或音乐可能会在翻译音频中引入杂音。

## 支持的语言

Live 实时翻译支持以下语言。

| 语言 | BCP-47 代码 | 语言 | BCP-47 代码 |
| :--- | :--- | :--- | :--- |
| 南非荷兰语 | af | 哈萨克语 | kk |
| 阿坎语 | ak | 高棉语 | km |
| 阿尔巴尼亚语 | sq | 卢旺达语 | rw |
| 阿姆哈拉语 | am | 韩语 | ko |
| 阿拉伯语 | ar | 老挝语 | lo |
| 亚美尼亚语 | hy | 拉脱维亚语 | lv |
| 阿塞拜疆语 | az | 立陶宛语 | lt |
| 巴斯克语 | eu | 马其顿语 | mk |
| 白俄罗斯语 | be | 马来语 | ms |
| 孟加拉语 | bn | 马拉雅拉姆语 | ml |
| 保加利亚语 | bg | 马拉地语 | mr |
| 缅甸语 | my | 蒙古语 | mn |
| 加泰罗尼亚语 | ca | 尼泊尔语 | ne |
| 中文（简体） | zh-Hans | 挪威语 | no, nb |
| 中文（繁体） | zh-Hant | 波斯语 | fa |
| 克罗地亚语 | hr | 波兰语 | pl |
| 捷克语 | cs | 葡萄牙语（巴西） | pt-BR |
| 丹麦语 | da | 葡萄牙语（葡萄牙） | pt-PT |
| 荷兰语 | nl | 旁遮普语 | pa |
| 英语 | en | 罗马尼亚语 | ro |
| 爱沙尼亚语 | et | 俄语 | ru |
| 菲律宾语 | fil | 塞尔维亚语 | sr |
| 芬兰语 | fi | 信德语 | sd |
| 法语 | fr | 僧伽罗语 | si |
| 加利西亚语 | gl | 斯洛伐克语 | sk |
| 格鲁吉亚语 | ka | 斯洛文尼亚语 | sl |
| 德语 | de | 西班牙语 | es |
| 希腊语 | el | 巽他语 | su |
| 古吉拉特语 | gu | 斯瓦希里语 | sw |
| 豪萨语 | ha | 瑞典语 | sv |
| 希伯来语 | he | 泰米尔语 | ta |
| 印地语 | hi | 泰卢固语 | te |
| 匈牙利语 | hu | 泰语 | th |
| 冰岛语 | is | 土耳其语 | tr |
| 印度尼西亚语 | id | 乌克兰语 | uk |
| 意大利语 | it | 乌尔都语 | ur |
| 日语 | ja | 乌兹别克语 | uz |
| 爪哇语 | jv | 越南语 | vi |
| 卡纳达语 | kn | 祖鲁语 | zu |
## 后续步骤

* 阅读[会话管理](/docs/live-api/session-management)指南，了解如何处理 120 秒不活动超时、`GoAway` 消息和重连。
* 阅读 [Live API 最佳实践](/docs/live-api/best-practices)指南，了解流式输出、缓冲和会话生命周期准则。
* 阅读完整的 Live API [能力](/docs/live-api/capabilities)指南。
* 阅读 [SDK 入门](/docs/live-api/get-started-sdk)指南。
* 阅读 [WebSocket 入门](/docs/live-api/get-started-websocket)指南。
* 阅读[临时令牌](/docs/live-api/ephemeral-tokens)指南，了解客户端到服务器应用中的安全认证。
* 查看 [API 错误](/docs/api-errors)，了解错误与关闭码的排查方法。
* 从 GitHub 克隆 [Live API 示例](https://github.com/google-gemini/gemini-live-api-examples)。
