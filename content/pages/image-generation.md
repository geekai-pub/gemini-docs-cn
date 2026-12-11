---
title: 图像生成（Nano Banana）
description: 了解 Gemini 的原生图像生成与编辑能力 Nano Banana，包括原生 Alpha 透明、图层分解、对象分割、直接放大和 8K 分辨率输出。
updated: 2026-12-11
---

[Try in Google AI Studio](https://aistudio.google.com)

**Nano Banana** 是 Gemini 原生图像生成能力的名称。
Gemini 可以通过文本、图像、视频或其组合，以对话方式生成和处理
图像。这让你能够以前所未有的控制力创作、编辑和
迭代视觉内容。

## 模型选择

Nano Banana 指 Gemini API 中提供的以下模型：

* **Nano Banana 3**：[Gemini Nano Banana 3](/docs/models/gemini-nano-banana-3)
  模型（`gemini-nano-banana-3`）。最新的高效图像生成
  与编辑模型。它在 1K、2K、4K 和 8K 分辨率下新增了原生 Alpha 透明、图层分解、
  对象分割和可提示的密集视觉感知，以及可配置的视觉思考和 Google 搜索接地。

* **Nano Banana 2.1**：[Gemini Nano Banana 2.1](/docs/models/gemini-nano-banana-2.1)
  模型（`gemini-nano-banana-2.1`）。Nano Banana 2 的更新版本，用于
  高效图像生成和对话式编辑。它仍然提供 Flash 级的速度和成本效率、
  强大的视觉质量、文本渲染、多轮一致性和 Google 搜索接地，覆盖
  1K、2K 和 4K 分辨率。

* **Nano Banana 2 Lite**：[Gemini 3.1 Flash Lite Image](/docs/models/gemini-3.1-flash-lite-image)
  模型（`gemini-3.1-flash-lite-image`）。最快、最便宜的 Gemini 图像
  模型，专为速度和成本是首要约束的高吞吐场景而打造。未针对多个参考
  输入或多轮顺序编辑进行优化。

* **Nano Banana 2**：[Gemini 3.1 Flash Image](/docs/models/gemini-3.1-flash-image)
  模型（`gemini-3.1-flash-image`）。上一代的高效
  主力模型，针对速度、4K 生成和多参考
  图像一致性进行了优化。新项目请使用 Nano Banana 3。

* **Nano Banana Pro**：[Gemini 3 Pro Image](/docs/models/gemini-3-pro-image) 模型
  （`gemini-3-pro-image`）。复杂视觉任务的高级之选，
  利用高级推理（“思考”）来遵循复杂指令、
  保持品牌一致性并渲染高保真文本。

* **Nano Banana**：[Gemini 2.5 Flash Image](/docs/models/gemini-2.5-flash-image) 模型
  （`gemini-2.5-flash-image`）。Nano Banana 系列的旧版模型。推荐的
  迁移路径是 Nano Banana 2 Lite，以获得更高质量、更快速度
  和更低价格。

所有生成的图像都包含 [SynthID 水印](https://deepmind.google/technologies/synthid/)。

## 图像生成（文本到图像）

:::tabs

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
)

with open("generated_image.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {

  const ai = new GoogleGenAI({});

  const prompt =
    "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme";

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: prompt,
  });
  const generatedImage = interaction.output_image;
  if (generatedImage) {
    if (generatedImage && generatedImage.data) {
    const buffer = Buffer.from(generatedImage.data, "base64");
    fs.writeFileSync("gemini-native-image.png", buffer);
  }
    console.log("Image saved as gemini-native-image.png");
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.outputImage().isPresent()
    && interaction.outputImage().get().data().isPresent()) {
  byte[] imageBytes =
      Base64.getDecoder().decode(interaction.outputImage().get().data().get());
  Files.write(Paths.get("generated_image.png"), imageBytes);
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "log"
    "os"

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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput("Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
        imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
        if err != nil {
            log.Fatal(err)
        }
        if err := os.WriteFile("generated_image.png", imageBytes, 0644); err != nil {
            log.Fatal(err)
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": [
      {"type": "text", "text": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"}
    ]
  }'
```

@tab CLI

```bash
gemini-api image "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme" \
  --out generated_image.png
```

:::

**生成的图像数据**可通过 `interaction.output_image`
属性获取，它返回最后一个生成的图像块。

:::note
注意：对于复杂的、交错排列的文本和图像输出（例如
包含插图的故事），便捷属性无法捕获所有部分。
你必须改为手动遍历各个步骤——参见
[交错的文本和图像](/docs/image-generation#interleaved-output) 中的示例。
:::

## 图像编辑（文本和图像到图像）

**提醒**：请确保你对上传的任何图像拥有必要的权利。
不要生成侵犯他人权利的内容，包括具有欺骗、骚扰或伤害性的视频或
图像。你对此生成式 AI 服务的使用受我们的 [禁止使用政策](https://policies.google.com/terms/generative-ai/use-policy) 约束。

提供一张图像，并使用文本提示词来添加、删除或修改元素、
更改风格或调整色彩分级。

以下示例演示如何上传经过 `base64` 编码的图像。
有关多张图像、更大的负载以及受支持的 MIME 类型，请查看 [图像
理解](/docs/image-understanding) 页面。

:::tabs

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

with open("/path/to/cat_image.png", "rb") as f:
    image_bytes = f.read()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {
          "type": "text",
          "text": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"
        },
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/png"
        }
    ],
)

with open("generated_image.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {

  const ai = new GoogleGenAI({});

  const imagePath = "path/to/cat_image.png";
  const imageData = fs.readFileSync(imagePath);
  const base64Image = imageData.toString("base64");

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "text", text: "Create a picture of my cat eating a nano-banana in a" +
              "fancy restaurant under the Gemini constellation" },
      {
        type: "image",
        mime_type: "image/png",
        data: base64Image
      },
    ],
  });
  const generatedImage = interaction.output_image;
  if (generatedImage) {
    if (generatedImage && generatedImage.data) {
    const buffer = Buffer.from(generatedImage.data, "base64");
    fs.writeFileSync("gemini-native-image.png", buffer);
  }
    console.log("Image saved as gemini-native-image.png");
  }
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
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] inputBytes = Files.readAllBytes(Paths.get("/path/to/cat_image.png"));
String base64Image = Base64.getEncoder().encodeToString(inputBytes);

Content textContent =
    TextContent.builder()
        .text("Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme")
        .build();
Content imageContent =
    ImageContent.builder()
        .data(base64Image)
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();

List<Content> contents = Arrays.asList(textContent, imageContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.outputImage().isPresent()
    && interaction.outputImage().get().data().isPresent()) {
  byte[] outputBytes =
      Base64.getDecoder().decode(interaction.outputImage().get().data().get());
  Files.write(Paths.get("generated_image.png"), outputBytes);
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "log"
    "os"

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

    inputBytes, err := os.ReadFile("/path/to/cat_image.png")
    if err != nil {
        log.Fatal(err)
    }
    base64Image := base64.StdEncoding.EncodeToString(inputBytes)

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.TextContent{
                    Text: "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
                }),
                interactions.NewContent(interactions.ImageContent{
                    Data:     genai.Ptr(base64Image),
                    MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
                }),
            }),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
        outputBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
        if err != nil {
            log.Fatal(err)
        }
        if err := os.WriteFile("generated_image.png", outputBytes, 0644); err != nil {
            log.Fatal(err)
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -H "Api-Revision: 2026-05-20" \
    -d "{
      \"model\": \"gemini-nano-banana-3\",
      \"input\": [
        {\"type\": \"text\", \"text\": \"Create a picture of my cat eating a nano-banana in a fancy restaurant under the Gemini constellation\"},
        {
          \"type\": \"image\",
          \"mime_type\": \"image/jpeg\",
          \"data\": \"[BASE64_IMAGE_DATA]\"
        }
      ]
    }"
```

@tab CLI

```bash
gemini-api image "Create a picture of my cat eating a nano-banana in a fancy restaurant under the Gemini constellation" \
  -i /path/to/cat_image.png \
  --out generated_image.png
```

:::

### 多轮图像编辑

以对话方式持续生成和编辑图像。多轮
对话是迭代图像时推荐的方式。以下
示例展示了一个用于生成关于光合作用图表的提示词。

:::tabs

@tab Python

```python
from google import genai
import base64

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader.",
    tools=[{"type": "google_search"}],
)

with open("photosynthesis.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({});

async function main() {
  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader.",
    tools: [{"type": "google_search"}],
  });

  const generatedImage = interaction.output_image;
  if (generatedImage) {
    if (generatedImage && generatedImage.data) {
    const buffer = Buffer.from(generatedImage.data, "base64");
    fs.writeFileSync("photosynthesis.png", buffer);
  }
    console.log("Image saved as photosynthesis.png");
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader."))
        .tools(Arrays.asList(new GoogleSearch()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.outputImage().isPresent()
    && interaction.outputImage().get().data().isPresent()) {
  byte[] imageBytes =
      Base64.getDecoder().decode(interaction.outputImage().get().data().get());
  Files.write(Paths.get("photosynthesis.png"), imageBytes);
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "log"
    "os"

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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput(`Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the "ingredients" (sunlight, water, CO2) and the "finished dish" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader.`),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.GoogleSearch{}),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
        imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
        if err != nil {
            log.Fatal(err)
        }
        if err := os.WriteFile("photosynthesis.png", imageBytes, 0644); err != nil {
            log.Fatal(err)
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": [
      {"type": "text", "text": "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plants favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids cookbook, suitable for a 4th grader."}
    ],
    "tools": [{"type": "google_search"}]
  }'
```

@tab CLI

```bash
ID=$(gemini-api image "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader." \
  --body '{"tools":[{"type":"google_search"}]}' \
  --out photosynthesis.png \
  --jq '.response_id')
```

:::

![AI 生成的光合作用图表](https://www.gstatic.com/cloud-cms/bb7eae3c8034fd8aded280176d387543.png)然后，你可以使用 `previous_interaction_id` 将
图表上的语言更改为西班牙语。

:::tabs

@tab Python

```python
interaction_2 = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Update this infographic to be in Spanish. Do not change any other elements of the image.",
    previous_interaction_id=interaction.id,
    response_format={
        "type": "image",
        "mime_type": "image/jpeg",
        "aspect_ratio": "16:9",
        "image_size": "2K"
    },
)

generated_image = interaction_2.output_image
if generated_image:
    with open("photosynthesis_spanish.png", "wb") as f:
        f.write(base64.b64decode(generated_image.data))
```

@tab JavaScript

```javascript
const interaction2 = await ai.interactions.create({
  model: "gemini-nano-banana-3",
  input: "Update this infographic to be in Spanish. Do not change any other elements of the image.",
  previous_interaction_id: interaction.id,
  response_format: {
    type: "image",
    mime_type: "image/jpeg",
    aspect_ratio: "16:9",
    image_size: "2K"
  },
});

const generatedImage = interaction2.output_image;
if (generatedImage) {
  if (generatedImage && generatedImage.data) {
    const buffer = Buffer.from(generatedImage.data, "base64");
    fs.writeFileSync("photosynthesis_spanish.png", buffer);
  }
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
import com.google.genai.gaos.models.interactions.ImageResponseFormatImageSize;
import com.google.genai.gaos.models.interactions.ImageResponseFormatMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;

Client client = new Client();

CreateModelInteraction turn1Params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food."))
        .tools(Arrays.asList(new GoogleSearch()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(turn1Params)).interaction().get();

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        ResponseFormat.of(
            ImageResponseFormat.builder()
                .mimeType(ImageResponseFormatMimeType.IMAGE_JPEG)
                .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                .imageSize(ImageResponseFormatImageSize.TWO_K)
                .build()));

CreateModelInteraction turn2Params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "Update this infographic to be in Spanish. Do not change any other elements of the image."))
        .previousInteractionId(interaction.id().orElse(""))
        .responseFormat(format)
        .build();

Interaction interaction2 =
    client.interactions.create(CreateInteractionRequestBody.of(turn2Params)).interaction().get();

if (interaction2.outputImage().isPresent()
    && interaction2.outputImage().get().data().isPresent()) {
  byte[] imageBytes =
      Base64.getDecoder().decode(interaction2.outputImage().get().data().get());
  Files.write(Paths.get("photosynthesis_spanish.png"), imageBytes);
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "log"
    "os"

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

    res1, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput("Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food."),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.GoogleSearch{}),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    format := interactions.NewCreateModelInteractionResponseFormat(
        interactions.NewResponseFormat(interactions.ImageResponseFormat{
            MimeType:    interactions.ImageResponseFormatMimeTypeImageJpeg.ToPointer(),
            AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
            ImageSize:   interactions.ImageResponseFormatImageSizeTwoK.ToPointer(),
        }),
    )

    res2, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:                 interactions.Model("gemini-nano-banana-3"),
            Input:                 interactions.NewInteractionsInput("Update this infographic to be in Spanish. Do not change any other elements of the image."),
            PreviousInteractionID: res1.Interaction.ID,
            ResponseFormat:        genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res2.Interaction.OutputImage != nil && res2.Interaction.OutputImage.Data != nil {
        imageBytes, err := base64.StdEncoding.DecodeString(*res2.Interaction.OutputImage.Data)
        if err != nil {
            log.Fatal(err)
        }
        if err := os.WriteFile("photosynthesis_spanish.png", imageBytes, 0644); err != nil {
            log.Fatal(err)
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "Update this infographic to be in Spanish. Do not change any other elements of the image.",
    "previous_interaction_id": "[PREVIOUS_INTERACTION_ID]",
    "response_format": {
      "type": "image",
      "mime_type": "image/jpeg",
      "aspect_ratio": "16:9",
      "image_size": "2K"
    }
  }'
```

@tab CLI

```bash
gemini-api image "Update this infographic to be in Spanish. Do not change any other elements of the image." \
  --previous-interaction-id "$ID" \
  --output-mime-type image/jpeg \
  --aspect-ratio 16:9 \
  --image-size 2K \
  --out photosynthesis_spanish.jpg
```

:::

![AI 生成的光合作用西班牙语图表](https://www.gstatic.com/cloud-cms/b435b5da9f72aebf268a1d821a46bd3a.png)## Nano Banana 的功能

Nano Banana 模型提供原生图像生成和编辑。Gemini Nano
Banana 3、Gemini Nano Banana 2.1 和 Gemini 3.1 Flash Image 针对
速度和高用量场景进行了优化，而 Gemini 3 Pro Image 则针对
专业素材生产进行了优化。
它们专为多轮创建和修改任务而设计，将视觉
推理与对输出格式和构图的精细控制相结合。

- **原生 Alpha 透明**：在 Gemini Nano Banana 3 上生成真正的 RGBA PNG 素材，并在编辑现有透明 PNG 时保留 Alpha 通道。参见 [原生 Alpha 透明](/docs/image-generation#native-alpha-transparency)。

- **图层分解**：在 Gemini Nano Banana 3 上，通过一次请求将图像拆分为 3 到 6 个全画布栅格 PNG 图层，将修补后的背景与透明前景元素分开。参见 [图层分解](/docs/image-generation#layer-decomposition)。

- **对象分割**：在 Gemini Nano Banana 3 上将一个或多个对象隔离到透明 RGBA PNG 上，并可选用视觉标记处理拥挤场景。参见 [对象分割](/docs/image-generation#object-segmentation)。

- **可提示的密集视觉感知**：在 Gemini Nano Banana 3 上生成像素对齐的 RGB 图，用于分割、单目度量深度和 3D 表面法线，并可依据自然语言进行引导。参见 [可提示的密集视觉感知](/docs/image-generation#promptable-dense-visual-perception)。

- **直接放大**：在 Gemini Nano Banana 3 上将 1 到 14 张图像（或前一轮的图像）放大到 2K、4K 或 8K，同时保留构图和宽高比。参见 [直接放大](/docs/image-generation#direct-upsampling)。

- **分层 SVG 生成**：在 Gemini Nano Banana 3 上生成自包含、可编辑的分层 SVG（`image/svg+xml`），并附带一张扁平化 PNG 预览图。参见 [分层 SVG 生成](/docs/image-generation#svg-layering)。

- **基于硬掩膜的编辑**：在 Gemini Nano Banana 3 上将编辑限制在二值 PNG 掩膜的白色像素内，同时保持未掩膜像素不变。参见 [基于硬掩膜的编辑](/docs/image-generation#hard-mask-editing)。

- **高分辨率输出**：Nano Banana 系列模型内置了 1K、2K 和 4K 视觉内容的生成能力。

  - **Gemini Nano Banana 3** 新增 8K 分辨率输出。
  - **Gemini 3.1 Flash Image** 新增更小的 512px（0.5K）分辨率（Gemini Nano Banana 3 或 Gemini Nano Banana 2.1 不支持）。

- **高级文本渲染**：为信息图表、菜单、示意图和营销素材生成清晰易读、风格化的文本。

- **使用 Google 搜索接地**：将 Google 搜索作为工具来核实事实，并基于实时数据生成图像（例如当前天气图、股票图表或近期事件）。

  - **Gemini Nano Banana 3、Gemini Nano Banana 2.1 和 Gemini 3.1 Flash Image** 在网页搜索之外新增了 Google 图片搜索接地。

- **思考模式**：为复杂提示词使用推理过程（“思考”）。模型会生成中间的“思考图像”（可在后端看到且不计费）来优化构图，然后再产出最终输出。

- **最多 14 张参考图像**：混合最多 14 张参考图像来生成最终图像。

- **新的宽高比**：Gemini Nano Banana 3、Gemini Nano Banana 2.1 和 Gemini 3.1 Flash Image 新增 1:4、4:1、1:8 和 8:1 [宽高比](/docs/image-generation#aspect-ratios-and-image-size)。

### 原生 Alpha 透明

仅在 Gemini Nano Banana 3（`gemini-nano-banana-3`）上可用，在使用
`v1beta` API 版本时（Python 中为 `http_options={"api_version": "v1beta"}`，
JavaScript 中为 `{ httpOptions: { apiVersion: "v1beta" } }`），使用
`response_format.background`（搭配 `"type": "image"`）可生成带 Alpha 通道的真正 RGBA PNG
图像、强制使用不透明背景，或让模型
根据你的提示词和输入图像自行选择。

下表展示了 `response_format.background` 如何与
`response_format.mime_type` 交互：

| `response_format.background` | 行为 | 默认 MIME 类型（未设置 `mime_type` 时） | 允许的 `response_format.mime_type` |
| :--- | :--- | :--- | :--- |
| `"auto"`（默认） | 根据提示词和输入的 Alpha 通道选择透明或不透明背景 | `image/png`（透明）或 `image/jpeg`（不透明） | `"image/png"`、`"image/jpeg"` 或不设置 |
| `"transparent"` | 强制使用透明 RGBA PNG 背景 | `image/png` | `"image/png"` 或不设置（`"image/jpeg"` 会返回 `400 INVALID_ARGUMENT`） |
| `"opaque"` | 强制使用不透明背景，即使是在编辑 RGBA 输入时 | `image/jpeg` | `"image/png"`、`"image/jpeg"` 或不设置 |

#### 生成透明 RGBA 素材

在 `response_format` 中传入 `"type": "image"` 和 `"background": "transparent"`。
将 `mime_type` 设为 `"image/png"` 是可选的。当 `background` 为
`"transparent"` 且省略 `mime_type` 时，API 会默认使用 `image/png`。

:::tabs

@tab Python

```python
from google import genai
import base64

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="A brass steampunk compass game icon with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow.",
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "aspect_ratio": "1:1",
        "image_size": "2K",
    },
)

with open("compass_icon.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "A brass steampunk compass game icon with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow.",
    response_format: {
      type: "image",
      background: "transparent",
      mime_type: "image/png",
      aspect_ratio: "1:1",
      image_size: "2K",
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, "base64");
    fs.writeFileSync("compass_icon.png", buffer);
  }
}

await main();
```

@tab REST

```bash
curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": [{
      "type": "text",
      "text": "A brass steampunk compass game icon with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow."
    }],
    "response_format": {
      "type": "image",
      "background": "transparent",
      "mime_type": "image/png",
      "aspect_ratio": "1:1",
      "image_size": "2K"
    }
  }' -o compass_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  compass_resp.json | base64 -d > compass_icon.png
```

:::

#### 编辑现有的透明 PNG

当你在 `input` 中传入 RGBA PNG 时，Gemini Nano Banana 3 会在材质、颜色、光照和风格编辑过程中
保留 Alpha 通道。要保持透明
输出，请设置 `"background": "transparent"`。要将素材放置到新的场景
背景上，请设置 `"background": "opaque"`。

要迭代早期交互中的素材而无需重新上传
图像，请在 `previous_interaction_id` 中传入之前的交互 ID。

:::tabs

@tab Python

```python
from google import genai
import base64

client = genai.Client(http_options={"api_version": "v1beta"})

with open("compass_icon.png", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": image_b64},
        {
            "type": "text",
            "text": "Turn the brass into weathered verdigris copper. Keep the original silhouette and transparency intact.",
        },
    ],
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

with open("compass_verdigris.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))

# For stateful follow-up edits, pass previous_interaction_id instead of re-uploading bytes:
# followup = client.interactions.create(
#     model="gemini-nano-banana-3",
#     previous_interaction_id=interaction.id,
#     input="Add subtle gold rivets around the bezel while keeping the transparent background.",
#     response_format={"type": "image", "background": "transparent", "mime_type": "image/png", "image_size": "2K"},
# )
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const imageB64 = fs.readFileSync("compass_icon.png", { encoding: "base64" });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/png", data: imageB64 },
      {
        type: "text",
        text: "Turn the brass into weathered verdigris copper. Keep the original silhouette and transparency intact.",
      },
    ],
    response_format: {
      type: "image",
      background: "transparent",
      mime_type: "image/png",
      image_size: "2K",
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, "base64");
    fs.writeFileSync("compass_verdigris.png", buffer);
  }

  // For stateful follow-up edits, pass previous_interaction_id instead of re-uploading bytes:
  // const followup = await ai.interactions.create({
  //   model: "gemini-nano-banana-3",
  //   previous_interaction_id: interaction.id,
  //   input: "Add subtle gold rivets around the bezel while keeping the transparent background.",
  //   response_format: { type: "image", background: "transparent", mime_type: "image/png", image_size: "2K" },
  // });
}

await main();
```

@tab REST

```bash
base64 < compass_icon.png | tr -d '\n' > compass.b64

jq -n --rawfile img compass.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/png", data: $img},
    {type: "text", text: "Turn the brass into weathered verdigris copper. Keep the original silhouette and transparency intact."}
  ],
  response_format: {
    type: "image",
    background: "transparent",
    mime_type: "image/png",
    image_size: "2K"
  }
}' > edit_transparent_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @edit_transparent_req.json \
  -o edit_transparent_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  edit_transparent_resp.json | base64 -d > compass_verdigris.png
```

:::

![左侧为棋盘格背景上生成的透明 RGBA 蒸汽朋克指南针图标，右侧为编辑成风化的铜绿效果、轮廓和 Alpha 通道保持不变](https://www.gstatic.com/cloud-cms/904b8b223cfa08cd127ebe4f23b1f97f.png)#### Alpha 透明的提示技巧

提示词中相互冲突的背景线索会降低边缘质量，即使你
设置了 `"background": "transparent"`：

* **避免提及 `"checkerboard"`：** 模型可能会把灰白
  方格画进 RGB 像素中。
* **避免使用 `"white background"`、`"black background"` 或 `"solid background"`：**
  混合的指令会在轮廓边缘留下浅色或深色毛边，即使
  对于浅色主体也是如此。相反，只描述主体并省略
  背景描述（或在配置中设置了 `"background": "transparent"` 时
  写 `"isolated on a transparent background"`）。
* **为玻璃、烟雾和柔和阴影描述部分 Alpha：** 同时指定
  材质及其 Alpha 行为（例如，`"a crystal goblet,
  semi-transparent in the alpha channel"`）。Alpha 存储的是覆盖率而非
  折射，因此请将半透明素材合成到光照
  匹配的背景上。
* **将 `alpha < 16` 的像素阈值化为空：** 空白区域可能包含 Alpha 值介于 `1` 和 `5` 之间的
  微量像素。在计算紧凑边界
  框或切分精灵图时，请将 `alpha < 16` 视为空。
* **检查最小和最大 Alpha 值：** 不透明的 PNG 仍可能以 RGBA
  模式存储，且每个 Alpha 像素都是 `255`。请检查最小和最大 Alpha
  范围，而不是仅检查 PNG 颜色模式。

### 图层分解

仅在 Gemini Nano Banana 3（`gemini-nano-banana-3`）上并于 `v1beta` 上可用，
图层分解会在单次请求中将输入图像拆分为 3 到 6 个全画布栅格 PNG
图层：

* **图层 0（返回的第一张图像）：** 移除了前景
  主体并完成填补的修补背景。
* **图层 1 到 N：** 每个前景主体、道具或图形元素都被隔离在
  全画布透明 RGBA PNG 上，并保持其原始画布位置和
  缩放比例。

将图层 0 放在底部，图层 1 到 N 叠在其上，即可重建场景、
制作视差动画图层，或编辑单个元素而不影响图像的其余
部分。

:::warning
进行图层分解时，请省略 `response_format.background` 或将其设为
`"auto"`。设置 `"background": "transparent"` 会强制每张
返回的图像都透明，包括基础背景图层。请将
`response_format.mime_type` 设为 `"image/png"`，以便图层 0 也以 PNG
而不是 JPEG 返回。复杂的多层拆分可能需要数分钟，因此请将
客户端超时设置为 300 秒或更长。
:::

#### 将海报或图形版式分解

将源图像传入 `input`，在 `response_format` 中匹配其 `aspect_ratio`，
显式命名每个图层，并使用 `"high"` 思考以确保严格的空间
对齐。响应会在 `model_output` 步骤中返回多个 `"type": "image"` 块，
因此请遍历 `steps`，按 z 顺序保存 `layer_0.png` 到
`layer_3.png`。

:::tabs

@tab Python

```python
from google import genai
import base64

client = genai.Client(http_options={"api_version": "v1beta"})

with open("poster.png", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": image_b64},
        {
            "type": "text",
            "text": (
                "Decompose this image into 4 separate full-canvas registered layers, "
                "keeping every element at its EXACT original pixel coordinates and scale "
                "(do not re-center, enlarge, or crop any layer): "
                "(1) the clean, fully inpainted background with all foreground subjects and text removed, "
                "(2) the vermilion torii gate isolated at its exact original position and size on a transparent background, "
                "(3) the calico cat and stone lantern isolated at their exact original position and size on a transparent background, and "
                "(4) the 'KYOTO' title lettering isolated at its exact original position and size on a transparent background."
            ),
        },
    ],
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "aspect_ratio": "3:4",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

layer_index = 0
for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "image":
                with open(f"layer_{layer_index}.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
                layer_index += 1
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const imageB64 = fs.readFileSync("poster.png", { encoding: "base64" });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/png", data: imageB64 },
      {
        type: "text",
        text:
          "Decompose this image into 4 separate full-canvas registered layers, " +
          "keeping every element at its EXACT original pixel coordinates and scale " +
          "(do not re-center, enlarge, or crop any layer): " +
          "(1) the clean, fully inpainted background with all foreground subjects and text removed, " +
          "(2) the vermilion torii gate isolated at its exact original position and size on a transparent background, " +
          "(3) the calico cat and stone lantern isolated at their exact original position and size on a transparent background, and " +
          "(4) the 'KYOTO' title lettering isolated at its exact original position and size on a transparent background.",
      },
    ],
    generation_config: { thinking_level: "high" },
    response_format: {
      type: "image",
      aspect_ratio: "3:4",
      mime_type: "image/png",
      image_size: "2K",
    },
  });

  let layerIndex = 0;
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "image" && contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync(`layer_${layerIndex}.png`, buffer);
          layerIndex++;
        }
      }
    }
  }
}

await main();
```

@tab REST

```bash
base64 < poster.png | tr -d '\n' > poster.b64

jq -n --rawfile img poster.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/png", data: $img},
    {type: "text", text: "Decompose this image into 4 separate full-canvas registered layers, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer): (1) the clean, fully inpainted background with all foreground subjects and text removed, (2) the vermilion torii gate isolated at its exact original position and size on a transparent background, (3) the calico cat and stone lantern isolated at their exact original position and size on a transparent background, and (4) the '\''KYOTO'\'' title lettering isolated at its exact original position and size on a transparent background."}
  ],
  generation_config: {
    thinking_level: "high"
  },
  response_format: {
    type: "image",
    aspect_ratio: "3:4",
    mime_type: "image/png",
    image_size: "2K"
  }
}' > decompose_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @decompose_req.json \
  -o decompose_resp.json

# Save each layer in z-order (layer_0.png = opaque background)
i=0
jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "image") | .data' \
  decompose_resp.json | while read -r b64; do
  printf '%s' "$b64" | base64 -d > "layer_${i}.png"
  i=$((i + 1))
done
```

:::

![京都旅游海报被分解为 4 个全画布 PNG 图层：图层 0 为修补后的不透明 RGB 背景，图层 1 为透明 RGBA 鸟居中景，图层 2 为透明 RGBA 坐姿猫咪前景，图层 3 为透明 RGBA 标题文字和边框](https://www.gstatic.com/cloud-cms/80f33f80eeab4e7f540b0c0d1b141a59.png)#### 将产品或影棚场景分解

对于产品摄影或电商场景，将主产品和道具拆分
到各自独立的透明 RGBA 图层上，这样你就能更换背景或制作
视差动画效果，而无需重新渲染产品。对于较简单的三图层影棚场景，使用 `"medium"` 思考并设置
`"2K"` 可加快周转。

:::tabs

@tab Python

```python
from google import genai
import base64

client = genai.Client(http_options={"api_version": "v1beta"})

with open("product_scene.png", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": image_b64},
        {
            "type": "text",
            "text": (
                "Decompose this studio photo into 3 separate full-canvas registered layers, "
                "keeping every element at its exact original pixel coordinates and scale "
                "(do not re-center, enlarge, or crop any layer): "
                "(1) the clean, fully inpainted studio tabletop and backdrop with the mug and eucalyptus removed, "
                "(2) the ceramic coffee mug with its soft contact shadow isolated on a transparent background, and "
                "(3) the foreground eucalyptus sprig prop isolated on a transparent background."
            ),
        },
    ],
    generation_config={"thinking_level": "medium"},
    response_format={
        "type": "image",
        "aspect_ratio": "1:1",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

layer_index = 0
for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "image":
                with open(f"layer_{layer_index}.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
                layer_index += 1
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const imageB64 = fs.readFileSync("product_scene.png", { encoding: "base64" });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/png", data: imageB64 },
      {
        type: "text",
        text:
          "Decompose this studio photo into 3 separate full-canvas registered layers, " +
          "keeping every element at its exact original pixel coordinates and scale " +
          "(do not re-center, enlarge, or crop any layer): " +
          "(1) the clean, fully inpainted studio tabletop and backdrop with the mug and eucalyptus removed, " +
          "(2) the ceramic coffee mug with its soft contact shadow isolated on a transparent background, and " +
          "(3) the foreground eucalyptus sprig prop isolated on a transparent background.",
      },
    ],
    generation_config: { thinking_level: "medium" },
    response_format: {
      type: "image",
      aspect_ratio: "1:1",
      mime_type: "image/png",
      image_size: "2K",
    },
  });

  let layerIndex = 0;
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "image" && contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync(`layer_${layerIndex}.png`, buffer);
          layerIndex++;
        }
      }
    }
  }
}

await main();
```

@tab REST

```bash
base64 < product_scene.png | tr -d '\n' > product_scene.b64

jq -n --rawfile img product_scene.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/png", data: $img},
    {type: "text", text: "Decompose this studio photo into 3 separate full-canvas registered layers, keeping every element at its exact original pixel coordinates and scale (do not re-center, enlarge, or crop any layer): (1) the clean, fully inpainted studio tabletop and backdrop with the mug and eucalyptus removed, (2) the ceramic coffee mug with its soft contact shadow isolated on a transparent background, and (3) the foreground eucalyptus sprig prop isolated on a transparent background."}
  ],
  generation_config: {
    thinking_level: "medium"
  },
  response_format: {
    type: "image",
    aspect_ratio: "1:1",
    mime_type: "image/png",
    image_size: "2K"
  }
}' > decompose_scene_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @decompose_scene_req.json \
  -o decompose_scene_resp.json

# Save each layer in z-order (layer_0.png = opaque studio backdrop)
i=0
jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "image") | .data' \
  decompose_scene_resp.json | while read -r b64; do
  printf '%s' "$b64" | base64 -d > "layer_${i}.png"
  i=$((i + 1))
done
```

:::

#### 重新合成并替换单个图层

将场景分解为图层后，只编辑 `layer_0.png`（背景），
保持前景产品和道具图层不变，然后
按 z 顺序将各图层做 Alpha 合成。

:::tabs

@tab Python

```python
import base64
from google import genai
from PIL import Image

client = genai.Client(http_options={"api_version": "v1beta"})

with open("layer_0.png", "rb") as f:
    bg_b64 = base64.b64encode(f.read()).decode("utf-8")

# Edit only the background layer while keeping the camera angle and horizon line
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": bg_b64},
        {
            "type": "text",
            "text": (
                "Replace the studio tabletop and backdrop with a warm sunlit travertine "
                "marble counter and soft morning window light. Keep the camera angle "
                "and tabletop horizon line identical."
            ),
        },
    ],
    response_format={
        "type": "image",
        "background": "opaque",
        "mime_type": "image/png",
        "aspect_ratio": "1:1",
        "image_size": "2K",
    },
)

with open("layer_0_marble.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))

# Re-composite the untouched foreground RGBA layers over the new background in z-order
canvas = Image.open("layer_0_marble.png").convert("RGBA")
for layer_path in ["layer_1.png", "layer_2.png"]:
    layer = Image.open(layer_path).convert("RGBA")
    if layer.size != canvas.size:
        layer = layer.resize(canvas.size, Image.Resampling.LANCZOS)
    canvas = Image.alpha_composite(canvas, layer)

canvas.save("recomposited_scene.png")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";
import sharp from "sharp";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const bgB64 = fs.readFileSync("layer_0.png", { encoding: "base64" });

  // Edit only the background layer while keeping the camera angle and horizon line
  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/png", data: bgB64 },
      {
        type: "text",
        text: "Replace the studio tabletop and backdrop with a warm sunlit travertine marble counter and soft morning window light. Keep the camera angle and tabletop horizon line identical.",
      },
    ],
    response_format: {
      type: "image",
      background: "opaque",
      mime_type: "image/png",
      aspect_ratio: "1:1",
      image_size: "2K",
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const bgBuffer = Buffer.from(interaction.output_image.data, "base64");
    fs.writeFileSync("layer_0_marble.png", bgBuffer);

    // Re-composite the untouched foreground RGBA layers over the new background in z-order
    const base = sharp(bgBuffer);
    const { width, height } = await base.metadata();
    const overlays = await Promise.all(
      ["layer_1.png", "layer_2.png"].map(async (layerPath) => ({
        input: await sharp(layerPath).resize(width, height).toBuffer(),
      }))
    );

    await base.composite(overlays).png().toFile("recomposited_scene.png");
  }
}

await main();
```

@tab REST

```bash
base64 < layer_0.png | tr -d '\n' > layer_0.b64

jq -n --rawfile img layer_0.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/png", data: $img},
    {type: "text", text: "Replace the studio tabletop and backdrop with a warm sunlit travertine marble counter and soft morning window light. Keep the camera angle and tabletop horizon line identical."}
  ],
  response_format: {
    type: "image",
    background: "opaque",
    mime_type: "image/png",
    aspect_ratio: "1:1",
    image_size: "2K"
  }
}' > edit_bg_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @edit_bg_req.json \
  -o edit_bg_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  edit_bg_resp.json | base64 -d > layer_0_marble.png

# Composite untouched foreground RGBA layers over the edited background (requires ImageMagick)
magick layer_0_marble.png layer_1.png -composite layer_2.png -composite recomposited_scene.png
```

:::

#### 图层合成提示

* **匹配源图的 `aspect_ratio` 以防漂移：** 传入输入图像的
  精确 `aspect_ratio`，对密集版式使用 `"high"` 思考，并明确
  指示模型不要重新居中、放大或裁剪前景图层。
* **显式命名前景分组：** 列出要分离的元素（例如
  背景、主角、中景道具和标题文字）比要求模型
  `"split into layers"` 能产生更干净的边界。
* **保留未改动区域的背景像素：** 模型会重新生成整帧的
  图层 0，因此被移除对象之外的未改动像素也可能发生变化。如果
  未改动区域必须保持逐字节一致，请保留原始图像，只在
  前景图层的膨胀掩膜内混合图层 0。
* **单独渲染可编辑文本：** 图层分解输出的是栅格 PNG
  图像，而不是可编辑的矢量图形。如需可编辑的排版，请要求模型
  在前景图层中省略文本，并在图层之间渲染 HTML 或矢量文本。
* **用 `thinking_level` 调整延迟：** 在 `"2K"` 下用 `"minimal"` 或 `"medium"`
  做原型验证，当密集版式
  或复杂遮挡需要更深的空间规划时，再将 `thinking_level` 提高到 `"high"`。

### 对象分割

仅在 Gemini Nano Banana 3（`gemini-nano-banana-3`）上并于 `v1beta` 上可用，
对象分割会将场景中的一个或多个主体提取到干净的
透明 RGBA PNG 上，同时保留头发、毛发、树叶
和玻璃等精细边缘。

#### 提取单个对象

将具体的目标描述与 `"background": "transparent"` 搭配使用，可输出
透明的 RGBA PNG 抠图。请说明你需要画布对齐的放置
（用于重新合成到原始图像上）还是居中的独立抠图
（用于产品目录、贴纸或 UI 图标）。

:::tabs

@tab Python

```python
from google import genai
import base64

client = genai.Client(http_options={"api_version": "v1beta"})

with open("scene.jpg", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/jpeg", "data": image_b64},
        {
            "type": "text",
            "text": (
                "Segment and extract only the red espresso machine onto a transparent background. "
                "Keep the object at its original canvas position, scale, lighting, and edge detail. "
                "Remove all other objects, shadows on the counter, and background."
            ),
        },
    ],
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

with open("espresso_machine.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const imageB64 = fs.readFileSync("scene.jpg", { encoding: "base64" });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/jpeg", data: imageB64 },
      {
        type: "text",
        text: "Segment and extract only the red espresso machine onto a transparent background. Keep the object at its original canvas position, scale, lighting, and edge detail. Remove all other objects, shadows on the counter, and background.",
      },
    ],
    response_format: {
      type: "image",
      background: "transparent",
      mime_type: "image/png",
      image_size: "2K",
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, "base64");
    fs.writeFileSync("espresso_machine.png", buffer);
  }
}

await main();
```

@tab REST

```bash
base64 < scene.jpg | tr -d '\n' > scene.b64

jq -n --rawfile img scene.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/jpeg", data: $img},
    {type: "text", text: "Segment and extract only the red espresso machine onto a transparent background. Keep the object at its original canvas position, scale, lighting, and edge detail. Remove all other objects, shadows on the counter, and background."}
  ],
  response_format: {
    type: "image",
    background: "transparent",
    mime_type: "image/png",
    image_size: "2K"
  }
}' > segment_single_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @segment_single_req.json \
  -o segment_single_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  segment_single_resp.json | base64 -d > espresso_machine.png
```

:::

![左侧为厨房台面照片，右侧为提取出的红色浓缩咖啡机按原始画布位置隔离到透明棋盘格 RGBA PNG 上的效果](https://www.gstatic.com/cloud-cms/5f904590ec338c0a7b97d4628a474557.png)如果不想做原位合成，而是需要独立的目录或图标抠图，
请将放置指令替换为 `"Center the isolated object on the canvas with
even transparent margins and preserve all fine details."`

#### 一次调用提取多个对象

在单次调用中为每个目标对象请求一个透明抠图。设置
`"background": "transparent"` 会应用于该响应中返回的每张图像。

:::tabs

@tab Python

```python
from google import genai
import base64

client = genai.Client(http_options={"api_version": "v1beta"})

with open("living_room.jpg", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/jpeg", "data": image_b64},
        {
            "type": "text",
            "text": (
                "Extract 3 separate full-canvas transparent cutouts from this image, returning "
                "one image per object in order: (1) the mustard velvet armchair, (2) the ceramic "
                "floor lamp on the right, and (3) the potted monstera plant. Keep each object at "
                "its original position and scale on a transparent background."
            ),
        },
    ],
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

object_index = 0
for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "image":
                with open(f"object_{object_index}.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
                object_index += 1
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const imageB64 = fs.readFileSync("living_room.jpg", { encoding: "base64" });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/jpeg", data: imageB64 },
      {
        type: "text",
        text: "Extract 3 separate full-canvas transparent cutouts from this image, returning one image per object in order: (1) the mustard velvet armchair, (2) the ceramic floor lamp on the right, and (3) the potted monstera plant. Keep each object at its original position and scale on a transparent background.",
      },
    ],
    generation_config: { thinking_level: "high" },
    response_format: {
      type: "image",
      background: "transparent",
      mime_type: "image/png",
      image_size: "2K",
    },
  });

  let objectIndex = 0;
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "image" && contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync(`object_${objectIndex}.png`, buffer);
          objectIndex++;
        }
      }
    }
  }
}

await main();
```

@tab REST

```bash
base64 < living_room.jpg | tr -d '\n' > room.b64

jq -n --rawfile img room.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/jpeg", data: $img},
    {type: "text", text: "Extract 3 separate full-canvas transparent cutouts from this image, returning one image per object in order: (1) the mustard velvet armchair, (2) the ceramic floor lamp on the right, and (3) the potted monstera plant. Keep each object at its original position and scale on a transparent background."}
  ],
  generation_config: {
    thinking_level: "high"
  },
  response_format: {
    type: "image",
    background: "transparent",
    mime_type: "image/png",
    image_size: "2K"
  }
}' > segment_multi_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @segment_multi_req.json \
  -o segment_multi_resp.json

i=0
jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "image") | .data' \
  segment_multi_resp.json | while read -r b64; do
  printf '%s' "$b64" | base64 -d > "object_${i}.png"
  i=$((i + 1))
done
```

:::

![左侧为客厅场景，右侧为单次 API 调用返回的 3 个全画布透明 RGBA 抠图：芥末黄色天鹅绒扶手椅、陶瓷落地灯和盆栽龟背竹](https://www.gstatic.com/cloud-cms/3e02f68c1251cb7a32708fa8c00549ec.png)#### 用视觉标记区分拥挤场景

当场景中包含相似的对象（例如货架上的瓶子或一排
椅子）时，仅靠文本描述可能会选错物品。要隔离
特定对象：

1. 在图像的副本上，用醒目的红框、红圈或箭头
   标记目标。
2. 同时发送干净的原始图像（图像 1）和标注后的副本（图像 2）。
3. 要求模型从图像 1 中提取被标记的对象，且不带任何标记。

:::tabs

@tab Python

```python
from google import genai
import base64

client = genai.Client(http_options={"api_version": "v1beta"})

with open("shelf_clean.png", "rb") as f:
    clean_b64 = base64.b64encode(f.read()).decode("utf-8")
with open("shelf_marked.png", "rb") as f:
    marked_b64 = base64.b64encode(f.read()).decode("utf-8")

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": clean_b64},
        {"type": "image", "mime_type": "image/png", "data": marked_b64},
        {
            "type": "text",
            "text": (
                "Image 1 is the clean original photo. Image 2 has a red box around one specific "
                "bottle. Extract ONLY the bottle indicated by the red box from Image 1 onto a "
                "transparent background, keeping its original canvas position, scale, and glass "
                "highlights. Do not include the red box or any neighboring objects."
            ),
        },
    ],
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

with open("selected_bottle.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const cleanB64 = fs.readFileSync("shelf_clean.png", { encoding: "base64" });
  const markedB64 = fs.readFileSync("shelf_marked.png", { encoding: "base64" });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/png", data: cleanB64 },
      { type: "image", mime_type: "image/png", data: markedB64 },
      {
        type: "text",
        text: "Image 1 is the clean original photo. Image 2 has a red box around one specific bottle. Extract ONLY the bottle indicated by the red box from Image 1 onto a transparent background, keeping its original canvas position, scale, and glass highlights. Do not include the red box or any neighboring objects.",
      },
    ],
    response_format: {
      type: "image",
      background: "transparent",
      mime_type: "image/png",
      image_size: "2K",
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, "base64");
    fs.writeFileSync("selected_bottle.png", buffer);
  }
}

await main();
```

@tab REST

```bash
base64 < shelf_clean.png | tr -d '\n' > shelf_clean.b64
base64 < shelf_marked.png | tr -d '\n' > shelf_marked.b64

jq -n \
  --rawfile clean shelf_clean.b64 \
  --rawfile marked shelf_marked.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/png", data: $clean},
    {type: "image", mime_type: "image/png", data: $marked},
    {type: "text", text: "Image 1 is the clean original photo. Image 2 has a red box around one specific bottle. Extract ONLY the bottle indicated by the red box from Image 1 onto a transparent background, keeping its original canvas position, scale, and glass highlights. Do not include the red box or any neighboring objects."}
  ],
  response_format: {
    type: "image",
    background: "transparent",
    mime_type: "image/png",
    image_size: "2K"
  }
}' > segment_markup_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @segment_markup_req.json \
  -o segment_markup_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  segment_markup_resp.json | base64 -d > selected_bottle.png
```

:::

![左侧为含五个瓶子的干净货架照片，以及一份在中间透明玻璃瓶周围标注红框的副本；右侧为仅包含所选瓶子的透明 RGBA 抠图，不带任何红色标记](https://www.gstatic.com/cloud-cms/3a26a3b88d5d8ea3c2b0beb7fe5026c0.png)将干净的原始图像作为图像 1 传入，可防止红色像素渗入
提取对象的边缘。

### 可提示的密集视觉感知

仅在 Gemini Nano Banana 3（`gemini-nano-banana-3`）上并于 `v1beta` 上可用，
可提示的密集视觉感知可从一张输入图像生成像素对齐的 RGB 图，用于密集
实例分割、单目度量深度和相机空间 3D 表面
法线。请请求无损 PNG 输出
（`"mime_type": "image/png"`）以避免 JPEG 压缩伪影。每个输出都能
确定性地解码为二值掩膜、以米为单位的物理距离，或
单位 3D 法向量。与固定的视觉模型不同，自然语言提示词
可以引导模型如何解释模糊的 3D 几何结构。

#### 实例分割

在一次调用中分割数百个密集排列、重复出现的对象，并给出清晰的纯色
边界。对于拥挤场景，请使用 `"high"` 思考。

:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

with open("corn_kernels.png", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": image_b64},
        {
            "type": "text",
            "text": (
                "Segment each corn kernel in a distinct solid color, the other "
                "pixels will be solid black. No gradients, no borders, just solid colors."
            ),
        },
    ],
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

with open("corn_masks.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const imageB64 = fs.readFileSync("corn_kernels.png", { encoding: "base64" });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/png", data: imageB64 },
      {
        type: "text",
        text: "Segment each corn kernel in a distinct solid color, the other pixels will be solid black. No gradients, no borders, just solid colors.",
      },
    ],
    generation_config: { thinking_level: "high" },
    response_format: {
      type: "image",
      mime_type: "image/png",
      image_size: "2K",
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, "base64");
    fs.writeFileSync("corn_masks.png", buffer);
  }
}

await main();
```

@tab REST

```bash
base64 < corn_kernels.png | tr -d '\n' > corn_kernels.b64

jq -n --rawfile img corn_kernels.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/png", data: $img},
    {type: "text", text: "Segment each corn kernel in a distinct solid color, the other pixels will be solid black. No gradients, no borders, just solid colors."}
  ],
  generation_config: {
    thinking_level: "high"
  },
  response_format: {
    type: "image",
    mime_type: "image/png",
    image_size: "2K"
  }
}' > seg_scale_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @seg_scale_req.json \
  -o seg_scale_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  seg_scale_resp.json | base64 -d > corn_masks.png
```

:::

![左侧为黄色甜玉米穗的俯拍照片，右侧为数百颗单个玉米粒在黑色背景上被分割成不同纯色的效果](https://www.gstatic.com/cloud-cms/bdf33d3080045c44237fc6077191c8b2.png)#### 单目度量深度估计

沿从黑色（0 m）到白色（无穷远）的连续彩虹渐变，
以米为单位编码物理距离。

:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

with open("window_glass.png", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

prompt = (
    "Produce a metric depth map of this image using a continuous rainbow "
    "gradient: black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, "
    "yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at "
    "4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, "
    "magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. "
    "Blend depth smoothly without original colors, textures, or shadows. "
    "For transparent surfaces like glass, ignore them and predict the depth "
    "of the scene behind them."
)

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": image_b64},
        {"type": "text", "text": prompt},
    ],
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

with open("depth_through_glass.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const imageB64 = fs.readFileSync("window_glass.png", { encoding: "base64" });

  const prompt =
    "Produce a metric depth map of this image using a continuous rainbow gradient: black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at 4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. Blend depth smoothly without original colors, textures, or shadows. For transparent surfaces like glass, ignore them and predict the depth of the scene behind them.";

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/png", data: imageB64 },
      { type: "text", text: prompt },
    ],
    generation_config: { thinking_level: "high" },
    response_format: {
      type: "image",
      mime_type: "image/png",
      image_size: "2K",
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, "base64");
    fs.writeFileSync("depth_through_glass.png", buffer);
  }
}

await main();
```

@tab REST

```bash
base64 < window_glass.png | tr -d '\n' > window_glass.b64

jq -n --rawfile img window_glass.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/png", data: $img},
    {type: "text", text: "Produce a metric depth map of this image using a continuous rainbow gradient: black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at 4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. Blend depth smoothly without original colors, textures, or shadows. For transparent surfaces like glass, ignore them and predict the depth of the scene behind them."}
  ],
  generation_config: {
    thinking_level: "high"
  },
  response_format: {
    type: "image",
    mime_type: "image/png",
    image_size: "2K"
  }
}' > depth_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @depth_req.json \
  -o depth_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  depth_resp.json | base64 -d > depth_through_glass.png
```

:::

![左侧为酒店房间滑动玻璃窗的输入图，中间为显示室外露台和河流的穿透玻璃度量深度，右侧为止于玻璃平面的第一表面度量深度](https://www.gstatic.com/cloud-cms/be397233dcb21ae5c73856e73cf17a67.png)如果要测量玻璃表面本身的深度而不是其后方场景的深度
（如右图所示），请将最后一句替换为 `"For transparent surfaces
like glass, treat the glass as opaque and predict the depth of the glass surface
itself, ignoring what is behind it."`

#### 相机空间 3D 表面法线

预测映射到 RGB 通道的像素对齐 3D 表面法线。

:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

with open("damaged_photo.png", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

prompt = (
    "Generate a camera-space 3D surface normal map aligned 1:1 with every "
    "pixel of this image (+x right, +y up, +z toward viewer; "
    "R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): "
    "camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is "
    "pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), "
    "upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) "
    "is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), "
    "tilted left+camera is orchid pink (218, 128, 218), and tilted "
    "right+camera is medium blue (37, 128, 218), blending smoothly across "
    "curves while stripping away all lighting, shadows, and textures. "
    "Ignore the paper cracks and creases, and predict the 3D surface normals "
    "of the person depicted in the photograph."
)

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": image_b64},
        {"type": "text", "text": prompt},
    ],
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

with open("normals_portrait.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const imageB64 = fs.readFileSync("damaged_photo.png", { encoding: "base64" });

  const prompt =
    "Generate a camera-space 3D surface normal map aligned 1:1 with every pixel of this image (+x right, +y up, +z toward viewer; R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), tilted left+camera is orchid pink (218, 128, 218), and tilted right+camera is medium blue (37, 128, 218), blending smoothly across curves while stripping away all lighting, shadows, and textures. Ignore the paper cracks and creases, and predict the 3D surface normals of the person depicted in the photograph.";

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/png", data: imageB64 },
      { type: "text", text: prompt },
    ],
    generation_config: { thinking_level: "high" },
    response_format: {
      type: "image",
      mime_type: "image/png",
      image_size: "2K",
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, "base64");
    fs.writeFileSync("normals_portrait.png", buffer);
  }
}

await main();
```

@tab REST

```bash
base64 < damaged_photo.png | tr -d '\n' > damaged_photo.b64

jq -n --rawfile img damaged_photo.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/png", data: $img},
    {type: "text", text: "Generate a camera-space 3D surface normal map aligned 1:1 with every pixel of this image (+x right, +y up, +z toward viewer; R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), tilted left+camera is orchid pink (218, 128, 218), and tilted right+camera is medium blue (37, 128, 218), blending smoothly across curves while stripping away all lighting, shadows, and textures. Ignore the paper cracks and creases, and predict the 3D surface normals of the person depicted in the photograph."}
  ],
  generation_config: {
    thinking_level: "high"
  },
  response_format: {
    type: "image",
    mime_type: "image/png",
    image_size: "2K"
  }
}' > normals_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @normals_req.json \
  -o normals_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  normals_resp.json | base64 -d > normals_portrait.png
```

:::

![左侧为皱褶开裂的复古肖像照片，中间为所描绘人物的平滑 3D 表面法线，右侧为仅表示褶皱纸张的平坦浅蓝色法线](https://www.gstatic.com/cloud-cms/4d16745b741e160f6c48be0eee6fc8c1.png)如果只预测物理上带裂纹的纸张表面而不是所描绘的
肖像（如右图所示），请将最后一句替换为 `"Predict only
the surface normals of the crumpled blank paper sheet (flat light blue with only
physical cracks and creases), completely erasing all printed portrait, face,
hair, and clothing details."`

#### 后处理与延伸阅读

* **RGB 解码代码：** 使用
  [Gemini API Cookbook](https://github.com/google-gemini/cookbook) 中的 Python
  代码，将 RGB 图解码为二值掩膜、度量深度值和单位 3D
  表面法向量。
* **完整提示词模板和基准：** 阅读
  [使用 Nano Banana 3 的可提示视觉感知](https://aistudio.google.com/learn/visual-perception-with-nano-banana-3)
  以获取更多提示词模板、基准结果和可引导的示例。

### 直接放大

仅在 Gemini Nano Banana 3（`gemini-nano-banana-3`）上并于 `v1beta` 上可用，
通过将 `generation_config.image_config.task` 设为 `"upscale"`，
可在保持构图的情况下放大 1 到 14 张现有图像。使用
`response_format.image_size`（`"2K"`、`"4K"` 或 `"8K"`）选择目标
分辨率。如果省略 `image_size`，API 默认使用 `"2K"`。

在 `input` 中传入仅包含图像的输入，或传入 `previous_interaction_id` 来放大
上一轮生成的图像。API 会按输入顺序为每张输入图像返回一张放大后的图像。

:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

with open("input_1k.jpg", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/jpeg", "data": image_b64},
    ],
    generation_config={
        "image_config": {
            "task": "upscale",
        },
    },
    response_format={
        "type": "image",
        "image_size": "4K",
        "mime_type": "image/png",
    },
)

with open("upscaled_4k.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
  const imageB64 = fs.readFileSync("input_1k.jpg", { encoding: "base64" });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "image", mime_type: "image/jpeg", data: imageB64 },
    ],
    generation_config: {
      image_config: {
        task: "upscale",
      },
    },
    response_format: {
      type: "image",
      image_size: "4K",
      mime_type: "image/png",
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, "base64");
    fs.writeFileSync("upscaled_4k.png", buffer);
  }
}

await main();
```

@tab REST

```bash
base64 < input_1k.jpg | tr -d '\n' > input_1k.b64

jq -n --rawfile img input_1k.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {type: "image", mime_type: "image/jpeg", data: $img}
  ],
  generation_config: {
    image_config: {
      task: "upscale"
    }
  },
  response_format: {
    type: "image",
    image_size: "4K",
    mime_type: "image/png"
  }
}' > upscale_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @upscale_req.json \
  -o upscale_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  upscale_resp.json | base64 -d > upscaled_4k.png
```

:::

#### 直接放大的规则与计费

* **仅图像输入（1 到 14 张图像，无文本提示词）：** 在 `input` 中传入
  1 到 14 张图像且不带文本提示词，或传入 `previous_interaction_id` 来放大
  上一轮的图像。包含用户文本会返回
  `400 INVALID_ARGUMENT` 错误。放大程序会自行编写细节增强
  提示词，或在多轮会话中复用上一轮的生成提示词。
* **省略 `aspect_ratio`：** 直接放大保留每张输入图像的宽高
  比。在 `response_format` 或 `image_config` 中设置 `aspect_ratio`
  会返回 `400 INVALID_ARGUMENT` 错误。
* **输入尺寸限制：** 每边必须在 16 px 到 16,384 px 之间，总像素数
  必须至多 `8192x8192`（约 67.1 MP），宽高比必须在
  `1:8` 和 `8:1` 之间。
* **`8K` 最小输入尺寸：** `8K` 直接放大要求输入至少达到
  `2K` 档（超过 2,048 个 32x32 px 的图块，或长边至少
  4,096 px）。标准的方形 `2K` 输入为 `2048x2048`（约 4 MP）。
  更小的输入（如 `1K`）会返回 `400 INVALID_ARGUMENT` 错误，因为
  不存在 `1K` 到 `8K` 的放大程序。要从更小的图像达到 `8K`，
  请先放大到 `2K`，然后将 `2K` 输出放大到 `8K`。
* **`2K` 和 `4K` 对小于 1K 输入的直通与缩放：** `2K` 和 `4K` 接受小于
  `1K`（低至 16 px）的输入而无需预先放大。请求 `"4K"` 时，
  对于至多 2,048 个 32x32 px 图块的输入应用 4 倍缩放（例如
  `512x512` 输出 `2048x2048`），对于超过 2,048 个图块的输入应用 2 倍缩放
  （例如 `2048x2048` 输出 `4096x4096`）。
* **Token 计费：** 每张被放大的输入图像消耗 `1,120` 个输入图像
  token。输出计费按实际解码的输出分辨率档计算，并以
  请求的档位为上限（`1K`：`1,120` 个 token，`2K`：`1,680` 个 token，`4K`：
  `3,780` 个 token，`8K`：`11,340` 个 token）。例如，以 `"4K"`
  放大 `512x512` 图像会生成 `2048x2048` 图像，并按
  `2K` 输出档（`1,680` 个 token）计费，而不是 `4K`。
* **工具、思考与超时：** 直接放大期间不支持工具（例如
  Google 搜索接地），`thinking_level` 也不起作用。
  对于 `4K` 和 `8K` 放大，请将客户端超时配置为 300 秒或更长。

### 分层 SVG 生成

仅在 Gemini Nano Banana 3（`gemini-nano-banana-3`）上并于 `v1beta` 上可用，
将 `generation_config.image_config.task` 设为 `"svg_layering"`，即可生成自包含的
分层 SVG（`image/svg+xml`），其中带有可编辑的 `<text>` 元素和
`<g>` 分组，并在 `steps[]` 中附带一张扁平化 PNG 预览图。

:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "A minimalist mid-century modern poster for a jazz festival in Paris, "
        "bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, "
        "clean title 'PARIS JAZZ 2026'."
    ),
    response_modalities=["text", "image"],
    generation_config={
        "image_config": {"task": "svg_layering"},
        "thinking_level": "medium",
    },
    response_format={
        "type": "image",
        "aspect_ratio": "3:4",
        "image_size": "2K",
    },
)

for step in interaction.steps or []:
    if step.type != "model_output":
        continue
    for item in step.content or []:
        if item.type == "image" and item.data:
            out = (
                "layered_poster.svg"
                if "svg" in str(item.mime_type or "")
                else "layered_poster_preview.png"
            )
            with open(out, "wb") as f:
                f.write(base64.b64decode(item.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta", timeout: 300_000 } });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input:
      "A minimalist mid-century modern poster for a jazz festival in Paris, " +
      "bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, " +
      "clean title 'PARIS JAZZ 2026'.",
    response_modalities: ["text", "image"],
    generation_config: {
      image_config: { task: "svg_layering" },
      thinking_level: "medium",
    },
    response_format: {
      type: "image",
      aspect_ratio: "3:4",
      image_size: "2K",
    },
  });

  for (const step of interaction.steps ?? []) {
    if (step.type !== "model_output") {
      continue;
    }
    for (const item of step.content ?? []) {
      if (item.type !== "image" || !item.data) {
        continue;
      }
      const out = String(item.mime_type ?? "").includes("svg")
        ? "layered_poster.svg"
        : "layered_poster_preview.png";
      fs.writeFileSync(out, Buffer.from(item.data, "base64"));
    }
  }
}

await main();
```

@tab REST

```bash
curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "A minimalist mid-century modern poster for a jazz festival in Paris, bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, clean title '\''PARIS JAZZ 2026'\''.",
    "response_modalities": ["text", "image"],
    "generation_config": {
      "image_config": {"task": "svg_layering"},
      "thinking_level": "medium"
    },
    "response_format": {
      "type": "image",
      "aspect_ratio": "3:4",
      "image_size": "2K"
    }
  }' -o svg_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image" and ((.mime_type // "") | contains("svg")))][0].data' \
  svg_resp.json | base64 -d > layered_poster.svg

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image" and ((.mime_type // "") | contains("svg") | not))][0].data' \
  svg_resp.json | base64 -d > layered_poster_preview.png
```

:::

![使用 svg_layering 任务生成的分层 SVG 海报，展示了赤陶色、海军蓝和奶油色配色的中世纪现代几何萨克斯风，以及可编辑的 PARIS JAZZ 2026 矢量排版](https://www.gstatic.com/cloud-cms/864a5b92ba8d9bfcde718c708473e423.png)**分层 SVG 规则与计费：**

* **仅限单轮：** 当 `image_config.task` 为 `"svg_layering"` 时，不支持多轮链式调用（`previous_interaction_id`）。
* **工具与超时：** SVG 分层期间不支持工具（例如 Google 搜索、图片搜索和代码执行）。请将客户端超时配置为 300 秒或更长。
* **Token 计费：** 分层 SVG 输出在 `gemini-nano-banana-3` 上按标准文本和图像输出 token 费率计费，而不是单独的定价档。

### 基于硬掩膜的编辑

仅在 Gemini Nano Banana 3（`gemini-nano-banana-3`）上并于 `v1beta` 上可用，
基于硬掩膜的编辑将编辑限制在二值 PNG 掩膜的白色区域内，
同时保持未掩膜的黑色像素不变。用
`annotations: [{"type": "image_metadata", "reference_type": "base_image"}]` 标记一张输入图像，
并用 `reference_type: "mask"` 标记一张尺寸匹配的二值 PNG。

:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})

with open("base_photo.png", "rb") as f:
    base_b64 = base64.b64encode(f.read()).decode("utf-8")
with open("binary_mask.png", "rb") as f:
    mask_b64 = base64.b64encode(f.read()).decode("utf-8")

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {
            "type": "image",
            "mime_type": "image/png",
            "data": base_b64,
            "annotations": [
                {"type": "image_metadata", "reference_type": "base_image"}
            ],
        },
        {
            "type": "image",
            "mime_type": "image/png",
            "data": mask_b64,
            "annotations": [
                {"type": "image_metadata", "reference_type": "mask"}
            ],
        },
        {
            "type": "text",
            "text": (
                "Replace the cracked blue mug inside the masked area with a matte "
                "terracotta ceramic mug with a carved leaf pattern, matching the "
                "soft workshop lighting."
            ),
        },
    ],
    response_modalities=["text", "image"],
    response_format={"type": "image", "mime_type": "image/png", "image_size": "2K"},
    generation_config={"thinking_level": "medium"},
)

if interaction.output_image and interaction.output_image.data:
    with open("edited_mug.png", "wb") as f:
        f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta", timeout: 300_000 } });
  const baseB64 = fs.readFileSync("base_photo.png", { encoding: "base64" });
  const maskB64 = fs.readFileSync("binary_mask.png", { encoding: "base64" });

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      {
        type: "image",
        mime_type: "image/png",
        data: baseB64,
        annotations: [{ type: "image_metadata", reference_type: "base_image" }],
      },
      {
        type: "image",
        mime_type: "image/png",
        data: maskB64,
        annotations: [{ type: "image_metadata", reference_type: "mask" }],
      },
      {
        type: "text",
        text: "Replace the cracked blue mug inside the masked area with a matte terracotta ceramic mug with a carved leaf pattern, matching the soft workshop lighting.",
      },
    ],
    response_modalities: ["text", "image"],
    generation_config: { thinking_level: "medium" },
    response_format: { type: "image", mime_type: "image/png", image_size: "2K" },
  });

  if (interaction.output_image && interaction.output_image.data) {
    fs.writeFileSync(
      "edited_mug.png",
      Buffer.from(interaction.output_image.data, "base64")
    );
  }
}

