---
title: 视频理解
description: 了解如何将视频作为输入传给 Gemini，包括上传文件、内联数据、YouTube URL、智能体式视频理解、时间戳引用以及自定义视频处理。
updated: 2026-12-11
---

**如需**了解视频生成，请参阅 [Gemini Omni Flash](/docs/omni) 指南。

Gemini 模型可以处理视频，从而实现许多过去需要特定领域模型才能完成的前沿开发者用例。Gemini 的部分视觉能力包括：描述、分割和提取视频中的信息，回答有关视频内容的问题，以及引用视频中的特定时间戳。

你可以通过以下方式将视频作为输入提供给 Gemini：

| 输入方式 | 最大大小 | 推荐用例 |
| :--- | :--- | :--- |
| [File API](/docs/video-understanding#upload-video) | 20GB（付费）/ 2GB（免费） | 大文件（100MB+）、长视频（10 分钟以上）、可重复使用的文件。 |
| [Cloud Storage Registration](/docs/file-input-methods#registration) | 2GB（每个文件，无存储限制） | 大文件（100MB+）、长视频（10 分钟以上）、持久且可重复使用的文件。 |
| [Inline Data](/docs/video-understanding#inline-video) | < 100MB | 小文件（<100MB）、时长较短（<1 分钟）、一次性输入。 |
| [YouTube URLs](/docs/video-understanding#youtube) | 不适用 | 公开的 YouTube 视频。 |


:::note
对于大多数用例，建议使用 [File API](/docs/video-understanding#upload-video)，尤其是大于 100MB 的文件，或你希望在多个请求中重复使用该文件时。
:::


**如需**了解其他文件输入方法，例如使用外部 URL 或存储在 Google Cloud 中的文件，请参阅[文件输入方法](/docs/file-input-methods)指南。

### 上传视频文件

以下代码会下载一个示例视频，使用 [Files API](/docs/files) 上传它，等待其处理完成，然后使用上传的文件引用对视频进行摘要。


:::tabs

@tab Python

```python
from google import genai
import time

client = genai.Client()

myfile = client.files.upload(file="path/to/sample.mp4")

while not myfile.state or myfile.state.name != "ACTIVE":
    print("Processing video...")
    time.sleep(5)
    myfile = client.files.get(name=myfile.name)

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "video", "uri": myfile.uri, "mime_type": myfile.mime_type},
        {"type": "text", "text": "Summarize this video. Then create a quiz with an answer key based on the information in this video."}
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
    file: "path/to/sample.mp4",
    config: { mimeType: "video/mp4" },
  });

  let getFile = await ai.files.get({ name: myfile.name || '' });
  while (getFile.state === 'PROCESSING') {
      getFile = await ai.files.get({ name: myfile.name || '' });
      console.log(`current file status: ${getFile.state}`);
      console.log('File is still processing, retrying in 5 seconds');

      await new Promise((resolve) => {
          setTimeout(resolve, 5000);
      });
  }
  if (getFile.state === 'FAILED') {
      throw new Error('File processing failed.');
  }

  const interaction = await ai.interactions.create({
    model: "gemini-4-hydrogen",
    input: [
      { type: "video", uri: myfile.uri, mime_type: myfile.mimeType },
      { type: "text", text: "Summarize this video. Then create a quiz with an answer key based on the information in this video." }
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
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.VideoContent;
import com.google.genai.gaos.models.interactions.VideoContentMimeType;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.File;
import com.google.genai.types.FileState;
import com.google.genai.types.UploadFileConfig;
import java.util.Arrays;
import java.util.List;

Client client = new Client();

File myfile =
    client.files.upload(
        "path/to/sample.mp4", UploadFileConfig.builder().mimeType("video/mp4").build());

while (!myfile.state().isPresent()
    || myfile.state().get().knownEnum() != FileState.Known.ACTIVE) {
  System.out.println("Processing video...");
  Thread.sleep(5000);
  myfile = client.files.get(myfile.name().get(), null);
}

Content videoContent =
    VideoContent.builder()
        .uri(myfile.uri().get())
        .mimeType(VideoContentMimeType.of(myfile.mimeType().get()))
        .build();
Content textContent =
    TextContent.builder()
        .text(
            "Summarize this video. Then create a quiz with an answer key based on the information in this video.")
        .build();

List<Content> contents = Arrays.asList(videoContent, textContent);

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
    "time"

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

    myfile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp4", &genai.UploadFileConfig{
        MIMEType: "video/mp4",
    })
    if err != nil {
        log.Fatal(err)
    }

    for myfile.State != genai.FileStateActive {
        fmt.Println("Processing video...")
        time.Sleep(5 * time.Second)
        myfile, err = client.Files.Get(ctx, myfile.Name, nil)
        if err != nil {
            log.Fatal(err)
        }
    }

    contents := []interactions.Content{
        interactions.NewContent(interactions.VideoContent{
            URI:      genai.Ptr(myfile.URI),
            MimeType: interactions.VideoContentMimeType(myfile.MIMEType).ToPointer(),
        }),
        interactions.NewContent(interactions.TextContent{
            Text: "Summarize this video. Then create a quiz with an answer key based on the information in this video.",
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput(contents),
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
VIDEO_PATH="path/to/sample.mp4"
MIME_TYPE=$(file -b --mime-type "${VIDEO_PATH}")
NUM_BYTES=$(wc -c < "${VIDEO_PATH}")
DISPLAY_NAME=VIDEO

tmp_header_file=upload-header.tmp

echo "Starting file upload..."
curl "https://generativelanguage.googleapis.com/upload/v1beta/files" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-D ${tmp_header_file} \
-H "X-Goog-Upload-Protocol: resumable" \
-H "X-Goog-Upload-Command: start" \
-H "X-Goog-Upload-Header-Content-Length: ${NUM_BYTES}" \
-H "X-Goog-Upload-Header-Content-Type: ${MIME_TYPE}" \
-H "Content-Type: application/json" \
-d "{'file': {'display_name': '${DISPLAY_NAME}'}}" 2> /dev/null

upload_url=$(grep -i "x-goog-upload-url: " "${tmp_header_file}" | cut -d" " -f2 | tr -d "\r")
rm "${tmp_header_file}"

echo "Uploading video data..."
curl "${upload_url}" \
-H "Content-Length: ${NUM_BYTES}" \
-H "X-Goog-Upload-Offset: 0" \
-H "X-Goog-Upload-Command: upload, finalize" \
--data-binary "@${VIDEO_PATH}" 2> /dev/null > file_info.json

file_uri=$(jq -r ".file.uri" file_info.json)
file_name=$(jq -r ".file.name" file_info.json)
echo file_uri=$file_uri

echo "File uploaded successfully. File URI: ${file_uri}"

echo "Waiting for file to be processed..."
while true; do
curl -s "https://generativelanguage.googleapis.com/v1beta/${file_name}" \
  -H "x-goog-api-key: $GEMINI_API_KEY" > file_status.json
state=$(jq -r ".state" file_status.json)
echo "Current state: $state"
if [ "$state" == "ACTIVE" ]; then
  break
elif [ "$state" == "FAILED" ]; then
  echo "File processing failed."
  exit 1
fi
sleep 5
done

echo "Generating content from video..."
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {"type": "video", "uri": "'${file_uri}'", "mime_type": "'${MIME_TYPE}'"},
      {"type": "text", "text": "Summarize this video. Then create a quiz with an answer key based on the information in this video."}
    ]
  }' 2> /dev/null > response.json

jq ".steps[].content[0].text" response.json
```

@tab CLI

```bash
FILE=$(gemini-api files upload path/to/sample.mp4 --wait)
gemini-api analyze "Summarize this video. Then create a quiz with an answer key based on the information in this video." \
  -i "$FILE"
```

:::


**为了**优化 token 效率和性能，请考虑使用[智能体式视频处理](/docs/video-understanding#agentic-video-understanding)。

当请求总大小（包括文件、文本提示词、系统指令等）大于 20 MB、视频时长较长，或你打算在多个提示词中使用同一视频时，请始终使用 Files API。File API 可直接接受视频文件格式。

如需详细了解如何处理媒体文件，请参阅 [Files API](/docs/files)。

### 以内联方式传递视频数据

除了使用 File API 上传视频文件外，你还可以在请求中直接传递较小的视频。这适用于总请求大小低于 20MB 的较短视频。

以下示例展示了如何提供内联视频数据：


:::tabs

@tab Python

```python
from google import genai
import base64

video_file_name = "/path/to/your/video.mp4"
video_bytes = open(video_file_name, 'rb').read()

client = genai.Client()
interaction = client.interactions.create(
    model='gemini-4-hydrogen',
    input=[
        {"type": "text", "text": "Please summarize the video in 3 sentences."},
        {
            "type": "video",
            "data": base64.b64encode(video_bytes).decode('utf-8'),
            "mime_type": "video/mp4"
        }
    ]
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({});
const base64VideoFile = fs.readFileSync("path/to/small-sample.mp4", {
  encoding: "base64",
});

const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    { type: "text", text: "Please summarize the video in 3 sentences." },
    {
      type: "video",
      data: base64VideoFile,
      mime_type: "video/mp4",
    }
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.VideoContent;
import com.google.genai.gaos.models.interactions.VideoContentMimeType;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

String videoFileName = "/path/to/your/video.mp4";
byte[] videoBytes = Files.readAllBytes(Paths.get(videoFileName));
String base64Video = Base64.getEncoder().encodeToString(videoBytes);

Client client = new Client();

Content textContent =
    TextContent.builder().text("Please summarize the video in 3 sentences.").build();
Content videoContent =
    VideoContent.builder()
        .data(base64Video)
        .mimeType(VideoContentMimeType.VIDEO_MP4)
        .build();

List<Content> contents = Arrays.asList(textContent, videoContent);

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

    videoFileName := "/path/to/your/video.mp4"
    videoBytes, err := os.ReadFile(videoFileName)
    if err != nil {
        log.Fatal(err)
    }
    base64Video := base64.StdEncoding.EncodeToString(videoBytes)

    contents := []interactions.Content{
        interactions.NewContent(interactions.TextContent{
            Text: "Please summarize the video in 3 sentences.",
        }),
        interactions.NewContent(interactions.VideoContent{
            Data:     genai.Ptr(base64Video),
            MimeType: interactions.VideoContentMimeTypeVideoMp4.ToPointer(),
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput(contents),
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

:::note
注意：如果遇到 `Argument list too long` 错误，可能是文件的 base64 编码对于 curl 命令行来说过长。对于较大的文件，请改用 File API 方式。
:::


```shell
VIDEO_PATH=/path/to/your/video.mp4

if [[ "$(base64 --version 2>&1)" = *"FreeBSD"* ]]; then
B64FLAGS="--input"
else
B64FLAGS="-w0"
fi

curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {"type": "text", "text": "Please summarize the video in 3 sentences."},
      {
        "type": "video",
        "data": "'$(base64 $B64FLAGS $VIDEO_PATH)'",
        "mime_type": "video/mp4"
      }
    ]
  }' 2> /dev/null
```

@tab CLI

```bash
# The CLI caps inline -i inputs at ~14 MB combined raw data per request (20 MB body with base64). Upload larger videos with gemini-api files upload --wait.
gemini-api analyze "Please summarize the video in 3 sentences." -i /path/to/your/video.mp4
```

:::


### 传递 YouTube URL


:::note
预览：YouTube URL 功能处于预览阶段，且免费提供。定价和速率限制可能会发生变化。
:::


**你可以**将 YouTube URL 作为请求的一部分直接传给 Gemini API，如下所示：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()
interaction = client.interactions.create(
    model='gemini-4-hydrogen',
    input=[
        {"type": "text", "text": "Please summarize the video in 3 sentences."},
        {
            "type": "video",
            "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
        }
    ]
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    { type: "text", text: "Please summarize the video in 3 sentences." },
    {
      type: "video",
      uri: "https://www.youtube.com/watch?v=9hE5-98ZeCg",
    }
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.VideoContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;
import java.util.List;

Client client = new Client();

Content textContent =
    TextContent.builder().text("Please summarize the video in 3 sentences.").build();
Content videoContent =
    VideoContent.builder()
        .uri("https://www.youtube.com/watch?v=9hE5-98ZeCg")
        .build();

List<Content> contents = Arrays.asList(textContent, videoContent);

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

    contents := []interactions.Content{
        interactions.NewContent(interactions.TextContent{
            Text: "Please summarize the video in 3 sentences.",
        }),
        interactions.NewContent(interactions.VideoContent{
            URI: genai.Ptr("https://www.youtube.com/watch?v=9hE5-98ZeCg"),
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput(contents),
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
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {"type": "text", "text": "Please summarize the video in 3 sentences."},
      {
        "type": "video",
        "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
      }
    ]
  }' 2> /dev/null
```

@tab CLI

```bash
gemini-api analyze "Please summarize the video in 3 sentences." \
  -i "https://www.youtube.com/watch?v=9hE5-98ZeCg"
```

:::


**限制：**

* 对于免费层级，每天最多可上传 8 小时的 YouTube 视频。
* 对于付费层级，没有基于视频长度的限制。
* 对于 Gemini 2.5 之前的模型，每个请求只能上传 1 个视频。对于 Gemini 2.5 及之后的模型，每个请求最多可上传 10 个视频。
* 只能上传公开视频（不能是私享或不公开列出的视频）。

## 智能体式视频理解

默认情况下，所有模型（包括 Gemini 4）的视频输入都使用静态处理（以 1 FPS 提取帧）。Gemini 4 Carbon、Gemini 4 Argon、Gemini 4 Neon、Gemini 4 Hydrogen、3.8 Flash、3.6 Flash 和 3.5 Flash Lite 模型还支持**智能体式视频理解**（agentic video understanding）——一种需主动启用的模式，模型会动态探索视频时间线，有选择地检查转写文本，并根据提示词即时自适应地调整帧率和分辨率。

| **模式** | **说明** | **支持的模型** |
| --- | --- | --- |
| **静态**（默认） | 以固定速率（1 FPS）提取帧，并在单次处理中将其放入上下文。这是所有 Gemini 模型（包括 Gemini 4）的默认模式。 | 所有 Gemini 模型 |
| **智能体式** | 模型会动态浏览视频时间线，只根据提示词加载所需的内容。在长内容上可提升最多 88% 的 token 效率，质量提升约 7%。 | Gemini 4 Carbon、Gemini 4 Argon、Gemini 4 Neon、Gemini 4 Hydrogen、3.8 Flash、3.6 Flash、3.5 Flash Lite |

### 选择处理模式

请根据视频长度和查询类型选择匹配的处理模式：

- **静态（默认）：** 最适合短视频片段（5 分钟以内）、整个录像都相关的宽泛整视频摘要、对延迟敏感的查询，或需要在整个片段上实现帧级精度的场景。对于短视频或需要检查大部分视频内容的宽泛提示词，静态处理可避免时间线导航带来的额外思考 tokens（`total_thought_tokens`）和工具调用往返（`total_tool_use_tokens`）。
- **智能体式：** 最适合长视频（超过 5–10 分钟）、大海捞针式检索，或针对特定时刻或主题的查询。模型会先检查转写文本，并按需仅加载相关的视觉片段，可将视频输入 token 用量最多减少 88%，而不会填满上下文窗口。


:::note
对于智能体式处理耗时更长的长视频或复杂提示词，请使用流式或[后台执行](/docs/background-execution)。这样可以保持连接活跃、展示中间推理步骤，并避免连接或身份验证超时。
:::


### 设置处理模式

要使用智能体式视频理解，请在 `input` 数组中的视频部分设置 `"processing": "agentic"`。

智能体式视频处理在长视频上可能耗时更长，因为模型会执行多次检查来浏览时间线。为避免网络连接中断时丢失进度，以下示例使用 `background` 参数在服务器上异步运行任务。你也可以省略 `background` 参数以同步方式运行请求而不使用后台执行，这对于较短的视频效果很好。

如需了解轮询、获取结果和管理后台任务的详细信息，请参阅[后台执行](/docs/background-execution)指南。


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

# Upload a long video
video_file = client.files.upload(file="path/to/lecture.mp4")

while video_file.state.name == "PROCESSING":
    time.sleep(2)
    video_file = client.files.get(name=video_file.name)

# Use agentic processing with background execution
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "video",
            "uri": video_file.uri,
            "mime_type": video_file.mime_type,
            "processing": "agentic"
        },
        {"type": "text", "text": "What are the three main arguments presented?"}
    ],
    background=True,
)

while interaction.status == "in_progress":
    time.sleep(5)
    interaction = client.interactions.get(interaction.id)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

// Upload a long video
let videoFile = await ai.files.upload({
  file: "path/to/lecture.mp4",
  config: { mimeType: "video/mp4" }
});

while (videoFile.state === "PROCESSING") {
  await new Promise((resolve) => setTimeout(resolve, 2000));
  videoFile = await ai.files.get({ name: videoFile.name || '' });
}

// Use agentic processing with background execution
let interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    {
      type: "video",
      uri: videoFile.uri,
      mime_type: videoFile.mimeType,
      processing: "agentic"
    },
    { type: "text", text: "What are the three main arguments presented?" }
  ],
  background: true,
});

