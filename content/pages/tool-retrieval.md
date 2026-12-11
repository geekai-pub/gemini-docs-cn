---
title: 工具检索
description: 让 Gemini 在对话中按需从工具库检索并加载所需 schema，了解服务端与客户端检索、配置、多轮与计费。
updated: 2026-12-11
---

:::note
工具检索处于[预览](/docs/models#preview)阶段，需要 `v1beta`
[API 版本](/api-reference/api-versions)。正式可用前，API 接口可能会发生变化。
:::


**工具检索**让 Gemini 搜索你的工具库，并在对话中只加载所需的 schema。
你只需声明一次工具，然后把要暂缓提供的工具从初始上下文中排除。

几十个函数声明可能在每次请求中消耗数万 token，而且候选列表越长，
工具选择准确率就越低。工具检索可以让活跃工具集保持精简。

工具检索可在
[Interactions API](/docs/interactions-overview)上使用。
[`generateContent`](/docs/function-calling?generate-content=true) 方法不支持它。

## 服务端工具检索

要启用服务端检索，请把 `{"type": "tool_search"}` 加入你的 `tools`
数组，并对每个要暂缓的工具设置 `defer_loading: true`。模型能看到
每个暂缓工具的名称和描述，在需要时加载完整的参数 schema，
并在一次 API 请求中调用该函数。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

tools = [
    {"type": "tool_search"},
    {
        "type": "function",
        "name": "convert_currency",
        "description": "Convert an amount from one currency to another.",
        "defer_loading": True,
        "parameters": {
            "type": "object",
            "properties": {
                "amount": {"type": "number"},
                "from_currency": {"type": "string"},
                "to_currency": {"type": "string"},
            },
            "required": ["amount", "from_currency", "to_currency"],
        },
    },
    {
        "type": "function",
        "name": "get_exchange_rate_history",
        "description": "Return historical exchange rates for a currency pair.",
        "defer_loading": True,
        "parameters": {
            "type": "object",
            "properties": {
                "pair": {"type": "string"},
                "days": {"type": "integer"},
            },
            "required": ["pair", "days"],
        },
    },
]

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Convert 100 USD to EUR.",
    tools=tools,
)

for step in interaction.steps:
    print(step.type, getattr(step, "name", ""))
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const tools = [
  { type: "tool_search" },
  {
    type: "function",
    name: "convert_currency",
    description: "Convert an amount from one currency to another.",
    defer_loading: true,
    parameters: {
      type: "object",
      properties: {
        amount: { type: "number" },
        from_currency: { type: "string" },
        to_currency: { type: "string" },
      },
      required: ["amount", "from_currency", "to_currency"],
    },
  },
  {
    type: "function",
    name: "get_exchange_rate_history",
    description: "Return historical exchange rates for a currency pair.",
    defer_loading: true,
    parameters: {
      type: "object",
      properties: {
        pair: { type: "string" },
        days: { type: "integer" },
      },
      required: ["pair", "days"],
    },
  },
];

const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Convert 100 USD to EUR.",
  tools: tools,
});

for (const step of interaction.steps) {
  console.log(step.type, step.name ?? "");
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Convert 100 USD to EUR.",
    "tools": [
      {"type": "tool_search"},
      {
        "type": "function",
        "name": "convert_currency",
        "description": "Convert an amount from one currency to another.",
        "defer_loading": true,
        "parameters": {
          "type": "object",
          "properties": {
            "amount": {"type": "number"},
            "from_currency": {"type": "string"},
            "to_currency": {"type": "string"}
          },
          "required": ["amount", "from_currency", "to_currency"]
        }
      },
      {
        "type": "function",
        "name": "get_exchange_rate_history",
        "description": "Return historical exchange rates for a currency pair.",
        "defer_loading": true,
        "parameters": {
          "type": "object",
          "properties": {
            "pair": {"type": "string"},
            "days": {"type": "integer"}
          },
          "required": ["pair", "days"]
        }
      }
    ]
  }'