await main();
```

@tab REST

```bash
base64 < base_photo.png | tr -d '\n' > base.b64
base64 < binary_mask.png | tr -d '\n' > mask.b64

jq -n --rawfile base base.b64 --rawfile mask mask.b64 '{
  model: "gemini-nano-banana-3",
  input: [
    {
      type: "image",
      mime_type: "image/png",
      data: $base,
      annotations: [{type: "image_metadata", reference_type: "base_image"}]
    },
    {
      type: "image",
      mime_type: "image/png",
      data: $mask,
      annotations: [{type: "image_metadata", reference_type: "mask"}]
    },
    {
      type: "text",
      text: "Replace the cracked blue mug inside the masked area with a matte terracotta ceramic mug with a carved leaf pattern, matching the soft workshop lighting."
    }
  ],
  response_modalities: ["text", "image"],
  generation_config: {thinking_level: "medium"},
  response_format: {type: "image", mime_type: "image/png", image_size: "2K"}
}' > hard_mask_req.json

curl -sS --max-time 300 -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d @hard_mask_req.json \
  -o hard_mask_resp.json

jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
  hard_mask_resp.json | base64 -d > edited_mug.png
```

:::

![基于硬掩膜的编辑示例：左侧为原始开裂的蓝色马克杯，中间为黑底白字的二值 PNG 掩膜，右侧为编辑后的哑光赤陶陶瓷马克杯，未掩膜像素保持不变](https://www.gstatic.com/cloud-cms/72c9611eef878942b98e8dd901462bd0.png)**硬掩膜要求：**

* **尺寸完全一致的无损 PNG 掩膜：** `mask` 图像必须为
  `image/png`（`image/jpeg` 会返回 `400 INVALID_ARGUMENT` 错误），并与
  `base_image` 经 EXIF 方向校正后的像素宽度和高度一致。如果你的基础图像是相机拍摄的 JPEG，
  请在生成掩膜之前应用 EXIF 转置。
* **掩膜极性：** 白色像素（`> 127`）可编辑；黑色像素
  （`<= 127`）保持不变。至少需要一个白色像素。
* **基础图像分辨率限制：** `base_image` 必须介于 `512x512`
  和 `2K` 图块预算之间，宽高比至多 `8:1`。

### 最多使用 14 张参考图像

Nano Banana 模型允许你混合最多 14 张参考图像。这 14 张图像
可以包括以下内容：

| Gemini Nano Banana 3、Gemini Nano Banana 2.1 和 Gemini 3.1 Flash Image | Gemini 3 Pro Image |
| :--- | :--- |
| 最多 10 张高保真对象图像，用于包含在最终图像中 | 最多 6 张高保真对象图像，用于包含在最终图像中 |
| 最多 4 张角色图像，用于保持角色一致性 | 最多 5 张角色图像，用于保持角色一致性 |
| 不适用 | 最多 3 张用作风格参考的图像 |

:::tabs

@tab Python

```python
from google import genai
from google.genai import types
from PIL import Image
import base64