while (interaction.status === "in_progress") {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  interaction = await ai.interactions.get(interaction.id);
}

console.log(interaction.output_text);
```

@tab REST

```shell
# 1. Start the interaction in the background
interaction=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {
        "type": "video",
        "uri": "'${file_uri}'",
        "mime_type": "video/mp4",
        "processing": "agentic"
      },
      {"type": "text", "text": "What are the three main arguments presented?"}
    ],
    "background": true
  }')

id=$(echo "$interaction" | jq -r '.id')

# 2. Poll until the interaction finishes
while [ "$(echo "$interaction" | jq -r '.status')" = "in_progress" ]; do
  sleep 5
  interaction=$(curl -s "https://generativelanguage.googleapis.com/v1beta/interactions/$id" \
    -H "x-goog-api-key: $GEMINI_API_KEY")
done

echo "$interaction" | jq '.'
```

@tab CLI

```bash
FILE=$(gemini-api files upload path/to/lecture.mp4 --wait)
ID=$(gemini-api agent run -m gemini-4-hydrogen --background --stream=false --jq '.id' --body '{"input": [
  {"type": "video", "uri": "'"$FILE"'", "mime_type": "video/mp4", "processing": "agentic"},
  {"type": "text", "text": "What are the three main arguments presented?"}
]}')
gemini-api agent status "$ID" --stream
```

:::


:::note
要确认是否使用了智能体式处理，请检查 `interaction.steps`。如果存在 `processing_call` 和 `processing_result`，说明模型动态浏览了视频。
:::


### 响应步骤

智能体式处理会在 `steps` 数组中新增两种步骤类型：

* `processing_call`：模型请求了某个视频片段或音频转写文本，通过 `id` 标识。
* `processing_result`：该加载的结果，通过 `call_id` 关联。

这些步骤会与 `thought` 步骤交错出现（启用摘要时），并位于最后的 `model_output` 步骤之前。它们可用于在 UI 中显示进度轨迹，但不需要响应。

以下示例展示了包含交错处理步骤的响应负载：

```json
{
  "steps": [
    {
      "type": "thought",
      "signature": "sig_thought_1",
      "summary": [
        {
          "type": "text",
          "text": "Inspecting transcript for key discussion topics..."
        }
      ]
    },
    {
      "type": "processing_call",
      "id": "call_01",
      "signature": "sig_call_01"
    },
    {
      "type": "processing_result",
      "call_id": "call_01",
      "signature": "sig_result_01"
    },
    {
      "type": "thought",
      "signature": "sig_thought_2",
      "summary": [
        {
          "type": "text",
          "text": "Loading visual frames to verify slide content..."
        }
      ]
    },
    {
      "type": "processing_call",
      "id": "call_02",
      "signature": "sig_call_02"
    },
    {
      "type": "processing_result",
      "call_id": "call_02",
      "signature": "sig_result_02"
    },
    {
      "type": "thought",
      "signature": "sig_thought_3",
      "summary": [
        {
          "type": "text",
          "text": "Synthesizing answer from gathered evidence..."
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "The three main arguments presented in the lecture are..."
        }
      ]
    }
  ]
}
```

### 在不同视频间混用处理模式

在同一请求中为每个视频设置不同的处理模式：


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

lecture = client.files.upload(file="path/to/long-lecture.mp4")
experiment = client.files.upload(file="path/to/short-experiment.mp4")

# Use agentic processing with background execution
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "video",
            "uri": lecture.uri,
            "mime_type": lecture.mime_type,
            "processing": "agentic"  # Use agentic video understanding
        },
        {
            "type": "video",
            "uri": experiment.uri,
            "mime_type": experiment.mime_type,
            "processing": "static"  # Use static processing
        },
        {"type": "text", "text": "Compare the lecture content with the experiment results."}
    ],
    background=True,
)

while interaction.status == "in_progress":
    time.sleep(5)
    interaction = client.interactions.get(interaction.id)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const lecture = await ai.files.upload({
  file: "path/to/long-lecture.mp4",
  config: { mimeType: "video/mp4" }
});
const experiment = await ai.files.upload({
  file: "path/to/short-experiment.mp4",
  config: { mimeType: "video/mp4" }
});

// Use agentic processing with background execution
let interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    {
      type: "video",
      uri: lecture.uri,
      mime_type: lecture.mimeType,
      processing: "agentic" // Use agentic video understanding
    },
    {
      type: "video",
      uri: experiment.uri,
      mime_type: experiment.mimeType,
      processing: "static" // Use static processing
    },
    { type: "text", text: "Compare the lecture content with the experiment results." }
  ],
  background: true,
});

while (interaction.status === "in_progress") {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  interaction = await ai.interactions.get(interaction.id);
}

console.log(interaction.output_text);
```

