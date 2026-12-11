---
title: 视频理解
description: 让 Gemini 读懂视频：输入方式、静态与智能体式处理、时间裁剪、抽帧率与内容层选择。
updated: 2026-12-11
---

视频理解解决的是「看懂已有素材」：描述发生了什么、按时间点检索细节、把画面转成结构化数据。Gemini 4 系列既能一次抽帧后整体理解，也能让模型自己在时间轴上导航、只加载需要的片段。如果目标是生成视频，请看[视频概览](/docs/video)与 [Gemini Omni Flash](/docs/omni)。

## 四种输入方式

| 方式 | 大小上限 | 推荐场景 |
| --- | --- | --- |
| Files API | 20GB（付费）/ 2GB（免费） | 100MB 以上、10 分钟以上、需要复用的文件 |
| Cloud Storage 注册 | 单文件 2GB，无总量限制 | 长期存放、需要反复引用的大文件 |
| 内联数据 | 100MB 以下 | 小于 1 分钟的短片段、一次性请求 |
| YouTube URL | 不适用 | 公开视频 |

:::tip
绝大多数情况直接用 Files API：上传一次后会得到可复用的 URI，后续调用不必重复传输。
:::

## 上传并提问

```python
import time
from google import genai

client = genai.Client()
video_file = client.files.upload(file="path/to/sample.mp4")
while video_file.state.name == "PROCESSING":
    time.sleep(2)
    video_file = client.files.get(name=video_file.name)

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "video", "uri": video_file.uri, "mime_type": video_file.mime_type},
        {"type": "text", "text": "这段视频里演示了哪些操作？按顺序列出。"},
    ],
)
print(interaction.output_text)
```

## 静态处理 vs 智能体式处理

| 模式 | 工作机制 | 支持模型 |
| --- | --- | --- |
| 静态（默认） | 以固定 1 FPS 抽帧后一次性放入上下文 | 所有 Gemini 模型 |
| 智能体式 | 模型在时间轴上探索，按提示按需加载转写与画面，动态调整帧率与分辨率 | Gemini 4 Carbon / Argon / Neon / Hydrogen、3.8 Flash、3.6 Flash、3.5 Flash Lite |

智能体模式在长视频上最多可节省约 88% 的 token，质量约有 7% 的提升；代价是首 token 时间变长，因为模型需要先「浏览」。

**怎么选：**

- **5 分钟以内的短片、需要全片概览、延迟敏感** → 静态模式。避免额外的思考 token（`total_thought_tokens`）与工具往返（`total_tool_use_tokens`）。
- **5–10 分钟以上的长片、精准定位某个时刻或话题** → 智能体模式。它会先看转写，再按需加载对应画面。

## 开启智能体模式

在视频 part 上设置 `"processing": "agentic"`。长视频建议同时开后台执行，避免连接中断丢失进度：

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "video", "uri": video_file.uri,
         "mime_type": video_file.mime_type, "processing": "agentic"},
        {"type": "text", "text": "讲师在第几分钟演示了架构图？说明前后场景。"},
    ],
    background=True,
)
```

:::note
智能体模式会在 `steps` 中插入两种新步骤：`processing_call`（请求某段画面或转写，带 `id`）与 `processing_result`（返回结果，用 `call_id` 关联）。它们与 `thought` 步骤交错出现，最后才是 `model_output`。可以拿来画进度条，但不需要回复。
:::

## 时间裁剪与抽帧率（仅静态模式）

在 `processing` 中指定 `type: "static"` 后，可以精确控制喂给模型的内容：

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "video",
            "uri": video_file.uri,
            "mime_type": video_file.mime_type,
            "processing": {
                "type": "static",
                "start_offset": "1200s",
                "end_offset": "1500s",
                "fps": 0.5,  # 每 2 秒抽 1 帧
            },
        },
        {"type": "text", "text": "总结这一段的内容。"},
    ],
)
```

- `start_offset` / `end_offset` 是带 `s` 后缀的秒数（如 `"10.5s"`）。`end_offset` 超出片长会自动夹到末尾；`start_offset` 超出片长返回 `400 INVALID_ARGUMENT`。
- `fps` 取值范围 `(0, 24]`。只对裁剪区间计费。

## 内容层：只要转写、只要画面

静态模式默认包含 `["frames", "audio"]`。用 `content_layers` 可以任选组合：

| 层 | 内容 | 计费方式 |
| --- | --- | --- |
| `frames` | 抽帧画面 | 按 `resolution` 与 `fps` 计 |
| `audio` | 原始音轨 | 按音频 token 计 |
| `transcript` | 带时间戳的文字转写 | 按文本 token 计 |

长视频的省钱套路是两步走：第一步只传 `content_layers: ["transcript"]`，用最低成本找出时间点；第二步对那一小段只传 `["frames"]` 细看。

```python
processing={"type": "static", "content_layers": ["transcript"]}
# 拿到时间戳后，再对目标区间请求 frames
processing={"type": "static", "content_layers": ["frames"], "start_offset": "620s", "end_offset": "700s"}
```

## 格式与规模

支持 `video/mp4`、`video/mpeg`、`video/mov`、`video/avi`、`video/x-flv`、`video/mpg`、`video/webm`、`video/wmv`、`video/3gpp`。

- 1M 上下文模型在低媒体分辨率下可处理约 3 小时视频，高分辨率下约 1 小时。
- 静态模式下每秒约 100 token（低分辨率：66 token/帧 + 32 token/秒音频），高分辨率约 300 token/秒。
- 智能体模式的用量取决于内容与导航策略，探索产生的推理计入 `total_thought_tokens`，按需加载的帧/音频/转写计入 `total_tool_use_tokens`。

## 提问技巧

- 引用具体时刻用 `MM:SS`，例如「01:15 处发生了什么？」
- 文字提示放在视频 part **之后**（与单图相反）。
- 长视频或复杂推理改用流式或[后台执行](/docs/background-execution)。同步请求在后端重试时可能撞上连接或鉴权有效期，表现为莫名的 `401` 或超时。

## 相关页面

- [视频概览](/docs/video) — 生成与实时世界。
- [媒体分辨率](/docs/media-resolution) 与 [Token 计数](/docs/tokens)。
- [图像理解](/docs/image-understanding) — 单帧视觉能力。
- [后台执行](/docs/background-execution) — 长任务异步化。
- [文件输入方式](/docs/file-input-methods) — 上传与云端引用。