prompt = "An office group photo of these people, they are making funny faces."

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {
            "type": "text",
            "text": prompt,
        },
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/png"
        },
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/png"
        },
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/png"
        },
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/png"
        },
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/png"
        },
    ],
    response_format={
        "type": "image",
        "aspect_ratio": "5:4",
        "image_size": "2K"
    },
)

with open("office.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
const ai = new GoogleGenAI({});

const interaction = await ai.interactions.create({
  model: "gemini-nano-banana-3",
  input: [
    {
      type: "text",
      text: "An office group photo of these people, they are making funny faces.",
    },
    { type: "image", mime_type: "image/jpeg", data: base64ImageFile1 },
    { type: "image", mime_type: "image/jpeg", data: base64ImageFile2 },
    { type: "image", mime_type: "image/jpeg", data: base64ImageFile3 },
    { type: "image", mime_type: "image/jpeg", data: base64ImageFile4 },
    { type: "image", mime_type: "image/jpeg", data: base64ImageFile5 },
  ],
  response_format: {
    type: "image",
    aspect_ratio: "5:4",
    image_size: "2K",
  },
});

if (interaction.output_image && interaction.output_image.data) {
  const buffer = Buffer.from(interaction.output_image.data, 'base64');
  fs.writeFileSync('office.png', buffer);
}
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageContentMimeType;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
import com.google.genai.gaos.models.interactions.ImageResponseFormatImageSize;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

String prompt = "An office group photo of these people, they are making funny faces.";

byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/person.png"));
String base64Image = Base64.getEncoder().encodeToString(imageBytes);

Content textContent = TextContent.builder().text(prompt).build();
Content imageContent =
    ImageContent.builder()
        .data(base64Image)
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();

List<Content> contents =
    Arrays.asList(
        textContent,
        imageContent,
        imageContent,
        imageContent,
        imageContent,
        imageContent);

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        ResponseFormat.of(
            ImageResponseFormat.builder()
                .aspectRatio(ImageResponseFormatAspectRatio.of("5:4"))
                .imageSize(ImageResponseFormatImageSize.TWO_K)
                .build()));

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .responseFormat(format)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.outputImage().isPresent()
    && interaction.outputImage().get().data().isPresent()) {
  byte[] outBytes =
      Base64.getDecoder().decode(interaction.outputImage().get().data().get());
  Files.write(Paths.get("office.png"), outBytes);
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "log"
    "os"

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

    prompt := "An office group photo of these people, they are making funny faces."

    imageBytes, err := os.ReadFile("/path/to/person.png")
    if err != nil {
        log.Fatal(err)
    }
    base64Image := base64.StdEncoding.EncodeToString(imageBytes)

    textContent := interactions.NewContent(interactions.TextContent{
        Text: prompt,
    })
    imageContent := interactions.NewContent(interactions.ImageContent{
        Data:     genai.Ptr(base64Image),
        MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
    })

    contents := []interactions.Content{
        textContent,
        imageContent,
        imageContent,
        imageContent,
        imageContent,
        imageContent,
    }

    format := interactions.NewCreateModelInteractionResponseFormat(
        interactions.NewResponseFormat(interactions.ImageResponseFormat{
            AspectRatio: interactions.ImageResponseFormatAspectRatio("5:4").ToPointer(),
            ImageSize:   interactions.ImageResponseFormatImageSizeTwoK.ToPointer(),
        }),
    )

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:          interactions.Model("gemini-nano-banana-3"),
            Input:          interactions.NewInteractionsInput(contents),
            ResponseFormat: genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
        outBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
        if err != nil {
            log.Fatal(err)
        }
        if err := os.WriteFile("office.png", outBytes, 0644); err != nil {
            log.Fatal(err)
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
"https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d "{
    \"model\": \"gemini-nano-banana-3\",
    \"input\": [
      {\"type\": \"text\", \"text\": \"An office group photo of these people, they are making funny faces.\"},
      {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_1]\"},
      {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_2]\"},
      {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_3]\"},
      {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_4]\"},
      {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_5]\"}
    ],
    \"response_format\": {
      \"type\": \"image\",
      \"aspect_ratio\": \"5:4\",
      \"image_size\": \"2K\"
    }
  }"
```

@tab CLI

```bash
# The CLI caps inline -i inputs at ~14 MB combined raw data per request (20 MB body with base64). Use gemini-api files upload --wait for larger files.
gemini-api image "An office group photo of these people, they are making funny faces." \
  -i person1.png -i person2.png -i person3.png -i person4.png -i person5.png \
  --aspect-ratio 5:4 \
  --image-size 2K \
  --out office.png
```

:::

![AI 生成的办公室合影](https://www.gstatic.com/cloud-cms/e4b16a85c6cedde829bc7532c456fe5a.jpeg)### 使用 Google 搜索接地

使用 [Google 搜索工具](/docs/google-search) 基于实时信息生成图像，
例如天气预报、股票图表或近期事件。

请注意，在使用 Google 搜索接地进行图像生成时，
基于图像的搜索结果不会传递给生成模型，并且会
从响应中排除（参见 [使用 Google 图片搜索接地](/docs/image-generation#image-search)）。

:::note
`gemini-3.1-flash-lite-image` 模型不支持 Google 搜索接地。
:::

:::tabs

@tab Python

```python
from google import genai
from google.genai import types
import base64
prompt = "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day"

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=prompt,
    tools=[{"type": "google_search"}],
    response_format={
        "type": "image",
        "mime_type": "image/jpeg",
        "aspect_ratio": "16:9"
    },
)