@tab REST

```shell
# 1. Start the interaction in the background
interaction=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {
        "type": "video",
        "uri": "'${lecture_uri}'",
        "mime_type": "video/mp4",
        "processing": "agentic"
      },
      {
        "type": "video",
        "uri": "'${experiment_uri}'",
        "mime_type": "video/mp4",
        "processing": "static"
      },
      {"type": "text", "text": "Compare the lecture content with the experiment results."}
    ],
    "background": true
  }')

id=$(echo "$interaction" | jq -r '.id')

# 2. Poll until the interaction finishes
while [ "$(echo "$interaction" | jq -r '.status')" = "in_progress" ]; do
  sleep 5
  interaction=$(curl -s "https://generativelanguage.googleapis.com/v1beta/interactions/$id" \
    -H "x-goog-api-key: $GEMINI_API_KEY")
done

echo "$interaction" | jq '.'
```

:::


### 多轮视频对话

视频上下文会在对话的各轮之间保留。使用智能体式处理时：

- **有状态模式**（使用 `previous_interaction_id`）：服务器会保留视频上下文，无需额外处理。
- **无状态模式**（使用 `step_list`）：在无状态模式下，响应会包含编码视频上下文的 `processing_call` 和 `processing_result` 步骤。你必须在下一个请求的 `step_list` 中包含响应中的所有步骤，以保留视频上下文。虽然目前省略这些步骤不会返回 API 错误，但视频上下文会丢失，从而显著降低后续问题的响应质量。请注意，后续请求中发送的返回步骤会计入输入 token 数。

