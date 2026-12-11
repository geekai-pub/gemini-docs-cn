---
title: Files API
description: 了解如何使用 Files API 上传、获取元数据、列出和删除媒体文件，以及针对多模态输入的文件提示词策略与故障排查建议。
updated: 2026-12-11
---

Gemini 可以同时处理多种类型的输入数据，包括文本、图像和音频。

本指南介绍如何使用 Files API 处理媒体文件。音频文件、图像、视频、文档以及其他受支持文件类型的基本操作都是相同的。

如需了解文件提示词的相关指导，请参阅[文件提示词指南](/docs/files#prompt-guide)部分。

## 上传文件

你可以使用 Files API 上传媒体文件。当请求总大小（包括文件、文本提示词、系统指令等）大于 100 MB 时，请务必使用 Files API。对于 PDF 文件，限制为 50 MB。


:::note
`files.upload` 和 `files.get` 返回的文件 URI（`/v1/files/<id>` 和 `/v1beta/files/<id>`）可在 `v1` 和 `v1beta` 请求中互换使用。
:::


**以下代码**会先上传一个文件，然后在调用 `interactions.create` 时使用该文件。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

myfile = client.files.upload(file="path/to/sample.mp3")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "Describe this audio clip"},
        {"type": "audio", "uri": myfile.uri, "mime_type": myfile.mime_type}
    ]
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

async function main() {
  const myfile = await client.files.upload({
    file: "path/to/sample.mp3",
    config: { mimeType: "audio/mpeg" },
  });

  const interaction = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: [
      { type: "text", text: "Describe this audio clip" },
      { type: "audio", uri: myfile.uri, mime_type: myfile.mimeType }
    ]
  });
  console.log(interaction.output_text);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.AudioContent;
import com.google.genai.gaos.models.interactions.AudioContentMimeType;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.File;
import com.google.genai.types.UploadFileConfig;
import java.util.Arrays;
import java.util.List;

Client client = new Client();

File myFile =
    client.files.upload(
        new java.io.File("path/to/sample.mp3"),
        UploadFileConfig.builder().mimeType("audio/mp3").build());

Content textContent = TextContent.builder().text("Describe this audio clip").build();
Content audioContent =
    AudioContent.builder()
        .uri(myFile.uri().orElse(""))
        .mimeType(AudioContentMimeType.of(myFile.mimeType().orElse("audio/mp3")))
        .build();