```

:::


### 服务端响应格式

响应中包含内部的 `tool_search_call` 和 `tool_search_result`
步骤，随后是供你的应用执行的 `function_call` 步骤：

```json
{
  "id": "int_server_111",
  "status": "requires_action",
  "steps": [
    {
      "type": "tool_search_call",
      "id": "tsc_abc123",
      "arguments": {
        "function_names": ["convert_currency"]
      },
      "signature": "CpkBAY89a1..."
    },
    {
      "type": "tool_search_result",
      "call_id": "tsc_abc123",
      "signature": "CrQCAY89a1...",
      "result": [
        {
          "type": "function",
          "name": "convert_currency",
          "parameters": {
            "type": "object",
            "properties": {
              "amount": {"type": "number"},
              "from_currency": {"type": "string"},
              "to_currency": {"type": "string"}
            },
            "required": ["amount", "from_currency", "to_currency"]
          }
        }
      ]
    },
    {
      "type": "function_call",
      "id": "fc_xyz789",
      "name": "convert_currency",
      "arguments": {
        "amount": 100,
        "from_currency": "USD",
        "to_currency": "EUR"
      }
    }
  ]
}
```

API 会在同一请求内解析 `tool_search_call` 和 `tool_search_result`，
因此你只需执行 `function_call` 步骤。每个检索步骤
都包含一个加密的 `signature`，如果你自己管理对话历史，
必须原样回传它（参见
[无状态对话](/docs/tool-retrieval#stateless)）。

## 选择检索模式

Gemini API 支持服务端检索（默认）和客户端
检索。请根据你的工具注册表所在位置和延迟预算来选择模式：


| 能力 | 静态工具加载 | 服务端检索 | 客户端检索 |
| --- | --- | --- | --- |
| 工具如何到达模型 | 每次请求都发送所有 schema | Gemini 按需加载暂缓的 schema | 你的应用按需返回 schema |
| 你需要编写的检索代码 | 无 | 无 | 搜索、排序和过滤逻辑 |
| 需要预先声明工具 | 是 | 是 | 否 |
| 可与远程 MCP 服务器配合 | 是 | 是 | 不适用 |
| 每次搜索的额外往返次数 | 无 | 无 | 每次搜索一次 |
| 最适合 | 少于 20 个稳定工具 | 大型、已知的工具库和 MCP 服务器 | 动态注册表、命名空间或按用户区分的工具 |


对延迟敏感的应用请使用服务端检索，因为搜索在
一次 API 调用内完成。

## 客户端工具检索

客户端检索把搜索委托给你的应用。声明一个带 `execution: "client"`、
`name`、`description` 以及搜索 `parameters` 的
`tool_search` 工具。当模型调用它时，运行你自己的查找，
并在 `function_result.result` 中返回匹配的函数声明。

以这种方式返回的工具不需要出现在你初始的 `tools` 数组中，
因此你可以在对话过程中动态注入工具。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

tools = [
    {
        "type": "tool_search",
        "execution": "client",
        "name": "search_tool_registry",
        "description": "Search the internal tool registry for functions.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The tool name or capability to look for.",
                },
                "namespace": {
                    "type": "string",
                    "description": "Namespace filter, such as 'billing'.",
                },
            },
            "required": ["query"],
        },
    }
]

# Turn 1: the model calls your search tool.
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Look up the billing history for user 123.",
    tools=tools,
)

for step in interaction.steps:
    if step.type == "function_call" and step.name == "search_tool_registry":
        # Run your own retrieval and return complete function declarations.
        matches = [
            {
                "type": "function",
                "name": "get_billing_history",
                "description": "Retrieve billing history for a user.",
                "parameters": {
                    "type": "object",
                    "properties": {"user_id": {"type": "integer"}},
                    "required": ["user_id"],
                },
            }
        ]

        # Turn 2: return the matching schemas.
        followup = client.interactions.create(
            model="gemini-4-hydrogen",
            previous_interaction_id=interaction.id,
            tools=tools,
            input=[
                {
                    "type": "function_result",
                    "name": step.name,
                    "call_id": step.id,
                    "result": matches,
                }
            ],
        )

        # Turn 3: the model calls the discovered tool.
        for followup_step in followup.steps:
            if followup_step.type == "function_call":
                print(followup_step.name, followup_step.arguments)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const tools = [
  {
    type: "tool_search",
    execution: "client",
    name: "search_tool_registry",
    description: "Search the internal tool registry for functions.",
    parameters: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "The tool name or capability to look for.",
        },
        namespace: {
          type: "string",
          description: "Namespace filter, such as 'billing'.",
        },
      },
      required: ["query"],
    },
  },
];

// Turn 1: the model calls your search tool.
const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Look up the billing history for user 123.",
  tools: tools,
});

for (const step of interaction.steps) {
  if (step.type === "function_call" && step.name === "search_tool_registry") {
    // Run your own retrieval and return complete function declarations.
    const matches = [
      {
        type: "function",
        name: "get_billing_history",
        description: "Retrieve billing history for a user.",
        parameters: {
          type: "object",
          properties: { user_id: { type: "integer" } },
          required: ["user_id"],
        },
      },
    ];

    // Turn 2: return the matching schemas.
    const followup = await ai.interactions.create({
      model: "gemini-4-hydrogen",
      previous_interaction_id: interaction.id,
      tools: tools,
      input: [
        {
          type: "function_result",
          name: step.name,
          call_id: step.id,
          result: matches,
        },
      ],
    });

    // Turn 3: the model calls the discovered tool.
    for (const followupStep of followup.steps) {
      if (followupStep.type === "function_call") {
        console.log(followupStep.name, followupStep.arguments);
      }
    }
  }
}
```

