---
title: 机器人空间推理
description: 使用 Gemini Robotics ER 模型完成指向对象、视频跟踪、边界框检测、轨迹生成与多步骤任务规划。
updated: 2026-12-11
---

Gemini Robotics ER 模型可以指向对象、在视频中跟踪它们、用边界框检测它们，并生成运动轨迹。

完整的可运行代码请参见 [Robotics cookbook](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb)。

## 指向对象

以下示例在图像中找到特定对象，并返回其归一化的 `[y, x]` 坐标：


:::tabs

@tab Python

```python
from google import genai

PROMPT = """
          Point to no more than 10 items in the image. The label returned
          should be an identifying name for the object detected.
          The answer should follow the json format: [{"point": <point>,
          "label": <label1>}, ...]. The points are in [y, x] format
          normalized to 0-1000.
        """
client = genai.Client()

uploaded_file = client.files.upload(file="my-image.png")

image_response = client.interactions.create(
    model="gemini-robotics-er-2-preview",
    input=[
        {
            "type": "image",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type
        },
        {"type": "text", "text": PROMPT}
    ],
    generation_config={"thinking_level": "high"},
)

print(image_response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const PROMPT = `
  Point to no more than 10 items in the image. The label returned
  should be an identifying name for the object detected.
  The answer should follow the json format: [{"point": <point>,
  "label": <label1>}, ...]. The points are in [y, x] format
  normalized to 0-1000.
`;
const client = new GoogleGenAI();

const uploadedFile = await client.files.upload({ file: "my-image.png" });

const imageResponse = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    { type: "text", text: PROMPT },
  ],
  generation_config: { thinking_level: "high" },
});

console.log(imageResponse.output_text);
```

@tab REST

```bash
# First, ensure you have the image file locally.
# Encode the image to base64
IMAGE_BASE64=$(base64 -w 0 my-image.png)

curl -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-robotics-er-2-preview",
    "input": {
      "parts": [
        {
          "inlineData": {
            "mimeType": "image/png",
            "data": "'"${IMAGE_BASE64}"'"
          }
        },
        {
          "text": "Point to no more than 10 items in the image. The label returned should be an identifying name for the object detected. The answer should follow the json format: [{\"point\": [y, x], \"label\": <label1>}, ...]. The points are in [y, x] format normalized to 0-1000."
        }
      ]
    },
    "generation_config": {
      "thinking_config": {
        "thinking_level": "high"
      }
    }
  }'
```

:::


**输出**将是一个 JSON 数组，其中包含若干对象，每个对象都有一个 `point`（归一化的 `[y, x]` 坐标）以及标识该对象的 `label`。


:::tabs

@tab JSON

```json
[
  {"point": [376, 508], "label": "small banana"},
  {"point": [287, 609], "label": "larger banana"},
  {"point": [223, 303], "label": "pink starfruit"},
  {"point": [435, 172], "label": "paper bag"},
  {"point": [270, 786], "label": "green plastic bowl"},
  {"point": [488, 775], "label": "metal measuring cup"},
  {"point": [673, 580], "label": "dark blue bowl"},
  {"point": [471, 353], "label": "light blue bowl"},
  {"point": [492, 497], "label": "bread"},
  {"point": [525, 429], "label": "lime"}
]
```

:::


**下图**展示了这些点的显示效果示例：

