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