List<Content> contents = Arrays.asList(textContent, audioContent);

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

    myFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", &genai.UploadFileConfig{
        MIMEType: "audio/mp3",
    })
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.TextContent{
                    Text: "Describe this audio clip",
                }),
                interactions.NewContent(interactions.AudioContent{
                    URI:      genai.Ptr(myFile.URI),
                    MimeType: interactions.AudioContentMimeType(myFile.MIMEType).ToPointer(),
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
AUDIO_PATH="path/to/sample.mp3"
MIME_TYPE=$(file -b --mime-type "${AUDIO_PATH}")
NUM_BYTES=$(wc -c < "${AUDIO_PATH}")
DISPLAY_NAME=AUDIO

tmp_header_file=upload-header.tmp

# Initial resumable request defining metadata.
# The upload url is in the response headers dump them to a file.
curl "https://generativelanguage.googleapis.com/upload/v1beta/files" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -D "${tmp_header_file}" \
  -H "X-Goog-Upload-Protocol: resumable" \
  -H "X-Goog-Upload-Command: start" \
  -H "X-Goog-Upload-Header-Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Header-Content-Type: ${MIME_TYPE}" \
  -H "Content-Type: application/json" \
  -d "{'file': {'display_name': '${DISPLAY_NAME}'}}" 2> /dev/null

upload_url=$(grep -i "x-goog-upload-url: " "${tmp_header_file}" | cut -d" " -f2 | tr -d "\r")
rm "${tmp_header_file}"

# Upload the actual bytes.
curl "${upload_url}" \
  -H "Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Offset: 0" \
  -H "X-Goog-Upload-Command: upload, finalize" \
  --data-binary "@${AUDIO_PATH}" 2> /dev/null > file_info.json

file_uri=$(jq ".file.uri" file_info.json)
echo file_uri=$file_uri

# Now create an interaction using the Interactions API
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H 'Content-Type: application/json' \
    -H "Api-Revision: 2026-05-20" \
    -d '{
      "model": "gemini-4-hydrogen",
      "input": [
        {"type": "text", "text": "Describe this audio clip"},
        {"type": "audio", "uri": '$file_uri', "mime_type": "'${MIME_TYPE}'"}
      ]
    }' 2> /dev/null > response.json

cat response.json
echo

jq ".outputs[] | select(.type == \"text\") | .text" response.json
```

@tab CLI

```bash
FILE=$(gemini-api files upload path/to/sample.mp3 --wait)
gemini-api generate "Describe this audio clip" -m gemini-4-hydrogen -i "$FILE"
```

:::


## 获取文件元数据

你可以通过调用 `files.get` 来验证 API 是否成功存储了上传的文件，并获取其元数据。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

myfile = client.files.upload(file='path/to/sample.mp3')
file_name = myfile.name
myfile = client.files.get(name=file_name)
print(myfile)
```

@tab JavaScript

```javascript
import {
  GoogleGenAI,
} from "@google/genai";

const client = new GoogleGenAI({});

async function main() {
  const myfile = await client.files.upload({
    file: "path/to/sample.mp3",
    config: { mimeType: "audio/mpeg" },
  });

  const fileName = myfile.name;
  const fetchedFile = await client.files.get({ name: fileName || '' });
  console.log(fetchedFile);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.File;
import com.google.genai.types.UploadFileConfig;

Client client = new Client();

File myFile =
    client.files.upload(
        new java.io.File("path/to/sample.mp3"),
        UploadFileConfig.builder().mimeType("audio/mp3").build());

String fileName = myFile.name().orElse("");
File fileMetadata = client.files.get(fileName, null);
System.out.println(fileMetadata);
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    myFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", &genai.UploadFileConfig{
        MIMEType: "audio/mp3",
    })
    if err != nil {
        log.Fatal(err)
    }

    fileMetadata, err := client.Files.Get(ctx, myFile.Name, nil)
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(fileMetadata)
}
```

@tab REST

```shell
# file_info.json was created in the upload example
name=$(jq -r ".file.name" file_info.json)
# Get the file of interest to check state
curl https://generativelanguage.googleapis.com/v1beta/$name \
-H "x-goog-api-key: $GEMINI_API_KEY" > file_info.json
# Print some information about the file you got
name=$(jq -r ".name" file_info.json)
echo name=$name
file_uri=$(jq -r ".uri" file_info.json)
echo file_uri=$file_uri
```

@tab CLI

```bash
FILE=$(gemini-api files upload path/to/sample.mp3)
gemini-api files get "$FILE"
```

:::


## 列出已上传的文件

以下代码获取所有已上传文件的列表：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

print('My files:')
for f in client.files.list():
    print(' ', f.name)
```

@tab JavaScript

```javascript
import {
  GoogleGenAI,
} from "@google/genai";

const client = new GoogleGenAI({});

async function main() {
  const listResponse = await client.files.list({ config: { pageSize: 10 } });
  for await (const file of listResponse) {
    console.log(file.name);
  }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.File;

Client client = new Client();

System.out.println("My files:");
for (File f : client.files.list(null)) {
  System.out.println("  " + f.name().orElse(""));
}
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println("My files:")
    for f, err := range client.Files.All(ctx) {
        if err != nil {
            log.Fatal(err)
        }
        fmt.Println(" ", f.Name)
    }
}
```

@tab REST

```shell
echo "My files: "

curl "https://generativelanguage.googleapis.com/v1beta/files" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab CLI

```bash
gemini-api files list --all --jq '.files[]?.name'
```

:::


## 删除已上传的文件

文件会在 48 小时后自动删除。你也可以手动删除已上传的文件：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

myfile = client.files.upload(file='path/to/sample.mp3')
client.files.delete(name=myfile.name)
```

@tab JavaScript

```javascript
import {
  GoogleGenAI,
} from "@google/genai";

const client = new GoogleGenAI({});

async function main() {
  const myfile = await client.files.upload({
    file: "path/to/sample.mp3",
    config: { mimeType: "audio/mpeg" },
  });

  const fileName = myfile.name;
  await client.files.delete({ name: fileName || '' });
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.File;
import com.google.genai.types.UploadFileConfig;

Client client = new Client();

File myFile =
    client.files.upload(
        new java.io.File("path/to/sample.mp3"),
        UploadFileConfig.builder().mimeType("audio/mp3").build());

client.files.delete(myFile.name().orElse(""), null);
```

@tab Go

```go
package main

import (
    "context"
    "log"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    myFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", &genai.UploadFileConfig{
        MIMEType: "audio/mp3",
    })
    if err != nil {
        log.Fatal(err)
    }

    if _, err := client.Files.Delete(ctx, myFile.Name, nil); err != nil {
        log.Fatal(err)
    }
}
```

@tab REST

```shell
curl --request "DELETE" https://generativelanguage.googleapis.com/v1beta/$name \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab CLI