with open("weather.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day",
    tools: [{"type": "google_search"}],
    response_format: {
      type: "image",
      mime_type: "image/jpeg",
      aspect_ratio: "16:9",
      image_size: "2K"
    },
  });

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, 'base64');
    fs.writeFileSync('weather.png', buffer);
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
import com.google.genai.gaos.models.interactions.ImageResponseFormatMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;

String prompt =
    "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day";

Client client = new Client();

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        ResponseFormat.of(
            ImageResponseFormat.builder()
                .mimeType(ImageResponseFormatMimeType.IMAGE_JPEG)
                .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                .build()));

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.of(prompt))
        .tools(Arrays.asList(new GoogleSearch()))
        .responseFormat(format)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.outputImage().isPresent()
    && interaction.outputImage().get().data().isPresent()) {
  byte[] imageBytes =
      Base64.getDecoder().decode(interaction.outputImage().get().data().get());
  Files.write(Paths.get("weather.png"), imageBytes);
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "log"
    "os"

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

    prompt := "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day"

    format := interactions.NewCreateModelInteractionResponseFormat(
        interactions.NewResponseFormat(interactions.ImageResponseFormat{
            MimeType:    interactions.ImageResponseFormatMimeTypeImageJpeg.ToPointer(),
            AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
        }),
    )

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput(prompt),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.GoogleSearch{}),
            },
            ResponseFormat: genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
        imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
        if err != nil {
            log.Fatal(err)
        }
        if err := os.WriteFile("weather.png", imageBytes, 0644); err != nil {
            log.Fatal(err)
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": [
      {"type": "text", "text": "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day"}
    ],
    "tools": [{"type": "google_search"}],
    "response_format": {
      "type": "image",
      "mime_type": "image/jpeg",
      "aspect_ratio": "16:9"
    }
  }'
