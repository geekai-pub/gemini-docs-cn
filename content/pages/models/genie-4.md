---
title: Genie 4
description: 基于 Interactions API 的实时交互式世界生成模型，可实时探索并操纵视频与音频流。
updated: 2026-12-11
---

Genie 4（`genie-4`）是 [Interactions API](/docs/interactions-overview) 上的实时交互式世界生成模型。你可以通过文本提示、16:9 参考图像或两者兼用来生成世界种子，然后使用键盘移动控制（`WASD` 和方向键）以及会话中途文本事件，实时探索并操纵 24 fps 的实时视频与 48 kHz 立体声音频流。

如需离线、固定时长的片段生成、多轮视频编辑以及最高 4K 的上采样，请改用 [Gemini Omni 1.2 Flash](/docs/models/gemini-omni-flash)。

[在 Google AI Studio 中试用](https://aistudio.google.com/live?model=genie-4)

## 文档

*   [使用 Genie 4 进行交互式世界生成](/docs/genie)：使用 `@google/genai`（WebRTC 和 WebSocket）与 `google-genai`（异步 WebSocket）的端到端设置、临时会话 token、事件协议以及媒体流解码。
*   [Genie 4 提示词与控制指南](/docs/genie-prompting)：经过验证的提示词模式，涵盖因果对象规则、自定义按键绑定的动作动词、16:9 横版绘画种子、宽带拟音音频，以及 Google AI Studio Live 试玩台控制。

## genie-4


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `genie-4` |
| 支持的数据类型 | **输入** 文本（`world_setup` 与会话中途的 `input` 操纵）、16:9 参考图像（`world_setup`）、键盘与摄像头控制（`user_action`） **输出** 带同步 48 kHz 立体声音频的流式视频（16:9，24 fps） |
| 流与会话限制 | **输出视频** 1280x720（720p，16:9，24 fps），每帧 240 个视频输出 token（每秒 5,760 token） **最长会话时长** 每个会话最长 120 秒（在前 45-90 秒内视觉连贯性和对象恒常性最佳） **输出音频** 48 kHz 立体声（WebSocket 上为 16 位 PCM；WebRTC 上为 Opus），打包计入视频输出 token **参考图像** `world_setup` 中的单张 16:9 图像（在 WebRTC 上请保持压缩 JPEG 小于 48 KB，以便 base64 JSON 事件保持在 64 KB 的 SCTP 数据通道限制之内） **服务区域** 美国、西欧和日本（北美、西欧/中欧和东亚的 RTT < 150 ms；这些区域之外的延迟更高，会延迟操纵并可能降低帧率） |
| 能力 | [**交互式世界生成**](/docs/genie) 支持 [**音频生成**](/docs/genie) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 不支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 不支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 消费选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**Priority 推理**](/docs/priority-inference) 不支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。* 稳定版：`genie-4` |
| 最新更新 | 2026 年 11 月 |
| 价格 | 见下方[价格](/docs/models/genie-4#pricing)。 |
| 速率限制 | [速率限制](/docs/rate-limits#genie-4) |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | $1.50（文本 / 参考图像） |
| 输出价格 | 不可用 | $9.00（文本）$17.50（视频，含音频）* |
| 上下文缓存价格 | 不可用 | 不可用 |
| 用于改进我们的产品 | 不可用 | [否](/docs/terms) |

:::


* 计费基于输出的视频 token，每帧 `240` 个 token（`24 fps` 下每秒 `5,760` 个 token），`48 kHz` 立体声音频已打包计入视频 token 费率。在 Standard 定价（每 100 万视频输出 token `$17.50`）下，相当于每秒约 `$0.10` 的实际费率（每分钟约 `~$6.05`）。请始终调用 `complete()` 结束活动会话并停止计费。Genie 4 不支持免费层级、Batch API、Flex 推理或 Priority 推理。
