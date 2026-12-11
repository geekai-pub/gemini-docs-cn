---
title: 图像理解
description: 用 Gemini 直接读图：传入方式、多图对比、目标检测与分割，以及 token 与格式限制。
updated: 2026-12-11
---

Gemini 原生支持图像输入，能完成图片描述、分类、视觉问答等任务，不需要再单独训练视觉模型。较新的模型还对目标检测与分割做了专门优化，可以直接返回带坐标的框与轮廓掩码，替代一部分传统视觉流水线。

## 三种传入方式

| 方式 | 做法 | 适用 |
| --- | --- | --- |
| 文件 URI | 先用 Files API 上传，再在 `input` 中引用 `uri` | 大图、需要重复使用的图 |
| 内联数据 | 直接传 base64 字符串（字段 `data`） | 小图、一次性请求 |
| 公开链接 | 上传后把返回的 URI 当作图片地址使用 | 已在云端可访问的素材 |

:::tip
同一张图需要在多次请求里复用时优先用 Files API：上传一次、多轮引用，既省带宽也避免每次请求体积过大。
:::

## 上传后用 URI 引用

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="path/to/organ.jpg")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "为这张图写一句说明。"},
        {"type": "image", "uri": uploaded_file.uri, "mime_type": uploaded_file.mime_type},
    ]
)
print(interaction.output_text)
```

## 内联 base64

```python
import base64
from google import genai

with open("path/to/small-sample.jpg", "rb") as f:
    image_bytes = f.read()

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "这张图里有什么？"},
        {"type": "image", "data": base64.b64encode(image_bytes).decode("utf-8"),
         "mime_type": "image/jpeg"},
    ]
)
print(interaction.output_text)
```

## 一次传多张图

`input` 是数组，放几个图片对象就能让模型对比：

```python
input=[
    {"type": "text", "text": "这两张图有什么区别？"},
    {"type": "image", "uri": "https://example.com/image1.jpg", "mime_type": "image/jpeg"},
    {"type": "image", "uri": "https://example.com/image2.jpg", "mime_type": "image/jpeg"},
]
```

:::note
只有一张图时，把文字提示放在图片**之前**；视频则相反（文字放在视频之后）。顺序会影响模型对「说明对象」的判定。
:::

## 目标检测：拿到归一化坐标

模型的 `box_2d` 使用 `[ymin, xmin, ymax, xmax]`，坐标按图像尺寸归一化到 **0–1000**，使用前要按原始宽高还原。配合结构化输出可以保证格式稳定：

```python
from pydantic import BaseModel, Field
from typing import List

class BoundingBox(BaseModel):
    box_2d: List[int] = Field(description="[ymin, xmin, ymax, xmax]，归一化到 0-1000")
    label: str = Field(description="物体的描述性标签")

class BoundingBoxes(BaseModel):
    boxes: List[BoundingBox]

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "检测图中所有显著物体，box_2d 使用 [ymin, xmin, ymax, xmax] 并归一化到 0-1000。"},
        {"type": "image", "uri": "https://example.com/image.png", "mime_type": "image/png"},
    ],
    response_format={
        "type": "text", "mime_type": "application/json",
        "schema": BoundingBoxes.model_json_schema()
    }
)
```

## 分割：框 + 概率掩码

从 Gemini 2.5 起，模型还能给出轮廓掩码。每条记录包含三部分：`box_2d`（`[y0, x0, y1, x1]`，归一化到 0–1000）、`label`（对象标签）、`mask`（base64 编码的 PNG，取值 0–255 的概率图，0 为背景，255 为高置信前景）。

:::tip
Gemini 4 Hydrogen 默认 `thinking_level` 为 `high`。批量分割想压延迟，可以试 `low`；在支持 `minimal` 的模型（如 `gemini-3.5-flash-lite`）上还可以用 `minimal`。
:::

## 格式、规模与计费

支持的 MIME 类型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif`。

| 项目 | 限制 |
| --- | --- |
| 单次请求图片数 | 最多 3,600 张 |
| 小图计费 | 宽高均 ≤ 384 像素时固定 258 token |
| 大图计费 | 按 768×768 切片，每片 258 token |
| 分辨率控制 | `media_resolution` 决定每张图/每帧最多分配多少 token |

估算切片数：先算切片单元 `floor(min(width, height) / 1.5)`，再把两个维度分别除以它相乘。例如 960×540 → 单元 360 → 3 × 2 = 6 片。提高 `media_resolution` 能让模型看清小字与细节，但 token 与延迟同步上升，仅在需要时开启。

## 提升效果的几个习惯

- 确认图片方向正确（EXIF 旋转已应用），避免模型读到横置文字。
- 用清晰、不模糊的图；压缩伪影会直接影响小字识别。
- 需要模型的回答聚焦某块区域时，在提示里描述位置（如「左上角的表格」）。
- 大量图片做同类抽取时，配合[结构化输出](/docs/structured-output)固定字段，比自由文本稳定得多。

## 相关页面

- [图像生成](/docs/image-generation) — 反向任务：生成与编辑图片。
- [媒体分辨率](/docs/media-resolution) — 精细控制视觉 token。
- [文件输入方式](/docs/file-input-methods) — 上传、内联与云端文件的取舍。
- [视频理解](/docs/video-understanding) — 帧与时间轴上的视觉分析。
- [结构化输出](/docs/structured-output) — 让检测结果可直接反序列化。
