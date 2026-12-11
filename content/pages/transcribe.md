---
title: 语音转写
description: 使用 gemini-transcribe-1 将音频中的语音转写为文本，支持长音频、多语言、自定义词汇、说话人分离、单词级时间戳与智能转写。
updated: 2026-12-11
---

Gemini API 使用 [Gemini Transcribe 1](/docs/models/gemini-transcribe-1)（`gemini-transcribe-1`）将音频文件中的语音转换为文本。它可转写长达 8 小时的录音，覆盖多达 93 种语言，并提供单词级时间戳、说话人分离（最多 8 位说话人）、自定义词汇（最多 1,000 个词条）以及带语音编辑功能的[智能转写](/docs/transcribe#transcription-modes)。

要转写音频文件，请上传音频并将其传给 `gemini-transcribe-1`：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
)

print(response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const audioFile = await ai.files.upload({
  file: "path/to/sample.mp3",
  config: { mimeType: "audio/mp3" },
});

const response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: audioFile.uri,
      mime_type: audioFile.mimeType,
    },
  ],
});

console.log(response.output_text);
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-transcribe-1"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.AudioContent{
                    URI:      genai.Ptr(audioFile.URI),
                    MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                }),
            }),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if text := res.Interaction.GetOutputText(); text != nil {
        fmt.Println(*text)
    }
}
```

@tab REST

```bash
# First upload the file via the Files API, then pass its URI:
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-transcribe-1",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/mp3"
      }
    ]
  }'
```

:::


:::note
如需实时流式转写，请参阅使用 `gemini-transcribe-live-1` 的 [Live 转写](/docs/live-api/live-transcribe)。
:::


## 概览  

Gemini Transcribe 1 可处理带有各种口音、背景噪声和多语言语音的预录音频：

*   **长音频：** 在单个请求中转写长达 8 小时的录音。
*   **自动语音识别（ASR）：** 自动检测多达 [93 种语言](/docs/transcribe#supported-languages)并处理语码转换。
*   **自定义词汇：** 使识别结果偏向多达 1,000 个领域术语、缩写和专有名词。
*   **说话人分离：** 在不超过 15 分钟的录音中区分并标记最多 8 位说话人。
*   **单词级时间戳：** 为不超过 8 小时的录音返回每个单词的起始和结束偏移。
*   **智能转写：** 移除填充词并应用结构化格式。
*   **语音编辑：** 在智能模式下默认启用，可使用口头指令对听写语音或 `source_text` 进行编辑、改写或格式化。
*   **格式化与规范化：** 应用大小写、标点和反向文本规范化（例如将 "twenty six million dollars" 转换为 "$26M"）。
*   **静音过滤：** 忽略背景静音，忠实转写语音。

如需进行通用音频推理或基于音频内容的问答，请使用[音频理解](/docs/audio)。如需进行文本转语音的音频合成，请使用[文本转语音](/docs/speech-generation)。

## 语言检测与提示  

默认情况下，模型会自动检测所说的语言。当说话人进行语码转换时，它会在语言之间动态切换。

要使用自动检测，请省略 `language_codes` 或提供空列表：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "language_codes": [],
        }
    },
)

print(response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const audioFile = await ai.files.upload({
  file: "path/to/sample.mp3",
  config: { mimeType: "audio/mp3" },
});

const response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: audioFile.uri,
      mime_type: audioFile.mimeType,
    },
  ],
  generation_config: {
    transcription_config: {
      language_codes: [],
    },
  },
});

console.log(response.output_text);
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-transcribe-1"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.AudioContent{
                    URI:      genai.Ptr(audioFile.URI),
                    MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                }),
            }),
            GenerationConfig: &interactions.GenerationConfig{
                TranscriptionConfig: &interactions.TranscriptionConfig{
                    LanguageCodes: []string{},
                },
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if text := res.Interaction.GetOutputText(); text != nil {
        fmt.Println(*text)
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-transcribe-1",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/mp3"
      }
    ],
    "generation_config": {
      "transcription_config": {
        "language_codes": []
      }
    }
  }'
```

:::


