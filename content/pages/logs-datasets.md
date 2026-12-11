---
title: 日志入门
description: 学习如何在 Google AI Studio 仪表盘中查看 Gemini API 使用日志、配置项目日志记录与保留期，并创建和共享数据集。
updated: 2026-12-11
---

在本指南中，你将学习如何在 Google AI Studio 仪表盘中查看 Gemini API 使用日志，从而更好地理解模型行为以及用户可能如何与你的应用交互。你可以利用日志来观察、调试，并可选地与 Google 分享使用反馈，帮助我们在各类开发者用例中改进 Gemini。要了解 Google 如何使用日志数据，请参阅[数据日志记录与共享](/docs/logs-policy)政策文档。

支持所有 `GenerateContent`、`BatchGenerateContent`、`StreamGenerateContent` API 调用，以及除 Managed Agents 之外的 [Interactions](/docs/interactions-overview) API 调用。这也包括通过 [OpenAI 兼容性](/docs/openai)端点发起的调用。


:::note
Gemini API 日志的存储仅对处于 Gemini API 付费层的项目开放。
:::


## 配置项目日志记录

默认情况下，[Interactions](/docs/interactions-overview) API 和 Generate Content API 都会存储请求（`store=true`）。对于 Interactions API，这还会启用服务端状态管理功能。


:::note
从 2026 年 10 月 26 日起，Generate Content API 会对*新*项目默认存储请求。在此日期之前创建的项目，其 Generate Content API 保持原有的存储设置，即关闭（`store=false`），除非此前已在 AI Studio 中启用。
:::


