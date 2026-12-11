---
title: Genie 4 概览
description: 概览 Genie 4（genie-4）实时可交互世界模型的能力、传输方式、事件协议与使用限制。
updated: 2026-12-11
---

**Genie 4**（`genie-4`）可通过 [Interactions API](/docs/interactions-overview) 生成持续、可交互的 `16:9` 世界，帧率为 `24 fps`，并带有同步的 `48 kHz` 立体声音频。与使用 [Gemini Omni 1.2 Flash](/docs/omni) 的离线片段生成不同，Genie 4 会即时渲染画面，以响应用户实时的键盘移动（`WASD` 和方向键）以及你在流中途发送的自然语言事件。

[在 Google AI Studio 中试用](https://aistudio.google.com/live?model=genie-4)


:::note
**Genie 4** 需要[付费层级的 Gemini API 密钥](/docs/pricing#genie-4)，并按每帧 `240` 个视频输出 token 计费（`24 fps` 时为每秒 `5,760` 个 token；包含立体声音频时约为每秒 `~$0.10`）。退出本地代码块或关闭浏览器标签页只会断开传输，而不会立即停止服务端生成。**请务必调用 `complete()`** 来结束会话并停止计费。
:::


:::warning
**区域服务延迟：**Genie 4 由位于美国、西欧和日本的数据中心提供服务。在北美、西欧和中欧以及东亚地区，可获得最佳响应速度（往返延迟 `< 150 ms`）。在这些地区之外，更高的延迟会拖慢实时键盘操控，并可能降低帧率。在条件允许时，将后端中继部署在靠近服务区域的位置，并在部署对反应速度要求很高的控件之前，从目标地区测试浏览器的 WebRTC 延迟。
:::


## 快速开始：走进一幅鲜活的油画

每个 Genie 4 会话在 `v1beta` 上都遵循四步生命周期：

1.  **创建交互（interaction）**：在你的服务器上调用 `interactions.create`，并指定 `model: 'genie-4'`。对于浏览器客户端，签发一个单会话的临时令牌（`interactions.authTokens.create(interaction.id)`），这样你长期有效的 `GEMINI_API_KEY` 就永远不会离开后端。
2.  **连接实时会话**（`interactions.connect`）：通过 **WebRTC**（浏览器应用）或 **WebSocket**（Python、Node.js 或浏览器应用）建立连接。
3.  **初始化并操控世界**：先发送一个 `world_setup` 事件，随后发送 `user_action` 移动事件（`WASD` / 方向键）或 `input` 文本事件。
4.  **结束会话**：完成时调用 `await session.complete()`，以便服务端生成和计费干净地终止。

安装最新的 `google-genai`（Python）或 `@google/genai`（JavaScript/TypeScript）SDK：


:::tabs

@tab JavaScript (WebRTC — Browser)

WebRTC 是推荐的浏览器传输方式。浏览器会以自适应抖动缓冲，将传入的 Opus 音频轨和视频轨原生解码到 `<video autoplay playsinline>` 元素上，而 JSON 控制事件则通过 SCTP 数据通道传输。

**后端端点（Node.js）**——创建交互并签发 `auth_tokens/...` 会话令牌：

```javascript
import { GoogleGenAI } from '@google/genai';

const serverAi = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  apiVersion: 'v1beta',
});

export async function createWorldSession() {
  const interaction = await serverAi.interactions.create({
    model: 'genie-4',
    api_version: 'v1beta',
  });
  const { auth_token } = await serverAi.interactions.authTokens.create(
    interaction.id,
    { api_version: 'v1beta' }
  );
  // Return ONLY { interactionId, authToken } to the browser
  return { interactionId: interaction.id, authToken: auth_token };
}
```

**浏览器客户端**——使用 `{ transport: 'webrtc' }` 连接，绑定原生 `WASD` / 方向键移动以及自定义的 `E` / `Q` 世界切换按键，并在退出时停止计费：

```javascript
import { GoogleGenAI } from '@google/genai';

const WORLD_PROMPT =
  'Immersive first-person POV standing on a cobblestone canal bridge inside ' +
  'a vibrant, thick-impasto post-impressionist oil painting of a starry ' +
  'riverside village at twilight. Swirling cobalt-blue sky currents and ' +
  'glowing golden cafe lanterns shimmer with living, tactile brushstroke ' +
  'textures that ripple gently in the breeze, with a wooden rowboat moored ' +
  'at the stone steps ahead. Audio: Gentle water lapping against the stone ' +
  'steps, leaves rustling in a soft evening breeze, footsteps on cobblestone.';

// Native movement & camera keys trained directly into Genie 4
const NATIVE_KEY_MAP = {
  KeyW: 'key_w',
  KeyA: 'key_a',
  KeyS: 'key_s',
  KeyD: 'key_d',
  ArrowUp: 'arrow_up',
  ArrowDown: 'arrow_down',
  ArrowLeft: 'arrow_left',
  ArrowRight: 'arrow_right',
};

// Custom gameplay verbs mapped on the client to mid-session text inputs
const CUSTOM_KEY_PROMPTS = {
  KeyE: 'Make heavy snow fall across the painted village',
  KeyQ: 'Burst bright golden fireworks above the village rooftops',
};

async function startWorld(interactionId, authToken, videoElement) {
  const clientAi = new GoogleGenAI({ apiKey: authToken, apiVersion: 'v1beta' });
  const session = await clientAi.interactions.connect(
    interactionId,
    { transport: 'webrtc', api_version: 'v1beta' },
    { timeout_ms: 30000 }
  );

  // Attach <video id="world-video" autoplay playsinline></video>
  session.transport.setVideoElement(videoElement);

  // Consume server lifecycle and error events in the background
  (async () => {
    for await (const event of session.receive()) {
      if (event.event_type === 'error') {
        console.error('Genie 4 stream error:', event.error);
      }
    }
  })();

  // Seed the world (initial generation takes ~5-9 seconds before frame 1)
  await session.send({
    event_type: 'world_setup',
    world_prompt: { text: WORLD_PROMPT },
  });

  // Helper: repeat mid-session text prompts briefly so the next world step picks them up
  function triggerWorldEvent(promptText) {
    let sent = 0;
    const timer = setInterval(() => {
      session.send(promptText).catch(() => clearInterval(timer));
      if (++sent >= 10) clearInterval(timer);
    }, 150);
  }

  window.addEventListener('keydown', (e) => {
    if (e.repeat) return;
    if (NATIVE_KEY_MAP[e.code]) {
      session.send({
        event_type: 'user_action',
        action: 'key_down',
        input: NATIVE_KEY_MAP[e.code],
      });
    } else if (CUSTOM_KEY_PROMPTS[e.code]) {
      triggerWorldEvent(CUSTOM_KEY_PROMPTS[e.code]);
    }
  });

  window.addEventListener('keyup', (e) => {
    if (NATIVE_KEY_MAP[e.code]) {
      session.send({
        event_type: 'user_action',
        action: 'key_up',
        input: NATIVE_KEY_MAP[e.code],
      });
    }
  });

  return {
    stop: async () => {
      await session.complete();
    },
  };
}
```

@tab Python (WebSocket)

Python SDK 通过 WebSocket 以异步方式连接（`client.aio.interactions.connect`），并产生 `step.delta` 事件，其中包含 base64 编码的 `JPEG` 视频帧和 `48 kHz` 16 位立体声 PCM 音频块。

```python
import asyncio
import base64
import wave
from google import genai

WORLD_PROMPT = (
    "Immersive first-person POV standing on a cobblestone canal bridge inside "
    "a vibrant, thick-impasto post-impressionist oil painting of a starry "
    "riverside village at twilight. Swirling cobalt-blue sky currents and "
    "glowing golden cafe lanterns shimmer with living, tactile brushstroke "
    "textures that ripple gently in the breeze, with a wooden rowboat moored "
    "at the stone steps ahead. Audio: Gentle water lapping against the stone "
    "steps, leaves rustling in a soft evening breeze, footsteps on cobblestone."
)


async def send_text_impulse(session, text: str, repeats: int = 10) -> None:
    """Repeat a mid-session text event across ~1.5s for reliable step uptake."""
    for _ in range(repeats):
        await session.send(text)
        await asyncio.sleep(0.15)


async def main() -> None:
    client = genai.Client(http_options={"api_version": "v1beta"})  # Uses GEMINI_API_KEY
    interaction = await client.aio.interactions.create(
        model="genie-4", api_version="v1beta"
    )

    pcm_chunks: list[bytes] = []
    video_frames = 0

    async with client.aio.interactions.connect(
        interaction.id, api_version="v1beta"
    ) as session:
        await session.send(
            {
                "event_type": "world_setup",
                "world_prompt": {"text": WORLD_PROMPT},
            }
        )

        async for event in session.receive():
            if event.event_type == "step.delta":
                delta_type = getattr(event.delta, "type", None)
                if delta_type == "video" and event.delta.data:
                    video_frames += 1
                    if video_frames == 1:
                        with open("oil_painting_start.jpg", "wb") as f:
                            f.write(base64.b64decode(event.delta.data))
                        # Walk forward along the canal bridge
                        await session.send(
                            {
                                "event_type": "user_action",
                                "action": "key_down",
                                "input": "key_w",
                            }
                        )
                    elif video_frames == 48:  # ~2s into the stream
                        asyncio.create_task(
                            send_text_impulse(
                                session,
                                "Make heavy snow fall across the painted village",
                            )
                        )
                    elif video_frames == 144:  # ~6s into the stream
                        await session.send(
                            {
                                "event_type": "user_action",
                                "action": "key_up",
                                "input": "key_w",
                            }
                        )
                        await session.complete()
                elif delta_type == "audio" and event.delta.data:
                    pcm_chunks.append(base64.b64decode(event.delta.data))
            elif event.event_type == "interaction.completed":
                break

    if pcm_chunks:
        with wave.open("oil_painting_audio.wav", "wb") as wav_file:
            wav_file.setnchannels(2)  # Stereo
            wav_file.setsampwidth(2)  # 16-bit signed little-endian PCM
            wav_file.setframerate(48000)  # 48 kHz
            wav_file.writeframes(b"".join(pcm_chunks))


asyncio.run(main())
```

@tab JavaScript (WebSocket — Node.js)

在服务端 Node.js 脚本、录制流水线或没有 `RTCPeerConnection` 的环境中，使用 `{ transport: 'websocket' }`：

```javascript
import { GoogleGenAI } from '@google/genai';
import * as fs from 'node:fs';

const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  apiVersion: 'v1beta',
});
const interaction = await ai.interactions.create({
  model: 'genie-4',
  api_version: 'v1beta',
});

const session = await ai.interactions.connect(
  interaction.id,
  { transport: 'websocket', api_version: 'v1beta' },
  { timeout_ms: 30000 }
);

await session.send({
  event_type: 'world_setup',
  world_prompt: {
    text: 'Immersive first-person POV standing on a cobblestone canal bridge inside a vibrant, thick-impasto post-impressionist oil painting of a starry riverside village at twilight. Audio: Gentle water lapping against the stone steps, leaves rustling in a soft evening breeze, footsteps on cobblestone.',
  },
});

let frameCount = 0;
for await (const event of session.receive()) {
  if (event.event_type === 'step.delta' && event.delta?.type === 'video') {
    frameCount += 1;
    if (frameCount === 1 && event.delta.data) {
      fs.writeFileSync(
        'frame_001.jpg',
        Buffer.from(event.delta.data, 'base64')
      );
      await session.send({
        event_type: 'user_action',
        action: 'key_down',
        input: 'key_w',
      });
    }
    if (frameCount === 72) {
      await session.complete();
    }
  } else if (event.event_type === 'interaction.completed') {
    break;
  }
}
```

:::


**首次运行时的预期表现：**初始世界设置大约需要 `5-9 秒`，第一帧才会出现。会话中途的文本切换（例如 `"Make heavy snow fall..."`）需要 `~1-2 秒`才能在屏幕上显现，因为 Genie 4 会在生成步骤之间规划环境变化。如果你背离运河转过身去 `180 度`，几秒后再转回来，背景建筑可能会重新排列——Genie 4 维护的是滚动的视觉地平线，而不是持久的三维网格。

## 选择传输方式：WebRTC 与 WebSocket

Genie 4 在 `interactions.connect` 上支持两种实时传输方式：


| 能力 | WebRTC（`transport: 'webrtc'`） | WebSocket（`transport: 'websocket'` / Python 默认） |
| --- | --- | --- |
| **最适合** | 交互式浏览器应用和游戏 | Python 脚本、Node.js 后端、帧捕获以及自定义流水线 |
| **SDK 支持** | `@google/genai`（浏览器中的 JavaScript / TypeScript） | `google-genai`（Python 异步）和 `@google/genai`（Node.js 和浏览器） |
| **媒体传输** | 由 `<video>` 直接渲染的原生 RTP 视频 + Opus 音频轨 | 携带 base64 `JPEG` 帧和 `48 kHz` Int16 立体声 PCM 的 JSON `step.delta` 事件 |
| **延迟与丢包** | 延迟最低；UDP 媒体并内置浏览器抖动缓冲 | 开销更高（base64 编码约膨胀 33%）；出现丢包时存在 TCP 队头阻塞 |
| **最大控制负载** | `64 KB` 的 SCTP 数据通道限制（保持 `world_setup` JPEG 种子图 `< 48 KB`） | 支持更大的 JSON 负载，不受 SCTP 分片限制 |


## 认证与临时会话令牌

切勿在客户端浏览器代码中内嵌长期有效的 `GEMINI_API_KEY`。取而代之，在你的后端创建交互并签发仅作用于该交互的 `auth_token`（`auth_tokens/...`），然后用该令牌初始化浏览器的 `GoogleGenAI` 客户端：


:::tabs

@tab JavaScript

```javascript
import { GoogleGenAI } from '@google/genai';

// Backend: mint token scoped to this single interaction ID
const serverAi = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  apiVersion: 'v1beta',
});
const interaction = await serverAi.interactions.create({
  model: 'genie-4',
  api_version: 'v1beta',
});
const { auth_token } = await serverAi.interactions.authTokens.create(
  interaction.id,
  { api_version: 'v1beta' }
);

// Browser: pass auth_token as apiKey (works for both WebRTC and browser WebSockets)
const browserAi = new GoogleGenAI({ apiKey: auth_token, apiVersion: 'v1beta' });
const session = await browserAi.interactions.connect(interaction.id, {
  transport: 'webrtc',
  api_version: 'v1beta',
});
```

@tab Python

```python
from google import genai

# Backend: create interaction and mint single-session token
server_client = genai.Client(http_options={"api_version": "v1beta"})
interaction = await server_client.aio.interactions.create(
    model="genie-4", api_version="v1beta"
)
token_resp = await server_client.aio.interactions.auth_tokens.create(
    interaction_id=interaction.id, api_version="v1beta"
)

# Client worker: authenticate solely with the ephemeral session token
scoped_client = genai.Client(
    api_key=token_resp.auth_token,
    http_options={"api_version": "v1beta"},
)
async with scoped_client.aio.interactions.connect(
    interaction.id, api_version="v1beta"
) as session:
    ...
```

@tab REST (cURL)

```bash
# 1. Create the Genie 4 interaction
INTERACTION_ID=$(curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"model": "genie-4"}' | jq -r '.id')

# 2. Mint an ephemeral auth token scoped to INTERACTION_ID
AUTH_TOKEN=$(curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions/${INTERACTION_ID}/auth_tokens" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{}' | jq -r '.auth_token')
```

:::


:::warning
**浏览器 WebSocket 需要 `auth_token`：**标准浏览器 `WebSocket` API 无法附加自定义的 `x-goog-api-key` HTTP 头。当你将 `auth_tokens/...` 字符串作为 `apiKey` 传入 `@google/genai` 时，SDK 会自动使用该临时令牌对浏览器 WebSocket 或 WebRTC 信令请求进行认证。在浏览器中向 `{ transport: 'websocket' }` 传入原始的 `AIza...` API 密钥会按设计抛出用法错误。
:::


## 会话生命周期与事件协议

`interactions.connect()` 解析完成后，你便可以通过 `send()` 发送 JSON 客户端事件来驱动模拟。

### 1. 初始化世界（`world_setup`）

在会话开始时，必须且只能发送一个 `world_setup` 事件，以初始化世界状态并开始生成画面。你可以提供文本提示词（`world_prompt`）、`16:9` 起始图像（`reference_image`），或同时提供两者。

`reference_image` 是 `world_setup` 事件上的**顶层字段**（与 `world_prompt` 同级），而不是嵌套在 `world_prompt` 内部：


:::tabs

@tab 仅文本

```json
{
  "event_type": "world_setup",
  "world_prompt": {
    "text": "First-person POV standing in front of an espresso machine. An empty ceramic mug rests on the drip tray beneath the spout. A glowing \"brew\" button is visible on the front panel."
  }
}
```

@tab 文本 + 16:9 参考图像

```json
{
  "event_type": "world_setup",
  "world_prompt": {
    "text": "First-person walk along a cliffside path painted in thick post-impressionist brushstrokes. Audio: Ocean wind through tall grass, distant gulls, gravel underfoot."
  },
  "reference_image": {
    "mime_type": "image/jpeg",
    "data": "<BASE64_ENCODED_16X9_JPEG>"
  }
}
```

:::


:::note
**将 WebRTC 种子图像控制在 `48 KB` 以内：**WebRTC SCTP 数据通道强制限制单条消息最大为 `65,536` 字节（`64 KB`）。由于 base64 编码会增加约 33% 的开销，请先将参考图像调整为 `1280x720`（或 `640x360`），并以 `image/jpeg` 压缩到 `48 KB` 以内，再进行 base64 编码；如果需要发送更大的无损 `image/png` 种子图，请改用 WebSocket 连接。
:::


### 2. 移动与环顾四周（`user_action`）

发送 `user_action` 事件，以尽可能低的延迟操控移动和相机朝向（在网络 RTT 较低时，视觉响应约为 `~0.2-0.5s`）：

```json
{
  "event_type": "user_action",
  "action": "key_down",
  "input": "key_w"
}
```

*   **`action` 取值：**`"key_down"`、`"key_up"`、`"key_click"`。当用户按下按键时发送 `"key_down"`（并抑制操作系统的按键重复事件），松开时发送 `"key_up"`；被按住的按键会在后续步骤中持续生效，直到收到 `"key_up"` 为止。
*   **原生训练的移动与相机输入：**
    *   移动：`"key_w"`（前进）、`"key_s"`（后退）、`"key_a"`（左平移）、`"key_d"`（右平移）。
    *   相机朝向：`"arrow_up"`（上仰）、`"arrow_down"`（下俯）、`"arrow_left"`（左转）、`"arrow_right"`（右转）。

*   **保留的 schema 输入与自定义动作按键：**尽管通信 schema 也接受 `"key_e"` 和 `"space"`，但 Genie 4 **不会**为这些枚举值附加内置的“跳跃”或“交互”游戏行为。若要构建自定义控件（例如按 `E` 开门、按 `Q` 召唤天气或按 `R` 发射加速），请在你的客户端中拦截这些按键，并改为发送描述性的 `input` 文本事件。参见[模式 2：绑定按键的动作动词](/docs/genie-prompting#key-bound-actions)。

### 3. 操控世界事件与对话（`input`）

在流运行期间发送会话中途的文本输入，可触发环境变化、对象状态转换或角色的口语对话。将普通字符串传给 `send("...")` 会自动将其包装为 `input` 事件：

```json
{
  "event_type": "input",
  "content": [
    {
      "type": "text",
      "text": "Press the brew button so dark espresso pours into the ceramic mug"
    }
  ]
}
```

*   **重复发送简短脉冲（`10×`，每 `150 ms` 一次）：**由于世界规划会在步骤边界处采样传入文本（`24 fps` 下每步 `4` 帧），以 `150 ms` 的间隔（约 `~1.5s`）连续发送一次性动作提示词 `10` 次，可确保下一个规划窗口可靠地接收它。在发送可能冲突的提示词之前，请在客户端强制设置约 `~2 秒` 的冷却时间。
*   **角色口语对话：**当面向场景中的角色时，用引号包裹对话内容——例如 `"\"What vintage would you recommend?\""`。
*   **保持修改发生在世界内：**描述当前视野内的连续物理变化，而不要请求镜头的硬切（如 `"cut to aerial view"`），因为硬切会破坏空间连续性。

### 4. 结束与断开会话（`complete`、`cancel`、`detach`）

理解本地断开与服务端完成之间的区别，可以避免意外的 token 费用：

*   `await session.complete()`：发送 `interaction.complete`，停止服务端的世界生成和 token 计费，并在 `receive()` 上发出终结性的 `interaction.completed` 事件。**用户结束会话时，请务必调用 `complete()`。**
*   `await session.cancel()`：立即中止服务端生成（`interaction.cancel`）。
*   `session.detach()` / 退出 Python 的 `async with`：发送 `interaction.disconnect` 并关闭本地套接字，但**不会**显式完成服务端交互。由于 Genie 4 不支持会话恢复，切勿依赖 `detach()` 来暂停、恢复或停止计费——请始终调用 `complete()` 或 `cancel()`。

## 解码 WebSocket 媒体流

通过 WebSocket 连接时（`Python`，或使用 `{ transport: 'websocket' }` 的 `JavaScript`），请对 `receive()` 进行迭代（每个连接只允许一个活动的 `receive()` 迭代器）。媒体以 `step.delta` 事件的形式到达：

*   **视频（`event.delta.type === "video"`）：**每个 delta 携带一帧 base64 编码的 `image/jpeg` 图像，速率为 `24 fps`。在浏览器中，每当 delta 到达时为本地帧计数器分配一个单调递增的值，使用 `createImageBitmap` 将画面解码到 `<canvas>` 上，并丢弃计数器小于当前已渲染最新帧的所有帧，这样较慢的解码永远不会覆盖更新的帧。
*   **音频（`event.delta.type === "audio"`）：**base64 编码的原始有符号 16 位小端立体声 PCM（`audio/l16`、`48,000 Hz`、`2` 个声道交错为 `[L0, R0, L1, R1, ...]`）。在浏览器中，将解码后的缓冲区无缝地调度到一个 `48000 Hz` 的 `AudioContext` 上；在 Python 中，则直接写入 2 声道、样本宽度 2 字节、`48000 Hz` 的 WAV 容器。

```javascript
// Browser WebSocket PCM audio + JPEG canvas renderer
const audioCtx = new AudioContext({ sampleRate: 48000 });
let nextPlayTime = 0;
let videoSeq = 0;
let latestRenderedSeq = 0;

for await (const event of session.receive()) {
  if (event.event_type !== 'step.delta' || !event.delta?.data) continue;

  if (event.delta.type === 'video') {
    const seq = ++videoSeq;
    const bytes = Uint8Array.from(atob(event.delta.data), (c) =>
      c.charCodeAt(0)
    );
    createImageBitmap(new Blob([bytes], { type: 'image/jpeg' }))
      .then((bitmap) => {
        if (seq > latestRenderedSeq) {
          latestRenderedSeq = seq;
          canvasCtx.drawImage(bitmap, 0, 0, canvas.width, canvas.height);
        }
        bitmap.close();
      })
      .catch(console.error);
  } else if (event.delta.type === 'audio') {
    const bytes = Uint8Array.from(atob(event.delta.data), (c) =>
      c.charCodeAt(0)
    );
    const int16 = new Int16Array(
      bytes.buffer,
      bytes.byteOffset,
      bytes.byteLength / 2
    );
    const frameCount = Math.floor(int16.length / 2);
    const buffer = audioCtx.createBuffer(2, frameCount, 48000);
    const left = buffer.getChannelData(0);
    const right = buffer.getChannelData(1);
    for (let i = 0; i < frameCount; i++) {
      left[i] = int16[i * 2] / 32768;
      right[i] = int16[i * 2 + 1] / 32768;
    }
    const source = audioCtx.createBufferSource();
    source.buffer = buffer;
    source.connect(audioCtx.destination);
    const startAt = Math.max(audioCtx.currentTime + 0.04, nextPlayTime);
    source.start(startAt);
    nextPlayTime = startAt + buffer.duration;
  }
}
```

## 选择合适的视频或实时模型


| 使用场景 | 推荐模型 | API 接口 |
| --- | --- | --- |
| 实时可操控世界、可玩的视觉原型、交互式空间探索（`24 fps` 实时流） | [**Genie 4**（`genie-4`）](/docs/models/genie-4) | [Interactions API](/docs/genie)（通过 WebRTC / WebSocket 的 `interactions.connect`） |
| 离线片段生成（`3s-15s`）、多轮视频编辑、视频延长至最长 `30s`、`1080p`/`4K` 上采样、最多 6 张参考图像 | [**Gemini Omni 1.2 Flash**（`gemini-omni-1.2-flash`）](/docs/models/gemini-omni-flash) | [Interactions API](/docs/omni)（`interactions.create`） |
| 实时语音智能体、双向麦克风/摄像头理解、工具调用、Google 搜索接地 | [**Gemini 3.8 Live**（`gemini-3.8-live`）](/docs/models/gemini-3.8-live) | [Live API](/docs/live-api)（`live.connect`） |


## 限制

请围绕 Genie 4 实时世界模型的约束来设计你的交互体验：

*   **短时程的客体恒存性：**Genie 4 在滚动的时间窗口上模拟画面，而不是维护持久的三维场景图。将视线从某个物体移开（`8+ seconds`）或旋转 `360 degrees`，可能导致地标、门或按钮移位或重置；超过 `60-90 seconds` 后，视觉稳定性也可能下降（硬性上限为 `120 seconds`）。
*   **双速响应：**原生 `WASD` 和方向键操作在 `~0.2-0.5s` 内生效，而会话中途的文本 `input` 提示词需要经过世界规划，约 `~1-2s` 才能在屏幕上显现。
*   **固定的 `16:9` 输出与区域服务覆盖：**输出以 `1280x720`（`720p`、`16:9`、`24 fps`）的分辨率从位于美国、西欧和日本的数据中心流式传输。不支持竖屏宽高比（`9:16`）和可配置帧率；在北美、西欧和中欧以及东亚以外的地区建立连接，会体验到更高的操控延迟，帧率也可能更低。
*   **不支持实时麦克风/摄像头输入或工具调用：**Genie 4 接受文本、单张 `16:9` 启动图像以及键盘/相机的 `user_action` 事件。它不接受实时的用户音频或视频流，也不支持函数调用、Google 搜索接地、结构化输出，以及跨已完成交互的会话恢复。
*   **安全与复述过滤器：**包含可识别的真实人物、公众人物或受版权保护的品牌知识产权的提示词或参考图像，可能会在启动时被拦截，或在会话中途终止正在运行的流。
*   **可读文本与精确计数：**标牌、仪表和时钟会随时间变形，精确的物体数量也会在镜头平移过程中发生漂移。

## 下一步

*   在 [Genie 4 提示词与操控指南](/docs/genie-prompting)中了解 5 种经过验证的世界设计模式。
*   在 [Genie 4 模型页面](/docs/models/genie-4)查看规格参数。
*   了解 [Genie 4 定价](/docs/pricing#genie-4)和并发会话[速率限制](/docs/rate-limits#genie-4)。
