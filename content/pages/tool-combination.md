---
title: 工具组合与函数调用
description: 了解如何在单次交互中组合内置工具与函数调用（自定义工具），包括工具上下文循环、关键字段、Tokens 计费与限制。
updated: 2026-12-11
---

:::note
该功能处于[预览](/docs/models#preview)阶段，受支持的模型包括 [Gemini 4](/docs/models#gemini-4) 与 [Gemini 3](/docs/models#gemini-3)。
:::


**Gemini** 允许在单次交互中组合[内置工具](/docs/tools)（例如 `google_search`）与[函数调用](/docs/function-calling)（也称为*自定义工具*），其方式是保留并公开工具调用的上下文历史。内置工具与自定义工具的组合可支持复杂的智能体化工作流，例如模型可以先基于实时网页数据获得依据，再调用你的具体业务逻辑。

下面是一个同时启用 `google_search` 与自定义函数 `getWeather` 的内置/自定义工具组合示例：


:::tabs

@tab Python

```python
# This will only work for SDK newer than 2.0.0
from google import genai

client = genai.Client()

getWeather = {
    "type": "function",
    "name": "getWeather",
    "description": "Gets the weather for a requested city.",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "The city and state, e.g. Utqiaġvik, Alaska",
            },
        },
        "required": ["city"],
    },
}

# The Interactions API manages context automatically across tool calls.
# The model will first use Google Search, then call getWeather.
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="What is the northernmost city in the United States? What's the weather like there today?",
    tools=[
        {"type": "google_search"},
        getWeather,
    ],
)

# Process steps: the interaction contains search results and a function call
for step in interaction.steps:
    if step.type == "function_call":
        print(f"Function call: {step.name} with args: {step.arguments}")
        # In a real application, you would execute the function here
        # and provide the result back to the model.
```

@tab JavaScript

```javascript
// This will only work for SDK newer than 2.0.0
import { GoogleGenAI } from '@google/genai';

const client = new GoogleGenAI({});

// The Interactions API manages context automatically across tool calls.
// The model will first use Google Search, then call getWeather.
const interaction = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: "What is the northernmost city in the United States? What's the weather like there today?",
    tools: [
        { type: "google_search" },
        {
            type: "function",
            name: "get_weather",
            description: "Get current weather",
            parameters: {
                type: "object",
                properties: { location: { type: "string" } },
                required: ["location"],
            },
        },
    ],
});

// Process steps: the interaction contains search results and a function call
for (const step of interaction.steps) {
    if (step.type === "function_call") {
        console.log(`Function call: ${step.name} with args: ${JSON.stringify(step.arguments)}`);
        // In a real application, you would execute the function here
        // and provide the result back to the model.
    }
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Function;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

Client client = new Client();

Map<String, Object> parameters = new HashMap<>();
parameters.put("type", "object");

Function customFunc =
    Function.builder()
        .name("get_user_location")
        .description("Retrieves user current location.")
        .parameters(parameters)
        .build();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("What is the weather like where I am right now?"))
        .tools(Arrays.asList(customFunc, new GoogleSearch()))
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

    customFunc := interactions.NewTool(interactions.Function{
        Name:        genai.Ptr("get_user_location"),
        Description: genai.Ptr("Retrieves user current location."),
        Parameters: map[string]any{
            "type": "object",
        },
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("What is the weather like where I am right now?"),
            Tools: []interactions.Tool{
                customFunc,
                interactions.NewTool(interactions.GoogleSearch{}),
            },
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

```bash
# Specifies the API revision to avoid breaking changes when they become default
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-H "Api-Revision: 2026-05-20" \
-d '{
  "model": "gemini-4-hydrogen",
  "input": "What is the northernmost city in the United States? What'\''s the weather like there today?",
  "tools": [
    { "type": "google_search" },
    {
      "type": "function",
      "name": "getWeather",
      "description": "Get the weather in a given location",
      "parameters": {
          "type": "object",
          "properties": {
              "location": {
                  "type": "string",
                  "description": "The city and state, e.g. San Francisco, CA"
              }
          },
          "required": ["location"]
      }
    }
  ]
}'
```

:::


## 工作原理

Gemini 3 模型使用*工具上下文循环*（tool context circulation）来实现内置工具与自定义工具的组合。工具上下文循环可以保留并公开内置工具的上下文，并在同一次交互中与自定义工具共享。

### 启用工具组合

* 加入 [`function_declarations`](/docs/function-calling#function-declarations) 以及你想使用的内置工具，即可触发组合行为。

### API 返回的各个 step

在一次交互响应中，API 会为内置工具调用与函数（自定义工具）调用返回各自独立的 step：

*   **内置工具 step**：由 API 自动管理，并在各轮次之间保留上下文。

*   **函数调用 step**：API 会为你的自定义函数返回 `function_call` step。你执行该函数，并把结果回传。


### 返回 step 中的关键字段

返回的 step 中有一些字段对维护工具上下文、实现工具组合至关重要：

* **`id`**：出现在 `function_call` 与 `function_response` step 上。它是把一次调用映射到其响应的唯一标识符。
* **`signature`**：出现在 `thought` step 上，以及 Gemini 3+ 模型的所有工具调用（例如 `function_call`）与结果（例如 `function_response`）step 上。这段加密上下文可在多次交互之间实现**工具上下文循环**。

**如何管理这些字段：**

* **有状态模式（推荐）**：当你使用 `previous_interaction_id` 时，服务器会自动处理 `id` 与 `signature` 字段。
* **无状态模式**：手动管理对话历史时，你必须在后续请求中把 `id` 与 `signature` 字段都回传给模型，以验证真实性并保持上下文。如果你把完整的响应对象回传到历史中，官方 SDK 会自动处理这一点。

### 工具专属数据

部分内置工具会返回该工具类型特有的、用户可见的数据参数。


| 工具 | 用户可见的工具调用参数（如有） | 用户可见的工具响应（如有） |
| --- | --- | --- |
| **google_search** | `queries` | `search_suggestions` |
| **google_maps** | `queries` | `places` `google_maps_widget_context_token` |
| **url_context** | `urls` 要浏览的 URL | `status`：浏览状态 `retrieved_url`：已浏览的 URL |
| **file_search** | 无 | 无 |


## Tokens 与计费

请注意，请求中内置工具调用的部分会计入 `prompt_token_count`。由于这些中间工具 step 现在可见并会返回给你，它们属于对话历史的一部分。这只适用于*请求*，不适用于*响应*。

Google 搜索工具是该规则的例外。Google 搜索本身在查询级别应用自己的定价模型，因此 token 不会被重复计费（参见[定价](/docs/pricing)页面）。

更多信息请阅读 [Tokens](/docs/tokens) 页面。

## 限制

* 启用工具上下文循环时，默认使用 `validated` 模式（不支持 `auto` 模式）。

* 像 `google_search` 这样的内置工具依赖位置与当前时间信息，因此如果你的 `system_instruction` 或 `function_declaration.description` 中包含相互冲突的位置与时间信息，工具组合功能可能表现不佳。


## 支持的工具

标准的工具上下文循环适用于服务端（内置）工具。代码执行同样是服务端工具，但它有自己内置的上下文循环方案。计算机使用与函数调用属于客户端工具，同样有内置的上下文循环方案。

| 工具 | 执行侧 | 上下文循环支持 |
| :--- | :--- | :--- |
| [Google 搜索](/docs/google-search) | 服务端 | 支持 |
| [Google Maps](/docs/maps-grounding) | 服务端 | 支持 |
| [URL Context](/docs/url-context) | 服务端 | 支持 |
| [File Search](/docs/file-search) | 服务端 | 支持 |
| [代码执行](/docs/code-execution) | 服务端 | 支持（内置，使用 `code_execution` 与 `code_execution_result` step） |
| [计算机使用](/docs/computer-use) | 客户端 | 支持（内置，使用 `function_call` 与 `function_response` step） |
| [自定义函数](/docs/function-calling) | 客户端 | 支持（内置，使用 `function_call` 与 `function_response` step） |

## 下一步

* 进一步了解 Gemini API 中的[函数调用](/docs/function-calling)。
* 探索受支持的工具：
  * [Google 搜索](/docs/google-search)
  * [Google Maps](/docs/maps-grounding)
  * [URL Context](/docs/url-context)
  * [File Search](/docs/file-search)
