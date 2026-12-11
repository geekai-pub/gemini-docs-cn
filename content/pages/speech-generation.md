---
title: 文本转语音
description: 用 Gemini 3.8 TTS 把文本合成为单人或多说话人语音，并通过元数据与内联标签控制表演细节。
updated: 2026-12-11
---

Gemini API 的文本转语音（TTS）由 `gemini-3.8-flash-tts` 和 `gemini-3.8-flash-lite-tts` 提供，适合播客、有声书、旁白这类「必须逐字念出给定文本」的场景。若你要做低延迟的双向语音对话，应改用 [Live API](/docs/live-api)：它面向自由的多模态会话，而 TTS 面向精确朗读与细颗粒度的风格控制。

## 三个控制层次

Gemini 3.8 TTS 把「说什么」和「怎么说」拆开管理，这是它相对早期预览模型最重要的变化：

| 层次 | 载体 | 适用内容 |
| --- | --- | --- |
| 逐字稿 | `input[].content[].text` | 只放要念出的文字，模型会严格照读 |
| 整段表演 | `speech_metadata.style` | 情绪、语速、音高、音量等贯穿整轮的风格 |
| 瞬时事件 | `text` 内的尖括号标签 | `<short pause>`、`<sigh>`、`<laugh>` 等瞬时发声或停顿 |

:::important
舞台提示（例如「用温柔的语气」「像是在耳边低语」）不要写进 `text`，否则会被念出来。整段的风格提示放 `style`，瞬时音效放尖括号标签。
:::

## 单说话人合成

单说话人请求通过 `generation_config.speech_config` 数组指定音色，音色可以是内置名称、Voice Library 中的 ID，也可以是自定义的 `voice_...` ID：

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Have a wonderful day!",
            "annotations": [{
                "type": "speech_metadata",
                "style": "cheerful and friendly",
            }],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={"speech_config": [{"voice": "Kore"}]},
)

with open("out.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

Python 与 JavaScript SDK 提供 `interaction.output_audio` 便捷属性，返回最后一个音频块。

## 多说话人对话

多说话人时 `speech_config` 从数组变成带 `speakers` 的对象，形如 `{"speakers": [{"speaker": "Joe", "voice": "Puck"}, {"speaker": "Jane", "voice": "Kore"}]}`，每一轮对话作为独立的文本项，并用 `speech_metadata.speaker` 指明说话人。单次请求最多支持 2 个说话人，且只能使用内置音色；若要混用自定义音色，需逐轮分别合成，再拼接 PCM 数据。

## 输出格式与流式返回

| `mime_type` | 格式 | 说明 |
| --- | --- | --- |
| `"audio/wav"` | WAV | 非流式请求的默认值，带 RIFF 头的 24 kHz、单声道、16-bit PCM |
| `"audio/l16"` | Linear PCM | 流式请求的默认值，无头裸 PCM，便于直接拼接播放 |
| `"audio/mulaw"` | μ-law | G.711 μ-law，常用于北美与日本电话系统（8 kHz） |
| `"audio/alaw"` | A-law | G.711 A-law，常用于欧洲与国际电话系统（8 kHz） |

可通过 `response_format.sample_rate` 指定采样率（如 `24000`、`16000`、`8000`，默认 `24000`）。设置 `stream: true` 后，音频以 `step.delta` 事件陆续到达；在 Python 中遍历 `event.delta.type == "audio"` 的增量并解码即可边收边播。

## 音色的五种来源

1. **内置录音棚音色**：30 个精选音色，如 `Zephyr`（Bright）、`Puck`（Upbeat）、`Kore`（Firm）、`Charon`（Informative）、`Aoede`（Breezy）、`Sulafat`（Warm）。
2. **扩展语音库**：通过 `client.voices.list()`（`GET /v1beta/voices`）检索数百个跨语言、跨口音的音色，支持按 `language_code`、`gender`、`pitch`、`persona`、`contexts`、`type` 与关键字过滤。
3. **[语音设计](/docs/voice-design)**：用一句自然语言描述生成新人格，得到持久 `voice_...` ID。
4. **[语音复刻](/docs/voice-replication)**：基于真人参考音频与同意音频复刻声音。
5. **[语音混音](/docs/voice-remixing)**：在既有 `base_voice` 之上做相对修改。

自定义音色的配额与生命周期如下：

| 类型 | 存储模式 | 配额 | 保留期 |
| --- | --- | --- | --- |
| 持久音色（`voice_...`） | `store=True` | 每项目 200 个（设计与复刻共享） | 最后一次使用后 1 年 |
| 无状态音色键（`voicekey_...`） | `store=False` | 由客户端自行管理 | 创建后 7 天 |

## 语言与模型选择

模型会自动检测输入语言。`gemini-3.8-flash-tts` 支持 130 种以上语言，`gemini-3.8-flash-lite-tts` 支持 100 种以上。两个模型的 API 结构完全一致，只换 `model` 即可切换：

- 追求最强音质、细腻表演、复杂多人对话、难发音词与长篇小说朗读时，选 `gemini-3.8-flash-tts`。
- 追求吞吐、成本与稳定的日常朗读、语音助手级联时，选 `gemini-3.8-flash-lite-tts`。

## 提示词实践

- **节奏与停顿**：用逗号、破折号 `--`、省略号 `...` 制造自然停顿，或在脚本精确位置插入 `<short pause>` / `<long pause>`。
- **重音**：把关键词大写，例如 `This is a VERY important point!`。
- **发声标签**：只用人类发声类标签（`<breath>`、`<cough>`、`<gasp>`、`<chuckle>`），不要写掌声、撞击等非人声音效；非英文脚本也继续使用英文标签效果最好。
- **插话与重叠**：多人对话中可用竖线包裹听者反应，如 `"So the launch is Thursday |oh hmm| Are we ready?"`，营造自然的附和与交叠。
- **保持一致**：不要在 `style` 里写「不要改变音色」这类元指令，多余文本反而加剧漂移；把年龄、性别、口音等不可变特征固化为设计音色。推荐流程是：先建角色 → 写带口语赘词的自然稿子 → 用空 `style` 先合成 → 只对需要的回合加简短 `style`。

:::note
TTS 模型只接受文本输入、只输出音频；流式返回默认无容器头，需要自行处理播放缓冲；自定义音色总量与 TTL 受上表约束，长期不用的音色会被自动删除。
:::

:::cards
- [语音设计](/docs/voice-design) — 用文字描述创造全新音色。
- [语音复刻](/docs/voice-replication) — 复刻真人声音并管理授权。
- [Live API 概览](/docs/live-api) — 实时双向语音会话。
- [全部模型](/docs/models) — 查看音频模型清单与规格。
:::
