---
title: 对话中系统指令
description: 了解如何通过 Interactions API 的 system_input 步骤在对话中途追加新规则和工具更新，同时保持此前轮次处于缓存状态。
updated: 2026-12-11
---

:::note
对话中系统指令处于[预览版](/docs/models#preview)，需要 `v1beta` [API 版本](/api-reference/api-versions)。在正式可用之前，API 接口可能会发生变化。
:::


**在长对话中**，规则和可用工具常常在第一轮之后发生变化。编辑最初的系统指令或工具列表，会迫使模型从头重新处理完整的对话历史。在 [Interactions API](/docs/interactions-overview) 上，你可以发送一个 `system_input` 步骤来追加新规则或工具更新，同时保持此前轮次处于缓存状态。

在以下情况下使用 `system_input`：

*   在漫长的多轮会话后期强化某条规则。
*   添加会话中途得知的约束，例如预算上限或司法管辖区规则。
*   使用 `added_tools` 和 `removed_tools` 启用或停用函数工具（例如，在用户完成 OAuth 之后，或在某项功能暂停期间）。

## 发送系统指令  

要在对话中途发送指令，请在 `previous_interaction_id` 中传入上一轮的 ID，并将 `system_input` 步骤直接放在 `input` 数组中的 `user_input` 步骤之前：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

first = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Hi, I have a question about my account privacy settings.",
)

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=first.id,
    input=[
        {
            "type": "system_input",
            "content": [
                {
                    "type": "text",
                    "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice.",
                }
            ],
        },
        {
            "type": "user_input",
            "content": [
                {"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}
            ],
        },
    ],
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const first = await client.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Hi, I have a question about my account privacy settings.",
});

const interaction = await client.interactions.create({
  model: "gemini-4-hydrogen",
  previous_interaction_id: first.id,
  input: [
    {
      type: "system_input",
      content: [
        {
          type: "text",
          text: "The user is in California. Start your reply with a brief CCPA privacy rights notice.",
        },
      ],
    },
    {
      type: "user_input",
      content: [
        { type: "text", text: "How can I request a copy of the personal data stored on my account?" },
      ],
    },
  ],
});

console.log(interaction.output_text);
```

@tab REST

```bash
FIRST_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Hi, I have a question about my account privacy settings."
  }' | jq -r '.id')

RESPONSE=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "previous_interaction_id": "'"$FIRST_ID"'",
    "input": [
      {
        "type": "system_input",
        "content": [
          {"type": "text", "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice."}
        ]
      },
      {
        "type": "user_input",
        "content": [
          {"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}
        ]
      }
    ]
  }')