@tab REST

```bash
# Turn 1: declare a client-side tool search.
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Look up the billing history for user 123.",
    "tools": [
      {
        "type": "tool_search",
        "execution": "client",
        "name": "search_tool_registry",
        "description": "Search the internal tool registry for functions.",
        "parameters": {
          "type": "object",
          "properties": {
            "query": {"type": "string"},
            "namespace": {"type": "string"}
          },
          "required": ["query"]
        }
      }
    ]
  }'

# Turn 2: return the matching schemas in function_result.
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "previous_interaction_id": "INTERACTION_ID",
    "tools": [
      {
        "type": "tool_search",
        "execution": "client",
        "name": "search_tool_registry",
        "description": "Search the internal tool registry for functions.",
        "parameters": {
          "type": "object",
          "properties": {
            "query": {"type": "string"},
            "namespace": {"type": "string"}
          },
          "required": ["query"]
        }
      }
    ],
    "input": [
      {
        "type": "function_result",
        "name": "search_tool_registry",
        "call_id": "CALL_ID",
        "result": [
          {
            "type": "function",
            "name": "get_billing_history",
            "description": "Retrieve billing history for a user.",
            "parameters": {
              "type": "object",
              "properties": {"user_id": {"type": "integer"}},
              "required": ["user_id"]
            }
          }
        ]
      }
    ]
  }'
```

:::


## 暂缓远程 MCP 服务器

在 `mcp_server` 条目上设置 `defer_loading: true`，并配合服务端的
`tool_search`，即可暂缓该服务器暴露的所有工具：

```json
{
  "type": "mcp_server",
  "name": "weather_service",
  "url": "https://gemini-api-demos.uc.r.appspot.com/mcp",
  "defer_loading": true
}
```