## 引用内容中的时间戳

你可以使用 `MM:SS` 形式的时间戳，就视频中特定的时间点提问。


:::tabs

@tab Python

```python
prompt = "What are the examples given at 00:05 and 00:10 supposed to show us?"
```

@tab JavaScript

```javascript
const prompt = "What are the examples given at 00:05 and 00:10 supposed to show us?";
```

@tab Java

```java
String prompt = "What are the examples given at 00:05 and 00:10 supposed to show us?";
```

@tab Go

```go
prompt := "What are the examples given at 00:05 and 00:10 supposed to show us?"
```

@tab REST

```shell
PROMPT="What are the examples given at 00:05 and 00:10 supposed to show us?"
```

:::

## 从视频中提取详细洞察

Gemini 模型通过处理**音频和视觉**两种流中的信息，提供强大的视频内容理解能力。这让你能够提取丰富的细节，包括生成视频中所发生内容的描述，以及回答关于其内容的问题。

对于视觉描述，模型以**每秒 1 帧**（FPS）的速率对视频进行采样。这一默认采样率对大多数内容都效果良好，但请注意，对于动作快速或场景切换频繁的视频，它可能会遗漏细节。


:::tabs

@tab Python

```python
prompt = "Describe the key events in this video, providing both audio and visual details. Include timestamps for salient moments."
```