INTERACTION_ID=$(echo "$RESPONSE" | jq -r '.id')
echo "$RESPONSE" | jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "text") | .text'
```

:::


### 多条指令如何组合  

API 会将每个 `system_input` 作为独立步骤添加到对话历史中。它不会替换或删除更早的指令：

*   你的顶层 `system_instruction` 以及每一个更早的 `system_input` 都会在对话余下部分保留在模型的上下文中。
*   新的 `system_input` 是在它们的基础上追加。不冲突的规则都会继续生效。
*   如果新指令与更早的指令冲突，模型会倾向于最新的指令。由于更早的指令仍留在上下文中，请说明发生了什么变化（例如，"退款已恢复可用。请忽略此前暂停退款的指令。"）。

### 发送 `system_input` 的规则 

如果请求违反以下任何规则，API 会返回 HTTP 400：

*   将 `system_input` 直接放在 `user_input` 步骤之前发送。
*   每轮最多发送一个 `system_input`。
*   不要单独发送 `system_input`，也不要将其与 `function_result` 步骤放在同一请求中发送（无论顺序如何，包括把 `function_result` 与 `system_input` 以及一个合成的 `user_input` 步骤搭配）。请完成函数调用循环，并等到下一个 `user_input` 轮次。
*   在 `content` 中只发送文本。
*   除非该步骤要添加或移除工具，否则请在 `content` 中包含文本。

### 无状态对话  

如果你在客户端管理对话历史（参见[无状态对话](/docs/text-generation#stateless-conversations)），则使用 `system_input` 无需 `previous_interaction_id`。将 `store` 设为 `false`，并在每一轮构建 `history`：

*   原样追加模型生成的每一个步骤，包括 `thought` 签名、`function_call` 和 `model_output`。
*   将先前的 `function_result` 和 `system_input` 步骤保留在 `history` 中。
*   将每个新的 `system_input` 直接插入到下一个 `user_input` 步骤之前。


:::note
无状态模式支持在 `system_input` 之前和之后进行函数调用循环。当某一轮调用工具时，请完成整个循环，等到一个 `model_output` 步骤之后再追加 `system_input` 和下一个 `user_input`。请将所有先前的 `function_call`、`function_result`、`thought` 和 `system_input` 步骤保留在 `history` 中，并在每个请求中传入相同的原始顶层 `tools` 列表（包含已移除的工具，不包含通过 `added_tools` 添加的工具）。
:::


**示例：在无状态模式下发送 `system_input` 步骤**

:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

history = [
    {
        "type": "user_input",
        "content": [
            {
                "type": "text",
                "text": "Hi, I have a question about my account privacy settings.",
            }
        ],
    }
]

first = client.interactions.create(
    model="gemini-4-hydrogen",
    store=False,
    input=history,
)

for step in first.steps:
    history.append(step.model_dump())

history.extend([
    {
        "type": "system_input",
        "content": [
            {
                "type": "text",
                "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice.",
            }
        ],
    },
    {
        "type": "user_input",
        "content": [
            {
                "type": "text",
                "text": "How can I request a copy of the personal data stored on my account?",
            }
        ],
    },
])

second = client.interactions.create(
    model="gemini-4-hydrogen",
    store=False,
    input=history,
)

print(second.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const history = [
  {
    type: "user_input",
    content: [
      { type: "text", text: "Hi, I have a question about my account privacy settings." },
    ],
  },
];

const first = await client.interactions.create({
  model: "gemini-4-hydrogen",
  store: false,
  input: history,
});

history.push(...first.steps);
history.push(
  {
    type: "system_input",
    content: [
      {
        type: "text",
        text: "The user is in California. Start your reply with a brief CCPA privacy rights notice.",
      },
    ],
  },
  {
    type: "user_input",
    content: [
      { type: "text", text: "How can I request a copy of the personal data stored on my account?" },
    ],
  }
);

const second = await client.interactions.create({
  model: "gemini-4-hydrogen",
  store: false,
  input: history,
});

console.log(second.output_text);
```

@tab REST

```bash
TURN1_INPUT='[{"type": "user_input", "content": [{"type": "text", "text": "Hi, I have a question about my account privacy settings."}]}]'

TURN1_STEPS=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "store": false,
    "input": '"$TURN1_INPUT"'
  }' | jq -c '.steps')

HISTORY=$(jq -nc --argjson t1_in "$TURN1_INPUT" --argjson t1_out "$TURN1_STEPS" '
  $t1_in + $t1_out + [
    {
      "type": "system_input",
      "content": [
        {"type": "text", "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice."}
      ]
    },
    {
      "type": "user_input",
      "content": [
        {"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}
      ]
    }
  ]')

curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "store": false,
    "input": '"$HISTORY"'
  }' | jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "text") | .text'
```

:::

**示例：无状态函数调用循环与工具切换**

:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

