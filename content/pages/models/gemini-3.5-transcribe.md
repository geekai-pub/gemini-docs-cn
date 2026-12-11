---
title: Gemini 3.5 Transcribe
description: Gemini 3.5 Transcribe（`gemini-3.5-transcribe`）模型规格：数据类型、音频限制、能力支持、价格与支持语言。
updated: 2026-12-11
---

:::note
[Gemini Transcribe 1](/docs/models/gemini-transcribe-1)（`gemini-transcribe-1`）和 [Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1)（`gemini-transcribe-live-1`）现已可用。请参阅 [Gemini Transcribe 1](/docs/models/gemini-transcribe-1#migrating) 和 [Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1#migrating) 迁移指南进行升级。
:::


​Gemini 3.5 Transcribe 是一款基于 Gemini 音频理解能力的语音转文本模型。它提供低延迟、准确的转录，支持基于话语的语言检测、说话人分离、词级时间戳、智能转录（包括语音编辑）以及自定义词表语音偏置。

[在 Google AI Studio 中试用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.5-transcribe)

## 文档

Gemini 3.5 Transcribe 可将音频文件中的语音转换为文本。它会自动检测 85 种以上语言，处理多语言语码转换，识别各个说话人，输出词级时间戳，并通过自定义词表偏置适配特定领域的术语。

有关非流式功能的完整介绍，请参阅[音频转录](/docs/transcribe)指南。有关通过 WebSocket 进行的实时、低延迟流式转录，请参阅使用 `gemini-3.5-transcribe-live` 的[实时转录](/docs/live-api/live-transcribe)指南。详细定价请见下方[价格部分](/docs/models/gemini-3.5-transcribe#pricing)。

## gemini-3.5-transcribe


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.5-transcribe` |
| 支持的数据类型 | **输入** 音频（最长 1 小时） **输出** 文本、词级注释 |
| 音频限制 | **一元音频限制** 每次请求最长 1 小时（启用说话人分离或词级时间戳时最长 30 分钟） |
| 能力 | [**音频转录**](/docs/transcribe) 支持 [**说话人分离**](/docs/transcribe#speaker-diarization) 支持 [**词级时间戳**](/docs/transcribe#word-timestamps) 支持 [**自定义词表**](/docs/transcribe#custom-vocabulary) 支持 [**智能转录**](/docs/transcribe#transcription-modes) 支持 [**代码执行**](/docs/code-execution) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 不支持 [**图像生成**](/docs/image-generation) 不支持 [**思考**](/docs/thinking) 不支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 不支持 [**Flex 推理**](/docs/flex-inference) 不支持 [**优先推理**](/docs/priority-inference) 不支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* `gemini-3.5-transcribe`（一元） * `gemini-3.5-transcribe-live`（Live API） |
| 最新更新 | 2026 年 8 月 |
| 价格 | [Gemini 3.5 Transcribe](/docs/models/gemini-3.5-transcribe#pricing-gemini-3.5-transcribe) [Gemini 3.5 Transcribe Live](/docs/models/gemini-3.5-transcribe#pricing-gemini-3.5-transcribe-live) |


## 价格

### Gemini 3.5 Transcribe


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $2.00 或 $0.003/分钟*（音频） |
| 输出价格（含思考 token） | 免费 | $12.00 或 $0.002/分钟*（文本） |
| Google 搜索接地 | 不支持 |  |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 预估价格基于输入每秒 25 个音频 tokens、输出每分钟 175 个文本 tokens 计算，Transcribe 折合每分钟约 $0.005 的综合费率。

### Gemini 3.5 Transcribe Live


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $3.50 或 $0.005/分钟*（音频） |
| 输出价格（含思考 token） | 免费 | $21.00 或 $0.004/分钟*（文本） |
| Google 搜索接地 | 不支持 |  |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 预估价格基于输入每秒 25 个音频 tokens、输出每分钟 175 个文本 tokens 计算，Live Transcribe 折合每分钟约 $0.009 的综合费率。

## 功能支持与限制

Gemini 3.5 Transcribe 在其两个端点上支持以下功能：

| 功能 | 实时流式（`gemini-3.5-transcribe-live`） | 音频文件处理（`gemini-3.5-transcribe`） | 备注 / 限制 |
| :--- | :--- | :--- | :--- |
| **语言自动检测** | 支持（85 种以上语言） | 支持（85 种以上语言） | 包含会话中途的语码混用。 |
| **词级时间戳** | 不支持 | 支持 | 会降低转录准确率。与自定义词表不兼容。 |
| **自定义词表偏置** | 支持（最多 1,000 个词条） | 支持（最多 1,000 个词条） | 客户通常在使用最多 100 个词条时效果最佳。与说话人分离和时间戳不兼容。 |
| **智能听写与格式化** | 支持 | 支持 | 包括去除填充词、意图感知的字母数字格式化，以及默认启用的语音编辑。 |
| **语音编辑（`source_text`）** | 支持 | 支持 | 在 `SMART` 模式下默认启用；支持可选的 `source_text`（最多 64 KiB）用于编辑已有文本。 |
| **说话人分离** | 不支持 | 支持（最多 8 位说话人） | 3 位及以上说话人的归属为实验性功能。与自定义词表不兼容。 |
| **最长音频时长** | 每个会话 10 分钟。 | 最长 1 小时 | 启用说话人分离或时间戳等功能时，文件处理限制为 30 分钟。 |

## 支持的语言

Gemini 3.5 Transcribe 支持以下语言与 BCP-47 语言代码：

| 语言 | BCP-47 代码 | 语言 | BCP-47 代码 |
| :--- | :--- | :--- | :--- |
| 南非荷兰语 | `af-ZA` | 日语 | `ja-JP` |
| 阿姆哈拉语 | `am-ET` | 爪哇语 | `jv-ID` |
| 阿拉伯语（埃及） | `ar-EG` | 佛得角克里奥尔语 | `kea-CV` |
| 亚美尼亚语 | `hy-AM` | 卡纳达语 | `kn-IN` |
| 阿萨姆语 | `as-IN` | 哈萨克语 | `kk-KZ` |
| 阿塞拜疆语 | `az-AZ` | 韩语 | `ko-KR` |
| 白俄罗斯语 | `be-BY` | 吉尔吉斯语 | `ky-KG` |
| 孟加拉语（孟加拉国） | `bn-BD` | 拉脱维亚语 | `lv-LV` |
| 孟加拉语（印度） | `bn-IN` | 林加拉语 | `ln-CD` |
| 波斯尼亚语 | `bs-BA` | 立陶宛语 | `lt-LT` |
| 保加利亚语 | `bg-BG` | 马其顿语 | `mk-MK` |
| 保加利亚语（阿罗马尼亚方言） | `rup-BG` | 马来语 | `ms-MY` |
| 缅甸语 | `my-MM` | 马拉雅拉姆语 | `ml-IN` |
| 粤语（繁体） | `yue-Hant-HK` | 马耳他语 | `mt-MT` |
| 加泰罗尼亚语 | `ca-ES` | 普通话（简体） | `cmn-Hans-CN` |
| 宿务语 | `ceb` | 马拉地语 | `mr-IN` |
| 中高棉语 | `km-KH` | 蒙古语 | `mn-MN` |
| 克罗地亚语 | `hr-HR` | 尼泊尔语 | `ne-NP` |
| 捷克语 | `cs-CZ` | 挪威语 | `nb-NO` |
| 丹麦语 | `da-DK` | 奥里亚语 | `or-IN` |
| 荷兰语 | `nl-NL` | 波兰语 | `pl-PL` |
| 英语（英国） | `en-GB` | 葡萄牙语（巴西） | `pt-BR` |
| 英语（印度） | `en-IN` | 葡萄牙语（葡萄牙） | `pt-PT` |
| 英语（美国） | `en-US` | 旁遮普语 | `pa-IN` |
| 爱沙尼亚语 | `et-EE` | 旁遮普语（古木基文） | `pa-Guru-IN` |
| 波斯语 | `fa-IR` | 罗马尼亚语 | `ro-RO` |
| 菲律宾语 | `fil-PH` | 俄语 | `ru-RU` |
| 芬兰语 | `fi-FI` | 塞尔维亚语 | `sr-RS` |
| 法语 | `fr-FR` | 信德语（阿拉伯文） | `sd-Arab-IN` |
| 加利西亚语 | `gl-ES` | 斯洛伐克语 | `sk-SK` |
| 格鲁吉亚语 | `ka-GE` | 斯洛文尼亚语 | `sl-SI` |
| 德语 | `de-DE` | 西班牙语（拉丁美洲） | `es-419` |
| 希腊语 | `el-GR` | 西班牙语（美国） | `es-US` |
| 古吉拉特语 | `gu-IN` | 斯瓦希里语（肯尼亚） | `sw-KE` |
| 豪萨语 | `ha-NG` | 瑞典语 | `sv-SE` |
| 希伯来语 | `he-IL` | 塔吉克语 | `tg-TJ` |
| 印地语 | `hi-IN` | 泰卢固语 | `te-IN` |
| 匈牙利语 | `hu-HU` | 泰语 | `th-TH` |
| 冰岛语 | `is-IS` | 土耳其语 | `tr-TR` |
| 印度英语 | `en-IN` | 乌克兰语 | `uk-UA` |
| 印度尼西亚语 | `id-ID` | 乌兹别克语 | `uz-UZ` |
| 意大利语 | `it-IT` | 越南语 | `vi-VN` |
