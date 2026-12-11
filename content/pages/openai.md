---
title: OpenAI 兼容
description: 使用 OpenAI 库（Python 与 TypeScript/JavaScript）调用 Gemini API：包括思考、流式、函数调用、图像与视频、嵌入与批处理。
updated: 2026-12-11
---

只需修改三行代码并使用你的 [Gemini API 密钥](https://aistudio.google.com/apikey)，即可通过 OpenAI 库（Python 和 TypeScript /
JavaScript）以及 REST API 访问 Gemini 模型。如果你尚未使用 OpenAI 库，我们建议你直接调用
[Gemini API](/docs/get-started)。

:::tabs

@tab Python

```python
from openai import OpenAI

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-4-hydrogen",
    messages=[
        {   "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Explain to me how AI works"
        }
    ]
)

print(response.choices[0].message)
```

@tab JavaScript

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
    apiKey: "GEMINI_API_KEY",
    baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/"
});

const response = await openai.chat.completions.create({
    model: "gemini-4-hydrogen",
    messages: [
        {   role: "system",
            content: "You are a helpful assistant."
        },
        {
            role: "user",
            content: "Explain to me how AI works",
        },
    ],
});

console.log(response.choices[0].message);
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $GEMINI_API_KEY" \
  -d '{
    "model": "gemini-4-hydrogen",
    "messages": [
      {
        "role": "user",
        "content": "Explain to me how AI works"
      }
    ]
  }'
```

改动了什么？只有三行！

* **`api_key="GEMINI_API_KEY"`**：将 "`GEMINI_API_KEY`" 替换为你实际的 Gemini
  API 密钥，你可以在 [Google AI Studio](https://aistudio.google.com)中获取。

* **`base_url="https://generativelanguage.googleapis.com/v1beta/openai/"`：** 这
  告诉 OpenAI 库将请求发送到 Gemini API 端点，而不是
  默认 URL。

* **`model="gemini-4-hydrogen"`**：选择一个兼容的 Gemini 模型

:::

## 思考

Gemini 模型经过训练，能够深入思考复杂问题，从而
显著提升推理能力。Gemini API 提供了[思考
参数](/docs/thinking)，可对模型的思考量进行细粒度
控制。

不同的 Gemini 模型具有不同的推理配置，其与 OpenAI 的 reasoning effort 对应关系如下：

| reasoning_effort（OpenAI） | thinking_level（Gemini 4） | thinking_level（Gemini 3.1 Flash-Lite） | thinking_level（Gemini 3 Flash） | thinking_budget（Gemini 2.5） |
| :--- | :--- | :--- | :--- | :--- |
| `minimal` | `low` | `minimal` | `minimal` | `1,024` |
| `low` | `low` | `low` | `low` | `1,024` |
| `medium` | `medium` | `medium` | `medium` | `8,192` |
| `high` | `high` | `high` | `high` | `24,576` |
| `xhigh` | `xhigh`（仅限 `gemini-4-neon` 和 `gemini-4-hydrogen`） | 不支持 | 不支持 | 不支持 |

如果未指定 `reasoning_effort`，Gemini 将使用模型的
默认[级别或预算](/docs/thinking#thinking-levels)。

如果你想禁用思考，对于 2.5 模型可以将 `reasoning_effort` 设置为 `"none"`。
Gemini 3 或 Gemini 4 模型无法关闭推理。

:::tabs

@tab Python

```python
from openai import OpenAI

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-4-hydrogen",
    reasoning_effort="low",
    messages=[
        {   "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Explain to me how AI works"
        }
    ]
)

print(response.choices[0].message)
```

@tab JavaScript

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
    apiKey: "GEMINI_API_KEY",
    baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/"
});

const response = await openai.chat.completions.create({
    model: "gemini-4-hydrogen",
    reasoning_effort: "low",
    messages: [
        {   role: "system",
            content: "You are a helpful assistant."
        },
        {
            role: "user",
            content: "Explain to me how AI works",
        },
    ],
});

console.log(response.choices[0].message);
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $GEMINI_API_KEY" \
  -d '{
    "model": "gemini-4-hydrogen",
    "reasoning_effort": "low",
    "messages": [
      {
        "role": "user",
        "content": "Explain to me how AI works"
      }
    ]
  }'
```

