---
title: 语音混音
description: 通过自然语言指令修改现有音色并生成新的独立存储音色，包含 API 调用、迭代混音与提示最佳实践。
updated: 2026-12-11
---

语音混音（Voice remixing）让你使用自然语言指令修改现有音色，从而创建一个全新的、独立的存储音色。

实现方式是使用 `POST /v1beta/voices` 搭配 `gemini-3.8-flash-tts` 生成
新的 `voice_...` ID。之后你可以在
[Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)
（`gemini-3.8-flash-tts`）和
[Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)
（`gemini-3.8-flash-lite-tts`）上使用该 ID 合成语音。

你无需从零设计一个人声音色（vocal persona），而是提供一个 `base_voice`——
例如预置的录音棚音色、
[扩展音色库](/docs/speech-generation#voice-library)中的音色，或
自定义的[音色设计](/docs/voice-design)人设——并在 `input` 中给出描述修改内容的相对指令
（例如调整年龄、音高、能量、音色或口音）。你可以在
[Google AI Studio](https://aistudio.google.com/generate-speech)中交互式地混音音色，
也可以通过 `POST /v1beta/voices` 以编程方式进行。

[在 Google AI Studio 中试用](https://aistudio.google.com/generate-speech)

## 快速开始

以下示例将预置的 `"Puck"` 音色混音为一个新的存储音色
（`voice_...`），保存生成的 `sample_audio` WAV 预览，并使用混音后的音色
合成语音：

:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# 1. Remix an existing base voice into a new stored custom voice
remixed_voice = client.voices.create(
    store=True,
    voice={
        "model": "gemini-3.8-flash-tts",
        "type": "prompted",
        "prompted": {
            "base_voice": "Puck",
            "input": (
                "Make the voice sound slightly older and more grounded, with a"
                " warm British accent and measured audiobook narration pacing."
            ),
        },
    },
)

print(f"Created remixed voice ID: {remixed_voice.id}")  # e.g., "voice_abc123..."

# Optional: Save the sample audio preview (24kHz WAV) returned by CreateVoice
if remixed_voice.sample_audio and remixed_voice.sample_audio.data:
    with open("remixed_voice_preview.wav", "wb") as f:
        f.write(base64.b64decode(remixed_voice.sample_audio.data))

# 2. Synthesize speech using the remixed voice ID
interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Chapter One. The fog rolled quietly across the harbor at dawn.",
            "annotations": [{
                "type": "speech_metadata",
                "style": "calm and reflective",
            }],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [
            {"voice": remixed_voice.id},
        ]
    },
)

with open("remixed_voice_output.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

// 1. Remix an existing base voice into a new stored custom voice
const remixedVoice = await client.voices.create({
  store: true,
  voice: {
    model: "gemini-3.8-flash-tts",
    type: "prompted",
    prompted: {
      base_voice: "Puck",
      input:
        "Make the voice sound slightly older and more grounded, with a warm British accent and measured audiobook narration pacing.",
    },
  },
});

console.log(`Created remixed voice ID: ${remixedVoice.id}`); // e.g., "voice_abc123..."

// Optional: Save the sample audio preview (24kHz WAV) returned by CreateVoice
if (remixedVoice.sample_audio?.data) {
  fs.writeFileSync(
    "remixed_voice_preview.wav",
    Buffer.from(remixedVoice.sample_audio.data, "base64")
  );
}

// 2. Synthesize speech using the remixed voice ID
const interaction = await client.interactions.create({
  model: "gemini-3.8-flash-tts",
  input: [{
    type: "user_input",
    content: [{
      type: "text",
      text: "Chapter One. The fog rolled quietly across the harbor at dawn.",
      annotations: [{
        type: "speech_metadata",
        style: "calm and reflective",
      }],
    }],
  }],
  response_format: { type: "audio" },
  generation_config: {
    speech_config: [
      { voice: remixedVoice.id },
    ],
  },
});

const audioBuffer = Buffer.from(interaction.output_audio.data, "base64");
fs.writeFileSync("remixed_voice_output.wav", audioBuffer);
```

@tab REST

```bash
# 1. Remix an existing base voice into a new stored custom voice
curl -X POST "https://generativelanguage.googleapis.com/v1beta/voices" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "store": true,
    "voice": {
      "model": "gemini-3.8-flash-tts",
      "type": "prompted",
      "prompted": {
        "base_voice": "Puck",
        "input": "Make the voice sound slightly older and more grounded, with a warm British accent and measured audiobook narration pacing."
      }
    }
  }'

# The response returns "id": "voice_abc123...", "prompted": {"base_voice": "Puck", ...},
# and "sample_audio": {"mime_type": "audio/wav", "data": "<base64-wav>"}

# 2. Synthesize speech using the returned voice_... ID
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash-tts",
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Chapter One. The fog rolled quietly across the harbor at dawn.",
        "annotations": [{
          "type": "speech_metadata",
          "style": "calm and reflective"
        }]
      }]
    }],
    "response_format": {
      "type": "audio"
    },
    "generation_config": {
      "speech_config": [
        { "voice": "voice_abc123..." }
      ]
    }
  }' | jq -r '[.steps[] | select(.type=="model_output") | .content[] | select(.type=="audio")] | last | .data' | base64 --decode > remixed_voice_output.wav
