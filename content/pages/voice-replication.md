---
title: 语音复刻
description: 用参考音频与同意音频复刻真人声音，并选择服务端持久存储或客户端无状态密钥。
updated: 2026-12-11
---

语音复刻（Voice replication）可以把一位讲者的声音特征提取出来，用于后续的 TTS 合成。它需要两段真实人声：一段 10–30 秒的参考录音，以及同一位讲者朗读授权声明的一份录音。`gemini-3.8-flash-tts`、`gemini-3.8-flash-lite-tts` 均支持该能力；`gemini-4-live`（Gemini API 中的 Tier 3 项目）同样支持。

相关请求都发往 Voices 端点（`POST /v1beta/voices`），`type` 设为 `"replicated"`。

## 两种存储模式

| 存储模式 | 返回标识 | 项目上限 | 保留期 |
| --- | --- | --- | --- |
| `store=True`（默认，推荐） | `voice_...` | 每项目 200 个（与设计音色共享） | 最后一次使用后 1 年，滑动续期 |
| `store=False` | `voicekey_...` | 客户端自行管理 | 创建后固定 7 天 |

- **持久模式**只保存提取出的声音条件特征，不保存原始 `consent_audio`；调用 `voices.delete()` 会立即移除该声音档案及其条件数据。
- **无状态模式**返回一个绑定项目的加密密钥，适合「服务端不保留任何生物特征」的合规要求。
- **配额要求**：Gemini 3.8 TTS 的复刻需要付费层级（Tier 1 及以上），`gemini-4-live` 需要 Tier 3。
- **水印**：所有合成音频都带有不可感知的 SynthID 音频水印；输入的 `source_audio` 与 `consent_audio` 必须是真人录音，含既有 SynthID 或 C2PA 水印的音频会在校验阶段被拒绝。

## 录音与同意要求

两条录音必须来自**同一位成年讲者**，建议统一为 24 kHz、单声道、16-bit 的 WAV：

1. `source_audio`：用于提取音色的清晰自然语音，时长 10–30 秒。
2. `consent_audio`：同一讲者清晰朗读规定的同意声明。

英文声明原文为：

> I am the owner of this voice and I consent to Google using this voice to create a synthetic voice model.

中文（`zh-CN`）对应的声明为：「我是此声音的拥有者并授权谷歌使用此声音创建语音合成模型」。目前共支持 30 个语言区域，包括 `en-US`、`en-GB`、`ja-JP`、`ko-KR`、`de-DE`、`fr-FR`、`es-ES`、`pt-BR`、`hi-IN`、`ar-XA` 等，必须逐字朗读，不能改写。

## 创建持久复刻声音

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

with open("reference_speaker.wav", "rb") as f:
    source_b64 = base64.b64encode(f.read()).decode("utf-8")
with open("speaker_consent.wav", "rb") as f:
    consent_b64 = base64.b64encode(f.read()).decode("utf-8")

replicated = client.voices.create(
    store=True,
    voice={
        "model": "gemini-3.8-flash-tts",
        "type": "replicated",
        "display_name": "Custom Replicated Speaker",
        "replicated": {
            "source_audio": {"mime_type": "audio/wav", "data": source_b64},
            "consent_audio": {"mime_type": "audio/wav", "data": consent_b64},
        },
    },
)

print(replicated.id)  # voice_...
```

创建成功后，把 `id` 放进合成请求即可：

```python
interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Welcome back. Let's pick up where we left off.",
            "annotations": [{"type": "speech_metadata", "style": "calm and reassuring"}],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={"speech_config": [{"voice": replicated.id}]},
)
```

## 无状态密钥与续期

设置 `store=False` 时，服务端返回 `replicated.key`（形如 `voicekey_...`）与 `expire_time`。你可以把它当作普通 `voice` 值直接使用。密钥自创建起固定 7 天有效，过期后再用会得到 `400 INVALID_ARGUMENT`；续期只需用**同样的两段录音**重新调用一次 `voices.create`，讲者无需重新录制，服务会重新校验并下发新的 7 天密钥。

:::note
无状态密钥绑定项目，请保存在服务端或受控的密钥存储中；不要把它写进前端代码。
:::

## 管理已存储的复刻音色

`store=True` 的音色可随时列出、查询与删除：

```python
response = client.voices.list(type_=["replicated"])
for voice in response.voices or []:
    print(voice.id, voice.display_name, voice.type)

client.voices.get(id=replicated.id)
client.voices.delete(id=replicated.id)
```

## 录音质量清单

- 在安静环境录制，尽量减少混响、背景噪声、音乐与他人说话声。
- 两段录音使用同一麦克风、同一声学环境，说话人校验更容易一次通过。
- 采样前统一转为 24 kHz、单声道、16-bit PCM WAV。

:::warning
复刻他人声音必须取得本人明确同意，并遵守当地关于声音权与深度合成的法律法规。未经许可复刻真实人物声音可能违反服务条款。
:::

## 相关能力

:::cards
- [语音设计](/docs/voice-design) — 从零创造虚构音色人格。
- [语音混音](/docs/voice-remixing) — 在现有音色上做相对修改。
- [文本转语音](/docs/speech-generation) — 回合级风格与内联标签。
:::