```bash
FILE=$(gemini-api files upload path/to/sample.mp3)
gemini-api files delete "$FILE"
```

:::


## 用量信息

你可以使用 Files API 上传媒体文件并与之交互。Files API 允许每个项目最多存储 20 GB 的文件，单个文件的最大大小为 2 GB。文件会存储 48 小时。

在此期间，你可以使用 API 获取文件的元数据。但是，你无法下载用户上传的文件。你可以使用 `files.download` 方法下载由模型生成的文件，例如视频。Files API 在 Gemini API 可用的所有区域均可免费使用。

## 文件提示词策略

本节提供有关在 Gemini API 提示词中使用媒体文件的指导与最佳实践。

在提示词中使用多种类型的数据，可以让你在借助 Gemini API 处理任务时拥有更大的灵活性。例如，你可以向模型发送一张美味餐食的照片，并要求它写一篇关于这顿饭的简短博客。


| **提示词** | **响应** |
| --- | --- |
| 根据这张图片写一篇简短而引人入胜的博客文章。文章应包含对照片中餐食的描述，并讲讲我备餐的心路历程。 ![](https://www.gstatic.com/cloud-cms/16043e598e2b76cf73c90625b5cd4202.png) | 备餐是节省时间和金钱的好方法，还能帮助你吃得更健康。这顿饭就是一个很好的例子：健康又美味，可以提前准备好。这顿饭包括糙米、烤蔬菜和照烧鸡肉。糙米是一种健康的复合碳水化合物，能为你提供持久的能量。烤蔬菜是获取每日维生素和矿物质的绝佳方式，而照烧鸡肉则是美味且富含蛋白质的选择。这顿饭做起来也很简单。只需煮好糙米、烤好蔬菜、做好照烧鸡肉。全部做好后，将其分装到备餐盒中放入冰箱。忙碌的早晨，拿上一盒就能出门！如果你在寻找一种可以提前准备的健康美味餐食，这顿饭是很好的选择。它营养丰富、风味十足，一定能让你吃得饱足又满足。为健康美味的备餐干杯！ |


如果你在使用包含媒体文件的提示词时无法获得想要的输出，可以采用一些策略来帮助你得到预期的结果。以下各节提供了用于改进多模态输入提示词的设计方法与故障排查建议。

你可以遵循以下最佳实践来改进多模态提示词：

* **[提示词设计基础](/docs/files#specific-instructions)**
  *   **在指令中具体明确**：编写清晰简洁的指令，尽可能减少被误解的空间。
  *   **在提示词中添加少量示例**：使用贴近实际的少样本示例来说明你想要达成的效果。
  *   **分步骤拆解**：将复杂任务拆分为可管理的子目标，引导模型逐步完成。
  *   **指定输出格式**：在提示词中要求以你想要的格式输出，例如 Markdown、JSON、HTML 等。
  *   **单图提示词请将图片放在前面**：虽然 Gemini 能以任意顺序处理图像和文本输入，但对于仅包含一张图片的提示词，将图片放在文本提示词之前可能会获得更好的效果。

* **[多模态提示词故障排查](/docs/files#troubleshooting)**
  *   **如果模型没有从图像的相关部分提取信息**：给出提示，说明你希望提示词从图像的哪些方面提取信息。
  *   **如果模型输出过于笼统（没有充分贴合图像）**：在提示词开头，尝试先请模型描述图像，然后再给出任务指令；或者尝试请模型参考图像中的内容。


### 在指令中具体明确

提示词越清晰、越详细，成功率越高。如果你心中已有具体的输出目标，最好在提示词中写明该要求，以确保得到想要的输出。

对于这张机场航班信息牌的图片，仅要求模型"描述这张图片"可能会生成一段笼统的描述。如果你需要模型从图片中解析时间和城市，可以直接在提示词中加入这项要求。


| 提示词 | 模型响应 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/ce337b5b79a15e364db421596f86353c.png) | 图片显示的是机场的到达和出发航班信息牌。 |


| **更新后的提示词** | **改进后的响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/ce337b5b79a15e364db421596f86353c.png) 从这张图片中的机场航班信息牌上解析出时间和城市，并整理成列表。 | 10:50 莫斯科 11:05 爱丁堡 11:05 伦敦 11:10 布加勒斯特 11:30 基辅 11:35 都柏林 11:45 东米德兰兹 12:15 索非亚 12:30 伦敦 12:30 纽卡斯尔 12:40 圣彼得堡 12:40 伦敦 12:45 曼彻斯特 |


### 添加少量示例

Gemini 模型可以接受多个输入，并可将这些输入用作示例来理解你想要的输出。添加这些示例可以帮助模型识别模式，并将给定图像与响应之间的关系应用到新示例中。这也称为"少样本"（few-shot）学习。

在以下示例中，初始输出以句子形式呈现，并且还包含国家（巴西）。假设你希望输出采用不同的格式或风格，并且只想要城市而不是国家。在提示词中添加少样本示例可以引导模型以你想要的方式作答。


| **提示词** | **模型响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/c75f4d57229a316cefb7e84b9d6f6458.png)确定地标所在的城市。 | 该地标是巴西里约热内卢的救世基督像。 |