```

:::

## 语音混音的工作原理

语音混音使用与[音色设计](/docs/voice-design)相同的 `POST /v1beta/voices` 端点
（`type="prompted"`、
`store=True`），并额外提供
`prompted.base_voice` 字段，以现有音色作为生成锚点：

1.  **选择基础音色并描述相对修改：** 调用
    `client.voices.create()`（`POST /v1beta/voices`），设置 `type="prompted"`、
    `store=True`、将 `prompted.base_voice` 设为现有音色的名称或 ID，并用
    `prompted.input` 描述如何修改该音色。
2.  **生成并存储新的独立音色（`voice_...`）：** 模型会将你的相对指令
    应用到 `base_voice` 的声学特征上，
    在你的项目中存储一个新的自定义音色资源，同时不会改动
    原始的 `base_voice`，并返回其 `id`（`voice_...`）以及
    24kHz WAV 的 `sample_audio` 预览（`mime_type: "audio/wav"`）。
3.  **合成语音或继续迭代：** 在
    `speech_config` 中传入新的 `voice_...` ID 以进行单说话人合成，或在
    后续的 `CreateVoice` 调用中将其作为 `base_voice` 传入，逐步打磨该音色。

| 参数 | 类型 | 说明 |
| :--- | :--- | :--- |
| `store` | `bool` | 必填（`"prompted"` 音色须为 `True`）。将混音后的音色存储到你的项目并返回 `voice_...` ID。 |
| `voice.model` | `str` | 可选。音色创建模型：`"gemini-3.8-flash-tts"`（省略时的默认值）。生成的存储 `voice_...` ID 可用于 `gemini-3.8-flash-tts` 和 `gemini-3.8-flash-lite-tts` 两者的语音合成。 |
| `voice.type` | `str` | 必填。设置为 `"prompted"`。 |
| `voice.prompted.base_voice` | `str` | 混音时必填。要混音的源音色名称或 ID（预置音色名称、扩展音色库 ID，或已存储的 prompted `voice_...` ID）。 |
| `voice.prompted.input` | `str` | 必填。用自然语言描述要对 `base_voice` 应用的相对修改。 |

## 支持的基础音色

你可以在 `prompted.base_voice` 中传入以下任意音色标识符：

*   **预置音色与扩展音色库音色：** 传入 30 个预置录音棚音色名称中的任意一个
    （例如 `"Puck"`、`"Kore"` 或 `"Zephyr"`），或
    `client.voices.list()`（`GET /v1beta/voices`）返回的任意
    目录音色 ID。
*   **设计生成或此前混音的音色（`voice_...`）：** 传入你项目拥有的任意已存储
    `"prompted"` 音色的 `id`，即可微调自定义
    人设，而无需从头重新生成。

:::note
混音始终会创建一个全新的、独立的 `voice_...` 资源。它绝不会
修改或覆盖原始的 `base_voice`；日后删除 `base_voice`
也不会影响任何由它混音出的音色。
:::

## 在自定义音色之间迭代混音

由于每个混音后的音色本身就是一个已存储的 `voice_...` 资源，你可以
在自定义音色之间链式混音——从一个设计生成或此前混音的音色出发，逐步打磨特定的声音特征：

:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# Start from an existing prompted voice ID (designed or previously remixed)
source_voice_id = "voice_abc123..."

# Create a new variation while preserving the core vocal identity
remixed_variation = client.voices.create(
    store=True,
    voice={
        "model": "gemini-3.8-flash-tts",
        "type": "prompted",
        "prompted": {
            "base_voice": source_voice_id,
            "input": (
                "Keep the same speaker identity and accent, but make the"
                " delivery calmer, softer, and slightly lower in pitch."
            ),
        },
    },
)

print(f"New voice ID: {remixed_variation.id}")
print(f"Remixed from: {remixed_variation.prompted.base_voice}")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

// Start from an existing prompted voice ID (designed or previously remixed)
const sourceVoiceId = "voice_abc123...";

// Create a new variation while preserving the core vocal identity
const remixedVariation = await client.voices.create({
  store: true,
  voice: {
    model: "gemini-3.8-flash-tts",
    type: "prompted",
    prompted: {
      base_voice: sourceVoiceId,
      input:
        "Keep the same speaker identity and accent, but make the delivery calmer, softer, and slightly lower in pitch.",
    },
  },
});

console.log(`New voice ID: ${remixedVariation.id}`);
console.log(`Remixed from: ${remixedVariation.prompted?.base_voice}`);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/voices" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "store": true,
    "voice": {
      "model": "gemini-3.8-flash-tts",
      "type": "prompted",
      "prompted": {
        "base_voice": "voice_abc123...",
        "input": "Keep the same speaker identity and accent, but make the delivery calmer, softer, and slightly lower in pitch."
      }
    }
  }'
```

:::

## 管理与查看混音音色