**如果你事先知道语言**，请在 `language_codes` 中指定 BCP-47 语言代码以提高转写准确率（参见[支持的语言](/docs/transcribe#supported-languages)）：


:::tabs

@tab Python

```python
generation_config = {
    "transcription_config": {
        "language_codes": ["es-ES"],
    }
}
```

@tab JavaScript

```javascript
const generationConfig = {
  transcription_config: {
    language_codes: ["es-ES"],
  },
};
```

@tab Go

```go
package main

import (
    "google.golang.org/genai/interactions/models/interactions"
)

func main() {
    generationConfig := &interactions.GenerationConfig{
        TranscriptionConfig: &interactions.TranscriptionConfig{
            LanguageCodes: []string{"es-ES"},
        },
    }
    _ = generationConfig
}
```

@tab REST

```json
{
  "generation_config": {
    "transcription_config": {
      "language_codes": ["es-ES"]
    }
  }
}
```

:::


## 自定义词汇  

在 `custom_vocabulary` 中传入最多 1,000 个不常见术语、缩写、品牌名称或专有名词，以提高识别准确率：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "custom_vocabulary": ["Gemini", "Kubernetes", "BigQuery"],
        }
    },
)

print(response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const audioFile = await ai.files.upload({
  file: "path/to/sample.mp3",
  config: { mimeType: "audio/mp3" },
});

const response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: audioFile.uri,
      mime_type: audioFile.mimeType,
    },
  ],
  generation_config: {
    transcription_config: {
      custom_vocabulary: ["Gemini", "Kubernetes", "BigQuery"],
    },
  },
});

console.log(response.output_text);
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-transcribe-1"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.AudioContent{
                    URI:      genai.Ptr(audioFile.URI),
                    MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                }),
            }),
            GenerationConfig: &interactions.GenerationConfig{
                TranscriptionConfig: &interactions.TranscriptionConfig{
                    CustomVocabulary: []string{"Gemini", "Kubernetes", "BigQuery"},
                },
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if text := res.Interaction.GetOutputText(); text != nil {
        fmt.Println(*text)
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-transcribe-1",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/mp3"
      }
    ],
    "generation_config": {
      "transcription_config": {
        "custom_vocabulary": ["Gemini", "Kubernetes", "BigQuery"]
      }
    }
  }'
```

:::


## 说话人分离  

说话人分离可识别不同的声音，并为每个片段标注说话人标签，例如 `spk:0` 或 `spk:1`。Gemini Transcribe 1 在不超过 15 分钟的录音中最多支持 8 位说话人。


:::note
说话人分离支持不超过 15 分钟的录音。对于更长的音频，请禁用说话人分离，或将录音拆分为不超过 15 分钟的片段。
:::


**启用说话人分离**：在 `mode` 中将 `diarization_mode` 设置为 `"speaker"`：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "mode": {
                "type": "verbatim",
                "diarization_mode": "speaker",
            }
        }
    },
)

print(response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const audioFile = await ai.files.upload({
  file: "path/to/sample.mp3",
  config: { mimeType: "audio/mp3" },
});

const response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: audioFile.uri,
      mime_type: audioFile.mimeType,
    },
  ],
  generation_config: {
    transcription_config: {
      mode: {
        type: "verbatim",
        diarization_mode: "speaker",
      },
    },
  },
});

console.log(response.output_text);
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-transcribe-1"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.AudioContent{
                    URI:      genai.Ptr(audioFile.URI),
                    MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                }),
            }),
            GenerationConfig: &interactions.GenerationConfig{
                TranscriptionConfig: &interactions.TranscriptionConfig{
                    Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.NewTranscriptionMode(interactions.VerbatimTranscriptionMode{
                        DiarizationMode: genai.Ptr("speaker"),
                    }))),
                },
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if text := res.Interaction.GetOutputText(); text != nil {
        fmt.Println(*text)
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-transcribe-1",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/mp3"
      }
    ],
    "generation_config": {
      "transcription_config": {
        "mode": {
          "type": "verbatim",
          "diarization_mode": "speaker"
        }
      }
    }
  }'
```

:::


## 单词级时间戳  

单词级时间戳为不超过 8 小时的录音中的每个已识别单词提供起始和结束偏移，可用于同步字幕、可搜索的转写文本以及音频播放定位。

通过在 `mode` 中将 `timestamp_granularities` 设置为 `["word"]` 来启用时间戳：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "mode": {
                "type": "verbatim",
                "timestamp_granularities": ["word"],
            }
        }
    },
)

