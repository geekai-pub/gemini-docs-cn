---
title: Google 搜索
description: 了解如何使用 Grounding with Google Search 为 Gemini 接入实时网页内容、返回可验证引用，以及相关定价、计费规则与支持的模型。
updated: 2026-12-11
---

「使用 Google 搜索进行 Grounding」（Grounding with Google Search）可将 Gemini 模型连接到实时的网页内容，并适用于所有可用语言。这让 Gemini 能够给出更准确的答案，并引用其知识截止时间之后的可验证来源。

Grounding 可帮助你构建能够做到以下事情的应用：

* **提高事实准确性：** 让响应基于真实世界的信息，从而减少模型幻觉。

* **获取实时信息：** 回答有关近期事件和话题的问题。

* **提供引用：** 通过展示模型论断的来源来建立用户信任。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Who won the euro 2024?",
    tools=[{"type": "google_search"}]
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Who won the euro 2024?",
    tools: [{ type: "google_search" }]
});

console.log(interaction.output_text);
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
import java.util.Arrays;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("Who won the euro 2024?"))
        .tools(Arrays.asList(GoogleSearch.builder().build()))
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

    resp, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(
            interactions.CreateModelInteraction{
                Model: interactions.Model("gemini-4-hydrogen"),
                Input: interactions.NewInteractionsInput("Who won the euro 2024?"),
                Tools: []interactions.Tool{
                    interactions.NewTool(interactions.GoogleSearch{}),
                },
            },
        ),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println(resp.Interaction.GetOutputText())
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Who won the euro 2024?",
    "tools": [{"type": "google_search"}]
  }'
```

:::


## 使用 Google 搜索进行 Grounding 的工作原理

启用 `google_search` 工具后，模型会自动处理搜索、处理信息并引用来源的整个工作流。

![Grounding with Google Search 工作流示意图](https://www.gstatic.com/cloud-cms/0c893db002557e538dbe4c9afe8f5abf.png)

1. **用户提示词：** 你的应用在启用 `google_search` 工具的情况下，将用户提示词发送给 Gemini API。

2. **提示词分析：** 模型分析提示词，并判断 Google 搜索能否改善答案。

3. **Google 搜索：** 如有需要，模型会自动生成一条或多条搜索查询并执行它们。

4. **搜索结果处理：** 模型处理搜索结果，综合信息并组织回答。

5. **基于依据的响应：** API 返回一个最终、对用户友好的响应，其依据来自搜索结果。该响应包含模型的文本答案（带有含引用的内联 `annotations`），以及带搜索查询和搜索建议的 `google_search_call` 与 `google_search_result` 步骤。


## 理解 Grounding 响应

当响应成功建立依据时，模型的文本输出会在文本内容块上直接包含内联 `annotations`。这些注解提供引用信息，将响应的各部分与其来源关联起来。

```json
{
  "steps": [
    {
      "type": "thought",
      "summary": [
        {
          "type": "text",
          "text": "The user is asking for the winner of Euro 2024. I need to search for the result of the Euro 2024 final."
        }
      ],
      "signature": "CoMDAXLI2nynRYojJIy6B1Jh9os2crpWLfB0..."
    },
    {
      "type": "google_search_call",
      "arguments": {
        "queries": ["UEFA Euro 2024 winner"]
      }
    },
    {
      "type": "google_search_result",
      "call_id": "search_001",
      "result": [
        {
          "search_suggestions": "<!-- HTML and CSS for the search widget -->"
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Spain won Euro 2024, defeating England 2-1 in the final. This victory marks Spain's record fourth European Championship title.",
          "annotations": [
            {
              "type": "url_citation",
              "url": "https://www.aljazeera.com/sports/euro-2024-final",
              "title": "aljazeera.com",
              "start_index": 0,
              "end_index": 56
            },
            {
              "type": "url_citation",
              "url": "https://www.uefa.com/euro2024/news/spain-wins-euro-2024",
              "title": "uefa.com",
              "start_index": 57,
              "end_index": 124
            }
          ]
        }
      ]
    }
  ]
}
```

响应中的关键字段：

* `google_search_call`：包含为该响应呈现的搜索 `queries`。此字段适用于归因和调试，不要用它统计计费查询数。模型在推理过程中运行的额外查询可能不会出现在这里，但它们仍会计入计费。详情参见[统计计费的搜索查询](/docs/google-search#counting-billed-search-queries)。

* `google_search_result`：包含 `search_suggestions`，这是一段用于在你的 UI 中渲染搜索建议的 HTML 片段。完整的使用要求详见[服务条款](/docs/terms#grounding-with-google-search)。

* 带 `annotations` 的 `text`：模型综合出的答案及其内联引用。每个 `url_citation` 注解将一段文本（由 `start_index` 和 `end_index` 定义）链接到来源 URL。这是构建内联引用的关键。


「使用 Google 搜索进行 Grounding」还可以与 [URL 上下文工具](/docs/url-context)组合使用，使响应同时基于公开网络数据和你提供的特定 URL。

## 使用内联引用标注来源

API 会在文本内容块上返回内联 `url_citation` 注解，让你完全掌控在用户界面中显示来源的方式。每个注解包含 `start_index` 和 `end_index`，用于标识它引用的是文本的哪一部分。下面介绍如何提取并展示它们。


:::tabs

@tab Python

```python
for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "text":
                print(content_block.text)
                if content_block.annotations:
                    print("\nCitations:")
                    for annotation in content_block.annotations:
                        if annotation.type == "url_citation":
                            cited_text = content_block.text[annotation.start_index:annotation.end_index]
                            print(f" [{annotation.title}]({annotation.url})")
                            print(f" Cited text: \"{cited_text}\"")
