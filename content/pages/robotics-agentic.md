---
title: 机器人智能体视觉
description: Gemini Robotics ER 的代码执行示例：目标检测缩放裁剪、仪表读数、液位测量、电路板读数与图像标注。
updated: 2026-12-11
---

Gemini Robotics ER 模型可以编写并执行 Python 代码来处理
图像，并在作答之前应用逻辑。本页介绍代码执行
示例：带缩放和裁剪的目标检测、仪表读数、液位
测量、电路板读数以及图像标注。

要将这些示例适配到你自己的用例，请把 prompt 文本和
上传的图片文件替换为你自己的内容。你也可以调整 prompt 中要求的 JSON
schema，以匹配你的应用所需的输出结构，或
添加 `system_instruction` 来强制约定输出格式和精度。

如需完整可运行的代码，请参阅
[机器人示例手册（Robotics cookbook）](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb)。

## 思考级别

你可以控制模型的思考级别，以延迟换取准确度。
目标检测这类空间任务在较低的思考级别下表现良好。
计数或重量估算等复杂任务则受益于更高的思考
级别。

以下示例为复杂的计数任务将思考级别设置为 `high`：

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="scene.jpeg")

interaction = client.interactions.create(
    model="gemini-robotics-er-2-preview",
    input=[
        {
            "type": "image",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type
        },
        {"type": "text", "text": "Identify and count all objects on the table."}
    ],
    generation_config={
        "thinking_level": "high"  # Use "minimal" or "low" for faster spatial tasks
    }
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

const uploadedFile = await client.files.upload({ file: "scene.jpeg" });

const interaction = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    { type: "text", text: "Identify and count all objects on the table." },
  ],
  generation_config: {
    thinking_level: "high", // Use "minimal" or "low" for faster spatial tasks
  },
});

console.log(interaction.output_text);
```

:::

[Thinking](/docs/thinking) 页面提供了更多细节。

## 目标检测（缩放与裁剪）

以下示例展示在检测目标并返回边界框时，如何使用代码执行对
图像进行缩放和裁剪以获得更清晰的视图。

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="sorting.jpeg")

prompt = """
Return JSON in the format {label: val, y: val, x: val, y2: val, x2: val} for
the compostable objects in this scene. Please Zoom and crop the image for a
clearer view. Return an annotated image of the final result with the bounding
boxes drawn on it to the API caller as a part of your process.
"""

interaction = client.interactions.create(
    model="gemini-robotics-er-2-preview",
    input=[
        {
            "type": "image",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type
        },
        {"type": "text", "text": prompt}
    ],
    tools=[{"type": "code_execution"}]
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

const uploadedFile = await client.files.upload({ file: "sorting.jpeg" });

const prompt = `
Return JSON in the format {label: val, y: val, x: val, y2: val, x2: val} for
the compostable objects in this scene. Please Zoom and crop the image for a
clearer view. Return an annotated image of the final result with the bounding
boxes drawn on it to the API caller as a part of your process.
`;

const interaction = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    { type: "text", text: prompt },
  ],
  tools: [{ type: "code_execution" }],
});

console.log(interaction.output_text);
```

:::

**模型输出**将与以下 JSON 响应类似：

```json
[
  {"label": "compostable", "y": 256, "x": 482, "y2": 295, "x2": 546},
  {"label": "compostable", "y": 317, "x": 478, "y2": 350, "x2": 542},
  {"label": "compostable", "y": 586, "x": 556, "y2": 668, "x2": 595},
  {"label": "compostable", "y": 463, "x": 669, "y2": 511, "x2": 718},
  {"label": "compostable", "y": 178, "x": 565, "y2": 250, "x2": 609}
]
```

下图展示了模型返回的边界框。

![](https://www.gstatic.com/cloud-cms/47f1db31ee649b09753e1a54748a0155.png)

## 读取模拟仪表并应用逻辑

以下示例演示如何使用模型读取模拟仪表
并执行时间计算。它使用系统指令强制约定 JSON
输出。

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="gauge.jpeg")

interaction = client.interactions.create(
    model="gemini-robotics-er-2-preview",
    system_instruction="Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
    input=[
        {
            "type": "image",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type
        },
        {"type": "text", "text": """Read the current value from this gauge. Then, calculate how long
        it will take at the current rate for the value to reach maximum.
        Reply in JSON: {"current_value": val, "max_value": val,
        "time_to_max_minutes": val}"""}
    ],
    tools=[{"type": "code_execution"}]
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

const uploadedFile = await client.files.upload({ file: "gauge.jpeg" });

const interaction = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  system_instruction:
    "Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    {
      type: "text",
      text: `Read the current value from this gauge. Then, calculate how long
        it will take at the current rate for the value to reach maximum.
        Reply in JSON: {"current_value": val, "max_value": val,
        "time_to_max_minutes": val}`,
    },
  ],
  tools: [{ type: "code_execution" }],
});