| **更新后的提示词** | **改进后的响应** |
| --- | --- |
| 确定地标所在的城市。 ![](https://www.gstatic.com/cloud-cms/6764f6e86aaa8af76882b09d37fc5e23.png) | 城市：罗马，地标：罗马斗兽场。 |
| ![](https://www.gstatic.com/cloud-cms/1e37dfdd70d0b6ff26e5fffb0a04b71f.png) | 城市：北京，地标：故宫 |
| ![](https://www.gstatic.com/cloud-cms/c75f4d57229a316cefb7e84b9d6f6458.png) | 城市：里约热内卢，地标：救世基督像 |


### 分步骤拆解

对于既需要视觉理解又需要推理的复杂任务，将任务拆分为更小、更直接的步骤会很有帮助。或者，在提示词中直接要求模型"逐步思考"也可能很有效。


| 提示词 | 模型响应 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/556c63543fcbb2efc7696a0d5d85ce44.jpg) 我的卫生纸什么时候会用完？ | 很快，你只剩下 3 卷了。 |


| **更新后的提示词** | **改进后的响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/556c63543fcbb2efc7696a0d5d85ce44.jpg) 首先，数一数这张图片中有几卷卫生纸。然后，确定普通人每天使用多少卫生纸。计算这些卫生纸能用多久。 | 这张图片中有 3 卷卫生纸。普通人每天大约使用 20 张卫生纸。如果每卷有 200 张，那么每卷大约能用 10 天。因此，3 卷大约能用一个月。 |


数学题或其他类型的应用题非常适合让模型逐步思考。


| **提示词** | **响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/1713c829afa7fa9b5250dc43e703cc70.jpg) 这个数列的第 4 项是多少？ | -135 |


