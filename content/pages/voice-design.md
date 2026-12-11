---
title: 语音设计
description: 使用 Gemini API 的 Voices 端点从自然语言描述创建持久的人声角色，并立即合成试听与语音。
updated: 2026-12-11
---

语音设计让你可以使用 Gemini API 的 Voices 端点（`POST /v1beta/voices`），根据自然语言描述创建一个全新的、持久的嗓音角色。你不必再局限于预置嗓音或录制参考音频，而是可以描述角色的年龄、音色、口音和基础表达方式，并获得一个保存到项目中的可复用 `voice_...` ID。

设计、试听并迭代自定义嗓音最快的方式，是使用
[Google AI Studio](https://aistudio.google.com/generate-speech) 中的交互式**语音设计**工作室。你可以根据文本提示词生成自定义角色，用示例脚本测试它们，并把生成的 `voice_...` ID 直接复制到应用代码中。

[在 Google AI Studio 中试用](https://aistudio.google.com/generate-speech)

[Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)
（`gemini-3.8-flash-tts`）和
[Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)
（`gemini-3.8-flash-lite-tts`）都支持语音设计。

## 创建设计好的嗓音

使用 Google GenAI SDK（`google-genai` 2.25.0+ / `@google/genai` 2.24.0+）或 REST API，
根据文本描述创建自定义嗓音。对于 `"prompted"` 类型嗓音，`voices.create`（`CreateVoice`）和
`voices.get`（`GetVoice`）都会返回一个仅输出的 `sample_audio` 字段（`mime_type: "audio/wav"`，base64 编码的
`data`），让你可以立即试听生成的嗓音：


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# 1. Design a custom voice persona from natural language
created_voice = client.voices.create(
    store=True,
    voice={
        "model": "gemini-3.8-flash-tts",
        "type": "prompted",
        "display_name": "Warm British Astronomer",
        "gender": "male",
        "language_code": "en-GB",
        "prompted": {
            "input": (
                "A warm, thoughtful astronomer in his late 60s with a gentle"
                " British accent, speaking with quiet wonder."
            )
        },
    },
)

print(f"Created voice ID: {created_voice.id}")

# Save the generated sample_audio preview (audio/wav) returned by CreateVoice
if created_voice.sample_audio and created_voice.sample_audio.data:
    with open("voice_preview.wav", "wb") as f:
        f.write(base64.b64decode(created_voice.sample_audio.data))
```

@tab JavaScript

```javascript
import * as fs from "node:fs";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

// 1. Design a custom voice persona from natural language
const createdVoice = await ai.voices.create({
  store: true,
  voice: {
    model: "gemini-3.8-flash-tts",
    type: "prompted",
    display_name: "Warm British Astronomer",
    gender: "male",
    language_code: "en-GB",
    prompted: {
      input:
        "A warm, thoughtful astronomer in his late 60s with a gentle British accent, speaking with quiet wonder.",
    },
  },
});

console.log(`Created voice ID: ${createdVoice.id}`);

// Save the generated sample_audio preview (audio/wav) returned by CreateVoice
if (createdVoice.sample_audio?.data) {
  fs.writeFileSync(
    "voice_preview.wav",
    Buffer.from(createdVoice.sample_audio.data, "base64")
  );
}
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/voices" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X POST \
  -d '{
    "store": true,
    "voice": {
      "model": "gemini-3.8-flash-tts",
      "type": "prompted",
      "display_name": "Warm British Astronomer",
      "gender": "male",
      "language_code": "en-GB",
      "prompted": {
        "input": "A warm, thoughtful astronomer in his late 60s with a gentle British accent, speaking with quiet wonder."
      }
    }
  }' | tee created_voice.json | jq -r '.sample_audio.data' | base64 --decode > voice_preview.wav
```

:::


## 语音设计的工作原理

1.  **创建 prompted 嗓音：** 以 `type="prompted"` 和 `store=True` 调用 `voices.create`（`POST /v1beta/voices`）。
2.  **获得持久的 `voice_id` 与 `sample_audio` 预览：** API
    会生成嗓音身份，将其存储在你的项目中，并返回一个
    永久 ID（例如 `voice_abc123...`）以及 `sample_audio`
    （`mime_type: "audio/wav"`，base64 编码的 `data`），其中包含为该嗓音生成的
    预览音频。
3.  **合成语音：** 在合成请求中任何接受嗓音名称的位置传入 `voice_id`。

## 用设计好的嗓音合成语音

创建嗓音后，把它的 `id`（`voice_...`）传给 Interactions
API 以生成语音：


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
            "text": (
                "Look out past the rings of Saturn. Those faint photons left"
                " their source millions of years ago."
            ),
            "annotations": [{
                "type": "speech_metadata",
                "style": "reflective and awe-inspired",
            }],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [
            {"voice": created_voice.id},
        ]
    },
)

with open("designed_voice.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

@tab JavaScript

```javascript
import * as fs from "node:fs";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const interaction = await ai.interactions.create({
  model: "gemini-3.8-flash-tts",
  input: [{
    type: "user_input",
    content: [{
      type: "text",
      text: "Look out past the rings of Saturn. Those faint photons left their source millions of years ago.",
      annotations: [{
        type: "speech_metadata",
        style: "reflective and awe-inspired",
      }],
    }],
  }],
  response_format: { type: "audio" },
  generation_config: {
    speech_config: [
      { voice: createdVoice.id },
    ],
  },
});

if (interaction.output_audio?.data) {
  fs.writeFileSync("designed_voice.wav", Buffer.from(interaction.output_audio.data, "base64"));
}
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X POST \
  -d '{
    "model": "gemini-3.8-flash-tts",
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Look out past the rings of Saturn. Those faint photons left their source millions of years ago.",
        "annotations": [{
          "type": "speech_metadata",
          "style": "reflective and awe-inspired"
        }]
      }]
    }],
    "response_format": {"type": "audio"},
    "generation_config": {
      "speech_config": [
        {"voice": "voice_YOUR_DESIGNED_VOICE_ID"}
      ]
    }
  }' | jq -r '[.steps[] | select(.type=="model_output") | .content[] | select(.type=="audio")] | last | .data' | base64 --decode > out.wav
