---
title: 语音转写
description: 用 Gemini Transcribe 1 把长音频转成文本，支持多语言、自定义词表、说话人分离、词级时间戳与智能整理。
updated: 2026-12-11
---

Gemini Transcribe 1（模型代码 `gemini-transcribe-1`）面向**已录制**的音频文件，能把语音转成结构化文本。它擅长处理带口音、有背景噪声、多人多语言的真实录音，单次请求最长支持 8 小时音频，自动识别最多 93 种语言。需要边说边出字的实时字幕请用 [Live 实时转写](/docs/live-api/live-transcribe)（`gemini-transcribe-live-1`）；要对音频做问答或摘要请改用[音频理解](/docs/audio)。

## 快速开始

先把文件上传到 Files API，再把文件 URI 作为 `audio` 输入块传给模型：

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[{"type": "audio", "uri": audio_file.uri, "mime_type": audio_file.mime_type}],
)
print(response.output_text)
```

转写文本统一从 `response.output_text` 读取；也可以用 REST `POST /v1beta/interactions`，请求体结构相同。

## 能力概览

| 能力 | 说明 |
| --- | --- |
| 长音频 | 单次请求最长 8 小时 |
| 自动识别 | 自动检测最多 93 种语言，支持说话人中途切换语言 |
| 自定义词表 | 最多 1,000 个领域术语、缩写或专有名词 |
| 说话人分离 | 最多 8 位讲者，但音频长度需不超过 15 分钟 |
| 词级时间戳 | 为每个词返回起止偏移，支持最长 8 小时音频 |
| 智能整理 | 删除口头禅、补标点、做逆文本规范化（如把「twenty six million dollars」写成 `$26M`） |
| 语音编辑 | Smart 模式默认开启，可用口述指令改写听写内容或既有文本 |

## 常用配置

语言、词表、说话人分离与时间戳都放在 `generation_config.transcription_config` 里：

```python
generation_config = {
    "transcription_config": {
        "language_codes": ["es-ES"],  # BCP-47；省略或空数组 = 自动检测
        "custom_vocabulary": ["Gemini", "Kubernetes", "BigQuery"],  # 最多 1,000 条
        "mode": {
            "type": "verbatim",
            "diarization_mode": "speaker",        # 给片段打 spk:0 / spk:1 标签
            "timestamp_granularities": ["word"],  # 每个词附带起止偏移
        },
    }
}
```

已知语言时提供 `language_codes` 通常能提升准确率。词表里放「容易听错的专有词」而非常用词：1,000 条是硬上限，但几十条高价值术语往往效果更好。

:::note
说话人分离只支持 15 分钟以内的录音。更长的素材请关闭分离，或按 15 分钟切片后分别处理。
:::

## 两种转写模式

| 对比项 | `verbatim`（默认） | `smart` |
| --- | --- | --- |
| 输出风格 | 逐字的原始转写 | 面向阅读的整理稿 |
| 口头禅处理 | 保留 | 删除赘词、结巴、错误开头 |
| 自我更正 | 原样保留 | 直接采用最终修正（「周二，不对，周三下午两点」→ 周三 14:00） |
| 排版 | 无 | 自动分段、编号列表、项目符号、日期与金额格式化 |
| 与时间戳/分离共用 | 支持 | 不支持 |

`smart` 还默认开启**语音编辑**：讲者可以在同一段录音里说完内容后继续说「把最后一句改成……」，模型会返回编辑后的完整文本。若要修改已有稿件，把 `mode` 写成对象并附上 `source_text`（上限 64 KiB）：

```python
generation_config = {
    "transcription_config": {
        "mode": {"type": "smart", "source_text": "The meeting is at 2:00 PM tomorrow in building 42."},
    }
}
```

在 Live API 的双向会话里，Smart 模式同样默认启用语音编辑，并会在每轮结束后自动把最新转写更新为活动源文本。

## 解析输出

在 `verbatim` 模式下，除 `output_text` 外还会返回 `word_info` 注解，挂在交互内容的 `annotations` 上：

- 设置了 `["word"]` 粒度时，每个 `word_info` 对应一个词，带 `start_offset`、`end_offset`。
- 未设置粒度（纯逐字或仅做分离）时，每个 `word_info` 覆盖一个完整片段，含 `text`、`speaker`、`language_code`，但没有时间偏移。

```python
for step in response.steps or []:
    for content in step.content or []:
        for a in content.annotations or []:
            if getattr(a, "type", None) == "word_info":
                print(a.speaker, a.start_offset, a.end_offset, a.text)
```

:::important
`word_info` 的 `start_index` / `end_index` 是 `content.text` 的 **UTF-8 字节偏移**，不是字符下标。处理中文等非 ASCII 文本时，要先把文本编码成 UTF-8 字节再切片。
:::

## 支持的格式

`audio/wav`、`audio/mp3`、`audio/aiff`、`audio/aac`、`audio/ogg`、`audio/flac`、`audio/mpeg`、`audio/m4a`、`audio/opus`、`audio/webm`，以及需要显式采样率参数的 L16：`audio/l16;rate=16000`（要求 s16le 样本）。封装在 WAV/AU 容器里的 G.711（A-law/μ-law）可用容器类型上传，裸的 `audio/alaw`、`audio/mulaw` 不受支持。

## 实践建议

- 音频尽量干净，避免严重削波与多路混音重叠；长录音使用 `background=True` 创建交互，再轮询 `client.interactions.get(interaction.id)` 直到 `status == "completed"`，避免同步 HTTP 超时。
- 文件输入方式不止上传：外链或签名 URL（≤15 MB）、注册过的 Cloud Storage URI（≤2 GB）、内联 base64 都可，详见[文件输入方式](/docs/file-input-methods)。

:::cards
- [Live 实时转写](/docs/live-api/live-transcribe) — 双向流式字幕与语音编辑。
- [音频理解](/docs/audio) — 对音频内容提问、摘要与抽取。
- [文本转语音](/docs/speech-generation) — 反向的语音合成能力。
- [价格](/docs/pricing) — 转写模型计费。
:::
