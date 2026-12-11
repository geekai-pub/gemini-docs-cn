---
title: 文本转语音
description: 使用 Gemini TTS 模型将文本转换为单说话人或多说话人语音：控制风格与标签、流式输出、音色选择及语言支持。
updated: 2026-12-11
---

Gemini API 可以利用 Gemini 文本转语音（TTS）生成能力，将文本输入转换为单说话人或多说话人音频。文本转语音生成是*[可控的](/docs/speech-generation#controllable)*，这意味着你可以结合结构化的轮次元数据（`speech_metadata`）和内联声音标签，来引导音频的*风格*、*口音*、*节奏*和*语气*。

TTS 能力不同于 [Live API](/docs/live-api) 提供的语音生成，后者专为交互式、非结构化的音频以及多模态输入和输出而设计。Live API 擅长动态对话场景，而通过 Gemini API 使用 TTS 则适合需要精确朗读原文并对风格和声音进行细粒度控制的场景，例如播客或有声读物生成。

本指南介绍如何使用 [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)（`gemini-3.8-flash-tts`）和 [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)（`gemini-3.8-flash-lite-tts`）从文本生成单说话人和多说话人音频。

## 准备工作

请确保使用[支持的模型](/docs/speech-generation#supported-models)一节中列出的 Gemini TTS 模型，并升级到最新的 Google GenAI SDK（Python 使用 `google-genai >= 2.25.0`，JavaScript/TypeScript 使用 `@google/genai >= 2.24.0`），或改用 REST API。为获得最佳效果，请参阅[何时使用哪个模型](/docs/speech-generation#when-to-use-which-model)，为你的工作负载选择最合适的模型。

在开始构建之前，你可能会发现先在 [AI Studio 中测试 Gemini TTS 模型](https://aistudio.google.com/generate-speech)会很有帮助。


:::note
TTS 模型仅接受文本输入，并且只产生音频输出。有关 TTS 模型专属限制的完整列表，请参阅[限制](/docs/speech-generation#limitations)一节。
:::


## 单说话人 TTS

要使用 Gemini 3.8 TTS 模型将文本转换为单说话人音频，请在 `input` 中传入逐字转录稿，使用 `speech_metadata` 注解附加轮次级风格设置，并在 `generation_config.speech_config` 中配置音色。你可以从预置的[音色选项](/docs/speech-generation#voices)、扩展音色库（`GET /v1beta/voices`）、自定义的[音色设计](/docs/voice-design)或[音色混音](/docs/voice-remixing) ID（`voice_...`），或[音色复刻](/docs/voice-replication) ID（`voice_...`，或可选的无状态 `voicekey_...`）中选择音色。

下面的示例将模型输出的音频保存为 WAV 文件：


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Have a wonderful day!",
            "annotations": [{
                "type": "speech_metadata",
                "style": "cheerful and friendly",
            }],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [
            {"voice": "Kore"},
        ]
    },
)

with open("out.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'node:fs';

async function main() {
   const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

   const interaction = await client.interactions.create({
      model: 'gemini-3.8-flash-tts',
      input: [{
         type: 'user_input',
         content: [{
            type: 'text',
            text: 'Have a wonderful day!',
            annotations: [{
               type: 'speech_metadata',
               style: 'cheerful and friendly',
            }],
         }],
      }],
      response_format: { type: 'audio' },
      generation_config: {
         speech_config: [
            { voice: 'Kore' },
         ],
      },
   });

   if (interaction.output_audio?.data) {
      const audioBuffer = Buffer.from(interaction.output_audio.data, 'base64');
      fs.writeFileSync('out.wav', audioBuffer);
   }
}
await main();
```

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash-tts",
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Have a wonderful day!",
        "annotations": [{
          "type": "speech_metadata",
          "style": "cheerful and friendly"
        }]
      }]
    }],
    "response_format": {
       "type": "audio"
     },
    "generation_config": {
      "speech_config": [
        { "voice": "Kore" }
      ]
    }
  }' | jq -r '[.steps[] | select(.type=="model_output") | .content[] | select(.type=="audio")] | last | .data' | base64 --decode > out.wav
```

@tab CLI

```bash
# Requires gemini-api v0.5.0+ for --style.
gemini-api tts 'Have a wonderful day!' \
  --voice Kore \
  --style 'cheerful and friendly' \
  --out out.wav
```

:::


**在 Python 和 JavaScript SDK 中**，你可以使用 `interaction.output_audio` 便捷属性获取生成的音频数据，该属性返回最后生成的音频块（在原始 REST JSON 响应中，base64 编码的音频存储在 `steps[].content[].data` 中）。

## 多说话人 TTS

对于多说话人对话，请在 `speech_config.speakers` 中配置两个说话人，并将每个轮次作为单独的文本项传入，同时使用 `speech_metadata` 注解指定 `speaker` 以及可选的轮次级 `style`。请注意，`speech_config` 在单说话人生成时接受数组（`[{"voice": "..."}]`），在多说话人生成时接受对象（`{"speakers": [...]}`）：


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [
            {
                "type": "text",
                "text": "How's it going today Jane?",
                "annotations": [{
                    "type": "speech_metadata",
                    "speaker": "Joe",
                    "style": "cheerful and friendly",
                }],
            },
            {
                "type": "text",
                "text": "Not too bad, how about you? Ready to test these new voices?",
                "annotations": [{
                    "type": "speech_metadata",
                    "speaker": "Jane",
                    "style": "calm and relaxed",
                }],
            },
        ],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": {
            "speakers": [
                {"speaker": "Joe", "voice": "Puck"},
                {"speaker": "Jane", "voice": "Kore"},
            ],
        }
    },
)

with open("out.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'node:fs';

async function main() {
   const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

   const interaction = await client.interactions.create({
      model: 'gemini-3.8-flash-tts',
      input: [{
         type: 'user_input',
         content: [
            {
               type: 'text',
               text: "How's it going today Jane?",
               annotations: [{
                  type: 'speech_metadata',
                  speaker: 'Joe',
                  style: 'cheerful and friendly',
               }],
            },
            {
               type: 'text',
               text: 'Not too bad, how about you? Ready to test these new voices?',
               annotations: [{
                  type: 'speech_metadata',
                  speaker: 'Jane',
                  style: 'calm and relaxed',
               }],
            },
         ],
      }],
      response_format: { type: 'audio' },
      generation_config: {
         speech_config: {
            speakers: [
               { speaker: 'Joe', voice: 'Puck' },
               { speaker: 'Jane', voice: 'Kore' },
            ],
         },
      },
   });

   if (interaction.output_audio?.data) {
      const audioBuffer = Buffer.from(interaction.output_audio.data, 'base64');
      fs.writeFileSync('out.wav', audioBuffer);
   }
}

await main();
```

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "model": "gemini-3.8-flash-tts",
  "input": [{
    "type": "user_input",
    "content": [
      {
        "type": "text",
        "text": "How'\''s it going today Jane?",
        "annotations": [{
          "type": "speech_metadata",
          "speaker": "Joe",
          "style": "cheerful and friendly"
        }]
      },
      {
        "type": "text",
        "text": "Not too bad, how about you? Ready to test these new voices?",
        "annotations": [{
          "type": "speech_metadata",
          "speaker": "Jane",
          "style": "calm and relaxed"
        }]
      }
    ]
  }],
  "response_format": {
       "type": "audio"
     },
  "generation_config": {
    "speech_config": {
      "speakers": [
        { "speaker": "Joe", "voice": "Puck" },
        { "speaker": "Jane", "voice": "Kore" }
      ]
    }
  }
}'
```

@tab CLI

```bash
# Requires gemini-api v0.5.0+ for per-turn [style] annotations.
gemini-api tts "Joe [cheerful and friendly]: How's it going today Jane? Jane [calm and relaxed]: Not too bad, how about you? Ready to test these new voices?" \
  --multi-speaker "Joe=Puck,Jane=Kore" --out out.wav
```

:::


## 使用元数据和标签控制语音风格

Gemini 3.8 TTS 严格将 `text` 字段视为逐字转录稿。为了在不把舞台指示朗读出来的情况下控制表达方式，请按作用范围拆分你的指令：

*   **持续的轮次级表达（`speech_metadata.style`）：** 将作用于整个轮次的情感、表达风格、韵律、节奏和音量放入 `style` 字段（例如 `"style": "whispered urgently"`、`"style": "out of breath"` 或 `"style": "warm and enthusiastic"`）。
*   **时间点事件（内联标签）：** 使用尖括号将瞬时的非语音发声或停顿直接放入转录稿中（例如 `"Wait... <short pause> did you hear that? <sigh>"` 或 `"Excuse me <cough> as I was saying..."`）。

全面的最佳实践请参阅[提示指南](/docs/speech-generation#prompting-guide)。


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [
            {
                "type": "text",
                "text": "Wait... <short pause> look under that fallen log! Is that a blue-spotted salamander?",
                "annotations": [{
                    "type": "speech_metadata",
                    "speaker": "Dr. Anya",
                    "style": "whispered urgently",
                }],
            },
            {
                "type": "text",
                "text": "<gasp> No way! <laugh> We've been searching for this species all season!",
                "annotations": [{
                    "type": "speech_metadata",
                    "speaker": "Liam",
                    "style": "warm and enthusiastic",
                }],
            },
        ],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": {
            "speakers": [
                {"speaker": "Dr. Anya", "voice": "Kore"},
                {"speaker": "Liam", "voice": "Puck"},
            ],
        }
    },
)

