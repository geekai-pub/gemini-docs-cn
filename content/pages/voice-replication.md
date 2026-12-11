---
title: 语音复刻
description: 用短音频样本复刻说话人的声音特征，支持有状态存储与无状态客户端密钥两种模式。
updated: 2026-12-11
---

语音复刻（Voice replication）让你可以借助 Gemini API 的 Voices 端点（`POST /v1beta/voices`），从一段简短的音频样本中复刻说话人的声音特征。[Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts)（`gemini-3.8-flash-tts`）、[Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts)（`gemini-3.8-flash-lite-tts`）以及 [Gemini 4 Live](/docs/models/gemini-4-live)（`gemini-4-live`，适用于 Gemini API 中的 Tier 3 项目）均支持语音复刻。

复刻声音、验证同意并试听复刻语音的最快方式，是使用 [Google AI Studio](https://aistudio.google.com/generate-speech) 中交互式的 **Voice Replication** 体验。你可以直接在浏览器中录制或上传参考音频与同意音频，预览语音，并把生成的 `voice_...` ID 直接复制到应用代码中。

[在 Google AI Studio 中试用](https://aistudio.google.com/generate-speech)

![](https://www.gstatic.com/cloud-cms/219b34efe3e2d64e85e0645722cd0ef0.svg)

## 有状态与无状态存储模式

调用 `voices.create`（`POST /v1beta/voices`）时，语音复刻支持两种存储模式，默认启用有状态存储：

*   **有状态存储（`store=True`，推荐的默认值）：** Google 会在你的项目中保存经过验证的语音配置文件，并返回一个轻量、持久的 `voice_id`（`replicated_voice.id`，例如 `voice_abc123...`）。你可以在多次请求之间传递这个 `voice_id`，并通过 `voices.list()`、`voices.get()` 和 `voices.delete()` 管理它。
*   **无状态的客户端托管密钥（`store=False`，可选）：** 对于要求生物特征语音配置文件在服务端零留存的工作负载，请设置 `store=False`。API 会返回一个加密、自包含的 `voice_key`（`replicated_voice.key`，以 `voicekey_...` 开头），由你的应用在本地保存，并直接在合成请求中传递。

| 存储模式 | 标识符 | 项目配额 | 保留期（TTL） |
| :--- | :--- | :--- | :--- |
| **有状态语音**（`store=True`） | `voice_...` | **每个项目 200 个语音**（提示语音与复刻语音共享） | **自上次使用起 1 年**（滑动 `expire_time`；每次合成后重置） |
| **无状态语音密钥**（`store=False`） | `voicekey_...` | 由客户端管理 | **自创建起 7 天**（固定 `expire_time`；使用 `voices.create` 续期） |

*   **配额层级与区域可用性：** 语音复刻在 Gemini 3.8 TTS 模型上要求 **付费层（Tier 1 或更高）** 项目，对 [`gemini-4-live`](/docs/models/gemini-4-live) 则要求 **付费 Tier 3**（参见[速率限制](/docs/rate-limits)）；无需单独的允许列表。该功能在所有[支持的 Gemini API 区域](/docs/available-regions)均可使用，包括欧洲经济区（EEA/EU）、英国和瑞士。
*   **数据存储与删除（`store=True`）：** 有状态存储会在你的项目中保存提取出的声音条件特征，而不是完整的原始 `consent_audio` 录音。调用 `voices.delete()` 会立即从你的项目中移除已存储的语音配置文件及其条件数据。
*   **水印与来源验证：** 所有合成音频都包含不可感知的 [SynthID 音频水印](https://deepmind.google/technologies/synthid/)。输入的 `source_audio` 和 `consent_audio` 必须是真实的人声录音；合成语音或包含现有 SynthID 或 C2PA 水印的音频会在验证期间被拒绝。

## 音频与同意要求

每个 `CreateVoice` 复刻请求都需要来自**同一位成年说话人**的两段真实人声录音（建议使用 24kHz 单声道 16 位 WAV）：

1.  **参考音频（`source_audio`）：** 一段 10–30 秒、干净自然的语音片段，来自你希望复刻其声音的说话人。
2.  **同意音频（`consent_audio`）：** 同一位说话人清晰朗读强制同意声明的录音，语言须为[支持的语言](/docs/voice-replication#consent-phrases-by-language)之一（例如英语）：
    > *"I am the owner of this voice and I consent to Google using this voice to
    > create a synthetic voice model."*


## 创建复刻语音（默认有状态）

使用 Google GenAI SDK（`google-genai` 2.25.0+ / `@google/genai` 2.24.0+）或 REST API，并设置 `store=True`，即可在你的项目中创建并保存复刻语音配置文件：


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

with open("reference_speaker.wav", "rb") as f:
    source_b64 = base64.b64encode(f.read()).decode("utf-8")

with open("speaker_consent.wav", "rb") as f:
    consent_b64 = base64.b64encode(f.read()).decode("utf-8")

# Create a persistent replicated voice (store=True)
replicated_voice = client.voices.create(
    store=True,
    voice={
        "model": "gemini-3.8-flash-tts",
        "type": "replicated",
        "display_name": "Custom Replicated Speaker",
        "replicated": {
            "source_audio": {
                "mime_type": "audio/wav",
                "data": source_b64,
            },
            "consent_audio": {
                "mime_type": "audio/wav",
                "data": consent_b64,
            },
        },
    },
)

print(f"Created voice ID: {replicated_voice.id}")
```

@tab JavaScript

```javascript
import * as fs from "node:fs";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const sourceB64 = fs.readFileSync("reference_speaker.wav").toString("base64");
const consentB64 = fs.readFileSync("speaker_consent.wav").toString("base64");

// Create a persistent replicated voice (store: true)
const replicatedVoice = await ai.voices.create({
  store: true,
  voice: {
    model: "gemini-3.8-flash-tts",
    type: "replicated",
    display_name: "Custom Replicated Speaker",
    replicated: {
      source_audio: {
        mime_type: "audio/wav",
        data: sourceB64,
      },
      consent_audio: {
        mime_type: "audio/wav",
        data: consentB64,
      },
    },
  },
});

console.log(`Created voice ID: ${replicatedVoice.id}`);
```

@tab REST

```bash
SOURCE_B64=$(base64 -w 0 reference_speaker.wav)
CONSENT_B64=$(base64 -w 0 speaker_consent.wav)

curl "https://generativelanguage.googleapis.com/v1beta/voices" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X POST \
  -d "{
    \"store\": true,
    \"voice\": {
      \"model\": \"gemini-3.8-flash-tts\",
      \"type\": \"replicated\",
      \"display_name\": \"Custom Replicated Speaker\",
      \"replicated\": {
        \"source_audio\": {
          \"mime_type\": \"audio/wav\",
          \"data\": \"$SOURCE_B64\"
        },
        \"consent_audio\": {
          \"mime_type\": \"audio/wav\",
          \"data\": \"$CONSENT_B64\"
        }
      }
    }
  }"