![机器人机械臂指向桌面上物体的示例](https://www.gstatic.com/cloud-cms/9520553bf3464dfdca8d4bf4b4da2951.png)

## 在视频中跟踪对象

Gemini Robotics ER 2 还可以分析视频帧，以随时间跟踪对象。受支持的视频格式列表请参见[视频输入](/docs/video-understanding#supported-formats)。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="my-video.mp4")

prompt = """
          Point to the red ball in every frame where it appears.
          The answer should follow the json format: [{"point": [y, x],
          "label": <label>}, ...]. The points are in [y, x] format
          normalized to 0-1000. Return one entry per frame that contains
          the object.
        """

image_response = client.interactions.create(
  model="gemini-robotics-er-2-preview",
  input=[
    {
        "type": "video",
        "uri": uploaded_file.uri,
        "mime_type": uploaded_file.mime_type
    },
    {"type": "text", "text": prompt}
  ],
)

print(image_response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

let uploadedFile = await client.files.upload({ file: "my-video.mp4" });
while (uploadedFile.state === "PROCESSING") {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  uploadedFile = await client.files.get({ name: uploadedFile.name });
}
if (uploadedFile.state === "FAILED") {
  throw new Error("Video processing failed.");
}

const prompt = `
  Point to the red ball in every frame where it appears.
  The answer should follow the json format: [{"point": [y, x],
  "label": <label>}, ...]. The points are in [y, x] format
  normalized to 0-1000. Return one entry per frame that contains
  the object.
`;

const imageResponse = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  input: [
    {
      type: "video",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    { type: "text", text: prompt },
  ],
});

console.log(imageResponse.output_text);
```

:::


## 对象检测与边界框

除坐标点之外，你还可以要求模型返回 2D 边界框，为检测到的对象提供更多空间细节。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="my-image.png")

prompt = """
          Detect all objects in this image and return bounding boxes.
          The answer should follow the JSON format:
          [{"label": <label>, "y": <y_min>, "x": <x_min>,
            "y2": <y_max>, "x2": <x_max>}, ...]
          where coordinates are normalized to 0-1000.
        """

image_response = client.interactions.create(
  model="gemini-robotics-er-2-preview",
  input=[
    {
        "type": "image",
        "uri": uploaded_file.uri,
        "mime_type": uploaded_file.mime_type
    },
    {"type": "text", "text": prompt}
  ],
)

print(image_response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

const uploadedFile = await client.files.upload({ file: "my-image.png" });

const prompt = `
  Detect all objects in this image and return bounding boxes.
  The answer should follow the JSON format:
  [{"label": <label>, "y": <y_min>, "x": <x_min>,
    "y2": <y_max>, "x2": <x_max>}, ...]
  where coordinates are normalized to 0-1000.
`;

const imageResponse = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    { type: "text", text: prompt },
  ],
});

console.log(imageResponse.output_text);
```

:::


## 轨迹

Gemini Robotics ER 2 可以生成定义一条轨迹的点序列，用于引导机器人移动。

本示例请求一条把红色钢笔移到收纳盒的轨迹，其中包括对中间路点的估算。为简洁起见，代码中只保留了提示词。


:::tabs

@tab Python

```python
prompt = """
          Generate a trajectory for the robotic arm to pick up the red pen
          and place it in the organizer. Return a list of waypoints as JSON:
          [{"step": <int>, "point": [y, x], "action": <description>}, ...]
          where coordinates are normalized to 0-1000.
        """
```

@tab JavaScript

```javascript
const prompt = `
  Generate a trajectory for the robotic arm to pick up the red pen
  and place it in the organizer. Return a list of waypoints as JSON:
  [{"step": <int>, "point": [y, x], "action": <description>}, ...]
  where coordinates are normalized to 0-1000.
`;
```

:::


## 为笔记本电脑腾出空间

本示例展示 Gemini Robotics ER 如何对空间进行推理。提示词要求模型判断需要移动哪个对象，以便为另一件物品腾出空间。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="path/to/image-with-objects.jpg")

prompt = """
          Point to the object that I need to remove to make room for my laptop
          The answer should follow the JSON format: [{"point": <point>,
          "label": <label1>}, ...]. The points are in [y, x] format normalized to 0-1000.
        """

image_response = client.interactions.create(
  model="gemini-robotics-er-2-preview",
  input=[
    {
        "type": "image",
        "uri": uploaded_file.uri,
        "mime_type": uploaded_file.mime_type
    },
    {"type": "text", "text": prompt}
  ],
)

print(image_response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

const uploadedFile = await client.files.upload({
  file: "path/to/image-with-objects.jpg",
});

const prompt = `
  Point to the object that I need to remove to make room for my laptop
  The answer should follow the JSON format: [{"point": <point>,
  "label": <label1>}, ...]. The points are in [y, x] format normalized to 0-1000.
`;

const imageResponse = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    { type: "text", text: prompt },
  ],
});

console.log(imageResponse.output_text);
```

:::


**响应**中包含一个回答用户问题的对象 2D 坐标，在本例中就是为笔记本电脑腾出空间而应当移动的对象。

```json
[
  {"point": [672, 301], "label": "The object that I need to remove to make room for my laptop"}
]
```

![视频中跟踪对象与边界框的示例](https://www.gstatic.com/cloud-cms/2e93adec0bc100a1db910fd7ea48e758.png)

## 打包午餐

模型还可以为多步骤任务提供指令，并为每个步骤指向相关对象。本示例展示模型如何规划一系列步骤来打包一个午餐袋。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="path/to/image-of-lunch.jpg")

prompt = """
          Explain how to pack the lunch box and lunch bag. Point to each
          object that you refer to. Each point should be in the format:
          [{"point": [y, x], "label": }], where the coordinates are
          normalized between 0-1000.
        """

image_response = client.interactions.create(
  model="gemini-robotics-er-2-preview",
  input=[
    {
        "type": "image",
        "uri": uploaded_file.uri,
        "mime_type": uploaded_file.mime_type
    },
    {"type": "text", "text": prompt}
  ],
)

print(image_response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

const uploadedFile = await client.files.upload({
  file: "path/to/image-of-lunch.jpg",
});

const prompt = `
  Explain how to pack the lunch box and lunch bag. Point to each
  object that you refer to. Each point should be in the format:
  [{"point": [y, x], "label": }], where the coordinates are
  normalized between 0-1000.
`;

const imageResponse = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    { type: "text", text: prompt },
  ],
});

console.log(imageResponse.output_text);
```

:::


**该提示词的响应**是一组基于输入图像分步打包午餐袋的说明。

**输入图像**

![打包午餐任务的轨迹示例](https://www.gstatic.com/cloud-cms/ad80224a995418224640d876f08c5e1e.png)

**模型输出**

```none
Based on the image, here is a plan to pack the lunch box and lunch bag:

1.  **Pack the fruit into the lunch box.** Place the [apple](apple), [banana](banana), [red grapes](red grapes), and [green grapes](green grapes) into the [blue lunch box](blue lunch box).
2.  **Add the spoon to the lunch box.** Put the [blue spoon](blue spoon) inside the lunch box as well.
3.  **Close the lunch box.** Secure the lid on the [blue lunch box](blue lunch box).
4.  **Place the lunch box inside the lunch bag.** Put the closed [blue lunch box](blue lunch box) into the [brown lunch bag](brown lunch bag).
5.  **Pack the remaining items into the lunch bag.** Place the [blue snack bar](blue snack bar) and the [brown snack bar](brown snack bar) into the [brown lunch bag](brown lunch bag).
```

## 下一步

*   [智能体化能力](/docs/robotics-agentic) — 代码执行、仪表读数、图像标注。
*   [任务编排](/docs/robotics-orchestration) — 使用自定义机器人 API 完成长时序任务。
*   [流式机器人](/docs/robotics-streaming) — 实时双向流式传输（仅 Gemini Robotics ER 2）。
*   [视频理解](/docs/robotics-video-progress) — 关键时刻发现与进度分类（仅 Gemini Robotics ER 2）。
