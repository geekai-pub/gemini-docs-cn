---
title: Genie 4 规格
description: Genie 4（`genie-4`）模型规格速查：输入输出类型、Token 上限与能力支持。
updated: 2026-12-11
---

Genie 4（`genie-4`）是 Gemini API 模型目录中的模型。本页汇总其输入输出类型、Token 限制与能力支持，便于选型与接入核对；各项能力的详细用法请参阅对应的专题页面。

## 规格

| 项目 | 说明 |
| --- | --- |
| 模型代码 | `genie-4` |
| 输入类型 | 文本 (`world_setup`、mid-session `input` steering)、16:9 Reference 图像 (`world_setup`)、Keyboard、camera controls (`user_action`) |
| 输出类型 | Streaming 视频 (16:9、24 fps) with synchronized 48 kHz stereo 音频 |
| 上下文窗口 | — |
| 最大输出 | — |

## 能力支持

| 能力 | 支持情况 | 备注 |
| --- | --- | --- |
| [交互式世界生成](/docs/genie) | 支持 | — |
| [音频生成](/docs/genie) | 支持（内置拟音与语音） | — |
| [代码执行](/docs/code-execution) | 不支持 | — |
| [上下文缓存](/docs/caching) | 不支持 | — |
| [文件搜索](/docs/file-search) | 不支持 | — |
| [函数调用](/docs/function-calling) | 不支持 | — |
| [Google 地图接地](/docs/maps-grounding) | 不支持 | — |
| [Google 搜索接地](/docs/google-search) | 不支持 | — |
| [图像生成](/docs/image-generation) | 不支持 | — |
| [Live API](/docs/live-api) | 通过 Interactions API 使用 | — |
| [结构化输出](/docs/structured-output) | 不支持 | — |
| [URL 上下文](/docs/url-context) | 不支持 | — |
| [Batch API](/docs/batch-api) | 不支持 | — |
| [Flex 推理](/docs/flex-inference) | 不支持 | — |
| [优先推理](/docs/priority-inference) | 不支持 | — |

## 相关页面

:::cards
- [所有模型](/docs/models) — 查看全部模型与定位对比。
- [选择模型](/docs/choosing-a-model) — 按任务、延迟与成本选型。
:::