当模型检索并调用一个暂缓的 MCP 工具时，API 会在远程服务器上执行它，
并在同一响应中返回 `mcp_server_tool_call` 和
`mcp_server_tool_result` 步骤。连接设置请参阅
[远程 MCP](/docs/function-calling#mcp)。

## 配置选项

每个请求只能包含一个 `tool_search` 条目。完整字段 schema 请参阅
[Interactions API 参考](/api-reference/interactions-api/create-interaction)。


| 字段 | 适用范围 | 行为 |
| --- | --- | --- |
| `execution` | `tool_search` | `"server"`（默认）或 `"client"`。 |
| `name`、`description`、`parameters` | 客户端 `tool_search` | 当 `execution: "client"` 时必填（`parameters` 可选）。不要在服务端 `tool_search` 上设置这些字段。 |
| `defer_loading` | `function`、`mcp_server` | 在检索到之前暂不提供完整的参数 schema。需要服务端 `tool_search`。 |
| `short_description` | 暂缓的 `function` | 可选的精简摘要，在检索期间代替完整 `description` 展示给模型。仅在 `defer_loading: true` 时有效。 |


当某个函数的 `description` 很长、会让暂缓工具列表变得臃肿时，
可以使用 `short_description`：

```json
{
  "type": "function",
  "name": "convert_currency",
  "description": "Convert an amount between currencies using live mid-market rates, with optional rounding and historical date lookup.",
  "short_description": "Convert an amount between currencies.",
  "defer_loading": true,
  "parameters": { ... }
}
```

## 多轮对话

当你通过 `previous_interaction_id` 串联多轮时，API 会存储先前的
步骤，包括 `tool_search_call` 和 `tool_search_result`。

### 每次请求都发送完整的 `tools` 数组

API 不会跨轮持久化工具声明。请在每次
请求中传入完整的 `tools` 数组（包括 `tool_search`、暂缓的工具和已加载的工具），
包括返回 `function_result` 的后续轮次：


:::tabs

@tab Python

```python
fc_step = next(s for s in interaction.steps if s.type == "function_call")

followup = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=interaction.id,
    tools=tools,
    input=[
        {
            "type": "function_result",
            "name": fc_step.name,
            "call_id": fc_step.id,
            "result": [{"type": "text", "text": '{"amount": 92.4, "currency": "EUR"}'}],
        }
    ],
)

print(followup.output_text)
```

@tab JavaScript

```javascript
const fcStep = interaction.steps.find((s) => s.type === "function_call");

const followup = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  previous_interaction_id: interaction.id,
  tools: tools,
  input: [
    {
      type: "function_result",
      name: fcStep.name,
      call_id: fcStep.id,
      result: [{ type: "text", text: '{"amount": 92.4, "currency": "EUR"}' }],
    },
  ],
});

console.log(followup.output_text);
```

:::


### 无状态对话

如果你用 `store=false` 自己管理历史（参见
[无状态函数调用](/docs/function-calling#stateless-function-calling)），
请把响应中每个由模型生成的步骤原样追加到你的历史中：

*   在 `function_call` 步骤之前，按原始顺序保留
    `tool_search_call` 和 `tool_search_result` 两个步骤。
*   保留 `tool_search_call`、`tool_search_result`、
    `thought` 和 `function_call` 步骤上的 `signature` 字段。
*   使用支持 `tool_search_call` 和
    `tool_search_result` 步骤的 SDK 版本，以免序列化时丢弃它们。

省略 `tool_search_call`，或从任何步骤中剥离 `signature`，在回传
`function_result` 时会返回 `400` 错误。省略 `tool_search_result`
不会报错，但会把已加载的 schema 从上下文中丢弃。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

tools = [
    {"type": "tool_search"},
    {
        "type": "function",
        "name": "convert_currency",
        "description": "Convert an amount from one currency to another.",
        "defer_loading": True,
        "parameters": {
            "type": "object",
            "properties": {
                "amount": {"type": "number"},
                "from_currency": {"type": "string"},
                "to_currency": {"type": "string"},
            },
            "required": ["amount", "from_currency", "to_currency"],
        },
    },
]

history = [
    {
        "type": "user_input",
        "content": [{"type": "text", "text": "Convert 100 USD to EUR."}],
    }
]

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    store=False,
    input=history,
    tools=tools,
)

for step in interaction.steps:
    history.append(step.model_dump())

fc_step = next(s for s in interaction.steps if s.type == "function_call")
history.append({
    "type": "function_result",
    "name": fc_step.name,
    "call_id": fc_step.id,
    "result": [{"type": "text", "text": '{"amount": 92.4, "currency": "EUR"}'}],
})

final_interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    store=False,
    input=history,
    tools=tools,
)

print(final_interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const tools = [
  { type: "tool_search" },
  {
    type: "function",
    name: "convert_currency",
    description: "Convert an amount from one currency to another.",
    defer_loading: true,
    parameters: {
      type: "object",
      properties: {
        amount: { type: "number" },
        from_currency: { type: "string" },
        to_currency: { type: "string" },
      },
      required: ["amount", "from_currency", "to_currency"],
    },
  },
];

const history = [
  {
    type: "user_input",
    content: [{ type: "text", text: "Convert 100 USD to EUR." }],
  },
];

const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  store: false,
  input: history,
  tools: tools,
});

history.push(...interaction.steps);

const fcStep = interaction.steps.find((s) => s.type === "function_call");
history.push({
  type: "function_result",
  name: fcStep.name,
  call_id: fcStep.id,
  result: [{ type: "text", text: '{"amount": 92.4, "currency": "EUR"}' }],
});

const finalInteraction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  store: false,
  input: history,
  tools: tools,
});

