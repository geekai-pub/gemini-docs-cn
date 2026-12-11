---
title: 视频概览
description: Gemini API 中的视频能力概览：Gemini Omni Flash 的视频生成与对话式编辑、Genie 4 的实时交互世界，以及 Veo 3.1 的下线说明。
updated: 2026-12-11
---

在 Gemini API 中，可使用 [Gemini Omni Flash](/docs/omni)（`gemini-omni-1.2-flash`）进行基于片段的视频生成与对话式视频编辑，或使用 [Genie 4](/docs/genie)（`genie-4`）进行实时交互式世界生成。

Gemini API 中的 Veo 3.1 预览版已停止服务。

## Gemini Omni Flash

Gemini Omni Flash（`gemini-omni-1.2-flash`）是一个快速的多模态模型，用于视频生成与对话式视频编辑。它擅长把文本提示词与参考图像转化为带原生音频的 3 至 15 秒视频，并允许你通过 Interactions API 在多轮对话中优化或延长结果。

[Gemini Omni Flash 上手指南 →](/docs/omni)

## Genie 4（交互式世界）

Genie 4（`genie-4`）通过 Interactions API，经 WebRTC 与 WebSocket 流式传输一个实时的 24 fps 交互式 16:9 世界，并带有同步的 48 kHz 立体声音频。你可以用文本、16:9 参考图像或两者同时来播种（seed）一个世界，并使用 WASD、方向键以及会话中的文本提示词实时操控移动与世界事件。

*   [Genie 4 上手指南 →](/docs/genie)
*   [Genie 4 提示词与操作指南 →](/docs/genie-prompting)

## Veo 3.1


:::warning
 Gemini API 中的 Veo 3.1 预览版（`veo-3.1-generate-preview`、`veo-3.1-fast-generate-preview` 与 `veo-3.1-lite-generate-preview`）已于 **2026 年 10 月 22 日**[停止服务](/docs/deprecations)；请迁移到 [Gemini Omni Flash](/docs/omni)（`gemini-omni-1.2-flash`）或通过 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) 提供的 GA 模型，以避免服务中断。
:::


## 视频理解

如果你需要摄取并分析已有的视频内容，而不是生成新视频，请参阅[视频理解指南](/docs/video-understanding)。