```

@tab JavaScript

```javascript
for (const step of interaction.steps) {
  if (step.type === 'model_output') {
    for (const contentBlock of step.content || []) {
      if (contentBlock.type === 'text') {
        console.log(contentBlock.text);
        if (contentBlock.annotations) {
          console.log("\nCitations:");
          for (const annotation of contentBlock.annotations) {
            if (annotation.type === 'url_citation') {
              const citedText = contentBlock.text.slice(annotation.startIndex, annotation.endIndex);
              console.log(` [${annotation.title}](${annotation.url})`);
              console.log(` Cited text: "${citedText}"`);
            }
          }
        }
      }
    }
  }
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Annotation;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.URLCitation;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("Who won the euro 2024?"))
        .tools(Arrays.asList(GoogleSearch.builder().build()))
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
            TextContent textContent = (TextContent) contentBlock;
            String text = textContent.text().orElse("");
            System.out.println(text);
            if (textContent.annotations().isPresent()
                && !textContent.annotations().get().isEmpty()) {
              System.out.println("\nCitations:");
              for (Annotation annotation : textContent.annotations().get()) {
                if (annotation instanceof URLCitation) {
                  URLCitation citation = (URLCitation) annotation;
                  int start = citation.startIndex().orElse(0);
                  int end = citation.endIndex().orElse(0);
                  String citedText =
                      (start >= 0 && end <= text.length() && start <= end)
                          ? text.substring(start, end)
                          : "";
                  System.out.printf(
                      "  [%s](%s)%n", citation.title().orElse(""), citation.url().orElse(""));
                  System.out.printf("    Cited text: \"%s\"%n", citedText);
                }
              }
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

    resp, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(
            interactions.CreateModelInteraction{
                Model: interactions.Model("gemini-4-hydrogen"),
                Input: interactions.NewInteractionsInput("Who won the euro 2024?"),
                Tools: []interactions.Tool{
                    interactions.NewTool(interactions.GoogleSearch{}),
                },
            },
        ),
    })
    if err != nil {
        log.Fatal(err)
    }

    for _, step := range resp.Interaction.Steps {
        if step.ModelOutputStep != nil {
            for _, content := range step.ModelOutputStep.Content {
                if content.TextContent != nil {
                    text := content.TextContent.Text
                    fmt.Println(text)
                    if len(content.TextContent.Annotations) > 0 {
                        fmt.Println("\nCitations:")
                        for _, annotation := range content.TextContent.Annotations {
                            if annotation.URLCitation != nil {
                                c := annotation.URLCitation
                                start := 0
                                if c.StartIndex != nil {
                                    start = *c.StartIndex
                                }
                                end := 0
                                if c.EndIndex != nil {
                                    end = *c.EndIndex
                                }
                                citedText := ""
                                if start >= 0 && end <= len(text) && start <= end {
                                    citedText = text[start:end]
                                }
                                title := ""
                                if c.Title != nil {
                                    title = *c.Title
                                }
                                url := ""
                                if c.URL != nil {
                                    url = *c.URL
                                }
                                fmt.Printf("  [%s](%s)\n", title, url)
                                fmt.Printf("    Cited text: %q\n", citedText)
                            }
                        }
                    }
                }
            }
        }
    }
}
```

:::


**输出内容**会先显示文本，随后列出引用：

```none
Spain won Euro 2024, defeating England 2-1 in the final. This victory marks Spain's record fourth European Championship title.