@tab JavaScript

```javascript
const prompt = "Describe the key events in this video, providing both audio and visual details. Include timestamps for salient moments.";
```

@tab Java

```java
String prompt =
    "Describe the key events in this video, providing both audio and visual details. Include timestamps for salient moments.";
```

@tab Go

```go
prompt := "Describe the key events in this video, providing both audio and visual details. Include timestamps for salient moments."
```

@tab REST

```shell
PROMPT="Describe the key events in this video, providing both audio and visual details. Include timestamps for salient moments."
```

:::


## 自定义视频处理

在 `"static"` 模式下，你可以裁剪视频区间、设置自定义帧采样率（`fps` 取值在 `(0, 24]` 区间内），并选择 `content_layers`。Gemini 仅对裁剪的区间和所选层计费 tokens。

### 设置裁剪区间

将 `start_offset` 和 `end_offset` 设置为以 `"s"` 结尾的秒数字符串（例如 `"1200s"` 或 `"10.5s"`）。超出视频长度的 `end_offset` 会被截断到末尾。超出视频长度的 `start_offset` 会返回 `400 INVALID_ARGUMENT`。


:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "video",
            "uri": video_file.uri,
            "mime_type": video_file.mime_type,
            "processing": {
                "type": "static",
                "start_offset": "1200s",
                "end_offset": "1500s",
            },
        },
        {"type": "text", "text": "Summarize this section of the video."},
    ],
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    {
      type: "video",
      uri: videoFile.uri,
      mime_type: videoFile.mimeType,
      processing: {
        type: "static",
        start_offset: "1200s",
        end_offset: "1500s",
      },
    },
    { type: "text", text: "Summarize this section of the video." },
  ],
});
console.log(interaction.output_text);
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {
        "type": "video",
        "uri": "'${file_uri}'",
        "mime_type": "video/mp4",
        "processing": {
          "type": "static",
          "start_offset": "1200s",
          "end_offset": "1500s"
        }
      },
      {"type": "text", "text": "Summarize this section of the video."}
    ]
  }' 2> /dev/null
