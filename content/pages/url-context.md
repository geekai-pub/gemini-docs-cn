---
title: URL 上下文
description: 使用 URL 上下文工具让模型读取指定网页内容，涵盖比较页面、工具组合、引用标注、支持模型与限制。
updated: 2026-12-11
---

URL 上下文工具让你以 URL 的形式为模型提供额外的上下文。通过在请求中包含 URL，模型将访问这些页面的内容（只要它不是[限制部分](/docs/url-context#limitations)中列出的 URL 类型），以便为其响应提供信息并加以增强。

URL 上下文工具适用于以下任务：

* **提取数据**：从多个 URL 中抽取价格、名称或关键结论等特定信息。

* **比较文档**：分析多份报告、文章或 PDF，以找出差异并跟踪趋势。

* **综合并创作内容**：整合多个来源 URL 的信息，生成准确的摘要、博客文章或报告。

* **分析代码与文档**：指向 GitHub 仓库或技术文档，以解释代码、生成设置说明或回答问题。


## 比较两个页面

以下示例展示如何比较来自不同网站的两份食谱。


:::tabs

@tab Python

```python
# This will only work for SDK newer than 2.0.0
from google import genai

client = genai.Client()

url1 = "https://www.foodnetwork.com/recipes/ina-garten/perfect-roast-chicken-recipe-1940592"
url2 = "https://www.allrecipes.com/recipe/21151/simple-whole-roast-chicken/"

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=f"Compare the ingredients and cooking times from the recipes at {url1} and {url2}",
    tools=[{"type": "url_context"}]
)

# Print the model's text response and its source annotations
for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
                if content_block.annotations:
                    print("\nSources:")
                    for annotation in content_block.annotations:
                        if annotation.type == "url_citation":
                            print(f" - {annotation.title}: {annotation.url}")
```

@tab Javascript

```javascript
// This will only work for SDK newer than 2.0.0
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

async function main() {
  const interaction = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Compare the ingredients and cooking times from the recipes at https://www.foodnetwork.com/recipes/ina-garten/perfect-roast-chicken-recipe-1940592 and https://www.allrecipes.com/recipe/21151/simple-whole-roast-chicken/",
    tools: [{ type: "url_context" }]
  });

  // Print the model's text response and its source annotations
  for (const step of interaction.steps) {
    if (step.type === 'model_output') {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === 'text') {
          console.log(contentBlock.text);
          if (contentBlock.annotations) {
            console.log("\nSources:");
            for (const annotation of contentBlock.annotations) {
              if (annotation.type === 'url_citation') {
                console.log(` - ${annotation.title}: ${annotation.url}`);
              }
            }
          }
        }
      }
    }
  }
}

await main();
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

    url1 := "https://www.foodnetwork.com/recipes/ina-garten/perfect-roast-chicken-recipe-1940592"
    url2 := "https://www.allrecipes.com/recipe/21151/simple-whole-roast-chicken/"

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput(
                fmt.Sprintf("Compare the ingredients and cooking times from the recipes at %s and %s", url1, url2),
            ),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.URLContext{}),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    // Print the model's text response and its source annotations
    for _, step := range res.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, contentBlock := range step.ModelOutputStep.Content {
                if contentBlock.TextContent != nil {
                    fmt.Println(contentBlock.TextContent.Text)
                    if len(contentBlock.TextContent.Annotations) > 0 {
                        fmt.Println("\nSources:")
                        for _, annotation := range contentBlock.TextContent.Annotations {
                            if annotation.URLCitation != nil {
                                fmt.Printf("  - %s: %s\n", annotation.URLCitation.GetTitle(), annotation.URLCitation.GetURL())
                            }
                        }
                    }
                }
            }
        }
    }
}
```

@tab REST

```shell
# Specifies the API revision to avoid breaking changes when they become default
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-H "Content-Type: application/json" \
-H "Api-Revision: 2026-05-20" \
-d '{
    "model": "gemini-4-hydrogen",
    "input": "Compare the ingredients and cooking times from the recipes at https://www.foodnetwork.com/recipes/ina-garten/perfect-roast-chicken-recipe-1940592 and https://www.allrecipes.com/recipe/21151/simple-whole-roast-chicken/",
    "tools": [{"type": "url_context"}]
}'
```

:::


## 工作原理

URL 上下文工具采用两步检索流程，以在速度、成本和获取最新数据之间取得平衡。当你提供 URL 时，工具首先尝试从内部索引缓存中获取内容。这相当于一个高度优化的缓存。如果某个 URL 不在索引中（例如它是非常新的页面），工具会自动回退到实时抓取。即直接访问该 URL 以实时获取其内容。

## 与其他工具组合

你可以将 URL 上下文工具与其他工具组合，构建更强大的工作流。

[Gemini 3 模型](/docs/url-context#supported-models)支持把内置工具（如 URL 上下文）与自定义工具（函数调用）组合使用。详情请参阅[工具组合](/docs/tool-combination)页面。

### 搜索接地

当同时启用 URL 上下文与 [Google 搜索接地](/docs/google-search)时，模型可以利用其搜索能力在网上找到相关信息，然后使用 URL 上下文工具对其找到的页面获得更深入的理解。对于既需要广泛搜索又需要对特定页面进行深入分析的提示词，这种方式非常强大。


:::tabs

@tab Python

```python
# This will only work for SDK newer than 2.0.0
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Give me three day events schedule based on {{'YOUR_URL'}}. Also let me know what needs to taken care of considering weather and commute.",
    tools=[
        {"type": "url_context"},
        {"type": "google_search"}
    ]
)

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
```

@tab Javascript

```javascript
// This will only work for SDK newer than 2.0.0
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

async function main() {
  const interaction = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Give me three day events schedule based on {{'YOUR_URL'}}. Also let me know what needs to taken care of considering weather and commute.",
    tools: [
      { type: "url_context" },
      { type: "google_search" }
    ]
  });

  for (const step of interaction.steps) {
    if (step.type === 'model_output') {
      for (const contentBlock of step.content || []) {
        if (contentBlock.type === 'text') console.log(contentBlock.text);
      }
    }
  }
}

await main();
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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("Give me three day events schedule based on YOUR_URL. Also let me know what needs to taken care of considering weather and commute."),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.URLContext{}),
                interactions.NewTool(interactions.GoogleSearch{}),
            },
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
                }
            }
        }
    }
}
```

@tab REST

```shell
# Specifies the API revision to avoid breaking changes when they become default
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
      "model": "gemini-4-hydrogen",
      "input": "Give me three day events schedule based on {{'YOUR_URL'}}. Also let me know what needs to taken care of considering weather and commute.",
      "tools": [
          {"type": "url_context"},
          {"type": "google_search"}
      ]
  }'
```

:::


## 理解响应

当模型使用 URL 上下文工具时，其文本响应会在文本内容块上包含内联的 `url_citation` 标注。每个标注通过 `start_index` 与 `end_index` 把响应文本的一个片段链接到其来源 URL。这是在你的应用中呈现引用的主要方式——关于如何提取它们，请参阅[上方的主示例](/docs/url-context#get-started)。

响应还会包含一个 `url_context_result` 步骤，其中带有每次 URL 检索尝试的元数据（状态、检索到的 URL）。这主要用于调试。

### 安全检查

系统会对 URL 执行内容审核检查，确认其符合安全标准。如果某个 URL 未通过该检查，相应的 `url_context_result` 步骤会显示 `status` 为 `"unsafe"`。

### Token 计数

从提示词中指定的 URL 检索到的内容会计入输入 token。你可以在交互的 `usage` 对象中看到 token 数量。示例如下：

```none
'usage': {
  'output_tokens': 45,
  'input_tokens': 27,
  'input_tokens_details': [{'modality': 'TEXT', 'token_count': 27}],
  'thoughts_tokens': 31,
  'tool_use_input_tokens': 10309,
  'tool_use_input_tokens_details': [{'modality': 'TEXT', 'token_count': 10309}],
  'total_tokens': 10412
}
```

每个 token 的价格取决于所用的模型，详情请参阅[价格](/docs/pricing)页面。

## 支持的模型

| 模型 | URL 上下文 |
| --- | :---: |
| [Gemini 4 Carbon](/docs/models/gemini-4-carbon) | ✔️ |
| [Gemini 4 Argon](/docs/models/gemini-4-argon) | ✔️ |
| [Gemini 4 Neon](/docs/models/gemini-4-neon) | ✔️ |
| [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen) | ✔️ |
| [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash) | ✔️ |
| [Gemini 3.6 Flash](/docs/models/gemini-3.6-flash) | ✔️ |
| [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite) | ✔️ |
| [Gemini 3.1 Pro Preview](/docs/models/gemini-3.1-pro-preview) | ✔️ |
| [Gemini 3.1 Flash-Lite](/docs/models/gemini-3.1-flash-lite) | ✔️ |
| [Gemini 3 Flash Preview](/docs/models/gemini-3-flash-preview) | ✔️ |
| [Gemini 2.5 Flash-Lite](/docs/models/gemini-2.5-flash-lite) | ✔️ |

## 最佳实践

* **提供具体的 URL**：为获得最佳效果，请提供指向你希望模型分析内容的直接 URL。模型只会从你提供的 URL 检索内容，不会检索嵌套链接中的任何内容。

* **检查可访问性**：确认你提供的 URL 不会指向需要登录或位于付费墙之后的页面。

* **使用完整 URL**：提供完整的 URL，包括协议（例如使用 https://www.google.com，而不是仅 google.com）。


## 限制

* 请求限制：该工具每次请求最多可处理 20 个 URL。

* URL 内容大小：从单个 URL 检索的内容最大为 34MB。

* 公开可访问性：URL 必须在网络上可公开访问。不支持 localhost 地址（例如 localhost、127.0.0.1）、私有网络以及隧道服务（例如 ngrok、pinggy）。


### 支持与不支持的内容类型

该工具可以从以下内容类型的 URL 中提取内容：

*   文本（text/html、application/json、text/plain、text/xml、text/css、text/javascript、text/csv、text/rtf）

*   图像（image/png、image/jpeg、image/bmp、image/webp）

*   PDF（application/pdf）


以下内容类型**不**受支持：

*   付费墙内容

*   YouTube 视频（请参阅[视频理解](/docs/video-understanding#youtube)了解如何处理 YouTube URL）

*   Google Workspace 文件，例如 Google 文档或电子表格

*   视频与音频文件