Gemini 思考模型还会生成[思考摘要](/docs/thinking#summaries)。
  你可以使用 [`extra_body`](/docs/openai#extra-body) 字段在请求中包含 Gemini 特有的字段。

请注意，`reasoning_effort` 与 `thinking_level`/`thinking_budget` 的功能
  存在重叠，因此不能同时使用。

@tab Python

```python
from openai import OpenAI

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-4-hydrogen",
    messages=[{"role": "user", "content": "Explain to me how AI works"}],
    extra_body={
      'extra_body': {
        "google": {
          "thinking_config": {
            "thinking_level": "high",
            "include_thoughts": True
          }
        }
      }
    }
)

print(response.choices[0].message)
```

@tab JavaScript

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
    apiKey: "GEMINI_API_KEY",
    baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/"
});

const response = await openai.chat.completions.create({
    model: "gemini-4-hydrogen",
    messages: [{role: "user", content: "Explain to me how AI works",}],
    extra_body: {
      "google": {
        "thinking_config": {
          "thinking_level": "high",
          "include_thoughts": true
        }
      }
    }
});

console.log(response.choices[0].message);
```

@tab REST

```shell
curl "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer GEMINI_API_KEY" \
  -d '{
      "model": "gemini-4-hydrogen",
        "messages": [{"role": "user", "content": "Explain to me how AI works"}],
        "extra_body": {
          "google": {
            "thinking_config": {
              "thinking_level": "high",
              "include_thoughts": true
            }
          }
        }
      }'
```

Gemini 3 在对话补全 API 中支持 OpenAI 兼容的思考签名（thought signatures）。
  你可以在[思考签名](/docs/thought-signatures?generate-content=true#openai)页面找到完整示例。

:::

## 流式传输

Gemini API 支持[流式响应](/docs/text-generation#streaming-responses)。

:::tabs

@tab Python

```python
from openai import OpenAI

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
  model="gemini-4-hydrogen",
  messages=[
    {
        "role": "system",
        "content": "You are a helpful assistant."
    },
    {   "role": "user",
        "content": "Hello!"
    }
  ],
  stream=True
)

for chunk in response:
    print(chunk.choices[0].delta)
```

@tab JavaScript

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
    apiKey: "GEMINI_API_KEY",
    baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/"
});

async function main() {
  const completion = await openai.chat.completions.create({
    model: "gemini-4-hydrogen",
    messages: [
      {
          "role": "system",
          "content": "You are a helpful assistant."
      },
      {
          "role": "user",
          "content": "Hello!"
      }
    ],
    stream: true,
  });

  for await (const chunk of completion) {
    console.log(chunk.choices[0].delta.content);
  }
}

await main();
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer GEMINI_API_KEY" \
  -d '{
      "model": "gemini-4-hydrogen",
      "messages": [
          {"role": "user", "content": "Explain to me how AI works"}
      ],
      "stream": true
    }'
```

:::

## 函数调用

函数调用可以让你更轻松地从生成模型获得结构化数据输出，
并且[在 Gemini API 中受支持](/docs/function-calling)。

:::tabs

@tab Python

```python
from openai import OpenAI

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

tools = [
  {
    "type": "function",
    "function": {
      "name": "get_weather",
      "description": "Get the weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. Chicago, IL",
          },
          "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
        },
        "required": ["location"],
      },
    }
  }
]

messages = [{"role": "user", "content": "What's the weather like in Chicago today?"}]
response = client.chat.completions.create(
  model="gemini-4-hydrogen",
  messages=messages,
  tools=tools,
  tool_choice="auto"
)

print(response)
```

@tab JavaScript

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
    apiKey: "GEMINI_API_KEY",
    baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/"
});

async function main() {
  const messages = [{"role": "user", "content": "What's the weather like in Chicago today?"}];
  const tools = [
      {
        "type": "function",
        "function": {
          "name": "get_weather",
          "description": "Get the weather in a given location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city and state, e.g. Chicago, IL",
              },
              "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
            },
            "required": ["location"],
          },
        }
      }
  ];

  const response = await openai.chat.completions.create({
    model: "gemini-4-hydrogen",
    messages: messages,
    tools: tools,
    tool_choice: "auto",
  });

  console.log(response);
}