with open("out.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

@tab JavaScript

```javascript
import * as fs from 'node:fs';
import {GoogleGenAI} from '@google/genai';

async function main() {
   const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

   const interaction = await client.interactions.create({
      model: 'gemini-3.8-flash-tts',
      input: [{
         type: 'user_input',
         content: [
            {
               type: 'text',
               text: 'Wait... <short pause> look under that fallen log! Is that a blue-spotted salamander?',
               annotations: [{
                  type: 'speech_metadata',
                  speaker: 'Dr. Anya',
                  style: 'whispered urgently',
               }],
            },
            {
               type: 'text',
               text: "<gasp> No way! <laugh> We've been searching for this species all season!",
               annotations: [{
                  type: 'speech_metadata',
                  speaker: 'Liam',
                  style: 'warm and enthusiastic',
               }],
            },
         ],
      }],
      response_format: { type: 'audio' },
      generation_config: {
         speech_config: {
            speakers: [
               { speaker: 'Dr. Anya', voice: 'Kore' },
               { speaker: 'Liam', voice: 'Puck' },
            ],
         },
      },
   });

   if (interaction.output_audio?.data) {
      const audioBuffer = Buffer.from(interaction.output_audio.data, 'base64');
      fs.writeFileSync('out.wav', audioBuffer);
   }
}

await main();
```

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash-tts",
    "input": [{
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Wait... <short pause> look under that fallen log! Is that a blue-spotted salamander?",
          "annotations": [{
            "type": "speech_metadata",
            "speaker": "Dr. Anya",
            "style": "whispered urgently"
          }]
        },
        {
          "type": "text",
          "text": "<gasp> No way! <laugh> We'\''ve been searching for this species all season!",
          "annotations": [{
            "type": "speech_metadata",
            "speaker": "Liam",
            "style": "warm and enthusiastic"
          }]
        }
      ]
    }],
    "response_format": {
      "type": "audio"
    },
    "generation_config": {
      "speech_config": {
        "speakers": [
          { "speaker": "Dr. Anya", "voice": "Kore" },
          { "speaker": "Liam", "voice": "Puck" }
        ]
      }
    }
  }'