console.log(interaction.output_text);
```

:::

## 测量容器中的液体

以下示例演示如何使用代码执行来测量
容器中的液位。

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="fluid.jpeg")

interaction = client.interactions.create(
    model="gemini-robotics-er-2-preview",
    system_instruction="Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
    input=[
        {
            "type": "image",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type
        },
        {"type": "text", "text": """Measure the amount of fluid in the container. Reply in JSON:
        {"fluid_level_ml": val, "container_capacity_ml": val,
        "percentage_full": val}"""}
    ],
    tools=[{"type": "code_execution"}]
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

const uploadedFile = await client.files.upload({ file: "fluid.jpeg" });

const interaction = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  system_instruction:
    "Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    {
      type: "text",
      text: `Measure the amount of fluid in the container. Reply in JSON:
        {"fluid_level_ml": val, "container_capacity_ml": val,
        "percentage_full": val}`,
    },
  ],
  tools: [{ type: "code_execution" }],
});

console.log(interaction.output_text);
```

:::

## 读取电路板上的标记

以下示例演示如何使用代码执行来读取
电路板上的标记。

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="circuit_board.jpeg")

interaction = client.interactions.create(
    model="gemini-robotics-er-2-preview",
    system_instruction="Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
    input=[
        {
            "type": "image",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type
        },
        {"type": "text", "text": """Read all visible component labels and markings on this circuit
        board. Reply in JSON: {"components": [{"label": val,
        "location": [y, x]}]}"""}
    ],
    tools=[{"type": "code_execution"}]
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

const uploadedFile = await client.files.upload({ file: "circuit_board.jpeg" });

const interaction = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  system_instruction:
    "Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    {
      type: "text",
      text: `Read all visible component labels and markings on this circuit
        board. Reply in JSON: {"components": [{"label": val,
        "location": [y, x]}]}`,
    },
  ],
  tools: [{ type: "code_execution" }],
});

console.log(interaction.output_text);
```

:::

![](https://www.gstatic.com/cloud-cms/ff8225012208552392922fd97916c147.png)

## 图像标注

以下示例演示如何使用代码执行来标注
图像（例如绘制处置指引箭头）并返回修改后的
图像。

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

# Load your image
uploaded_file = client.files.upload(file="sorting.jpeg")

prompt = """
Look at this image and return it as an annotated version using arrows of
different colors to represent which items should go in which bins for
disposal. You must return the final image to the API caller.
"""

interaction = client.interactions.create(
    model="gemini-robotics-er-2-preview",
    input=[
        {
            "type": "image",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type
        },
        {"type": "text", "text": prompt}
    ],
    tools=[{"type": "code_execution"}]
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

// Load your image
const uploadedFile = await client.files.upload({ file: "sorting.jpeg" });

const prompt = `
Look at this image and return it as an annotated version using arrows of
different colors to represent which items should go in which bins for
disposal. You must return the final image to the API caller.
`;

const interaction = await client.interactions.create({
  model: "gemini-robotics-er-2-preview",
  input: [
    {
      type: "image",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    { type: "text", text: prompt },
  ],
  tools: [{ type: "code_execution" }],
});

console.log(interaction.output_text);
```

:::

![](https://www.gstatic.com/cloud-cms/d0fa4b3ba6a7af62eb10a2130cee364c.png)

上图为示例输入图像。

模型输出将与以下内容类似：

```none
The annotated image shows the suggested disposal locations for the items on the table:
- **Green bin (Compost/Organic)**: Green chili, red chili, grapes, and cherries.
- **Blue bin (Recycling)**: Yellow crushed can and plastic container.
- **Black bin (Trash)**: Chocolate bar wrapper, Welch's packet, and white tissue.
```

## 后续步骤

*   [任务编排](/docs/robotics-orchestration)——使用自定义机器人 API 的长时程任务。
*   [带流式传输的机器人](/docs/robotics-streaming)——实时双向流式传输（仅限 Gemini Robotics ER 2）。
*   [视频理解](/docs/robotics-video-progress)——时刻定位与进度分类（仅限 Gemini Robotics ER 2）。
