---
title: Genie 4 概览
description: 通过 Interactions API 建立可实时操控的交互式世界会话，用 WASD 与文字指令驾驶 24 fps 的生成视频流。
updated: 2026-12-11
---

Genie 4（`genie-4`）是一个「世界模型」：它按 `16:9`、`24 fps` 持续生成画面，同时输出 `48 kHz` 立体声，并通过 [Interactions API](/docs/interactions-overview) 实时响应你的键盘输入与中途文字指令。与 [Gemini Omni 1.2 Flash](/docs/omni) 那样离线生成成片不同，Genie 4 是边玩边渲染——你按 `W` 前进、按方向键转头，画面跟着变化。

:::important
Genie 4 需要付费层级的 API 密钥，按每帧 `240` 个视频输出 token 计费（`24 fps` 下约 `5,760` token/秒，含立体声约 `$0.10/秒`）。关闭浏览器标签或离开代码块**只是断开传输，服务端仍在生成并计费**，必须显式调用 `complete()` 结束会话。
:::

:::warning
Genie 4 的推理集群位于美国、西欧与日本，这些区域往返延迟通常低于 `150 ms`，键盘操控最跟手；其他地区延迟升高会拖慢实时转向并可能降低帧率。部署反射型操控前，请从目标地区实测 WebRTC 延迟。
:::

## 会话生命周期

一次完整会话固定四步，全部在 `v1beta` 上进行：

1. **在服务端创建交互**：`interactions.create({ model: 'genie-4' })`。如果客户端是浏览器，再为这一个交互签发短期令牌 `interactions.authTokens.create(interaction.id)`，长期密钥留在后端。
2. **连接实时会话**：`interactions.connect`，浏览器用 **WebRTC**，Python / Node.js 或需要抓帧的场景用 **WebSocket**。
3. **播种并驾驶世界**：先发一条 `world_setup`，随后持续发送 `user_action` 移动事件或 `input` 文字事件。
4. **结束会话**：`await session.complete()`，服务端停止生成并停止计费。

首次进入世界大约需要 `5–9 秒` 才出现第一帧；中途文字指令需要 `~1–2 秒` 才在画面中体现，因为模型要先规划环境变化。转身 180 度再转回来，背景建筑可能重组——Genie 4 维护的是滚动视觉窗口，而不是持久的三维场景图。

## 选择传输方式

| 能力 | WebRTC（`transport: 'webrtc'`） | WebSocket（`transport: 'websocket'`） |
| --- | --- | --- |
| 适用场景 | 浏览器内的交互应用与游戏 | Python 脚本、Node 后端、抓帧与自定义管线 |
| 媒体形态 | 原生 RTP 视频 + Opus 音频，直接挂到 `<video>` | JSON `step.delta` 事件，含 base64 JPEG 帧与 48 kHz Int16 立体声 PCM |
| 延迟与丢包 | 更低延迟，UDP 传输，浏览器自带抖动缓冲 | base64 带来约 33% 体积膨胀，TCP 队头阻塞会放大卡顿 |
| 控制载荷上限 | SCTP 单条消息 `64 KB`（种子图请压到 `48 KB` 以内） | 无 SCTP 分片限制，可发更大 JSON |

## 鉴权与临时令牌

浏览器端绝不能内嵌长期密钥。正确做法是在后端创建交互并签发一个只属于该交互的 `auth_token`：

```javascript
const serverAi = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY, apiVersion: 'v1beta' });
const interaction = await serverAi.interactions.create({ model: 'genie-4', api_version: 'v1beta' });
const { auth_token } = await serverAi.interactions.authTokens.create(interaction.id, { api_version: 'v1beta' });

// 浏览器侧：把 auth_token 当作 apiKey 使用
const browserAi = new GoogleGenAI({ apiKey: auth_token, apiVersion: 'v1beta' });
const session = await browserAi.interactions.connect(interaction.id, {
  transport: 'webrtc',
  api_version: 'v1beta',
});
```

## 事件协议

### 1. `world_setup`：播种世界

会话开始时**必须且只能发一次**，可以只给文字，也可以文字加一张 `16:9` 起始图：

