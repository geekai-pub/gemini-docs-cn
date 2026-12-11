---
title: Live 实时翻译
description: 使用 gemini-4-live-translate 做低延迟语音互译：会话配置、音色选择、临时令牌约束与超时处理。
updated: 2026-12-11
---

`gemini-4-live-translate` 是 Live API 中的专用翻译模型，支持 70 多种语言之间的实时语音互译。你把一种语言的音频流送入会话，就会持续收到另一种语言的合成语音，无需等待「一句话结束」再开始翻译。

## 它和对话智能体的区别

| 实时智能体 | 实时翻译 |
| --- | --- |
| 扮演助手：倾听、推理、代为行动 | 扮演同声传译：一条实时翻译流水线 |
| 按轮次交互，依赖停顿与打断 | 连续流式处理，边说边译 |
| 支持函数调用、搜索与指令 | 仅支持翻译；可用系统指令约束译法，但不支持工具 |
| 支持文本、音频、视频、图片 | 输入仅限音频，以保证严格的实时延迟 |
| 配置项繁多 | 只需 `targetLanguageCode`、`echoTargetLanguage`，可选 `speechConfig` 与 `systemInstruction` |

## 最小示例

```python
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    input_audio_transcription=types.AudioTranscriptionConfig(),
    output_audio_transcription=types.AudioTranscriptionConfig(),
    translation_config=types.TranslationConfig(
        target_language_code="pl",
        echo_target_language=True,
    ),
)

async with client.aio.live.connect(model="gemini-4-live-translate", config=config) as session:
    await session.send_realtime_input(
        audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
    )
```

建议在接收循环中同时处理 `input_transcription`、`output_transcription`、`model_turn` 的音频分片与 `go_away` 通知。

## 音频规格

| 项目 | 规格 |
| --- | --- |
| 输入 | 16 kHz、16 位、单声道、小端 PCM |
| 输出 | 24 kHz、16 位、单声道、小端 PCM |
| 分片 | 每片 100 ms（16 kHz/16-bit 下为 3,200 字节） |

:::note
翻译会话只接受音频输入，文本输入不受支持。发送 `audio_stream_end` 可以冲刷当前语句并促成最终输出。
:::

## 配置字段

翻译能力通过 setup 中的 `generationConfig.translationConfig` 开启：

| 字段 | 说明 |
| --- | --- |
| `targetLanguageCode` | 目标语言的 BCP-47 代码（如 `"pl"`、`"es"`），默认 `"en"` |
| `echoTargetLanguage` | 输入本身已是目标语言时的行为：`true` 复述输入，`false` 保持沉默；默认 `false` |
| `speechConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | 可选，指定预置音色；省略时使用即时音色克隆 |
| `inputAudioTranscription` / `outputAudioTranscription` | 出现即开启输入/输出文字转写 |

## 音色选择

默认情况下，模型会即时模仿每位说话人的音色、节奏与音高。若希望整场会话使用统一音色，可在 setup 中指定预置音色（音色库超过 2,000 个）：

```python
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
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
```

:::important
只能用 `prebuilt` 类型的音色。通过 Voices API（`POST /v1beta/voices`）创建的自定义音色不被支持，传入 `voice_...` 或 `voicekey_...` 会在建连时报 `400 INVALID_ARGUMENT`；列举音色时务必加 `type=prebuilt` 过滤。音色一旦设定，会话中途不可更改，也无法再按说话人区分声音。
:::

## 系统指令

`systemInstruction` 可在建连时给出术语表、正式程度、称呼方式等约束。例如：把 "deployment pipeline" 固定译为 "canalización de despliegue"，保留 "Cloud Run" 等产品名不译，使用 usted/ustedes 的正式称呼。

限制也很明确：

- 系统指令只能在初始 setup 中设置，中途修改（包括通过 `clientContent` 或 `realtimeInput` 文本消息）不受支持，必须新建会话。
- 只有与 `targetLanguageCode` 一致、用于指导翻译行为的指令才有效。与目标语言冲突、试图改变输出格式或要求做非翻译任务的指令可能被忽略，甚至降低译文质量。

## 客户端应用中的临时令牌

面向浏览器的 client-to-server 架构应使用[临时令牌](/docs/live-api/ephemeral-tokens)，并可把翻译配置锁定在服务端：

- 建令牌时设置 `live_connect_constraints`（REST 为 `bidiGenerateContentSetup`），写入模型与 `translationConfig`。若未设置 `lock_additional_fields`，服务端会锁定整个 setup，忽略客户端传入的 `systemInstruction` 与 `translationConfig`。
- 若希望用户在客户端选择目标语言，则服务端不要写这些字段，并传 `"lock_additional_fields": []`，只锁定已声明部分。
- 临时令牌只能连接 `v1beta` 端点。

## 会话生命周期

| 行为 | 细节 |
| --- | --- |
| 客户端空闲超时 | 120 秒无上行消息（且无模型输出）即断开：WebSocket `1008`（`POLICY_VIOLATION`，HTTP 侧记录 `409 ABORTED`），**不发 `GoAway`** |
| Ping/Pong 无效 | WebSocket 控制帧不计为活动，无法保活 |
| 长暂停/静音 | 先 `audio_stream_end`，随后应主动关闭并重连；若必须保持连接，可发送 16 kHz PCM 静音分片（按音频输入计费） |
| 会话时长 | 最长 60 分钟连续流式翻译，期间服务端自动刷新内部连接 |
| `GoAway` | 到期或维护前发送，`timeLeft` 通常约 50 秒，收到后应尽快新建会话 |

反向代理场景下，下游客户端断开时应立即关闭上游 Gemini 会话，避免空转计费。

## 限制汇总

- 仅支持 Live API（WebSocket 的 `BidiGenerateContent` / `BidiGenerateContentConstrained`），不支持 `generateContent`、`streamGenerateContent` 与 Interactions API。
- 仅音频输入，无文本输入。
- 语言识别在重口音、相近语言（如西班牙语与葡萄牙语）或快速切换时会出错，但这通常只影响输入转写，语言代码与最终译文仍然准确。
- 背景噪声与音乐大部分会被过滤，但并非全部。
- `echoTargetLanguage: true` 时，若输入已是目标语言，背景噪声可能让译文出现杂音。
- 使用 API 的一方有责任取得必要的各方同意，并确保用法符合当地法律与第三方权利。

支持语言超过 70 种，BCP-47 代码（如 `af`、`ar`、`ja`、`pl`、`zh`）可直接填入 `targetLanguageCode`。

## 相关页面

:::cards
- [Live 能力](/docs/live-api/capabilities) — 音频格式、VAD 与原生音频特性。
- [Live 临时令牌](/docs/live-api/ephemeral-tokens) — 客户端安全接入。
- [Live 会话管理](/docs/live-api/session-management) — 超时与重连策略。
- [Live API 概览](/docs/live-api) — 整体架构与实现方式。
:::