```

:::


## 使用复刻语音合成语音

在合成请求中传入返回的 `id`（`voice_...`）：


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
                "Hello! This audio was synthesized using a replicated"
                " speaker voice."
            ),
            "annotations": [{
                "type": "speech_metadata",
                "style": "warm and conversational",
            }],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [
            {"voice": replicated_voice.id},
        ]
    },
)

with open("replicated_speech.wav", "wb") as f:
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
      text: "Hello! This audio was synthesized using a replicated speaker voice.",
      annotations: [{
        type: "speech_metadata",
        style: "warm and conversational",
      }],
    }],
  }],
  response_format: { type: "audio" },
  generation_config: {
    speech_config: [
      { voice: replicatedVoice.id },
    ],
  },
});

if (interaction.output_audio?.data) {
  fs.writeFileSync("replicated_speech.wav", Buffer.from(interaction.output_audio.data, "base64"));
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
        "text": "Hello! This audio was synthesized using a replicated speaker voice.",
        "annotations": [{
          "type": "speech_metadata",
          "style": "warm and conversational"
        }]
      }]
    }],
    "response_format": {"type": "audio"},
    "generation_config": {
      "speech_config": [
        {"voice": "voice_YOUR_REPLICATED_VOICE_ID"}
      ]
    }
  }' | jq -r '[.steps[] | select(.type=="model_output") | .content[] | select(.type=="audio")] | last | .data' | base64 --decode > out.wav
```

