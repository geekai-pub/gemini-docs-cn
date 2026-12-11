---
title: 视频生成
description: 使用 Gemini Omni 从文本或图像生成带声音的视频片段。
updated: 2026-12-11
---

Gemini Omni 系列模型原生支持视频理解与生成：你可以用一句话或一张图作为起点，生成连续镜头，并对光线、镜头运动与风格进行控制。

## 能力概览

- **文本生成视频**：描述场景、动作与镜头，产出短视频片段。
- **图像生成视频**：以已有图片为第一帧，延展出连贯动作。
- **原生音视频理解**：同一个模型可以分析视频内容，适合「理解 → 再生成」的工作流。
- **风格与镜头控制**：支持指定镜头运动、节奏与画面风格。

:::note
视频生成属于较新的能力，具体参数、时长上限与可用区域会随模型更新变化。接入前请查看模型页与 API 参考中的最新说明。
:::

## 生成第一个视频

以下示例展示请求结构（参数以实际 API 参考为准）：

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-omni",
    input="清晨的薄雾中，一列复古火车穿过山谷，镜头缓慢前推",
    response_format={"type": "video", "aspect_ratio": "16:9"},
)

print(interaction.output_uri)
```

以图像为起点：

```python
interaction = client.interactions.create(
    model="gemini-omni",
    input=[
        {"type": "text", "text": "让画面中的旗帜随风飘动，镜头环绕一圈"},
        {"type": "image", "uri": "https://example.com/first-frame.png"},
    ],
    response_format={"type": "video"},
)
```

## 控制生成效果

| 目标 | 写法建议 |
| --- | --- |
| 镜头运动 | 明确写出「缓慢推近」「环绕」「固定机位」等描述 |
| 时长与节奏 | 描述动作发生的先后顺序，避免一次塞入过多事件 |
| 风格 | 指定「胶片颗粒」「定格动画」「写实」等风格词 |
| 一致性 | 以图像为第一帧，比纯文本更容易保持主体一致 |

## 典型工作流

1. 用 Nano Banana 生成关键帧图像。
2. 以关键帧为输入，生成 4–8 秒的动作片段。
3. 对不满意的片段，调整镜头描述后重新生成。
4. 多个片段拼接成完整叙事。

:::warning
不要使用他人肖像、受版权保护的角色或素材生成视频，也不要生成用于误导公众的虚假内容。生成式内容的合规责任由调用方承担。
:::

## 相关页面

:::cards
- [图像生成](/docs/image-generation) — 先生成关键帧，再生成视频。
- [音乐生成](/docs/music-generation) — 为视频添加配乐。
- [所有模型](/docs/models) — 查看视频相关模型的可用性。
:::