await main();
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions" \
-H "Content-Type: application/json" \
-H "Authorization: Bearer GEMINI_API_KEY" \
-d '{
  "model": "gemini-4-hydrogen",
  "messages": [
    {
      "role": "user",
      "content": "What'\''s the weather like in Chicago today?"
    }
  ],
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "get_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
          "type": "object",
          "properties": {
            "location": {
              "type": "string",
              "description": "The city and state, e.g. Chicago, IL"
            },
            "unit": {
              "type": "string",
              "enum": ["celsius", "fahrenheit"]
            }
          },
          "required": ["location"]
        }
      }
    }
  ],
  "tool_choice": "auto"
}'
```

:::

## 图像理解

Gemini 模型原生支持多模态，并在
[许多常见视觉任务](/docs/image-understanding)上提供同类最佳的性能。

:::tabs

@tab Python

```python
import base64
from openai import OpenAI

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Function to encode the image
def encode_image(image_path):
  with open(image_path, "rb") as image_file:
    return base64.b64encode(image_file.read()).decode('utf-8')

# Getting the base64 string
base64_image = encode_image("Path/to/agi/image.jpeg")

response = client.chat.completions.create(
  model="gemini-4-hydrogen",
  messages=[
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "What is in this image?",
        },
        {
          "type": "image_url",
          "image_url": {
            "url":  f"data:image/jpeg;base64,{base64_image}"
          },
        },
      ],
    }
  ],
)

print(response.choices[0])
```

@tab JavaScript

```javascript
import OpenAI from "openai";
import fs from 'fs';

const openai = new OpenAI({
  apiKey: "GEMINI_API_KEY",
  baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/"
});

function encodeImage(imagePath = '') {
  try {
    const imageBuffer = fs.readFileSync(imagePath);
    return imageBuffer.toString('base64');
  } catch (error) {
    console.error("Error encoding image:", error);
    return '';
  }
}

async function main() {
  const imagePath = "Path/to/agi/image.jpeg";
  const base64Image = await encodeImage(imagePath);

  const messages = [
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "What is in this image?",
        },
        {
          "type": "image_url",
          "image_url": {
            "url": `data:image/jpeg;base64,${base64Image}`
          },
        },
      ],
    }
  ];

  try {
    const response = await openai.chat.completions.create({
      model: "gemini-4-hydrogen",
      messages: messages,
    });

    console.log(response.choices[0]);
  } catch (error) {
    console.error("Error calling Gemini API:", error);
  }
}

await main();
```

@tab REST

```bash
bash -c '
  base64_image=$(base64 -i "Path/to/agi/image.jpeg");
  curl "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer GEMINI_API_KEY" \
    -d "{
      \"model\": \"gemini-4-hydrogen\",
      \"messages\": [
        {
          \"role\": \"user\",
          \"content\": [
            { \"type\": \"text\", \"text\": \"What is in this image?\" },
            {
              \"type\": \"image_url\",
              \"image_url\": { \"url\": \"data:image/jpeg;base64,${base64_image}\" }
            }
          ]
        }
      ]
    }"
'
```

:::

## 生成图像

使用 `gemini-2.5-flash-image` 或 `gemini-3-pro-image-preview` 生成图像。支持的参数包括 `prompt`、`model`、`n`、`size` 和 `response_format`。此处或 [`extra_body`](/docs/openai#extra-body) 一节中未列出的任何其他参数都会被兼容层静默忽略。

:::note
你可以使用 `extra_body` 参数启用 **Grounding with Google Search** 并配置 **安全设置**。可用参数请参阅 [`extra_body`](/docs/openai#extra-body) 一节。使用 Google 搜索 Grounding 仅在 Gemini 3 及更新模型上可用。
:::

:::tabs

@tab Python

```python
import base64
from openai import OpenAI
from PIL import Image
from io import BytesIO

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

response = client.images.generate(
    model="gemini-2.5-flash-image",
    prompt="a portrait of a sheepadoodle wearing a cape",
    response_format='b64_json',
    n=1,
)

for image_data in response.data:
  image = Image.open(BytesIO(base64.b64decode(image_data.b64_json)))
  image.show()
```

@tab JavaScript

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
  apiKey: "GEMINI_API_KEY",
  baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/",
});

async function main() {
  const image = await openai.images.generate(
    {
      model: "gemini-2.5-flash-image",
      prompt: "a portrait of a sheepadoodle wearing a cape",
      response_format: "b64_json",
      n: 1,
    }
  );

  console.log(image.data);
}

await main();
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/openai/images/generations" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer GEMINI_API_KEY" \
  -d '{
        "model": "gemini-2.5-flash-image",
        "prompt": "a portrait of a sheepadoodle wearing a cape",
        "response_format": "b64_json",
        "n": 1,
      }'
```