模型给出的响应是错误的。改进方法之一是先让模型解析题目，然后再回答问题。


| **提示词** | **响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/1713c829afa7fa9b5250dc43e703cc70.jpg) 先解析图片中的公式。然后根据公式回答"这个数列的第 4 项是多少？"。 | *点击展开结果* $$ b(n) = b(n-1) * (-3) $$ $$ b(1) = 15 $$ 将 n = 4 代入公式： $$ b(4) = b(4-1) * (-3) $$ $$ b(4) = b(3) * (-3) $$ 我们不知道 b(3) 的值，因此将 n = 3 代入公式： $$ b(3) = b(3-1) * (-3) $$ $$ b(3) = b(2) * (-3) $$ 我们不知道 b(2) 的值，因此将 n = 2 代入公式： $$ b(2) = b(2-1) * (-3) $$ $$ b(2) = b(1) * (-3) $$ 我们知道 b(1) 的值是 15，将其代入公式： $$ b(2) = 15 * (-3) $$ $$ b(2) = -45 $$ 现在知道了 b(2) 的值，将其代入 b(3) 的公式： $$ b(3) = b(2) * (-3) $$ $$ b(3) = -45 * (-3) $$ $$ b(3) = 135 $$ 现在知道了 b(3) 的值，将其代入 b(4) 的公式： $$ b(4) = b(3) * (-3) $$ $$ b(4) = 135 * (-3) $$ $$ b(4) = -405 $$ 因此，数列的第 4 项是 -405。 |


模型这次的响应是正确的——现在要让响应更简洁，你可以要求模型逐步思考。


| **更新后的提示词** | **改进后的响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/1713c829afa7fa9b5250dc43e703cc70.jpg) 这个数列的第 4 项是多少？请逐步思考。 | 第一项是 15。第二项是 b(1) * (-3) = 15 * (-3) = -45。第三项是 b(2) * (-3) = -45 * (-3) = 135。第四项是 b(3) * (-3) = 135 * (-3) = -405。 |


### 指定输出格式

一个常见问题是需要模型输出为特定格式（例如 Markdown、JSON、HTML），尤其是当模型输出需要被下游任务使用时。你可以在提示词中指示模型按要求输出该格式。以下是两个示例：


| 提示词 | 模型响应 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/7dad070133c3c7ffb409a80bd2e17f92.png) 将这张图片中的表格解析为 Markdown 格式 | ```none ／ Subject ／ Status ／ Time ／ Start date ／ Due on ／ ／ ------- ／ ------ ／ ---- ／ ---------- ／ ------ ／ ／ Math ／ Done ／ 1.5 hrs ／ 11/29/2023 ／ 12/1/2023 ／ ／ Geography ／ Done ／ 30 min ／ 12/2/2023 ／ 12/4/2023 ／ ／ Physics ／ In progress ／ 2 hrs ／ 12/3/2023 ／ 12/5/2023 ／ ／ Biology ／ Not started ／ 6 hrs ／ 11/2/2016 ／ 12/6/2023 ／ ``` |


| **提示词** | **模型响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/09e773a60f61717072e458669e53119e.png) 以 JSON 格式列出以下所有属性：配料、菜系、是否为素食 | ```json { "ingredients": [ "rice", "shrimp", "clams", "mussels", "peas", "tomatoes", "onions", "garlic", "olive oil", "paprika", "salt", "pepper" ], "type of cuisine": "Spanish", "vegetarian": false } ``` |


### 单图提示词请将图片放在前面

虽然 Gemini 可以在提示词中以任意顺序解读图像和文本，但将单张图片放在文本提示词之前可能会带来更好的结果。在以下示例中，你会注意到每个提示词中的图片都位于文本之前。

