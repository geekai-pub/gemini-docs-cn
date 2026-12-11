---
title: 机器人空间推理
description: 用 Gemini Robotics ER 2 指认物体、在视频中跟踪目标、输出边界框并规划运动轨迹。
updated: 2026-12-11
---

空间推理是机器人操作的地基：先知道「东西在哪」，才谈得上「怎么过去、怎么抓」。Gemini Robotics ER 2 提供四类原语——点、跟踪、边界框、轨迹——它们都以**归一化到 0–1000 的 `[y, x]` 坐标**表达，方便直接映射到相机像素或机器人工作空间。以下示例均使用 `gemini-robotics-er-2-preview`。

## 指认物体

关键在于把输出格式写死在提示词里，模型才会稳定返回可解析的 JSON：

```python
PROMPT = """
Point to no more than 10 items in the image. The label returned
should be an identifying name for the object detected.
The answer should follow the json format: [{"point": <point>,
"label": <label1>}, ...]. The points are in [y, x] format
normalized to 0-1000.
"""

response = client.interactions.create(
    model="gemini-robotics-er-2-preview",
    input=[
        {"type": "image", "uri": uploaded_file.uri, "mime_type": uploaded_file.mime_type},
        {"type": "text", "text": PROMPT},
    ],
    generation_config={"thinking_level": "high"},
)
print(response.output_text)
```

返回形如 `[{"point": [376, 508], "label": "small banana"}, {"point": [270, 786], "label": "green plastic bowl"}, ...]`。注意坐标是 `[y, x]` 而不是 `[x, y]`，这是最常见的接入错误来源。

## 视频中的目标跟踪

把输入换成视频，并要求「每帧返回一条」，就能得到跨时间的轨迹点。视频需要先上传并等待转码完成（状态从 `PROCESSING` 变为 `ACTIVE`）：

```python
prompt = """
Point to the red ball in every frame where it appears. Return one
entry per frame as [{"point": [y, x], "label": <label>}, ...],
coordinates normalized to 0-1000.
"""
```

视频格式清单见[视频理解](/docs/video-understanding)。长期运行的产线建议在客户端缓存「上一帧坐标」，用相邻帧连续性做异常值过滤。

## 边界框

需要比点更丰富的空间信息时，可要求返回四角坐标。约定字段为 `y`、`x`（左上）与 `y2`、`x2`（右下），同样归一化到 0–1000：

```python
prompt = """
Detect all objects in this image and return bounding boxes.
The answer should follow the JSON format:
[{"label": <label>, "y": <y_min>, "x": <x_min>,
  "y2": <y_max>, "x2": <x_max>}, ...]
where coordinates are normalized to 0-1000.
"""
```

边界框适合做抓取区域的粗筛或遮挡判断；如果需要精确的抓取点，再对框内区域裁剪一次、二次请求点坐标会更稳。

## 轨迹

轨迹是「点序列 + 动作说明」，用于引导机械臂运动。让模型输出分步的 waypoint 列表：

```python
prompt = """
Generate a trajectory for the robotic arm to pick up the red pen
and place it in the organizer. Return a list of waypoints as JSON:
[{"step": <int>, "point": [y, x], "action": <description>}, ...]
where coordinates are normalized to 0-1000.
"""
```

:::tip
轨迹只是**参考路径**。真实机器人仍需自己做逆运动学、碰撞检测与关节限位检查，不要把模型输出当作可直接执行的控制指令。
:::

## 空间推理示例

除了「找东西」，模型也能回答「该动哪个东西」。下面的提示词要求它指认需要移走的物品：

```text
Point to the object that I need to remove to make room for my laptop
The answer should follow the JSON format: [{"point": <point>,
"label": <label1>}, ...]. The points are in [y, x] format normalized to 0-1000.
```

返回类似 `[{"point": [672, 301], "label": "The object that I need to remove to make room for my laptop"}]`，标签直接复述了推理结论。

多步任务同样可以落到坐标上。让模型边规划边指认，每一步都点名相关物体：

```text
Explain how to pack the lunch box and lunch bag. Point to each
object that you refer to. Each point should be in the format:
[{"point": [y, x], "label": }], where the coordinates are
normalized between 0-1000.
```

典型输出是一份编号步骤说明，每步中出现的物体（苹果、香蕉、蓝色饭盒、棕色午餐袋……）都被包裹成可点击的引用，便于前端高亮或让机器人逐步执行。

## 实用经验

- **坐标永远是 `[y, x]`，范围 0–1000**：先做一次归一化校验再换算像素。
- **先在提示词里给 JSON 模板**：字段名、嵌套结构、单位都写出来，解析成功率最高。
- **小目标先放大、多次采样取共识**：把 ROI 裁剪出来单独请求可明显提升精度；高精度定位任务可重复请求几次，对坐标取平均或中位数。
- **思考等级按任务调**：简单检测用低等级即可，需要计数或复杂关系推理时再调高。

:::cards
- [机器人智能体视觉](/docs/robotics-agentic) — 用代码执行做裁剪、测量与标注。
- [机器人任务编排](/docs/robotics-orchestration) — 把坐标接进机器人 API。
- [机器人视频理解](/docs/robotics-video-progress) — 关键时刻与进度分档。
:::
