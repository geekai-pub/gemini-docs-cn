---
title: 媒体分辨率
description: 了解 media_resolution 参数如何控制图像、视频、音频和 PDF 的 token 分配，以及各分辨率级别的 token 计数与选用建议。
updated: 2026-12-11
---

`media_resolution` 参数决定为媒体输入分配的 **token 最大数量**，从而控制 Gemini API
如何处理图像、视频、音频和 PDF 文档等媒体输入，让你可以在回答质量、延迟与成本之间取得平衡。视觉输入和文档输入会按照分辨率设置缩放
token 分配，而音频输入在所有分辨率级别下都按固定的每秒速率进行
token 化。有关不同设置、默认值以及它们与 token 的对应关系，请参阅
[Token 计数](/docs/media-resolution#token-counts)一节。

你可以为请求中的单个媒体对象（内容项）配置媒体分辨率（Gemini 4 和 Gemini 3 模型）。

## 按内容项设置媒体分辨率（Gemini 4 和 Gemini 3 模型）

Gemini 4 和 Gemini 3 模型允许你为请求中的单个媒体对象设置媒体分辨率，
从而对 token 用量进行细粒度优化。你可以在单个请求中混用
不同的分辨率级别。例如，为复杂图表使用高分辨率，为简单的上下文图片使用低分辨率。

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

myfile = client.files.upload(file="path/to/image.jpg")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "Describe this image:"},
        {
            "type": "image",
            "uri": myfile.uri,
            "mime_type": myfile.mime_type,
            "resolution": "high"
        }
    ]
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
  const myfile = await ai.files.upload({
    file: "path/to/image.jpg",
    config: { mimeType: "image/jpeg" },
  });

  const interaction = await ai.interactions.create({
    model: "gemini-4-hydrogen",
    input: [
      { type: "text", text: "Describe this image:" },
      {
        type: "image",
        uri: myfile.uri,
        mime_type: myfile.mimeType,
        resolution: "high"
      }
    ],
  });
  console.log(interaction.output_text);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.MediaResolution;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;
import java.util.List;

Client client = new Client();

Content textContent = TextContent.builder().text("Describe the details in this high-resolution image.").build();
Content imageContent =
    ImageContent.builder()
        .uri("gs://cloud-samples-data/generative-ai/image/scones.jpg")
        .mimeType(ImageContentMimeType.IMAGE_JPEG)
        .resolution(MediaResolution.HIGH)
        .build();

List<Content> contents = Arrays.asList(textContent, imageContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

System.out.println(interaction.outputText().orElse(""));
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

    uploadedFile, err := client.Files.UploadFromPath(ctx, "path/to/image.jpg", nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.TextContent{
                    Text: "Describe the details in this high-resolution image.",
                }),
                interactions.NewContent(interactions.ImageContent{
                    URI:        genai.Ptr(uploadedFile.URI),
                    MimeType:   interactions.ImageContentMimeType(uploadedFile.MIMEType).ToPointer(),
                    Resolution: interactions.MediaResolutionHigh.ToPointer(),
                }),
            }),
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

```shell
# First upload the file using the Files API, then use the URI:
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {"type": "text", "text": "Describe this image:"},
      {
        "type": "image",
        "uri": "YOUR_FILE_URI",
        "mime_type": "image/jpeg",
        "resolution": "high"
      }
    ]
  }'
```

:::

## 可用的分辨率取值

Gemini API 为媒体分辨率定义了以下级别：

* `unspecified`：默认设置。该级别的 token 数量在 Gemini 4/3 与更早的 Gemini 模型之间差异很大。
* `low`：更低的 token 数量，处理更快、成本更低，但细节更少。
* `medium`：在细节、成本与延迟之间取得平衡。
* `high`：更高的 token 数量，为模型提供更多细节，但延迟和成本随之增加。
* `ultra_high`（仅限按内容项设置）：最高的 token 数量，适用于[计算机使用](/docs/computer-use)等特定场景。

请注意，`high` 在大多数用例中都能提供最佳性能。

这些级别实际生成的 token 数量取决于**媒体类型**（图像、视频、音频、PDF）和**模型版本**。

## Token 计数

下表按模型系列汇总了各 `media_resolution` 取值和媒体类型的大致 token 计数。

**Gemini 4 和 Gemini 3 模型**

| MediaResolution | 图像 | 视频 | 音频 | PDF |
| :--- | :--- | :--- | :--- | :--- |
| `unspecified`（默认） | 1120 | 70 | 25（每秒） | 560 |
| `low` | 280 | 70 | 25（每秒） | 280 + 原生文本 |
| `medium` | 560 | 70 | 25（每秒） | 560 + 原生文本 |
| `high` | 1120 | 280 | 25（每秒） | 1120 + 原生文本 |
| `ultra_high` | 2240 | 不适用 | 不适用 | 不适用 |

## 选择合适的分辨率

* **默认（`unspecified`）：** 从默认值开始。它针对大多数常见用例在质量、延迟和成本之间做了良好平衡。
* **`low`：** 适用于成本和延迟至上、细粒度细节不太关键的场景。
* **`medium` / `high`：** 当任务需要理解媒体中的复杂细节时，提高分辨率。这通常用于
  复杂的视觉分析、图表阅读或密集的文档理解。
* **`ultra_high`**：仅支持按内容项设置。推荐用于计算机使用等特定场景，
  或测试表明相比 `high` 有明显提升的情况。
* **按内容项控制（Gemini 4 和 Gemini 3）：** 可优化 token 用量。例如，
  在包含多张图片的 prompt 中，为复杂图表使用 `high`，为较简单的上下文图片使用 `low`
  或 `medium`。

**推荐设置**

下表列出了各受支持媒体类型推荐的媒体分辨率设置。

| 媒体类型 | 推荐设置 | 最大 token 数 | 使用建议 |
| :--- | :--- | :--- | :--- |
| **图像** | `high` | 1120 | 推荐用于大多数图像分析任务，以确保最高质量。 |
| **PDF** | `medium` | 560 | 文档理解的最佳选择；质量通常在 `medium` 时即达到饱和。提升到 `high` 很少能改善标准文档的 OCR 结果。 |
| **视频**（通用） | `low`（或 `medium`） | 70（每帧） | **注意：** 对于视频，`low` 和 `medium` 设置会被同等对待（70 个 token），以优化上下文用量。这足以满足大多数动作识别和描述任务。 |
| **视频**（文本较多） | `high` | 280（每帧） | 仅当用例涉及阅读密集文本（OCR）或视频帧中的细微细节时才需要。 |
| **音频** | `unspecified`（默认） | 25（每秒） | 音频在所有受支持的分辨率设置（`unspecified`、`low`、`medium` 和 `high`）下都按每秒 25 个 token 的固定速率进行 token 化。 |

请始终测试并评估不同分辨率设置对应用的影响，以找到质量、延迟和成本之间的最佳权衡。

## 与视频处理模式的关系

对于视频内容，`media_resolution` 控制每帧的 token 预算，而
`processing` 模式控制加载视频中的*哪些*内容。这两个设置
相互独立：你可以在静态处理或智能体视频理解中使用低、中或高分辨率。详情请参阅
[智能体视频理解](/docs/video-understanding#agentic-video-understanding)。

## 版本兼容性摘要

* 为单个内容项设置 `resolution` **在 Gemini 4 和 Gemini 3 模型上受支持**。

## 后续步骤

* 在
  [图像理解](/docs/image-understanding)、
  [视频理解](/docs/video-understanding)、
  [音频理解](/docs/audio)和
  [文档理解](/docs/document-processing)指南中进一步了解 Gemini API 的多模态能力。