[AI Studio](/logs) 中可以让你为各个项目启用或禁用存储，并可随时通过 [Gemini API 日志仪表盘](https://aistudio.google.com/logs)中的 **Settings** 面板更改这些偏好设置。你可以分别针对 `generateContent` API 和 [Interactions](/docs/interactions-overview) API 独立开启或关闭日志记录，以更改项目的默认存储行为。


:::warning
在 AI Studio 的 **Settings** 面板中把 Interactions API 日志记录切换为*关闭*后，除非在单次请求中显式覆盖，否则 API 将不再自动存储和检索对话历史。
:::


### 请求级日志记录

两个 API 默认都存储请求（`store=true`）：

*   **[Interactions API](/docs/interactions-overview)：** 默认存储请求，以简化服务端状态管理。
*   **Generate Content API（`generateContent`、`streamGenerateContent` 和 `batchGenerateContent`）：** 对 2026 年 10 月 26 日及之后创建的项目默认存储请求。早于该日期创建的项目默认不存储请求（`store=false`），除非在 AI Studio 中启用了日志记录。

请求级的 `store` 属性优先于项目级设置。在 Generate Content API 请求中设置 `store` 需要：Python 的 `google-genai` 2.33.0 或更高版本、JavaScript 的 `@google/genai` 2.31.0 或更高版本、Java 的 `google-genai` 1.79.0 或更高版本、Go 的 `google.golang.org/genai` 1.76.0 或更高版本。下面介绍如何设置 `store` 属性：

**GenerateContent API**


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

response = client.models.generate_content(
    model='gemini-4-hydrogen',
    contents='Explain quantum entanglement in simple terms.',
    config={'store': True} # Set to False to disable logging of this request
)

print(response.text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from '@google/genai';

const client = new GoogleGenAI({});

const response = await client.models.generateContent({
    model: 'gemini-4-hydrogen',
    contents: 'Explain quantum entanglement in simple terms.',
    config: {
        store: true // Set to false to disable logging of this request
    }
});

console.log(response.text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;

Client client = new Client();

GenerateContentResponse response =
    client.models.generateContent(
        "gemini-4-hydrogen",
        "Explain quantum entanglement in simple terms.",
        GenerateContentConfig.builder()
            .store(true) // Set to false to disable logging of this request
            .build());

System.out.println(response.text());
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

    response, err := client.Models.GenerateContent(
        ctx,
        "gemini-4-hydrogen",
        genai.Text("Explain quantum entanglement in simple terms."),
        &genai.GenerateContentConfig{
            Store: genai.Ptr(true), // Set to false to disable logging of this request
        },
    )
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(response.Text())
}
```

:::


**Interactions API**


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain quantum entanglement in simple terms.",
    store=True # Set to False to disable logging of this request
)

print(interaction.outputs[-1].text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from '@google/genai';

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
    model: 'gemini-4-hydrogen',
    input: 'Explain quantum entanglement in simple terms.',
    store: true // Set to false to disable logging of this request
});

console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("Explain quantum entanglement in simple terms."))
        .store(true) // Set to false to disable logging of this request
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

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("Explain quantum entanglement in simple terms."),
            Store: genai.Ptr(true), // Set to false to disable logging of this request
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

:::


## 在 AI Studio 中查看项目日志

1. 前往 [AI Studio](/logs) 中的 Logs 页面。
2. 从下拉菜单中选择一个项目。
3. 如果存在日志，它们会按时间倒序显示在表格中。
4. 对于 2026 年 10 月 26 日之前创建的项目，请先在[设置面板](/docs/logs-datasets#configure-logging)中启用 Generate Content API 日志记录，才能查看 Generate Content API 的项目日志。

**点击任一条目**即可预览其负载。你可以查看 Gemini 的完整提示词与响应，以及之前轮次的上下文。对于 **Interactions API** 请求，日志还会包含指向 `previous_interaction_id` 的直接链接。


:::note
项目至少需要一个有效的 API key 才会显示日志。如果项目中的所有 API key 都被删除（例如删除了泄露的密钥），在新 API key 可用之前，你将无法看到该项目的日志。
:::


## 配置项目存储保留期

在默认的 55 天保留窗口之后，日志将过期并被标记为删除（除非[保存到数据集](/docs/logs-datasets#create)，数据集不会过期）。你可以将项目日志的保留窗口配置为最多 7、14、28 或 55 天。

## 创建并共享数据集

你可以把日志保存到数据集，以便更高效地整理和导出它们。

* 在[日志页面](https://aistudio.google.com/logs)中，找到顶部的筛选栏，选择要用于筛选的属性。
* 在筛选后的视图中，使用复选框选择全部日志或单条日志。
* 点击列表顶部出现的 **Create dataset** 按钮。
* 为你的新数据集填写名称和可选描述。
* 你将看到刚创建的数据集，其中包含筛选出的日志集合。
* 将数据集导出为 CSV、JSONL 文件或导出到 Google Sheets，以便进一步分析。

数据集在许多不同用例中都能派上用场。

* **整理挑战集：** 推动未来的改进，聚焦于你希望 AI 提升的领域。
* **整理样本集：** 例如，从真实使用中采样，用于让另一个模型生成响应；或收集边界案例，用于部署前的例行检查。
* **评估集：** 能够代表重要能力上真实使用情况的集合，用于与其他模型或系统指令迭代版本进行对比。

你可以选择将数据集作为演示示例与 Google 共享，从而为 Gemini 的研究与开发做出贡献。

## 限制

目前不支持以下场景的日志记录：

* Imagen 和 Veo 模型
* Gemini 嵌入模型
* Gemini Robotics 模型
* 包含视频、GIF 或 PDF 的输入
* Gemini API 中的 Public Preview 智能体

## 后续步骤

- **借助会话历史做原型：** 使用 [AI Studio Build](https://aistudio.google.com/apps) 以 vibe coding 方式构建应用，并添加你的 API key，即可为 AI 功能保留 Gemini API 日志历史。
- **使用 Gemini Batch API 重跑日志：** 通过 [Gemini Batch API](https://github.com/google-gemini/cookbook/blob/main/examples/Datasets.ipynb)重跑日志，将数据集用于响应采样以及对模型或应用逻辑的评估。