console.log(finalInteraction.output_text);
```

:::


## 定价与 token 用量

工具检索没有单独的收费。所有 token 都按你所调用模型的标准
输入、缓存和输出费率计费（参见
[定价](/docs/pricing)）。

*   暂缓的工具只会把它们的名称和 `short_description`（或 `description` 的第一句）
   加入 `total_input_tokens`。参数 schema 在加载前不计费。
*   每次服务端搜索都会在请求内部触发一次额外的模型调用，
   其上下文为完整上下文加上已加载的 schema。这些提示词 token 会报告在
   `total_tool_use_tokens` 中，并按输入费率计费。
*   检索到的 schema 会内联追加到对话中，而不是修改
   提示词前缀，因此只要你的前缀达到模型的最小可缓存大小，
   [隐式缓存](/docs/caching)就会继续生效。暂缓工具
   也会缩小你的提示词，这可能使中等规模的提示词低于该最小
   大小。

当你拥有大型工具库、而每次请求只使用少数工具时，工具检索可以节省 token。
对于小型工具库或每轮都需要搜索的超长上下文，静态加载可能成本更低。

## 支持的模型

工具检索在以下模型上受支持：

*   [`gemini-4-carbon`](/docs/models/gemini-4-carbon)
*   [`gemini-4-neon`](/docs/models/gemini-4-neon)
*   [`gemini-4-hydrogen`](/docs/models/gemini-4-hydrogen)
*   [`gemini-4-argon`](/docs/models/gemini-4-argon)
*   [`gemini-3.8-flash`](/docs/models/gemini-3.8-flash)
*   [`gemini-3.6-flash`](/docs/models/gemini-3.6-flash)

## 常见错误


| 错误 | 原因 | 解决办法 |
| --- | --- | --- |
| `tool_search tool must be specified when using defer_loading.` 或 `When defer_loading is set on a FunctionDeclaration, a Tool with tool_search must also be provided in the request.` | 某个工具设置了 `defer_loading: true`，但请求中没有服务端 `tool_search`（例如使用了 `execution: "client"`，或在后续轮次中省略了 `tool_search`）。 | 在每次请求的 `tools` 中包含 `{"type": "tool_search"}`，或移除 `defer_loading`。 |
| `Server side tool call context must be circulated when using deferred loading functions.` | 在无状态请求中省略了 `tool_search_call` 步骤，或模型按名称调用了暂缓工具而没有先搜索。 | 原样重放所有 `tool_search_call` 和 `tool_search_result` 步骤，并且不要在系统指令中提及被暂缓的工具名称。 |
| `Tool call part is missing thought_signature.` 或 `Function call is missing a thought_signature in functionCall parts.` | 重放的 `tool_search_call`、`tool_search_result`、`thought` 或 `function_call` 步骤缺少其 `signature` 字段。 | 将响应步骤原样追加到历史中，保持 `signature` 完整。 |
| `deferred loading is not supported for this model` | 目标模型不支持工具检索。 | 使用[支持的模型](/docs/tool-retrieval#supported-models)之一。 |


完整的 API 错误码列表请参阅 [API 错误](/docs/api-errors)。

## 最佳实践

*   让最常用的工具保持加载。对大多数轮次都会用到的核心
   工具不设置 `defer_loading`，只暂缓长尾工具。
*   让按名称提及的工具保持加载。不要暂缓在系统指令或工具输出中
   按名称出现的工具，否则模型可能在没有先搜索的情况下调用它们。
*   为暂缓的工具发送完整的参数 schema。未加载的 schema
   不计费，但省略 `parameters` 会使模型在检索后无法调用该工具。
*   为相似的工具名称加上服务前缀（例如 `billing_get_customer`
    和 `crm_get_customer`），并在
   `short_description` 开头点明所属服务。
*   在客户端检索中，在 `description` 中列出可搜索的命名空间，
   以对象（而不是 JSON 字符串）形式返回函数声明，并在
   搜索无匹配时返回一条列出可用类别的简短提示。
*   在每次响应中都检查 `interaction.steps` 中的 `function_call` 步骤，
   而不要只看 `interaction.status`，因为返回 `function_call` 时
   `status` 并不总是 `requires_action`。

## 局限

*   仅在 Interactions API（`v1beta`）上受支持。`generateContent` 不支持
   工具检索。
*   服务端检索和客户端检索不能在同一
   请求中组合使用。
*   `defer_loading` 仅适用于服务端检索。
*   当模型需要多个工具时，它可能在一轮中发起多次搜索调用。
*   已加载的工具会在对话余下部分保留在上下文中，且无法
   卸载。
*   如果搜索查询未匹配任何暂缓工具，会返回文本响应，
   而不是结构化错误。

## 后续步骤

*   在[函数调用](/docs/function-calling)指南中学习基础知识。
*   使用
   [多工具使用](/docs/function-calling#native-tools)把工具检索与内置工具结合。
*   浏览所有[工具](/docs/tools)。
*   用[上下文缓存](/docs/caching)减少重复的输入成本。