```

@tab CLI

```bash
# --out saves only the image; pass --raw-response -o json instead to inspect grounding metadata (search_suggestions / url_citation).
gemini-api image "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day" \
  --body '{"tools":[{"type":"google_search"}]}' \
  --output-mime-type image/jpeg \
  --aspect-ratio 16:9 \
  --out weather.jpg
```

:::

![AI 生成的旧金山五日天气预报图](https://www.gstatic.com/cloud-cms/3444f386f283ac68b9d97cfe37c2f588.png)响应包含 `google_search_call` 和 `google_search_result` 步骤，
以及文本步骤上的内联 `url_citation` 注释：

- **`google_search_result`**：包含 `search_suggestions`，一段用于在 UI 中渲染搜索建议的 HTML 片段。

- **`url_citation` 注释**：文本步骤上的内联引用，将
  响应的各部分链接到其网络来源。

### 使用 Google 图片搜索为图像接地（Nano Banana 3、Nano Banana 2.1 和 3.1 Flash）

:::note
此功能适用于 Gemini Nano Banana 3、Gemini Nano Banana 2.1 和 Gemini 3.1 Flash Image 模型。
:::

**Google 图片搜索接地**允许模型使用通过 Google 图片搜索检索到的网络图像
作为图像生成的视觉上下文。图片搜索是
现有 Google 搜索接地工具中的一种新搜索类型，
与标准 [网页搜索](/docs/image-generation#use-with-grounding) 并行运作。

要启用图片搜索，请在 API 请求中配置 `google_search` 工具，
并在 `search_types` 数组中指定 `image_search`。图片搜索可以
单独使用，也可以与网页搜索一起使用。

:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="A detailed painting of a Timareta butterfly resting on a flower",
    tools=[{
      "type": "google_search",
      "search_types": ["web_search", "image_search"]
    }]
)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "A detailed painting of a Timareta butterfly resting on a flower",
    tools: [{
      "type": "google_search",
      "search_types": ["web_search", "image_search"]
    }]
  });
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.GoogleSearchSearchType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;

Client client = new Client();

GoogleSearch searchTool =
    GoogleSearch.builder()
        .searchTypes(
            Arrays.asList(
                GoogleSearchSearchType.WEB_SEARCH, GoogleSearchSearchType.IMAGE_SEARCH))
        .build();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "A detailed painting of a Timareta butterfly resting on a flower"))
        .tools(Arrays.asList(searchTool))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    searchTool := interactions.GoogleSearch{
        SearchTypes: []interactions.GoogleSearchSearchType{
            interactions.GoogleSearchSearchTypeWebSearch,
            interactions.GoogleSearchSearchTypeImageSearch,
        },
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput("A detailed painting of a Timareta butterfly resting on a flower"),
            Tools: []interactions.Tool{
                interactions.NewTool(searchTool),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    _ = res
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "A detailed painting of a Timareta butterfly resting on a flower",
    "tools": [{"type": "google_search", "search_types": ["web_search", "image_search"]}]
  }'
```

:::

**显示要求**

