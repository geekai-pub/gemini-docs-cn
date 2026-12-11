---
title: Gemini Omni Flash
description: 用 gemini-omni-1.2-flash 生成、编辑与续写带原生音频的视频，含画幅、分辨率与时长控制。
updated: 2026-12-11
---

`gemini-omni-1.2-flash` 是 Gemini 的视频生成与编辑模型：输入文本、图像或视频，输出 3–15 秒、自带同步音轨的短片；再通过多轮对话修改画面、延续剧情，而不用重新上传上一版视频。它对物理规律与世界知识有一定理解，并可用最多 6 张参考图维持角色与物件的一致性。

:::note
`gemini-omni-1.1-flash` 已弃用，请求会自动路由到 `gemini-omni-1.2-flash` 并按 1.2 的价格计费。请更新模型字符串。
:::

## 文生视频

```python
import base64
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input="一颗弹珠在连锁反应式的轨道上高速滚动，连续平滑长镜头。",
)

with open("marble.mp4", "wb") as f:
    f.write(base64.b64decode(interaction.output_video.data))
```

描述越具体越好：场景、运镜、光线、氛围都会影响结果。

## 画面参数

通过 `response_format` 控制画幅、分辨率与时长：

| 参数 | 可选值 | 默认 |
| --- | --- | --- |
| `aspect_ratio` | `"16:9"`、`"9:16"` | `"16:9"` |
| `resolution` | `"360p"`、`"720p"`、`"1080p"`（升采样）、`"4k"`（升采样） | `"720p"` |
| `duration` | `"3s"` 到 `"15s"`（整秒） | `"10s"` |

```python
response_format={"type": "video", "aspect_ratio": "9:16", "resolution": "1080p", "duration": "15s"}
```

`response_format` 中的 `duration` 优先级高于提示词里写的长度；超过 15 秒会返回参数错误。

## 图生视频

在 `input` 中放入参考图和文字，模型会自行判断如何利用这张图。例如给一张「鱼跃出水面的手绘」，配上「把这张手绘变成真实影像，图只作为运动参考，最终视频里不要出现手绘风格」：

```python
input=[
    {"type": "image", "data": base64_image, "mime_type": "image/jpeg"},
    {"type": "text", "text": "把这张手绘变成真实影像，图只作为运动参考，不要出现手绘风格"},
]
```

## 首尾帧与主体参考

- **首尾帧插值**：同时给起始帧与结束帧，模型生成从 A 平滑过渡到 B 的视频。仅支持 3–10 秒，传两张图又设置更长的 `duration` 会报错；单图生成可以到 15 秒。
- **主体参考**：最多 6 张参考图（最多 2 个角色、每个角色 3 张），用于锁定长相、服装与随身物件，让镜头之间保持一致。

## 用 task 兜底指定模式

默认由模型从自然语言推断生成模式与素材角色。推断不理想时，可在 `video_config.task` 中显式指定：`text_to_video`、`image_to_video`、`reference_to_video`、`edit`、`extend`。

:::warning
不要在提示词里写 `<FIRST_FRAME>`、`<LAST_FRAME>`、`<IMAGE_REF_0>`、`<VIDEO_REF_0>` 这类控制标记——它们已弃用。请用自然语言说明每张图/每段视频的用途。设置 `task` 也会带来额外约束，先用自然语言尝试，不行再兜底。
:::

## 多轮编辑

带上 `previous_interaction_id`，下一轮只需描述改动，模型会保留你未提及的部分：

```python
res1 = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input="一位女士在户外拉小提琴。",
)

res2 = client.interactions.create(
    model="gemini-omni-1.2-flash",
    previous_interaction_id=res1.id,
    input="让小提琴变得透明。",
)
```

可编辑的视频长度上限是 15 秒，且不需要重新上传上一版。

## 大文件：改用 URI 交付

视频超过 4MB 时内联 base64 会触达载荷上限。在 `response_format` 中加 `delivery="uri"`，拿到 Google 托管的 URI，轮询到 `ACTIVE` 后再下载。服务端托管 URI 需要 `store=true`（写入自有 `gcs_uri` 时例外）。

## 视频续写

用「续写这段视频」这类指令，模型会以输入视频**最后 10 秒**为上下文生成 3–10 秒的延续（默认 10 秒），总长上限 30 秒。可续写的对象包括模型生成的视频（带 `previous_interaction_id`）和通过 Files API 上传的视频。

| 约束 | 说明 |
| --- | --- |
| 时长 | 每轮 3–10 秒，总长 ≤ 30 秒 |
| 方向 | 只能向尾部追加，不能前插或延长中段 |
| 取景窗口 | 只看最后 10 秒；更早出现的元素需在提示中重提或作为参考图传入 |
| 上传视频的对白 | 人物正在说话的上传视频无法续写新对白（可保持沉默） |
| 地区 | EEA、瑞士、英国不支持续写上传的视频；续写模型生成的视频不受限 |

## 提示词技巧

- **单一场景**：模型默认会切好几个镜头。要一镜到底就明说「单一不间断场景」「连续长镜头」「不要剪切」。
- **编辑要简洁**：过于详细的编辑描述会引发意外改动。「给这个人戴一顶时髦的帽子。其他保持不变。」比一段长剧本更可靠。
- **显式描述音频**：默认音轨不一定合心意。「加入舒缓背景音乐」「高能量电子节拍」都很有效。
- **时间轴**：自然语言即可——「3 秒后一名女子入画」「每 2 秒切一次」；也可以写时间码 `[0-5s] ... [5-10s] ...`。
- **画面文字**：需要出现的招牌、字幕请写出确切文案，渲染会更稳定。

## 限制速览

- 上传或编辑含未成年人、部分可识别人物的图像在部分地区不支持。
- 编辑/续写上传的视频在 EEA、瑞士、英国不可用（模型生成的视频可以）；编辑与续写只接受 15 秒以内的输入视频。
- 不支持音频输入、音频参考与声音编辑；参考视频只用于生成新视频，且音轨会被忽略。
- 不支持跨多个视频推理；不支持预置吞吐、系统指令、`temperature` / `top_p`、停止序列与负向提示（负向要求直接写进正文）。
- 不支持以 YouTube 视频作为素材。

## 技术细节

所有输出带 SynthID 水印（肉眼不可见、可程序化检测来源）；生成耗时随分辨率、时长与负载变化；输入提示与输出视频都会经过安全过滤；英语支持最完整，其他语言效果有波动。

## 相关页面

- [视频概览](/docs/video) — Omni 与 Genie 4 的分工。
- [视频理解](/docs/video-understanding) — 分析已有视频。
- [图像生成](/docs/image-generation) — 静态图像与编辑。
- [提示策略](/docs/prompting-strategies) — 通用提示设计。
- [价格](/docs/pricing) — 视频生成计费。
