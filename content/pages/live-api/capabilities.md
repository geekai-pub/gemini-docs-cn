---
title: Live 能力
description: Live API 的能力全景：模型差异、音视频收发格式、转写、音色、VAD、媒体分辨率与会话限制。
updated: 2026-12-11
---

本文是 Live API 的能力与配置速查。如果你还没有建立过会话，建议先阅读 [Live API 概览](/docs/live-api)与 [Live 开始（GenAI SDK）](/docs/live-api/get-started-sdk)。

## 各代 Live 模型速览

| 能力 | Gemini 4 Live | Gemini 3.8 Live 系列 | 早期模型（3.1 / 2.5 Flash Live） |
| --- | --- | --- | --- |
| 思考控制 | 统一端点，`thinkingLevel` 省略或 `MINIMAL` 为快速模式；`LOW`/`MEDIUM`/`HIGH` 开启后台推理 | 3.8 Live 用交错推理；深度思考需 `gemini-3.8-live-extended-thinking` | 3.1 用 `thinkingLevel`，2.5 用 `thinkingBudget` |
| 单事件内容 | 一个事件可含多个 part，深度模式需看 `interaction_status` | 一个事件可含多个 part | 早期模型每个事件仅一个 part |
| 主动音频 | 永久开启 | 永久开启（传 `false` 报错） | 2.5 可配置，3.1 不支持 |
| 主动视频 | 支持（`proactive_video: true`） | 不支持 | 不支持 |
| 音色 | 2,000+ 预置音色，Tier 3 支持复刻音色 | 30 个预置音色 | 30 个预置音色 |
| 情感对话 | 已移除 | 已移除 | 仅 2.5 支持 `enable_affective_dialog` |
| 异步函数调用 | 默认模式支持同步+异步+调度；深度模式仅异步 | 支持同步与异步 | 3.1 仅同步 |

## 建立连接

```python
client = genai.Client(http_options={"api_version": "v1beta"})

async with client.aio.live.connect(
    model="gemini-4-live",
    config={"response_modalities": ["AUDIO"]},
) as session:
    ...
```

:::note
Live API 的事件与配置字段仍在演进，生产环境请固定 SDK 版本并关注[发布说明](/docs/changelog)。
:::

## 输入与输出模态

### 音频格式

| 方向 | 格式 |
| --- | --- |
| 上行 | 原始 16 位、16 kHz、小端 PCM，MIME 写 `audio/pcm;rate=16000` |
| 下行 | 原始 16 位、24 kHz、小端 PCM |

输入可以是其他采样率，服务端会重采样；但统一使用 16 kHz 最稳妥。

```python
await session.send_realtime_input(
    audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
)
```

### 文本

```python
await session.send_realtime_input(text="你好，请介绍一下你自己。")
```

### 视频

视频按单帧图片发送（JPEG/PNG），上限 1 fps。摄像头场景通常每秒抓一帧：

```python
await session.send_realtime_input(
    video=types.Blob(data=frame, mime_type="image/jpeg")
)
```

### 增量上下文更新

用 `send_client_content` 可以注入结构化轮次，用来预置或恢复上下文：

```python
turns = [
    {"role": "user", "parts": [{"text": "法国的首都是哪里？"}]},
    {"role": "model", "parts": [{"text": "巴黎。"}]},
]
await session.send_client_content(turns=turns, turn_complete=False)
```

历史较长时，更推荐发送一段摘要，给后续交互留出上下文空间。

## 接收音频与转写

模型音频以分片形式出现在 `server_content.model_turn.parts[].inline_data`。开启 `output_audio_transcription` 后，还能拿到输出语音的文字版本；输入侧同理使用 `input_audio_transcription`。原生音频模型只输出音频，若业务需要文本，就依赖转写而非切换输出模态。

## 音色与语言

`gemini-4-live` 支持 2,000 以上的预置音色，可用 `client.voices.list(type_=["prebuilt"])` 列举；Tier 3 项目还可使用[语音复刻](/docs/voice-replication)生成的音色，但[语音设计](/docs/voice-design)产出的音色不可用。