当你在 Google 搜索接地中使用图片搜索时，你必须显示
来自 `google_search_result` 步骤的 `search_suggestions`。完整的使用
要求详见
[服务条款](/docs/terms#grounding-with-google-search)。

**响应**

对于使用图片搜索的接地响应，API 会在响应步骤中返回内联引用
和归属元数据：

* **`url_citation` 注释**：`model_output` 内文本内容块上的内联引用，
  将生成的内容链接到其来源。

* **`google_search_result`**：包含 `search_suggestions`，一段用于在 UI 中渲染搜索建议的 HTML
  片段。

### 视频到图像生成（Nano Banana 3、Nano Banana 2.1、3.1 Flash 和 3.1 Flash Lite）

:::note
此功能适用于 Gemini Nano Banana 3、Gemini Nano Banana 2.1、Gemini 3.1 Flash Image 和 Gemini 3.1 Flash Lite Image 模型。
:::

**视频到图像生成**允许你使用视频的上下文作为多模态参考来生成新图像。
这对于创建高质量的视频缩略图、电影
海报、摘要信息图或受视频场景启发的新艺术作品都很有用。

在生成过程中，模型会分析上下文中的视频帧，以提取
视觉主题和关键事件，然后将它们与你的文本提示词一起
合成输出图像。

你可以直接在 API 请求中传入公开的 [YouTube URL](/docs/video-understanding#youtube)，
或使用 [Files API](/docs/files) 上传本地视频文件。

:::tabs

@tab Python

```python
from google import genai
from google.genai import types
import base64

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {
            "type": "video",
            "uri": "https://www.youtube.com/watch?v=UTdfxFyOQTI",
            "mime_type": "video/mp4"
        },
        {"type": "text", "text": "Generate a poster image that captures the key themes of this video."}
    ],
    response_format={"type": "image", "aspect_ratio": "16:9"}
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("video_poster.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
                print("Image saved as video_poster.png")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      {
        type: "video",
        uri: "https://www.youtube.com/watch?v=UTdfxFyOQTI",
        mime_type: "video/mp4"
      },
      { type: "text", text: "Generate a poster image that captures the key themes of this video." }
    ],
    response_format: {
      type: "image",
      aspect_ratio: "16:9"
    }
  });

  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("video_poster.png", buffer);
        }
          console.log("Image saved as video_poster.png");
        }
      }
    }
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.VideoContent;
import com.google.genai.gaos.models.interactions.VideoContentMimeType;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

Content videoContent =
    VideoContent.builder()
        .uri("https://www.youtube.com/watch?v=UTdfxFyOQTI")
        .mimeType(VideoContentMimeType.VIDEO_MP4)
        .build();
Content textContent =
    TextContent.builder()
        .text("Generate a poster image that captures the key themes of this video.")
        .build();

List<Content> contents = Arrays.asList(videoContent, textContent);

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        ResponseFormat.of(
            ImageResponseFormat.builder()
                .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                .build()));

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .responseFormat(format)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content block : outputStep.content().get()) {
          if (block instanceof TextContent) {
            System.out.println(((TextContent) block).text().orElse(""));
          } else if (block instanceof ImageContent) {
            ImageContent img = (ImageContent) block;
            if (img.data().isPresent()) {
              byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("video_poster.png"), imgBytes);
              System.out.println("Image saved as video_poster.png");
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    contents := []interactions.Content{
        interactions.NewContent(interactions.VideoContent{
            URI:      genai.Ptr("https://www.youtube.com/watch?v=UTdfxFyOQTI"),
            MimeType: interactions.VideoContentMimeTypeVideoMp4.ToPointer(),
        }),
        interactions.NewContent(interactions.TextContent{
            Text: "Generate a poster image that captures the key themes of this video.",
        }),
    }

    format := interactions.NewCreateModelInteractionResponseFormat(
        interactions.NewResponseFormat(interactions.ImageResponseFormat{
            AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
        }),
    )

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:          interactions.Model("gemini-nano-banana-3"),
            Input:          interactions.NewInteractionsInput(contents),
            ResponseFormat: genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, block := range step.ModelOutputStep.Content {
                if block.TextContent != nil {
                    fmt.Println(block.TextContent.Text)
                } else if block.ImageContent != nil && block.ImageContent.Data != nil {
                    imgBytes, err := base64.StdEncoding.DecodeString(*block.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("video_poster.png", imgBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                    fmt.Println("Image saved as video_poster.png")
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": [
      {
        "type": "video",
        "uri": "https://www.youtube.com/watch?v=UTdfxFyOQTI",
        "mime_type": "video/mp4"
      },
      {
        "type": "text",
        "text": "Generate a poster image that captures the key themes of this video."
      }
    ],
    "response_format": {
      "type": "image",
      "aspect_ratio": "16:9"
    }
  }'
```

@tab CLI

```bash
gemini-api image "Generate a poster image that captures the key themes of this video." \
  -i "https://www.youtube.com/watch?v=UTdfxFyOQTI" \
  --aspect-ratio 16:9 \
  --out video_poster.png
```

:::

![AI 根据 YouTube 视频生成的图表](https://www.gstatic.com/cloud-cms/f0d79a97f2742cf79b96cc961e8625bb.jpg)### 生成高达 8K 分辨率的图像

Nano Banana 图像模型默认生成 1K 图像，并支持 2K 和 4K
输出。Gemini Nano Banana 3（`gemini-nano-banana-3`）还支持 8K 输出，
Gemini 3.1 Flash Image 支持 512px（0.5K）输出（Gemini Nano Banana 3
或 Gemini Nano Banana 2.1 不支持）。要选择分辨率，请在
`response_format` 中设置 `image_size`。

请使用大写 `K`（`1K`、`2K`、`4K` 或 `8K`）。小写值（例如
`1k`）会被拒绝。使用 `"8K"` 的请求需要 `v1beta` API 版本
（Python 中为 `http_options={"api_version": "v1beta"}`，
JavaScript 中为 `{ httpOptions: { apiVersion: "v1beta" } }`）。由于 `8K`
输出会返回更大的负载并需要额外的放大时间，
请将客户端超时配置为 300 秒或更长。

:::tabs

@tab Python

```python
from google import genai
from google.genai import types
import base64

prompt = "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English."

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=prompt,
    response_format={
        "type": "image",
        "mime_type": "image/jpeg",
        "aspect_ratio": "1:1",
        "image_size": "1K"
    },
)

print(interaction.output_text)

with open("butterfly.png", "wb") as f:
    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English.",
    response_format: {
      type: "image",
      mime_type: "image/jpeg",
      aspect_ratio: "1:1",
      image_size: "1K",
    },
  });

  console.log(interaction.output_text);

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, 'base64');
    fs.writeFileSync('butterfly.png', buffer);
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
import com.google.genai.gaos.models.interactions.ImageResponseFormatImageSize;
import com.google.genai.gaos.models.interactions.ImageResponseFormatMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

String prompt =
    "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English.";

Client client = new Client();

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        ResponseFormat.of(
            ImageResponseFormat.builder()
                .mimeType(ImageResponseFormatMimeType.IMAGE_JPEG)
                .aspectRatio(ImageResponseFormatAspectRatio.of("1:1"))
                .imageSize(ImageResponseFormatImageSize.ONE_K)
                .build()));

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.of(prompt))
        .responseFormat(format)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

System.out.println(interaction.outputText().orElse(""));

if (interaction.outputImage().isPresent()
    && interaction.outputImage().get().data().isPresent()) {
  byte[] imageBytes =
      Base64.getDecoder().decode(interaction.outputImage().get().data().get());
  Files.write(Paths.get("butterfly.png"), imageBytes);
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    prompt := "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English."

    format := interactions.NewCreateModelInteractionResponseFormat(
        interactions.NewResponseFormat(interactions.ImageResponseFormat{
            MimeType:    interactions.ImageResponseFormatMimeTypeImageJpeg.ToPointer(),
            AspectRatio: interactions.ImageResponseFormatAspectRatio("1:1").ToPointer(),
            ImageSize:   interactions.ImageResponseFormatImageSizeOneK.ToPointer(),
        }),
    )

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:          interactions.Model("gemini-nano-banana-3"),
            Input:          interactions.NewInteractionsInput(prompt),
            ResponseFormat: genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }

    if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
        imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
        if err != nil {
            log.Fatal(err)
        }
        if err := os.WriteFile("butterfly.png", imageBytes, 0644); err != nil {
            log.Fatal(err)
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English.",
    "response_format": {
      "type": "image",
      "mime_type": "image/jpeg",
      "aspect_ratio": "1:1",
      "image_size": "1K"
    }
  }'
```

@tab CLI

```bash
gemini-api image "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English." \
  --output-mime-type image/jpeg \
  --aspect-ratio 1:1 \
  --image-size 1K \
  --out butterfly.jpg
```

:::

**下例**是由该提示词生成的示例图像：

![AI 生成的达芬奇风格解剖素描，描绘一只被解剖的君主斑蝶
蝴蝶。](https://www.gstatic.com/cloud-cms/c111455910e372aa2c46d7cb7b0c5d85.png)### 思考过程

Gemini 3 图像模型是思考模型，会为复杂提示词使用推理过程
（“思考”）。此功能默认启用，
在 API 中无法禁用。要详细了解思考过程，请参阅
[Gemini 思考](/docs/thinking) 指南。

模型最多会生成两张中间图像来测试构图和逻辑。
“思考”中的最后一张图像也是最终渲染的图像。

你可以查看引导最终图像产出的思考内容。

:::tabs

@tab Python

```python
for step in interaction.steps:
    if step.type == "thought":
        for content_block in step.summary:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                image = Image.open(io.BytesIO(base64.b64decode(content_block.data)))
                image.show()
```

@tab JavaScript

```javascript
for (const step of interaction.steps) {
  if (step.type === "thought") {
    for (const contentBlock of step.summary) {
      if (contentBlock.type === "text") {
        console.log(contentBlock.text);
      } else if (contentBlock.type === "image") {
        if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("thought_image.png", buffer);
        }
      }
    }
  }
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.ThoughtStep;
import com.google.genai.gaos.models.interactions.ThoughtSummaryContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "A futuristic city built inside a giant glass bottle floating in space"))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ThoughtStep) {
      ThoughtStep thoughtStep = (ThoughtStep) step;
      if (thoughtStep.summary().isPresent()) {
        for (ThoughtSummaryContent contentBlock : thoughtStep.summary().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("thought_image.png"), imgBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput("A futuristic city built inside a giant glass bottle floating in space"),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ThoughtStep != nil {
            for _, contentBlock := range step.ThoughtStep.Summary {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("thought_image.png", imgBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

:::

#### 交错的文本和图像

标准图像生成模型只输出图像，而某些高级 Gemini
3 模型（例如 `gemini-3-pro-image`）可以生成交错
内容——比如在同一响应中包含文本块和
插图的故事或操作指南。

由于输出复杂且交错，`.output_image` 或 `.output_text` 等便捷属性
无法捕获完整序列。要访问
并保存交错内容，你必须手动遍历 `steps`：

:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-3-pro-image",
    input="Write the story of the lifecycle of a monarch butterfly, interleave illustrations",
)

image_counter = 1
for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                filename = f"butterfly_lifecycle_{image_counter}.png"
                with open(filename, "wb") as f:
                    f.write(base64.b64decode(content_block.data))
                print(f"\n[Saved illustration: {filename}]\n")
                image_counter += 1
```

@tab JavaScript

```javascript
const interaction = await ai.interactions.create({
    model: "gemini-3-pro-image",
    input: "Write the story of the lifecycle of a monarch butterfly, interleave illustrations",
});

let imageCounter = 1;
for (const step of interaction.steps) {
  if (step.type === "model_output") {
    for (const contentBlock of step.content || []) {
      if (contentBlock.type === "text") {
        console.log(contentBlock.text);
      } else if (contentBlock.type === "image") {
        const buffer = Buffer.from(contentBlock.data, "base64");
        const filename = `butterfly_lifecycle_${imageCounter}.png`;
        fs.writeFileSync(filename, buffer);
        console.log(`\n[Saved illustration: ${filename}]\n`);
        imageCounter++;
      }
    }
  }
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3-pro-image"))
        .input(
            InteractionsInput.of(
                "Write the story of the lifecycle of a monarch butterfly, interleave illustrations"))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

int imageCounter = 1;
if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              String filename = String.format("butterfly_lifecycle_%d.png", imageCounter);
              byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get(filename), imgBytes);
              System.out.printf("%n[Saved illustration: %s]%n", filename);
              imageCounter++;
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-3-pro-image"),
            Input: interactions.NewInteractionsInput("Write the story of the lifecycle of a monarch butterfly, interleave illustrations"),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    imageCounter := 1
    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    filename := fmt.Sprintf("butterfly_lifecycle_%d.png", imageCounter)
                    imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile(filename, imgBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                    fmt.Printf("\n[Saved illustration: %s]\n", filename)
                    imageCounter++
                }
            }
        }
    }
}
```

:::

#### 控制思考级别

借助 Gemini Nano Banana 3、Gemini Nano Banana 2.1、Gemini 3.1 Flash Image 和
Gemini 3.1 Flash Lite Image，你可以控制模型使用的思考量，
以平衡质量和延迟：

| 模型 | 支持的思考级别 | 默认值 |
| :--- | :--- | :--- |
| **Gemini Nano Banana 3** | `minimal`、`medium`、`high` | `medium` |
| **Gemini Nano Banana 2.1** | `minimal`、`medium`、`high` | `medium` |
| **Gemini 3.1 Flash Image** | `minimal`、`high` | `minimal` |
| **Gemini 3.1 Flash Lite Image** | `minimal`、`high` | `minimal` |

较低的级别（`minimal` 和 `medium`）可减少延迟。较高的级别（`high`）
有助于处理密集版式、多对象分割和复杂的图层拆分。

:::tabs

@tab Python

```python
from google import genai
from PIL import Image
import base64
import io

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="A futuristic city built inside a giant glass bottle floating in space",
    generation_config={"thinking_level": "high"},
)

print(interaction.output_text)

image = Image.open(io.BytesIO(base64.b64decode(interaction.output_image.data)))

image.show()
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "A futuristic city built inside a giant glass bottle floating in space",
    generation_config: { thinking_level: "high" },
  });

  console.log(interaction.output_text);

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, 'base64');
    fs.writeFileSync('image.png', buffer);
  }
}
await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GenerationConfig;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ThinkingLevel;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "A futuristic city built inside a giant glass bottle floating in space"))
        .generationConfig(GenerationConfig.builder().thinkingLevel(ThinkingLevel.HIGH).build())
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

System.out.println(interaction.outputText().orElse(""));

if (interaction.outputImage().isPresent()
    && interaction.outputImage().get().data().isPresent()) {
  byte[] imageBytes =
      Base64.getDecoder().decode(interaction.outputImage().get().data().get());
  Files.write(Paths.get("futuristic_city.png"), imageBytes);
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput("A futuristic city built inside a giant glass bottle floating in space"),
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

    if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
        imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
        if err != nil {
            log.Fatal(err)
        }
        if err := os.WriteFile("futuristic_city.png", imageBytes, 0644); err != nil {
            log.Fatal(err)
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "A futuristic city built inside a giant glass bottle floating in space",
    "generation_config": {
      "thinking_level": "high"
    }
  }'
```

@tab CLI

```bash
gemini-api image "A futuristic city built inside a giant glass bottle floating in space" \
  --body '{"generation_config":{"thinking_level":"high"}}' \
  --out bottle_city.png
```

:::

**请注意**，对于思考模型，思考 token 默认会计费，因为无论你是否查看该过程，
[思考过程](/docs/image-generation#thinking-process) 默认都会发生。

:::note
Nano Banana 图像生成模型不支持
`generation_config.max_output_tokens`，因此请在图像生成
请求中省略该参数。此参数不会限制图像 token 或计费输出，设置
它可能导致请求不完整或失败。请使用
`generation_config.thinking_level` 和 `response_format.image_size` 来控制
推理深度、延迟和输出 token。
:::

## 其他图像生成模式

尽管大多数用例推荐使用 Nano Banana 图像生成模型，
你也可以探索专用的图像生成模型：

* **Imagen**：Google 早期的文本到图像模型（已关停）。

* **[Veo](/docs/video)**：Google 的视频生成模型。

## 批量生成图像

本页描述的所有图像生成能力也都可以
使用 [Batch API](/docs/batch-api) 作为批处理作业运行。

## 提示词指南与策略

本节提供常见图像生成
和编辑工作流的提示词示例与模板。每个示例都包含一个可复用的模板和一份
适用于 Interactions API 的示例提示词。

### 生成图像的提示词

以下示例展示如何使用文本提示词生成各种类型的
图像。

#### 1. 照片级真实场景

用丰富的细节描述场景。描述越具体，你对结果的控制力
就越强。

:::tabs

@tab 模板

```none
A photorealistic [type of shot] of a [subject description] in a [setting
description]. [Description of the light]. Shot from a [camera angle]
with a [lens type].
```

@tab 提示词

```none
A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9.
```

@tab Python

```python
from google import genai
from google.genai import types
import base64

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9.",
    response_format=[
        {
            "type": "image",
            "mime_type": "image/jpeg",
            "aspect_ratio": "16:9",
        }
    ],
)

print(interaction.output_text)

with open("coral_reef.png", "wb") as f:

    f.write(base64.b64decode(interaction.output_image.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9.",
    response_format: [
      {
        type: "image",
        mime_type: "image/jpeg",
        aspect_ratio: "16:9",
      }
    ],
  });
  console.log(interaction.output_text);

  if (interaction.output_image && interaction.output_image.data) {
    const buffer = Buffer.from(interaction.output_image.data, 'base64');
    fs.writeFileSync('coral_reef.png', buffer);
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
import com.google.genai.gaos.models.interactions.ImageResponseFormatMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;

Client client = new Client();

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        Arrays.asList(
            ResponseFormat.of(
                ImageResponseFormat.builder()
                    .mimeType(ImageResponseFormatMimeType.IMAGE_JPEG)
                    .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                    .build())));

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9."))
        .responseFormat(format)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

System.out.println(interaction.outputText().orElse(""));

if (interaction.outputImage().isPresent()
    && interaction.outputImage().get().data().isPresent()) {
  byte[] imageBytes =
      Base64.getDecoder().decode(interaction.outputImage().get().data().get());
  Files.write(Paths.get("coral_reef.png"), imageBytes);
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    format := interactions.NewCreateModelInteractionResponseFormat([]interactions.ResponseFormat{
        interactions.NewResponseFormat(interactions.ImageResponseFormat{
            MimeType:    interactions.ImageResponseFormatMimeTypeImageJpeg.ToPointer(),
            AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
        }),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:          interactions.Model("gemini-nano-banana-3"),
            Input:          interactions.NewInteractionsInput("A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9."),
            ResponseFormat: genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }

    if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
        imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
        if err != nil {
            log.Fatal(err)
        }
        if err := os.WriteFile("coral_reef.png", imageBytes, 0644); err != nil {
            log.Fatal(err)
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9.",
    "response_format": {
      "type": "image",
      "mime_type": "image/jpeg",
      "aspect_ratio": "16:9"
    }
  }'
```

:::

#### 2. 风格化插画与贴纸

描述艺术风格、主体和媒介。要具体说明视觉
细节（粗线条、颜色等），以获得一致的结果。要生成
透明背景而非白色背景的贴纸，请在 `gemini-nano-banana-3` 上将
`response_format.background` 设为 `"transparent"`（参见
[原生 Alpha 透明](/docs/image-generation#native-alpha-transparency)）。

:::tabs

@tab 模板

```none
A [style] of a [subject, with details about accessories or actions]
doing [activity]. The design features [visual qualities, e.g., bold outlines,
cel-shading, etc.] and [color/background preference].
```

@tab 提示词

```none
A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white.
```

@tab Python

```python
from google import genai
import base64

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white.",
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("red_panda_sticker.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white.",
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("red_panda_sticker.png", buffer);
        }
        }
      }
    }
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white."))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("red_panda_sticker.png"), imgBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput("A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white."),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("red_panda_sticker.png", imgBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It is munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white."
  }'
```

:::

![一张可爱风格的快乐小熊猫贴纸……](https://www.gstatic.com/cloud-cms/239971d11d553532aaf0f70ca49f30ef.png)#### 3. 图像中的准确文本

Gemini 擅长渲染文本。请明确说明文本内容、字体风格
（用描述性语言）以及整体设计。如需专业素材生产，
请使用 Gemini 3 Pro Image。

:::tabs

@tab 模板

```none
Create a [image type] for [brand/concept] with the text "[text to render]"
in a [font style]. The design should be [style description], with a
[color scheme].
```

@tab 提示词

```none
Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way.
```

@tab Python

```python
from google import genai
import base64

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way.",
    response_format={"type": "image", "aspect_ratio": "1:1"},
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("logo_example.jpg", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way.",
    response_format: { type: "image", aspect_ratio: "1:1" },
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("logo_example.jpg", buffer);
        }
        }
      }
    }
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

Client client = new Client();

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        ResponseFormat.of(
            ImageResponseFormat.builder()
                .aspectRatio(ImageResponseFormatAspectRatio.of("1:1"))
                .build()));

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way."))
        .responseFormat(format)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("logo_example.jpg"), imgBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    format := interactions.NewCreateModelInteractionResponseFormat(
        interactions.NewResponseFormat(interactions.ImageResponseFormat{
            AspectRatio: interactions.ImageResponseFormatAspectRatio("1:1").ToPointer(),
        }),
    )

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:          interactions.Model("gemini-nano-banana-3"),
            Input:          interactions.NewInteractionsInput("Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way."),
            ResponseFormat: genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("logo_example.jpg", imgBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "Create a modern, minimalist logo for a coffee shop called The Daily Grind. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way.",
    "response_format": {
      "type": "image",
      "aspect_ratio": "1:1"
    }
  }'
```

:::

![为一家名为
'The Daily Grind' 的咖啡店创建现代极简徽标……](https://www.gstatic.com/cloud-cms/f501e05c7e3dbb96395eb156fa3faeb4.jpg)#### 4. 产品样机与商业摄影

非常适合为电商、广告或品牌创建干净、专业的产品图。

:::tabs

@tab 模板

```none
A high-resolution, studio-lit product photograph of a [product description]
on a [background surface/description]. The lighting is a [lighting setup,
e.g., three-point softbox setup] to [lighting purpose]. The camera angle is
a [angle type] to showcase [specific feature]. Ultra-realistic, with sharp
focus on [key detail]. [Aspect ratio].
```

@tab 提示词

```none
A high-resolution, studio-lit product photograph of a minimalist ceramic
coffee mug in matte black, presented on a polished concrete surface. The
lighting is a three-point softbox setup designed to create soft, diffused
highlights and eliminate harsh shadows. The camera angle is a slightly
elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with
sharp focus on the steam rising from the coffee. Square image.
```

@tab Python

```python
from google import genai
import base64

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image.",
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("product_mockup.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image.",
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("product_mockup.png", buffer);
        }
        }
      }
    }
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image."))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("product_mockup.png"), imgBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput("A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image."),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("product_mockup.png", imgBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image."
  }'
```

:::

![一张极简陶瓷
咖啡杯的高分辨率影棚打光产品照片……](https://www.gstatic.com/cloud-cms/4c77e8a2b3655d5d94b134b073b976c2.png)#### 5. 极简与负空间设计

非常适合创建将在其上叠加文本的网站、演示文稿或营销
素材背景。

:::tabs

@tab 模板

```none
A minimalist composition featuring a single [subject] positioned in the
[bottom-right/top-left/etc.] of the frame. The background is a vast, empty
[color] canvas, creating significant negative space. Soft, subtle lighting.
[Aspect ratio].
```

@tab 提示词

```none
A minimalist composition featuring a single, delicate red maple leaf
positioned in the bottom-right of the frame. The background is a vast, empty
off-white canvas, creating significant negative space for text. Soft,
diffused lighting from the top left. Square image.
```

@tab Python

```python
from google import genai
import base64

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image.",
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("minimalist_design.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image.",
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("minimalist_design.png", buffer);
        }
        }
      }
    }
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image."))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("minimalist_design.png"), imgBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput("A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image."),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("minimalist_design.png", imgBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image."
  }'
```

:::

![一张极简构图的单片精致红枫叶……](https://www.gstatic.com/cloud-cms/eabdf57912bb9e3412cb7ae92f1e7ce6.png)#### 6. 连续艺术（漫画分格 / 故事板）

基于角色一致性和场景描述来创建用于视觉叙事的画面。
为了文本准确性和叙事能力，这些提示词最适合搭配 Gemini 3 Pro 和 Gemini 3.1 Flash Image 使用。

:::tabs

@tab 模板

```none
Make a 3 panel comic in a [style]. Put the character in a [type of scene].
```

@tab 提示词

```none
Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene.
```

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

with open('/path/to/your/man_in_white_glasses.jpg', 'rb') as f:
    image_bytes = f.read()
text_input = "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene."

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "text", "text": text_input},
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/jpeg"
        }
    ],
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("comic_panel.jpg", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const imagePath = "/path/to/your/man_in_white_glasses.jpg";
  const imageData = fs.readFileSync(imagePath);
  const base64Image = imageData.toString("base64");

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "text", text: "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene." },
      {
        type: "image",
        mime_type: "image/jpeg",
        data: base64Image
      },
    ],
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("comic_panel.jpg", buffer);
        }
        }
      }
    }
  }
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
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/man_in_white_glasses.jpg"));
String base64Image = Base64.getEncoder().encodeToString(imageBytes);
String textInput =
    "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene.";

Content textContent = TextContent.builder().text(textInput).build();
Content imageContent =
    ImageContent.builder()
        .data(base64Image)
        .mimeType(ImageContentMimeType.IMAGE_JPEG)
        .build();

List<Content> contents = Arrays.asList(textContent, imageContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] outBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("comic_panel.jpg"), outBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    imageBytes, err := os.ReadFile("/path/to/your/man_in_white_glasses.jpg")
    if err != nil {
        log.Fatal(err)
    }
    base64Image := base64.StdEncoding.EncodeToString(imageBytes)
    textInput := "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene."

    contents := []interactions.Content{
        interactions.NewContent(interactions.TextContent{
            Text: textInput,
        }),
        interactions.NewContent(interactions.ImageContent{
            Data:     genai.Ptr(base64Image),
            MimeType: interactions.ImageContentMimeTypeImageJpeg.ToPointer(),
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput(contents),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("comic_panel.jpg", outBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": [
      {"type": "text", "text": "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene."},
      {"type": "image", "data": "[BASE64_IMAGE_DATA]", "mime_type": "image/jpeg"}
    ]
  }'
```

:::

| 输入 | 输出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/75f6d00e713587601b3fde0d1ce3f39f.jpg) 输入图像 | ![](https://www.gstatic.com/cloud-cms/aa62e80cd0c43fa1a4f086d3e4c720fb.jpg) 制作一幅粗粝、黑色艺术风格的 3 格漫画…… |

#### 7. 使用 Google 搜索接地

使用 Google 搜索基于近期或实时信息生成图像。
这适用于新闻、天气和其他时效性话题。

:::tabs

@tab 提示词

```none
Make a simple but stylish graphic of last night's Arsenal game in the Champion's League
```

@tab Python

```python
from google import genai
from google.genai import types
import base64

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Make a simple but stylish graphic of last night's Arsenal game in the Champion's League",
    tools=[{"type": "google_search"}],
    response_format={"type": "image", "aspect_ratio": "16:9"},
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("football-score.jpg", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: "Make a simple but stylish graphic of last night's Arsenal game in the Champion's League",
    tools: [{ type: "google_search" }],
    response_format: { type: "image", aspect_ratio: "16:9", image_size: "2K" },
  });

  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("football-score.jpg", buffer);
        }
        }
      }
    }
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;

Client client = new Client();

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        ResponseFormat.of(
            ImageResponseFormat.builder()
                .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                .build()));

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "Make a simple but stylish graphic of last night's Arsenal game in the Champion's League"))
        .tools(Arrays.asList(new GoogleSearch()))
        .responseFormat(format)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("football-score.jpg"), imgBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    format := interactions.NewCreateModelInteractionResponseFormat(
        interactions.NewResponseFormat(interactions.ImageResponseFormat{
            AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
        }),
    )

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput("Make a simple but stylish graphic of last night's Arsenal game in the Champion's League"),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.GoogleSearch{}),
            },
            ResponseFormat: genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("football-score.jpg", imgBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "Make a simple but stylish graphic of last nights Arsenal game in the Champions League",
    "tools": [{"type": "google_search"}],
    "response_format": {
      "type": "image",
      "aspect_ratio": "16:9"
    }
  }'
```

:::

![AI 生成的阿森纳足球比分图](https://www.gstatic.com/cloud-cms/ab8ab85b1d93b1802adeb3ea7c3b8bea.jpg)### 用于编辑图像的提示词

这些示例展示如何配合文本提示词提供图像，以进行
编辑、合成和风格迁移。

#### 1. 添加和移除元素

提供一张图像并描述你的更改。模型将匹配原始
图像的风格、光照和视角。

:::tabs

@tab 模板

```none
Using the provided image of [subject], please [add/remove/modify] [element]
to/from the scene. Ensure the change is [description of how the change should
integrate].
```

@tab 提示词

```none
"Using the provided image of my cat, please add a small, knitted wizard hat
on its head. Make it look like it's sitting comfortably and matches the soft
lighting of the photo."
```

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

with open('/path/to/your/cat_photo.png', 'rb') as f:
    image_bytes = f.read()
text_input = """Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off."""

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "text", "text": text_input},
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/png"
        }
    ],
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("cat_with_hat.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const imagePath = "/path/to/your/cat_photo.png";
  const imageData = fs.readFileSync(imagePath);
  const base64Image = imageData.toString("base64");

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      { type: "text", text: "Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off." },
      {
        type: "image",
        mime_type: "image/png",
        data: base64Image
      },
    ],
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("cat_with_hat.png", buffer);
        }
        }
      }
    }
  }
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
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/cat_photo.png"));
String base64Image = Base64.getEncoder().encodeToString(imageBytes);
String textInput =
    "Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off.";

Content textContent = TextContent.builder().text(textInput).build();
Content imageContent =
    ImageContent.builder()
        .data(base64Image)
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();

List<Content> contents = Arrays.asList(textContent, imageContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] outBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("cat_with_hat.png"), outBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    imageBytes, err := os.ReadFile("/path/to/your/cat_photo.png")
    if err != nil {
        log.Fatal(err)
    }
    base64Image := base64.StdEncoding.EncodeToString(imageBytes)
    textInput := "Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off."

    contents := []interactions.Content{
        interactions.NewContent(interactions.TextContent{
            Text: textInput,
        }),
        interactions.NewContent(interactions.ImageContent{
            Data:     genai.Ptr(base64Image),
            MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput(contents),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("cat_with_hat.png", outBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -d "{
      \"model\": \"gemini-nano-banana-3\",
      \"input\": [
            {\"type\": \"text\", \"text\": \"Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off.\"},
            {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA]\"}
        ]
    }"
```