```

:::


## 流式语音生成

通过设置 `stream: true`，你可以在音频合成过程中流式获取生成的音频。与一元请求（返回带 RIFF 头的完整 WAV 文件）不同，**流式请求默认返回无头的原始 16 位有符号小端线性 PCM（`audio/l16`，24 kHz，单声道）数据块**，因此音频块可以连续播放或拼接，而无需容器头。


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

stream = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Have a wonderful day!",
            "annotations": [{
                "type": "speech_metadata",
                "style": "cheerful and friendly",
            }],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [
            {"voice": "Kore"},
        ]
    },
    stream=True,
)

for event in stream:
    if event.event_type == "step.delta":
        if event.delta.type == "audio":
            audio_data = base64.b64decode(event.delta.data)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

async function main() {
   const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

   const stream = await client.interactions.create({
      model: 'gemini-3.8-flash-tts',
      input: [{
         type: 'user_input',
         content: [{
            type: 'text',
            text: 'Have a wonderful day!',
            annotations: [{
               type: 'speech_metadata',
               style: 'cheerful and friendly',
            }],
         }],
      }],
      response_format: { type: 'audio' },
      generation_config: {
         speech_config: [
            { voice: 'Kore' },
         ],
      },
      stream: true,
   });

   for await (const event of stream) {
      if (event.event_type === 'step.delta') {
         if (event.delta.type === 'audio' && event.delta.data) {
            const audioBuffer = Buffer.from(event.delta.data, 'base64');
            // Process the audio buffer
         }
      }
   }
}
await main();
```

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  --no-buffer \
  -d '{
    "model": "gemini-3.8-flash-tts",
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Have a wonderful day!",
        "annotations": [{
          "type": "speech_metadata",
          "style": "cheerful and friendly"
        }]
      }]
    }],
    "response_format": {
      "type": "audio"
    },
    "generation_config": {
      "speech_config": [
        { "voice": "Kore" }
      ]
    },
    "stream": true
  }'
```

:::

## 音频输出格式

Gemini 3.8 TTS 模型会根据请求是一元请求还是流式请求，采用不同的默认音频格式：

*   **一元请求（`stream=False`）：** 返回带 RIFF 头的完整 **WAV（`audio/wav`）** 音频（24 kHz，单声道，16 位有符号小端 PCM）。你可以将解码后的 base64 字节直接写入 `.wav` 文件，而无需手动添加 WAV 容器。
*   **流式请求（`stream=True`）：** 默认返回**无头的原始线性 PCM（`audio/l16`）** 数据块（24 kHz，单声道，16 位有符号小端 PCM），因此数据块可以连续流式传输或拼接，而每个数据块都不带容器头。

你可以在 `response_format` 中覆盖输出音频的编码和采样率：

| `mime_type` 值 | 格式 | 描述 |
| :--- | :--- | :--- |
| `"audio/wav"` *（一元默认）* | WAV | 带 RIFF 头的完整 WAV 文件（24 kHz，单声道，16 位 PCM）。 |
| `"audio/l16"` *（流式默认）* | 线性 PCM | 无头的原始 16 位有符号小端线性 PCM（24 kHz，单声道）。流式请求的默认值。 |
| `"audio/mulaw"` | μ-law | G.711 μ-law 压扩音频。常用于北美和日本电话系统（8 kHz）。 |
| `"audio/alaw"` | A-law | G.711 A-law 压扩音频。常用于欧洲及国际电话系统（8 kHz）。 |

你还可以选择指定 `sample_rate`（例如 `24000`、`16000` 或 `8000` Hz；默认为 `24000` Hz）。

下面的示例请求 24 kHz 的无头原始 16 位 PCM（`audio/l16`）：


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Have a wonderful day!",
            "annotations": [{
                "type": "speech_metadata",
                "style": "cheerful and friendly",
            }],
        }],
    }],
    response_format={
        "type": "audio",
        "mime_type": "audio/l16",
        "sample_rate": 24000,
    },
    generation_config={
        "speech_config": [
            {"voice": "Kore"},
        ]
    },
)

with open("out.pcm", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'node:fs';

async function main() {
   const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

   const interaction = await client.interactions.create({
      model: 'gemini-3.8-flash-tts',
      input: [{
         type: 'user_input',
         content: [{
            type: 'text',
            text: 'Have a wonderful day!',
            annotations: [{
               type: 'speech_metadata',
               style: 'cheerful and friendly',
            }],
         }],
      }],
      response_format: {
         type: 'audio',
         mime_type: 'audio/l16',
         sample_rate: 24000,
      },
      generation_config: {
         speech_config: [
            { voice: 'Kore' },
         ],
      },
   });

   if (interaction.output_audio?.data) {
      const audioBuffer = Buffer.from(interaction.output_audio.data, 'base64');
      fs.writeFileSync('out.pcm', audioBuffer);
   }
}
await main();
```

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash-tts",
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Have a wonderful day!",
        "annotations": [{
          "type": "speech_metadata",
          "style": "cheerful and friendly"
        }]
      }]
    }],
    "response_format": {
      "type": "audio",
      "mime_type": "audio/l16",
      "sample_rate": 24000
    },
    "generation_config": {
      "speech_config": [
        { "voice": "Kore" }
      ]
    }
  }'