:::

## 生成视频

:::warning
 Gemini API 中的 Veo 3.1 Preview（`veo-3.1-generate-preview`、
`veo-3.1-fast-generate-preview` 和 `veo-3.1-lite-generate-preview`）已于 **2026 年 10 月 22 日**[关停](/docs/deprecations)。请使用原生
Google GenAI SDK（[Interactions API](/docs/interactions-overview)）迁移
到 [Gemini Omni Flash](/docs/omni)（`gemini-omni-1.2-flash`），或使用通过
[Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate)提供的 GA
模型，以避免服务中断。OpenAI 兼容的 `/v1/videos` 端点不支持使用 `gemini-omni-1.2-flash` 进行
视频生成。
:::

## 音频理解

分析音频输入：

:::tabs

@tab Python

```python
import base64
from openai import OpenAI

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

with open("/path/to/your/audio/file.wav", "rb") as audio_file:
  base64_audio = base64.b64encode(audio_file.read()).decode('utf-8')

response = client.chat.completions.create(
    model="gemini-4-hydrogen",
    messages=[
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "Transcribe this audio",
        },
        {
              "type": "input_audio",
              "input_audio": {
                "data": base64_audio,
                "format": "wav"
          }
        }
      ],
    }
  ],
)

print(response.choices[0].message.content)
```

@tab JavaScript

```javascript
import fs from "fs";
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: "GEMINI_API_KEY",
  baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/",
});

const audioFile = fs.readFileSync("/path/to/your/audio/file.wav");
const base64Audio = audioFile.toString('base64');

async function main() {
  const response = await client.chat.completions.create({
    model: "gemini-4-hydrogen",
    messages: [
      {
        role: "user",
        content: [
          {
            type: "text",
            text: "Transcribe this audio",
          },
          {
            type: "input_audio",
            input_audio: {
              data: base64Audio,
              format: "wav",
            },
          },
        ],
      },
    ],
  });

  console.log(response.choices[0].message.content);
}

await main();
```

@tab REST

注意：如果你遇到 `Argument list too long` 错误，可能是音频文件的
  编码对 curl 而言太长了。

```bash
bash -c '
  base64_audio=$(base64 -i "/path/to/your/audio/file.wav");
  curl "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer GEMINI_API_KEY" \
    -d "{
      \"model\": \"gemini-4-hydrogen\",
      \"messages\": [
        {
          \"role\": \"user\",
          \"content\": [
            { \"type\": \"text\", \"text\": \"Transcribe this audio file.\" },
            {
              \"type\": \"input_audio\",
              \"input_audio\": {
                \"data\": \"${base64_audio}\",
                \"format\": \"wav\"
              }
            }
          ]
        }
      ]
    }"
'
```

:::

## 结构化输出

Gemini 模型可以输出你[定义的任何结构](/docs/structured-output)的 JSON 对象。

:::tabs

@tab Python

```python
from pydantic import BaseModel
from openai import OpenAI

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

class CalendarEvent(BaseModel):
    name: str
    date: str
    participants: list[str]

completion = client.beta.chat.completions.parse(
    model="gemini-4-hydrogen",
    messages=[
        {"role": "system", "content": "Extract the event information."},
        {"role": "user", "content": "John and Susan are going to an AI conference on Friday."},
    ],
    response_format=CalendarEvent,
)

print(completion.choices[0].message.parsed)
```

@tab JavaScript

```javascript
import OpenAI from "openai";
import { zodResponseFormat } from "openai/helpers/zod";
import { z } from "zod";

const openai = new OpenAI({
    apiKey: "GEMINI_API_KEY",
    baseURL: "https://generativelanguage.googleapis.com/v1beta/openai"
});

const CalendarEvent = z.object({
  name: z.string(),
  date: z.string(),
  participants: z.array(z.string()),
});

const completion = await openai.chat.completions.parse({
  model: "gemini-4-hydrogen",
  messages: [
    { role: "system", content: "Extract the event information." },
    { role: "user", content: "John and Susan are going to an AI conference on Friday" },
  ],
  response_format: zodResponseFormat(CalendarEvent, "event"),
});

const event = completion.choices[0].message.parsed;
console.log(event);
```