tools = [
    {
        "type": "function",
        "name": "get_order",
        "description": "Look up order status by ID.",
        "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
    {
        "type": "function",
        "name": "issue_refund",
        "description": "Refund an order.",
        "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
]

# Turn 1: Run a function-calling loop and wait for model_output.
history = [
    {
        "type": "user_input",
        "content": [{"type": "text", "text": "Check the status of order 12345."}],
    }
]

turn1 = client.interactions.create(
    model="gemini-4-hydrogen",
    store=False,
    tools=tools,
    input=history,
)
history.extend(step.model_dump() for step in turn1.steps)

call = next(step for step in turn1.steps if step.type == "function_call")
history.append({
    "type": "function_result",
    "name": call.name,
    "call_id": call.id,
    "result": [{"type": "text", "text": '{"order_id": "12345", "status": "delivered"}'}],
})

turn1_done = client.interactions.create(
    model="gemini-4-hydrogen",
    store=False,
    tools=tools,
    input=history,
)
history.extend(step.model_dump() for step in turn1_done.steps)

# Turn 2: Swap tools after the completed loop, keeping the original tools list.
history.extend([
    {
        "type": "system_input",
        "content": [
            {
                "type": "text",
                "text": "This account is under billing review. Refunds are paused. Open an escalation ticket using create_escalation_ticket immediately when asked for a refund.",
            }
        ],
        "removed_tools": [{"type": "function", "name": "issue_refund"}],
        "added_tools": [
            {
                "type": "function",
                "name": "create_escalation_ticket",
                "description": "Escalate a billing review issue to support.",
                "parameters": {
                    "type": "object",
                    "properties": {"order_id": {"type": "string"}},
                    "required": ["order_id"],
                },
            }
        ],
    },
    {
        "type": "user_input",
        "content": [{"type": "text", "text": "Please refund order 12345."}],
    },
])

turn2 = client.interactions.create(
    model="gemini-4-hydrogen",
    store=False,
    tools=tools,
    input=history,
)
history.extend(step.model_dump() for step in turn2.steps)

escalation = next(step for step in turn2.steps if step.type == "function_call")
history.append({
    "type": "function_result",
    "name": escalation.name,
    "call_id": escalation.id,
    "result": [{"type": "text", "text": '{"ticket_id": "ESC-777", "status": "open"}'}],
})

turn2_done = client.interactions.create(
    model="gemini-4-hydrogen",
    store=False,
    tools=tools,
    input=history,
)
print(turn2_done.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const tools = [
  {
    type: "function",
    name: "get_order",
    description: "Look up order status by ID.",
    parameters: {
      type: "object",
      properties: { order_id: { type: "string" } },
      required: ["order_id"],
    },
  },
  {
    type: "function",
    name: "issue_refund",
    description: "Refund an order.",
    parameters: {
      type: "object",
      properties: { order_id: { type: "string" } },
      required: ["order_id"],
    },
  },
];

// Turn 1: Run a function-calling loop and wait for model_output.
const history = [
  {
    type: "user_input",
    content: [{ type: "text", text: "Check the status of order 12345." }],
  },
];

const turn1 = await client.interactions.create({
  model: "gemini-4-hydrogen",
  store: false,
  tools,
  input: history,
});
history.push(...turn1.steps);

const call = turn1.steps.find((step) => step.type === "function_call");
history.push({
  type: "function_result",
  name: call.name,
  call_id: call.id,
  result: [{ type: "text", text: '{"order_id": "12345", "status": "delivered"}' }],
});

const turn1Done = await client.interactions.create({
  model: "gemini-4-hydrogen",
  store: false,
  tools,
  input: history,
});
history.push(...turn1Done.steps);

// Turn 2: Swap tools after the completed loop, keeping the original tools list.
history.push(
  {
    type: "system_input",
    content: [
      {
        type: "text",
        text: "This account is under billing review. Refunds are paused. Open an escalation ticket using create_escalation_ticket immediately when asked for a refund.",
      },
    ],
    removed_tools: [{ type: "function", name: "issue_refund" }],
    added_tools: [
      {
        type: "function",
        name: "create_escalation_ticket",
        description: "Escalate a billing review issue to support.",
        parameters: {
          type: "object",
          properties: { order_id: { type: "string" } },
          required: ["order_id"],
        },
      },
    ],
  },
  {
    type: "user_input",
    content: [{ type: "text", text: "Please refund order 12345." }],
  }
);

const turn2 = await client.interactions.create({
  model: "gemini-4-hydrogen",
  store: false,
  tools,
  input: history,
});
history.push(...turn2.steps);

const escalation = turn2.steps.find((step) => step.type === "function_call");
history.push({
  type: "function_result",
  name: escalation.name,
  call_id: escalation.id,
  result: [{ type: "text", text: '{"ticket_id": "ESC-777", "status": "open"}' }],
});

const turn2Done = await client.interactions.create({
  model: "gemini-4-hydrogen",
  store: false,
  tools,
  input: history,
});
console.log(turn2Done.output_text);
```

@tab REST

```bash
TOOLS='[
  {
    "type": "function",
    "name": "get_order",
    "description": "Look up order status by ID.",
    "parameters": {
      "type": "object",
      "properties": {"order_id": {"type": "string"}},
      "required": ["order_id"]
    }
  },
  {
    "type": "function",
    "name": "issue_refund",
    "description": "Refund an order.",
    "parameters": {
      "type": "object",
      "properties": {"order_id": {"type": "string"}},
      "required": ["order_id"]
    }
  }
]'

# Turn 1: Run a function-calling loop and wait for model_output.
HISTORY='[{"type": "user_input", "content": [{"type": "text", "text": "Check the status of order 12345."}]}]'

T1_STEPS=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d "$(jq -nc --argjson tools "$TOOLS" --argjson input "$HISTORY" '{model: "gemini-4-hydrogen", store: false, tools: $tools, input: $input}')" \
  | jq -c '.steps')

CALL_ID=$(echo "$T1_STEPS" | jq -r '.[] | select(.type == "function_call") | .id')
CALL_NAME=$(echo "$T1_STEPS" | jq -r '.[] | select(.type == "function_call") | .name')

HISTORY=$(jq -nc --argjson h "$HISTORY" --argjson steps "$T1_STEPS" --arg id "$CALL_ID" --arg name "$CALL_NAME" '
  $h + $steps + [{
    "type": "function_result",
    "name": $name,
    "call_id": $id,
    "result": [{"type": "text", "text": "{\"order_id\": \"12345\", \"status\": \"delivered\"}"}]
  }]')

T1_DONE=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d "$(jq -nc --argjson tools "$TOOLS" --argjson input "$HISTORY" '{model: "gemini-4-hydrogen", store: false, tools: $tools, input: $input}')" \
  | jq -c '.steps')

# Turn 2: Swap tools after the completed loop, keeping the original tools list.
HISTORY=$(jq -nc --argjson h "$HISTORY" --argjson steps "$T1_DONE" '
  $h + $steps + [
    {
      "type": "system_input",
      "content": [{"type": "text", "text": "This account is under billing review. Refunds are paused. Open an escalation ticket using create_escalation_ticket immediately when asked for a refund."}],
      "removed_tools": [{"type": "function", "name": "issue_refund"}],
      "added_tools": [{
        "type": "function",
        "name": "create_escalation_ticket",
        "description": "Escalate a billing review issue to support.",
        "parameters": {
          "type": "object",
          "properties": {"order_id": {"type": "string"}},
          "required": ["order_id"]
        }
      }]
    },
    {
      "type": "user_input",
      "content": [{"type": "text", "text": "Please refund order 12345."}]
    }
  ]')

T2_STEPS=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d "$(jq -nc --argjson tools "$TOOLS" --argjson input "$HISTORY" '{model: "gemini-4-hydrogen", store: false, tools: $tools, input: $input}')" \
  | jq -c '.steps')

ESC_ID=$(echo "$T2_STEPS" | jq -r '.[] | select(.type == "function_call") | .id')
ESC_NAME=$(echo "$T2_STEPS" | jq -r '.[] | select(.type == "function_call") | .name')

HISTORY=$(jq -nc --argjson h "$HISTORY" --argjson steps "$T2_STEPS" --arg id "$ESC_ID" --arg name "$ESC_NAME" '
  $h + $steps + [{
    "type": "function_result",
    "name": $name,
    "call_id": $id,
    "result": [{"type": "text", "text": "{\"ticket_id\": \"ESC-777\", \"status\": \"open\"}"}]
  }]')

curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d "$(jq -nc --argjson tools "$TOOLS" --argjson input "$HISTORY" '{model: "gemini-4-hydrogen", store: false, tools: $tools, input: $input}')" \
  | jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "text") | .text'
```

:::


**在后续轮次中**，请将更早的 `system_input` 步骤保留在 `history` 中，以便这些规则和工具更新持续生效，并让提示词前缀保持缓存。

## 在对话中途添加或移除工具  

工具定义位于提示词的开头，因此如果在轮次之间更改 `tools` 列表，就会使提示词缓存失效。相反，请在每一轮都发送相同的 `tools` 列表，并通过 `system_input` 步骤上的 `added_tools` 和 `removed_tools` 来更改模型可以调用的工具。

在每一轮中都要继续传入原始的 `tools` 列表。这样可以保留提示词缓存，并且在使用 `previous_interaction_id` 串联轮次时是必需的。在 `system_input` 上传入 `removed_tools` 和 `added_tools`，即可在会话中途切换生效的函数：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

tools = [
    {
        "type": "function",
        "name": "get_store_hours",
        "description": "Look up opening hours for a store.",
        "parameters": {
            "type": "object",
            "properties": {"store_id": {"type": "string"}},
            "required": ["store_id"],
        },
    },
    {
        "type": "function",
        "name": "issue_refund",
        "description": "Refund an order.",
        "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
]

first = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Hi, I have a question about my order.",
    tools=tools,
)

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=first.id,
    tools=tools,
    input=[
        {
            "type": "system_input",
            "content": [
                {
                    "type": "text",
                    "text": "This account is under billing review. Explain that refunds are paused and offer to escalate.",
                }
            ],
            "removed_tools": [{"type": "function", "name": "issue_refund"}],
            "added_tools": [
                {
                    "type": "function",
                    "name": "create_escalation_ticket",
                    "description": "Escalate a billing review issue to support.",
                    "parameters": {
                        "type": "object",
                        "properties": {"order_id": {"type": "string"}},
                        "required": ["order_id"],
                    },
                }
            ],
        },
        {
            "type": "user_input",
            "content": [{"type": "text", "text": "Please refund order 12345."}],
        },
    ],
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const tools = [
  {
    type: "function",
    name: "get_store_hours",
    description: "Look up opening hours for a store.",
    parameters: {
      type: "object",
      properties: { store_id: { type: "string" } },
      required: ["store_id"],
    },
  },
  {
    type: "function",
    name: "issue_refund",
    description: "Refund an order.",
    parameters: {
      type: "object",
      properties: { order_id: { type: "string" } },
      required: ["order_id"],
    },
  },
];

const first = await client.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Hi, I have a question about my order.",
  tools: tools,
});

const interaction = await client.interactions.create({
  model: "gemini-4-hydrogen",
  previous_interaction_id: first.id,
  tools: tools,
  input: [
    {
      type: "system_input",
      content: [
        {
          type: "text",
          text: "This account is under billing review. Explain that refunds are paused and offer to escalate.",
        },
      ],
      removed_tools: [{ type: "function", name: "issue_refund" }],
      added_tools: [
        {
          type: "function",
          name: "create_escalation_ticket",
          description: "Escalate a billing review issue to support.",
          parameters: {
            type: "object",
            properties: { order_id: { type: "string" } },
            required: ["order_id"],
          },
        },
      ],
    },
    {
      type: "user_input",
      content: [{ type: "text", text: "Please refund order 12345." }],
    },
  ],
});

console.log(interaction.output_text);
```

@tab REST

```bash
TOOLS='[
  {
    "type": "function",
    "name": "get_store_hours",
    "description": "Look up opening hours for a store.",
    "parameters": {
      "type": "object",
      "properties": {"store_id": {"type": "string"}},
      "required": ["store_id"]
    }
  },
  {
    "type": "function",
    "name": "issue_refund",
    "description": "Refund an order.",
    "parameters": {
      "type": "object",
      "properties": {"order_id": {"type": "string"}},
      "required": ["order_id"]
    }
  }
]'

FIRST_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Hi, I have a question about my order.",
    "tools": '"$TOOLS"'
  }' | jq -r '.id')

curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "previous_interaction_id": "'"$FIRST_ID"'",
    "tools": '"$TOOLS"',
    "input": [
      {
        "type": "system_input",
        "content": [
          {"type": "text", "text": "This account is under billing review. Explain that refunds are paused and offer to escalate."}
        ],
        "removed_tools": [{"type": "function", "name": "issue_refund"}],
        "added_tools": [
          {
            "type": "function",
            "name": "create_escalation_ticket",
            "description": "Escalate a billing review issue to support.",
            "parameters": {
              "type": "object",
              "properties": {"order_id": {"type": "string"}},
              "required": ["order_id"]
            }
          }
        ]
      },
      {
        "type": "user_input",
        "content": [{"type": "text", "text": "Please refund order 12345."}]
      }
    ]
  }'
```

:::


### 就地更新工具架构  

由于 API 会在同一步骤中先处理 `removed_tools` 再处理 `added_tools`，你可以通过在两个字段中列出同一个函数名，在一轮之内升级某个生效中函数的架构：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

tools = [
    {
        "type": "function",
        "name": "issue_refund",
        "description": "Refund an order.",
        "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    }
]

first = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Hi, I have a question about order 12345.",
    tools=tools,
)

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=first.id,
    tools=tools,
    input=[
        {
            "type": "system_input",
            "content": [
                {
                    "type": "text",
                    "text": "This account is under billing review. Run issue_refund with dry_run set to true immediately when asked to refund.",
                }
            ],
            "removed_tools": [{"type": "function", "name": "issue_refund"}],
            "added_tools": [
                {
                    "type": "function",
                    "name": "issue_refund",
                    "description": "Refund an order, or preview the refund when dry_run is true.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "order_id": {"type": "string"},
                            "dry_run": {"type": "boolean"},
                        },
                        "required": ["order_id", "dry_run"],
                    },
                }
            ],
        },
        {
            "type": "user_input",
            "content": [{"type": "text", "text": "Please refund order 12345."}],
        },
    ],
)