Citations:
  [aljazeera.com](https://www.aljazeera.com/sports/euro-2024-final)
    Cited text: "Spain won Euro 2024, defeating England 2-1 in the final."
  [uefa.com](https://www.uefa.com/euro2024/news/spain-wins-euro-2024)
    Cited text: "This victory marks Spain's record fourth European Championship title."
```

## 定价

当你在 Gemini 3 及更新模型上使用「使用 Google 搜索进行 Grounding」时，项目会对模型决定执行的**每一条**搜索查询计费。这种按查询计费的模式包含每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后**每 1,000 次搜索请求收费 $14**。

例如，如果模型为回答一条提示词而决定执行多条搜索查询（例如在同一次 API 调用中搜索 `"UEFA Euro 2024 winner"` 和 `"Spain vs England Euro 2024 final score"`），那么对该请求而言会计为两次可计费的工具使用。为计费目的，统计唯一查询时我们会忽略空的网页搜索查询。

当你在 Gemini 2.5 或更早的模型上使用搜索 Grounding 时，项目按提示词计费。

详细的定价信息请参阅 [Gemini API 定价页面](/docs/pricing)。


:::note
**注意：** 在 Gemini Developer API 的付费层级中，Gemini 3 及更新模型上「使用 Google 搜索进行 Grounding」每个项目的默认上限为**每天 1,500 次请求（RPD）**。如果你的应用需要更高的每日上限，请在 [Google AI Studio](https://aistudio.google.com/rate-limit) 中提交申请（在 `generate_content_search_request_paid` 限额旁选择 **Request more quota**）。
:::


### 统计计费的搜索查询

API 响应中返回的搜索查询并不是计费数量。你的计费搜索查询数可能高于 `google_search_call` 步骤中列出的查询数。[Generate Content API](/docs/google-search?generate-content=true#counting-billed-search-queries) 中的 `groundingMetadata.webSearchQueries` 同样如此。

在多步骤推理过程中，模型可能运行中间查询来探索主题或改进结果。响应元数据可能省略模型未在最终答案中引用的查询。在 Gemini 3 及更新模型上，计费会统计模型运行的每一条唯一的非空搜索查询，包括未被引用的查询。

要监控计费用量，请查看 [Cloud Billing 控制台](https://console.cloud.google.com/billing)或参见[监控用量](/docs/billing#monitor-usage)。

## 支持的模型

你可以在[模型概览](/docs/models)页面找到完整的能力说明。

| 模型 | 使用 Google 搜索进行 Grounding |
| --- | :---: |
| Gemini 4 Carbon | ✔️ |
| Gemini 4 Argon | ✔️ |
| Gemini 4 Neon | ✔️ |
| Gemini 4 Hydrogen | ✔️ |
| Gemini 3.8 Flash | ✔️ |
| Gemini 3.6 Flash | ✔️ |
| Gemini 3.5 Flash-Lite | ✔️ |
| Gemini 3.1 Flash Image Preview | ✔️ |
| Gemini 3.1 Pro Preview | ✔️ |
| Gemini 3 Pro Image Preview | ✔️ |
| Gemini 3 Flash Preview | ✔️ |
| Gemini 2.5 Flash-Lite | ✔️ |
| Gemini 2.0 Flash | ✔️ |


:::note
较旧的模型使用 `google_search_retrieval` 工具。对于所有当前模型，请按示例所示使用 `google_search` 工具。
:::


## 支持的工具组合

你可以将「使用 Google 搜索进行 Grounding」与[代码执行](/docs/code-execution)、[URL 上下文](/docs/url-context)和[使用 Google Maps 进行 Grounding](/docs/maps-grounding)（在 Gemini 3.5 Flash 及之后的模型上支持）等其他工具组合使用，以支撑更复杂的用例。Gemini 4 和 Gemini 3 模型还支持将这些内置工具与自定义工具（函数调用）组合使用。在[工具组合](/docs/tool-combination)页面了解更多。

## 接下来

* 了解其他可用工具，例如[函数调用](/docs/function-calling)。
* 了解如何使用 [URL 上下文工具](/docs/url-context)以特定 URL 增强提示词。