```

@tab CLI

```bash
FILE=$(gemini-api files upload path/to/sample.mp4 --wait)
gemini-api generate -m gemini-4-hydrogen --body '{"input": [
  {"type": "video", "uri": "'"$FILE"'", "mime_type": "video/mp4",
   "processing": {"type": "static", "start_offset": "1200s", "end_offset": "1500s"}},
  {"type": "text", "text": "Summarize this section of the video."}
]}'
```

:::


### 设置自定义帧率

你可以在 `processing` 配置对象中传入 `fps` 参数来设置自定义帧率采样。


:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "video",
            "uri": video_file.uri,
            "mime_type": video_file.mime_type,
            "processing": {
                "type": "static",
                "fps": 0.5,  # Sample 1 frame every 2 seconds
            },
        },
        {"type": "text", "text": "Describe the scene changes in this video."},
    ],
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    {
      type: "video",
      uri: videoFile.uri,
      mime_type: videoFile.mimeType,
      processing: {
        type: "static",
        fps: 0.5, // Sample 1 frame every 2 seconds
      },
    },
    { type: "text", text: "Describe the scene changes in this video." },
  ],
});
console.log(interaction.output_text);
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {
        "type": "video",
        "uri": "'${file_uri}'",
        "mime_type": "video/mp4",
        "processing": {
          "type": "static",
          "fps": 0.5
        }
      },
      {"type": "text", "text": "Describe the scene changes in this video."}
    ]
  }' 2> /dev/null
```