```json
{
  "event_type": "world_setup",
  "world_prompt": { "text": "First-person POV standing in front of an espresso machine..." },
  "reference_image": { "mime_type": "image/jpeg", "data": "<BASE64>" }
}
```

`reference_image` 是 `world_setup` 的顶层字段，与 `world_prompt` 平级，不要嵌套进去。WebRTC 下请把参考图压到 `1280x720`、`image/jpeg` 且小于 `48 KB`，否则 base64 后的 JSON 会超过 `64 KB` 的 SCTP 上限。

### 2. `user_action`：移动与转头

```json
{ "event_type": "user_action", "action": "key_down", "input": "key_w" }
```

- `action` 取值 `key_down`、`key_up`、`key_click`。按下发 `key_down`（记得过滤系统按键重复），松开发 `key_up`；按住期间状态会跨帧保持。
- 原生训练的移动键：`key_w`、`key_s`、`key_a`、`key_d`；相机键：`arrow_up`、`arrow_down`、`arrow_left`、`arrow_right`。

:::note
协议里虽然还有 `key_e` 与 `space`，但 Genie 4 并没有为它们训练「交互」「跳跃」语义。要实现自定义动作键（开门、召唤天气、加速），请在客户端拦截按键，改为发送描述性的 `input` 文本。
:::

### 3. `input`：中途改变世界

发送 `{"event_type": "input", "content": [{"type": "text", "text": "..."}]}` 即可在游玩中改变世界。要点如下：

- 世界规划在每个 step 边界采样文本（`24 fps` 下约 4 帧一个 step），因此建议把同一条指令重复发送 `10` 次、每次间隔 `150 ms`，确保命中规划窗口；冲突指令之间留约 `2 秒` 冷却。
- 想与场景中的角色对话，把台词放进引号里，例如 `"\"What vintage would you recommend?\""`。
- 描述**视野内的连续物理变化**，不要请求「切到航拍」这类硬切镜头，它会破坏空间连续性。

### 4. 结束：`complete` / `cancel` / `detach`

- `await session.complete()`：发送 `interaction.complete`，停止生成与计费，并在 `receive()` 上收到终止事件。**用户结束游玩时务必调用。**
- `await session.cancel()`：立即中止服务端生成。
- `session.detach()` 或退出 Python 的 `async with`：只关闭本地 socket，不会结束服务端交互。Genie 4 不支持会话恢复，切勿依赖它来暂停或止损。

WebSocket 模式下遍历 `receive()`（每条连接只允许一个活动迭代器），从 `step.delta` 事件里取媒体：视频是 base64 JPEG 帧，音频是 48 kHz Int16 立体声 PCM。按到达顺序解码即可；音频建议先入缓冲再播放，避免网络抖动造成断续。

## 何时选 Genie 4

| 需求 | 推荐 |
| --- | --- |
| 实时可操控世界、可游玩的视觉原型、空间探索 | `genie-4` |
| 离线 3–15 秒片段、多轮视频编辑、最长 30 秒延长、1080p/4K 上采样 | [Gemini Omni 1.2 Flash](/docs/omni) |
| 实时语音助手、麦克风与摄像头理解、工具调用 | [Live API](/docs/live-api) |

## 已知限制

- **短时物体恒存**：离开视野 `8 秒`以上或转身 360 度，地标、门、按钮可能移位；`60–90 秒`后视觉稳定性下降，硬上限 `120 秒`。
- **两档响应速度**：原生移动键 `~0.2–0.5 秒`生效，文字指令 `~1–2 秒`生效。
- **固定画幅**：只输出 `1280x720`、`16:9`、`24 fps`，不支持竖屏或自定义帧率。
- **无实时麦克风/摄像头输入**：不接受实时音视频流，也不支持函数调用、搜索接地、结构化输出与会话恢复。
- **安全与复诵过滤**：含可识别真人、公众人物或受版权保护 IP 的提示词或参考图，可能在建世界时被拦截，或在会话中途终止。

:::cards
- [Genie 4 提示词指南](/docs/genie-prompting) — 五种经验证的交互世界写法。
- [Interactions API](/docs/interactions-overview) — 交互对象与步骤模型。
- [价格](/docs/pricing) — Genie 4 按帧计费说明。
:::
