---
title: 机器人概览
description: Gemini Robotics ER 具身推理模型概览：能力、快速开始示例、安全建议、局限与模型端点规格。
updated: 2026-12-11
---

:::note
Gemini Robotics ER 模型处于预览阶段。
:::


**Gemini Robotics ER**（具身推理，embodied reasoning）模型是视觉语言模型
（VLM），让机器人能够感知并与物理世界交互。它们可以解读视觉数据、执行空间与时间推理、
规划多步任务，并编排机器人及工具。

## 模型

Gemini Robotics ER 2 模型是 Gemini Robotics 中最新的模型。
它是我们更新后的推理模型，使机器人能够精确理解其
环境。它专注于具身推理能力，例如
对机器人的智能体化编排（例如使用 VLA）、机器人视频理解
（包括进度理解与成功检测）、仪表读数、
指向和空间推理。

Gemini Robotics ER 2 模型引入了两个模型端点：

*   **`gemini-robotics-er-2-preview`**：标准的 ER 2 模型。基于
    Gemini 3.5 Flash 构建，改进了空间推理、视频时刻定位、
    视频进度分类、多机器人编排和多步
    工具调用。
*   **`gemini-robotics-er-2-streaming-preview`**：使用 [Live API](/docs/live-api/get-started-sdk) 针对实时
    流式输出进行了优化。适用于处理连续音频和视频
    输入的低延迟机器人智能体。

