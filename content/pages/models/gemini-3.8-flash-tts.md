---
title: Gemini 3.8 Flash TTS
description: Gemini 3.8 Flash TTS（`gemini-3.8-flash-tts`）模型规格：能力概述、模型选择、迁移指南、价格与支持语言。
updated: 2026-12-11
---

Gemini 3.8 Flash TTS（`gemini-3.8-flash-tts`）是 Google 的旗舰创意文本转语音模型，专为录音棚级语音保真度、富有表现力的表演、地道的地区口音，以及稳定可靠的长篇多轮稳定性而打造。

[在 Google AI Studio 中试用](https://aistudio.google.com?model=gemini-3.8-flash-tts)


:::note
使用你的编码智能体迁移到 Gemini 3.8 Flash TTS：

```prompt
Migrate this project's speech generation code to gemini-3.8-flash-tts using https://aistudio.google.com/docs/models/gemini-3.8-flash-tts and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
```
:::


## 概述与能力

Gemini 3.8 Flash TTS 为富有表现力的音频生成树立了新的标杆：

*   **高声学保真度与表演细节：** 提供丰富的情感范围、自然的节奏，并精确遵循轮次级 `style` 指令和内联发声事件（`<laugh>`、`<sigh>`、`<short pause>`）。
*   **长篇多轮稳定性：** 在长时间对话和数分钟的旁白中保持一致的声音身份、音色、音量和声学房间氛围，不会出现声音漂移。
*   **地道的地区口音与发音：** 支持地区口音与少数民族方言。
*   **完整的音色生态支持：** 可与预置音色、扩展音色库（`GET /v1beta/voices`）、自定义的[音色设计](/docs/voice-design)人设、[音色复刻](/docs/voice-replication)（默认持久化存储音色，也可选用无状态密钥）以及[音色混音](/docs/voice-remixing)无缝配合。你还可以在 [Google AI Studio](https://aistudio.google.com/generate-speech) 中以交互方式设计、复刻和混音音色。

有关功能、提示词最佳实践与代码示例的完整介绍，请参阅[文本转语音](/docs/speech-generation)指南。


:::note
**需要 `v1beta`：** 该模型使用的语音生成功能目前仅在 `v1beta` API 中提供。最新的 Google Gen AI SDK 默认使用 `v1`，因此在创建客户端或调用 REST API 时，请将 API 版本设置为 `v1beta`。参见[配置 API 版本](/docs/api-versions#configure-api-version)。
:::


## 何时选用哪款 TTS 模型

两款 Gemini 3.8 TTS 模型共用相同的 API schema 与提示词结构。请选择适合你工作负载的模型：

| 功能 / 工作负载 | Gemini 3.8 Flash TTS（`gemini-3.8-flash-tts`） | Gemini 3.8 Flash-Lite TTS（`gemini-3.8-flash-lite-tts`） |
| :--- | :--- | :--- |
| **主要优势** | 最高的语音保真度、表演细节与方言覆盖 | 高吞吐、低延迟与成本效率 |
| **最佳用例** | 有声书、录音棚旁白、复杂的多说话人对话、大量发声爆发式表演、困难的发音、地区方言 | 大批量生产、实时语音智能体级联、朗读功能、音色复刻、日常单说话人生成 |
| **支持的语言** | 130 种语言 | 101 种语言 |
| **推荐的替代对象** | 新的旗舰创意层级 | `gemini-3.1-flash-tts-preview` |

## 迁移指南

如果你要从 `gemini-3.1-flash-tts-preview` 或更早的 Gemini TTS 模型迁移，请按 Gemini 3.8 TTS schema 更新请求：

1.  **将轮次级指令移入 `speech_metadata`：** Gemini 3.8 TTS 严格将输入文本视为逐字转录稿。像 `"Say cheerfully: Hello!"` 或 `"Speaker 1: Hello!"` 这样的内联文本指令可能会被直接朗读出来。请将持续性的表达指令（`style`）和说话人标签（`speaker`）移入结构化元数据：
    *   **Interactions API：** 为每个文本内容块附加包含 `"type": "speech_metadata"`、`"speaker"` 和 `"style"` 的注解。
    *   **GenerateContent API：** 为每个 `part` 附加 `"speech_metadata": {"speaker": "...", "style": "..."}`。

2.  **仅对时间点发声事件使用尖括号内联标签：** 将瞬间的非语音发声和停顿以尖括号形式保留在转录稿中（例如 `<laugh>`、`<sigh>`、`<cough>`、`<breath>` 或 `<short pause>`）。将耳语等表达风格放入 `speech_metadata.style`。
3.  **在多说话人请求中为每个轮次指定 `speaker`：** 多说话人请求中的每个轮次都必须显式在 `speech_metadata` 中包含 `speaker`，且与已配置的某个说话人匹配。
4.  **使用音色设计预先设计人设：** 用在[音色设计](/docs/voice-design)中创建的自定义音色替代冗长的旧版音频配置文件 / 导演笔记块，然后以最小或空的 `style` 字符串，将该 `voice_...` ID 贯穿用于你的 TTS 请求。
5.  **注意一元请求默认输出 WAV（`audio/wav`）：** 与 `gemini-3.1-flash-tts-preview` 及更早的 TTS 模型（默认返回无文件头的原始 PCM `audio/l16`）不同，Gemini 3.8 TTS 对一元请求默认返回带标准 RIFF 头部的 WAV 音频（`audio/wav` / `AUDIO_WAV`）。
    *   如果你的代码此前将原始 PCM 字节包装进 WAV 头部（例如使用 Python 的 `wave` 模块或 `ffmpeg`），请移除手动添加头部的包装，直接将返回的字节写入 `.wav` 文件。
    *   如果你的流水线需要无文件头的原始 PCM、mu-law 或 A-law 音频，请显式将 `response_format.mime_type` 设置为 `"audio/l16"`、`"audio/mulaw"` 或 `"audio/alaw"`（例如在 Interactions API 中为 `{"response_format": {"type": "audio", "mime_type": "audio/l16"}}`，或在 `generateContent` 中使用 `AUDIO_L16`、`AUDIO_MULAW` 或 `AUDIO_ALAW`）。参见[音频输出格式](/docs/speech-generation#audio-output-formats)。


## gemini-3.8-flash-tts


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.8-flash-tts` |
| 支持的数据类型 | **输入** 文本 **输出** 音频 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 8,192 **输出 token 上限** 16,384（Gemini API 服务限制） |
| 能力 | [**音频生成**](/docs/speech-generation) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**Google 地图接地**](/docs/maps-grounding) 不支持 [**Google 搜索接地**](/docs/google-search) 不支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 不支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**优先推理**](/docs/priority-inference) 支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* `gemini-3.8-flash-tts` |
| 最新更新 | 2026 年 9 月 |
| 价格 | 见下方[价格](/docs/models/gemini-3.8-flash-tts#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 截至 2026 年 12 月 31 日 $0.50（文本）。自 2027 年 1 月 1 日起 $1.00（文本）。 |
| 输出价格 | 免费 | 截至 2026 年 12 月 31 日 $9.00（音频）。自 2027 年 1 月 1 日起 $18.00（音频）。截至 2026 年 12 月 31 日相当于每 10 秒音频 $0.00225。自 2027 年 1 月 1 日起相当于每 10 秒音频 $0.0045。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | 截至 2026 年 12 月 31 日 $0.25（文本）。自 2027 年 1 月 1 日起 $0.50（文本）。 |
| 输出价格 | 不可用 | 截至 2026 年 12 月 31 日 $4.50（音频）。自 2027 年 1 月 1 日起 $9.00（音频）。截至 2026 年 12 月 31 日相当于每 10 秒音频 $0.001125。自 2027 年 1 月 1 日起相当于每 10 秒音频 $0.00225。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | 截至 2026 年 12 月 31 日 $0.25（文本）。自 2027 年 1 月 1 日起 $0.50（文本）。 |
| 输出价格 | 不可用 | 截至 2026 年 12 月 31 日 $4.50（音频）。自 2027 年 1 月 1 日起 $9.00（音频）。截至 2026 年 12 月 31 日相当于每 10 秒音频 $0.001125。自 2027 年 1 月 1 日起相当于每 10 秒音频 $0.00225。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 截至 2026 年 12 月 31 日 $0.90（文本）。自 2027 年 1 月 1 日起 $1.80（文本）。 |
| 输出价格 | 免费 | 截至 2026 年 12 月 31 日 $16.20（音频）。自 2027 年 1 月 1 日起 $32.40（音频）。截至 2026 年 12 月 31 日相当于每 10 秒音频 $0.00405。自 2027 年 1 月 1 日起相当于每 10 秒音频 $0.0081。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 音频 tokens 按每秒音频 25 tokens 计。

## 支持的语言

`gemini-3.8-flash-tts` 会自动检测输入语言，并支持 **130 多种语言**：

| 语言 | 语言 | 语言 |
| :--- | :--- | :--- |
| 亚齐语（阿拉伯文） | 希腊语 | 尼泊尔语（独立语言） |
| 南非荷兰语 | 瓜拉尼语 | 尼日利亚富拉语 |
| 阿坎语 | 古吉拉特语 | 北阿塞拜疆语 |
| 阿姆哈拉语 | 海地克里奥尔语 | 北索托语 |
| 亚美尼亚语 | 喀尔喀蒙古语 | 北乌兹别克语 |
| 阿萨姆语 | 豪萨语 | 挪威语（博克马尔） |
| 阿瓦德语 | 希伯来语 | 挪威语（新诺斯克） |
| 巴厘语 | 印地语 | 尼扬贾语 |
| 孟加拉语 | 匈牙利语 | 奥克语 |
| 班贾尔语（阿拉伯文） | 冰岛语 | 奥里亚语（独立语言） |
| 班贾尔语（拉丁文） | 伊博语 | 邦阿西楠语 |
| 巴什基尔语 | 伊洛卡诺语 | 波斯语（阿富汗） |
| 巴斯克语 | 印度尼西亚语 | 波兰语 |
| 白俄罗斯语 | 伊朗波斯语 | 葡萄牙语 |
| 本巴语 | 意大利语 | 旁遮普语 |
| 博杰普尔语 | 日语 | 罗马尼亚语 |
| 波斯尼亚语 | 爪哇语 | 俄语 |
| 布吉语 | 卡拜尔语 | 桑塔利语 |
| 保加利亚语 | 坎巴语 | 塞尔维亚语 |
| 缅甸语 | 卡纳达语 | 信德语 |
| 粤语 | 克什米尔语（阿拉伯文） | 僧伽罗语 |
| 加泰罗尼亚语 | 克什米尔语（天城文） | 斯洛伐克语 |
| 宿务语 | 哈萨克语 | 斯洛文尼亚语 |
| 中库尔德语 | 高棉语 | 索马里语 |
| 恰蒂斯加尔语 | 基库尤语 | 南阿塞拜疆语 |
| 中文（简体） | 卢旺达语 | 南普什图语 |
| 中文（繁体） | 刚果语 | 南索托语 |
| 克里米亚鞑靼语 | 韩语 | 西班牙语 |
| 克罗地亚语 | 吉尔吉斯语 | 标准阿拉伯语（阿拉伯文） |
| 捷克语 | 老挝语 | 标准阿拉伯语（拉丁文） |
| 丹麦语 | 拉特加莱语 | 标准拉脱维亚语 |
| 荷兰语 | 林加拉语 | 标准马来语 |
| 迪尤拉语 | 立陶宛语 | 斯瓦希里语（独立语言） |
| 宗喀语 | 卢森堡语 | 斯瓦蒂语 |
| 埃及阿拉伯语 | 马其顿语 | 瑞典语 |
| 英语 | 摩揭陀语 | 塔吉克语 |
| 爱沙尼亚语 | 迈蒂利语 | 泰米尔语 |
| 菲律宾语 | 马拉雅拉姆语 | 泰卢固语 |
| 芬兰语 | 马耳他语 | 泰语 |
| 法语 | 曼尼普尔语 | 提格利尼亚语 |
| 加利西亚语 | 马拉地语 | 托斯克阿尔巴尼亚语 |
| 卢干达语 | 米南加保语（阿拉伯文） | 土耳其语 |
| 格鲁吉亚语 | 米南加保语（拉丁文） | 维吾尔语 |
| 德语 | 米佐语 | 越南语 |