print(response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const audioFile = await ai.files.upload({
  file: "path/to/sample.mp3",
  config: { mimeType: "audio/mp3" },
});

const response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: audioFile.uri,
      mime_type: audioFile.mimeType,
    },
  ],
  generation_config: {
    transcription_config: {
      mode: {
        type: "verbatim",
        timestamp_granularities: ["word"],
      },
    },
  },
});

console.log(response.output_text);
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-transcribe-1"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.AudioContent{
                    URI:      genai.Ptr(audioFile.URI),
                    MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                }),
            }),
            GenerationConfig: &interactions.GenerationConfig{
                TranscriptionConfig: &interactions.TranscriptionConfig{
                    Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.NewTranscriptionMode(interactions.VerbatimTranscriptionMode{
                        TimestampGranularities: []string{"word"},
                    }))),
                },
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if text := res.Interaction.GetOutputText(); text != nil {
        fmt.Println(*text)
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-transcribe-1",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/mp3"
      }
    ],
    "generation_config": {
      "transcription_config": {
        "mode": {
          "type": "verbatim",
          "timestamp_granularities": ["word"]
        }
      }
    }
  }'
```

:::

**对于不超过 15 分钟的录音**，你可以在单个请求中组合使用 `diarization_mode` 和 `timestamp_granularities`，同时获得说话人标签和单词时间戳：


:::tabs

@tab Python

```python
generation_config = {
    "transcription_config": {
        "mode": {
            "type": "verbatim",
            "diarization_mode": "speaker",
            "timestamp_granularities": ["word"],
        },
    }
}
```

@tab JavaScript

```javascript
const generationConfig = {
  transcription_config: {
    mode: {
      type: "verbatim",
      diarization_mode: "speaker",
      timestamp_granularities: ["word"],
    },
  },
};
```

@tab Go

```go
package main

import (
    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
)

func main() {
    generationConfig := &interactions.GenerationConfig{
        TranscriptionConfig: &interactions.TranscriptionConfig{
            Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.NewTranscriptionMode(interactions.VerbatimTranscriptionMode{
                DiarizationMode:        genai.Ptr("speaker"),
                TimestampGranularities: []string{"word"},
            }))),
        },
    }
    _ = generationConfig
}
```

@tab REST

```json
{
  "generation_config": {
    "transcription_config": {
      "mode": {
        "type": "verbatim",
        "diarization_mode": "speaker",
        "timestamp_granularities": ["word"]
      }
    }
  }
}
```

:::


## 转写模式  

Gemini Transcribe 1 通过 `mode` 参数支持两种转写模式：

*   **`verbatim`（默认）**：返回语音内容的字面转写。使用时间戳或说话人分离时必需。
*   **`smart`（智能转写）**：通过应用后处理来优化转写文本，使其更易阅读：
    *   **去除不流畅内容**：移除对话中的填充词、口吃和起头错误。
    *   **内联自我更正**：直接处理口头更正（例如，*"我们周二见面吧，不对，周三两点"* 会变为 *"我们周三下午 2:00 见面吧"*）。
    *   **自动结构化格式**：将口头想法组织为段落、编号列表、项目符号、格式化日期、货币和数字。
    *   **语法清理**：应用自然的标点、句子大小写和行文流畅度。
    *   **语音编辑（默认启用）**：将口头的编辑、改写和格式化命令应用到听写语音或现有参考文本（`source_text`）。


| 语音内容 | `verbatim` 输出 | `smart`（智能转写）输出 |
| --- | --- | --- |
| "嗯，那个，关于会议，我觉得我们应该，呃，邀请 Alice 和，等等不对，是 Bob 和 Carol。" | "嗯 那个 关于会议 我觉得我们应该 呃 邀请 Alice 和 等等不对 是 Bob 和 Carol。" | "关于会议，我认为我们应该邀请 Bob 和 Carol。" |
| "第一项 审核预算 第二项 敲定时间线 第三项 发送纪要" | "第一项 审核预算 第二项 敲定时间线 第三项 发送纪要" | 1. 审核预算 2. 敲定时间线 3. 发送纪要 |


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "mode": "smart",
        }
    },
)
print(response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const audioFile = await ai.files.upload({
  file: "path/to/sample.mp3",
  config: { mimeType: "audio/mp3" },
});

const response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: audioFile.uri,
      mime_type: audioFile.mimeType,
    },
  ],
  generation_config: {
    transcription_config: {
      mode: "smart",
    },
  },
});
console.log(response.output_text);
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-transcribe-1"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.AudioContent{
                    URI:      genai.Ptr(audioFile.URI),
                    MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                }),
            }),
            GenerationConfig: &interactions.GenerationConfig{
                TranscriptionConfig: &interactions.TranscriptionConfig{
                    Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.TranscriptionConfigModeEnumSmart)),
                },
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if text := res.Interaction.GetOutputText(); text != nil {
        fmt.Println(*text)
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-transcribe-1",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/mp3"
      }
    ],
    "generation_config": {
      "transcription_config": {
        "mode": "smart"
      }
    }
  }'
```