:::


### 选择视频内容层

默认情况下，`"static"` 模式包含采样帧和音频（`content_layers: ["frames", "audio"]`）。传入 `content_layers` 可以选择任意组合：

*   `"frames"`：采样的视觉帧，按 `resolution` 和 `fps` 计费。
*   `"audio"`：原始音轨，按标准音频 token 费率计费。
*   `"transcript"`：带时间戳的文本转写，按文本 tokens 计费。

对于长视频，请先请求 `"transcript"` 以低成本找到时间戳，然后使用 `"frames"` 检查该片段：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

video_file = client.files.upload(file="keynote_recording.mp4")

# 1. Scan the transcript first at low token cost.
transcript_turn = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "video",
            "uri": video_file.uri,
            "mime_type": video_file.mime_type,
            "processing": {
                "type": "static",
                "content_layers": ["transcript"],
            },
        },
        {
            "type": "text",
            "text": "Find the timestamps where the speaker demos the architecture diagram.",
        },
    ],
)
print(transcript_turn.output_text)

# 2. Zoom into the matching clip with frames.
detail_turn = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "video",
            "uri": video_file.uri,
            "mime_type": video_file.mime_type,
            "processing": {
                "type": "static",
                "start_offset": "420s",
                "end_offset": "465s",
                "fps": 2.0,
                "content_layers": ["frames"],
            },
        },
        {
            "type": "text",
            "text": "Describe the architecture diagram in this clip and summarize the explanation.",
        },
    ],
)

print(detail_turn.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const videoFile = await ai.files.upload({
  file: "keynote_recording.mp4",
  config: { mimeType: "video/mp4" },
});

// 1. Scan the transcript first at low token cost.
const transcriptTurn = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    {
      type: "video",
      uri: videoFile.uri,
      mime_type: videoFile.mimeType,
      processing: {
        type: "static",
        content_layers: ["transcript"],
      },
    },
    {
      type: "text",
      text: "Find the timestamps where the speaker demos the architecture diagram.",
    },
  ],
});
console.log(transcriptTurn.output_text);

// 2. Zoom into the matching clip with frames.
const detailTurn = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    {
      type: "video",
      uri: videoFile.uri,
      mime_type: videoFile.mimeType,
      processing: {
        type: "static",
        start_offset: "420s",
        end_offset: "465s",
        fps: 2.0,
        content_layers: ["frames"],
      },
    },
    {
      type: "text",
      text: "Describe the architecture diagram in this clip and summarize the explanation.",
    },
  ],
});

console.log(detailTurn.output_text);
```

@tab REST

```shell
# 1. Scan the transcript first at low token cost.
curl -X POST "https://generativelanguage.googleapis.com/v1/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {
        "type": "video",
        "uri": "https://generativelanguage.googleapis.com/v1beta/files/VIDEO_FILE_ID",
        "mime_type": "video/mp4",
        "processing": {
          "type": "static",
          "content_layers": ["transcript"]
        }
      },
      {"type": "text", "text": "Find the timestamps where the speaker demos the architecture diagram."}
    ]
  }'

# 2. Zoom into the matching clip with frames.
curl -X POST "https://generativelanguage.googleapis.com/v1/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {
        "type": "video",
        "uri": "https://generativelanguage.googleapis.com/v1beta/files/VIDEO_FILE_ID",
        "mime_type": "video/mp4",
        "processing": {
          "type": "static",
          "start_offset": "420s",
          "end_offset": "465s",
          "fps": 2.0,
          "content_layers": ["frames"]
        }
      },
      {"type": "text", "text": "Describe the architecture diagram in this clip and summarize the explanation."}
    ]
  }'
