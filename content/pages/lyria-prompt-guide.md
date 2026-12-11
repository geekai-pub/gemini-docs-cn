---
title: Lyria 提示词指南
description: 学习为 Lyria 编写音乐生成提示词：风格、乐器、曲式、歌词、人声与音乐参数，以及 RealTime 的加权提示词用法。
updated: 2026-12-11
---

Gemini API 提供两种使用 Lyria 生成音乐的方式：

* **Lyria 3.5 与 Lyria 3 Clip**：非流式生成，可产出 30 秒的片段，或带歌词与人声的完整歌曲。参见[使用 Lyria 3.5 生成音乐](/docs/music-generation)。
* **Lyria RealTime**（[已弃用](/docs/deprecations#lyria-preview-models)）：通过 WebSockets 实现实时、交互式的音乐流式输出与实时调控。Lyria RealTime 将于 2026 年 12 月 15 日关停，且不会自动重路由。参见[使用 Lyria RealTime 进行实时音乐生成](/docs/realtime-music-generation)。

两个模型都能响应描述性文本提示词、音乐术语和结构指令。本指南介绍如何为批处理生成和实时调控制作有效的提示词。

## 提示词基础

你的提示词可以是一个简短的短语：

```none
A folk song about cute cats avoiding puddles, female vocals, acoustic guitar, sound of rain
```

也可以是结构化、详尽的描述：

```none
A 1980s-style synth-pop track with a driving beat, shimmering synthesizers, and a catchy, anthemic chorus. The song should have a retro-futuristic feel with modern production polish. Upbeat tempo around 120 BPM, clear verse-chorus structure, and a memorable instrumental hook. The lyrics describe getting ready for a party.
```

简短的提示词和详尽的提示词都能产生出色的结果。使用以下策略，引导模型得到你想要的准确音色。

## 流派与风格

让提示词以主要流派开头。你可以组合不同流派，创造出独特的混搭风格：

* 金属与嘻哈的融合
* 死亡金属结合歌剧式人声
* 加入暗黑电子 drone 元素的古典室内乐
* 现代电子舞曲（EDM）混合 Europop

你还可以指定音乐年代或地区变体：

* 20 世纪 90 年代初的 boom-bap 嘻哈
* 20 世纪 60 年代法国 yé-yé 流行乐
* 20 世纪 80 年代后朋克与新浪潮
* 21 世纪初的主流 R&B
* 柏林极简 techno 或湾区 hyphy

### 流派关键词

在为 Lyria 3.5 和 Lyria RealTime 编写提示词时，可使用以下公认的流派术语：

* **电子与舞曲**：`Acid House, Breakbeat, Chillout, Chiptune, Deep House, Drum & Bass, Dubstep, EDM, Electro Swing, Glitch Hop, Hyperpop, Minimal Techno, Moombahton, Psytrance, Synthpop, Techno, Trance, Trip Hop, Vaporwave`
* **嘻哈与 R&B**：`808 Hip Hop, Boom-Bap, Contemporary R&B, G-funk, Grime, Lo-Fi Hip Hop, Neo-Soul, New Jack Swing, Trap Beat`
* **摇滚与另类**：`Alternative Country, Blues Rock, Classic Rock, Funk Metal, Garage Rock, Indie Folk, Indie Pop, Post-Punk, 60s Psychedelic Rock, Shoegaze, Surf Rock`
* **爵士、灵魂与放克**：`Acid Jazz, Afrobeat, Bossa Nova, Disco Funk, Funk, Jazz Fusion, Latin Jazz`
* **民谣与传统**：`Bengal Baul, Bhangra, Bluegrass, Celtic Folk, Cumbia, Indian Classical, Irish Folk, Merengue, Polka, Reggae, Reggaeton, Renaissance Music, Salsa`
* **古典与原声**：`Baroque, Orchestral Score, Piano Ballad`

## 乐器与质感

Lyria 会为所请求的流派自动选择合适的配器。如果你想要特定乐器或不寻常的组合，请明确写出：

```none
A dance track with a driving beat, shimmering synthesizers, and a catchy, anthemic chorus. A saxophone solo enters during the bridge.
```

描述乐器的音色以及它们如何相互作用，以设定情绪与质感：

* 一条失真的 303 贝斯线穿透清脆紧凑的踩镲
* 温暖、模拟感的合成器铺底在干脆而亲密的原声吉他下方铺展
* 由多层法兹吉他构筑的音墙，配上遥远、浸满混响的人声

### 乐器关键词

* **键盘与合成器**：`Buchla Synths, Clavichord, Dirty Synths, Harpsichord, Mellotron, Moog Oscillations, Ragtime Piano, Rhodes Piano, Smooth Pianos, Spacey Synths, Synth Pads`
* **贝斯与鼓**：`303 Acid Bass, 808 Hip Hop Beat, Boomy Bass, Conga Drums, Drumline, Funk Drums, Precision Bass, Tabla, TR-909 Drum Machine`
* **吉他与弦乐**：`Banjo, Balalaika, Bouzouki, Cello, Charango, Dulcimer, Fiddle, Flamenco Guitar, Guitar, Harp, Koto, Lyre, Mandolin, Pipa, Shamisen, Shredding Guitar, Sitar, Slide Guitar, Viola Ensemble, Warm Acoustic Guitar`
* **管乐与铜管**：`Alto Saxophone, Bagpipes, Bass Clarinet, Didgeridoo, Harmonica, Ocarina, Trumpet, Tuba, Woodwinds`
* **打击乐**：`Bongos, Djembe, Glockenspiel, Hang Drum, Kalimba, Maracas, Marimba, Mbira, Steel Drum, Vibraphone`

## 曲式与时间控制

对于 Lyria 3.5，可以使用标签或箭头定义歌曲的推进：

* `[Intro] -> [Verse 1] -> [Chorus] -> [Verse 2] -> [Chorus] -> [Bridge] -> [Outro]`
* 以安静的钢琴前奏开始，进入充满能量的主歌，停顿片刻的静默，然后爆发进入副歌。

你可以控制能量变化与过渡：

* 在前副歌中积蓄张力，然后在爆发性的副歌前骤降至静默
* 整首歌逐渐增强，每个段落增加一件乐器
* 桥段之后突然停止，接上一段无伴奏副歌

你还可以指定具体的时间标记：

* 在第 12 秒逐渐推进到一次 drop
* 人声采样每 4 小节重复一次
* 副歌在第 22 秒进入

## 歌词与人声

Lyria 3.5 默认生成带歌词的人声轨道。你可以提供自己的歌词、让模型生成歌词，或要求生成纯器乐轨道。

### 使用你自己的歌词

把歌词直接写在提示词中，放在 `Lyrics:` 标题下方。给每个段落打上标签，以引导人声的表现：

```none
Lyrics:

[Intro]
Ooooh, yeah

[Verse 1]
Early morning rain on the window pane
City lights wash away the pain
Walking down this empty street again

[Chorus]
We keep moving on (moving on)
Until the morning light
Everything will be alright
```

用圆括号表示伴唱、回声或即兴插句，例如 `(moving on)`。

### 指导生成的歌词

让 Lyria 3.5 写歌词时，请描述叙事、情绪或关键短语：

```none
The lyrics describe driving down the Pacific Coast Highway at sunset. The mood is nostalgic and reflective. Include an uplifting, anthemic chorus about second chances and starting over.
```

对于电子和舞曲流派，可要求简短且重复的人声 hook：

```none
An upbeat dance-pop track with a repetitive, high-energy vocal hook: "Feel the rhythm all night long."
```

### 人声表现与歌手档案

指定性别、音域和音色，以获得精准的人声表现：

* **女高音**：清亮、水晶般的音色，演唱灵巧、高亢。明亮的音质，能够呈现轻盈、气声的质感。
* **女低音**：低沉音区醇厚、温暖而略带沙哑。烟熏感的音色，胸腔共鸣饱满而富有灵魂。
* **男高音**：明亮、有穿透力且充满活力。年轻的音色，具备强大的高音爆发力，能穿透密集的混音。
* **男中音**：低沉、丝绒般顺滑的胸腔声，温暖舒缓、低吟浅唱。
* **沧桑摇滚嗓**：沙哑、颗粒感强的音色，让人想起 20 世纪 90 年代的另类摇滚。原始的情感张力，高音处带有紧绷感。

### 非歌词人声效果

你还可以提示口语对白、人声切片和采样效果：

* 一个复古电台广播的声音在节拍进入前介绍歌曲
* 一个说话声在 drop 之前低语，随后是充满能量的合成器
* 经过切片和变调的人声采样循环，作为器乐节奏元素

## 音乐参数

用标准音乐属性来细化你的提示词：

* **速度（BPM）**：直接设定速度（例如 `120 BPM`、`slow tempo around 72 BPM`、`fast 160 BPM`）。
* **调性与音阶**：指定根音调与调性（例如 `in G major`、`in D minor`、`in C pentatonic`）。
* **情绪与氛围**：使用描述性的情感形容词：
  `Ambient, Bright, Chill, Dark, Dreamy, Emotional, Ethereal, Euphoric, Funky, Groovy, Melancholic, Nostalgic, Ominous, Psychedelic, Relaxed, Soulful, Triumphant, Upbeat, Whimsical`

## 为 Lyria RealTime 编写提示词


:::warning
Lyria RealTime（`lyria-realtime-exp`）以及
[Live Music API](/api-reference/live-music)（`BidiGenerateMusic` 端点）已被
[弃用](/docs/deprecations#lyria-preview-models)，并将于
2026 年 12 月 15 日关停。从该日期起，发往 `lyria-realtime-exp` 的 API 请求
将失败，且不会自动重路由。

请在 2026 年 12 月 15 日之前移除或停用 Live Music API 以及 Google GenAI SDK 的 `live.music.connect` 调用。对于非实时音乐生成，请使用
[`lyria-3.5`](/docs/models/lyria-3.5) 或
[`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) 模型。参见
[使用 Lyria 3.5 生成音乐](/docs/music-generation)。
:::


**Lyria RealTime** 使用**加权提示词**，而不是单一的整体提示词字符串。这让你可以动态混合多种音乐影响，并通过 WebSocket 连接持续调控音乐。

### 加权提示词结构

每个加权提示词由一段描述性文本短语和一个浮点权重组成：

```python
prompts = [
    types.WeightedPrompt(text="minimal techno", weight=1.0),
    types.WeightedPrompt(text="deep sub bass", weight=0.6),
    types.WeightedPrompt(text="shimmering hi-hats", weight=0.4),
]
```

### 实时调控策略

* **混合流派**：通过分配均衡的权重来混合不同风格：
  * `ambient synth pads (weight: 0.8)` + `lo-fi hip-hop drums (weight: 0.6)`
  * `flamenco guitar (weight: 0.7)` + `deep house groove (weight: 0.5)`

* **动态过渡**：要让音乐平滑过渡，可随时间调整提示词权重：
  1. 从 `chill jazz piano (weight: 1.0)` 开始。
  2. 逐渐加入 `electronic breakbeat (weight: 0.3)`。
  3. 把 `electronic breakbeat` 提高到 `0.8`，同时把 `chill jazz piano` 降到 `0.3`。

* **分层元素**：把乐器标签和情绪标签分开，以便独立调节：
  * 提示词 1：`bossa nova guitar (weight: 0.9)`
  * 提示词 2：`warm acoustic bass (weight: 0.7)`
  * 提示词 3：`subtle vinyl crackle (weight: 0.3)`


## 示例提示词

### Lyria 3.5 示例

* **Lo-Fi 学习节拍**：
  ```none
  A 30-second lofi hip hop beat with dusty vinyl crackle, mellow Rhodes piano chords, a relaxed boom-bap drum groove at 82 BPM, and a warm upright bassline. Instrumental only.
  ```

* **流行圣歌**：
  ```none
  An upbeat, feel-good indie-pop song in G major at 122 BPM. Bright acoustic guitar strumming, driving kick drum, handclaps, and warm female vocal harmonies. The lyrics describe an unforgettable summer road trip with friends.
  ```

* **电影感赛博朋克**：
  ```none
  Dark, cinematic cyberpunk synthwave at 110 BPM in D minor. Heavy distorted bass, ominous arpeggiated analog synthesizers, distant metallic percussion, and an ethereal female vocalise swelling during the climax.
  ```


### Lyria RealTime 调控示例集（已弃用）

这个参考示例针对已弃用的 Lyria RealTime 模型，该模型将于 2026 年 12 月 15 日关停。

```python
# Initial high-energy groove
await session.set_weighted_prompts(
    prompts=[
        types.WeightedPrompt(text="techno groove", weight=1.0),
        types.WeightedPrompt(text="acid 303 bass", weight=0.8),
    ]
)

# Transition to a melodic breakdown
await session.set_weighted_prompts(
    prompts=[
        types.WeightedPrompt(text="ambient synth pads", weight=1.0),
        types.WeightedPrompt(text="subtle reverberant piano", weight=0.7),
        types.WeightedPrompt(text="techno groove", weight=0.2),
    ]
)
```

## 后续步骤

* [使用 Lyria 3.5 生成音乐](/docs/music-generation)：使用 Interactions API 生成完整歌曲和 30 秒片段。
* [使用 Lyria RealTime 进行实时音乐生成](/docs/realtime-music-generation)（[已弃用](/docs/deprecations#lyria-preview-models)）：在 2026 年 12 月 15 日关停前，查阅 Lyria RealTime 的参考文档。
