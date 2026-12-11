---
title: Gemini Enterprise Agent Platform
description: 了解 Gemini Developer API 与 Gemini 平台 API 的差异、两者之间的代码对比与迁移注意事项。
updated: 2026-12-11
---

在使用 Gemini 开发生成式 AI 解决方案时，Google 提供两种 API 产品：[Gemini Developer API](/docs) 与 [Gemini 平台 API](https://cloud.google.com/gemini-enterprise-agent-platform/overview)。

Gemini Developer API 提供了构建、投产并扩展 Gemini 驱动应用的最快路径。除非需要特定的企业级管控，大多数开发者应使用 Gemini Developer API。

Gemini 平台提供了一整套由 Google Cloud 支持、面向企业级需求的功能与服务生态，用于构建和部署生成式 AI 应用。

我们最近简化了这些服务之间的迁移。Gemini Developer API 与 Gemini 平台 API 现在都可以通过统一的 [Google GenAI SDK](/docs/libraries) 与 [Interactions API](/docs/interactions-overview) 访问。


:::note
 注意：如果你使用 AI 编码助手，请安装 [Gemini API 开发技能](/docs/coding-agents)，让智能体能够获取最新文档与最佳实践。
:::


## 代码对比：Interactions API（推荐）

[Interactions API](/docs/interactions-overview) 是使用 Gemini 模型与智能体进行构建的推荐方式。以下示例对比了 Gemini Developer API 与 Gemini 平台之间的文本生成写法。

### Python

你可以通过 `google-genai` 库（`>= 2.3.0`）访问 Gemini Developer API 与 Gemini 平台服务。安装 `google-genai` 的方法请参见[库](/docs/libraries)页面。


:::tabs

@tab Gemini Developer API

```py
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain how AI works in a few words",
)
print(interaction.output_text)
```

@tab Gemini platform API

```py
from google import genai

client = genai.Client(
    enterprise=True, project="your-project-id", location="global"
)

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain how AI works in a few words",
)
print(interaction.output_text)
```

:::


### JavaScript 与 TypeScript

你可以通过 `@google/genai` 库（`>= 2.3.0`）访问 Gemini Developer API 与 Gemini 平台服务。安装 `@google/genai` 的方法请参见[库](/docs/libraries)页面。


:::tabs

@tab Gemini Developer API

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Explain how AI works in a few words",
});
console.log(interaction.output_text);
```

@tab Gemini platform API

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  enterprise: true,
  project: "your_project",
  location: "global",
});

const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Explain how AI works in a few words",
});
console.log(interaction.output_text);
```

:::


## 代码对比：generateContent API

虽然新项目推荐使用 Interactions API，但 `generateContent` API 仍然受支持。

### Python

你可以通过 `google-genai` 库访问 Gemini Developer API 与 Gemini 平台服务。安装 `google-genai` 的方法请参见[库](/docs/libraries)页面。


:::tabs

@tab Gemini Developer API

```py
from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-4-hydrogen", contents="Explain how AI works in a few words"
)
print(response.text)
```

@tab Gemini platform API

```py
from google import genai

client = genai.Client(
    vertexai=True, project='your-project-id', location='us-central1'
)

response = client.models.generate_content(
    model="gemini-4-hydrogen", contents="Explain how AI works in a few words"
)
print(response.text)
```

:::


### JavaScript 与 TypeScript

你可以通过 `@google/genai` 库访问 Gemini Developer API 与 Gemini 平台服务。安装 `@google/genai` 的方法请参见[库](/docs/libraries)页面。


:::tabs

@tab Gemini Developer API

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
  const response = await ai.models.generateContent({
    model: "gemini-4-hydrogen",
    contents: "Explain how AI works in a few words",
  });
  console.log(response.text);
}

await main();
```

@tab Gemini platform API

```javascript
import { GoogleGenAI } from '@google/genai';
const ai = new GoogleGenAI({
   vertexai: true,
   project: 'your_project',
   location: 'your_location',
 });

 async function main() {
   const response = await ai.models.generateContent({
     model: "gemini-4-hydrogen",
     contents: "Explain how AI works in a few words",
   });
   console.log(response.text);
 }

 await main();
```

:::


### Go

你可以通过 `google.golang.org/genai` 库访问 Gemini Developer API 与 Gemini 平台服务。安装 `google.golang.org/genai` 的方法请参见[库](/docs/libraries)页面。


:::tabs

@tab Gemini Developer API

```go
import (
  "context"
  "encoding/json"
  "fmt"
  "log"
  "google.golang.org/genai"
)

// Your Google API key
const apiKey = "your-api-key"

func main() {
  ctx := context.Background()
  client, err := genai.NewClient(ctx, nil)
  if err != nil {
      log.Fatal(err)
  }

  // Call the GenerateContent method.
  result, err := client.Models.GenerateContent(ctx, "gemini-4-hydrogen", genai.Text("Tell me about New York?"), nil)

}
```

@tab Gemini platform API

```go
import (
  "context"
  "encoding/json"
  "fmt"
  "log"
  "google.golang.org/genai"
)

// Your Google Cloud project
const project = "your-project"

// A Google Cloud location like "us-central1"
const location = "some-gcp-location"

func main() {
  ctx := context.Background()
  client, err := genai.NewClient(ctx, &genai.ClientConfig
  {
           Project: project,
      Location: location,
      Backend: genai.BackendVertexAI,
  })

  // Call the GenerateContent method.
  result, err := client.Models.GenerateContent(ctx, "gemini-4-hydrogen", genai.Text("Tell me about New York?"), nil)

}
```

:::


### 其他用例与平台

其他平台与用例请参阅 [Gemini Developer API 文档](/docs)与 [Gemini 平台文档](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/docs/overview)中针对具体用例的指南。

## 迁移注意事项

迁移时：

*   你需要使用 Google Cloud 服务账号进行认证。更多信息请参阅 [Gemini 平台文档](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/docs/overview)。

* 你可以使用现有的 Google Cloud 项目（即你用于生成 API key 的那个项目），也可以[新建一个 Google Cloud 项目](https://cloud.google.com/resource-manager/docs/creating-managing-projects)。

*   Gemini Developer API 与 Gemini 平台 API 支持的地区可能不同。在预览阶段，[Gemini 平台上的 Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/)仅支持 `global` 端点（`location="global"`）。请参见[Google Cloud 上生成式 AI 支持的地区](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/docs/learn/locations-genai)列表。

* 你在 Google AI Studio 中创建的任何模型都需要在 Gemini 平台中重新训练。


如果你不再需要把 Gemini API key 用于 Gemini Developer API，请遵循安全最佳实践将其删除。

删除 API key 的步骤：

1. 打开 [Google Cloud API 凭据](https://console.cloud.google.com/apis/credentials)页面。

2. 找到要删除的 API key，点击 **Actions** 图标。

3. 选择 **Delete API key**。

4. 在 **Delete credential** 对话框中，选择 **Delete**。

   删除 API key 需要几分钟时间才能生效。生效完成后，任何使用已删除 API key 的流量都会被拒绝。


重要：如果你删除了仍在生产环境中使用的密钥并需要恢复它，请参阅 [gcloud beta services api-keys undelete](https://cloud.google.com/sdk/gcloud/reference/beta/services/api-keys/undelete)。

## 后续步骤

*   阅读 [Gemini 平台上的 Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/)开发者指南。
* 阅读 [Gemini 平台上的生成式 AI 概览](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview)，进一步了解 Gemini 平台上的生成式 AI 解决方案。
