---
title: 音频理解
description: Gemini 音频理解的完整用法：上传或内联音频、结构化转写、时间戳引用、片段裁剪与 token 计费。
updated: 2026-12-11
---

Gemini 可以直接「听」音频并输出文字：概括内容、回答问题、做说话人区分、判断情绪、按时间点定位。它处理的是通用音频而非只限人声——鸟鸣、警报、环境声都在理解范围内。需要实时语音对话请走 [Live API](/docs/live-api)；专门的流式转写可以通过 Transcribe 模型完成。

## 典型用途

- 描述、总结一段录音，或就内容提问。
- 语音转文字与翻译。
- 说话人分离（谁在什么时候说话）。
- 语音与音乐中的情绪识别。
- 只分析某个时间段的内容。

## 上传音频并提问

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="path/to/sample.mp3")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "描述这段音频的内容。"},
        {"type": "audio", "uri": uploaded_file.uri, "mime_type": uploaded_file.mime_type},
    ]
)

print(interaction.output_text)
```

短音频也可以直接内联 base64（字段为 `data` 而非 `uri`），适合一次性的小文件。多次复用的音频优先上传，避免每轮重复传输。

## 结构化转写：说话人 + 时间戳 + 情感

自由文本转写难以进下游系统。用[结构化输出](/docs/structured-output)限定字段，一次拿到可用于字幕、会议纪要或质检的结果。提示词里写清五项要求：区分说话人、`MM:SS` 时间戳、语言识别、非中文时给翻译、情绪标签。

```python
response_schema = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "segments": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "speaker": {"type": "string"},
                    "timestamp": {"type": "string"},
                    "content": {"type": "string"},
                    "language": {"type": "string"},
                    "emotion": {
                        "type": "string",
                        "enum": ["happy", "sad", "angry", "neutral"]
                    }
                },
                "required": ["speaker", "timestamp", "content", "emotion"]
            }
        }
    }
}

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": prompt},
        {"type": "audio", "uri": uploaded_file.uri, "mime_type": uploaded_file.mime_type},
    ],
    response_format={"type": "text", "mime_type": "application/json", "schema": response_schema}
)
```

:::tip
说话人编号是模型在单次请求内的相对判断，不代表真实身份。跨文件对齐说话人时，额外传入姓名或角色描述会有帮助。
:::

## 逐字稿与时间点

要逐字稿，直接在提示里说清楚：「生成这段语音的逐字稿」。要定位片段，用 `MM:SS` 格式：「给出 02:30 到 03:29 的转写」。时间戳格式对模型来说是强提示，比「中间那段」可靠得多。

## 只分析某一段

在音频 part 上加 `processing`，只把指定区间喂给模型，计费也按裁剪后的时长算：

```python
input=[
    {
        "type": "audio",
        "uri": uploaded_file.uri,
        "mime_type": uploaded_file.mime_type,
        "processing": {"type": "static", "start_offset": "60s", "end_offset": "150s"},
    },
    {"type": "text", "text": "总结这段里说话人的主要观点。"},
]
```

`start_offset` 默认 `"0s"`，超出音频长度返回 `400 INVALID_ARGUMENT`；`end_offset` 默认到文件末尾，超过长度时自动夹到末尾，且必须大于 `start_offset`。

## 估算 token

音频按秒计费：**32 token / 秒**，1 分钟约 1,920 token。需要精确定额时用 `client.models.count_tokens(model=..., contents=[uploaded_file])` 先数一遍再决定是否裁剪。

## 支持的格式

`audio/wav`、`audio/mp3`、`audio/aiff`、`audio/aac`、`audio/ogg`、`audio/flac`、`audio/mpeg`、`audio/m4a`、`audio/l16`、`audio/opus`、`audio/alaw`、`audio/mulaw`、`audio/webm`。L16 等裸流格式常用于电话与实时场景，与 MP3 的处理行为略有差异，接入前先用短样本验证。

## 技术细节

| 项目 | 值 |
| --- | --- |
| Token 速率 | 32 token / 秒（1 分钟 ≈ 1,920） |
| 单次最长 | 9.5 小时音频 |
| 内部采样 | 下采样到 16 Kbps |
| 声道 | 多声道合并为单声道 |
| 非语音 | 可识别鸟鸣、警报等环境声 |

:::important
多声道合并意味着「左右声道分别记录两位说话人」的录音在分离度上会损失。需要严格区分说话人时，尽量使用双人分轨或高质量单麦录音。
:::

## 相关页面

- [语音生成](/docs/speech-generation) — 反向任务：文本转语音。
- [实时转录](/docs/live-api/live-transcribe) — 流式场景。
- [结构化输出](/docs/structured-output) — 让转写直接可入库。
- [文件输入方式](/docs/file-input-methods) 与 [文件管理](/docs/files)。
- [视频理解](/docs/video-understanding) — 需要同时看画面时。