:::

| 输入 | 输出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/4a26c9e6a813d316fcc515db9c6721e8.png) 一张毛茸茸姜黄色猫咪的照片级真实图像…… | ![](https://www.gstatic.com/cloud-cms/aaf4ca309bb3731c7a607e89dddd8a7a.png) 使用提供的小猫图像，请添加一顶小巧的针织巫师帽…… |

#### 2. 修复（语义掩膜）

以对话方式定义“掩膜”，以编辑图像的特定部分，
同时保持其余部分不变。

:::tabs

@tab 模板

```none
Using the provided image, change only the [specific element] to [new
element/description]. Keep everything else in the image exactly the same,
preserving the original style, lighting, and composition.
```

@tab 提示词

```none
"Using the provided image of a living room, change only the blue sofa to be
a vintage, brown leather chesterfield sofa. Keep the rest of the room,
including the pillows on the sofa and the lighting, unchanged."
```

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

with open('/path/to/your/living_room.png', 'rb') as f:
    image_bytes = f.read()
text_input = """Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged."""

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/png"
        },
        {"type": "text", "text": text_input}
    ],
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("living_room_edited.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const imagePath = "/path/to/your/living_room.png";
  const imageData = fs.readFileSync(imagePath);
  const base64Image = imageData.toString("base64");

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      {
        type: "image",
        mime_type: "image/png",
        data: base64Image
      },
      { type: "text", text: "Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged." },
    ],
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("living_room_edited.png", buffer);
        }
        }
      }
    }
  }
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
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/living_room.png"));
String base64Image = Base64.getEncoder().encodeToString(imageBytes);
String textInput =
    "Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged.";

Content imageContent =
    ImageContent.builder()
        .data(base64Image)
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();
Content textContent = TextContent.builder().text(textInput).build();

List<Content> contents = Arrays.asList(imageContent, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] outBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("living_room_edited.png"), outBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    imageBytes, err := os.ReadFile("/path/to/your/living_room.png")
    if err != nil {
        log.Fatal(err)
    }
    base64Image := base64.StdEncoding.EncodeToString(imageBytes)
    textInput := "Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged."

    contents := []interactions.Content{
        interactions.NewContent(interactions.ImageContent{
            Data:     genai.Ptr(base64Image),
            MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
        }),
        interactions.NewContent(interactions.TextContent{
            Text: textInput,
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput(contents),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("living_room_edited.png", outBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -d "{
      \"model\": \"gemini-nano-banana-3\",
      \"input\": [
        {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA]\"},
        {\"type\": \"text\", \"text\": \"Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged.\"}
      ]
    }"
```

:::

| 输入 | 输出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/c4bc515821aabf9438b4140dd581ee04.png) 一间现代且采光良好的客厅的广角照片…… | ![](https://www.gstatic.com/cloud-cms/50e14b41157a17030d665ec71fbe17e0.png) 使用提供的客厅图像，仅将蓝色沙发更换为复古棕色皮革切斯特菲尔德沙发…… |

#### 3. 风格迁移

提供一张图像，并要求模型以不同的艺术风格
重现其内容。

:::tabs

@tab 模板

```none
Transform the provided photograph of [subject] into the artistic style of [artist/art style]. Preserve the original composition but render it with [description of stylistic elements].
```

@tab 提示词

```none
"Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows."
```

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

with open('/path/to/your/city.png', 'rb') as f:
    image_bytes = f.read()
text_input = """Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows."""

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {
            "type": "image",
            "data": base64.b64encode(image_bytes).decode('utf-8'),
            "mime_type": "image/png"
        },
        {"type": "text", "text": text_input}
    ],
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("city_style_transfer.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});
  const imageData = fs.readFileSync("/path/to/your/city.png");
  const base64Image = imageData.toString("base64");

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      {
        type: "image",
        mime_type: "image/png",
        data: base64Image
      },
      { type: "text", text: "Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows." },
    ],
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("city_style_transfer.png", buffer);
        }
        }
      }
    }
  }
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
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/city.png"));
String base64Image = Base64.getEncoder().encodeToString(imageBytes);
String textInput =
    "Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows.";

Content imageContent =
    ImageContent.builder()
        .data(base64Image)
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();
Content textContent = TextContent.builder().text(textInput).build();

List<Content> contents = Arrays.asList(imageContent, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] outBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("city_style_transfer.png"), outBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    imageBytes, err := os.ReadFile("/path/to/your/city.png")
    if err != nil {
        log.Fatal(err)
    }
    base64Image := base64.StdEncoding.EncodeToString(imageBytes)
    textInput := "Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows."

    contents := []interactions.Content{
        interactions.NewContent(interactions.ImageContent{
            Data:     genai.Ptr(base64Image),
            MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
        }),
        interactions.NewContent(interactions.TextContent{
            Text: textInput,
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput(contents),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("city_style_transfer.png", outBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -d "{
      \"model\": \"gemini-nano-banana-3\",
      \"input\": [
        {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA]\"},
        {\"type\": \"text\", \"text\": \"Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows.\"}
      ]
    }"
```

:::

| 输入 | 输出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/c6c7a301a3e30f428a159cd359f37827.png) 一张照片级真实的高分辨率照片，拍摄繁忙的城市街道…… | ![](https://www.gstatic.com/cloud-cms/e749119638b1abc50d2620ed76a60706.png) 将提供的现代城市街道夜景照片转换为…… |

#### 4. 高级合成：组合多张图像

提供多张图像作为上下文，以创建新的合成场景。这
非常适合产品样机或创意拼贴。

:::tabs

@tab 模板

```none
Create a new image by combining the elements from the provided images. Take
the [element from image 1] and place it with/on the [element from image 2].
The final image should be a [description of the final scene].
```

@tab 提示词

```none
"Create a professional e-commerce fashion photo. Take the blue floral dress
from the first image and let the woman from the second image wear it.
Generate a realistic, full-body shot of the woman wearing the dress, with
the lighting and shadows adjusted to match the outdoor environment."
```

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

with open('/path/to/your/dress.png', 'rb') as f:
    dress_bytes = f.read()
with open('/path/to/your/model.png', 'rb') as f:
    model_bytes = f.read()
text_input = """Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment."""

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {
            "type": "image",
            "data": base64.b64encode(dress_bytes).decode('utf-8'),
            "mime_type": "image/png"
        },
        {
            "type": "image",
            "data": base64.b64encode(model_bytes).decode('utf-8'),
            "mime_type": "image/png"
        },
        {"type": "text", "text": text_input}
    ],
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("fashion_ecommerce_shot.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const imagePath1 = "/path/to/your/dress.png";
  const imageData1 = fs.readFileSync(imagePath1);
  const base64Image1 = imageData1.toString("base64");
  const imagePath2 = "/path/to/your/model.png";
  const imageData2 = fs.readFileSync(imagePath2);
  const base64Image2 = imageData2.toString("base64");

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      {
        type: "image",
        mime_type: "image/png",
        data: base64Image1
      },
      {
        type: "image",
        mime_type: "image/png",
        data: base64Image2
      },
      { type: "text", text: "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment." },
    ],
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("fashion_ecommerce_shot.png", buffer);
        }
        }
      }
    }
  }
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
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] dressBytes = Files.readAllBytes(Paths.get("/path/to/your/dress.png"));
byte[] modelBytes = Files.readAllBytes(Paths.get("/path/to/your/model.png"));
String textInput =
    "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.";

Content dressContent =
    ImageContent.builder()
        .data(Base64.getEncoder().encodeToString(dressBytes))
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();
Content modelContent =
    ImageContent.builder()
        .data(Base64.getEncoder().encodeToString(modelBytes))
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();
Content textContent = TextContent.builder().text(textInput).build();

List<Content> contents = Arrays.asList(dressContent, modelContent, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] outBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("fashion_ecommerce_shot.png"), outBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    dressBytes, err := os.ReadFile("/path/to/your/dress.png")
    if err != nil {
        log.Fatal(err)
    }
    modelBytes, err := os.ReadFile("/path/to/your/model.png")
    if err != nil {
        log.Fatal(err)
    }
    textInput := "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment."

    contents := []interactions.Content{
        interactions.NewContent(interactions.ImageContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(dressBytes)),
            MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
        }),
        interactions.NewContent(interactions.ImageContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(modelBytes)),
            MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
        }),
        interactions.NewContent(interactions.TextContent{
            Text: textInput,
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput(contents),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("fashion_ecommerce_shot.png", outBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -d "{
      \"model\": \"gemini-nano-banana-3\",
      \"input\": [
            {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA_1]\"},
            {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA_2]\"},
            {\"type\": \"text\", \"text\": \"Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.\"}
      }]
    }"
```

:::

| 输入 1 | 输入 2 | 输出 |
| --- | --- | --- |
| ![](https://www.gstatic.com/cloud-cms/ef38320013ceae07bd42686c364a16a3.png) 中性背景上的一条蓝色花卉夏日连衣裙 | ![](https://www.gstatic.com/cloud-cms/39a9891907e0a1b80ecb168c32bda34d.png) 一位梳着发髻的女性全身照…… | ![](https://www.gstatic.com/cloud-cms/e6ea1787bd4158e76d6490d18301d7fd.png) 一位身穿蓝色花卉夏日连衣裙的女性置身户外场景中 |

#### 5. 高保真细节保留

为确保编辑过程中保留关键细节（如人脸或徽标），
请在编辑请求中非常详细地描述它们。

:::tabs

@tab 模板

```none
Using the provided images, place [element from image 2] onto [element from
image 1]. Ensure that the features of [element from image 1] remain
completely unchanged. The added element should [description of how the
element should integrate].
```

@tab 提示词

```none
"Take the first image of the woman with brown hair, blue eyes, and a neutral
expression. Add the logo from the second image onto her black t-shirt.
Ensure the woman's face and features remain completely unchanged. The logo
should look like it's naturally printed on the fabric, following the folds
of the shirt."
```

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

with open('/path/to/your/woman.png', 'rb') as f:
    woman_bytes = f.read()
with open('/path/to/your/logo.png', 'rb') as f:
    logo_bytes = f.read()
text_input = """Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt."""

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
      {"type": "image", "mime_type":"image/png", "data": base64.b64encode(woman_bytes).decode('utf-8')},
      {"type": "image", "mime_type":"image/png", "data": base64.b64encode(logo_bytes).decode('utf-8')},
      {"type": "text", "text": text_input}
    ],
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("woman_with_logo.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const imagePath1 = "/path/to/your/woman.png";
  const imageData1 = fs.readFileSync(imagePath1);
  const base64Image1 = imageData1.toString("base64");
  const imagePath2 = "/path/to/your/logo.png";
  const imageData2 = fs.readFileSync(imagePath2);
  const base64Image2 = imageData2.toString("base64");

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      {"type": "image", "mime_type":"image/png", "data": base64Image1},
      {"type": "image", "mime_type":"image/png", "data": base64Image2},
      {"type": "text", "text": "Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt."},
    ],
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("woman_with_logo.png", buffer);
        }
        }
      }
    }
  }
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
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] womanBytes = Files.readAllBytes(Paths.get("/path/to/your/woman.png"));
byte[] logoBytes = Files.readAllBytes(Paths.get("/path/to/your/logo.png"));
String textInput =
    "Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt.";

Content womanContent =
    ImageContent.builder()
        .data(Base64.getEncoder().encodeToString(womanBytes))
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();
Content logoContent =
    ImageContent.builder()
        .data(Base64.getEncoder().encodeToString(logoBytes))
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();
Content textContent = TextContent.builder().text(textInput).build();

List<Content> contents = Arrays.asList(womanContent, logoContent, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] outBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("woman_with_logo.png"), outBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    womanBytes, err := os.ReadFile("/path/to/your/woman.png")
    if err != nil {
        log.Fatal(err)
    }
    logoBytes, err := os.ReadFile("/path/to/your/logo.png")
    if err != nil {
        log.Fatal(err)
    }
    textInput := "Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt."

    contents := []interactions.Content{
        interactions.NewContent(interactions.ImageContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(womanBytes)),
            MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
        }),
        interactions.NewContent(interactions.ImageContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(logoBytes)),
            MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
        }),
        interactions.NewContent(interactions.TextContent{
            Text: textInput,
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput(contents),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("woman_with_logo.png", outBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -d "{
      \"model\": \"gemini-nano-banana-3\",
      \"input\": [
        {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA_1]\"},
        {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA_2]\"},
        {\"type\": \"text\", \"text\": \"Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt.\"}
      ]
    }"
```

:::

| 输入 1 | 输入 2 | 输出 |
| --- | --- | --- |
| ![](https://www.gstatic.com/cloud-cms/f1f3d04375e487bc630f1af0e2b081fb.png) 一位棕发蓝眼女性的职业头像照…… | ![](https://www.gstatic.com/cloud-cms/5c6702cf25e4707c890457d7b315f0b2.png) 带有字母 G 和 A 的现代品牌标识 | ![](https://www.gstatic.com/cloud-cms/2b6b85696ca48b750cffa82a29cf56b3.png) 取第一张棕发蓝眼、表情中性女性的图像…… |

#### 6. 让某物活起来

上传一张粗略的草图或画作，并让模型将其细化为
成品图像。

:::tabs

@tab 模板

```none
Turn this rough [medium] sketch of a [subject] into a [style description]
photo. Keep the [specific features] from the sketch but add [new details/materials].
```

@tab 提示词

```none
"Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting."
```

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

with open('/path/to/your/car_sketch.png', 'rb') as f:
    sketch_bytes = f.read()
text_input = """Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting."""

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
      {"type": "image", "mime_type":"image/png", "data": base64.b64encode(sketch_bytes).decode('utf-8')},
      {"type": "text", "text": text_input}
    ],
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("car_photo.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
  const ai = new GoogleGenAI({});

  const imagePath = "/path/to/your/car_sketch.png";
  const imageData = fs.readFileSync(imagePath);
  const base64Image = imageData.toString("base64");

  const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: [
      {"type": "image", "mime_type":"image/png", "data": base64Image},
      {"type": "text", "text": "Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting."},
    ],
  });
  for (const step of interaction.steps) {
    if (step.type === "model_output") {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === "text") {
          console.log(contentBlock.text);
        } else if (contentBlock.type === "image") {
          if (contentBlock.data) {
          const buffer = Buffer.from(contentBlock.data, "base64");
          fs.writeFileSync("car_photo.png", buffer);
        }
        }
      }
    }
  }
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
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] sketchBytes = Files.readAllBytes(Paths.get("/path/to/your/car_sketch.png"));
String textInput =
    "Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting.";

Content sketchContent =
    ImageContent.builder()
        .data(Base64.getEncoder().encodeToString(sketchBytes))
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();
Content textContent = TextContent.builder().text(textInput).build();

List<Content> contents = Arrays.asList(sketchContent, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] outBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("car_photo.png"), outBytes);
            }
          }
        }
      }
    }
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"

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

    sketchBytes, err := os.ReadFile("/path/to/your/car_sketch.png")
    if err != nil {
        log.Fatal(err)
    }
    textInput := "Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting."

    contents := []interactions.Content{
        interactions.NewContent(interactions.ImageContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(sketchBytes)),
            MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
        }),
        interactions.NewContent(interactions.TextContent{
            Text: textInput,
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-nano-banana-3"),
            Input: interactions.NewInteractionsInput(contents),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                    outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                    if err != nil {
                        log.Fatal(err)
                    }
                    if err := os.WriteFile("car_photo.png", outBytes, 0644); err != nil {
                        log.Fatal(err)
                    }
                }
            }
        }
    }
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -d "{
      \"model\": \"gemini-nano-banana-3\",
      \"input\": [
        {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA]\"},
        {\"type\": \"text\", \"text\": \"Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting.\"}
      ]
    }"
```

:::

| 输入 | 输出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/937f4ad9bbc91213c1b069acf78da4eb.jpg) 汽车的粗略草图 | ![](https://www.gstatic.com/cloud-cms/93d2f7208f11510ad185f0572c7ca616.jpg) 精致的汽车照片 |

#### 7. 角色一致性：360 视图

你可以通过迭代提示不同角度来生成角色的 360 度视图。
为获得最佳效果，请在后续提示词中包含先前生成的图像以保持
一致性。对于复杂姿态，请包含所选姿态的
参考图像。

:::tabs

@tab 模板

```none
A studio portrait of [person] against [background], [looking forward/in profile looking right/etc.]
```

@tab 提示词

```none
A studio portrait of this man against white, in profile looking right
```

@tab Python

```python
from google import genai
from PIL import Image
import base64

client = genai.Client()

with open('/path/to/your/man_in_white_glasses.jpg', 'rb') as f:
    image_bytes = f.read()
text_input = """A studio portrait of this man against white, in profile looking right"""

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
      {"type": "text", "text": text_input},
      {"type": "image", "mime_type":"image/png", "data": base64.b64encode(image_bytes).decode('utf-8')}
    ],
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
            elif content_block.type == "image":
                with open("man_right_profile.png", "wb") as f:
                    f.write(base64.b64decode(content_block.data))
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
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/man_in_white_glasses.jpg"));
String textInput = "A studio portrait of this man against white, in profile looking right";

Content textContent = TextContent.builder().text(textInput).build();
Content imageContent =
    ImageContent.builder()
        .data(Base64.getEncoder().encodeToString(imageBytes))
        .mimeType(ImageContentMimeType.IMAGE_PNG)
        .build();