```

:::


## 管理你的嗓音

你可以随时使用 Voices API 列出、筛选、查看和删除已存储的嗓音（所有筛选参数见
[扩展嗓音库与筛选](/docs/speech-generation#voice-library)）。

*   **存储限制与 TTL：** 有状态嗓音（`store=True`，在 prompted 与 replicated 嗓音之间共享）的限额为**每个项目 200 个嗓音**，以及
    **1 年 TTL**（有效期）。
*   **`sample_audio` 的可用性：** `voices.create()`（`CreateVoice`）和
    `voices.get()`（`GetVoice`）会为 `"prompted"` 嗓音填充 `sample_audio`（`mime_type:
    "audio/wav"`，base64 编码的 `data`）。为了保持列表轻量，`voices.list()`（`ListVoices`）会省略 `sample_audio`
    （并且对于 `"replicated"` 和 `"prebuilt"` 嗓音，`sample_audio` 不会被设置）。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# List stored prompted voices in your project filtered by language
response = client.voices.list(
    type_=["prompted"],
    language_code=["en-US", "en-GB"],
)
for voice in response.voices or []:
    print(voice.id, voice.display_name, voice.type)

# Retrieve a specific voice by ID
voice_details = client.voices.get(id=created_voice.id)

# Delete a stored custom voice
client.voices.delete(id=created_voice.id)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

// List stored prompted voices in your project filtered by language
const response = await ai.voices.list({
  type: ["prompted"],
  language_code: ["en-US", "en-GB"],
});
for (const voice of response.voices ?? []) {
  console.log(voice.id, voice.display_name, voice.type);
}

// Retrieve a specific voice by ID
const voiceDetails = await ai.voices.get(createdVoice.id);

// Delete a stored custom voice
await ai.voices.delete(createdVoice.id);
```

@tab REST

```bash
# List stored prompted voices filtered by language
curl -G "https://generativelanguage.googleapis.com/v1beta/voices" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  --data-urlencode "type=prompted" \
  --data-urlencode "language_code=en-US" \
  --data-urlencode "language_code=en-GB"

# Retrieve a specific voice by ID
curl "https://generativelanguage.googleapis.com/v1beta/voices/voice_YOUR_DESIGNED_VOICE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"

# Delete a stored custom voice
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/voices/voice_YOUR_DESIGNED_VOICE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 语音设计的提示词最佳实践

*   **把永久的声音特征放进语音设计，而不是 `style`：** 在
    `voices.create` 中创建嗓音时，定义不可变的特征——例如年龄、性别、音色、声音质感和
    地区口音。
*   **把 `speech_metadata.style` 留给情境化情绪：** 自定义嗓音创建完成后，使用简短的 `style` 提示词（例如
    `"whispered urgently"` 或 `"cheerful and energetic"`）来逐轮引导表演，
    而不改变说话者的核心身份。
*   **具体且简洁：** 一段清晰的 1–2 句描述（例如
    *"A crisp, energetic sports announcer in her 30s with a slight Midwestern
    accent"*）比自相矛盾或过于冗长的段落能产生更干净、更一致的结果。

## 后续步骤

*   在
    [嗓音复刻](/docs/voice-replication)中学习如何复刻现有说话者的嗓音。
*   在[嗓音混合](/docs/voice-remixing)中用自然语言指令编辑和优化预置或自定义嗓音。
*   在
    [文本转语音指南](/docs/speech-generation)中探索逐轮风格、内联标签和多说话者对话。
