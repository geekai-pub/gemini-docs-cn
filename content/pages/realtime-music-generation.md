---
title: 实时音乐生成
description: Lyria RealTime 实时流式音乐生成：连接会话、实时引导、参数控制与规格限制（已弃用）。
updated: 2026-12-11
---

:::warning
Lyria RealTime（`lyria-realtime-exp`）和 [Live Music API](/api-reference/live-music)（`BidiGenerateMusic` 端点）已[弃用](/docs/deprecations#lyria-preview-models)，并将于 2026 年 12 月 15 日关停。自该日期起，`lyria-realtime-exp` 将不再在 Gemini API 或 Google AI Studio 中提供。Live Music API 会话将以 WebSocket 关闭错误失败，对 `lyria-realtime-exp` 的 REST 调用将返回 HTTP `4xx` 错误。

该 API 不会自动重路由请求，也没有可直接替换的实时流式方案。Google GenAI SDK 的 `live.music.connect` 方法也将在同一天失效。请在 2026 年 12 月 15 日之前移除或停用 Live Music API 与 `live.music.connect` 调用。

如需非实时的音乐生成，请使用 [`lyria-3.5`](/docs/models/lyria-3.5) 或 [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) 模型。请参阅[使用 Lyria 3.5 生成音乐](/docs/music-generation)。
:::


[Lyria RealTime](https://deepmind.google/technologies/lyria/realtime/) 是一个已弃用的实验性模型，用于实时流式音乐生成，将于 2026 年 12 月 15 日关停。它使用持久的双向 [WebSocket](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) 连接，让你生成并引导器乐音乐。

## 生成并控制音乐

Lyria Realtime 的工作方式与 [Multimodal Live API](/docs/live-api)类似，它使用 WebSockets 与模型保持实时通信。

以下代码演示如何生成音乐：


:::tabs

@tab Python

本示例使用 `client.aio.live.music.connect()` 初始化 Lyria Realtime 会话，然后用 `session.set_weighted_prompts()` 发送初始提示词，并使用 `session.set_music_generation_config` 设置初始配置，用 `session.play()` 启动音乐生成，并设置 `receive_audio()` 来处理它收到的音频块。

```python
  import asyncio
  from google import genai
  from google.genai import types

  client = genai.Client(http_options={'api_version': 'v1beta'})

  async def main():
      async def receive_audio(session):
        """Example background task to process incoming audio."""
        while True:
          async for message in session.receive():
            audio_data = message.server_content.audio_chunks[0].data
            # Process audio...
            await asyncio.sleep(10**-12)

      async with (
        client.aio.live.music.connect(model='models/lyria-realtime-exp') as session,
        asyncio.TaskGroup() as tg,
      ):
        # Set up task to receive server messages.
        tg.create_task(receive_audio(session))

        # Send initial prompts and config
        await session.set_weighted_prompts(
          prompts=[
            types.WeightedPrompt(text='minimal techno', weight=1.0),
          ]
        )
        await session.set_music_generation_config(
          config=types.LiveMusicGenerationConfig(bpm=90, temperature=1.0)
        )

        # Start streaming music
        await session.play()
  if __name__ == "__main__":
      asyncio.run(main())
```

目标：如需更完整的代码示例，请参阅 cookbooks 仓库中的 [Lyria RealTime - Get Started](https://colab.sandbox.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_LyriaRealTime.ipynb) 文件。

@tab JavaScript

本示例使用 `client.live.music.connect()` 初始化 Lyria Realtime 会话，然后用 `session.setWeightedPrompts()` 发送初始提示词，并使用 `session.setMusicGenerationConfig` 设置初始配置，用 `session.play()` 启动音乐生成，并设置 `onMessage` 回调来处理它收到的音频块。

```javascript
import { GoogleGenAI } from "@google/genai";
import Speaker from "speaker";

const client = new GoogleGenAI({
  apiKey: GEMINI_API_KEY,
    apiVersion: "v1beta" ,
});

async function main() {
  const speaker = new Speaker({
    channels: 2,       // stereo
    bitDepth: 16,      // 16-bit PCM
    sampleRate: 44100, // 44.1 kHz
  });

  const session = await client.live.music.connect({
    model: "models/lyria-realtime-exp",
    callbacks: {
      onmessage: (message) => {
        if (message.serverContent?.audioChunks) {
          for (const chunk of message.serverContent.audioChunks) {
            if (chunk.data) {
              const audioBuffer = Buffer.from(chunk.data, "base64");
              speaker.write(audioBuffer);
            }
          }
        }
      },
      onerror: (error) => console.error("music session error:", error),
      onclose: () => console.log("Lyria RealTime stream closed."),
    },
  });

  await session.setWeightedPrompts({
    weightedPrompts: [
      { text: "Minimal techno with deep bass, sparse percussion, and atmospheric synths", weight: 1.0 },
    ],
  });

  await session.setMusicGenerationConfig({
    musicGenerationConfig: {
      bpm: 90,
      temperature: 1.0,
    },
  });

  await session.play();
}

await main();
```

随后你可以使用 `session.play()`、`session.pause()`、`session.stop()` 和 `session.reset_context()` 来启动、暂停、停止或重置会话。

:::


## 实时引导音乐

你可以通过实时发送提示词和更新生成参数来引导音乐生成。

### 为 Lyria Realtime 提供提示词

当流处于活动状态时，你可以随时发送新的 `WeightedPrompt` 消息来改变生成的音乐。模型会基于新输入平滑过渡。

提示词需要遵循正确的格式，包含 `text`（实际的提示词）和 `weight`。`weight` 可以取除 `0` 以外的任意值。`1.0` 通常是很好的起点。


:::tabs

@tab Python

```python
  from google.genai import types

  await session.set_weighted_prompts(
    prompts=[
      {"text": "Piano", "weight": 2.0},
      types.WeightedPrompt(text="Meditation", weight=0.5),
      types.WeightedPrompt(text="Live Performance", weight=1.0),
    ]
  )
```

@tab JavaScript

```javaScript
  await session.setWeightedPrompts({
    weightedPrompts: [
      { text: 'Harmonica', weight: 0.3 },
      { text: 'Afrobeat', weight: 0.7 }
    ],
  });
```

请注意，当大幅改变提示词时，模型的过渡可能有些突兀，因此建议通过向模型发送中间权重值来实现某种交叉淡化。

:::


### 更新配置

你可以通过实时更新音乐生成参数来引导音乐生成。你不能只更新单个参数，必须设置整个配置，否则其他字段会被重置回默认值。

由于更新 bpm 或音阶对模型来说是剧烈的变化，你还需要让它使用 `reset_context()` 重置上下文，以便将新配置纳入考虑。这不会停止流，但会是一次硬切换。对于其他参数则不需要这样做。


:::tabs

@tab Python

```python
  from google.genai import types

  await session.set_music_generation_config(
    config=types.LiveMusicGenerationConfig(
      bpm=128,
      scale=types.Scale.D_MAJOR_B_MINOR,
      music_generation_mode=types.MusicGenerationMode.QUALITY
    )
  )
  await session.reset_context();
```

@tab JavaScript

```javaScript
  await session.setMusicGenerationConfig({
    musicGenerationConfig: {
      bpm: 120,
      density: 0.75,
      musicGenerationMode: MusicGenerationMode.QUALITY
    },
  });
  await session.reset_context();
```

:::


## 为 Lyria RealTime 编写提示词

Lyria RealTime 使用加权提示词动态混合音乐流派、乐器和情绪。要探索提示词引导策略、关键词标签词汇以及完整的提示词示例，请参阅 [Lyria 提示词指南](/docs/lyria-prompt-guide#realtime-prompting)。

## 最佳实践

* 客户端应用必须实现稳健的音频缓冲以确保播放流畅。这有助于应对网络抖动和生成延迟的细微波动。
* 有效的提示词编写：
  * 要具体描述。使用形容情绪、流派和配器的形容词。
  * 逐步迭代和引导。与其完全更换提示词，不如尝试添加或修改元素，让音乐更平滑地变形。
  * 试验 `WeightedPrompt` 的权重，以影响新提示词对正在进行的生成的强烈程度。


## 技术细节

本节介绍使用 Lyria Realtime 音乐生成的具体细节。

### 规格

* 输出格式：原始 16 位 PCM 音频
* 采样率：48kHz
* 声道数：2（立体声）

### 控制项

可以通过发送包含以下内容的消息来实时影响音乐生成：

* `WeightedPrompt`：一个文本字符串，描述音乐想法、流派、乐器、情绪或特征。可以提供多个提示词以融合多种影响。关于如何最好地为 Lyria Realtime 编写提示词的更多细节，请参阅[上文](/docs/realtime-music-generation#steer-music)。
* `MusicGenerationConfig`：音乐生成过程的配置，影响输出音频的特征。）。参数包括：
  * `guidance`：（float）范围：`[0.0, 6.0]`。默认值：`4.0`。控制模型遵循提示词的严格程度。更高的 guidance 会提高对提示词的依从性，但会使过渡更突兀。
  * `bpm`：（int）范围：`[60, 200]`。设置你希望生成音乐的每分钟节拍数（Beats Per Minute）。你需要停止/播放或重置上下文，模型才会采用新的 bpm。
  * `density`：（float）范围：`[0.0, 1.0]`。控制音符/声音的密度。较低的值产生更稀疏的音乐；较高的值产生"更繁忙"的音乐。
  * `brightness`：（float）范围：`[0.0, 1.0]`。调整音色。较高的值产生"更明亮"的音频，通常会强调更高频率。
  * `scale`：（Enum）设置生成所用的音阶（调性与调式）。使用 SDK 提供的 [`Scale` 枚举值](/docs/realtime-music-generation#scale-enum)。你需要停止/播放或重置上下文，模型才会采用新的音阶。
  * `mute_bass`：（bool）默认值：`False`。控制模型是否降低输出的低音。
  * `mute_drums`：（bool）默认值：`False`。控制模型是否减少输出的鼓点。
  * `only_bass_and_drums`：（bool）默认值：`False`。引导模型尽量只输出低音和鼓点。
  * `music_generation_mode`：（Enum）指示模型应关注音乐的 `QUALITY`（默认值）还是 `DIVERSITY`。也可以设为 `VOCALIZATION`，让模型像另一种乐器一样生成人声（把它们作为新的提示词添加）。

* `PlaybackControl`：控制播放各个方面（例如播放、暂停、停止或重置上下文）的命令。

对于 `bpm`、`density`、`brightness` 和 `scale`，如果没有提供值，模型会根据你的初始提示词决定最佳取值。

`MusicGenerationConfig` 中还可以自定义更多经典参数，例如 `temperature`（0.0 到 3.0，默认 1.1）、`top_k`（1 到 1000，默认 40）和 `seed`（0 到 2 147 483 647，默认随机选取）。

#### 音阶枚举值

以下是模型可以接受的全部音阶值：

| 枚举值 | 音阶 / 调性 |
| :--- | :--- |
| `C_MAJOR_A_MINOR` | C 大调 / A 小调 |
| `D_FLAT_MAJOR_B_FLAT_MINOR` | D♭ 大调 / B♭ 小调 |
| `D_MAJOR_B_MINOR` | D 大调 / B 小调 |
| `E_FLAT_MAJOR_C_MINOR` | E♭ 大调 / C 小调 |
| `E_MAJOR_D_FLAT_MINOR` | E 大调 / C♯/D♭ 小调 |
| `F_MAJOR_D_MINOR` | F 大调 / D 小调 |
| `G_FLAT_MAJOR_E_FLAT_MINOR` | G♭ 大调 / E♭ 小调 |
| `G_MAJOR_E_MINOR` | G 大调 / E 小调 |
| `A_FLAT_MAJOR_F_MINOR` | A♭ 大调 / F 小调 |
| `A_MAJOR_G_FLAT_MINOR` | A 大调 / F♯/G♭ 小调 |
| `B_FLAT_MAJOR_G_MINOR` | B♭ 大调 / G 小调 |
| `B_MAJOR_A_FLAT_MINOR` | B 大调 / G♯/A♭ 小调 |
| `SCALE_UNSPECIFIED` | 默认 / 由模型决定 |

模型能够引导所演奏的音符，但不区分关系大小调。因此每个枚举同时对应关系大调和关系小调。例如，`C_MAJOR_A_MINOR` 对应钢琴的所有白键，而 `F_MAJOR_D_MINOR` 对应除 B♭ 之外的所有白键。

### 限制

* 仅器乐：该模型只生成器乐音乐。
* 安全：提示词会经过安全过滤器检查。触发过滤器的提示词将被忽略，此时输出中的 `filtered_prompt` 字段会写明原因。
* 水印：遵循我们的[负责任 AI](https://ai.google/responsibility/principles/)原则，输出音频始终带有用于识别的水印。

## 后续步骤

* 查看 [Lyria 提示词指南](/docs/lyria-prompt-guide)，了解提示词策略和关键词词汇，
* 用 [Lyria 3.5](/docs/music-generation)生成完整歌曲和人声曲目，
* 如果不想生成音乐，可以学习如何使用 [TTS 模型](/docs/speech-generation)生成多说话人对话，
* 了解如何生成[图像](/docs/image-generation)或[视频](/docs/video)，
* 如果不生成音乐或音频，可以了解 Gemini 如何[理解音频文件](/docs/audio)，
* 使用 [Multimodal Live API](/docs/live-api)与 Gemini 进行实时对话。

浏览 [Cookbook](https://github.com/google-gemini/cookbook) 获取更多代码示例和教程。
