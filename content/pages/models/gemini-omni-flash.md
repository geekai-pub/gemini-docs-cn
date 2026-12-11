---
title: Gemini Omni Flash
description: 高性能的对话式视频生成与编辑模型，支持视频延长、4K 输出与高级插帧。
updated: 2026-12-11
---

Gemini Omni Flash 是一款用于快速、对话式视频生成与编辑的高性能模型。它擅长将文本和图像转化为视频，让你通过 Interactions API 用自然语言对话来优化和编辑生成的视频，并支持视频延长、最高 4K 输出分辨率以及高级插帧。

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-omni-1.2-flash)


:::note
使用你的编码智能体迁移到 Gemini Omni 1.2 Flash：

```prompt
Migrate this project's video generation code to gemini-omni-1.2-flash using https://aistudio.google.com/docs/models/gemini-omni-flash and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-omni-flash-api/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


## 文档

访问 [Gemini Omni Flash](/docs/omni)页面，了解功能与能力的完整说明。

## gemini-omni-1.2-flash


| 属性 | 说明 |
| --- | --- |
| 模型代码 | **Gemini API** `gemini-omni-1.2-flash` |
| 支持的数据类型 | **输入** 文本、图像、视频（编辑最长 15 秒，延长时可回看 10 秒） **输出** 带原生音频的视频、文本 |
| 限制 | **输入 token 上限** 131,072 token **输出 token 上限** 65,536 token **输出视频** 3 秒-15 秒（360p/720p/1080p/4K，24 FPS；首尾帧插帧为 3 秒-10 秒，每轮视频延长最长合计 30 秒） |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`gemini-omni-1.2-flash` * 已弃用：`gemini-omni-1.1-flash`（路由到 `gemini-omni-1.2-flash`） * 已关停：`gemini-omni-flash-preview` |
| 最新更新 | 2026 年 11 月 |
| 价格 | 见下方[价格](/docs/models/gemini-omni-flash#pricing-gemini-omni-1.2-flash)。 |


### 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $1.50（文本 / 图像 / 视频） |
| 输出价格（含思考 token） | 不可用 | $9.00（文本）$12.00（视频）* |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 计费基于输出 token 的总消耗量，按 720p 视频每秒 5,792 token 的速率计算。在 Standard 定价（每 1M token $12.00）下，相当于每秒约 $0.07 的实际价格（10 秒片段约 $0.70，15 秒片段约 $1.04；360p 在每秒 1,931 token 下为每秒 $0.023；1080p 经上采样在每秒 8,688 token 下为每秒 $0.104；4K 经上采样在每秒 17,376 token 下为每秒 $0.209）。