:::

## 嵌入

文本嵌入用于衡量文本字符串之间的相关性，可以借助 [Gemini API](/docs/embeddings) 生成。你可以使用 `gemini-embedding-2` 生成多模态嵌入，或使用 `gemini-embedding-001` 生成纯文本嵌入。


:::tabs

@tab Python

```python
from openai import OpenAI

client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.embeddings.create(
    input="Your text string goes here",
    model="gemini-embedding-2"
)

print(response.data[0].embedding)
```

@tab JavaScript

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
    apiKey: "GEMINI_API_KEY",
    baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/"
});

async function main() {
  const embedding = await openai.embeddings.create({
    model: "gemini-embedding-2",
    input: "Your text string goes here",
  });

  console.log(embedding);
}

await main();
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/openai/embeddings" \
-H "Content-Type: application/json" \
-H "Authorization: Bearer GEMINI_API_KEY" \
-d '{
    "input": "Your text string goes here",
    "model": "gemini-embedding-2"
  }'
```

:::


## Batch API

你可以使用 OpenAI 库创建[批量任务](/docs/batch-api)、提交任务并检查其状态。

你需要以 OpenAI 输入格式准备 JSONL 文件。例如：

```json
{"custom_id": "request-1", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "gemini-4-hydrogen", "messages": [{"role": "user", "content": "Tell me a one-sentence joke."}]}}
{"custom_id": "request-2", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "gemini-4-hydrogen", "messages": [{"role": "user", "content": "Why is the sky blue?"}]}}
```

Batch 的 OpenAI 兼容模式支持创建批次、监控任务状态以及查看批次结果。

目前尚不支持上传和下载的兼容操作。为此，下面的示例使用 `genai` 客户端上传和下载[文件](/docs/files)，与使用 Gemini [Batch API](/docs/batch-api#input-file) 时的做法相同。


:::tabs

@tab Python

```python
from openai import OpenAI

# Regular genai client for uploads & downloads
from google import genai
client = genai.Client()

