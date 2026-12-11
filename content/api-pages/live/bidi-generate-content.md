---
title: 建立 Live 会话
description: 通过 WebSocket 连接建立 Live 会话：会话配置、消息收发与会话生命周期。
updated: 2026-12-11
---

:::note
**预览版：** Live API 处于预览版阶段。
:::


`WSS` `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent`

WebSocket 连接会在客户端与 Gemini 服务器之间建立一个会话。客户端发起新连接后，
该会话可以与服务器交换消息，以便：

* 向 Gemini 服务器发送文本、音频或视频。
* 从 Gemini 服务器接收音频、文本或函数调用请求。


:::note
该 URL 对应 `v1beta` 版本。
:::


## 会话配置  

建立 WebSocket 连接后发送的初始消息用于设置会话配置，其中包括模型、生成参数、系统指令和工具。

连接打开期间无法更新配置。不过，在通过[会话恢复机制](/api-reference/live#SessionResumptionConfig)暂停和恢复时，你可以更改除模型以外的配置参数。

请参见以下示例配置。注意，各 SDK 中的命名大小写可能有所不同。你可以[在此查阅 Python SDK 的配置选项](https://github.com/googleapis/python-genai/blob/main/google/genai/types.py)。

```json
{
  "model": string,
  "generationConfig": {
    "candidateCount": integer,
    "maxOutputTokens": integer,
    "temperature": number,
    "topP": number,
    "topK": integer,
    "presencePenalty": number,
    "frequencyPenalty": number,
    "responseModalities": [string],
    "speechConfig": object,
    "mediaResolution": object,
    "translationConfig": object
  },
  "systemInstruction": string,
  "tools": [object]
}
```

有关该 API 字段的更多信息，请参见 [generationConfig](/api-reference/generate-content)。

## 发送消息  

要通过 WebSocket 连接交换消息，客户端必须在已打开的 WebSocket 连接上发送一个 JSON
对象。该 JSON 对象必须包含以下对象集合中的**恰好一个**字段：

```json
{
  "setup": BidiGenerateContentSetup,
  "clientContent": BidiGenerateContentClientContent,
  "realtimeInput": BidiGenerateContentRealtimeInput,
  "toolResponse": BidiGenerateContentToolResponse
}
```

### 支持的客户端消息  

下表列出了受支持的客户端消息：

| 消息 | 说明 |
| --- | --- |
| [`BidiGenerateContentSetup`](/api-reference/live#BidiGenerateContentSetup) | 要在第一条消息中发送的会话配置 |
| [`BidiGenerateContentClientContent`](/api-reference/live#BidiGenerateContentClientContent) | 客户端发送的当前对话的增量内容更新 |
| [`BidiGenerateContentRealtimeInput`](/api-reference/live#BidiGenerateContentRealtimeInput) | 实时的音频、视频或文本输入 |
| [`BidiGenerateContentToolResponse`](/api-reference/live#BidiGenerateContentToolResponse) | 对从服务器收到的 `ToolCallMessage` 的响应 |

## 接收消息  

要接收来自 Gemini 的消息，请监听 WebSocket 的 'message' 事件，
然后按照受支持服务器消息的定义解析结果。

参见以下示例：

```python
async with client.aio.live.connect(model='...', config=config) as session:
    await session.send_realtime_input(text='Hello world!')
    async for message in session.receive():
        print(message)
```

在 Python 中处理多轮或连续音频流时，请将
`async for message in session.receive():` 包裹在 `while True:` 循环中，因为
`session.receive()` 会在每个完成的轮次后结束。

服务器消息可能包含 [`usageMetadata`](/api-reference/live#LiveUsageMetadata) 字段，但除此之外将包含
[`BidiGenerateContentServerMessage`](/api-reference/live#BidiGenerateContentServerMessage)
消息中其他字段中的**恰好一个**。（`messageType` 联合类型不会体现在 JSON 中，因此该字段会
出现在消息的顶层。）

## 会话生命周期与关闭代码  

* **客户端 120 秒无活动超时：** 会话在 120 秒内没有设置完成后的客户端消息
  （或客户端输入后无活跃的模型输出）时，会立即以 WebSocket 关闭代码 `1008`
  （`POLICY_VIOLATION`，HTTP `409 ABORTED`，原因 `"Session closed due to client inactivity."`）关闭，
  且不会发送 [`GoAway`](/api-reference/live#GoAway) 消息。WebSocket Ping/Pong 帧
  不会重置无活动计时器。
* **会话时长与 `GoAway`：** 通用对话式 Live 会话的连接生命周期约为 10 分钟（可使用
  [`SessionResumptionConfig`](/api-reference/live#SessionResumptionConfig) 跨连接
  恢复）；`gemini-4-live-translate` 会话支持最长 60 分钟的连续流式传输，服务端会透明地刷新连接，
  并会发送 [`GoAway`](/api-reference/live#GoAway)（约在断开前 50 秒）。
* **正常关闭：** 完成或暂停时务必正常关闭会话（`session.close()` 或
  `websocket.close(1000)`）。请参见
  [WebSocket 关闭代码](/api-reference/live#websocket-close-codes) 和
  [会话管理](/docs/live-api/session-management)。