```

:::


## 音色选项

Gemini 3.8 TTS 支持五种选择或创建音色的方式：

1.  **预置工作室音色：** 下表中列出的 30 个精选音色。
2.  **扩展音色库：** 数百个额外的音色，涵盖不同语言、口音和角色原型，可通过 `client.voices.list()`（`GET /v1beta/voices`）访问。
3.  **[音色设计](/docs/voice-design)：** 在 [Google AI Studio](https://aistudio.google.com/generate-speech) 中根据自然语言描述生成自定义声音人格，或使用 `POST /v1beta/voices`（`type="prompted"`，会在 `CreateVoice` 和 `GetVoice` 中返回持久的 `voice_...` ID 和 `sample_audio` WAV 预览）。
4.  **[音色复刻](/docs/voice-replication)：** 在 [Google AI Studio](https://aistudio.google.com/generate-speech) 中，或使用 `POST /v1beta/voices`（`type="replicated"`，默认持久化 `store=True`，也可选择无状态 `store=False`），根据参考音频和同意音频复刻说话人的声音。
5.  **[音色混音](/docs/voice-remixing)：** 在 [Google AI Studio](https://aistudio.google.com/generate-speech) 中使用自然语言指令修改预置或设计好的 `base_voice`，或使用 `POST /v1beta/voices`（`type="prompted"`、`prompted.base_voice`，会存储一个新的独立 `voice_...` 资源并返回 `sample_audio` WAV 预览）。

### 自定义音色限制与 TTL

| 音色类型 | 存储模式 | 配额 / 限制 | 保留期（TTL） |
| :--- | :--- | :--- | :--- |
| **有状态音色**（`voice_...`，prompted 或 replicated） | `store=True` | **每个项目 200 个音色**（prompted 与 replicated 音色共享） | **自上次使用起 1 年*** |
| **无状态音色密钥**（`voicekey_...`，replicated） | `store=False` | 由客户端管理 | **7 天** |

* **TTL 延长：** 每次主动使用该音色（用该音色合成语音，或将其作为混音的基础音色）时，1 年保留窗口都会重置。超过 1 年无活动的音色将被自动删除。

### 预置音色


| **Zephyr** -- *明亮* | **Puck** -- *明快* | **Charon** -- *信息丰富* |
| --- | --- | --- |
| **Kore** -- *坚定* | **Fenrir** -- *兴奋* | **Leda** -- *年轻* |
| **Orus** -- *坚定* | **Aoede** -- *轻快* | **Callirrhoe** -- *随和* |
| **Autonoe** -- *明亮* | **Enceladus** -- *气息感* | **Iapetus** -- *清晰* |
| **Umbriel** -- *随和* | **Algieba** -- *平滑* | **Despina** -- *平滑* |
| **Erinome** -- *清晰* | **Algenib** -- *沙哑* | **Rasalgethi** -- *信息丰富* |
| **Laomedeia** -- *明快* | **Achernar** -- *柔和* | **Alnilam** -- *坚定* |
| **Schedar** -- *平稳* | **Gacrux** -- *成熟* | **Pulcherrima** -- *靠前* |
| **Achird** -- *友好* | **Zubenelgenubi** -- *随性* | **Vindemiatrix** -- *温柔* |
| **Sadachbia** -- *活泼* | **Sadaltager** -- *博学* | **Sulafat** -- *温暖* |


### 扩展音色库与筛选

除了上表中 30 个精选工作室音色之外，**扩展音色库**还提供数百个额外的音色，涵盖不同语言、地区口音、角色人格和领域。你可以在 [Google AI Studio](https://aistudio.google.com/generate-speech) 中以交互方式浏览、筛选和试听完整的音色库，也可以使用 `client.voices.list()`（`GET /v1beta/voices`，需要 `google-genai` 2.25.0+ / `@google/genai` 2.24.0+）以编程方式查询。

`ListVoices` 会先返回你存储的自定义音色（按从新到旧排序），然后返回符合筛选条件的预置目录音色。当为某个列表筛选参数传入多个值时，返回匹配该筛选器中**任意**值的音色（`OR`），而不同的筛选参数之间则按 `AND` 组合：

| 参数 | 类型 | 描述 |
| :--- | :--- | :--- |
| `language_code` | `list[str]` | BCP-47 语言标签（例如 `["en-US", "en-GB"]`）。不区分大小写的精确匹配。 |
| `region_code` | `list[str]` | ISO 3166-1 alpha-2 或 UN M.49 地区代码（例如 `["US", "GB"]`）。 |
| `accent` | `list[str]` | 地区口音描述（例如 `["American", "British"]`）。 |
| `gender` | `list[str]` | 感知性别表现（`"female"`、`"male"` 或 `"neutral"`）。 |
| `pitch` | `list[str]` | 音高分类（`"low"`、`"medium"` 或 `"high"`）。 |
| `persona` | `list[str]` | 声音人格或角色原型（例如 `["Warm, Friendly"]`、`["Narrator"]`）。 |
| `contexts`（REST 中为 `context`） | `list[str]` | 最佳使用领域（例如 `["Audiobook", "Conversational", "News"]`）。 |
| `type`（Python 中为 `type_`） | `list[str]` | 按音色来源筛选：`"prebuilt"`、`"prompted"`（[音色设计](/docs/voice-design)和[音色混音](/docs/voice-remixing)）或 `"replicated"`（[音色复刻](/docs/voice-replication)）。 |
| `search` | `str` | 自由文本子串搜索，对 `display_name` 和 `description` 进行不区分大小写匹配。 |
| `page_size` | `int` | 每页返回的最大音色数（默认 `50`，最大 `1000`）。 |
| `page_token` | `str` | 来自 `response.next_page_token` 的令牌，用于获取下一页结果。 |


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# Filter the Voice Library by language, gender, pitch, domain context, and keyword
response = client.voices.list(
    language_code=["en-US", "en-GB"],
    gender=["female"],
    pitch=["medium", "low"],
    contexts=["Audiobook", "Conversational"],
    type_=["prebuilt"],
    search="warm",
    page_size=50,
)

for voice in response.voices or []:
    print(
        f"{voice.id} | {voice.display_name} ({voice.language_code},"
        f" {voice.accent}, {voice.gender}, pitch={voice.pitch}):"
        f" {voice.description}"
    )
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

// Filter the Voice Library by language, gender, pitch, domain context, and keyword
const response = await ai.voices.list({
  language_code: ["en-US", "en-GB"],
  gender: ["female"],
  pitch: ["medium", "low"],
  contexts: ["Audiobook", "Conversational"],
  type: ["prebuilt"],
  search: "warm",
  page_size: 50,
});

for (const voice of response.voices ?? []) {
  console.log(
    `${voice.id} | ${voice.display_name} (${voice.language_code}, ${voice.accent}, ${voice.gender}, pitch=${voice.pitch}): ${voice.description}`
  );
}
```