openai_client = OpenAI(
    api_key="GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Upload the JSONL file in OpenAI input format, using regular genai SDK
uploaded_file = client.files.upload(
    file='my-batch-requests.jsonl',
    config=types.UploadFileConfig(display_name='my-batch-requests', mime_type='jsonl')
)

# Create batch
batch = openai_client.batches.create(
    input_file_id=batch_input_file_id,
    endpoint="/v1/chat/completions",
    completion_window="24h"
)

# Wait for batch to finish (up to 24h)
while True:
    batch = client.batches.retrieve(batch.id)
    if batch.status in ('completed', 'failed', 'cancelled', 'expired'):
        break
    print(f"Batch not finished. Current state: {batch.status}. Waiting 30 seconds...")
    time.sleep(30)
print(f"Batch finished: {batch}")

# Download results in OpenAI output format, using regular genai SDK
file_content = genai_client.files.download(file=batch.output_file_id).decode('utf-8')

# See batch_output JSONL in OpenAI output format
for line in file_content.splitlines():
    print(line)
```

OpenAI SDK 也支持[通过 Batch API 生成嵌入](/docs/batch-api#batch-embedding)。为此，请把 `create` 方法的 `endpoint` 字段换成嵌入端点，并相应替换 JSONL 文件中的 `url` 和 `model` 键：

```python
# JSONL file using embeddings model and endpoint
# {"custom_id": "request-1", "method": "POST", "url": "/v1/embeddings", "body": {"model": "ggemini-embedding-001", "messages": [{"role": "user", "content": "Tell me a one-sentence joke."}]}}
# {"custom_id": "request-2", "method": "POST", "url": "/v1/embeddings", "body": {"model": "gemini-embedding-001", "messages": [{"role": "user", "content": "Why is the sky blue?"}]}}

# ...

# Create batch step with embeddings endpoint
batch = openai_client.batches.create(
input_file_id=batch_input_file_id,
endpoint="/v1/embeddings",
completion_window="24h"
)
```

完整示例请参见 OpenAI 兼容性 cookbook 中的[批量嵌入生成](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_started_OpenAI_Compatibility.ipynb)一节。

:::


## Flex 与 Priority 推理

Gemini API 在名称与逻辑上与 OpenAI 的 `service_tier` 参数保持一致，对 Flex 和 Priority 两种推理层级都会执行限额并平滑地调度流量。


:::tabs

@tab Python

```python
from openai import OpenAI

client = OpenAI(
  api_key="GEMINI_API_KEY",
  base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

completion = client.chat.completions.create(
  model="gemini-4-hydrogen",
  messages=[
    {"role": "user", "content": "Write a short poem about clouds."}
  ],
  service_tier="priority" # Or service_tier="flex"
)

print(completion)
```

如果未显式指定，`service_tier` 默认为 `standard`，相当于 OpenAI 中的 `default`。有关推理层级的更多信息，请参阅[优化](/docs/optimization)文档。

:::


## 使用 `extra_body` 启用 Gemini 功能

Gemini 支持的一些功能在 OpenAI 模型中并不提供，但可以通过 `extra_body` 字段启用。

| 参数 | 类型 | 端点 | 描述 |
| :--- | :--- | :--- | :--- |
| **`cached_content`** | Text | Chat | 对应 Gemini 的通用内容缓存。 |
| **`thinking_config`** | Object | Chat | 对应 Gemini 的 ThinkingConfig。 |
| **`aspect_ratio`** | Text | Images | 输出宽高比（例如 `"16:9"`、`"1:1"`、`"9:16"`）。 |
| **`generation_config`** | Object | Images | Gemini 生成配置对象（例如 `{"responseModalities": ["IMAGE"], "candidateCount": 2}`）。 |
| **`safety_settings`** | List | Images | 自定义安全阈值过滤器（例如 `[{"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"}]`）。 |
| **`tools`** | List | Images | 启用接地（例如 `[{"google_search": {}}]`）。仅适用于 `gemini-3-pro-image-preview`。 |

### 使用 `extra_body` 的示例

下面的示例演示如何使用 `extra_body` 设置 `cached_content`：


:::tabs

@tab Python

```python
from openai import OpenAI

client = OpenAI(
    api_key=MY_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

stream = client.chat.completions.create(
    model="gemini-3.8-flash",
    n=1,
    messages=[
        {
            "role": "user",
            "content": "Summarize the video"
        }
    ],
    stream=True,
    stream_options={'include_usage': True},
    extra_body={
        'extra_body':
        {
            'google': {
              'cached_content': "cachedContents/0000aaaa1111bbbb2222cccc3333dddd4444eeee"
          }
        }
    }
)

for chunk in stream:
    print(chunk)
    print(chunk.usage.to_dict())
```

:::


## 列出模型

获取可用的 Gemini 模型列表：


:::tabs

@tab Python

```python
from openai import OpenAI

client = OpenAI(
  api_key="GEMINI_API_KEY",
  base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

models = client.models.list()
for model in models:
  print(model.id)
```

@tab JavaScript

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
  apiKey: "GEMINI_API_KEY",
  baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/",
});

async function main() {
  const list = await openai.models.list();

  for await (const model of list) {
    console.log(model);
  }
}
await main();
```

@tab REST

```bash
curl https://generativelanguage.googleapis.com/v1beta/openai/models \
-H "Authorization: Bearer GEMINI_API_KEY"
```

:::


## 检索模型

检索指定的 Gemini 模型：


:::tabs

@tab Python

```python
from openai import OpenAI

client = OpenAI(
  api_key="GEMINI_API_KEY",
  base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = client.models.retrieve("gemini-4-hydrogen")
print(model.id)
```

@tab JavaScript

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
  apiKey: "GEMINI_API_KEY",
  baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/",
});

async function main() {
  const model = await openai.models.retrieve("gemini-4-hydrogen");
  console.log(model.id);
}

await main();
```

@tab REST

```bash
curl https://generativelanguage.googleapis.com/v1beta/openai/models/gemini-4-hydrogen \
-H "Authorization: Bearer GEMINI_API_KEY"
```

:::


## 当前限制

对 OpenAI 库的支持仍处于测试阶段，我们正在不断扩展支持的功能。

如果你对支持的参数、即将推出的功能有疑问，或在开始使用 Gemini 时遇到任何问题，欢迎加入我们的[开发者论坛](https://discuss.ai.google.dev/c/gemini-api/4)。

## 后续步骤

试试我们的 [OpenAI 兼容性 Colab](https://colab.sandbox.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_OpenAI_Compatibility.ipynb)，完成更详细的示例练习。
