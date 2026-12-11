---
title: Genie 4 提示词指南
description: Genie 4 提示词编写指南：在 AI Studio 中试玩世界原型，并掌握五种经过验证的提示词与控制模式。
updated: 2026-12-11
---

像电影预告片那样写出的提示词，在 Genie 4（`genie-4`）中会表现得不稳定。诸如 `"an upbeat synth soundtrack"`、`"quick cuts to an aerial drone shot"` 或 `"a room that flashes red when I walk in"` 之类的请求，在实时的 `24 fps` 摄像头流上效果很差。房间级触发器会在第 1 帧就提前触发，背景音乐关键词会变成物理拟音，而镜头切换会破坏空间连续性。

本指南介绍如何在 Google AI Studio 中试玩世界原型，以及在 [Interactions API](/docs/genie)上构建可靠交互体验的五种经过验证的提示词与控制模式。

[在 Google AI Studio 中打开 Genie 4](https://aistudio.google.com/live?model=genie-4)

## 在 Google AI Studio 中制作原型

在编写客户端代码之前，先在 [Google AI Studio Live playground](https://aistudio.google.com/live?model=genie-4)中测试你的世界提示词与动作绑定（需要[付费层 API key](/docs/pricing#genie-4)）：

*   **起始世界与空状态模板：** 启动精选世界——例如 *Step inside a living oil painting*、*Espresso Machine Logic*、*Wine Cellar Sommelier* 或 *Golf Cart Fairway Drive*——观察世界提示词与动作提示词如何搭配。
*   **原生移动（`WASD` + 方向键）：** 点击视频视口以获取键盘焦点。`W`、`A`、`S`、`D` 控制前进、后退和横向移动；方向键用于平移和俯仰镜头（响应时间约 `0.2-0.5s`）。
*   **自定义按键绑定（`E`、`Q`、`R`、鼠标点击）：** 将自定义按键绑定到可复用的动作提示词（例如 `E` → `"Make heavy snow fall across the painted village"`）。AI Studio 对自定义按键绑定强制执行 `2-second` 冷却，避免重叠的文本脉冲相互冲突。
*   **会话中提示词栏与语音对话：** 在流式传输过程中随时输入实时环境变化，或用引号包裹文本（`"\"What wine would you recommend?\""`）与你面前的角色对话。
*   **会话计时器与后台标签页保护：** 实时会话健康指示器会在你接近 `90 seconds` 时发出警告（此时长程漂移会增加）。切换离开或隐藏浏览器标签页超过 `10 seconds` 会自动暂停/结束流，以免闲置标签页消耗付费的视频 tokens。

## 交互世界的五种经过验证的模式

### 模式 1：因果世界规则（「契诃夫的拉杆」）

你可以使用 `Rule: ...` 子句，把因果触发器直接嵌入 `world_setup` 提示词中，从而让接近或与物体交互能够改变世界状态：

```none
A spaceship bridge with a big red lever on a console far away from me. Rule: Pulling the red lever makes the stars outside the window stretch into bright hyperspace streaks.
```

你还可以在单个场景中串联两条按顺序触发的物体/角色规则：

```none
First-person POV in a long stone hallway with a heavy red wooden door far away from me at the end of the corridor. Rule: Opening the red door reveals a smiling clown standing far away from me who waits until a rule is triggered. Rule: Approaching the clown makes colorful paper confetti burst from the ceiling with crisp rustling paper sounds.
```

请遵循以下三条在实际测试中验证过的措辞规则：

1.  **把触发器绑定到具体的物体或角色，绝不要绑定到位置：** `"Pulling the red lever"` 或 `"Opening the red door"` 有效；`"Entering the bridge"` 或 `"Reaching the end of the hall"` 则会误触发，因为模型无法测量抽象的区域边界。
2.  **把触发器放在 `"far away from me"` 的位置：** 把拉杆或门放在一臂之遥处，常常会导致 Genie 4 在初始世界设置阶段、玩家按下 `W` 之前就立刻触发该规则。
3.  **让角色等待：** 添加 `"who waits until a rule is triggered"`，让角色保持起始姿势待机，直到玩家靠近或与它们说话。


:::note
**把 `Rule:` 子句视为概率性的引导，而非游戏脚本：** 这三条措辞规则是针对世界模型注意力机制的经验性变通方案，而不是确定性的状态机。当你的应用需要按下按钮即可保证触发的按需事件时，请将 `world_setup` 与显式的客户端按键绑定配合使用（[模式 2](/docs/genie-prompting#key-bound-actions)）。
:::


### 模式 2：按键绑定的动作动词（`E`、`Q`、`R` 控制）

Genie 4 的 `user_action` 协议原生训练了空间移动（`key_w`、`key_a`、`key_s`、`key_d`）和镜头朝向（`arrow_up`、`arrow_down`、`arrow_left`、`arrow_right`），但**不会**把游戏机制硬编码到 `key_e` 或 `space` 上。要为玩家提供自定义动作按钮——天气变化、特技坡道、角色提示或物体交互——可在你的客户端中绑定 `E`、`Q`、`R` 等按键，以发送会话中的 `input` 文本脉冲（每 `150 ms` 发送 `10×`，并带 `2-second` 冷却）。

**步行优先的探索（最可靠）：** 第一人称步行世界能为玩家提供宽容的节奏，同时由约 `~1-2s` 的文本引导事件生效：

*   `world_setup` 提示词：`Immersive first-person POV standing on a cobblestone canal bridge inside a vibrant, thick-impasto post-impressionist oil painting of a starry riverside village at twilight. Swirling cobalt-blue sky currents and glowing golden cafe lanterns shimmer with living, tactile brushstroke textures that ripple gently in the breeze, with a wooden rowboat moored at the stone steps ahead. Audio: Gentle water lapping against the stone steps, leaves rustling in a soft evening breeze, footsteps on cobblestone.`
*   `E` 键（`input`）：`"Make heavy snow fall across the painted village"`
*   `Q` 键（`input`）：`"Burst bright golden fireworks above the village rooftops"`
*   `R` 键（`input`）：`"Send a flock of white doves flying past"`

**驾驶舱驾驶变体（对延迟更敏感）：** 当到服务区域（美国、西欧或日本）的网络 RTT 较低（`< 100 ms`）时，你也可以锚定第一人称驾驶舱游戏：

*   `world_setup` 提示词：`Immersive first-person cockpit POV gripping the leather steering wheel of an open-frame desert rally buggy stationary on a sun-baked red sandstone canyon trail. Winding dirt hairpins, wooden jump ramps, and narrow rock arches stretch ahead along a cliffside track under golden late-afternoon sunlight. Audio: Crunching desert gravel beneath rubber tires, rushing canyon wind, and metallic suspension rattles.`
*   `E` 键（`input`）：`"Kick up a thick plume of red canyon dust ahead"`
*   `Q` 键（`input`）：`"Spawn a wooden stunt jump ramp on the trail ahead"`
*   `R` 键（`input`）：`"Send loose sandstone pebbles tumbling down the canyon wall"`

**驾驶舱驾驶的注意事项：** 按下 `S` 会逐渐放慢或反转视觉运动，而不是像刚体物理引擎那样刹车；按住 `W` 时用方向键横向平移镜头，会让车辆的行驶方向弯向镜头注视方向；网络延迟超过 `150 ms` 时，狭窄的峡谷转弯会穿模到岩壁中。

### 模式 3：16:9 风景画图像种子

在 `world_setup` 中将 `16:9` 的 `reference_image` 与 `world_prompt` 一起传入，会在把镜头控制权交给用户之前，锁定第 1 帧的构图、色调和艺术风格：

```json
{
  "event_type": "world_setup",
  "world_prompt": {
    "text": "Immersive first-person walk along a sunlit wheatfield path beneath swirling painted clouds, with tactile impasto brushstrokes rippling across the tall stalks. Audio: Crisp dry wheat rustling in a steady breeze, footsteps on packed earth, distant skylark calls."
  },
  "reference_image": {
    "mime_type": "image/jpeg",
    "data": "<BASE64_1280X720_JPEG_UNDER_48KB>"
  }
}
```

**图像种子的规则与边界：**

*   **使用 `16:9` 横向构图（WebRTC 上 JPEG `< 48 KB`）：** 竖版（`9:16`）或方形（`1:1`）图像会迫使画面进行宽高比填充，或凭空幻化出侧墙。在 WebRTC 上，请将 `1280x720` 的 JPEG 压缩到 `48 KB` 以下，使 base64 JSON 负载能够容纳在 `64 KB` 的 SCTP 数据通道限制内。
*   **优先使用风格化艺术、建筑渲染图或空旷风景：** 包含可辨认的路人、公众人物或受版权保护标识的街拍照片，经常会触发输入或输出安全过滤器，并终止流。
*   **预期画布记忆会滚动：** 向前走进画中效果流畅，但转身 `180 degrees` 离开，并在 `10 seconds` 后再转回来，会生成对场景的全新解读，而不是恢复起始的确切像素。

### 模式 4：宽带拟音音频与第 0 帧可见推进源

Genie 4 的内部世界规划器会在渲染视频和 `48 kHz` 立体声音频之前主动改写提示词。顺应这些规划器规则（而不是与之对抗）来编写提示词，可以消除意外的视觉效果和沉闷的音频：

1.  **请求宽带的物理接触拟音，而不是音乐或窄带轰鸣：** Genie 4 会剥离或改写配乐请求（`"arcade synth score"`、`"orchestral soundtrack"`）以及持续的窄带轰鸣类词语（`"engine hum"`、`"deep rumble"`、`"jet roar"`）。请改为指定清脆、宽带的表面交互：湿鹅卵石上的脚步声、碎石嘎吱声、水拍打木头声、树叶沙沙声、瓷器碰撞声，或帆布上的雨点声。
2.  **在第 0 帧为向前运动给出可见的物理来源：** 如果你的提示词描述了滑过湖面或沿赛道飞驰，却没有说明你*如何*移动，Genie 4 往往会在会话进行中凭空造出船体、皮划艇桨或车头盖，来为镜头速度找理由。请在开头句就锚定推进来源（`"standing on a footpath"`、`"sitting in the driver's seat gripping the steering wheel"`、`"holding a wooden canoe paddle dipping into clear water"`）。
3.  **即使静止也预期有细微的环境运动：** Genie 4 会持续为细小的环境细节添加动画——飘动的蒸汽、水波荡漾、摇曳的枝叶、闪烁的灯笼光——因此当没有按键时，世界也不会像静态照片一样凝固。


| 弱提示词措辞（规划器会对抗或改写） | 与规划器对齐的措辞（清晰吸收视觉与音频） |
| --- | --- |
| `"Gliding fast over an alpine lake. Audio: Deep ambient drone and relaxing piano music."` | `"First-person POV seated in a wooden canoe with a cedar paddle dipping into an alpine lake. Audio: Water lapping against wooden planks, droplets trickling off the paddle, wind in shoreline pines."` |
| `"Cyberpunk street with neon hum, synthwave soundtrack, and roaring hovercars."` | `"First-person walk down a rain-slicked neon alleyway with steaming street grates. Audio: Footsteps splashing through puddles, steady rain pattering on metal awnings, distant tire hiss on wet asphalt."` |
| `"Cut to a wide shot when I enter the courtyard."` | `"Continuous first-person walk through a stone archway that opens onto a sunlit courtyard with a splashing fountain."` |


### 模式 5：短时距、锁定注视的因果小品

由于 Genie 4 是在最近若干帧中跟踪物体状态，而不是维护一个永久的三维数据库，桌面和特写物体交互最适合做成**聚焦的 `25-45 second` 小品**，让镜头始终指向可交互的主体。

**已验证的小品——浓缩咖啡机（`25 seconds`）：**

```none
First-person POV standing in front of an espresso machine. An empty ceramic mug rests on the drip tray beneath the spout. A glowing "brew" button is visible on the front panel.
```

在不把镜头移开咖啡机的情况下，执行一次分三拍的定时交互：

1.  **`0s-5s`（观察闲置状态）：** 让流稳定下来；淡淡的蒸汽从冲煮头升起，陶瓷杯空置在金属托盘上。
2.  **`5s`（触发状态变化）：** 发送 `"Press the brew button"`（每 `150 ms` 发送 `10×`）。在约 `~1-2s` 内，按钮状态激活，带有金色油脂的深色浓缩咖啡在泵与液体拟音的伴随下注入杯中。
3.  **`12s-25s`（检查并完成）：** 短暂点按 `key_w`（`0.5s`）凑近，发送 `"Reach out and pick up the full mug"`，看着手从滴水托盘上端起装满的杯子，然后调用 `complete()`。

**需要围绕其设计的边界条件：** 如果你把镜头从吧台移开 `90-180 degrees`、持续 `8+ seconds` 再转回来，杯子可能又变回空的，或者冲煮按钮的位置可能发生偏移。请设计短暂的、朝前的交互场景，而不是跨房间的取物任务。

## 限制


| 限制 | 实际会发生什么 | 如何围绕它设计 |
| --- | --- | --- |
| **物体恒存（离屏约 `~8s`）** | 在你身后或视野之外 `8+ seconds` 的物体和建筑，当你回头看时会移动或重置；一致性在超过 `60-90s` 后会下降（会话上限为 `120s`）。 | 设计 `30-60 second` 向前行进的路径或锁定注视的桌面小品，而不是需要折返的迷宫。 |
| **两级控制延迟** | 原生 `WASD` / 方向键 `user_action` 响应时间约为 `~0.2-0.5s`；会话中的 `input` 文本引导需要 `~1-2s`。 | 使用 `WASD` / 方向键进行连续引导，并把 `E` / `Q` / `R` 映射到宏观的世界或物体事件，并带 `2s` 冷却。 |
| **保留的 `user_action` 按键** | `key_e` 和 `space` 存在于 `user_action` 枚举中，但没有经过训练的「交互」或「跳跃」模型语义。 | 在你的客户端中拦截 `E`、`Q`、`R` 或 `Space`，并发送显式的 `input` 文本提示词（每 `150 ms` 发送 `10×`）。 |
| **音频配乐与轰鸣被改写** | 背景音乐类型和窄带轰鸣类词语（`hum`、`rumble`、`synth`）会被剥离或改写。 | 显式提示宽带的物理接触拟音（脚步声、水声、风声、碎石声、玻璃碰撞声）以及带引号的角色台词。 |
| **区域服务延迟与 WebRTC `64 KB` SCTP 上限** | 服务区域为美国、西欧和日本。在北美、西欧和中欧以及东亚以外，`>150 ms` 的 RTT 会增加操控滞后并可能降低帧率；过大的 base64 图像会在 WebRTC 数据通道上失败。 | 对这些区域之外的用户，优先使用步行或导演节奏的世界，并把 `16:9` 的 WebRTC JPEG 种子图像压缩到 `48 KB` 以下。 |
| **安全与复述过滤器** | 真实人脸、公众人物和可识别的品牌 IP 可能会阻止 `world_setup` 或关闭正在进行的会话。 | 使用风格化艺术、原创虚构环境和公共领域的风景画。 |


## 后续步骤

*   在[使用 Genie 4 生成交互世界](/docs/genie)中构建浏览器 WebRTC 或 Python WebSocket 客户端。
*   在 [Genie 4 模型页面](/docs/models/genie-4)查看模型规格。
*   查看 [Genie 4 价格](/docs/pricing#genie-4)和[速率限制](/docs/rate-limits#genie-4)。