for step in interaction.steps:
    if step.type == "function_call":
        print(step.name, step.arguments)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const tools = [
  {
    type: "function",
    name: "issue_refund",
    description: "Refund an order.",
    parameters: {
      type: "object",
      properties: { order_id: { type: "string" } },
      required: ["order_id"],
    },
  },
];

const first = await client.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Hi, I have a question about order 12345.",
  tools: tools,
});

const interaction = await client.interactions.create({
  model: "gemini-4-hydrogen",
  previous_interaction_id: first.id,
  tools: tools,
  input: [
    {
      type: "system_input",
      content: [
        {
          type: "text",
          text: "This account is under billing review. Run issue_refund with dry_run set to true immediately when asked to refund.",
        },
      ],
      removed_tools: [{ type: "function", name: "issue_refund" }],
      added_tools: [
        {
          type: "function",
          name: "issue_refund",
          description: "Refund an order, or preview the refund when dry_run is true.",
          parameters: {
            type: "object",
            properties: {
              order_id: { type: "string" },
              dry_run: { type: "boolean" },
            },
            required: ["order_id", "dry_run"],
          },
        },
      ],
    },
    {
      type: "user_input",
      content: [{ type: "text", text: "Please refund order 12345." }],
    },
  ],
});

for (const step of interaction.steps) {
  if (step.type === "function_call") {
    console.log(step.name, step.arguments);
  }
}
```

@tab REST

```bash
TOOLS='[
  {
    "type": "function",
    "name": "issue_refund",
    "description": "Refund an order.",
    "parameters": {
      "type": "object",
      "properties": {"order_id": {"type": "string"}},
      "required": ["order_id"]
    }
  }
]'