### 多模态提示词故障排查

如果你没有得到有用的响应，可能需要排查提示词的问题。以下是一些可以尝试的策略。

#### 如果模型没有从图像的相关部分提取信息

要获得更具体的响应，你可以指出希望提示词从图像的哪些方面提取信息来支撑其回答。


| 提示词 | 模型响应 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/34f7e4cef20c432692eccd6714a0dfc5.png) 这些纸尿裤够一个婴儿用多少天？ | 这些纸尿裤能用 198 天，之后才会用完。 |


| **更新后的提示词** | **改进后的响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/34f7e4cef20c432692eccd6714a0dfc5.png) 这些纸尿裤在我用完之前能用多久？使用包装盒上标明的体重来确定孩子的年龄，并使用包装盒中纸尿裤的总数。用总数除以孩子每天使用的纸尿裤数量。 | 这盒纸尿裤共有 198 片。包装盒上标明纸尿裤适用于体重 22-37 磅的儿童。这一体重范围的儿童平均年龄大约在 1 到 2 岁之间。2 岁的孩子通常每天使用 6 片纸尿裤，因此这些纸尿裤大约能用 33 天（198/6）。 |


#### 如果模型输出过于笼统，未充分贴合图像输入

为了帮助模型针对图像调整其响应，可以尝试让它在执行推理任务之前先描述图像。


| 提示词 | 模型响应 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/11ccc8ffe775cf47201136a3c0563144.jpg) ![](https://www.gstatic.com/cloud-cms/7d1f11cedb5f37ff8937b90f18eacf50.jpg) ![](https://www.gstatic.com/cloud-cms/556c63543fcbb2efc7696a0d5d85ce44.jpg) ![](https://www.gstatic.com/cloud-cms/8f7351fd5648f2d710f74c0bd1e62afa.jpg) 这些图片有什么共同点？ | 这四张图片都是风景摄影的例子。 |


| **更新后的提示词** | **改进后的响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/11ccc8ffe775cf47201136a3c0563144.jpg) ![](https://www.gstatic.com/cloud-cms/7d1f11cedb5f37ff8937b90f18eacf50.jpg) ![](https://www.gstatic.com/cloud-cms/556c63543fcbb2efc7696a0d5d85ce44.jpg) ![](https://www.gstatic.com/cloud-cms/8f7351fd5648f2d710f74c0bd1e62afa.jpg) 首先，详细描述每张图片中的内容。这些图片有什么共同点？ | 第一张图片显示一个人正在收拾行李箱。第二张图片显示购物中心里一条空荡荡的走廊。第三张图片显示一卷卫生纸。第四张图片显示黑暗而波涛汹涌的大海。这些图片的共同点是它们都是阈限空间（liminal space）的例子。阈限空间是介于另外两个场所或情境之间的地方或情境。它们通常带有不确定或模糊的感觉。第一张图片显示这个人正处于在家与旅行之间的状态。第二张图片显示两家商店之间的走廊。第三张图片是卫生纸，可以代表浴室。浴室是私人与公共领域之间的过渡空间。它是我们准备进入或离开外部世界的地方。第四张图片显示大海正处于平静与暴风雨之间的状态。阈限空间既令人兴奋又令人不安。它们可以是新的开始之地，也可以是终结之地。它们可以是反思之地，也可以是行动之地。 |


你还可以尝试明确要求模型参考图像中的内容。


| **更新后的提示词** | **改进后的响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/11ccc8ffe775cf47201136a3c0563144.jpg) ![](https://www.gstatic.com/cloud-cms/7d1f11cedb5f37ff8937b90f18eacf50.jpg) ![](https://www.gstatic.com/cloud-cms/556c63543fcbb2efc7696a0d5d85ce44.jpg) ![](https://www.gstatic.com/cloud-cms/8f7351fd5648f2d710f74c0bd1e62afa.jpg) 这些图片有什么共同点？在响应中参考图片中的内容。 | 所有图片都与旅行有关。第一张图片显示一个人正在收拾行李箱，第二张图片显示购物中心里一条空荡荡的走廊，第三张图片显示一叠卫生纸，第四张图片显示黑暗而波涛汹涌的大海。这些图片都与旅行有关，因为它们都是人们在旅行时需要或使用的东西。第一张图片显示一个人正在收拾行李箱，这是人们出行时会做的事情。第二张图片显示购物中心里一条空荡荡的走廊，这是人们经常去买旅行用品的地方。第三张图片显示一叠卫生纸，这是人们旅行时经常使用的东西。第四张图片显示黑暗而波涛汹涌的大海，这是人们旅行时经常遇到的景象。 |


这些技巧同样适用于从图像生成创意内容。在下面这个关于兔子的示例中，明确要求模型包含图像中的元素可以改进输出。


| 提示词 | 模型响应 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/c3755985176e1cba66432e301b16b92c.jpg) 你能为我写一首关于这张图片的诗吗？ | 小兔子，毛茸茸又棕亮，在田野间蹦蹦跳跳，上上下下。你的耳朵那么长，尾巴那么小，你是最可爱的生灵。你啃着青草，鲜嫩又甘甜，看到我便蹦跳着跑开。但我会永远做你的朋友，小兔子，直到永远。 |


