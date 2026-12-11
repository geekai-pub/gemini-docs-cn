---
title: 机器人视频理解
description: 使用 Gemini Robotics ER 2 从连续视频流中进行时刻定位与任务进度分类，并提供 Python 与 JavaScript 示例。
updated: 2026-12-11
---

:::note
视频理解功能需要 Gemini Robotics ER 2
（`gemini-robotics-er-2-preview`）。ER 1.6 不支持该功能。
:::

**Gemini Robotics ER 2** 可以通过两项能力从连续视频流中跟踪任务进度：

*   时刻定位（Moment finding）：识别关键事件发生的精确时间戳。
*   进度分类（Progress classification）：将每段视频归入五个完成度区间之一
    （0–20%、20–40%、40–60%、60–80%、80–100%）。

## 时刻定位

时刻定位会找出关键事件发生的确切视频帧——例如杯子被倒满或绳结被系好的瞬间。
机器人利用这一点来验证成功、排列步骤顺序，并触发纠正动作。

以下示例 prompt 要求模型找出视频中给定任务的完成时刻：

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="task_video.mp4")

prompt = """
At what timestamp (in seconds) does the task reach successful completion?
Return a JSON object: {"completion_time_seconds": <float>}.
If the task is not completed, return {"completion_time_seconds": null}.
"""

interaction = client.interactions.create(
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

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

let uploadedFile = await client.files.upload({ file: "task_video.mp4" });
while (uploadedFile.state === "PROCESSING") {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  uploadedFile = await client.files.get({ name: uploadedFile.name });
}
if (uploadedFile.state === "FAILED") {
  throw new Error("Video processing failed.");
}

const prompt = `
At what timestamp (in seconds) does the task reach successful completion?
Return a JSON object: {"completion_time_seconds": <float>}.
If the task is not completed, return {"completion_time_seconds": null}.
`;

const interaction = await client.interactions.create({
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

console.log(interaction.output_text);
```

:::

![](https://www.gstatic.com/cloud-cms/0d2c507f7f0c9e70b859bd31bf829b9e.png)

上图展示了一段时刻定位视频中的示例帧，模型在其中标出了任务完成的时间戳。

## 进度分类

进度分类会将一段视频归入五个完成度区间之一：
0–20%、20–40%、40–60%、60–80% 或 80–100%。这使机器人具备实时的
情境感知能力，从而可以调整动作或重试失败的步骤，而无需
重新开始整个工作流。

以下示例 prompt 要求模型根据视频对当前进度
级别进行分类：

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="task_video.mp4")

prompt = """
Watch this video and classify the task progress level at the final frame.
Return a JSON object with the progress bracket:
{"progress_level": "0-20" | "20-40" | "40-60" | "60-80" | "80-100"}.
"""

interaction = client.interactions.create(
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

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();

let uploadedFile = await client.files.upload({ file: "task_video.mp4" });
while (uploadedFile.state === "PROCESSING") {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  uploadedFile = await client.files.get({ name: uploadedFile.name });
}
if (uploadedFile.state === "FAILED") {
  throw new Error("Video processing failed.");
}

const prompt = `
Watch this video and classify the task progress level at the final frame.
Return a JSON object with the progress bracket:
{"progress_level": "0-20" | "20-40" | "40-60" | "60-80" | "80-100"}.
`;

const interaction = await client.interactions.create({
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

console.log(interaction.output_text);
```

:::

![](https://www.gstatic.com/cloud-cms/4c93b6e1b473ca3307b8ceeaabef7e63.png)

上图展示了一段进度分类视频中的示例帧，模型在其中给出了进度区间。

## 示例

如需包含多步骤任务跟踪在内的完整可运行示例，请参阅
[机器人示例手册（Robotics cookbook）](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb)。

## 后续步骤

*   [用于机器人的 Live API](/docs/robotics-streaming)——实时的双向流式传输。
*   [任务编排](/docs/robotics-orchestration)——结合空间推理的长时程任务。
*   [Gemini Robotics ER 概览](/docs/robotics-overview)——模型对比与能力介绍。