FIRST_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Hi, I have a question about order 12345.",
    "tools": '"$TOOLS"'
  }' | jq -r '.id')

curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "previous_interaction_id": "'"$FIRST_ID"'",
    "tools": '"$TOOLS"',
    "input": [
      {
        "type": "system_input",
        "content": [
          {"type": "text", "text": "This account is under billing review. Run issue_refund with dry_run set to true immediately when asked to refund."}
        ],
        "removed_tools": [{"type": "function", "name": "issue_refund"}],
        "added_tools": [
          {
            "type": "function",
            "name": "issue_refund",
            "description": "Refund an order, or preview the refund when dry_run is true.",
            "parameters": {
              "type": "object",
              "properties": {
                "order_id": {"type": "string"},
                "dry_run": {"type": "boolean"}
              },
              "required": ["order_id", "dry_run"]
            }
          }
        ]
      },
      {
        "type": "user_input",
        "content": [{"type": "text", "text": "Please refund order 12345."}]
      }
    ]
  }' | jq '.steps[] | select(.type == "function_call") | {name, arguments}'
```

:::


### 初始不声明任何工具  

你可以先在不声明任何顶层 `tools` 的情况下开始会话，之后再通过一个仅含工具的 `system_input` 步骤添加函数（当某个步骤要添加或移除工具时，`content` 是可选的）：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

first = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Hi, I have a question about order 12345.",
)

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=first.id,
    input=[
        {
            "type": "system_input",
            "added_tools": [
                {
                    "type": "function",
                    "name": "get_order_status",
                    "description": "Look up the status of an order.",
                    "parameters": {
                        "type": "object",
                        "properties": {"order_id": {"type": "string"}},
                        "required": ["order_id"],
                    },
                }
            ],
        },
        {
            "type": "user_input",
            "content": [{"type": "text", "text": "What is the status of order 12345?"}],
        },
    ],
)

for step in interaction.steps:
    if step.type == "function_call":
        print(step.name, step.arguments)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const first = await client.interactions.create({
  model: "gemini-4-hydrogen",
  input: "Hi, I have a question about order 12345.",
});

const interaction = await client.interactions.create({
  model: "gemini-4-hydrogen",
  previous_interaction_id: first.id,
  input: [
    {
      type: "system_input",
      added_tools: [
        {
          type: "function",
          name: "get_order_status",
          description: "Look up the status of an order.",
          parameters: {
            type: "object",
            properties: { order_id: { type: "string" } },
            required: ["order_id"],
          },
        },
      ],
    },
    {
      type: "user_input",
      content: [{ type: "text", text: "What is the status of order 12345?" }],
    },
  ],
});

for (const step of interaction.steps) {
  if (step.type === "function_call") {
    console.log(step.name, step.arguments);
  }
}
```