在 `speech_config` 中设置 `voice_name`，并可附带 BCP-47 的 `language_code`（如 `en-GB`）来调节口音：

```python
config = {
    "response_modalities": ["AUDIO"],
    "speech_config": {
        "voice_config": {"prebuilt_voice_config": {"voice_name": "Kore"}},
        "language_code": "en-GB",
    },
}
```

只设置 `language_code` 而不指定音色时，使用默认音色 Zephyr；省略 `language_code` 时，预置音色默认按 `en-US` 处理，可能覆盖提示词中的口音要求。

## 原生音频特性

**思考**：`gemini-4-live` 用 `thinkingLevel` 控制推理深度，`includeThoughts: true` 可同时接收思考摘要。快速工具与简短对话保持 `MINIMAL`，复杂任务再上调，详见 [Live 思考](/docs/live-api/thinking)。

**情感对话**：按输入语气调整表达风格，仅 Gemini 2.5 Flash Live 支持，新模型已移除 `enable_affective_dialog`。

**主动音频**：模型可判断内容是否相关，无关时保持沉默。Gemini 4 / 3.8 上永久开启，传 `proactive_audio: false` 会报错。

**主动视频**：`gemini-4-live` 独有。开启后模型会「看」着视频流，只在画面变化且有助于用户时才开口，例如提示漏掉的步骤或描述新出现的物体。需要 `proactive_audio` 开启，且 `turn_coverage` 为默认的 `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO` 或 `TURN_INCLUDES_ALL_INPUT`；生成频率随帧率提高，token 消耗同步增加。

## 语音活动检测（VAD）

VAD 让模型知道用户何时在说话，这也是「随时打断」的基础。检测到打断时，当前生成会被取消，只有已发送给客户端的内容保留在历史中；服务端随后推送带 `interrupted: true` 的消息，并附带被取消的函数调用 ID。

默认对连续音频流自动做 VAD，可通过 `realtimeInputConfig.automaticActivityDetection` 调整：

| 参数 | 作用 |
| --- | --- |
| `start_of_speech_sensitivity` | 起始检测灵敏度 |
| `end_of_speech_sensitivity` | 结束检测灵敏度 |
| `prefix_padding_ms` | 起始前保留的音频时长 |
| `silence_duration_ms` | 判定结束所需的静音时长 |

音频流暂停超过一秒（例如用户关闭麦克风）时，应发送 `audio_stream_end` 冲刷缓存，之后可随时恢复发送。也可以关闭自动 VAD，改由客户端手动发送 `activityStart` / `activityEnd` 控制轮次边界；混合模式则介于两者之间。

## Token 与媒体分辨率

服务端消息的 `usage_metadata` 会周期性给出总 token 数与按模态的明细。`mediaResolution` 控制视觉输入的每帧 token 分配（如 `MEDIA_RESOLUTION_LOW`），音频则按固定速率 token 化，不受分辨率设置影响，详见[媒体分辨率](/docs/media-resolution)。

## 限制

| 项目 | 限制 |
| --- | --- |
| 输出模态 | 原生音频模型仅输出 `AUDIO`，需要文本请用转写 |
| 客户端鉴权 | 默认只提供 server-to-server；直连客户端须使用[临时令牌](/docs/live-api/ephemeral-tokens) |
| 会话时长 | 纯音频 15 分钟，音视频 2 分钟；可通过[会话管理](/docs/live-api/session-management)技术无限续接 |
| 上下文 | 原生音频模型 128k token，其他 Live 模型 32k token |
| 语言 | 支持 99 种语言；原生音频模型可自然切换语言，也可在系统指令中限定 |

## 相关页面

:::cards
- [Live 思考](/docs/live-api/thinking) — 后台推理与交互状态。
- [Live 工具调用](/docs/live-api/tools) — 函数、搜索与异步调度。
- [Live 实时翻译](/docs/live-api/live-translate) — 专用翻译模型。
- [Live 会话管理](/docs/live-api/session-management) — 长会话与重连。
- [Live 最佳实践](/docs/live-api/best-practices) — 生产环境建议。
:::