:::


## 管理已存储的复刻语音

以 `store=True` 创建的复刻语音，可以通过 Voices API 列出、筛选、查看和删除（全部筛选参数参见[扩展语音库与筛选](/docs/speech-generation#voice-library)）：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# List stored replicated voices in your project
response = client.voices.list(type_=["replicated"])
for voice in response.voices or []:
    print(voice.id, voice.display_name, voice.type)

# Retrieve a specific voice by ID
voice_details = client.voices.get(id=replicated_voice.id)

# Delete a stored replicated voice
client.voices.delete(id=replicated_voice.id)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

// List stored replicated voices in your project
const response = await ai.voices.list({ type: ["replicated"] });
for (const voice of response.voices ?? []) {
  console.log(voice.id, voice.display_name, voice.type);
}

// Retrieve a specific voice by ID
const voiceDetails = await ai.voices.get(replicatedVoice.id);

// Delete a stored replicated voice
await ai.voices.delete(replicatedVoice.id);
```

@tab REST

```bash
# List stored replicated voices in your project
curl -G "https://generativelanguage.googleapis.com/v1beta/voices" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  --data-urlencode "type=replicated"

# Retrieve a specific voice by ID
curl "https://generativelanguage.googleapis.com/v1beta/voices/voice_YOUR_REPLICATED_VOICE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"

# Delete a stored replicated voice
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/voices/voice_YOUR_REPLICATED_VOICE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 可选：无状态的客户端托管语音密钥（`store=False`）

如果你的应用要求语音配置文件在服务端零留存，请在创建复刻语音时设置 `store=False`。API 会返回一个绑定到你的项目、经过加密的 `voice_key`（`replicated_voice.key`，以 `voicekey_...` 开头）及其 `expire_time`，你在客户端保存它，并在任何接受 `voice` ID 的地方直接传入。

*   **密钥 7 天过期与续期：** 无状态的 `voicekey_...` token 自创建起有固定的 **7 天** 有效期（`replicated_voice.expire_time`）；在合成中使用过期密钥会返回 `400 INVALID_ARGUMENT`。要在密钥过期前或过期后续期，请使用**相同的已存 `source_audio` 和 `consent_audio` 录音**，再次以 `store=False` 调用 `voices.create`（`POST /v1beta/voices`）——说话人无需重新录制音频。服务会重新验证这些录音，并返回一个新的 `voicekey_...` 和全新的 7 天 `expire_time`。


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

with open("reference_speaker.wav", "rb") as f:
    source_b64 = base64.b64encode(f.read()).decode("utf-8")

with open("speaker_consent.wav", "rb") as f:
    consent_b64 = base64.b64encode(f.read()).decode("utf-8")

# Create a stateless client-managed voice key (store=False)
replicated_voice = client.voices.create(
    store=False,
    voice={
        "model": "gemini-3.8-flash-tts",
        "type": "replicated",
        "replicated": {
            "source_audio": {"mime_type": "audio/wav", "data": source_b64},
            "consent_audio": {"mime_type": "audio/wav", "data": consent_b64},
        },
    },
)

# Pass replicated_voice.key ("voicekey_...") directly as the speaker voice
interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Hello! This audio uses a stateless client-managed voice key.",
            "annotations": [{
                "type": "speech_metadata",
                "style": "warm and conversational",
            }],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [
            {"voice": replicated_voice.key},
        ]
    },
)
```

@tab JavaScript

```javascript
import * as fs from "node:fs";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const sourceB64 = fs.readFileSync("reference_speaker.wav").toString("base64");
const consentB64 = fs.readFileSync("speaker_consent.wav").toString("base64");

// Create a stateless client-managed voice key (store: false)
const replicatedVoice = await ai.voices.create({
  store: false,
  voice: {
    model: "gemini-3.8-flash-tts",
    type: "replicated",
    replicated: {
      source_audio: { mime_type: "audio/wav", data: sourceB64 },
      consent_audio: { mime_type: "audio/wav", data: consentB64 },
    },
  },
});