@tab REST

```sh
curl -G "https://generativelanguage.googleapis.com/v1beta/voices" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  --data-urlencode "language_code=en-US" \
  --data-urlencode "language_code=en-GB" \
  --data-urlencode "gender=female" \
  --data-urlencode "pitch=medium" \
  --data-urlencode "context=Audiobook" \
  --data-urlencode "type=prebuilt" \
  --data-urlencode "search=warm" \
  --data-urlencode "page_size=50"
```

:::

## 支持的语言

TTS 模型会自动检测输入语言。[Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)（`gemini-3.8-flash-tts`）支持**超过 130 种语言**，[Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)（`gemini-3.8-flash-lite-tts`）支持**超过 100 种语言**：

| 语言 | Gemini 3.8 Flash TTS | Gemini 3.8 Flash-Lite TTS |
| :--- | :--- | :--- |
| 亚齐语（阿拉伯字母） | ✔️ | ✔️ |
| 南非荷兰语 | ✔️ | ✔️ |
| 阿肯语 | ✔️ | ✔️ |
| 阿姆哈拉语 | ✔️ | ✔️ |
| 亚美尼亚语 | ✔️ | ✔️ |
| 阿萨姆语 | ✔️ | ✔️ |
| 阿瓦德语 | ✔️ | ✔️ |
| 巴厘语 | ✔️ | ✔️ |
| 孟加拉语 | ✔️ | ✔️ |
| 班贾尔语（阿拉伯字母） | ✔️ | — |
| 班贾尔语（拉丁字母） | ✔️ | ✔️ |
| 巴什基尔语 | ✔️ | — |
| 巴斯克语 | ✔️ | ✔️ |
| 白俄罗斯语 | ✔️ | ✔️ |
| 本巴语 | ✔️ | — |
| 博杰普尔语 | ✔️ | ✔️ |
| 波斯尼亚语 | ✔️ | ✔️ |
| 布吉语 | ✔️ | ✔️ |
| 保加利亚语 | ✔️ | ✔️ |
| 缅甸语 | ✔️ | — |
| 粤语 | ✔️ | ✔️ |
| 加泰罗尼亚语 | ✔️ | ✔️ |
| 宿务语 | ✔️ | ✔️ |
| 中库尔德语 | ✔️ | ✔️ |
| 恰蒂斯加尔语 | ✔️ | ✔️ |
| 汉语（简体） | ✔️ | ✔️ |
| 汉语（繁体） | ✔️ | ✔️ |
| 克里米亚鞑靼语 | ✔️ | — |
| 克罗地亚语 | ✔️ | ✔️ |
| 捷克语 | ✔️ | ✔️ |
| 丹麦语 | ✔️ | ✔️ |
| 荷兰语 | ✔️ | ✔️ |
| 迪尤拉语 | ✔️ | — |
| 宗喀语 | ✔️ | — |
| 埃及阿拉伯语 | ✔️ | ✔️ |
| 英语 | ✔️ | ✔️ |
| 爱沙尼亚语 | ✔️ | ✔️ |
| 菲律宾语 | ✔️ | ✔️ |
| 芬兰语 | ✔️ | — |
| 法语 | ✔️ | ✔️ |
| 加利西亚语 | ✔️ | ✔️ |
| 卢干达语 | ✔️ | ✔️ |
| 格鲁吉亚语 | ✔️ | ✔️ |
| 德语 | ✔️ | ✔️ |
| 希腊语 | ✔️ | ✔️ |
| 瓜拉尼语 | ✔️ | — |
| 古吉拉特语 | ✔️ | ✔️ |
| 海地克里奥尔语 | ✔️ | ✔️ |
| 喀尔喀蒙古语 | ✔️ | ✔️ |
| 豪萨语 | ✔️ | ✔️ |
| 希伯来语 | ✔️ | ✔️ |
| 印地语 | ✔️ | ✔️ |
| 匈牙利语 | ✔️ | ✔️ |
| 冰岛语 | ✔️ | ✔️ |
| 伊博语 | ✔️ | — |
| 伊洛卡诺语 | ✔️ | ✔️ |
| 印度尼西亚语 | ✔️ | ✔️ |
| 伊朗波斯语 | ✔️ | ✔️ |
| 意大利语 | ✔️ | ✔️ |
| 日语 | ✔️ | ✔️ |
| 爪哇语 | ✔️ | ✔️ |
| 卡拜尔语 | ✔️ | — |
| 坎巴语 | ✔️ | ✔️ |
| 卡纳达语 | ✔️ | ✔️ |
| 克什米尔语（阿拉伯字母） | ✔️ | ✔️ |
| 克什米尔语（天城文） | ✔️ | ✔️ |
| 哈萨克语 | ✔️ | ✔️ |
| 高棉语 | ✔️ | ✔️ |
| 基库尤语 | ✔️ | ✔️ |
| 卢旺达语 | ✔️ | ✔️ |
| 刚果语 | ✔️ | ✔️ |
| 韩语 | ✔️ | ✔️ |
| 吉尔吉斯语 | ✔️ | ✔️ |
| 老挝语 | ✔️ | ✔️ |
| 拉特加莱语 | ✔️ | — |
| 林加拉语 | ✔️ | ✔️ |
| 立陶宛语 | ✔️ | — |
| 卢森堡语 | ✔️ | — |
| 马其顿语 | ✔️ | ✔️ |
| 摩揭陀语 | ✔️ | ✔️ |
| 迈蒂利语 | ✔️ | ✔️ |
| 马拉雅拉姆语 | ✔️ | ✔️ |
| 马耳他语 | ✔️ | ✔️ |
| 曼尼普尔语 | ✔️ | ✔️ |
| 马拉地语 | ✔️ | ✔️ |
| 米南加保语（阿拉伯字母） | ✔️ | ✔️ |
| 米南加保语（拉丁字母） | ✔️ | — |
| 米佐语 | ✔️ | ✔️ |
| 尼泊尔语（单独语言） | ✔️ | ✔️ |
| 尼日利亚富拉语 | ✔️ | ✔️ |
| 北阿塞拜疆语 | ✔️ | ✔️ |
| 北索托语 | ✔️ | ✔️ |
| 北乌兹别克语 | ✔️ | ✔️ |
| 挪威语（书面挪威语） | ✔️ | ✔️ |
| 挪威语（新挪威语） | ✔️ | ✔️ |
| 尼扬贾语 | ✔️ | ✔️ |
| 奥克语 | ✔️ | — |
| 奥里亚语（单独语言） | ✔️ | ✔️ |
| 邦阿西楠语 | ✔️ | — |
| 波斯语（阿富汗） | ✔️ | ✔️ |
| 波兰语 | ✔️ | ✔️ |
| 葡萄牙语 | ✔️ | ✔️ |
| 旁遮普语 | ✔️ | ✔️ |
| 罗马尼亚语 | ✔️ | ✔️ |
| 俄语 | ✔️ | ✔️ |
| 桑塔利语 | ✔️ | ✔️ |
| 塞尔维亚语 | ✔️ | ✔️ |
| 信德语 | ✔️ | — |
| 僧伽罗语 | ✔️ | ✔️ |
| 斯洛伐克语 | ✔️ | ✔️ |
| 斯洛文尼亚语 | ✔️ | — |
| 索马里语 | ✔️ | — |
| 南阿塞拜疆语 | ✔️ | ✔️ |
| 南普什图语 | ✔️ | ✔️ |
| 南索托语 | ✔️ | — |
| 西班牙语 | ✔️ | ✔️ |
| 标准阿拉伯语（阿拉伯字母） | ✔️ | ✔️ |
| 标准阿拉伯语（拉丁字母） | ✔️ | ✔️ |
| 标准拉脱维亚语 | ✔️ | ✔️ |
| 标准马来语 | ✔️ | ✔️ |
| 斯瓦希里语（单独语言） | ✔️ | — |
| 斯威士语 | ✔️ | — |
| 瑞典语 | ✔️ | — |
| 塔吉克语 | ✔️ | — |
| 泰米尔语 | ✔️ | ✔️ |
| 泰卢固语 | ✔️ | ✔️ |
| 泰语 | ✔️ | — |
| 提格利尼亚语 | ✔️ | — |
| 托斯克阿尔巴尼亚语 | ✔️ | — |
| 土耳其语 | ✔️ | ✔️ |
| 维吾尔语 | ✔️ | — |
| 越南语 | ✔️ | ✔️ |