List<Content> contents = Arrays.asList(textContent, imageContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

if (interaction.steps().isPresent()) {
  for (Step step : interaction.steps().get()) {
    if (step instanceof ModelOutputStep) {
      ModelOutputStep outputStep = (ModelOutputStep) step;
      if (outputStep.content().isPresent()) {
        for (Content contentBlock : outputStep.content().get()) {
          if (contentBlock instanceof TextContent) {
            System.out.println(((TextContent) contentBlock).text().orElse(""));
          } else if (contentBlock instanceof ImageContent) {
            ImageContent img = (ImageContent) contentBlock;
            if (img.data().isPresent()) {
              byte[] outBytes = Base64.getDecoder().decode(img.data().get());
              Files.write(Paths.get("man_right_profile.png"), outBytes);
            }
          }
        }
      }
    }
  }
}
```

:::

| 输入 | 输出 1 | 输出 2 |
| --- | --- | --- |
| ![](https://www.gstatic.com/cloud-cms/75f6d00e713587601b3fde0d1ce3f39f.jpg) 原始图像 | ![](https://www.gstatic.com/cloud-cms/2143d148c8ca3169e2d42869ab4af6a6.jpg) 戴白色眼镜男子向右看 | ![](https://www.gstatic.com/cloud-cms/91dd9874fa2cd0fe714418c9a4ba9f5c.jpg) 戴白色眼镜男子向前看 |

### 最佳实践

要将结果从优秀提升到卓越，请将这些专业
策略融入你的工作流。

* **高度具体：** 你提供的细节越多，控制力就越强。不要只说“奇幻盔甲”，而要这样描述：“华丽的精灵板甲，刻有银叶纹饰，高领，肩甲形似猎鹰翅膀。”

* **提供上下文和意图：** 解释图像的*用途*。模型对上下文的理解会影响最终输出。例如，“为一个高端极简护肤品牌创建徽标”会比只说“创建徽标”得到更好的结果。

* **迭代与优化：** 不要指望第一次就得到完美的图像。利用模型的对话特性做小幅修改。接着提出诸如“很好，但能把光照调得暖一点吗？”或“保持一切不变，但把角色的表情改得更严肃一些。”的后续提示词。

* **使用分步指令：** 对于包含许多元素的复杂场景，将提示词拆分为步骤。“首先，创建一个黎明时分宁静、雾蒙蒙的森林背景。然后，在前景中添加一个长满苔藓的古老石祭坛。最后，在祭坛上放一把发光的剑。”

* **使用“语义否定提示词”：** 与其说“没有汽车”，不如正面描述想要的场景：“一条空旷、荒凉、毫无交通迹象的街道。”

* **控制镜头：** 使用摄影和电影语言来控制构图。例如 `wide-angle shot`、`macro shot`、`low-angle perspective` 等术语。

## 局限性

* 为获得最佳性能，请使用以下语言：EN、ar-EG、de-DE、es-MX、fr-FR、hi-IN、id-ID、it-IT、ja-JP、ko-KR、pt-BR、ru-RU、ua-UA、vi-VN、zh-CN。

* 图像生成不支持音频输入。只有 Gemini Nano Banana 3、Gemini Nano Banana 2.1、Gemini 3.1 Flash Image 和 Gemini 3.1 Flash Lite Image 支持视频输入。

* 模型并不总是会严格遵循用户明确要求的图像输出数量。

* `gemini-2.5-flash-image` 最多以 3 张图像作为输入时效果最佳，而 `gemini-3-pro-image` 支持 5 张高保真图像，总共最多 14 张图像。`gemini-nano-banana-3`、`gemini-nano-banana-2.1` 和 `gemini-3.1-flash-image` 在单个工作流中支持最多 4 个角色的相似度和最多 10 个对象的保真度。

* 在为图像生成文本时，如果你先生成文本，然后再要求生成带有该文本的图像，Gemini 的效果最佳。

* 在 `gemini-nano-banana-3`、`gemini-nano-banana-2.1` 和 `gemini-3.1-flash-image` 上使用 Google 搜索接地时，不支持使用来自网络搜索的人物真实图像。

* 在 `gemini-nano-banana-3` 上，透明背景输出要求 PNG 格式。将 `response_format.background: "transparent"` 与 `response_format.mime_type: "image/jpeg"` 组合使用会返回 `400 INVALID_ARGUMENT` 错误。

* 在 `gemini-nano-banana-3` 上，`generation_config.temperature` 和 `generation_config.top_p` 在 Interactions API 中已弃用，且仅应用于文本模型，而不用于图像扩散采样。要调整质量和延迟，请使用 `generation_config.thinking_level`。

* Nano Banana 图像生成模型不支持 `generation_config.max_output_tokens`，因此请在图像生成请求中省略该参数。此参数不会限制图像 token 或计费输出，设置它可能导致请求不完整或失败。在支持的模型上，请调整 [`thinking_level`](/docs/image-generation#thinking-levels) 和 [`image_size`](/docs/image-generation#aspect-ratios-and-image-size) 来控制延迟和输出 token。

* 复杂的多层分解，以及在 `high` 思考级别下的 `4K` 和 `8K` 输出，可能需要数分钟。请将客户端超时配置为 300 秒或更长。

* 所有生成的图像都包含 [SynthID 水印](https://deepmind.google/technologies/synthid/)。

## 可选配置

你可以使用 `response_format` 参数选择性地配置输出格式、宽高比和图像
尺寸。

### 输出格式

模型默认同时返回文本和图像响应。你可以通过在 `response_format` 参数中
指定图像格式，将响应配置为仅返回生成的图像（省略对话
文本）。

要请求多种模态（例如同时返回文本和生成的图像），
请改为向 `response_format` 传入格式条目的数组。

当你省略 `response_format.mime_type`、任何输入图像都是不透明的，且你的
提示词不要求透明时，`gemini-nano-banana-3` 默认使用
`image/jpeg`。当你需要无损 PNG 输出时，请将 `response_format.mime_type` 设为
`"image/png"`。

:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Write a short poem about a starry night and generate an image of it.",
    response_format=[
        {"type": "text"},
        {"type": "image"},
    ],
)
```

@tab JavaScript

```javascript
const interaction = await ai.interactions.create({
  model: "gemini-nano-banana-3",
  input: "Write a short poem about a starry night and generate an image of it.",
  response_format: [
    { type: "text" },
    { type: "image" },
  ],
});
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.interactions.TextResponseFormat;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;

Client client = new Client();

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        Arrays.asList(
            ResponseFormat.of(TextResponseFormat.builder().build()),
            ResponseFormat.of(ImageResponseFormat.builder().build())));

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(
            InteractionsInput.of(
                "Write a short poem about a starry night and generate an image of it."))
        .responseFormat(format)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    format := interactions.NewCreateModelInteractionResponseFormat([]interactions.ResponseFormat{
        interactions.NewResponseFormat(interactions.TextResponseFormat{}),
        interactions.NewResponseFormat(interactions.ImageResponseFormat{}),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:          interactions.Model("gemini-nano-banana-3"),
            Input:          interactions.NewInteractionsInput("Write a short poem about a starry night and generate an image of it."),
            ResponseFormat: genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    _ = res
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "Write a short poem about a starry night and generate an image of it.",
    "response_format": [
      { "type": "text" },
      { "type": "image" }
    ]
  }'
```

@tab CLI

```bash
gemini-api image "Write a short poem about a starry night and generate an image of it." \
  --body '{"response_format":[{"type":"text"},{"type":"image"}]}' \
  --raw-response -o json
```

:::

### 宽高比和图像尺寸

默认情况下，模型会将输出图像尺寸匹配为输入图像的尺寸，
否则生成 1:1 正方形。当 `type` 设为 `"image"` 时，你可以
使用 `response_format` 下的 `aspect_ratio` 和 `image_size` 字段
控制输出图像的宽高比和尺寸。

:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=prompt,
    response_format={
        "type": "image",
        "aspect_ratio": "16:9",
        "image_size": "2K",
    },
)
```

@tab JavaScript

```javascript
const interaction = await ai.interactions.create({
    model: "gemini-nano-banana-3",
    input: prompt,
    response_format: {
      type: "image",
      aspect_ratio: "16:9",
      image_size: "2K",
    },
  });
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormat;
import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
import com.google.genai.gaos.models.interactions.ImageResponseFormatImageSize;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ResponseFormat;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = new Client();
String prompt = "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme";

CreateModelInteractionResponseFormat format =
    CreateModelInteractionResponseFormat.of(
        ResponseFormat.of(
            ImageResponseFormat.builder()
                .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                .imageSize(ImageResponseFormatImageSize.TWO_K)
                .build()));

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-nano-banana-3"))
        .input(InteractionsInput.of(prompt))
        .responseFormat(format)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    prompt := "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"

    format := interactions.NewCreateModelInteractionResponseFormat(
        interactions.NewResponseFormat(interactions.ImageResponseFormat{
            AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
            ImageSize:   interactions.ImageResponseFormatImageSizeTwoK.ToPointer(),
        }),
    )

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:          interactions.Model("gemini-nano-banana-3"),
            Input:          interactions.NewInteractionsInput(prompt),
            ResponseFormat: genai.Ptr(format),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    _ = res
}
```

@tab REST

```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-nano-banana-3",
    "input": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
    "response_format": {
      "type": "image",
      "aspect_ratio": "16:9",
      "image_size": "2K"
    }
  }'
```

@tab CLI

```bash
gemini-api image "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme" \
  --aspect-ratio 16:9 \
  --image-size 2K \
  --out generated_image.png
```

:::

**下表**列出了可用的不同宽高比及生成的图像尺寸：

:::tabs

@tab Nano Banana 3

| 宽高比 | 1K 分辨率 | 1K token | 2K 分辨率 | 2K token | 4K 分辨率 | 4K token | 8K 分辨率 | 8K token |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **1:1** | 1024x1024 | 1120 | 2048x2048 | 1680 | 4096x4096 | 3780 | 8192x8192 | 11340 |
| **1:4** | 512x2048 | 1120 | 1024x4096 | 1680 | 2048x8192 | 3780 | 4096x16384 | 11340 |
| **1:8** | 352x2816 | 1120 | 704x5632 | 1680 | 1408x11264 | 3780 | 2816x22528 | 11340 |
| **2:3** | 832x1248 | 1120 | 1664x2496 | 1680 | 3328x4992 | 3780 | 6656x9984 | 11340 |
| **3:2** | 1248x832 | 1120 | 2496x1664 | 1680 | 4992x3328 | 3780 | 9984x6656 | 11340 |
| **3:4** | 864x1152 | 1120 | 1752x2336 | 1680 | 3504x4672 | 3780 | 7008x9344 | 11340 |
| **4:1** | 2048x512 | 1120 | 4096x1024 | 1680 | 8192x2048 | 3780 | 16384x4096 | 11340 |
| **4:3** | 1152x864 | 1120 | 2336x1752 | 1680 | 4672x3504 | 3780 | 9344x7008 | 11340 |
| **4:5** | 895x1120 | 1120 | 1817x2272 | 1680 | 3634x4544 | 3780 | 7268x9088 | 11340 |
| **5:4** | 1120x895 | 1120 | 2272x1817 | 1680 | 4544x3634 | 3780 | 9088x7268 | 11340 |
| **8:1** | 2816x352 | 1120 | 5632x704 | 1680 | 11264x1408 | 3780 | 22528x2816 | 11340 |
| **9:16** | 756x1344 | 1120 | 1530x2720 | 1680 | 3060x5440 | 3780 | 6120x10880 | 11340 |
| **16:9** | 1344x756 | 1120 | 2720x1530 | 1680 | 5440x3060 | 3780 | 10880x6120 | 11340 |
| **21:9** | 1493x640 | 1120 | 3061x1312 | 1680 | 6122x2624 | 3780 | 12244x5248 | 11340 |

@tab Nano Banana 2.1

| 宽高比 | 1K 分辨率 | 1K token | 2K 分辨率 | 2K token | 4K 分辨率 | 4K token |
| --- | --- | --- | --- | --- | --- | --- |
| **1:1** | 1024x1024 | 1120 | 2048x2048 | 1680 | 4096x4096 | 2520 |
| **1:4** | 512x2048 | 1120 | 1024x4096 | 1680 | 2048x8192 | 2520 |
| **1:8** | 384x3072 | 1120 | 768x6144 | 1680 | 1536x12288 | 2520 |
| **2:3** | 848x1264 | 1120 | 1696x2528 | 1680 | 3392x5056 | 2520 |
| **3:2** | 1264x848 | 1120 | 2528x1696 | 1680 | 5056x3392 | 2520 |
| **3:4** | 896x1200 | 1120 | 1792x2400 | 1680 | 3584x4800 | 2520 |
| **4:1** | 2048x512 | 1120 | 4096x1024 | 1680 | 8192x2048 | 2520 |
| **4:3** | 1200x896 | 1120 | 2400x1792 | 1680 | 4800x3584 | 2520 |
| **4:5** | 928x1152 | 1120 | 1856x2304 | 1680 | 3712x4608 | 2520 |
| **5:4** | 1152x928 | 1120 | 2304x1856 | 1680 | 4608x3712 | 2520 |
| **8:1** | 3072x384 | 1120 | 6144x768 | 1680 | 12288x1536 | 2520 |
| **9:16** | 768x1376 | 1120 | 1536x2752 | 1680 | 3072x5504 | 2520 |
| **16:9** | 1376x768 | 1120 | 2752x1536 | 1680 | 5504x3072 | 2520 |
| **21:9** | 1584x672 | 1120 | 3168x1344 | 1680 | 6336x2688 | 2520 |

@tab 3.1 Flash Image

| 宽高比 | 512px 分辨率 | 0.5K token | 1K 分辨率 | 1K token | 2K 分辨率 | 2K token | 4K 分辨率 | 4K token |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **1:1** | 512x512 | 747 | 1024x1024 | 1120 | 2048x2048 | 1680 | 4096x4096 | 2520 |
| **1:4** | 256x1024 | 747 | 512x2048 | 1120 | 1024x4096 | 1680 | 2048x8192 | 2520 |
| **1:8** | 192x1536 | 747 | 384x3072 | 1120 | 768x6144 | 1680 | 1536x12288 | 2520 |
| **2:3** | 424x632 | 747 | 848x1264 | 1120 | 1696x2528 | 1680 | 3392x5056 | 2520 |
| **3:2** | 632x424 | 747 | 1264x848 | 1120 | 2528x1696 | 1680 | 5056x3392 | 2520 |
| **3:4** | 448x600 | 747 | 896x1200 | 1120 | 1792x2400 | 1680 | 3584x4800 | 2520 |
| **4:1** | 1024x256 | 747 | 2048x512 | 1120 | 4096x1024 | 1680 | 8192x2048 | 2520 |
| **4:3** | 600x448 | 747 | 1200x896 | 1120 | 2400x1792 | 1680 | 4800x3584 | 2520 |
| **4:5** | 464x576 | 747 | 928x1152 | 1120 | 1856x2304 | 1680 | 3712x4608 | 2520 |
| **5:4** | 576x464 | 747 | 1152x928 | 1120 | 2304x1856 | 1680 | 4608x3712 | 2520 |
| **8:1** | 1536x192 | 747 | 3072x384 | 1120 | 6144x768 | 1680 | 12288x1536 | 2520 |
| **9:16** | 384x688 | 747 | 768x1376 | 1120 | 1536x2752 | 1680 | 3072x5504 | 2520 |
| **16:9** | 688x384 | 747 | 1376x768 | 1120 | 2752x1536 | 1680 | 5504x3072 | 2520 |
| **21:9** | 792x168 | 747 | 1584x672 | 1120 | 3168x1344 | 1680 | 6336x2688 | 2520 |

@tab 3 Pro Image

| 宽高比 | 1K 分辨率 | 1K token | 2K 分辨率 | 2K token | 4K 分辨率 | 4K token |
| --- | --- | --- | --- | --- | --- | --- |
| **1:1** | 1024x1024 | 1120 | 2048x2048 | 1120 | 4096x4096 | 2000 |
| **2:3** | 848x1264 | 1120 | 1696x2528 | 1120 | 3392x5056 | 2000 |
| **3:2** | 1264x848 | 1120 | 2528x1696 | 1120 | 5056x3392 | 2000 |
| **3:4** | 896x1200 | 1120 | 1792x2400 | 1120 | 3584x4800 | 2000 |
| **4:3** | 1200x896 | 1120 | 2400x1792 | 1120 | 4800x3584 | 2000 |
| **4:5** | 928x1152 | 1120 | 1856x2304 | 1120 | 3712x4608 | 2000 |
| **5:4** | 1152x928 | 1120 | 2304x1856 | 1120 | 4608x3712 | 2000 |
| **9:16** | 768x1376 | 1120 | 1536x2752 | 1120 | 3072x5504 | 2000 |
| **16:9** | 1376x768 | 1120 | 2752x1536 | 1120 | 5504x3072 | 2000 |
| **21:9** | 1584x672 | 1120 | 3168x1344 | 1120 | 6336x2688 | 2000 |

@tab Gemini 2.5 Flash Image

| 宽高比 | 分辨率 | token |
| --- | --- | --- |
| 1:1 | 1024x1024 | 1290 |
| 2:3 | 832x1248 | 1290 |
| 3:2 | 1248x832 | 1290 |
| 3:4 | 864x1184 | 1290 |
| 4:3 | 1184x864 | 1290 |
| 4:5 | 896x1152 | 1290 |
| 5:4 | 1152x896 | 1290 |
| 9:16 | 768x1344 | 1290 |
| 16:9 | 1344x768 | 1290 |
| 21:9 | 1536x672 | 1290 |

:::

`gemini-nano-banana-3` 按像素面积而非标准 UHD 尺寸定义分辨率档位，
因此 `16:9` 在 `8K` 下输出 `10880x6120`（约 66.6 MP，
面积相当于 `8192x8192`）。

## 何时使用 Imagen

:::warning
Imagen 模型已关停。所有图像生成任务请使用 Nano Banana 模型。
:::

**Imagen** 已关停，不再通过 Gemini API 提供。请使用 Nano Banana 进行图像生成和编辑。

## 后续步骤

* 查看 [Veo 指南](/docs/video)，了解如何使用 Gemini API 生成
  视频。

* 要详细了解 Gemini 模型，请参阅 [Gemini 模型](/docs/models)。