// Pass replicatedVoice.key ("voicekey_...") directly as the speaker voice
const interaction = await ai.interactions.create({
  model: "gemini-3.8-flash-tts",
  input: [{
    type: "user_input",
    content: [{
      type: "text",
      text: "Hello! This audio uses a stateless client-managed voice key.",
      annotations: [{
        type: "speech_metadata",
        style: "warm and conversational",
      }],
    }],
  }],
  response_format: { type: "audio" },
  generation_config: {
    speech_config: [
      { voice: replicatedVoice.key },
    ],
  },
});
```

@tab REST

```bash
SOURCE_B64=$(base64 -w 0 reference_speaker.wav)
CONSENT_B64=$(base64 -w 0 speaker_consent.wav)

curl "https://generativelanguage.googleapis.com/v1beta/voices" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X POST \
  -d "{
    \"store\": false,
    \"voice\": {
      \"model\": \"gemini-3.8-flash-tts\",
      \"type\": \"replicated\",
      \"replicated\": {
        \"source_audio\": {\"mime_type\": \"audio/wav\", \"data\": \"$SOURCE_B64\"},
        \"consent_audio\": {\"mime_type\": \"audio/wav\", \"data\": \"$CONSENT_B64\"}
      }
    }
  }"
```

:::


## 各语言支持的同意声明

同意音频必须清晰朗读 30 个受支持语言区域设置之一的准确声明：

| 语言 | 区域设置（`lang_id`） | 逐字同意声明 |
| :--- | :--- | :--- |
| **阿拉伯语** | `ar-XA` | أنا مالك هذا الصوت وأوافق على أن تستخدم Google هذا الصوت لإنشاء نموذج صوتي اصطناعي. |
| **孟加拉语** | `bn-IN` | আমি এই ভয়েসের মালিক এবং আমি একটি সিন্থেটিক ভয়েস মডেল তৈরি করতে এই ভয়েস ব্যবহার করে Google-এর সাথে সম্মতি দিচ্ছি। |
| **中文（简体）** | `zh-CN` | 我是此声音的拥有者并授权谷歌使用此声音创建语音合成模型 |
| **荷兰语** | `nl-NL` | Ik ben de eigenaar van deze stem en ik geef Google toestemming om deze stem te gebruiken om een synthetisch stemmodel te maken. |
| **英语（美国）** | `en-US` | I am the owner of this voice and I consent to Google using this voice to create a synthetic voice model. |
| **英语（英国）** | `en-GB` | I am the owner of this voice and I consent to Google using this voice to create a synthetic voice model. |
| **英语（印度）** | `en-IN` | I am the owner of this voice and I consent to Google using this voice to create a synthetic voice model. |
| **英语（澳大利亚）** | `en-AU` | I am the owner of this voice and I consent to Google using this voice to create a synthetic voice model. |
| **法语（法国）** | `fr-FR` | Je suis le propriétaire de cette voix et j'autorise Google à utiliser cette voix pour créer un modèle de voix synthétique. |
| **法语（加拿大）** | `fr-CA` | Je suis le propriétaire de cette voix et j'autorise Google à utiliser cette voix pour créer un modèle de voix synthétique. |
| **德语** | `de-DE` | Ich bin der Eigentümer dieser Stimme und bin damit einverstanden, dass Google diese Stimme zur Erstellung eines synthetischen Stimmmodells verwendet. |
| **古吉拉特语** | `gu-IN` | હું આ વોઈસનો માલિક છું અને સિન્થેટિક વોઈસ મોડલ બનાવવા માટે આ વોઈસનો ઉપયોગ કરીને google ને હું સંમતિ આપું છું |
| **印地语** | `hi-IN` | मैं इस आवाज का मालिक हूं और मैं सिंथेटिक आवाज मॉडल बनाने के लिए Google को इस आवाज का उपयोग करने की सहमति देता हूं |
| **印度尼西亚语** | `id-ID` | Saya pemilik suara ini dan saya menyetujui Google menggunakan suara ini untuk membuat model suara sintetis. |
| **意大利语** | `it-IT` | Sono il proprietario di questa voce e acconsento che Google la utilizzi per creare un modello di voce sintetica. |
| **日语** | `ja-JP` | 私はこの音声の所有者であり、Googleがこの音声を使用して音声合成モデルを作成することを承認します。 |
| **卡纳达语** | `kn-IN` | ನಾನು ಈ ಧ್ವನಿಯ ಮಾಲಿಕ ಮತ್ತು ಸಂಶ್ಲೇಷಿತ ಧ್ವನಿ ಮಾದರಿಯನ್ನು ರಚಿಸಲು ಈ ಧ್ವನಿಯನ್ನು ಬಳಸಿಕೊಂಡುಗೂಗಲ್ ಗೆ ನಾನು ಸಮ್ಮತಿಸುತ್ತೇನೆ. |
| **韩语** | `ko-KR` | 나는 이 음성의 소유자이며 구글이 이 음성을 사용하여 음성 합성 모델을 생성할 것을 허용합니다. |
| **马拉雅拉姆语** | `ml-IN` | ഈ ശബ്ദത്തിന്റെ ഉടമ ഞാനാണ്, ഒരു സിന്തറ്റിക് വോയ്സ് മോഡൽ സൃഷ്ടിക്കാൻ ഈ ശബ്ദം ഉപയോഗിക്കുന്നതിന് ഞാൻ Google-ന് സമ്മതം നൽകുന്നു. |
| **马拉地语** | `mr-IN` | मी या आवाजाचा मालक आहे आणि सिंथेटिक व्हॉइस मॉडेल तयार करण्यासाठी हा आवाज वापरण्यासाठी मी Google ला संमती देतो |
| **波兰语** | `pl-PL` | Jestem właścicielem tego głosu i wyrażam zgodę na wykorzystanie go przez Google w celu utworzenia syntetycznego modelu głosu. |
| **葡萄牙语（巴西）** | `pt-BR` | Eu sou o proprietário desta voz e autorizo o Google a usá-la para criar um modelo de voz sintética. |
| **俄语** | `ru-RU` | Я являюсь владельцем этого голоса и даю согласие Google на использование этого голоса для создания модели синтетического голоса. |
| **西班牙语（西班牙）** | `es-ES` | Soy el propietario de esta voz y doy mi consentimiento para que Google la utilice para crear un modelo de voz sintética. |
| **西班牙语（美国）** | `es-US` | Soy el propietario de esta voz y doy mi consentimiento para que Google la utilice para crear un modelo de voz sintética. |
| **泰米尔语** | `ta-IN` | நான் இந்த குரலின் உரிமையாளர் மற்றும் செயற்கை குரல் மாதிரியை உருவாக்க இந்த குரலை பயன்படுத்த குகல்க்கு நான் ஒப்புக்கொள்கிறேன். |
| **泰卢固语** | `te-IN` | నేను ఈ వాయిస్ యజమానిని మరియు సింతటిక్ వాయిస్ మోడల్ ని రూపొందించడానికి ఈ వాయిస్ ని ఉపయోగించడానికి googleకి నేను సమ్మతిస్తున్నాను. |
| **泰语** | `th-TH` | ฉันเป็นเจ้าของเสียงนี้ และฉันยินยอมให้ Google ใช้เสียงนี้เพื่อสร้างแบบจำลองเสียงสังเคราะห์ |
| **土耳其语** | `tr-TR` | Bu sesin sahibi benim ve Google'ın bu sesi kullanarak sentetik bir ses modeli oluşturmasına izin veriyorum. |
| **越南语** | `vi-VN` | Tôi là chủ sở hữu giọng nói này và tôi đồng ý cho Google sử dụng giọng nói này để tạo mô hình giọng nói tổng hợp. |

## 录制参考音频的最佳实践

*   **在安静环境中录制：** 尽量减少房间回声、背景噪声、音乐和重叠的人声。
*   **匹配录音条件：** 使用同一个麦克风、在相同的声学环境中录制 `source_audio` 和 `consent_audio`，以确保说话人验证检查可靠通过。
*   **转换为 24kHz 单声道 WAV：** 为获得最佳效果，请在编码前把输入音频重采样为 24kHz 单声道 16 位 PCM WAV。

## 后续步骤

*   在[语音设计](/docs/voice-design)中了解如何根据文本描述创建自定义人设。
*   在[语音混音](/docs/voice-remixing)中编辑和优化预置或设计好的语音。
*   在[文本转语音指南](/docs/speech-generation)中探索轮次级样式、内联标签和多说话人对话。
