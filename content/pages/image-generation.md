---
title: 图像生成
description: 使用 Nano Banana 3 生成和编辑图像，支持透明通道、图层分解与多轮编辑。
updated: 2026-12-11
---

Nano Banana 3（`gemini-nano-banana-3`）是面向图像生成与编辑的模型：你可以在同一个请求里混合文本、图像与视频输入，直接得到贴合语境的结果。

## 主要能力

- **原生透明通道**：输出带 alpha 通道的 PNG，适合叠加到其他设计中。
- **图层分解**：将一张图拆分为可独立编辑的图层。
- **目标分割**：识别并提取画面中的物体。
- **高分辨率输出**：支持最高 8K 与灵活纵横比。
- **多轮编辑**：在保留角色与风格一致性的前提下反复调整。
- **结合搜索的视觉准确度**：适合需要真实世界知识的插图与信息图。

模型卡片规格：128K 上下文，64K 最大输出。

## 生成第一张图片

:::tabs
@tab Python
```python
import base64
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="一间高级餐厅里的香蕉料理特写，柔和侧光",
    response_format={
        "type": "image",
        "aspect_ratio": "16:9",
        "image_size": "2K",
    },
)

with open("banana.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```
@tab REST
```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "一间高级餐厅里的香蕉料理特写，柔和侧光",
    "response_format": { "type": "image", "aspect_ratio": "16:9", "image_size": "2K" }
  }'
```
:::

可根据需要调整：

| 参数 | 说明 |
| --- | --- |
| `aspect_ratio` | 输出纵横比，如 `16:9`、`1:1`、`9:16` |
| `image_size` | 输出尺寸档位，如 `1K`、`2K`，上限以模型页为准 |
| `input` | 文本提示，或图文交错的多模态内容 |

## 编辑已有图片

把参考图作为输入，并在提示词中描述要修改的部分：

```python
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "text", "text": "将背景换成黄昏的海边，保留人物与服装"},
        {"type": "image", "uri": "https://example.com/portrait.png"},
    ],
    response_format={"type": "image", "aspect_ratio": "3:4"},
)
```

多轮编辑时复用同一会话，可以显著提升角色与风格的一致性。

## 提示词建议

1. **先定构图**：主体、镜头、光线、风格，各用一句话描述。
2. **再定细节**：材质、颜色、氛围词放在构图之后。
3. **避免冲突**：不要同时要求「极简」与「丰富细节」等相互矛盾的风格。
4. **用于文字渲染**：需要画面内文字时，直接给出要渲染的文字内容与字体风格。

:::note
生成图像会消耗额度，并在响应中返回图像数据（base64 或文件 URI）。请遵循 Google 的生成式 AI 使用政策，不用于侵权、误导或伪造内容。
:::

## 相关页面

:::cards
- [视频生成](/docs/veo) — 用 Gemini Omni 生成视频。
- [媒体分辨率](/docs/tokens) — 图像输入如何影响 token。
- [所有模型](/docs/models) — 对比图像与其他模型能力。
:::
