---
title: 音乐生成
description: 使用 Lyria 系列模型创作音乐、续写片段并进行实时演奏。
updated: 2026-12-11
---

Lyria 是 Gemini API 的音乐生成模型家族，覆盖从完整歌曲片段生成到实时即兴演奏的场景。你可以描述风格、乐器、情绪与结构，让模型生成可下载的音频。

## 模型家族

| 模型 | 用途 |
| --- | --- |
| Lyria 3.5 | 高质量音乐生成，支持结构化的曲式描述 |
| Lyria Clip | 短片段生成与续写，适合为视频配乐 |
| Lyria RealTime | 通过 Live API 实时生成音乐，支持动态调整风格与密度 |

## 生成一段音乐

以下示例展示请求结构，参数以模型页为准：

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="lyria-3.5",
    input="30 秒的温暖爵士钢琴三重奏，中速摇摆，结尾自然收束",
    response_format={"type": "audio", "duration_seconds": 30},
)

with open("jazz.wav", "wb") as f:
    f.write(interaction.output_audio.data)
```

## 描述音乐的写法

好的音乐提示词通常包含四层信息：

1. **风格与年代**：「1990 年代 trip-hop」「巴洛克室内乐」。
2. **乐器与编制**：「弦乐四重奏」「电吉他 + 合成器 + 轻薄鼓组」。
3. **情绪与速度**：「忧郁但克制」「BPM 90，渐进增强」。
4. **结构**：「前奏 8 秒 → 主歌 → 副歌 → 淡出」。

:::tip
为视频配乐时，先确定时长与情绪曲线，再生成 2–3 个候选片段试听，最后选取最贴合画面的版本。
:::

## 实时音乐（Lyria RealTime）

RealTime 模式通过 Live API 建立长连接，适合装置艺术、直播与互动演出：

- 连接后持续接收生成的音频流。
- 可以在会话中调整提示词，实时改变风格与强度。
- 音频格式与采样率以 Live API 文档为准。

## 使用须知

:::warning
请确保你拥有生成内容所需的素材权利，不要模仿仍在世的艺术家风格或复刻受版权保护的旋律。将生成音乐用于商业发行前，请阅读官方条款并自行完成合规审查。
:::

## 相关页面

:::cards
- [视频生成](/docs/veo) — 为生成的视频配乐。
- [Live API 概览](/docs/live-api) — 实时音频会话的基础。
- [所有模型](/docs/models) — 查看音频相关模型清单。
:::