:::


:::note
智能转写（`"smart"`）与 `timestamp_granularities` 和 `diarization_mode` 不兼容。如果你需要单词时间戳或说话人分离，请使用 verbatim 模式（默认）。
:::


### 语音编辑  

只要智能转写模式（`mode: "smart"`）处于启用状态，语音编辑就会默认启用。说话人可以在同一段录音中听写文本并给出口头编辑指令，也可以在可选的 `source_text` 字段中传入现有文本，以使用语音命令对该文本进行编辑、改写或格式化。模型不仅会逐字转写口述内容，还会应用口头指令，并在 `response.output_text`（原始 REST 响应中为 `steps[0].content[0].text`）中返回完整的更新后文本。

#### 启用语音编辑  

设置 `"mode": "smart"` 会为新听写内容默认启用语音编辑。要编辑或改写已有文本，请将 `transcription_config` 中的 `mode` 设置为带有 `"type": "smart"` 的对象，并在 `"source_text"` 中提供要修改的文本（最多 64 KiB）：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/edit_command.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "mode": {
                "type": "smart",
                "source_text": "The meeting is at 2:00 PM tomorrow in building 42.",
            }
        }
    },
)

print(response.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const audioFile = await ai.files.upload({
  file: "path/to/edit_command.mp3",
  config: { mimeType: "audio/mp3" },
});

const response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: audioFile.uri,
      mime_type: audioFile.mimeType,
    },
  ],
  generation_config: {
    transcription_config: {
      mode: {
        type: "smart",
        source_text: "The meeting is at 2:00 PM tomorrow in building 42.",
      },
    },
  },
});

console.log(response.output_text);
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    audioFile, err := client.Files.UploadFromPath(ctx, "path/to/edit_command.mp3", nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-transcribe-1"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.AudioContent{
                    URI:      genai.Ptr(audioFile.URI),
                    MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                }),
            }),
            GenerationConfig: &interactions.GenerationConfig{
                TranscriptionConfig: &interactions.TranscriptionConfig{
                    Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.NewTranscriptionMode(interactions.SmartTranscriptionMode{
                        SourceText: genai.Ptr("The meeting is at 2:00 PM tomorrow in building 42."),
                    }))),
                },
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if text := res.Interaction.GetOutputText(); text != nil {
        fmt.Println(*text)
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-transcribe-1",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/mp3"
      }
    ],
    "generation_config": {
      "transcription_config": {
        "mode": {
          "type": "smart",
          "source_text": "The meeting is at 2:00 PM tomorrow in building 42."
        }
      }
    }
  }'