## 支持的模型

| 模型 | 单说话人 | 多说话人 | 音色设计 | 音色复刻 | 音色混音 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)（`gemini-3.8-flash-tts`） | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)（`gemini-3.8-flash-lite-tts`） | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| [Gemini 3.1 Flash TTS Preview](/docs/models/gemini-3.1-flash-tts-preview) | ✔️ | ✔️ | — | — | — |
| [Gemini 2.5 Pro Preview TTS](/docs/models/gemini-2.5-pro-preview-tts) | ✔️ | ✔️ | — | — | — |

### 何时使用哪个模型

两个 Gemini 3.8 TTS 模型共用完全相同的 API 架构和提示格式，只需更改一个参数即可在两者之间切换：

*   **当最高声学保真度、细腻的表演和富有表现力的控制是首要考虑时，请使用 [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)（`gemini-3.8-flash-tts`）**。它适用于工作室级别的创意工作、复杂的多说话人对话、大量发声标签、困难发音、地区或少数民族方言，以及要求音色和房间底噪极其稳定的长篇旁白。
*   **将 [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)（`gemini-3.8-flash-lite-tts`）** 用作快速、高性价比的主力模型，替代 `gemini-3.1-flash-tts-preview`。它针对大批量生产、对话式语音智能体级联、朗读功能、可靠的音色复刻，以及主要语言的日常单说话人语音进行了优化。

### 迁移指南

从早期预览模型（`gemini-3.1-flash-tts-preview` 或 `gemini-2.5-pro-preview-tts`）升级到 Gemini 3.8 TTS（`gemini-3.8-flash-tts` 或 `gemini-3.8-flash-lite-tts`）时，请查看以下五项关键变化：