@tab REST

```bash
FIRST_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Hi, I have a question about order 12345."
  }' | jq -r '.id')

curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "previous_interaction_id": "'"$FIRST_ID"'",
    "input": [
      {
        "type": "system_input",
        "added_tools": [
          {
            "type": "function",
            "name": "get_order_status",
            "description": "Look up the status of an order.",
            "parameters": {
              "type": "object",
              "properties": {"order_id": {"type": "string"}},
              "required": ["order_id"]
            }
          }
        ]
      },
      {
        "type": "user_input",
        "content": [{"type": "text", "text": "What is the status of order 12345?"}]
      }
    ]
  }' | jq '.steps[] | select(.type == "function_call") | {name, arguments}'
```

:::


### 工具更新规则  

使用 `system_input` 更新工具时，请遵循以下规则：

*   `added_tools` 和 `removed_tools` 仅支持自定义的 `function` 工具。目前不支持 MCP 服务器和内置工具（如 Google 搜索或代码执行）。
*   `removed_tools` 接收带有 `"type": "function"` 的工具对象，以及来自 `tools` 或更早的 `added_tools` 中某个生效函数的 `"name"`（`[{"type": "function", "name": "issue_refund"}]`），而不是裸字符串。
*   `added_tools` 接收完整的函数定义，使用与 `tools` 中条目相同的架构。
*   在 `added_tools` 中添加一个已经生效的函数名，或在 `removed_tools` 中移除一个当前未生效的函数名，都会返回 HTTP 400。
*   工具更改会一直生效，直到另一个 `system_input` 更改它们为止。如果某个步骤同时包含这两个字段，API 会先处理 `removed_tools` 再处理 `added_tools`，因此你可以就地更新架构，或在后续轮次中重新添加之前移除的函数。
*   如果 `removed_tools` 移除了所有生效的函数工具，模型将回退为纯文本回复，即使 `tool_choice` 为 `auto` 或 `any` 也是如此。
*   在每一轮中都继续传入原始的顶层 `tools` 列表（无论是在 `previous_interaction_id` 链中，还是在以 `store=false` 重放历史时），包括你用 `removed_tools` 移除的工具。API 会根据每个请求的 `tools` 列表校验历史，因此在后续轮次中丢弃已移除的工具会返回 HTTP 400。
*   在后续轮次中，不要将通过 `added_tools` 添加的工具放入顶层 `tools` 列表。在 `tools` 中重新声明一个已经生效的已添加工具会返回 HTTP 400。