混音音色以 `type="prompted"` 存储在你的项目中。当你
获取或列出自定义音色时，混音音色会同时包含
`voice.prompted.base_voice` 和 `voice.prompted.input`，便于你追踪
音色库中的继承关系。调用 `GetVoice` 还会返回 `sample_audio`
（`audio/wav`），让你随时重放预览音频。

*   **配额层级要求：** 语音混音需要 **付费层级（Tier 1 或
    更高）** 的 Gemini API 项目（请参阅[速率限制](/docs/rate-limits)）。
*   **项目配额：** 每个项目最多 **200 个有状态音色（`store=True`）**，
    由设计生成、混音和存储的复制音色共享。
*   **保留期（TTL）：** **自上次使用起 1 年（`expire_time`）**。每当你
    使用某个已存储音色合成语音，或在新的混音请求中将其作为 `base_voice` 引用时，
    其 1 年过期窗口会自动重置。

:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# List all custom prompted voices (both designed and remixed)
response = client.voices.list(type_=["prompted"])
for v in response.voices or []:
    base = v.prompted.base_voice if v.prompted else None
    prompt = v.prompted.input if v.prompted else None
    print(f"{v.id} | base_voice={base} | expires={v.expire_time} | prompt={prompt}")

# Retrieve a specific remixed voice (including its sample_audio WAV preview)
voice_info = client.voices.get(id="voice_abc123...")
if voice_info.sample_audio and voice_info.sample_audio.data:
    with open("fetched_remix_preview.wav", "wb") as f:
        f.write(base64.b64decode(voice_info.sample_audio.data))

# Delete a remixed voice when no longer needed
client.voices.delete(id="voice_abc123...")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

// List all custom prompted voices (both designed and remixed)
const response = await client.voices.list({ type: ["prompted"] });
for (const v of response.voices ?? []) {
  console.log(
    `${v.id} | base_voice=${v.prompted?.base_voice ?? "none"} | expires=${v.expire_time} | prompt=${v.prompted?.input}`
  );
}

// Retrieve a specific remixed voice (including its sample_audio WAV preview)
const voiceInfo = await client.voices.get("voice_abc123...");
if (voiceInfo.sample_audio?.data) {
  fs.writeFileSync(
    "fetched_remix_preview.wav",
    Buffer.from(voiceInfo.sample_audio.data, "base64")
  );
}

// Delete a remixed voice when no longer needed
await client.voices.delete("voice_abc123...");
```

@tab REST

```bash
# List all custom prompted voices (both designed and remixed)
curl -G "https://generativelanguage.googleapis.com/v1beta/voices" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  --data-urlencode "type=prompted"

# Get metadata and sample_audio preview for a specific remixed voice
curl "https://generativelanguage.googleapis.com/v1beta/voices/voice_abc123..." \
  -H "x-goog-api-key: $GEMINI_API_KEY"

# Delete a remixed voice
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/voices/voice_abc123..." \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::

## 语音混音的提示最佳实践

*   **描述相对调整，而不是重复完整人设：**
    由于模型以 `base_voice` 的声学特征为锚点，请把
    `prompted.input` 集中在你想改变的具体特征上——例如年龄、
    音色、音高、语速或声音能量。
*   **依赖默认的语言和口音保持：** 相对混音 prompt
    会保留 `base_voice` 的基准语言和地区口音，
    除非你在 `prompted.input` 中明确指定新的语言或口音。
*   **链式混音时每步只修改一两个特征：** 跨多次迭代打磨
    音色时，每次调用只调整一组聚焦的属性，
    并在链式执行下一次编辑前试听 `sample_audio` 预览。
*   **永久性声音特征用语音混音，轮次级表演用 `speech_metadata.style`：**
    使用语音混音来永久改变
    角色的基准音色（例如年龄、口音、音高或默认人设）。
    在 TTS 合成过程中使用 `speech_metadata.style` 传达临时的、逐轮次
    的表达指令（例如 `"whispering"` 或 `"excited"`）。

| 混音目标 | 示例 `base_voice` | 示例 `prompted.input` |
| :--- | :--- | :--- |
| **年龄与音色改变** | `"Puck"` | `"Make the voice sound 20 years older with a deeper, slightly gravelly baritone timbre while keeping the friendly warmth."` |
| **地区口音适配** | `"Kore"` | `"Change the accent to Australian English while preserving the clear, confident studio delivery."` |
| **领域与语速调整** | `"voice_abc123..."`（设计生成的音色） | `"Adapt this voice for late-night meditation narration: lower the vocal projection, slow the pacing, and soften the tone."` |
| **能量与投射变化** | `"voice_def456..."`（混音音色） | `"Increase vocal energy and projection so the speaker sounds like an upbeat live event announcer."` |

## 后续步骤

* 在
  [音色设计](/docs/voice-design)中从零创建自定义人声音色。
* 在
  [音色复刻](/docs/voice-replication)中根据参考音频复刻说话人的音色。
* 在
  [文本转语音指南](/docs/speech-generation)中探索轮次级风格控制、内联声音标签和多说话人对话。
* 在
  [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts) 和
  [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts) 模型
  页面上对比模型规格。
