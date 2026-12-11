---
title: 建立 Live Music 会话
description: 通过 WebSocket 连接建立 Live Music 会话：会话配置、消息收发与音频分块接收。
updated: 2026-12-11
---

:::warning
Live Music API（`BidiGenerateMusic` 端点）及其唯一模型
[`lyria-realtime-exp`](/docs/models/lyria-realtime-exp) 已被
[弃用](/docs/deprecations#lyria-preview-models)，并将于
2026 年 12 月 15 日关停。自该日期起，Live Music API 会话将失败并返回
WebSocket 关闭错误。该 API 不会自动重新路由请求。

请在 2026 年 12 月 15 日之前移除或停用 Live Music API 以及 Google GenAI SDK 的
`live.music.connect` 调用。目前没有可直接替换的实时流式方案。

如需非实时的音乐生成，请使用
[`lyria-3.5`](/docs/models/lyria-3.5) 或
[`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) 模型。参见
[使用 Lyria 3.5 生成音乐](/docs/music-generation)。
:::


`WSS` `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateMusic`

WebSocket 连接会建立一个会话，以与模型保持实时通信。客户端发起新连接后，
该会话可以与服务器交换消息，以便：

*   发送提示词和控制指令以引导音乐生成。
*   发送音乐播放控制指令。
*   接收音频分块。


:::note
该 URL 对应 `v1beta` 版本。
:::


## 会话配置  

连接后的初始消息用于设置会话期间使用的模型。

请参见以下示例配置。注意，各 SDK 中的命名大小写可能略有不同。你可以
[在此查阅 Python SDK 的配置选项](https://github.com/googleapis/python-genai/blob/main/google/genai/live_music.py)。

```json
{
  "model": string
}
```

## 发送消息  

要通过 WebSocket 连接交换消息，客户端必须在已打开的 WebSocket 连接上发送一个 JSON
对象。该 JSON 对象必须包含以下对象集合中的**恰好一个**字段：

```json
{
  "setup": BidiGenerateMusicSetup,
  "clientContent": BidiGenerateMusicClientContent,
  "musicGenerationConfig": BidiGenerateMusicGenerationConfig,
  "playbackControl": BidiGenerateMusicPlaybackControl
}
```

### 支持的客户端消息  

下表列出了受支持的客户端消息：

| 消息 | 说明 |
| --- | --- |
| [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) | 仅在第一条消息中发送的会话配置 |
| [`BidiGenerateMusicClientContent`](/api-reference/live-music#BidiGenerateMusicClientContent) | 作为模型输入的加权提示词 |
| [`BidiGenerateMusicGenerationConfig`](/api-reference/live-music#BidiGenerateMusicGenerationConfig) | 音乐生成的配置 |
| [`BidiGenerateMusicPlaybackControl`](/api-reference/live-music#BidiGenerateMusicPlaybackControl) | 用于模型生成的播放控制信号 |

## 接收消息  

要接收来自服务器的消息，请监听 WebSocket 的 'message' 事件，
然后按照受支持服务器消息的定义解析结果。

参见以下示例：

```python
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
```

服务器消息会包含
[`BidiGenerateMusicServerMessage`](/api-reference/live-music#BidiGenerateMusicServerMessage) 消息中其他字段中的**恰好一个**字段。
（`messageType` 联合类型不会体现在 JSON 中，因此该字段会出现在
消息的顶层。）