| **更新后的提示词** | **改进后的响应** |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/c3755985176e1cba66432e301b16b92c.jpg) 你能为我写一首富有画面感和戏剧性的诗吗？请包含地点。 | 绿茵之上的小兔子，耳朵长长，如此机敏。你在凝望远方什么，在那视线尽头的远处？是蔚蓝的海洋，在阳光下波光粼粼？还是拍打咆哮的浪涛，那让你沉醉的节奏？小兔子，请告诉我，是什么如此吸引你的注意？是咸咸的海风，还是海鸥悦耳的鸣叫？也许是一切辽阔无垠，一个既大又小的世界。一个梦想可以驰骋的地方，一个冒险可以萌发的地方。小兔子，我想知道你梦见什么，当你安静地坐在草地上。你渴望探索深海，还是留在陆地，自由跳跃？无论是什么，小兔子，请让那好奇的火花明亮地燃烧。因为在你的梦想与渴望中，藏着一个等待你创造的世界。 |


#### 排查提示词的哪个环节出了问题

很难判断提示词失败是因为模型一开始就**没有理解图像**，还是它理解了图像但随后没有执行正确的**推理步骤**。要区分这两种原因，可以要求模型描述图像中的内容。

在以下示例中，如果模型给出的零食搭配茶显得有些奇怪（例如爆米花），你可以先进行排查，确定模型是否正确识别出图片中含有茶。


| 提示词 | 用于排查的提示词 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/dc5ca83828db596dd80c52488447cb47.png) 我能在 1 分钟内做出什么零食来搭配这个？ | ![](https://www.gstatic.com/cloud-cms/dc5ca83828db596dd80c52488447cb47.png) 描述这张图片中的内容。 |


另一种策略是让模型解释其推理过程。这可以帮助你缩小范围，确定推理的哪个环节出了问题（如果有的话）。


| 提示词 | 用于排查的提示词 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/dc5ca83828db596dd80c52488447cb47.png) 我能在 1 分钟内做出什么零食来搭配这个？ | ![](https://www.gstatic.com/cloud-cms/dc5ca83828db596dd80c52488447cb47.png) 我能在 1 分钟内做出什么零食来搭配这个？请解释原因。 |


## 后续步骤

- 尝试使用 [Google AI Studio](http://aistudio.google.com) 编写你自己的多模态提示词。

- 如需了解如何使用 Gemini Files API 上传媒体文件并将其包含在提示词中，请参阅[视觉](/docs/image-understanding)、[音频](/docs/audio)和[文档处理](/docs/document-processing)指南。

- 如需了解更多提示词设计方面的指导（例如调整采样参数），请参阅[提示词策略](/docs/prompting-strategies)页面。