```

:::


#### 语音编辑提示词示例  

语音编辑支持定向替换词语、调整语气、结构化格式、追加新的口述文本以及删除内容：


| 编辑类型 | `source_text` | 口述音频提示词 | 输出（`output_text`） |
| --- | --- | --- | --- |
| **定向替换** | "会议明天下午 2:00 在 42 号楼举行。" | "把时间改为下午 3:30，并说明可以使用视频会议。" | "会议明天下午 3:30 在 42 号楼举行，并提供视频会议。" |
| **语气和风格转换** | "市中心的新公园终于开放了，我听说它有一些非常酷的设施。" | "让它听起来更正式一些。" | "市中心的新公园已正式开放，据报道配备了多项令人印象深刻的设施。" |
| **结构化格式** | "我们需要审核第三季度预算，敲定发布时间线，并发送纪要邮件。" | "把行动项格式化为编号列表。" | 我们需要：1. 审核第三季度预算 2. 敲定发布时间线 3. 发送纪要邮件 |
| **追加口述内容** | "Hi Alex，感谢你发来设计文档。" | "添加一句话，询问我们明天上午能否审阅延迟数据。" | "Hi Alex，感谢你发来设计文档。我们明天上午能审阅一下延迟数据吗？" |
| **删除** | "我们把同步会议安排到周一下午吧。另外还需要邀请安全团队。" | "删除第二句话。" | "我们把同步会议安排到周一下午吧。" |


#### 多轮语音编辑  

由于每个一元 `interactions.create` 请求都是独立的，`source_text` 不会在独立的一元 API 调用之间自动保留。要在多个轮次中依次应用语音编辑，请将每一轮返回的 `output_text` 作为下一个请求中的 `source_text` 传入：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

current_text = "The new park downtown is finally open, and I've heard it has some really cool features."

# Turn 1: Spoken instruction "Make it more professional."
turn1_audio = client.files.upload(file="path/to/turn1_edit.mp3")
turn1_response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": turn1_audio.uri,
            "mime_type": turn1_audio.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "mode": {
                "type": "smart",
                "source_text": current_text,
            }
        }
    },
)
current_text = turn1_response.output_text
print("After Turn 1:", current_text)

# Turn 2: Pass Turn 1's output_text as source_text for the next spoken edit
# Spoken instruction "Add a sentence inviting the team to visit on Friday."
turn2_audio = client.files.upload(file="path/to/turn2_edit.mp3")
turn2_response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": turn2_audio.uri,
            "mime_type": turn2_audio.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "mode": {
                "type": "smart",
                "source_text": current_text,
            }
        }
    },
)
current_text = turn2_response.output_text
print("After Turn 2:", current_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

let currentText =
  "The new park downtown is finally open, and I've heard it has some really cool features.";

// Turn 1: Spoken instruction "Make it more professional."
const turn1AudioFile = await ai.files.upload({
  file: "path/to/turn1_edit.mp3",
  config: { mimeType: "audio/mp3" },
});
const turn1Response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: turn1AudioFile.uri,
      mime_type: turn1AudioFile.mimeType,
    },
  ],
  generation_config: {
    transcription_config: {
      mode: {
        type: "smart",
        source_text: currentText,
      },
    },
  },
});
currentText = turn1Response.output_text;
console.log("After Turn 1:", currentText);

// Turn 2: Pass Turn 1's output_text as source_text for the next spoken edit
const turn2AudioFile = await ai.files.upload({
  file: "path/to/turn2_edit.mp3",
  config: { mimeType: "audio/mp3" },
});
const turn2Response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: turn2AudioFile.uri,
      mime_type: turn2AudioFile.mimeType,
    },
  ],
  generation_config: {
    transcription_config: {
      mode: {
        type: "smart",
        source_text: currentText,
      },
    },
  },
});
currentText = turn2Response.output_text;
console.log("After Turn 2:", currentText);
```

:::