```

:::


## 支持的视频格式

Gemini 支持以下视频格式 MIME 类型：

* `video/mp4`
* `video/mpeg`
* `video/mov`
* `video/avi`
* `video/x-flv`
* `video/mpg`
* `video/webm`
* `video/wmv`
* `video/3gpp`

## 视频的技术细节

- **支持的模型与上下文**：所有 Gemini 模型都能处理视频数据。
  -   拥有 1M 上下文窗口的模型默认（低媒体分辨率）可处理最长 3 小时的视频，在高媒体分辨率下可处理最长 1 小时的视频。

- **处理模式**：Gemini 4 Carbon、Gemini 4 Argon、Gemini 4 Neon、Gemini 4 Hydrogen、3.8 Flash、3.6 Flash、3.5 Flash Lite 及之后的模型支持两种视频处理模式：
  -   **静态**：以 1 FPS 提取帧并放入上下文（所有模型的默认模式）。音频以 1Kbps（单声道）处理。每秒添加时间戳。最适合短视频片段或每一帧都很重要的场景（例如逐帧检查）。请注意，快速动作序列可能因 1 FPS 的采样率而丢失细节。
  -   **智能体式**：模型会动态浏览视频，按需加载转写文本和/或帧和/或音频。对于长内容，这可减少最多 88% 的 tokens，不过对于短视频（少于 5 分钟）或宽泛查询，导航可能因内部推理和工具往返而增加首 token 时间（TTFT）和总 token 用量。最适合长视频和定向查询，以优化 token 成本和响应质量。受支持的模型：Gemini 4 Carbon、Gemini 4 Argon、Gemini 4 Neon、Gemini 4 Hydrogen、3.8 Flash、3.6 Flash 和 3.5 Flash Lite。详情请参阅[智能体式视频理解](/docs/video-understanding#agentic-video-understanding)。

- **Token 计算（静态模式）**：视频的每一秒按如下方式 token 化：
  -   单独的帧（以 1 FPS 采样）：
      -   如果 `media_resolution` 设置为低，每帧按 66 个 tokens 计。
      -   否则，每帧按 258 个 tokens 计。

  -   音频：每秒 32 个 tokens。
  -   还会包含元数据。
  -   总计：在默认（低）媒体分辨率下，约每秒视频 100 个 tokens；在高媒体分辨率下，约每秒视频 300 个 tokens。

- **Token 计算（智能体式模式）**：token 用量取决于内容复杂度和模型的导航策略。视频探索期间生成的导航推理 tokens 计入**思考 tokens**（`total_thought_tokens`），而按需加载的帧、音频和转写文本计入工具使用 tokens（`total_tool_use_tokens`）。对于长内容，智能体式处理的总 token 用量通常比静态处理少最多 88%，因为模型只加载回答提示词所需的转写文本和/或帧和/或音频（参见 [tokens 指南](/docs/tokens#video)）。
- **媒体分辨率**：Gemini 3 通过 `media_resolution` 参数引入了对多模态视觉处理的细粒度控制。`media_resolution` 参数决定**每个输入图像或视频帧分配的最大 tokens 数。**更高的分辨率可提升模型读取细小文字或识别微小细节的能力，但会增加 token 用量和延迟。`media_resolution` 和 `processing` 参数相互独立：你可以在同一视频输入上同时设置两者。

如需详细了解 token 计算，请参阅 [tokens](/docs/tokens) 指南。

- **时间戳格式**：在提示词中引用视频中的特定时刻时，请使用 `MM:SS` 格式（例如 `01:15` 表示 1 分 15 秒）。
- **提示词位置**：如果同时包含文本和单个视频，请在 `input` 数组中把文本提示词放在视频部分*之后*。
- **长请求的超时**：对于需要较长处理时间或复杂多步推理的视频，请使用流式或[后台执行](/docs/background-execution)。在高负载下经历后端重试的同步非流式请求可能超过连接或身份验证 token 的有效窗口，从而表现为意外的 `401 Unauthorized` 或超时错误。流式传输可保持连接活跃，并展示中间推理和工具调用进度。

## 后续步骤

- [媒体分辨率](/docs/media-resolution)：控制视频帧的分辨率，以平衡质量和 token 用量。
- [Tokens](/docs/tokens)：了解视频内容在静态和智能体式处理模式下如何被 token 化。
- [后台执行](/docs/background-execution)：异步运行长时间运行的视频理解任务，以避免连接超时。
- [系统指令](/docs/text-generation#system-instructions)：系统指令让你可以根据具体需求和用例引导模型的行为。
- [Files API](/docs/files)：详细了解如何上传和管理用于 Gemini 的文件。
- [文件提示词策略](/docs/files#prompt-guide)：Gemini API 支持使用文本、图像、音频和视频数据进行提示，这也称为多模态提示。
- [安全指南](/docs/safety-guidance)：有时生成式 AI 模型会产生意外输出，例如不准确、有偏见或冒犯性的内容。后处理和人工评估对于限制此类输出造成伤害的风险至关重要。