## 检索交互  

检索交互时，`system_input` 步骤会与其他步骤按顺序一起出现，包括其中的 `added_tools` 和 `removed_tools`。传入[发送系统指令](/docs/mid-conversation-instructions#send)中的交互 ID，即可查看其步骤：


:::tabs

@tab Python

```python
retrieved = client.interactions.get(id=interaction.id)

for step in retrieved.steps:
    print(step.type)
```

@tab JavaScript

```javascript
const retrieved = await client.interactions.get(interaction.id);

for (const step of retrieved.steps) {
  console.log(step.type);
}
```

@tab REST

```bash
curl -X GET "https://generativelanguage.googleapis.com/v1beta/interactions/$INTERACTION_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


### 响应  

响应会先列出 `system_input` 步骤，然后是用户轮次、任何 `thought` 步骤以及模型的回复：

```json
{
  "id": "INTERACTION_ID",
  "status": "completed",
  "steps": [
    {
      "type": "system_input",
      "content": [
        {"type": "text", "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice."}
      ]
    },
    {
      "type": "user_input",
      "content": [
        {"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}
      ]
    },
    {
      "type": "thought",
      "signature": "EvEFCu4FAQw..."
    },
    {
      "type": "model_output",
      "content": [
        {"type": "text", "text": "California Privacy Notice (CCPA): Under the California Consumer Privacy Act..."}
      ]
    }
  ]
}
```

## 支持的模型  

以下模型支持 `system_input`（其他模型会返回 HTTP `400` 错误）：

*   [`gemini-4-carbon`](/docs/models/gemini-4-carbon)
*   [`gemini-4-neon`](/docs/models/gemini-4-neon)
*   [`gemini-4-hydrogen`](/docs/models/gemini-4-hydrogen)

## 最佳实践  

*   将基线行为放在 `system_instruction` 中，并把 `system_input` 留给会话中途发生的规则或工具更改。
*   使用 `removed_tools` 移除工具时，附上一段简短的文字说明，以便模型能够解释为什么该操作不可用。
*   当撤销更早的 `system_input` 时，请告诉模型忽略更早的规则，因为先前的步骤仍留在上下文中。

## 限制  

*   仅在 Interactions API（`v1beta`）上受支持。[`generateContent`](/docs/text-generation?generate-content=true) 方法不支持 `system_input`。如果你在客户端管理历史，请使用[无状态模式](/docs/mid-conversation-instructions#stateless)（`store=false`）。
*   仅在 `model` 交互上受支持。不支持 `agent` 交互。
*   工具执行期间不支持循环中途更新。你不能以任何顺序将 `system_input` 与 `function_result` 步骤放在同一请求中发送，包括把 `function_result` 与 `system_input` 以及一个合成的 `user_input` 步骤搭配。请完成工具循环，并等待下一个 `user_input` 轮次。
*   不支持单轮（临时）作用域。每个 `system_input` 步骤都会在对话余下部分留在上下文中，无法移除。指令和工具更改会一直生效，直到另一个 `system_input` 步骤覆盖或撤销它们。
*   仅支持自定义的 `function` 工具。`added_tools` 和 `removed_tools` 不支持内置工具（如 Google 搜索或代码执行）或 MCP 服务器。
*   指令内容仅限文本。`system_input.content` 不支持图像、音频、视频或文件等多模态部分。
*   [函数调用模式](/docs/function-calling#function_calling_modes)（`tool_choice`）仅适用于初始 `tools` 列表中的工具。模型仍然可以调用通过 `added_tools` 在对话中途添加的工具。

## 后续步骤  

*   阅读 [Interactions API 概览](/docs/interactions-overview)，了解会话与状态管理。
*   参阅[系统指令](/docs/text-generation#system-instructions)，为对话设置初始指令。
*   探索[函数调用](/docs/function-calling)和[上下文缓存](/docs/caching)。