:::note
在使用 [Live API](/docs/live-api/live-transcribe#voice-editing) 的双向流式会话中，智能模式（`mode: "SMART"`）下默认启用多轮语音编辑。你可以从空文本框开始听写，也可以在会话设置时一次性提供初始 `source_text`，服务器会在每一轮之后自动将生效的源文本更新为最新的定稿转写。
:::


## 解析转写输出  

完整的转写文本在 `response.output_text` 中返回。

在 `verbatim` 模式下，API 还会返回附加在交互内容上的 `word_info` 注解。当 `timestamp_granularities` 设置为 `["word"]` 时，每个 `word_info` 条目对应单个单词，带有 `start_offset` 和 `end_offset`。省略 `timestamp_granularities` 时（纯 verbatim 或仅说话人分离），每个 `word_info` 条目覆盖整个片段（`text` 保存片段文本，包含 `speaker` 和/或 `language_code`，不含时间戳偏移）。


:::note
`word_info` 上的 `start_index` 和 `end_index` 是相对于 `content.text` 的 **UTF-8 字节偏移**，而不是字符或 UTF-16 代码单元索引。处理非 ASCII 文本时，请先将 `content.text` 编码为 UTF-8 字节，再按这些偏移进行切片。
:::


**以下示例演示**如何提取并遍历单词时间戳和说话人轮次：


:::tabs

@tab Python

```python
def extract_word_annotations(response):
    words = []
    for step in getattr(response, "steps", []) or []:
        for content in getattr(step, "content", []) or []:
            for annotation in getattr(content, "annotations", []) or []:
                if getattr(annotation, "type", None) == "word_info":
                    words.append(annotation)
    return words

words = extract_word_annotations(response)

for w in words:
    speaker = f"[{w.speaker}] " if getattr(w, "speaker", None) else ""
    start = getattr(w, "start_offset", "")
    end = getattr(w, "end_offset", "")
    timing = f"({start} -> {end}) " if start and end else ""
    print(f"{speaker}{timing}{w.text}")
```

@tab JavaScript

```javascript
function extractWordAnnotations(response) {
  const words = [];
  for (const step of response.steps ?? []) {
    for (const content of step.content ?? []) {
      for (const annotation of content.annotations ?? []) {
        if (annotation.type === "word_info") {
          words.push(annotation);
        }
      }
    }
  }
  return words;
}

const words = extractWordAnnotations(response);

for (const w of words) {
  const speaker = w.speaker ? `[${w.speaker}] ` : "";
  const timing = (w.start_offset && w.end_offset) ? `(${w.start_offset} -> ${w.end_offset}) ` : "";
  console.log(`${speaker}${timing}${w.text}`);
}
```

@tab Go

```go
package main

import (
    "fmt"

    "google.golang.org/genai/interactions/models/interactions"
)

func extractWordAnnotations(interaction *interactions.Interaction) []*interactions.WordInfo {
    var words []*interactions.WordInfo
    if interaction == nil {
        return words
    }
    for _, step := range interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, content := range step.ModelOutputStep.Content {
                if content.TextContent != nil {
                    for _, annotation := range content.TextContent.Annotations {
                        if annotation.WordInfo != nil {
                            words = append(words, annotation.WordInfo)
                        }
                    }
                }
            }
        }
    }
    return words
}

func main() {
    var interaction *interactions.Interaction
    words := extractWordAnnotations(interaction)

    for _, w := range words {
        speaker := ""
        if w.Speaker != nil && *w.Speaker != "" {
            speaker = fmt.Sprintf("[%s] ", *w.Speaker)
        }
        timing := ""
        if w.StartOffset != nil && w.EndOffset != nil {
            timing = fmt.Sprintf("(%s -> %s) ", *w.StartOffset, *w.EndOffset)
        }
        fmt.Printf("%s%s%s\n", speaker, timing, w.GetText())
    }
}
```

@tab REST

```json
{
  "id": "interactions/abc123xyz",
  "status": "completed",
  "steps": [
    {
      "id": "step_001",
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Hello world",
          "annotations": [
            {
              "type": "word_info",
              "text": "Hello",
              "speaker": "spk:0",
              "language_code": "en",
              "start_offset": "0.100s",
              "end_offset": "0.400s"
            },
            {
              "type": "word_info",
              "text": "world",
              "speaker": "spk:0",
              "language_code": "en",
              "start_offset": "0.500s",
              "end_offset": "0.800s"
            }
          ]
        }
      ]
    }
  ]
}
```

:::


## 支持的语言  

Gemini Transcribe 1 支持自动语言检测和语码转换，覆盖多达 93 种语言，包括以下 BCP-47 语言区域：

| 语言 | BCP-47 代码 | 语言 | BCP-47 代码 |
| :--- | :--- | :--- | :--- |
| 南非荷兰语 | `af-ZA` | 日语 | `ja-JP` |
| 阿姆哈拉语 | `am-ET` | 爪哇语 | `jv-ID` |
| 阿拉伯语（埃及） | `ar-EG` | 佛得角克里奥尔语 | `kea-CV` |
| 亚美尼亚语 | `hy-AM` | 卡纳达语 | `kn-IN` |
| 阿萨姆语 | `as-IN` | 哈萨克语 | `kk-KZ` |
| 阿塞拜疆语 | `az-AZ` | 韩语 | `ko-KR` |
| 白俄罗斯语 | `be-BY` | 吉尔吉斯语 | `ky-KG` |
| 孟加拉语（孟加拉国） | `bn-BD` | 拉脱维亚语 | `lv-LV` |
| 孟加拉语（印度） | `bn-IN` | 林加拉语 | `ln-CD` |
| 波斯尼亚语 | `bs-BA` | 立陶宛语 | `lt-LT` |
| 保加利亚语 | `bg-BG` | 马其顿语 | `mk-MK` |
| 保加利亚语（阿罗马尼亚语） | `rup-BG` | 马来语 | `ms-MY` |
| 缅甸语 | `my-MM` | 马拉雅拉姆语 | `ml-IN` |
| 粤语（繁体） | `yue-Hant-HK` | 马耳他语 | `mt-MT` |
| 加泰罗尼亚语 | `ca-ES` | 普通话（简体中文） | `cmn-Hans-CN` |
| 宿务语 | `ceb` | 马拉地语 | `mr-IN` |
| 中高棉语 | `km-KH` | 蒙古语 | `mn-MN` |
| 克罗地亚语 | `hr-HR` | 尼泊尔语 | `ne-NP` |
| 捷克语 | `cs-CZ` | 挪威语 | `nb-NO` |
| 丹麦语 | `da-DK` | 奥里亚语 | `or-IN` |
| 荷兰语 | `nl-NL` | 波兰语 | `pl-PL` |
| 英语（英国） | `en-GB` | 葡萄牙语（巴西） | `pt-BR` |
| 英语（印度） | `en-IN` | 葡萄牙语（葡萄牙） | `pt-PT` |
| 英语（美国） | `en-US` | 旁遮普语 | `pa-IN` |
| 爱沙尼亚语 | `et-EE` | 旁遮普语（古木基文） | `pa-Guru-IN` |
| 波斯语 | `fa-IR` | 罗马尼亚语 | `ro-RO` |
| 菲律宾语 | `fil-PH` | 俄语 | `ru-RU` |
| 芬兰语 | `fi-FI` | 塞尔维亚语 | `sr-RS` |
| 法语 | `fr-FR` | 信德语（阿拉伯文） | `sd-Arab-IN` |
| 加利西亚语 | `gl-ES` | 斯洛伐克语 | `sk-SK` |
| 格鲁吉亚语 | `ka-GE` | 斯洛文尼亚语 | `sl-SI` |
| 德语 | `de-DE` | 西班牙语（拉丁美洲） | `es-419` |
| 希腊语 | `el-GR` | 西班牙语（美国） | `es-US` |
| 古吉拉特语 | `gu-IN` | 斯瓦希里语（肯尼亚） | `sw-KE` |
| 豪萨语 | `ha-NG` | 瑞典语 | `sv-SE` |
| 希伯来语 | `he-IL` | 塔吉克语 | `tg-TJ` |
| 印地语 | `hi-IN` | 泰卢固语 | `te-IN` |
| 匈牙利语 | `hu-HU` | 泰语 | `th-TH` |
| 冰岛语 | `is-IS` | 土耳其语 | `tr-TR` |
| 印度尼西亚语 | `id-ID` | 乌克兰语 | `uk-UA` |
| 意大利语 | `it-IT` | 乌兹别克语 | `uz-UZ` |
| 越南语 | `vi-VN` |  |  |

## 支持的音频格式  

Gemini Transcribe 1 支持以下音频格式的 MIME 类型：

* WAV - `audio/wav`
* MP3 - `audio/mp3`
* AIFF - `audio/aiff`
* AAC - `audio/aac`
* OGG - `audio/ogg`
* FLAC - `audio/flac`
* MPEG - `audio/mpeg`
* M4A - `audio/m4a`
* L16（小端 PCM） - `audio/l16;rate=<Hz>`（必须显式提供 `;rate=<Hz>` 参数，例如 `audio/l16;rate=16000`；需要 `s16le` 采样）
* Opus - `audio/opus`
* WebM - `audio/webm`

容器封装的 G.711（WAV 或 AU 中的 A-law / μ-law）可通过其容器 MIME 类型（如 `audio/wav`）受支持；不支持原始无头部的 `audio/alaw` 和 `audio/mulaw`。有关受支持的 MIME 类型和参数架构的完整列表，请参阅 [Interactions API 参考](/api-reference/interactions-api#Resource:Content)。

## 参数参考  

通过在 `generation_config` 中的 `transcription_config` 对象内设置字段来配置转写：

| 字段 | 类型 | 描述 |
| :--- | :--- | :--- |
| `language_codes` | 字符串数组 | BCP-47 语言代码（例如 `["en-US"]`）。如果省略或为空（`[]`），模型会自动检测语言并处理语码转换。 |
| `custom_vocabulary` | 字符串数组 | 最多 1,000 个用于偏向语音识别的自定义术语、缩写或专有名称。 |
| `mode` | 对象或字符串 | 转写模式配置。接受 `"smart"`（默认启用智能转写和语音编辑）、智能模式对象（`{"type": "smart", ...}`）或 verbatim 模式对象（`{"type": "verbatim", ...}`）。默认为 verbatim 转写。 |
| `mode.type` | 字符串 | 当 `mode` 为对象时的模式标识符。设置为 `"smart"` 或 `"verbatim"`。 |
| `mode.source_text` | 字符串 | *（仅智能模式）* 可选的已有参考文本（最多 64 KiB），可使用口头语音指令对其进行编辑、改写或格式化。 |
| `mode.timestamp_granularities` | 字符串数组 | *（仅 verbatim 模式）* 要返回的时间戳粒度。传入 `["word"]` 可为不超过 8 小时的音频启用单词起始和结束偏移。 |
| `mode.diarization_mode` | 字符串 | *（仅 verbatim 模式）* 说话人分离模式。传入 `"speaker"` 可在不超过 15 分钟的音频中识别并标记最多 8 位不同的说话人。 |

## 最佳实践  

*   **提供清晰的音频：** 使用语音分离清晰的录音，避免严重削波。
*   **已知语言时提供语言提示：** 如果你事先知道音频语言，请指定 `language_codes` 以获得最高准确率。
*   **有针对性地使用自定义词汇：** 在 `custom_vocabulary` 中包含独特的领域术语、产品名称或专有名词，而不是常见词。
*   **选择合适的文件输入方式：** 使用 `client.files.upload` 上传本地录音，或通过传入[外部 HTTP 或签名 URL](/docs/file-input-methods#external-urls)（最大 15 MB）、[已注册的 Google Cloud Storage URI](/docs/file-input-methods#registration)（最大 2 GB）或[内联 base64 音频](/docs/file-input-methods#inline-data)跳过上传步骤。详情请参见[文件输入方式](/docs/file-input-methods)。
*   **多小时的录音使用后台模式：** 对于长时间录音（例如 1–8 小时），请在 `client.interactions.create(...)` 中设置 `background=True`，并轮询 `client.interactions.get(interaction.id)`，直到 `status == "completed"` 为止，以避免同步 HTTP 请求超时。

## 限制  

*   **音频时长：** 转写和单词级时间戳在每个请求中支持不超过 8 小时的录音。
*   **说话人分离：** 在不超过 15 分钟的录音中最多支持 8 位说话人。对于更长的录音，请禁用说话人分离，或将音频拆分为不超过 15 分钟的片段。
*   **自定义词汇：** `custom_vocabulary` 中最多支持 1,000 个词条。
*   **模式兼容性：** 智能转写（`"smart"`）不能与 `timestamp_granularities` 或 `diarization_mode` 组合使用。
*   **语音编辑（`source_text`）：** 在 `"smart"` 模式下默认启用语音编辑。传入已有的 `source_text` 需要将 `mode` 设置为智能模式对象（`{"type": "smart", "source_text": "..."}`），`source_text` 的最大大小为 64 KiB（65,536 字节）。

## 后续步骤  

*   查阅 [Gemini Transcribe 1 模型页面](/docs/models/gemini-transcribe-1)，了解 token 限制以及从 `gemini-3.5-transcribe` 迁移的指导。
*   使用 `gemini-transcribe-live-1`，按照 [Live 转写指南](/docs/live-api/live-transcribe)流式处理实时音频。
*   探索[音频理解](/docs/audio)，以分析、总结或查询音频内容。
*   了解如何使用[文本转语音](/docs/speech-generation)从文本合成音频。
*   查看[定价页面](/docs/pricing#gemini-transcribe-1)了解模型定价。
*   对比[文件输入方式](/docs/file-input-methods)和 [Files API](/docs/files) 指南，了解如何传入和管理音频文件。