Gemini Robotics ER 1.6 已于
[2026 年 8 月 31 日弃用](/docs/deprecations#robotics-models)。如果你
仍在使用 Gemini Robotics ER 1.6，请在 API 调用中把
`model="gemini-robotics-er-1.6-preview"` 替换为
`model="gemini-robotics-er-2-preview"` 或
`model="gemini-robotics-er-2-streaming-preview"`，即可升级到 Gemini Robotics ER 2。

[在 Google AI Studio 中试用 Gemini Robotics ER 2](https://aistudio.google.com/prompts/new_chat?model=gemini-robotics-er-2-preview)

## 机器人能力

Gemini Robotics ER 支持一系列具身推理能力。
选择一项能力以了解更多：


| 能力 | 说明 | 指南 |
| --- | --- | --- |
| 空间推理 | 指向物体、在视频中跟踪物体、用边界框检测、规划轨迹。 | [空间推理](/docs/robotics-spatial) |
| 智能体化视觉 | 使用代码执行，借助图像处理工具增强其他能力。 | [智能体化视觉](/docs/robotics-agentic) |
| 任务编排 | 结合空间推理与自定义机器人 API，完成长周期任务。 | [任务编排](/docs/robotics-orchestration) |
| 流式输出（仅 Gemini Robotics ER 2 Streaming 端点） | 面向实时机器人智能体的双向流式输出，支持低延迟函数调用。 | [机器人流式输出](/docs/robotics-streaming) |
| 视频进度（仅 Gemini Robotics ER 2） | 从连续视频流中进行时刻定位与进度分类。 | [视频理解](/docs/robotics-video-progress) |


## 准备工作

Gemini Robotics ER 模型可通过 **Gemini Developer
API** 使用。要开始使用，请从
[Google AI Studio](https://aistudio.google.com/apikey) 或
[Google Cloud 控制台](/docs/api-key#cloud-console)创建 [Gemini API 密钥](/docs/api-key)，并
[完成环境设置](/docs/api-key#setup-environment)。

关于密钥类型、安全性以及如何在 Python、
JavaScript 和其他语言中配置密钥的详情，请参阅[使用 Gemini API 密钥](/docs/api-key)。


:::note
通过 Gemini
Developer API 无法直接访问 Cloud Storage URI（`gs://`）。请将图像加载到本地，或使用 [Files API](/docs/files)。
:::


## 快速开始

以下示例在图像中查找物体，并返回它们的归一化二维
坐标与标签。你可以把这个输出直接传给机器人 API 或
VLA 模型，以生成机器人动作。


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

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GenerationConfig;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.ThinkingLevel;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.File;
import com.google.genai.types.UploadFileConfig;
import java.util.List;

Client client = new Client();

String prompt =
    "Point to no more than 10 items in the image. The label returned "
        + "should be an identifying name for the object detected. "
        + "The answer should follow the json format: [{\"point\": <point>, "
        + "\"label\": <label1>}, ...]. The points are in [y, x] format "
        + "normalized to 0-1000.";

File uploadedFile =
    client.files.upload(
        new java.io.File("my-image.png"),
        UploadFileConfig.builder().mimeType("image/png").build());

Content imageContent =
    ImageContent.builder()
        .uri(uploadedFile.uri().orElse(""))
        .mimeType(ImageContentMimeType.of(uploadedFile.mimeType().orElse("image/png")))
        .build();
Content textContent = TextContent.builder().text(prompt).build();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-robotics-er-2-preview"))
        .input(InteractionsInput.ofContent(List.of(imageContent, textContent)))
        .generationConfig(
            GenerationConfig.builder().thinkingLevel(ThinkingLevel.HIGH).build())
        .build();

Interaction imageResponse =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

System.out.println(imageResponse.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    prompt := `Point to no more than 10 items in the image. The label returned
should be an identifying name for the object detected.
The answer should follow the json format: [{"point": <point>,
"label": <label1>}, ...]. The points are in [y, x] format
normalized to 0-1000.`

    uploadedFile, err := client.Files.UploadFromPath(ctx, "my-image.png", &genai.UploadFileConfig{
        MIMEType: "image/png",
    })
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-robotics-er-2-preview"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.ImageContent{
                    URI:      genai.Ptr(uploadedFile.URI),
                    MimeType: genai.Ptr(interactions.ImageMimeTypeImagePng),
                }),
                interactions.NewContent(interactions.TextContent{
                    Text: prompt,
                }),
            }),
            GenerationConfig: &interactions.GenerationConfig{
                ThinkingLevel: interactions.ThinkingLevelHigh.ToPointer(),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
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


**输出**将是一个 JSON 数组，其中包含若干对象，每个对象带有一个 `point`
（归一化的 `[y, x]` 坐标）和一个用于标识该对象的 `label`。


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


**下图**展示了这些点可以如何显示：

![](https://www.gstatic.com/cloud-cms/9520553bf3464dfdca8d4bf4b4da2951.png)

## 工作原理

Gemini Robotics ER 接收图像、视频或音频输入以及自然语言
提示词。它会识别物体、推理场景上下文与空间
关系，并返回坐标或边界框之类的结构化输出。

Gemini Robotics ER 还具备智能体能力：它会把复杂任务拆分为子任务，
并通过调用你的机器人函数或运行生成的代码来执行它们。例如，「把苹果放进碗里」会变成一串定位、抓取和
放置步骤。

关于 Gemini 如何执行工具调用的详情，请参阅[函数调用](/docs/function-calling?example=meeting#how-it-works)。

## 安全

尽管 Gemini Robotics ER 在设计时已考虑安全性，但维护机器人周围的安全环境仍是你的
责任。生成式 AI
模型可能出错，物理机器人也可能造成损坏。要了解更多，
请访问
[Gemini Robotics 安全页面](https://deepmind.google/models/gemini-robotics/safety)。

## 最佳实践

1.  使用平实、自然的语言。像对人说话那样描述你希望机器人做的事。
    如果某个说法不起作用，可以尝试常见的同义词。

2.  优化视觉输入。在发送图像之前，裁剪或放大细小或不清晰的物体。
    光照和低色彩对比度会影响检测效果。

3.  把复杂任务拆分为多个步骤。将每个步骤作为单独的提示词发送，
    让模型保持专注并提高准确率。

4.  对高精度任务多次查询并取结果平均值。这种共识方法
    可以减少空间输出的波动。


## 局限

使用 Gemini Robotics ER 开发时，请考虑以下局限：

*   **API 密钥限制：** Gemini API 不接受来自
    未受限 API 密钥的请求，并会返回 `403 Forbidden` 错误。请在 [AI Studio](https://aistudio.google.com/api-keys) 中为 API
    密钥添加限制以保障安全。
    详情请参阅[保护未受限的 API 密钥](/docs/api-key#secure-unrestricted-keys)。
*   **延迟与性能：** 复杂查询、高分辨率输入或高
    思考级别可能导致处理时间变长。思考级别
    建议使用 medium，以在延迟与性能之间取得良好平衡。
*   **幻觉：** 与所有大语言模型一样，Gemini Robotics ER 模型
    偶尔会「产生幻觉」或提供错误信息，尤其是
    对于含义模糊的提示词或分布外的输入。
*   **对提示词质量的依赖：** 输出质量取决于输入提示词的清晰度。
    请使用具体、组织良好的提示词。
*   **计算成本：** 运行模型（尤其是带视频输入或
    高 `thinking_budget` 时）会消耗计算资源并产生费用。
    更多详情请参阅[思考](/docs/thinking)页面。
*   **输入类型：** 各模式的局限详情请参阅以下主题。
    * [图像输入](/docs/image-understanding#technical-details-image)
    * [视频输入](/docs/video-understanding#supported-formats)
    * [音频输入](/docs/audio#supported-formats)


## 隐私声明

你确认，本文档中提到的模型（下称「机器人
模型」）会利用视频和音频数据来运行，并按照你的指令移动你的
硬件。因此，你可能在运行机器人模型的过程中，使可识别个人的数据（例如语音、
图像和肖像数据，「个人数据」）被机器人
模型收集。如果你选择以收集个人数据的方式运行机器人
模型，你同意不会允许任何可识别个人与机器人
模型交互，或出现在机器人模型周围的区域，除非并直到这些可识别个人已被充分告知
并同意：其个人数据可能会被提供给 Google 并由 Google 使用，详见
[https://aistudio.google.com/docs/terms](/docsterms) 上的 Gemini API 附加服务条款
（下称「条款」），包括依据
其中题为「Google 如何使用你的数据」的一节。你将确保此类
通知允许按照条款所述收集和使用个人数据，
并且你将尽商业上合理的努力，通过人脸模糊等技术，
并在可行的情况下让机器人模型在无可识别个人的区域运行，
以尽量减少个人数据的收集与分发。

## 定价

### Gemini Robotics ER 2 预览版


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级，每 1M token（美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 截至 2026 年 12 月 31 日为 $1.00（文本 / 图像 / 视频 / 音频）。\\ 自 2027 年 1 月 1 日起为 $2.00（文本 / 图像 / 视频 / 音频）。 |
| 输出价格（含思考 token） | 免费 | 截至 2026 年 12 月 31 日为 $5.00。\\ 自 2027 年 1 月 1 日起为 $10.00。 |
| 上下文缓存价格 | 不可用 | 截至 2026 年 12 月 31 日为 $0.10。\\ 自 2027 年 1 月 1 日起为 $0.20。\\ 截至 2026 年 12 月 31 日为 $0.50 / 1,000,000 token 每小时（存储价格）。\\ 自 2027 年 1 月 1 日起为 $1.00 / 1,000,000 token 每小时（存储价格）。 |
| 使用 Google 搜索接地 | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级，每 1M token（美元） |
| --- | --- | --- |
| 输入价格 | 不可用 | 截至 2026 年 12 月 31 日为 $0.50（文本 / 图像 / 视频 / 音频）。\\ 自 2027 年 1 月 1 日起为 $1.00（文本 / 图像 / 视频 / 音频）。 |
| 输出价格（含思考 token） | 不可用 | 截至 2026 年 12 月 31 日为 $2.50。\\ 自 2027 年 1 月 1 日起为 $5.00。 |
| 上下文缓存价格 | 不可用 | 截至 2026 年 12 月 31 日为 $0.05。\\ 自 2027 年 1 月 1 日起为 $0.10。\\ 截至 2026 年 12 月 31 日为 $0.50 / 1,000,000 token 每小时（存储价格）。\\ 自 2027 年 1 月 1 日起为 $1.00 / 1,000,000 token 每小时（存储价格）。 |
| 使用 Google 搜索接地 | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


### Gemini Robotics ER 2 Streaming 预览版


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级，每 1M token（美元） |
| --- | --- | --- |
| 输入价格 | 免费 | 截至 2026 年 12 月 31 日为 $1.00（文本 / 图像 / 视频 / 音频）。\\ 自 2027 年 1 月 1 日起为 $2.00（文本 / 图像 / 视频 / 音频）。 |
| 输出价格 | 免费 | 截至 2026 年 12 月 31 日为 $5.00。\\ 自 2027 年 1 月 1 日起为 $10.00。 |
| 使用 Google 搜索接地 | 不可用 | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)每天 1,500 次请求的限制）。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


[定价](/docs/pricing)页面列出了可用区域和完整的 API 定价。

## 模型端点


:::tabs

@tab 标签

| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-robotics-er-2-preview` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频 **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**计算机使用**](/docs/computer-use) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**使用 Google 地图接地**](/docs/maps-grounding) 支持 [**使用 Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 用量选项 | [**Batch API**](/docs/batch-api) 支持 [**弹性推理**](/docs/flex-inference) 不支持 [**优先级推理**](/docs/priority-inference) 不支持 |
| 版本 | 详情请阅读[模型版本命名模式](/docs/models#model-versions)。预览版：`gemini-robotics-er-2-preview` |
| 最新更新 | 2026 年 7 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-robotics-er-2/) |
| 定价 | 请参阅本页的定价一节。 |

@tab 标签

| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-robotics-er-2-streaming-preview` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频 **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 不支持 [**计算机使用**](/docs/computer-use) 不支持 [**上下文缓存**](/docs/caching) 不支持 [**文件搜索**](/docs/file-search) 不支持 [**函数调用**](/docs/function-calling) 支持 [**使用 Google 地图接地**](/docs/maps-grounding) 不支持 [**使用 Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 支持 [**结构化输出**](/docs/structured-output) 不支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 不支持 |
| 用量选项 | [**Batch API**](/docs/batch-api) 不支持 [**弹性推理**](/docs/flex-inference) 不支持 [**优先级推理**](/docs/priority-inference) 不支持 |
| 版本 | 详情请阅读[模型版本命名模式](/docs/models#model-versions)。预览版：`gemini-robotics-er-2-streaming-preview` |
| 最新更新 | 2026 年 7 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-robotics-er-2/) |
| 定价 | 请参阅本页的定价一节。 |

@tab 标签

| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-robotics-er-1.6-preview` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频 **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 131,072 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**计算机使用**](/docs/computer-use) 支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**使用 Google 地图接地**](/docs/maps-grounding) 支持 [**使用 Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 用量选项 | [**Batch API**](/docs/batch-api) 支持 [**弹性推理**](/docs/flex-inference) 支持 [**优先级推理**](/docs/priority-inference) 支持 |
| 版本 | 详情请阅读[模型版本命名模式](/docs/models#model-versions)。已关停：`gemini-robotics-er-1.6-preview` |
| 最新更新 | 2025 年 12 月 |
| 知识截止日期 | 2025 年 1 月 |

:::


## 后续步骤

*   [空间推理](/docs/robotics-spatial)——指向、跟踪、边界框、轨迹。
*   [智能体能力](/docs/robotics-agentic)——代码执行、仪表读数、图像标注。
*   [任务编排](/docs/robotics-orchestration)——使用自定义机器人 API 完成长周期任务。
*   [带流式输出的机器人](/docs/robotics-streaming)——实时双向流式输出（仅 Gemini Robotics ER 2）。
*   [视频理解](/docs/robotics-video-progress)——时刻定位与进度分类（仅 Gemini Robotics ER 2）。
*   [Gemini Robotics 安全](https://deepmind.google/models/gemini-robotics/safety)
    ——该模型家族背后的安全研究。
