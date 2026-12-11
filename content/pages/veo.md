---
title: Veo 视频生成
description: 使用 Gemini API 的 Veo 3.1 生成带原生音频的 8 秒视频，支持文本/图像转视频、宽高比与分辨率控制、参考图像、首尾帧插值及视频扩展。
updated: 2026-12-11
---

:::warning
Gemini API 中的 Veo 3.1 Preview（`veo-3.1-generate-preview`、`veo-3.1-fast-generate-preview` 和 `veo-3.1-lite-generate-preview`）已于 **2026 年 10 月 22 日**[关停](/docs/deprecations)。请迁移到 [Gemini Omni Flash](/docs/models/gemini-omni-flash)（`gemini-omni-1.2-flash`），或通过 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) 使用可用的正式版模型，以避免服务中断。
:::


**要了解视频理解功能**，请参阅[视频理解](/docs/video-understanding)指南。

[Veo 3.1](https://deepmind.google/models/veo/) 是一款用于生成 8 秒视频（720p、1080p 或 4k）的模型，并原生生成音频。你可以通过 Gemini API 以编程方式访问该模型。如需详细了解可用的 Veo 模型变体，请参阅[模型版本](/docs/veo#model-versions)一节。

Veo 3.1 擅长多种视觉和电影风格，并引入了多项新能力：

* **竖屏视频**：可在横向（`16:9`）和纵向（`9:16`）视频之间选择。
* **视频扩展**：扩展之前使用 Veo 生成的视频。
* **特定帧生成**：通过指定第一帧和最后一帧来生成视频。
* **基于图像的指导**：使用最多三张参考图像来指导生成视频的内容。

如需了解如何为视频生成编写有效的文本提示，请参阅 [Veo 提示指南](/docs/veo#prompt-guide)

## 文本转视频生成

以下示例展示了如何生成带[对话](/docs/veo#dialogue)、[电影级写实](/docs/veo#realism)或[创意动画](/docs/veo#style)的视频：

### 对话与音效


:::tabs

@tab Python

```python
import time
from google import genai
from google.genai import types

client = genai.Client()

prompt = """A close up of two people staring at a cryptic drawing on a wall, torchlight flickering.
A man murmurs, 'This must be it. That's the secret code.' The woman looks at him and whispering excitedly, 'What did you find?'"""

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the generated video.
generated_video = operation.response.generated_videos[0]
client.files.download(file=generated_video.video, destination="dialogue_example.mp4")
print("Generated video saved to dialogue_example.mp4")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt = `A close up of two people staring at a cryptic drawing on a wall, torchlight flickering.
A man murmurs, 'This must be it. That's the secret code.' The woman looks at him and whispering excitedly, 'What did you find?'`;

let operation = await ai.models.generateVideos({
    model: "veo-3.1-generate-preview",
    prompt: prompt,
});

// Poll the operation status until the video is ready.
while (!operation.done) {
    console.log("Waiting for video generation to complete...")
    await new Promise((resolve) => setTimeout(resolve, 10000));
    operation = await ai.operations.getVideosOperation({
        operation: operation,
    });
}

// Download the generated video.
const video = operation.response?.generatedVideos?.[0]?.video;
if (video) {
    await ai.files.download({
        file: video,
        downloadPath: "dialogue_example.mp4",
    });
    console.log(`Generated video saved to dialogue_example.mp4`);
}
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "os"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    prompt := `A close up of two people staring at a cryptic drawing on a wall, torchlight flickering.
    A man murmurs, 'This must be it. That's the secret code.' The woman looks at him and whispering excitedly, 'What did you find?'`

    operation, _ := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        prompt,
        nil,
        nil,
    )

    // Poll the operation status until the video is ready.
    for !operation.Done {
    log.Println("Waiting for video generation to complete...")
        time.Sleep(10 * time.Second)
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Download the generated video.
    video := operation.Response.GeneratedVideos[0]
    client.Files.Download(ctx, video.Video, nil)
    fname := "dialogue_example.mp4"
    _ = os.WriteFile(fname, video.Video.VideoBytes, 0644)
    log.Printf("Generated video saved to %s\n", fname)
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.GenerateVideosOperation;
import com.google.genai.types.GeneratedVideo;

Client client = new Client();

String prompt =
    "A close up of two people staring at a cryptic drawing on a wall, torchlight flickering.\n"
        + "A man murmurs, 'This must be it. That's the secret code.' The woman looks at him and whispering excitedly, 'What did you find?'";

GenerateVideosOperation operation =
    client.models.generateVideos("veo-3.1-generate-preview", prompt, null, null);

// Poll the operation status until the video is ready.
while (!operation.done().orElse(false)) {
  System.out.println("Waiting for video generation to complete...");
  Thread.sleep(10000);
  operation = client.operations.getVideosOperation(operation, null);
}

// Download the generated video.
GeneratedVideo generatedVideo = operation.response().get().generatedVideos().get().get(0);
client.files.download(generatedVideo, "dialogue_example.mp4", null);
System.out.println("Generated video saved to dialogue_example.mp4");
```

@tab REST

```shell
# Note: This script uses jq to parse the JSON response.
# GEMINI API Base URL
BASE_URL="https://generativelanguage.googleapis.com/v1beta"

# Send request to generate video and capture the operation name into a variable.
operation_name=$(curl -s "${BASE_URL}/models/veo-3.1-generate-preview:predictLongRunning" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X "POST" \
  -d '{
    "instances": [{
        "prompt": "A close up of two people staring at a cryptic drawing on a wall, torchlight flickering. A man murmurs, \"This must be it. That'\''s the secret code.\" The woman looks at him and whispering excitedly, \"What did you find?\""
      }
    ]
  }' | jq -r .name)

# Poll the operation status until the video is ready
while true; do
  # Get the full JSON status and store it in a variable.
  status_response=$(curl -s -H "x-goog-api-key: $GEMINI_API_KEY" "${BASE_URL}/${operation_name}")

  # Check the "done" field from the JSON stored in the variable.
  is_done=$(echo "${status_response}" | jq .done)

  if [ "${is_done}" = "true" ]; then
    # Extract the download URI from the final response.
    video_uri=$(echo "${status_response}" | jq -r '.response.generateVideoResponse.generatedSamples[0].video.uri')
    echo "Downloading video from: ${video_uri}"

    # Download the video using the URI and API key and follow redirects.
    curl -L -o dialogue_example.mp4 -H "x-goog-api-key: $GEMINI_API_KEY" "${video_uri}"
    break
  fi
  # Wait for 5 seconds before checking again.
  sleep 10
done
```

:::


### 电影级写实


:::tabs

@tab Python

```python
import time
from google import genai
from google.genai import types

client = genai.Client()

prompt = """Drone shot following a classic red convertible driven by a man along a winding coastal road at sunset, waves crashing against the rocks below.
The convertible accelerates fast and the engine roars loudly."""

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the generated video.
generated_video = operation.response.generated_videos[0]
client.files.download(file=generated_video.video, destination="realism_example.mp4")
print("Generated video saved to realism_example.mp4")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt = `Drone shot following a classic red convertible driven by a man along a winding coastal road at sunset, waves crashing against the rocks below.
The convertible accelerates fast and the engine roars loudly.`;

let operation = await ai.models.generateVideos({
    model: "veo-3.1-generate-preview",
    prompt: prompt,
});

// Poll the operation status until the video is ready.
while (!operation.done) {
    console.log("Waiting for video generation to complete...")
    await new Promise((resolve) => setTimeout(resolve, 10000));
    operation = await ai.operations.getVideosOperation({
        operation: operation,
    });
}

// Download the generated video.
const video = operation.response?.generatedVideos?.[0]?.video;
if (video) {
    await ai.files.download({
        file: video,
        downloadPath: "realism_example.mp4",
    });
    console.log(`Generated video saved to realism_example.mp4`);
}
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "os"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    prompt := `Drone shot following a classic red convertible driven by a man along a winding coastal road at sunset, waves crashing against the rocks below.
  The convertible accelerates fast and the engine roars loudly.`

    operation, _ := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        prompt,
        nil,
        nil,
    )

    // Poll the operation status until the video is ready.
    for !operation.Done {
    log.Println("Waiting for video generation to complete...")
        time.Sleep(10 * time.Second)
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Download the generated video.
    video := operation.Response.GeneratedVideos[0]
    client.Files.Download(ctx, video.Video, nil)
    fname := "realism_example.mp4"
    _ = os.WriteFile(fname, video.Video.VideoBytes, 0644)
    log.Printf("Generated video saved to %s\n", fname)
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.GenerateVideosOperation;
import com.google.genai.types.GeneratedVideo;

Client client = new Client();

String prompt =
    "Drone shot following a classic red convertible driven by a man along a winding coastal road at sunset, waves crashing against the rocks below.\n"
        + "The convertible accelerates fast and the engine roars loudly.";

GenerateVideosOperation operation =
    client.models.generateVideos("veo-3.1-generate-preview", prompt, null, null);

// Poll the operation status until the video is ready.
while (!operation.done().orElse(false)) {
  System.out.println("Waiting for video generation to complete...");
  Thread.sleep(10000);
  operation = client.operations.getVideosOperation(operation, null);
}

// Download the generated video.
GeneratedVideo generatedVideo = operation.response().get().generatedVideos().get().get(0);
client.files.download(generatedVideo, "realism_example.mp4", null);
System.out.println("Generated video saved to realism_example.mp4");
```

@tab REST

```shell
# Note: This script uses jq to parse the JSON response.
# GEMINI API Base URL
BASE_URL="https://generativelanguage.googleapis.com/v1beta"

# Send request to generate video and capture the operation name into a variable.
operation_name=$(curl -s "${BASE_URL}/models/veo-3.1-generate-preview:predictLongRunning" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X "POST" \
  -d '{
    "instances": [{
        "prompt": "Drone shot following a classic red convertible driven by a man along a winding coastal road at sunset, waves crashing against the rocks below. The convertible accelerates fast and the engine roars loudly."
      }
    ]
  }' | jq -r .name)

# Poll the operation status until the video is ready
while true; do
  # Get the full JSON status and store it in a variable.
  status_response=$(curl -s -H "x-goog-api-key: $GEMINI_API_KEY" "${BASE_URL}/${operation_name}")

  # Check the "done" field from the JSON stored in the variable.
  is_done=$(echo "${status_response}" | jq .done)

  if [ "${is_done}" = "true" ]; then
    # Extract the download URI from the final response.
    video_uri=$(echo "${status_response}" | jq -r '.response.generateVideoResponse.generatedSamples[0].video.uri')
    echo "Downloading video from: ${video_uri}"

    # Download the video using the URI and API key and follow redirects.
    curl -L -o realism_example.mp4 -H "x-goog-api-key: $GEMINI_API_KEY" "${video_uri}"
    break
  fi
  # Wait for 5 seconds before checking again.
  sleep 10
done
```

:::


### 创意动画


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()
prompt = "A whimsical stop-motion animation of a tiny robot tending to a garden of glowing mushrooms on a miniature planet."

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the generated video.
generated_video = operation.response.generated_videos[0]
client.files.download(file=generated_video.video, destination="style_example.mp4")
print("Generated video saved to style_example.mp4")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt = "A whimsical stop-motion animation of a tiny robot tending to a garden of glowing mushrooms on a miniature planet.";

let operation = await ai.models.generateVideos({
    model: "veo-3.1-generate-preview",
    prompt: prompt,
});

// Poll the operation status until the video is ready.
while (!operation.done) {
    console.log("Waiting for video generation to complete...")
    await new Promise((resolve) => setTimeout(resolve, 10000));
    operation = await ai.operations.getVideosOperation({
        operation: operation,
    });
}

// Download the generated video.
const video = operation.response?.generatedVideos?.[0]?.video;
if (video) {
    await ai.files.download({
        file: video,
        downloadPath: "style_example.mp4",
    });
    console.log(`Generated video saved to style_example.mp4`);
}
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "os"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    prompt := `A whimsical stop-motion animation of a tiny robot tending to a garden of glowing mushrooms on a miniature planet.`

    operation, _ := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        prompt,
        nil,
        nil,
    )

    // Poll the operation status until the video is ready.
    for !operation.Done {
    log.Println("Waiting for video generation to complete...")
        time.Sleep(10 * time.Second)
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Download the generated video.
    video := operation.Response.GeneratedVideos[0]
    client.Files.Download(ctx, video.Video, nil)
    fname := "style_example.mp4"
    _ = os.WriteFile(fname, video.Video.VideoBytes, 0644)
    log.Printf("Generated video saved to %s\n", fname)
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.GenerateVideosOperation;
import com.google.genai.types.GeneratedVideo;

Client client = new Client();

String prompt =
    "A whimsical stop-motion animation of a tiny robot tending to a garden of glowing mushrooms on a miniature planet.";

GenerateVideosOperation operation =
    client.models.generateVideos("veo-3.1-generate-preview", prompt, null, null);

// Poll the operation status until the video is ready.
while (!operation.done().orElse(false)) {
  System.out.println("Waiting for video generation to complete...");
  Thread.sleep(10000);
  operation = client.operations.getVideosOperation(operation, null);
}

// Download the generated video.
GeneratedVideo generatedVideo = operation.response().get().generatedVideos().get().get(0);
client.files.download(generatedVideo, "style_example.mp4", null);
System.out.println("Generated video saved to style_example.mp4");
```

@tab REST

```shell
# Note: This script uses jq to parse the JSON response.
# GEMINI API Base URL
BASE_URL="https://generativelanguage.googleapis.com/v1beta"

# Send request to generate video and capture the operation name into a variable.
operation_name=$(curl -s "${BASE_URL}/models/veo-3.1-generate-preview:predictLongRunning" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X "POST" \
  -d '{
    "instances": [{
        "prompt": "A whimsical stop-motion animation of a tiny robot tending to a garden of glowing mushrooms on a miniature planet."
      }
    ]
  }' | jq -r .name)

# Poll the operation status until the video is ready
while true; do
  # Get the full JSON status and store it in a variable.
  status_response=$(curl -s -H "x-goog-api-key: $GEMINI_API_KEY" "${BASE_URL}/${operation_name}")

  # Check the "done" field from the JSON stored in the variable.
  is_done=$(echo "${status_response}" | jq .done)

  if [ "${is_done}" = "true" ]; then
    # Extract the download URI from the final response.
    video_uri=$(echo "${status_response}" | jq -r '.response.generateVideoResponse.generatedSamples[0].video.uri')
    echo "Downloading video from: ${video_uri}"

    # Download the video using the URI and API key and follow redirects.
    curl -L -o style_example.mp4 -H "x-goog-api-key: $GEMINI_API_KEY" "${video_uri}"
    break
  fi
  # Wait for 5 seconds before checking again.
  sleep 10
done
```

:::


## 控制宽高比

Veo 3.1 允许你创建横向（`16:9`，默认设置）或纵向（`9:16`）视频。你可以使用 `aspect_ratio` 参数告诉模型你想要哪一种：


:::tabs

@tab Python

```python
import time
from google import genai
from google.genai import types

client = genai.Client()

prompt = """A montage of pizza making: a chef tossing and flattening the floury dough, ladling rich red tomato sauce in a spiral, sprinkling mozzarella cheese and pepperoni, and a final shot of the bubbling golden-brown pizza, upbeat electronic music with a rhythmical beat is playing, high energy professional video."""

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
    config=types.GenerateVideosConfig(
      aspect_ratio="9:16",
    ),
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the generated video.
generated_video = operation.response.generated_videos[0]
client.files.download(file=generated_video.video, destination="pizza_making.mp4")
print("Generated video saved to pizza_making.mp4")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt = `A montage of pizza making: a chef tossing and flattening the floury dough, ladling rich red tomato sauce in a spiral, sprinkling mozzarella cheese and pepperoni, and a final shot of the bubbling golden-brown pizza, upbeat electronic music with a rhythmical beat is playing, high energy professional video.`;

let operation = await ai.models.generateVideos({
    model: "veo-3.1-generate-preview",
    prompt: prompt,
    config: {
      aspectRatio: "9:16",
    },
});

// Poll the operation status until the video is ready.
while (!operation.done) {
    console.log("Waiting for video generation to complete...")
    await new Promise((resolve) => setTimeout(resolve, 10000));
    operation = await ai.operations.getVideosOperation({
        operation: operation,
    });
}

// Download the generated video.
const video = operation.response?.generatedVideos?.[0]?.video;
if (video) {
    await ai.files.download({
        file: video,
        downloadPath: "pizza_making.mp4",
    });
    console.log(`Generated video saved to pizza_making.mp4`);
}
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "os"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    prompt := `A montage of pizza making: a chef tossing and flattening the floury dough, ladling rich red tomato sauce in a spiral, sprinkling mozzarella cheese and pepperoni, and a final shot of the bubbling golden-brown pizza, upbeat electronic music with a rhythmical beat is playing, high energy professional video.`

  videoConfig := &genai.GenerateVideosConfig{
      AspectRatio: "9:16",
  }

    operation, _ := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        prompt,
        nil,
        videoConfig,
    )

    // Poll the operation status until the video is ready.
    for !operation.Done {
    log.Println("Waiting for video generation to complete...")
        time.Sleep(10 * time.Second)
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Download the generated video.
    video := operation.Response.GeneratedVideos[0]
    client.Files.Download(ctx, video.Video, nil)
    fname := "pizza_making.mp4"
    _ = os.WriteFile(fname, video.Video.VideoBytes, 0644)
    log.Printf("Generated video saved to %s\n", fname)
}
```

@tab REST

```shell
# Note: This script uses jq to parse the JSON response.
# GEMINI API Base URL
BASE_URL="https://generativelanguage.googleapis.com/v1beta"

# Send request to generate video and capture the operation name into a variable.
operation_name=$(curl -s "${BASE_URL}/models/veo-3.1-generate-preview:predictLongRunning" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X "POST" \
  -d '{
    "instances": [{
        "prompt": "A montage of pizza making: a chef tossing and flattening the floury dough, ladling rich red tomato sauce in a spiral, sprinkling mozzarella cheese and pepperoni, and a final shot of the bubbling golden-brown pizza, upbeat electronic music with a rhythmical beat is playing, high energy professional video."
      }
    ],
    "parameters": {
      "aspectRatio": "9:16"
    }
  }' | jq -r .name)

# Poll the operation status until the video is ready
while true; do
  # Get the full JSON status and store it in a variable.
  status_response=$(curl -s -H "x-goog-api-key: $GEMINI_API_KEY" "${BASE_URL}/${operation_name}")

  # Check the "done" field from the JSON stored in the variable.
  is_done=$(echo "${status_response}" | jq .done)

  if [ "${is_done}" = "true" ]; then
    # Extract the download URI from the final response.
    video_uri=$(echo "${status_response}" | jq -r '.response.generateVideoResponse.generatedSamples[0].video.uri')
    echo "Downloading video from: ${video_uri}"

    # Download the video using the URI and API key and follow redirects.
    curl -L -o pizza_making.mp4 -H "x-goog-api-key: $GEMINI_API_KEY" "${video_uri}"
    break
  fi
  # Wait for 5 seconds before checking again.
  sleep 10
done
```

:::


## 控制分辨率

Veo 3.1 还可以直接生成 720p、1080p 或 4k 视频（Veo 3.1 Lite 不支持 4k）。

请注意，分辨率越高，延迟就越高。4k 视频也更贵（请参阅[定价](/docs/pricing)）。

[视频扩展](/docs/veo#extending-veo-videos)也仅限于 720p 视频。


:::tabs

@tab Python

```python
import time
from google import genai
from google.genai import types

client = genai.Client()

prompt = """A stunning drone view of the Grand Canyon during a flamboyant sunset that highlights the canyon's colors. The drone slowly flies towards the sun then accelerates, dives and flies inside the canyon."""

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
    config=types.GenerateVideosConfig(
      resolution="4k",
    ),
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the generated video.
generated_video = operation.response.generated_videos[0]
client.files.download(file=generated_video.video, destination="4k_grand_canyon.mp4")
print("Generated video saved to 4k_grand_canyon.mp4")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt = `A stunning drone view of the Grand Canyon during a flamboyant sunset that highlights the canyon's colors. The drone slowly flies towards the sun then accelerates, dives and flies inside the canyon.`;

let operation = await ai.models.generateVideos({
    model: "veo-3.1-generate-preview",
    prompt: prompt,
    config: {
      resolution: "4k",
    },
});

// Poll the operation status until the video is ready.
while (!operation.done) {
    console.log("Waiting for video generation to complete...")
    await new Promise((resolve) => setTimeout(resolve, 10000));
    operation = await ai.operations.getVideosOperation({
        operation: operation,
    });
}

// Download the generated video.
const video = operation.response?.generatedVideos?.[0]?.video;
if (video) {
    await ai.files.download({
        file: video,
        downloadPath: "4k_grand_canyon.mp4",
    });
    console.log(`Generated video saved to 4k_grand_canyon.mp4`);
}
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "os"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    prompt := `A stunning drone view of the Grand Canyon during a flamboyant sunset that highlights the canyon's colors. The drone slowly flies towards the sun then accelerates, dives and flies inside the canyon.`

  videoConfig := &genai.GenerateVideosConfig{
      Resolution: "4k",
  }

    operation, _ := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        prompt,
        nil,
        videoConfig,
    )

    // Poll the operation status until the video is ready.
    for !operation.Done {
    log.Println("Waiting for video generation to complete...")
        time.Sleep(10 * time.Second)
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Download the generated video.
    video := operation.Response.GeneratedVideos[0]
    client.Files.Download(ctx, video.Video, nil)
    fname := "4k_grand_canyon.mp4"
    _ = os.WriteFile(fname, video.Video.VideoBytes, 0644)
    log.Printf("Generated video saved to %s\n", fname)
}
```

@tab REST

```shell
# Note: This script uses jq to parse the JSON response.
# GEMINI API Base URL
BASE_URL="https://generativelanguage.googleapis.com/v1beta"

# Send request to generate video and capture the operation name into a variable.
operation_name=$(curl -s "${BASE_URL}/models/veo-3.1-generate-preview:predictLongRunning" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X "POST" \
  -d '{
    "instances": [{
        "prompt": "A stunning drone view of the Grand Canyon during a flamboyant sunset that highlights the canyon'\''s colors. The drone slowly flies towards the sun then accelerates, dives and flies inside the canyon."
      }
    ],
    "parameters": {
      "resolution": "4k"
    }
  }' | jq -r .name)

# Poll the operation status until the video is ready
while true; do
  # Get the full JSON status and store it in a variable.
  status_response=$(curl -s -H "x-goog-api-key: $GEMINI_API_KEY" "${BASE_URL}/${operation_name}")

  # Check the "done" field from the JSON stored in the variable.
  is_done=$(echo "${status_response}" | jq .done)

  if [ "${is_done}" = "true" ]; then
    # Extract the download URI from the final response.
    video_uri=$(echo "${status_response}" | jq -r '.response.generateVideoResponse.generatedSamples[0].video.uri')
    echo "Downloading video from: ${video_uri}"

    # Download the video using the URI and API key and follow redirects.
    curl -L -o 4k_grand_canyon.mp4 -H "x-goog-api-key: $GEMINI_API_KEY" "${video_uri}"
    break
  fi
  # Wait for 5 seconds before checking again.
  sleep 10
done
```

:::

## 图像转视频生成

以下代码演示如何先使用 [Gemini Nano Banana 3](/docs/image-generation) 生成一张图像，然后将该图像作为起始帧，用 Veo 3.1 生成视频。


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

prompt = "Panning wide shot of a calico kitten sleeping in the sunshine"

# Step 1: Generate an image with Nano Banana 3.
image = client.models.generate_content(
    model="gemini-nano-banana-3",
    contents=prompt,
    config={"response_modalities":['IMAGE']}
)

# Step 2: Generate video with Veo 3.1 using the image.
operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
    image=image.parts[0].as_image(),
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the video.
video = operation.response.generated_videos[0]
client.files.download(file=video.video, destination="veo3_with_image_input.mp4")
print("Generated video saved to veo3_with_image_input.mp4")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt = "Panning wide shot of a calico kitten sleeping in the sunshine";

// Step 1: Generate an image with Nano Banana 3.
const imageResponse = await ai.models.generateContent({
  model: "gemini-nano-banana-3",
  contents: prompt,
  config: { responseModalities: ["IMAGE"] },
});

const inlineData = imageResponse.candidates?.[0]?.content?.parts?.[0]?.inlineData;

// Step 2: Generate video with Veo 3.1 using the image.
let operation = await ai.models.generateVideos({
  model: "veo-3.1-generate-preview",
  prompt: prompt,
  image: {
    imageBytes: inlineData?.data || '',
    mimeType: inlineData?.mimeType || "image/png",
  },
});

// Poll the operation status until the video is ready.
while (!operation.done) {
  console.log("Waiting for video generation to complete...")
  await new Promise((resolve) => setTimeout(resolve, 10000));
  operation = await ai.operations.getVideosOperation({
    operation: operation,
  });
}

// Download the video.
const video = operation.response?.generatedVideos?.[0]?.video;
if (video) {
    await ai.files.download({
        file: video,
        downloadPath: "veo3_with_image_input.mp4",
    });
    console.log(`Generated video saved to veo3_with_image_input.mp4`);
}
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "os"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    prompt := "Panning wide shot of a calico kitten sleeping in the sunshine"

    // Step 1: Generate an image with Nano Banana 3.
    imageResponse, err := client.Models.GenerateContent(
        ctx,
        "gemini-nano-banana-3",
        prompt,
        nil, // GenerateImagesConfig
    )
    if err != nil {
        log.Fatal(err)
    }

    // Step 2: Generate video with Veo 3.1 using the image.
    operation, err := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        prompt,
        imageResponse.GeneratedImages[0].Image,
        nil, // GenerateVideosConfig
    )
    if err != nil {
        log.Fatal(err)
    }

    // Poll the operation status until the video is ready.
    for !operation.Done {
        log.Println("Waiting for video generation to complete...")
        time.Sleep(10 * time.Second)
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Download the video.
    video := operation.Response.GeneratedVideos[0]
    client.Files.Download(ctx, video.Video, nil)
    fname := "veo3_with_image_input.mp4"
    _ = os.WriteFile(fname, video.Video.VideoBytes, 0644)
    log.Printf("Generated video saved to %s\n", fname)
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.Blob;
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.GenerateVideosOperation;
import com.google.genai.types.GeneratedVideo;
import com.google.genai.types.Image;

Client client = new Client();

String prompt = "Panning wide shot of a calico kitten sleeping in the sunshine";

// Step 1: Generate an image with Nano Banana 3.
GenerateContentResponse imageResponse =
    client.models.generateContent(
        "gemini-nano-banana-3",
        prompt,
        GenerateContentConfig.builder().responseModalities("IMAGE").build());

Blob inlineData = imageResponse.parts().get(0).inlineData().get();
Image image =
    Image.builder()
        .imageBytes(inlineData.data().get())
        .mimeType(inlineData.mimeType().orElse("image/png"))
        .build();

// Step 2: Generate video with Veo 3.1 using the image.
GenerateVideosOperation operation =
    client.models.generateVideos("veo-3.1-generate-preview", prompt, image, null);

// Poll the operation status until the video is ready.
while (!operation.done().orElse(false)) {
  System.out.println("Waiting for video generation to complete...");
  Thread.sleep(10000);
  operation = client.operations.getVideosOperation(operation, null);
}

// Download the video.
GeneratedVideo video = operation.response().get().generatedVideos().get().get(0);
client.files.download(video, "veo3_with_image_input.mp4", null);
System.out.println("Generated video saved to veo3_with_image_input.mp4");
```

:::


### 使用参考图像


:::note
此功能仅适用于 Veo 3.1 模型。
:::


**Veo 3.1** 现在最多接受 3 张参考图像来指导生成视频的内容。提供人物、角色或产品的图像，以在输出视频中保留主体的外观。

例如，使用这三张由 [Nano Banana](/docs/image-generation) 生成的图像作为参考，并配合[精心编写的提示](/docs/veo#use-reference-images)，即可生成以下视频：

| `dress_image` | `woman_image` | `glasses_image` |
| :--- | :--- | :--- |
|  |  |  |


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

prompt = "The video opens with a medium, eye-level shot of a beautiful woman with dark hair and warm brown eyes. She wears a magnificent, high-fashion flamingo dress with layers of pink and fuchsia feathers, complemented by whimsical pink, heart-shaped sunglasses. She walks with serene confidence through the crystal-clear, shallow turquoise water of a sun-drenched lagoon. The camera slowly pulls back to a medium-wide shot, revealing the breathtaking scene as the dress's long train glides and floats gracefully on the water's surface behind her. The cinematic, dreamlike atmosphere is enhanced by the vibrant colors of the dress against the serene, minimalist landscape, capturing a moment of pure elegance and high-fashion fantasy."

dress_reference = types.VideoGenerationReferenceImage(
  image=dress_image, # Generated separately with Nano Banana
  reference_type="asset"
)

sunglasses_reference = types.VideoGenerationReferenceImage(
  image=glasses_image, # Generated separately with Nano Banana
  reference_type="asset"
)

woman_reference = types.VideoGenerationReferenceImage(
  image=woman_image, # Generated separately with Nano Banana
  reference_type="asset"
)

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
    config=types.GenerateVideosConfig(
      reference_images=[dress_reference, glasses_reference, woman_reference],
    ),
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the video.
video = operation.response.generated_videos[0]
client.files.download(file=video.video, destination="veo3.1_with_reference_images.mp4")
print("Generated video saved to veo3.1_with_reference_images.mp4")
```

@tab JavaScript

```javascript
import { GoogleGenAI, VideoGenerationReferenceType } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt = "The video opens with a medium, eye-level shot of a beautiful woman with dark hair and warm brown eyes. She wears a magnificent, high-fashion flamingo dress with layers of pink and fuchsia feathers, complemented by whimsical pink, heart-shaped sunglasses. She walks with serene confidence through the crystal-clear, shallow turquoise water of a sun-drenched lagoon. The camera slowly pulls back to a medium-wide shot, revealing the breathtaking scene as the dress's long train glides and floats gracefully on the water's surface behind her. The cinematic, dreamlike atmosphere is enhanced by the vibrant colors of the dress against the serene, minimalist landscape, capturing a moment of pure elegance and high-fashion fantasy.";

// dressImage, glassesImage, womanImage generated separately with Nano Banana
// and available as objects like { imageBytes: "...", mimeType: "image/png" }

let operation = await ai.models.generateVideos({
  model: "veo-3.1-generate-preview",
  prompt: prompt,
  config: {
    referenceImages: [
      { image: dressImage, referenceType: VideoGenerationReferenceType.ASSET },
      { image: glassesImage, referenceType: VideoGenerationReferenceType.ASSET },
      { image: womanImage, referenceType: VideoGenerationReferenceType.ASSET },
    ],
  },
});

// Poll the operation status until the video is ready.
while (!operation.done) {
  console.log("Waiting for video generation to complete...");
  await new Promise((resolve) => setTimeout(resolve, 10000));
  operation = await ai.operations.getVideosOperation({
    operation: operation,
  });
}

// Download the video.
const video = operation.response?.generatedVideos?.[0]?.video;
if (video) {
    await ai.files.download({
        file: video,
        downloadPath: "veo3.1_with_reference_images.mp4",
    });
    console.log(`Generated video saved to veo3.1_with_reference_images.mp4`);
}
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "os"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

  prompt := `The video opens with a medium, eye-level shot of a beautiful woman with dark hair and warm brown eyes. She wears a magnificent, high-fashion flamingo dress with layers of pink and fuchsia feathers, complemented by whimsical pink, heart-shaped sunglasses. She walks with serene confidence through the crystal-clear, shallow turquoise water of a sun-drenched lagoon. The camera slowly pulls back to a medium-wide shot, revealing the breathtaking scene as the dress's long train glides and floats gracefully on the water's surface behind her. The cinematic, dreamlike atmosphere is enhanced by the vibrant colors of the dress against the serene, minimalist landscape, capturing a moment of pure elegance and high-fashion fantasy.`

  // dressImage, glassesImage, womanImage generated separately with Nano Banana
  // and available as *genai.Image objects.
  var dressImage, glassesImage, womanImage *genai.Image

  dressReference := &genai.VideoGenerationReferenceImage{
    Image: dressImage,
    ReferenceType: "asset",
  }
  sunglassesReference := &genai.VideoGenerationReferenceImage{
    Image: glassesImage,
    ReferenceType: "asset",
  }
  womanReference := &genai.VideoGenerationReferenceImage{
    Image: womanImage,
    ReferenceType: "asset",
  }

    operation, _ := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        prompt,
    nil, // image
        &genai.GenerateVideosConfig{
      ReferenceImages: []*genai.VideoGenerationReferenceImage{
        dressReference,
        sunglassesReference,
        womanReference,
      },
    },
    )

    // Poll the operation status until the video is ready.
    for !operation.Done {
        log.Println("Waiting for video generation to complete...")
        time.Sleep(10 * time.Second)
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Download the video.
    video := operation.Response.GeneratedVideos[0]
    client.Files.Download(ctx, video.Video, nil)
    fname := "veo3.1_with_reference_images.mp4"
    _ = os.WriteFile(fname, video.Video.VideoBytes, 0644)
    log.Printf("Generated video saved to %s\n", fname)
}
```

@tab REST

```shell
# Note: This script uses jq to parse the JSON response.
# It assumes dress_image_base64, glasses_image_base64, and woman_image_base64
# contain base64-encoded image data.

# GEMINI API Base URL
BASE_URL="https://generativelanguage.googleapis.com/v1beta"

# Send request to generate video and capture the operation name into a variable.
operation_name=$(curl -s "${BASE_URL}/models/veo-3.1-generate-preview:predictLongRunning" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X "POST" \
  -d '{
    "instances": [{
      "prompt": "The video opens with a medium, eye-level shot of a beautiful woman with dark hair and warm brown eyes. She wears a magnificent, high-fashion flamingo dress with layers of pink and fuchsia feathers, complemented by whimsical pink, heart-shaped sunglasses. She walks with serene confidence through the crystal-clear, shallow turquoise water of a sun-drenched lagoon. The camera slowly pulls back to a medium-wide shot, revealing the breathtaking scene as the dress'\''s long train glides and floats gracefully on the water'\''s surface behind her. The cinematic, dreamlike atmosphere is enhanced by the vibrant colors of the dress against the serene, minimalist landscape, capturing a moment of pure elegance and high-fashion fantasy.",
      "referenceImages": [
        {
          "image": {"inlineData": {"mimeType": "image/png", "data": "'"$dress_image_base64"'"}},
          "referenceType": "asset"
        },
        {
          "image": {"inlineData": {"mimeType": "image/png", "data": "'"$glasses_image_base64"'"}},
          "referenceType": "asset"
        },
        {
          "image": {"inlineData": {"mimeType": "image/png", "data": "'"$woman_image_base64"'"}},
          "referenceType": "asset"
        }
      ]
    }],
  }' | jq -r .name)

# Poll the operation status until the video is ready
while true; do
  # Get the full JSON status and store it in a variable.
  status_response=$(curl -s -H "x-goog-api-key: $GEMINI_API_KEY" "${BASE_URL}/${operation_name}")

  # Check the "done" field from the JSON stored in the variable.
  is_done=$(echo "${status_response}" | jq .done)

  if [ "${is_done}" = "true" ]; then
    # Extract the download URI from the final response.
    video_uri=$(echo "${status_response}" | jq -r '.response.generateVideoResponse.generatedSamples[0].video.uri')
    echo "Downloading video from: ${video_uri}"

    # Download the video using the URI and API key and follow redirects.
    curl -L -o veo3.1_with_reference_images.mp4 -H "x-goog-api-key: $GEMINI_API_KEY" "${video_uri}"
    break
  fi
  # Wait for 10 seconds before checking again.
  sleep 10
done
```

:::


### 使用首帧和尾帧


:::note
此功能仅适用于 Veo 3.1 模型
:::


**Veo 3.1** 允许你使用插值（即指定视频的第一帧和最后一帧）创建视频。如需了解如何为视频生成编写有效的文本提示，请参阅 [Veo 提示指南](/docs/veo#use-reference-images)。


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

prompt = "A cinematic, haunting video. A ghostly woman with long white hair and a flowing dress swings gently on a rope swing beneath a massive, gnarled tree in a foggy, moonlit clearing. The fog thickens and swirls around her, and she slowly fades away, vanishing completely. The empty swing is left swaying rhythmically on its own in the eerie silence."

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
    image=first_image, # The starting frame is passed as a primary input
    config=types.GenerateVideosConfig(
      last_frame=last_image # The ending frame is passed as a generation constraint in the config
    ),
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the video.
video = operation.response.generated_videos[0]
client.files.download(file=video.video, destination="veo3.1_with_interpolation.mp4")
print("Generated video saved to veo3.1_with_interpolation.mp4")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt = "A cinematic, haunting video. A ghostly woman with long white hair and a flowing dress swings gently on a rope swing beneath a massive, gnarled tree in a foggy, moonlit clearing. The fog thickens and swirls around her, and she slowly fades away, vanishing completely. The empty swing is left swaying rhythmically on its own in the eerie silence.";

// firstImage and lastImage generated separately with Nano Banana
// and available as objects like { imageBytes: "...", mimeType: "image/png" }
let operation = await ai.models.generateVideos({
    model: "veo-3.1-generate-preview",
    prompt: prompt,
    image: firstImage, // The starting frame is passed as a primary input
    config: {
      lastFrame: lastImage, // The ending frame is passed as a generation constraint in the config
    },
});

// Poll the operation status until the video is ready.
while (!operation.done) {
    console.log("Waiting for video generation to complete...")
    await new Promise((resolve) => setTimeout(resolve, 10000));
    operation = await ai.operations.getVideosOperation({
        operation: operation,
    });
}

// Download the video.
const video = operation.response?.generatedVideos?.[0]?.video;
if (video) {
    await ai.files.download({
        file: video,
        downloadPath: "veo3.1_with_interpolation.mp4",
    });
    console.log(`Generated video saved to veo3.1_with_interpolation.mp4`);
}
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "os"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

  prompt := `A cinematic, haunting video. A ghostly woman with long white hair and a flowing dress swings gently on a rope swing beneath a massive, gnarled tree in a foggy, moonlit clearing. The fog thickens and swirls around her, and she slowly fades away, vanishing completely. The empty swing is left swaying rhythmically on its own in the eerie silence.`

  // firstImage and lastImage generated separately with Nano Banana
  // and available as *genai.Image objects.
  var firstImage, lastImage *genai.Image

    operation, _ := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        prompt,
    firstImage, // The starting frame is passed as a primary input
        &genai.GenerateVideosConfig{
      LastFrame: lastImage, // The ending frame is passed as a generation constraint in the config
    },
    )

    // Poll the operation status until the video is ready.
    for !operation.Done {
        log.Println("Waiting for video generation to complete...")
        time.Sleep(10 * time.Second)
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Download the video.
    video := operation.Response.GeneratedVideos[0]
    client.Files.Download(ctx, video.Video, nil)
    fname := "veo3.1_with_interpolation.mp4"
    _ = os.WriteFile(fname, video.Video.VideoBytes, 0644)
    log.Printf("Generated video saved to %s\n", fname)
}
```

@tab REST

```shell
# Note: This script uses jq to parse the JSON response.
# It assumes first_image_base64 and last_image_base64
# contain base64-encoded image data.

# GEMINI API Base URL
BASE_URL="https://generativelanguage.googleapis.com/v1beta"

# Send request to generate video and capture the operation name into a variable.
# The starting frame is passed as a primary input
# The ending frame is passed as a generation constraint in the config
operation_name=$(curl -s "${BASE_URL}/models/veo-3.1-generate-preview:predictLongRunning" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X "POST" \
  -d '{
    "instances": [{
      "prompt": "A cinematic, haunting video. A ghostly woman with long white hair and a flowing dress swings gently on a rope swing beneath a massive, gnarled tree in a foggy, moonlit clearing. The fog thickens and swirls around her, and she slowly fades away, vanishing completely. The empty swing is left swaying rhythmically on its own in the eerie silence.",
      "image": {"inlineData": {"mimeType": "image/png", "data": "'"$first_image_base64"'"}},
      "lastFrame": {"inlineData": {"mimeType": "image/png", "data": "'"$last_image_base64"'"}}
    }],
  }' | jq -r .name)

# Poll the operation status until the video is ready
while true; do
  # Get the full JSON status and store it in a variable.
  status_response=$(curl -s -H "x-goog-api-key: $GEMINI_API_KEY" "${BASE_URL}/${operation_name}")

  # Check the "done" field from the JSON stored in the variable.
  is_done=$(echo "${status_response}" | jq .done)

  if [ "${is_done}" = "true" ]; then
    # Extract the download URI from the final response.
    video_uri=$(echo "${status_response}" | jq -r '.response.generateVideoResponse.generatedSamples[0].video.uri')
    echo "Downloading video from: ${video_uri}"

    # Download the video using the URI and API key and follow redirects.
    curl -L -o veo3.1_with_interpolation.mp4 -H "x-goog-api-key: $GEMINI_API_KEY" "${video_uri}"
    break
  fi
  # Wait for 10 seconds before checking again.
  sleep 10
done
```


| `first_image` | `last_image` | veo3.1_with_interpolation.mp4 |
| --- | --- | --- |
|  |  |  |

:::


## 扩展 Veo 视频


:::note
此功能仅适用于 Veo 3.1 与 Veo 3.1 Fast 模型，不
:::


**包括** Veo 3.1 Lite。

使用 Veo 3.1 可将你之前用 Veo 生成的视频延长 7 秒，最多可扩展 20 次。

输入视频限制：

* 仅限 Veo 生成的、最长 141 秒的视频。
* Gemini API 仅支持对 Veo 生成的视频进行视频扩展。
* 视频应来自之前的生成结果，例如
  `operation.response.generated_videos[0].video`
* 视频会保存 2 天，但如果某个视频被引用于扩展，
  其 2 天存储计时器会重置。你只能扩展在过去两天内生成
  或引用过的视频。
* 输入视频需满足一定的长度、宽高比和尺寸要求：
  *   宽高比：9:16 或 16:9
  *   分辨率：720p
  *   视频长度：141 秒或更短


扩展的输出是一个单一视频，它将用户输入的视频与生成的扩展视频合并，视频总长最多可达 148 秒。

以下示例获取一个 Veo 生成的视频（此处展示其原始提示），并使用 `video` 参数和一个新提示对其进行扩展：

| 提示 | 输出：butterfly_video |
| :--- | :--- |
| 一只折纸蝴蝶扇动翅膀，从法式门飞出，进入花园。 |  |


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

prompt = "Track the butterfly into the garden as it lands on an orange origami flower. A fluffy white puppy runs up and gently pats the flower."

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    video=operation.response.generated_videos[0].video, # This must be a video from a previous generation
    prompt=prompt,
    config=types.GenerateVideosConfig(
        number_of_videos=1,
        resolution="720p"
    ),
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the video.
video = operation.response.generated_videos[0]
client.files.download(file=video.video, destination="veo3.1_extension.mp4")
print("Generated video saved to veo3.1_extension.mp4")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt = "Track the butterfly into the garden as it lands on an orange origami flower. A fluffy white puppy runs up and gently pats the flower.";

// butterflyVideo must be a video from a previous generation
// available as an object like { videoBytes: "...", mimeType: "video/mp4" }
let operation = await ai.models.generateVideos({
    model: "veo-3.1-generate-preview",
    video: butterflyVideo,
    prompt: prompt,
    config: {
        numberOfVideos: 1,
        resolution: "720p",
    },
});

// Poll the operation status until the video is ready.
while (!operation.done) {
    console.log("Waiting for video generation to complete...")
    await new Promise((resolve) => setTimeout(resolve, 10000));
    operation = await ai.operations.getVideosOperation({
        operation: operation,
    });
}

// Download the video.
const video = operation.response?.generatedVideos?.[0]?.video;
if (video) {
    await ai.files.download({
        file: video,
        downloadPath: "veo3.1_extension.mp4",
    });
    console.log(`Generated video saved to veo3.1_extension.mp4`);
}
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "os"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

  prompt := `Track the butterfly into the garden as it lands on an orange origami flower. A fluffy white puppy runs up and gently pats the flower.`

  // butterflyVideo must be a video from a previous generation
  // available as a *genai.Video object.
  var butterflyVideo *genai.Video

    operation, _ := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        prompt,
    nil, // image
    butterflyVideo,
        &genai.GenerateVideosConfig{
      NumberOfVideos: 1,
      Resolution: "720p",
    },
    )

    // Poll the operation status until the video is ready.
    for !operation.Done {
        log.Println("Waiting for video generation to complete...")
        time.Sleep(10 * time.Second)
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Download the video.
    video := operation.Response.GeneratedVideos[0]
    client.Files.Download(ctx, video.Video, nil)
    fname := "veo3.1_extension.mp4"
    _ = os.WriteFile(fname, video.Video.VideoBytes, 0644)
    log.Printf("Generated video saved to %s\n", fname)
}
```

@tab REST

```shell
# Note: This script uses jq to parse the JSON response.
# It assumes butterfly_video_base64 contains base64-encoded
# video data from a previous generation.

# GEMINI API Base URL
BASE_URL="https://generativelanguage.googleapis.com/v1beta"

# Send request to generate video and capture the operation name into a variable.
operation_name=$(curl -s "${BASE_URL}/models/veo-3.1-generate-preview:predictLongRunning" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X "POST" \
  -d '{
    "instances": [{
      "prompt": "Track the butterfly into the garden as it lands on an orange origami flower. A fluffy white puppy runs up and gently pats the flower.",
      "video": {"inlineData": {"mimeType": "video/mp4", "data": "'"$butterfly_video_base64"'"}}
    }],
    "parameters": {
      "numberOfVideos": 1,
      "resolution": "720p"
    }
  }' | jq -r .name)

# Poll the operation status until the video is ready
while true; do
  # Get the full JSON status and store it in a variable.
  status_response=$(curl -s -H "x-goog-api-key: $GEMINI_API_KEY" "${BASE_URL}/${operation_name}")

  # Check the "done" field from the JSON stored in the variable.
  is_done=$(echo "${status_response}" | jq .done)

  if [ "${is_done}" = "true" ]; then
    # Extract the download URI from the final response.
    video_uri=$(echo "${status_response}" | jq -r '.response.generateVideoResponse.generatedSamples[0].video.uri')
    echo "Downloading video from: ${video_uri}"

    # Download the video using the URI and API key and follow redirects.
    curl -L -o veo3.1_extension.mp4 -H "x-goog-api-key: $GEMINI_API_KEY" "${video_uri}"
    break
  fi
  # Wait for 10 seconds before checking again.
  sleep 10
done
```

如需了解如何为视频生成编写有效的文本提示，请参阅
  [Veo 提示指南](/docs/veo#extend-prompt)。

:::

## 处理异步操作

视频生成是一项计算密集型任务。当你向 API 发送请求时，它会启动一个长时间运行的任务，并立即返回一个 `operation` 对象。然后你必须轮询，直到视频就绪，这由 `done` 状态为 true 来表示。

此过程的核心是一个轮询循环，它会定期检查任务状态。


:::tabs

@tab Python

```python
import time
from google import genai
from google.genai import types

client = genai.Client()

# After starting the job, you get an operation object.
operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt="A cinematic shot of a majestic lion in the savannah.",
)

# Alternatively, you can use operation.name to get the operation.
operation = types.GenerateVideosOperation(name=operation.name)

# This loop checks the job status every 10 seconds.
while not operation.done:
    time.sleep(10)
    # Refresh the operation object to get the latest status.
    operation = client.operations.get(operation)

# Once done, the result is in operation.response.
# ... process and download your video ...
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

// After starting the job, you get an operation object.
let operation = await ai.models.generateVideos({
  model: "veo-3.1-generate-preview",
  prompt: "A cinematic shot of a majestic lion in the savannah.",
});

// Alternatively, you can use operation.name to get the operation.
// operation = types.GenerateVideosOperation(name=operation.name)

// This loop checks the job status every 10 seconds.
while (!operation.done) {
    await new Promise((resolve) => setTimeout(resolve, 1000));
    // Refresh the operation object to get the latest status.
    operation = await ai.operations.getVideosOperation({ operation });
}

// Once done, the result is in operation.response.
// ... process and download your video ...
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "time"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    // After starting the job, you get an operation object.
    operation, _ := client.Models.GenerateVideos(
        ctx,
        "veo-3.1-generate-preview",
        "A cinematic shot of a majestic lion in the savannah.",
        nil,
        nil,
    )

    // This loop checks the job status every 10 seconds.
    for !operation.Done {
        time.Sleep(10 * time.Second)
        // Refresh the operation object to get the latest status.
        operation, _ = client.Operations.GetVideosOperation(ctx, operation, nil)
    }

    // Once done, the result is in operation.Response.
    // ... process and download your video ...
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.GenerateVideosOperation;

Client client = new Client();

// After starting the job, you get an operation object.
GenerateVideosOperation operation =
    client.models.generateVideos(
        "veo-3.1-generate-preview",
        "A cinematic shot of a majestic lion in the savannah.",
        null,
        null);

// Alternatively, you can use operation.name to construct the operation.
operation = GenerateVideosOperation.builder().name(operation.name().get()).build();

// This loop checks the job status every 10 seconds.
while (!operation.done().orElse(false)) {
  Thread.sleep(10000);
  // Refresh the operation object to get the latest status.
  operation = client.operations.getVideosOperation(operation, null);
}

// Once done, the result is in operation.response().
// ... process and download your video ...
```

@tab REST

```shell
# Note: This script uses jq to parse the JSON response.
# GEMINI API Base URL
BASE_URL="https://generativelanguage.googleapis.com/v1beta"

# Send request to generate video and capture the operation name into a variable.
operation_name=$(curl -s "${BASE_URL}/models/veo-3.1-generate-preview:predictLongRunning" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -X "POST" \
  -d '{
    "instances": [{
        "prompt": "A cinematic shot of a majestic lion in the savannah."
      }
    ]
  }' | jq -r .name)

# This loop checks the job status every 10 seconds.
while true; do
  # Get the full JSON status and store it in a variable.
  status_response=$(curl -s -H "x-goog-api-key: $GEMINI_API_KEY" "${BASE_URL}/${operation_name}")

  # Check the "done" field from the JSON stored in the variable.
  is_done=$(echo "${status_response}" | jq .done)

  if [ "${is_done}" = "true" ]; then
    # Once done, the result is in status_response.
    # ... process and download your video ...
    echo "Video generation complete."
    break
  fi
  # Wait for 10 seconds before checking again.
  echo "Waiting for video generation to complete..."
  sleep 10
done
```

:::


## Veo API 参数与规范

以下是你可以在 API 请求中设置、用于控制视频生成过程的参数。

| 参数 | Veo 3.1 和 Veo 3.1 Fast | Veo 3.1 Lite | Veo 3 和 Veo 3 Fast |
| :--- | :--- | :--- | :--- |
| 实例 |  |  |  |
| `prompt`：视频的文本描述。支持音频提示。 | `string` | `string` | `string` |
| `image`：用于制作动画的初始图像。 | `Image` 对象 | `Image` 对象 | `Image` 对象 |
| `lastFrame`：用于插值视频过渡的最终图像。必须与 `image` 参数配合使用。 | `Image` 对象 | `Image` 对象 | `Image` 对象 |
| `referenceImages`：最多三张用作风格和内容参考的图像。 | `VideoGenerationReferenceImage` 对象 | `n/a` 对象 | n/a |
| `video`：用于视频扩展的视频。 | 来自之前生成结果的 `Video` 对象 | n/a | n/a |
| 参数 |  |  |  |
| `aspectRatio`：视频的宽高比。 | `"16:9"`（默认）、`"9:16"` | `"16:9"`（默认）、`"9:16"` | `"16:9"`（默认）、`"9:16"` |
| `durationSeconds`：生成视频的时长。 | `"4"`、`"6"`、`"8"`。使用扩展、参考图像或 1080p 和 4k 分辨率时必须为 "8" | `"4"`、`"6"`、`"8"`。使用参考图像或 1080p 时必须为 "8" | `"4"`、`"6"`、`"8"`。使用扩展、参考图像或 1080p 和 4k 分辨率时必须为 "8" |
| `personGeneration`：控制人物生成。（区域限制请参阅[限制](/docs/veo#limitations)） | 文本转视频与扩展：仅 `"allow_all"`；图像转视频、插值与参考图像：仅 `"allow_adult"` | 文本转视频：仅 `"allow_all"`；图像转视频、插值与参考图像：仅 `"allow_adult"` | 文本转视频：仅 `"allow_all"`；图像转视频：仅 `"allow_adult"` |
| `resolution`：视频的分辨率。 | `"720p"`（默认）、`"1080p"`（仅支持 8 秒时长）、`"4k"`（仅支持 8 秒时长）；扩展时仅支持 `"720p"` | `"720p"`（默认）、`"1080p"`（仅支持 8 秒时长） | `"720p"`（默认）、`"1080p"`（仅支持 8 秒时长）、`"4k"`（仅支持 8 秒时长）；扩展时仅支持 `"720p"` |

请注意，`seed` 参数也可用于 Veo 3 模型。
它并不保证确定性，但能略微提升确定性。

## 模型功能

| 功能 | Veo 3.1 和 Veo 3.1 Fast | Veo 3.1 Lite | Veo 3 和 Veo 3 Fast |
| :--- | :--- | :--- | :--- |
| **音频：** 随视频原生生成音频。 | ✔️ 始终开启 | ✔️ 始终开启 | ✔️ 始终开启 |
| **输入模态：** 用于生成的输入类型。 | 文本转视频、图像转视频、视频转视频 | 文本转视频、图像转视频 | 文本转视频、图像转视频 |
| **分辨率：** 视频的输出分辨率。 | 720p、1080p（仅 8 秒时长）、4k（仅 8 秒时长）；使用视频扩展时仅支持 720p。 | 720p、1080p（仅 8 秒时长） | 720p 和 1080p（仅 16:9） |
| **帧率：** 视频的输出帧率。 | 24fps | 24fps | 24fps |
| **视频时长：** 生成视频的时长。 | 8 秒、6 秒、4 秒；仅当使用 1080p 或 4k 或使用参考图像时为 8 秒 | 8 秒、6 秒、4 秒；仅当使用 1080p 或使用参考图像时为 8 秒 | 8 秒 |
| **每次请求的视频数：** 每次请求生成的视频数量。 | 1 | 1 | 1 |
| **状态：** 模型可用性 | [预览版](/docs/models#preview) | [预览版](/docs/models#preview) | [稳定版](/docs/models#stable) |

## 限制

* **多视频提示：** 目前不支持跨多个视频进行引用或推理。尝试多视频提示可能导致模型性能下降或产生意外输出。
* **语言支持：** 完全支持英语（EN），但其他语言尚未经过评估，因此可能可用，但结果会有差异。
* **请求延迟：** 最短 11 秒；最长 6 分钟（高峰时段）。
* **区域限制：** 在欧盟、英国、瑞士、中东和北非地区，`personGeneration`
  只允许使用 `allow_adult`。
* **视频保留：** 生成的视频会在服务器上存储 2 天，
  之后将被删除。如需保存本地副本，你必须在生成后 2 天内下载
  视频。扩展后的视频按新生成的视频处理。
* **水印：** Veo 创建的视频使用 [SynthID](https://deepmind.google/technologies/synthid/) 添加水印，这是我们用于为 AI 生成内容
  添加水印并进行识别的工具。视频可通过
  [SynthID](https://deepmind.google/science/synthid/) 验证平台进行验证。
* **安全：** 生成的视频会经过安全过滤和
  记忆检查流程，以帮助降低隐私、版权和
  偏见风险。
* **音频错误：** Veo 3.1 有时会因为安全过滤器或音频的
  其他处理问题而阻止视频生成。如果你的视频被阻止生成，
  则不会向你收费。

## Veo 提示指南

本节包含使用 Veo 可以创建的视频示例，并展示如何修改提示以产生不同的结果。

### 安全过滤器

Veo 在 Gemini 中应用安全过滤器，以帮助确保
生成的视频和上传的照片不包含攻击性内容。
违反我们[条款与准则](/docs/usage-policies#abuse-monitoring)的提示会被阻止。

### 提示编写基础

好的提示应具有描述性且清晰。要充分发挥 Veo 的能力，请先
确定你的核心想法，通过添加关键词和修饰词来完善想法，
并将视频专用术语融入提示中。

提示中应包含以下要素：

* **主体**：你希望在视频中出现的物体、人物、动物或场景，
  例如 *cityscape*、*nature*、*vehicles* 或 *puppies*。
* **动作**：主体在做什么（例如 *walking*、*running* 或
  *turning their head*）。
* **风格**：使用具体的电影风格关键词指定创意方向，
  例如 *sci-fi*、*horror film*、*film noir*，或 *cartoon*
  等动画风格。
* **摄像机位置与运动**：\[可选\] 使用 *aerial view*、*eye-level*、*top-down shot*、
  *dolly shot* 或 *worms eye* 等术语控制摄像机的位置和移动。
* **构图**：\[可选\] 镜头如何取景，例如 *wide shot*、
  *close-up*、*single-shot* 或 *two-shot*。
* **对焦与镜头效果**：\[可选\] 使用 *shallow focus*、
  *deep focus*、*soft focus*、*macro lens* 和 *wide-angle lens* 等术语来实现
  特定的视觉效果。
* **氛围**：\[可选\] 色彩和光线如何为场景服务，
  例如 *blue tones*、*night* 或 *warm tones*。

#### 编写提示的更多技巧

* **使用描述性语言**：使用形容词和副词，为 Veo 描绘清晰的
  画面。
* **增强面部细节**：将面部细节指定为
  照片的焦点，例如在提示中使用 *portrait* 一词。

*如需更全面的提示策略，请访问[提示设计入门](/docs/prompting-strategies)。*

### 为音频编写提示

你可以为 Veo 提供音效、环境噪音和对话的提示。
模型会捕捉这些提示的细微差别，生成同步的
音轨。

* **对话：** 对具体语音使用引号。（示例："This must be the
  key," he murmured.）
* **音效（SFX）：** 明确描述声音。（示例：tires
  screeching loudly, engine roaring.）
* **环境噪音：** 描述环境的声音景观。（示例：A faint,
  eerie hum resonates in the background.）

这些视频展示了以越来越丰富的细节为 Veo 3 的音频生成编写提示的效果。

| 提示 | 生成的输出 |
| :--- | :--- |
| **更多细节（对话与氛围）** 雾蒙蒙的太平洋西北森林的广角镜头。两名筋疲力尽的徒步者（一男一女）拨开蕨类植物前行，男人突然停下，盯着一棵树。特写：树皮上被刨出新鲜而深深的爪痕。男人：（手按在猎刀上）"That's no ordinary bear." 女人：（声音因恐惧而紧绷，扫视着树林）"Then what is it?" 一声粗哑的吼叫，树枝折断，脚步声踏在潮湿的土地上。一只孤鸟鸣叫。 |  |
| **较少细节（对话）** 剪纸动画。新图书管理员："Where do you keep the forbidden books?" 老馆长："We don't. They keep us." |  |

[试用 Veo](https://deepmind.google/models/veo/)

### 使用参考图像编写提示

你可以使用一张或多张图像作为输入，借助 Veo 的[图像转视频](/docs/veo#generate-from-images)
能力来指导生成的视频。Veo 会将输入图像用作初始帧。选择一张最接近你心目的
视频第一幕的图像，为日常物品制作动画、让绘画和画作栩栩如生，并为自然场景
添加运动与声音。

| 提示 | 生成的输出 |
| :--- | :--- |
| **输入图像（由 Nano Banana 生成）** 一张超写实的微距照片，微小的冲浪者在乡村风格的石头浴室水槽内的海浪中冲浪。一个复古黄铜水龙头正在流水，制造出源源不断的浪花。超现实、异想天开、明亮的自然光照。 |  |
| **输出视频（由 Veo 3.1 生成）** 一段超现实的电影级微距视频。微小的冲浪者在石头浴室水槽内持续翻滚的波浪上冲浪。一个流水的复古黄铜水龙头制造出无尽的浪花。镜头缓缓平移，掠过这个阳光明媚的奇幻场景，微型人物熟练地划过碧绿的水面。 |  |

Veo 3.1 允许你使用[参考图像](/docs/veo#reference-images)或
素材来指导生成视频的内容。最多可提供三张单一人物、角色
或产品的素材图像。Veo 会在输出视频中保留主体的外观。

| 提示 | 生成的输出 |
| :--- | :--- |
| **参考图像（由 Nano Banana 生成）** 一条深海鮟鱇鱼潜伏在幽深黑暗的水中，牙齿外露，诱饵发光。 |  |
| **参考图像（由 Nano Banana 生成）** 一件粉色儿童公主裙，配有魔杖和头冠，置于素色产品背景上。 |  |
| **输出视频（由 Veo 3.1 生成）** 创建一条穿着这套服装的搞笑卡通版鱼，一边游泳一边挥舞魔杖。 |  |

使用 Veo 3.1，你还可以通过指定视频的[第一帧和最后一帧](/docs/veo#using-first-and-last-video-frames)来生成
视频。

| 提示 | 生成的输出 |
| :--- | :--- |
| **第一张图像（由 Nano Banana 生成）** 一张高质量的照片级真实正视图，一只姜黄色小猫驾驶着红色敞篷赛车行驶在法国里维埃拉海岸。 |  |
| **最后一张图像（由 Nano Banana 生成）** 展示汽车从悬崖上冲出时会发生什么。 |  |
| **输出视频（由 Veo 3.1 生成）** 可选 |  |

此功能让你可以通过定义起始帧和结束帧来精确控制镜头的构图。
上传一张图像或使用之前视频生成中的某一帧，确保你的场景
完全按照你的设想开始和结束。

### 为扩展编写提示

要使用 Veo 3.1 对 Veo 生成的视频进行[扩展](/docs/veo#extending-veo-videos)
（不适用于 Veo 3.1 Lite），请将该视频作为输入，
并可选择附带文本提示。扩展会确定你视频最后 1 秒或 24 帧的内容，
并延续动作。

请注意，如果语音不在视频的最后 1 秒内，则无法有效地扩展语音。

| 提示 | 生成的输出 |
| :--- | :--- |
| **输入视频（由 Veo 3.1 生成）** 滑翔伞运动员从山顶起飞，开始向下滑翔，俯瞰下方鲜花覆盖的山谷。 |  |
| **输出视频（由 Veo 3.1 生成）** 扩展此视频，让滑翔伞运动员缓缓下降。 |  |

### 示例提示与输出

本节展示了几个提示，突出说明描述性细节如何提升每个视频的效果。

#### 冰柱

此视频演示如何在提示中使用[提示编写基础](/docs/veo#basics)中的要素。

| 提示 | 生成的输出 |
| :--- | :--- |
| 融化冰柱（主体）在冰冻岩壁上（背景）的特写镜头（构图），冷蓝色调（氛围），拉近（摄像机运动），保持水滴的特写细节（动作）。 |  |

#### 打电话的男人

这些视频演示如何通过不断增加具体细节来修改提示，让 Veo 将输出调整到你满意的程度。

| 提示 | 生成的输出 |
| :--- | :--- |
| **较少细节** 摄像机推近，展示一个穿绿色风衣的绝望男人的特写。他正在用一部带绿色霓虹灯的拨盘式壁挂电话打电话。看起来像电影场景。 |  |
| **更多细节** 一段特写电影镜头跟随一个穿破旧绿色风衣的绝望男人，他正在拨打电话，电话安装在一面粗粝的砖墙上，沐浴在绿色霓虹灯招牌的诡异光芒中。摄像机推近，展现他下巴的紧绷和脸上镌刻的绝望，他挣扎着要打出这个电话。浅景深聚焦在他紧皱的眉头和黑色拨盘电话上，背景虚化成都市霓虹色彩和模糊阴影的海洋，营造出紧迫与孤立的感觉。 |  |

#### 雪豹

| 提示 | 生成的输出 |
| :--- | :--- |
| **简单提示：** 一只长着雪豹般皮毛的可爱生物走在冬季森林中，3D 卡通风格渲染。 |  |
| **详细提示：** 用欢快的卡通风格创建一个简短的 3D 动画场景。一只长着雪豹般皮毛、有着大而富有表现力的眼睛和友好圆润体型的可爱生物，愉快地蹦跳着穿过奇幻的冬季森林。场景应包含圆润的积雪树木、轻柔飘落的雪花，以及透过树枝洒下的温暖阳光。生物轻快的动作和灿烂的笑容应传达出纯粹的喜悦。以明快、温馨的基调为目标，使用明亮欢快的色彩和俏皮的动画。 |  |

### 按写作要素分类的示例

这些示例向你展示如何按每个基本要素来完善提示。

#### 主体与背景

指定主要焦点（主体）以及背景或环境（背景）。

| 提示 | 生成的输出 |
| :--- | :--- |
| 一幅白色混凝土公寓楼的建筑渲染图，具有流畅的有机造型，与葱郁的绿植和未来主义元素无缝融合 |  |
| 一颗卫星漂浮在外太空，背景中有月亮和一些星星。 |  |

#### 动作

指定主体在做什么（例如，行走、奔跑或转头）。

| 提示 | 生成的输出 |
| :--- | :--- |
| 一名女子沿着海滩行走的广角镜头，日落时分望向地平线，神情满足而放松。 |  |

#### 风格

添加关键词，将生成引向特定的美学风格（例如，超现实、复古、未来主义、黑色电影）。

| 提示 | 生成的输出 |
| :--- | :--- |
| 黑色电影风格，一男一女走在街上，悬疑，电影感，黑白。 |  |

#### 摄像机运动与构图

指定摄像机如何移动（POV 镜头、航拍视角、跟踪无人机视角）以及
镜头如何取景（广角镜头、特写、低角度）。

| 提示 | 生成的输出 |
| :--- | :--- |
| 一辆老爷车在雨中行驶的 POV 镜头，夜晚的加拿大，电影感。 |  |
| 眼睛的极特写，瞳孔中映射出城市。 |  |

#### 氛围

色彩搭配和光线会影响情绪。尝试使用 "muted orange
warm tones"、"natural light"、"sunrise" 或 "cool blue tones" 等术语。

| 提示 | 生成的输出 |
| :--- | :--- |
| 公园里一个小女孩抱着一只可爱的金毛幼犬的特写，阳光。 |  |
| 一位悲伤的女子坐在雨中公交车上的电影级特写镜头，冷蓝色调，悲伤情绪。 |  |

### 宽高比

Veo 允许你指定视频的宽高比。

| 提示 | 生成的输出 |
| :--- | :--- |
| **宽屏（16:9）** 创建一段跟踪无人机视角的视频，一名男子驾驶红色敞篷车行驶在棕榈泉，1970 年代，温暖的阳光，长长的影子。 |  |
| **竖屏（9:16）** 创建一段视频，突出展示郁郁葱葱的热带雨林中雄伟的夏威夷瀑布的流畅运动。关注逼真的水流、细腻的植被和自然光线，以传达宁静之感。捕捉奔流的水、雾气弥漫的氛围和透过茂密树冠洒下的斑驳阳光。使用流畅的电影级镜头运动来展示瀑布及其周围环境。以平和、写实的基调为目标，将观众带入夏威夷雨林的宁静之美。 |  |

## 模型版本

查看[定价](/docs/pricing)页面和
[速率限制](https://aistudio.google.com/rate-limit)页面，了解更多 Veo
模型特定的使用详情。


:::tabs

@tab Tab

| 属性 | 描述 |
| --- | --- |
| 模型代码 | **Gemini API** `veo-3.1-generate-preview` |
| 支持的数据类型 | **输入** 文本、图像 **输出** 带音频的视频 |
| 限制 | **文本输入** 1,024 个 token **输出视频** 1 |
| 最新更新 | 2026 年 1 月 |

@tab Tab

| 属性 | 描述 |
| --- | --- |
| 模型代码 | **Gemini API** `veo-3.1-fast-generate-preview` |
| 支持的数据类型 | **输入** 文本、图像 **输出** 带音频的视频 |
| 限制 | **文本输入** 1,024 个 token **输出视频** 1 |
| 最新更新 | 2026 年 1 月 |

@tab Tab

| 属性 | 描述 |
| --- | --- |
| 模型代码 | **Gemini API** `veo-3.1-lite-generate-preview` |
| 支持的数据类型 | **输入** 文本、图像 **输出** 带音频的视频 |
| 限制 | **文本输入** 1,024 个 token **输出视频** 1 |
| 最新更新 | 2026 年 3 月 |

@tab Tab

| 属性 | 描述 |
| --- | --- |
| 模型代码 | **Gemini API** `veo-3.0-generate-001` |
| 支持的数据类型 | **输入** 文本、图像 **输出** 带音频的视频 |
| 限制 | **文本输入** 1,024 个 token **输出视频** 1 |
| 最新更新 | 2025 年 7 月 |

@tab Tab

| 属性 | 描述 |
| --- | --- |
| 模型代码 | **Gemini API** `veo-3.0-fast-generate-001` |
| 支持的数据类型 | **输入** 文本、图像 **输出** 带音频的视频 |
| 限制 | **文本输入** 1,024 个 token **输出视频** 1 |
| 最新更新 | 2025 年 7 月 |

:::


**Veo Fast 版本**让开发者能够创建带声音的视频，同时保持高
质量，并针对速度和商业用例进行优化。它们非常适合
以编程方式生成广告的后端服务、快速对创意概念进行 A/B 测试的工具，
或需要快速制作社交媒体内容的应用程序。

## 后续步骤

* 通过在 [Veo 快速入门 Colab](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_Veo.ipynb)
  和 [Veo 3.1 小程序](https://aistudio.google.com/apps/bundled/veo_studio)中试验，开始使用 Veo 3.1 API。

* 通过我们的[提示设计入门](/docs/prompting-strategies)学习如何编写更好的提示。