1.  **将风格与转录稿分离：** 将持续性的表演、语气、韵律和节奏指令（例如 `"whispering"`、`"out of breath"` 或 `"speaking slowly"`）从纯文本中移出，放入 `speech_metadata.style`。`text` 应严格保持为逐字转录稿加内联声音标签。
2.  **提前使用音色设计来设计人格：** 用在[音色设计](/docs/voice-design)中创建的自定义音色替代多段落的 `"Audio Profile"` 或 `"Director's Notes"` 块，然后在 TTS 请求中带上该 `voice_...` ID，并将 `style` 字符串保持为最少或留空。
3.  **使用结构化的对话轮次：** 对于多说话人对话，为每个说话人轮次传入一个 `content` 项并带上 `speech_metadata.speaker`，而不是在单个文本块中嵌入 `Speaker: ...` 前缀。
4.  **使用尖括号表示内联声音标签：** 使用尖括号（`<laugh>`、`<sigh>`、`<cough>`、`<breath>`、`<short pause>`）表示时间点的人声发声和停顿。避免使用非人声的音效标签（例如掌声或闷响）。
5.  **注意一元请求默认输出 WAV（`audio/wav`）：** 与 `gemini-3.1-flash-tts-preview`（默认返回无头原始 PCM `audio/l16`）不同，Gemini 3.8 TTS 模型在一元请求时返回带 RIFF 头的完整 **WAV（`audio/wav`）** 音频（24 kHz，单声道，16 位 PCM）。你可以将解码后的音频字节直接写入 `.wav` 文件，而无需使用 Python 的 `wave` 模块或 Node 的 `wav` 包手动封装。如果你现有的处理流程需要无头原始 PCM、mu-law 或 A-law 音频，请显式将 `response_format.mime_type` 设置为 `"audio/l16"`、`"audio/mulaw"` 或 `"audio/alaw"`（例如在 Interactions API 中设置 `{"response_format": {"type": "audio", "mime_type": "audio/l16"}}`，或在 `generateContent` 中使用 `AUDIO_L16`；参见[音频输出格式](/docs/speech-generation#audio-output-formats)）。

## 提示指南

Gemini 3.8 TTS 模型严格将输入文本视为**逐字转录稿**。与早期预览模型把舞台指示嵌入纯文本不同，Gemini 3.8 TTS 将持续的轮次级指示（`speech_metadata`）与时间点内联声音标签分开。

### style 字段与内联标签

按作用范围拆分你的表演指令：

*   **轮次级表达（`speech_metadata.style`）：** 将持续性的表达属性——例如情感、韵律、整体节奏或表达风格（如 `"whispering"`、`"out of breath"`、`"muttering"` 或 `"sarcastic"`）——放入 `speech_metadata` 的 `style` 字段。为了在各轮次之间保持稳定的角色和表演，请先在[音色设计](/docs/voice-design)中设计人格，仅将 `style` 用于可选的轮次级微调。
*   **时间点事件（内联标签）：** 使用尖括号（`<cough>`、`<breath>`、`<sigh>`、`<short pause>`）将瞬时的非语音发声、呼吸或停顿内联放入转录稿中。使用尖括号（`<...>`）可以获得最高的音频质量，并且应坚持使用人声发声而非非人声音效。

| 作用范围 | 放置位置 | 示例 |
| :--- | :--- | :--- |
| **轮次级**（在整个轮次内持续） | `speech_metadata.style` | `"angry tone"`、`"speaking rapidly"`、`"out of breath"`、`"whispers"`、`"sarcastic"` |
| **时间点**（在特定单词处发生） | `text` 内联（`<...>`） | `"<cough> Thank you all for coming tonight! <throat-clearing> As I was saying..."` |

### 节奏与停顿

你可以在三个粒度级别控制节奏和静默：

*   **标点与省略号：** 使用逗号、破折号（`--`）和省略号（`...`）表示自然的对话犹豫。

*   **内联停顿标签：** 在脚本中说话人应当停顿的准确位置插入 `<short pause>` 或 `<long pause>`：

    ```text
    Hold on, let me think... <short pause> Alright, I've got it.
    ```

*   **轮次级语速：** 在 `speech_metadata` 中设置 `"style": "speaking rapidly"` 或 `"style": "speaking slowly"`，以控制整个轮次的语速。


### 韵律与音高

使用 **`speech_metadata.style`** 控制整个轮次的韵律、音高和语调（例如 `"style": "high pitch, cheerful and excited inflection"` 或 `"style": "monotone and flat"`）。如果情感或韵律在对话中途发生变化，请将脚本拆分为多个轮次，并为每个轮次设置不同的 `style` 值。

### 强调

将转录稿中的特定单词大写，并结合标点和内联声音标签，在关键词上施加自然的声音重音：

```text
This is a VERY important point!
It was a VERY long day <sigh> ... nobody listens anymore.
```

### 发声与非语音声音

使用尖括号（`<...>`）将非语音的人声发声内联放在声音应当出现的准确位置。推荐的声音标签包括：


| `<argh>` | `<breath>` | `<heavy breath>` | `<exhales>` |
| --- | --- | --- | --- |
| `<cackle>` | `<cheer>` | `<chuckle>` / `<chuckles>` | `<cough>` |
| `<cry>` | `<gasp>` | `<giggle>` | `<groan>` |
| `<growl>` | `<grunt>` | `<grr>` | `<hiss>` |
| `<laugh>` / `<laughter>` | `<moan>` | `<pant>` | `<pff>` / `<phew>` |
| `<scream>` | `<shout>` | `<shriek>` | `<sigh>` / `<sighs>` |
| `<sneeze>` | `<snicker>` | `<snort>` | `<sob>` |
| `<throat-clearing>` | `<tsk>` | `<whimper>` | `<whispers>` / `<whispering>` |
| `<yawn>` | `<short pause>` | `<long pause>` |  |


:::note
如果你的转录稿使用的是非英语语言，请继续使用英语内联标签以获得最佳效果。
:::


### 反馈信号与重叠语音

在多说话人对话中，将听众反应用竖线字符（`|reaction|`）包裹在说话人的轮次中，可以自然地产生反馈信号或重叠语音，而无需为每个反应单独拆出一个轮次。

*   **简短的反馈交流：** 在正在发言的说话人轮次中叠加简短的听众反应（`|oh hmm|`、`|oh really?|`、`|absolutely|`）：
    *   **第 1 轮（说话人 A）：** `"So the launch is Thursday |oh hmm| Are we actually ready?"`
    *   **第 2 轮（说话人 B）：** `"Ready enough |oh really?| The last blocker cleared this morning."`
    *   **第 3 轮（说话人 A）：** `"Then let's ship it |absolutely| and watch the dashboards."`

*   **重叠与交错语音：** 使用多个竖线段来模拟两个说话人同时或交错的语音（与 `gemini-3.8-flash-tts` 配合效果最佳）：
    *   **同时倒计时/合唱：** `"Let's surprise him on three |ok| ready?"`，随后是 `"one. two. three. |happy| happy |birthday| birthday!"`
    *   **完全重叠的说话人：** `"Hello |oh| there |my| it |goodness| must |gracious| be |would| almost |you| time |look| for |at that| dinner"`


### 多次生成之间的一致性及应避免的做法

请遵循以下准则，在各轮次之间保持声音身份稳定：

*   **在音色设计中提前设计人格，而不是使用冗长的风格块：** 从早期模型沿用下来的长篇 `"Audio Profile"` 段落和多项 `"Director's Notes"` 是导致音色漂移最常见的原因。请在[音色设计](/docs/voice-design)中提前运用同样的创作直觉，生成一个持久的自定义 `voice_...` 人格，然后在 TTS 调用中带上该音色 ID。
*   **依靠音色参考来保持稳定（省略元指令）：** Gemini 3.8 TTS 模型经过训练，会首先以音频参考为锚点。不要包含要求模型保持声音稳定的指令（例如 `"do not switch speaker identity"` 或 `"maintain identical timbre"`）——额外的提示文本会增加漂移。去掉不必要的风格指令，让模型在音色参考提供的稳定点周围自然变化。
*   **不要在 `style` 中尝试改变不可变的说话人特征：** 避免将年龄、性别、姓名或永久性的口音改变放入 `speech_metadata.style`。请改为从扩展音色库中选择地区音色，或使用[音色设计](/docs/voice-design)创建一个。

### 推荐工作流程

1.  **一次构建角色：** 在[音色设计](/docs/voice-design)中创建角色，或从扩展音色库中选择一个与你的目标语言和人格相匹配的地区音色。
2.  **编写带有口语不流畅现象的自然口述转录稿：** 为获得最大自然度，请将 `text` 写成真实的口述转录稿——包含自然的对话不流畅和犹豫（例如 `"Oh uh yeah I think... hm, so that's interesting"`）。
3.  **先测试纯 TTS：** 先用空的 `style` 字段合成转录稿——大多数请求根本不需要 `style` 指令。
4.  **仅在需要微调时添加简短的 `style` 提示：** 只为需要特定表达调整的轮次添加简短的 `style` 字符串（例如 `"casual, friendly"` 或 `"muttering, then reassuring"`），并在希望保持一致基线时在各轮次中复用完全相同的简短字符串。

### 多轮对话与语音智能体

在构建实时对话语音智能体或多轮应用时：

*   随着 LLM 文本块到达，**每个轮次发起一次 TTS 调用**。
*   让配置的 `voice`（预置音色、设计出的 `voice_...` 或复刻的 `voice_...` / `voicekey_...`）在各轮次之间承载说话人的身份——绝不要在每一轮重新发送长篇角色人格。
*   将每轮的 `style` 字段留空，或在整个对话中发送一个固定的简短字符串（例如 `"casual, friendly"`）。
*   将智能体的长回复拆分为较短的轮次，而不是求助于更强的风格提示。

## 限制

*   TTS 模型仅接受文本输入，并且只生成音频输出。
*   单请求多说话人生成（`speech_config.speakers`）使用预置音色时最多支持 2 个说话人。要在多角色对话中组合自定义设计（`voice_...`）或复刻（`voice_...` / `voicekey_...`）的音色，请逐个合成每个说话人的轮次。由于一元请求默认返回带 44 字节 RIFF 头的 `audio/wav`，请请求原始 PCM（`{"type": "audio", "mime_type": "audio/l16"}`），或在拼接 24kHz PCM 音频帧之前去掉每个轮次的 WAV 头。
*   **自定义音色存储限制与 TTL：**
    *   **有状态音色（`store=True`，prompted 或 replicated）：** 每个项目最多 **200 个音色**，TTL（生存时间）为 **1 年**。
    *   **无状态音色密钥（`store=False`，`voicekey_...`）：** TTL（生存时间）为 **7 天**。

*   语言覆盖情况请参阅[支持的语言](/docs/speech-generation#languages)一节。

## 后续步骤

*   使用[音色设计](/docs/voice-design)根据自然语言创建自定义声音人格。
*   在[音色复刻](/docs/voice-replication)中复刻现有说话人的声音。
*   使用[音色混音](/docs/voice-remixing)编辑和优化预置或自定义音色。
*   在 [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts) 和 [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts) 模型页面上比较模型规格。
*   使用 [Live API](/docs/live-api) 探索交互式双向音频。
