---
title: 上下文缓存
description: 隐式上下文缓存如何复用匹配的提示词前缀、降低缓存输入 token 的费用，以及相关的配置、度量与从显式缓存迁移的方法。
updated: 2026-12-11
---

AI 工作流经常在每次请求中发送相同的工具 schema、指令、文档或历史记录。隐式上下文缓存会复用匹配的提示词前缀，无需任何设置调用，也不收取存储费用。在 Gemini 4 模型上，缓存的输入 token 费用可降低 95%；在 Gemini 3 和 2.5 模型上最多可降低 90%。


:::note
Interactions API 和所有 Gemini 4 模型仅支持隐式缓存。如需在 Gemini 3 或 Gemini 2.5 模型上创建显式缓存，请使用 [GenerateContent API](/docs/caching?generate-content=true#explicit-caching)。
:::


**要确认**隐式缓存已启用并正在为你的输入 token 打折，请检查响应中的用量元数据。以下示例连续发送两个请求，针对同一份策略手册提出不同问题，该手册超过了 Gemini 4 的 4,096 token 下限。第一次调用会自动填充缓存。第二次调用复用共享前缀，并读取 `usage.total_cached_tokens` 来报告缓存命中率：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

# Build a shared prefix above the 4,096-token minimum for Gemini 4.
shared_manual = "\n".join(
    f"Policy {i}: Standard SLA response time is 4 hours for tier {i % 3 + 1} "
    "accounts. Escalate billing disputes above $5,000 to regional finance."
    for i in range(1, 351)
)

system_instruction = "Answer policy questions concisely using only the manual."

# First call populates the implicit cache.
client.interactions.create(
    model="gemini-4-neon",
    system_instruction=system_instruction,
    input=f"{shared_manual}\n\nQuestion: What is the SLA response time?",
)

# Second call reuses the identical prefix.
second = client.interactions.create(
    model="gemini-4-neon",
    system_instruction=system_instruction,
    input=f"{shared_manual}\n\nQuestion: Where do billing disputes above $5,000 go?",
)

cached = second.usage.total_cached_tokens or 0
total_in = second.usage.total_input_tokens or 1
print(f"Answer: {second.output_text}")
print(f"Cached tokens: {cached} / {total_in} ({cached / total_in:.1%})")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

// Build a shared prefix above the 4,096-token minimum for Gemini 4.
const sharedManual = Array.from(
  { length: 350 },
  (_, idx) =>
    `Policy ${idx + 1}: Standard SLA response time is 4 hours for tier ${(idx % 3) + 1} accounts. Escalate billing disputes above $5,000 to regional finance.`
).join("\n");

const systemInstruction = "Answer policy questions concisely using only the manual.";

async function main() {
  // First call populates the implicit cache.
  await ai.interactions.create({
    model: "gemini-4-neon",
    system_instruction: systemInstruction,
    input: `${sharedManual}\n\nQuestion: What is the SLA response time?`,
  });

  // Second call reuses the identical prefix.
  const second = await ai.interactions.create({
    model: "gemini-4-neon",
    system_instruction: systemInstruction,
    input: `${sharedManual}\n\nQuestion: Where do billing disputes above $5,000 go?`,
  });

  const cached = second.usage?.total_cached_tokens ?? 0;
  const totalIn = second.usage?.total_input_tokens ?? 0;
  const hitRate = totalIn > 0 ? ((cached / totalIn) * 100).toFixed(1) : "0.0";
  console.log("Answer:", second.output_text);
  console.log(`Cached tokens: ${cached} / ${totalIn} (${hitRate}%)`);
}

await main();
```

@tab REST

```bash
# Build a shared prefix above the 4,096-token minimum for Gemini 4.
SHARED_MANUAL=$(awk 'BEGIN {
  for (i = 1; i <= 350; i++) {
    printf "Policy %d: Standard SLA response time is 4 hours for tier %d accounts. Escalate billing disputes above $5,000 to regional finance.\n", i, (i % 3) + 1
  }
}')
SYSTEM_INSTRUCTION="Answer policy questions concisely using only the manual."
INPUT_1="${SHARED_MANUAL}"$'\n\n''Question: What is the SLA response time?'
INPUT_2="${SHARED_MANUAL}"$'\n\n''Question: Where do billing disputes above $5,000 go?'

# First call populates the implicit cache.
jq -n \
  --arg sys "$SYSTEM_INSTRUCTION" \
  --arg input "$INPUT_1" \
  '{model: "gemini-4-neon", system_instruction: $sys, input: $input}' \
| curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- > /dev/null

# Second call reuses the identical prefix.
RESPONSE=$(jq -n \
  --arg sys "$SYSTEM_INSTRUCTION" \
  --arg input "$INPUT_2" \
  '{model: "gemini-4-neon", system_instruction: $sys, input: $input}' \
| curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H "Content-Type: application/json" \
    -d @-)

echo "$RESPONSE" | jq '{
  cached_tokens: (.usage.total_cached_tokens // 0),
  total_input_tokens: (.usage.total_input_tokens // 0),
  hit_rate_pct: (if (.usage.total_input_tokens // 0) > 0 then (((.usage.total_cached_tokens // 0) / .usage.total_input_tokens) * 100 | round) else 0 end)
}'
```

:::


## 隐式缓存

隐式缓存在所有 Gemini 2.5 及更新模型上默认启用。当请求匹配到超过模型 token 下限的已缓存前缀时，API 会按缓存输入费率对这些 token 计费。你无需支付存储费用，也无需支付缓存写入附加费。

| 模型 | 最小输入 token 数 | 缓存折扣 | 存储费用 |
| :--- | :--- | :--- | :--- |
| Gemini 4 Neon（`gemini-4-neon`） | 4,096 | 95%（所有层级） | 无 |
| Gemini 4 Carbon（`gemini-4-carbon`） | 4,096 | 95%（所有层级） | 无 |
| Gemini 4 Hydrogen（`gemini-4-hydrogen`） | 4,096 | 95%（所有层级） | 无 |
| Gemini 4 Argon（`gemini-4-argon`） | 4,096 | 95%（所有层级） | 无 |
| Gemini 3.8 Flash（`gemini-3.8-flash`） | 4,096 | 90%（所有层级） | 无 |
| Gemini 3.6 Flash（`gemini-3.6-flash`） | 4,096 | 90%（所有层级） | 无 |
| Gemini 3.1 Pro Preview（`gemini-3.1-pro-preview`） | 4,096 | 90%（Standard、Priority），80%（Flex、Batch） | 无 |

Gemini 4、Gemini 3.8 Flash 和 Gemini 3.6 Flash 在 Standard、Flex、Batch 和 Priority 层级均享受完整折扣。在 Gemini 3.1 Pro Preview 上，90% 的折扣适用于 Standard 和 Priority 层级。在 Flex 和 Batch 层级上，Gemini 3.1 Pro Preview 按 Standard 的缓存费率对缓存命中计费（Flex 和 Batch 输入费用减免 80%）。有关各层级每百万 token 的费率，请参阅[定价](/docs/pricing)。

隐式缓存是机会性的，不保证保留窗口，也不保证节省费用。共享相同前缀（例如系统指令、工具定义和参考文档，后接不同的用户消息）的独立无状态请求可以在 Gemini 4 上共享同一条隐式缓存条目，而无需延长此前的一次完整请求。

隐式缓存条目始终隔离在你的项目内，在内存（RAM）中的尽力保留时间（TTL）最长可达 24 小时。服务器会根据容量和请求路由情况驱逐条目，因此预热请求或周期性保活请求并不能保证前缀持续处于缓存状态。请将共享前缀的请求在时间上集中发送。

在 Gemini 3 及更早的模型上，缓存前缀仅保留在 RAM 中。为提高缓存命中率，Gemini 4 模型可将被驱逐的前缀存储在加密的持久化存储（SSD）中，最长 12 小时。持久化存储不收取存储费用，来自 SSD 的缓存命中与内存命中享受相同的 95% [缓存输入折扣](/docs/pricing)。

持久化缓存数据使用 Google 默认加密，始终隔离在你的项目内（绝不会提供给其他项目），也绝不会用于在付费服务上训练模型。持久化存储不适用于已获批零数据留存（ZDR）例外的项目，这些项目仍然只使用内存（仅 RAM）缓存。详情请参阅[零数据留存](/docs/zdr#customer-data-retention-and-achieving-zero-data-retention)。


:::note
在 Interactions API 上，设置 `store=False` 可选择不进行服务器端对话存储，同时仍会使用隐式缓存，包括 Gemini 4 模型上的持久化存储。
:::


## 面向 Gemini 4 的提示词前缀工程

隐式缓存从第一个 token 开始匹配你经分词处理的请求。两个请求之间第一个不同的 token 会使其后的所有内容缓存失效。了解 Gemini 4 如何排列你的请求，可以让你把静态字段放在顶部、把易变字段放在末尾。

### Gemini 4 如何排列你的提示词

Gemini 4 按固定的四部分顺序自上而下序列化每个请求：

1. 模型配置和内置服务器工具。`thinking_level` 设置排在最前。通用结构化输出格式指令（当 `response_format` 启用 JSON 模式时）和内置服务器工具（`code_execution`、`google_search`、`url_context` 以及智能体视频理解）随后排列。JSON schema 本身会在第 4 步稍后注入。
2. 工具和函数声明，位于 `system_instruction` 之前。内置工具（`file_search`、`google_maps`、`computer_use`）排在最前。接下来是 `tool_search` 和所有延迟加载的工具（`defer_loading: true`，包括延迟加载的 MCP 服务器工具），按 `name` 字母顺序排序。你未延迟的自定义 `function` 声明按数组顺序紧随其后。未延迟的 MCP 服务器工具始终按服务器和工具顺序追加在所有自定义 `function` 声明之后，而不会按其 `tools` 数组位置插入。
3. 开发者 `system_instruction`。你的系统提示词位于所有工具声明之后。
4. 对话历史和用户 `input`。较早的轮次按从旧到新排列，包括上传的文件、模型思考、工具调用、工具结果和文本。就在最新用户轮次之前，服务器会注入你的 `response_format` JSON schema 以及任何接地上下文（时间和位置）。将它们放在那里，即使 schema 发生变化，也能让第 1 步到第 3 步以及更早的轮次保持缓存。

```none
Request prefix (top to bottom - first change breaks everything below it)
+--------------------------------------------------------------------------+
| 1. Model config and built-in server tools                                |
|    - thinking_level (first item, changing it busts 100% of the cache)    |
|    - Generic structured output format instructions (schema is in Step 4) |
|    - Built-in server tools (code_execution, google_search, url_context)  |
+--------------------------------------------------------------------------+
| 2. Tools and function declarations (serialized BEFORE system_instruction)|
|    - Built-in tools (file_search, google_maps, computer_use)             |
|    - tool_search + deferred tools (including MCP, sorted by name)        |
|    - Non-deferred custom function declarations (your array order)        |
|    - Non-deferred MCP server tools (appended after custom functions)     |
+--------------------------------------------------------------------------+
| 3. system_instruction                                                    |
|    - Static developer prompt (changing it busts turn history below)      |
+--------------------------------------------------------------------------+
| 4. Conversation history and user input                                   |
|    - Prior turns, oldest first (files, thoughts, tool calls/results)     |
|    - Injected response_format JSON schema (before latest user turn)      |
|    - Server-injected grounding context (before latest user turn)         |
|    - Latest user message (place volatile timestamps and IDs here)        |
+--------------------------------------------------------------------------+
```

由于 `tools` 先于 `system_instruction` 序列化，添加、删除或重新排列未延迟的工具会使 `system_instruction` 和整个对话历史失效。更改 `system_instruction` 会使其下方的对话历史失效，而工具前缀保持完整。

### 哪些改动会破坏缓存

大多数意外的缓存未命中都源于以下六种本可避免的请求变更之一：

| 破坏缓存的模式 | 会被置为无效的内容 | 修复方法 |
| :--- | :--- | :--- |
| 会话中途更改 `thinking_level` | 100% 的提示词前缀 | 每个会话保持一个 `thinking_level`，或将不同级别路由到不同的工作流。 |
| 修改或重新排列未延迟的 `tools` | 工具、`system_instruction` 和所有轮次 | 保持未延迟的 `tools` 数组固定且有序，或配合 `defer_loading: true` 使用[工具检索](/docs/caching#tool-retrieval)。 |
| 在 `system_instruction` 中放入时间戳、UUID 或会话 ID | `system_instruction` 和所有轮次 | 保持 `system_instruction` 静态，并将易变元数据放在最后一条用户消息中。 |
| 跨调用重新排列 JSON 键或文件数组 | 从第一个不同的键或文件开始的所有内容 | 按固定顺序对 JSON 键排序，并在查询之前保持上传文件的顺序一致。 |
| 在 `previous_interaction_id` 后续轮次中省略 `tools`、`system_instruction` 或 `generation_config` | 提示词前缀在每一轮都会变化 | 在每一轮都重新发送相同的 `tools`、`system_instruction` 和 `generation_config`。 |
| 在无状态模式下剥离 `thought` 或工具 `signature` 字段 | 破坏轮次重放并使前缀匹配失效 | 当 `store=False` 时，原样追加 `interaction.steps` 中的每个模型步骤。 |

### 构建利于缓存的请求

在请求之间保持 `thinking_level`、`tools`、`system_instruction` 和共享参考文本完全一致。将时间戳、请求 ID 和当前问题等易变字段放在 `input` 的最后一个内容块中：


:::tabs

@tab Python

```python
from datetime import datetime, timezone
import uuid
from google import genai

client = genai.Client()

# Keep tools, system_instruction, thinking_level, and reference text static.
tools = [
    {
        "type": "function",
        "name": "lookup_order",
        "description": "Fetch status and shipping details for a customer order.",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string"},
            },
            "required": ["order_id"],
        },
    }
]

system_instruction = (
    "You are a support assistant. Follow the handbook rules and call lookup_order "
    "when a customer asks about a specific order."
)

generation_config = {"thinking_level": "high"}

shared_handbook = "\n".join(
    f"Section {i}: Return window is 30 days for standard orders in region {i % 5 + 1}. "
    "Damaged shipments qualify for immediate replacement after order verification."
    for i in range(1, 351)
)


def ask_support(user_id: str, question: str):
    # Place volatile metadata at the end of input so the prefix stays stable.
    volatile_turn = (
        f"Request ID: {uuid.uuid4()}\n"
        f"Timestamp: {datetime.now(timezone.utc).isoformat()}\n"
        f"User ID: {user_id}\n"
        f"Question: {question}"
    )
    return client.interactions.create(
        model="gemini-4-neon",
        tools=tools,
        system_instruction=system_instruction,
        generation_config=generation_config,
        input=[
            {"type": "text", "text": shared_handbook},
            {"type": "text", "text": volatile_turn},
        ],
    )


ask_support("user_101", "What is the standard return window?")
second = ask_support("user_202", "Do damaged shipments get replaced?")

print("Second call cached tokens:", second.usage.total_cached_tokens or 0)
print("Second call answer:", second.output_text)
```

@tab JavaScript

```javascript
import crypto from "node:crypto";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

// Keep tools, system_instruction, thinking_level, and reference text static.
const tools = [
  {
    type: "function",
    name: "lookup_order",
    description: "Fetch status and shipping details for a customer order.",
    parameters: {
      type: "object",
      properties: {
        order_id: { type: "string" },
      },
      required: ["order_id"],
    },
  },
];

const systemInstruction =
  "You are a support assistant. Follow the handbook rules and call lookup_order when a customer asks about a specific order.";

const generationConfig = { thinking_level: "high" };

const sharedHandbook = Array.from(
  { length: 350 },
  (_, idx) =>
    `Section ${idx + 1}: Return window is 30 days for standard orders in region ${(idx % 5) + 1}. Damaged shipments qualify for immediate replacement after order verification.`
).join("\n");

async function askSupport(userId, question) {
  // Place volatile metadata at the end of input so the prefix stays stable.
  const volatileTurn = [
    `Request ID: ${crypto.randomUUID()}`,
    `Timestamp: ${new Date().toISOString()}`,
    `User ID: ${userId}`,
    `Question: ${question}`,
  ].join("\n");

  return ai.interactions.create({
    model: "gemini-4-neon",
    tools,
    system_instruction: systemInstruction,
    generation_config: generationConfig,
    input: [
      { type: "text", text: sharedHandbook },
      { type: "text", text: volatileTurn },
    ],
  });
}

async function main() {
  await askSupport("user_101", "What is the standard return window?");
  const second = await askSupport("user_202", "Do damaged shipments get replaced?");

  console.log("Second call cached tokens:", second.usage?.total_cached_tokens ?? 0);
  console.log("Second call answer:", second.output_text);
}

await main();
```

@tab REST

```bash
SHARED_HANDBOOK=$(awk 'BEGIN {
  for (i = 1; i <= 350; i++) {
    printf "Section %d: Return window is 30 days for standard orders in region %d. Damaged shipments qualify for immediate replacement after order verification.\n", i, (i % 5) + 1
  }
}')

send_request() {
  local user_id="$1"
  local question="$2"
  local ts
  ts=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
  local volatile_turn
  volatile_turn=$(printf "Timestamp: %s\nUser ID: %s\nQuestion: %s" "$ts" "$user_id" "$question")

  jq -n \
    --arg handbook "$SHARED_HANDBOOK" \
    --arg turn "$volatile_turn" \
    '{
      model: "gemini-4-neon",
      tools: [{
        type: "function",
        name: "lookup_order",
        description: "Fetch status and shipping details for a customer order.",
        parameters: {
          type: "object",
          properties: { order_id: { type: "string" } },
          required: ["order_id"]
        }
      }],
      system_instruction: "You are a support assistant. Follow the handbook rules and call lookup_order when a customer asks about a specific order.",
      generation_config: { thinking_level: "high" },
      input: [
        { type: "text", text: $handbook },
        { type: "text", text: $turn }
      ]
    }' \
  | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Content-Type: application/json" \
      -d @-
}

send_request "user_101" "What is the standard return window?" > /dev/null
SECOND=$(send_request "user_202" "Do damaged shipments get replaced?")
echo "$SECOND" | jq '{cached_tokens: (.usage.total_cached_tokens // 0), total_input_tokens: .usage.total_input_tokens}'
```

:::


## 多轮对话与智能体循环

长对话和多步智能体从隐式缓存中受益最大，因为每一轮都会追加到先前的历史记录中。多轮缓存命中率取决于每次后续轮次新增多少 token，以及有状态请求如何处理参数。

### Gemini 4 如何缓存后续轮次

在 Gemini 4 上，每个请求都会按标准输入费率重新计算末尾的 2,050 token 窗口。只有当新一轮至少新增 2,050 个 token 时，Gemini 才会缓存完整的先前请求。模型输出、思考 token、工具调用、工具结果和新的用户消息都计入该 2,050 token 阈值。

当一轮新增不足 2,050 个 token 时，缓存查找会回退。Gemini 会按标准输入费率重新处理上一轮最后 2,050 个 token。大多数智能体轮次通过思考和工具结果会超过 2,050 个 token，因此完整的先前轮次会保持缓存。

| 场景 | 第 1 轮的提示词前缀总量 | 第 2 轮前新增的 token | 第 2 轮缓存的 token | 第 2 轮按标准费率计费的 token |
| :--- | :--- | :--- | :--- | :--- |
| 简短聊天后续 | 10,000 | 400（简短回复和用户问题） | 7,950 | 2,450（第 1 轮最后 2,050 个加上 400 个新增） |
| 智能体工具调用轮次 | 10,000 | 3,200（思考、工具调用和工具结果） | 10,000 | 3,200（第 1 轮的 10,000 个全部缓存） |

### 有状态与无状态会话

隐式缓存在[有状态](/docs/text-generation#multi-turn-conversations)（`previous_interaction_id`）和[无状态](/docs/text-generation#stateless-conversations)（`store=False`）两种模式下均可工作。当服务器端存储符合你的隐私要求时，请使用 `previous_interaction_id`，因为服务器管理的状态可以防止客户端序列化偏差。

`previous_interaction_id` 参数仅持久化对话轮次，不会持久化 `tools`、`system_instruction` 或 `generation_config`。你必须在每个后续轮次重新发送相同的 `tools`、`system_instruction` 和 `generation_config` 值，否则提示词前缀会变化并破坏缓存。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

tools = [
    {
        "type": "function",
        "name": "get_account_tier",
        "description": "Return the support tier for an account ID.",
        "parameters": {
            "type": "object",
            "properties": {"account_id": {"type": "string"}},
            "required": ["account_id"],
        },
    }
]
system_instruction = "Answer account questions concisely using the policy handbook."
generation_config = {"thinking_level": "high"}

shared_handbook = "\n".join(
    f"Rule {i}: Enterprise accounts in group {i % 4 + 1} receive 24/7 phone support "
    "and quarterly architecture reviews."
    for i in range(1, 351)
)

# Turn 1 establishes the conversation and populates the cache.
turn1 = client.interactions.create(
    model="gemini-4-neon",
    tools=tools,
    system_instruction=system_instruction,
    generation_config=generation_config,
    input=f"{shared_handbook}\n\nWhat support perks do enterprise accounts receive?",
)

# Turn 2 chains via previous_interaction_id AND resends identical config.
turn2 = client.interactions.create(
    model="gemini-4-neon",
    previous_interaction_id=turn1.id,
    tools=tools,
    system_instruction=system_instruction,
    generation_config=generation_config,
    input="Do they also get quarterly architecture reviews?",
)

print("Turn 2 answer:", turn2.output_text)
print("Turn 2 cached tokens:", turn2.usage.total_cached_tokens or 0)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const tools = [
  {
    type: "function",
    name: "get_account_tier",
    description: "Return the support tier for an account ID.",
    parameters: {
      type: "object",
      properties: { account_id: { type: "string" } },
      required: ["account_id"],
    },
  },
];
const systemInstruction = "Answer account questions concisely using the policy handbook.";
const generationConfig = { thinking_level: "high" };

const sharedHandbook = Array.from(
  { length: 350 },
  (_, idx) =>
    `Rule ${idx + 1}: Enterprise accounts in group ${(idx % 4) + 1} receive 24/7 phone support and quarterly architecture reviews.`
).join("\n");

async function main() {
  // Turn 1 establishes the conversation and populates the cache.
  const turn1 = await ai.interactions.create({
    model: "gemini-4-neon",
    tools,
    system_instruction: systemInstruction,
    generation_config: generationConfig,
    input: `${sharedHandbook}\n\nWhat support perks do enterprise accounts receive?`,
  });

  // Turn 2 chains via previous_interaction_id AND resends identical config.
  const turn2 = await ai.interactions.create({
    model: "gemini-4-neon",
    previous_interaction_id: turn1.id,
    tools,
    system_instruction: systemInstruction,
    generation_config: generationConfig,
    input: "Do they also get quarterly architecture reviews?",
  });

  console.log("Turn 2 answer:", turn2.output_text);
  console.log("Turn 2 cached tokens:", turn2.usage?.total_cached_tokens ?? 0);
}

await main();
```

@tab REST

```bash
SHARED_HANDBOOK=$(awk 'BEGIN {
  for (i = 1; i <= 350; i++) {
    printf "Rule %d: Enterprise accounts in group %d receive 24/7 phone support and quarterly architecture reviews.\n", i, (i % 4) + 1
  }
}')

BASE_CONFIG='{
  "model": "gemini-4-neon",
  "tools": [{
    "type": "function",
    "name": "get_account_tier",
    "description": "Return the support tier for an account ID.",
    "parameters": {
      "type": "object",
      "properties": { "account_id": { "type": "string" } },
      "required": ["account_id"]
    }
  }],
  "system_instruction": "Answer account questions concisely using the policy handbook.",
  "generation_config": { "thinking_level": "high" }
}'

TURN1_INPUT="${SHARED_HANDBOOK}"$'\n\n''What support perks do enterprise accounts receive?'

# Turn 1 establishes the conversation and populates the cache.
TURN1=$(jq -n --argjson base "$BASE_CONFIG" --arg input "$TURN1_INPUT" '$base + {input: $input}' \
| curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H "Content-Type: application/json" \
    -d @-)
TURN1_ID=$(echo "$TURN1" | jq -r '.id')

# Turn 2 chains via previous_interaction_id AND resends identical config.
TURN2=$(jq -n \
  --argjson base "$BASE_CONFIG" \
  --arg prev "$TURN1_ID" \
  --arg input "Do they also get quarterly architecture reviews?" \
  '$base + {previous_interaction_id: $prev, input: $input}' \
| curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H "Content-Type: application/json" \
    -d @-)

echo "$TURN2" | jq '{cached_tokens: (.usage.total_cached_tokens // 0), total_input_tokens: .usage.total_input_tokens}'
```

:::


**无状态模式（`store=False`）**下，轮次历史由你在客户端管理，并在每次调用时通过 `input` 传入。只要每个先前步骤保持逐字节一致，隐式缓存仍会命中。请原样追加 `interaction.steps` 中每个由模型生成的步骤，并在 `thought`、`tool_search_call`、`tool_search_result` 和 `function_call` 步骤上保留 `signature` 字段。请参阅[无状态会话](/docs/text-generation#stateless-conversations)和[无状态工具检索](/docs/tool-retrieval#stateless)。

## 结合工具、文件和长解码的缓存

大型智能体会结合工具检索、上传文件和长解码续写。每项功能都以可预测的方式与你的提示词前缀交互。

### 工具检索

在 Interactions API（`v1beta`）上，[工具检索](/docs/tool-retrieval)允许你添加 `{"type": "tool_search"}`，并用 `defer_loading: true` 标记大型函数库或 MCP 服务器集合。延迟工具在前缀中只输出其 `name` 和 `short_description`（或 `description` 的第一句），并按 `name` 字母顺序排序。由于 API 会对延迟工具进行字母排序，所以在请求中更改它们的数组顺序不会破坏缓存。

当 Gemini 在对话中途检索某个延迟工具时，API 会将完整 schema 内联追加到对话步骤（`tool_search_call` 和 `tool_search_result`）中，而不是编辑顶层工具声明块。你先前的前缀在各轮次间保持缓存。

采用工具检索时要注意 4,096 token 的下限。延迟数十个冗长的工具 schema 会缩小起始提示词，这可能会使中等规模的请求降到 4,096 token 以下，直到后续轮次增长超过该阈值。

### Files API 与多模态上下文

使用 [Files API](/docs/files)一次性上传大型文档、视频、音频片段或图像。文件在 48 小时内可用且不收取存储费用，限制为每个文件 2 GB、每个项目 20 GB。当请求超过 100 MB 或 PDF 超过 50 MB 时，请使用 Files API。

在 `input` 中将上传文件引用放在可变的提问文本之前，并在各请求之间保持多个文件的顺序一致。例如，在 `{"type": "text", "text": question}` 之前发送 `{"type": "document", "uri": uploaded_file.uri, "mime_type": uploaded_file.mime_type}`，以便经分词处理的文件构成可复用的前缀。

### 长解码续写

当[长解码](/docs/long-decode)（`max_output_tokens > 65,536`）将生成拆分到多个跳跃时，每个跳跃都会将提示词加上迄今已生成的所有内容作为输入重新发送。隐式缓存会在每个续写跳跃上对这些重复的跳跃前缀打 95% 的折扣。

如果你使用 `automatic_continuation=False` 或直接 REST 在自己的循环中管理跳跃，请在每个跳跃上发送相同的 `model`、`tools`、`system_instruction` 和 `generation_config`，以保持缓存命中。

由于 `usage.total_input_tokens` 会对每个跳跃的输入 token 求和，请不要用它衡量上下文大小或触发上下文压缩。应改用 `usage.initial_input_tokens` 加上 `total_output_tokens` 和 `total_thought_tokens`（参见[在长解码中统计 token](/docs/long-decode#count-tokens)）。

## 从显式缓存迁移

Gemini 4 模型和 Interactions API 以 95% 的输入折扣和零存储成本，用隐式缓存取代了手动的缓存生命周期管理。请按照以下清单从 `generateContent` 上的显式 `cachedContents` 迁移：

* 移除 `caches.create`、`caches.update`、`caches.list`、`caches.delete` 以及 TTL 续期逻辑。
* 将你缓存的 `system_instruction`、`tools` 和上传文件引用移入 `interactions.create`，并把静态内容放在可变查询之前。
* 将模型 ID 切换为 `gemini-4-neon` 等 Gemini 4 模型，并移除 `cached_content=cache.name`。
* 在各调用之间保持 `thinking_level`、`tools`、`system_instruction` 和文件顺序一致，以维持缓存命中。
* 改为读取 `interaction.usage.total_cached_tokens`，而不是 `response.usage_metadata.cached_content_token_count`。

### 迁移前：使用 `generateContent` 的显式缓存


:::tabs

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})

uploaded_file = client.files.upload(file="manual.pdf")

cache = client.caches.create(
    model="gemini-3.8-flash",
    config=types.CreateCachedContentConfig(
        system_instruction="Answer questions concisely using the uploaded manual.",
        contents=[uploaded_file],
        ttl="300s",
    ),
)

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Summarize the refund policy.",
    config=types.GenerateContentConfig(cached_content=cache.name),
)

print("Answer:", response.text)
print("Cached tokens:", response.usage_metadata.cached_content_token_count or 0)
```

@tab JavaScript

```javascript
import {
  GoogleGenAI,
  createPartFromUri,
  createUserContent,
} from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

async function main() {
  const uploadedFile = await ai.files.upload({
    file: "manual.pdf",
    config: { mimeType: "application/pdf" },
  });

  const cache = await ai.caches.create({
    model: "gemini-3.8-flash",
    config: {
      systemInstruction: "Answer questions concisely using the uploaded manual.",
      contents: createUserContent(
        createPartFromUri(uploadedFile.uri, uploadedFile.mimeType)
      ),
      ttl: "300s",
    },
  });

  const response = await ai.models.generateContent({
    model: "gemini-3.8-flash",
    contents: "Summarize the refund policy.",
    config: { cachedContent: cache.name },
  });

  console.log("Answer:", response.text);
  console.log("Cached tokens:", response.usageMetadata?.cachedContentTokenCount ?? 0);
}

await main();
```

@tab REST

```bash
# Assumes manual.pdf was uploaded via the Files API and FILE_URI is set.
CACHE_NAME=$(jq -n --arg uri "$FILE_URI" '{
  model: "models/gemini-3.8-flash",
  systemInstruction: { parts: [{ text: "Answer questions concisely using the uploaded manual." }] },
  contents: [{ role: "user", parts: [{ fileData: { mimeType: "application/pdf", fileUri: $uri } }] }],
  ttl: "300s"
}' | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/cachedContents" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- | jq -r '.name')

jq -n --arg cache "$CACHE_NAME" '{
  cachedContent: $cache,
  contents: [{ role: "user", parts: [{ text: "Summarize the refund policy." }] }]
}' | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- | jq '{cached_tokens: (.usageMetadata.cachedContentTokenCount // 0)}'
```

:::


### 迁移后：在 Interactions API 上使用 Gemini 4 的隐式缓存


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="manual.pdf")
system_instruction = "Answer questions concisely using the uploaded manual."

# Upload once, place the file URI before the variable query, and skip caches.create.
for question in [
    "Summarize the refund policy.",
    "List the support escalation tiers.",
]:
    interaction = client.interactions.create(
        model="gemini-4-neon",
        system_instruction=system_instruction,
        input=[
            {
                "type": "document",
                "uri": uploaded_file.uri,
                "mime_type": uploaded_file.mime_type,
            },
            {"type": "text", "text": question},
        ],
    )
    print("Answer:", interaction.output_text)
    print("Cached tokens:", interaction.usage.total_cached_tokens or 0)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
  const uploadedFile = await ai.files.upload({
    file: "manual.pdf",
    config: { mimeType: "application/pdf" },
  });
  const systemInstruction = "Answer questions concisely using the uploaded manual.";

  // Upload once, place the file URI before the variable query, and skip caches.create.
  const questions = [
    "Summarize the refund policy.",
    "List the support escalation tiers.",
  ];

  for (const question of questions) {
    const interaction = await ai.interactions.create({
      model: "gemini-4-neon",
      system_instruction: systemInstruction,
      input: [
        {
          type: "document",
          uri: uploadedFile.uri,
          mime_type: uploadedFile.mimeType,
        },
        { type: "text", text: question },
      ],
    });
    console.log("Answer:", interaction.output_text);
    console.log("Cached tokens:", interaction.usage?.total_cached_tokens ?? 0);
  }
}

await main();
```

@tab REST

```bash
# Assumes manual.pdf was uploaded via the Files API and FILE_URI is set.
# Place the file URI before the variable query and skip cachedContents.
SYSTEM_INSTRUCTION="Answer questions concisely using the uploaded manual."

for QUESTION in "Summarize the refund policy." "List the support escalation tiers."; do
  jq -n \
    --arg sys "$SYSTEM_INSTRUCTION" \
    --arg uri "$FILE_URI" \
    --arg q "$QUESTION" \
    '{
      model: "gemini-4-neon",
      system_instruction: $sys,
      input: [
        { type: "document", uri: $uri, mime_type: "application/pdf" },
        { type: "text", text: $q }
      ]
    }' \
  | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Content-Type: application/json" \
      -d @- \
  | jq '{cached_tokens: (.usage.total_cached_tokens // 0)}'
done
```

:::


## 衡量和调试缓存命中率

用 `usage.total_cached_tokens` 除以 `usage.total_input_tokens`，即可跟踪跨请求的缓存命中率。在每一轮记录这两个字段，以便尽早发现前缀回归：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

shared_context = "\n".join(
    f"Entry {i}: Service {i % 10} runs in us-central1 with 99.95% uptime SLA."
    for i in range(1, 401)
)


def log_cache_metrics(label: str, interaction):
    usage = interaction.usage
    total_in = usage.total_input_tokens or 0
    cached = usage.total_cached_tokens or 0
    uncached = total_in - cached
    hit_rate = (cached / total_in * 100) if total_in else 0.0
    print(
        f"{label}: cached={cached}, uncached={uncached}, "
        f"total_in={total_in}, hit_rate={hit_rate:.1f}%"
    )


first = client.interactions.create(
    model="gemini-4-neon",
    input=f"{shared_context}\n\nWhich region hosts Service 3?",
)
log_cache_metrics("Call 1", first)

second = client.interactions.create(
    model="gemini-4-neon",
    input=f"{shared_context}\n\nWhat is the uptime SLA for Service 7?",
)
log_cache_metrics("Call 2", second)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const sharedContext = Array.from(
  { length: 400 },
  (_, idx) =>
    `Entry ${idx + 1}: Service ${(idx + 1) % 10} runs in us-central1 with 99.95% uptime SLA.`
).join("\n");

function logCacheMetrics(label, interaction) {
  const totalIn = interaction.usage?.total_input_tokens ?? 0;
  const cached = interaction.usage?.total_cached_tokens ?? 0;
  const uncached = totalIn - cached;
  const hitRate = totalIn ? (cached / totalIn) * 100 : 0;
  console.log(
    `${label}: cached=${cached}, uncached=${uncached}, total_in=${totalIn}, hit_rate=${hitRate.toFixed(1)}%`
  );
}

async function main() {
  const first = await ai.interactions.create({
    model: "gemini-4-neon",
    input: `${sharedContext}\n\nWhich region hosts Service 3?`,
  });
  logCacheMetrics("Call 1", first);

  const second = await ai.interactions.create({
    model: "gemini-4-neon",
    input: `${sharedContext}\n\nWhat is the uptime SLA for Service 7?`,
  });
  logCacheMetrics("Call 2", second);
}

await main();
```

@tab REST

```bash
SHARED_CONTEXT=$(awk 'BEGIN {
  for (i = 1; i <= 400; i++) {
    printf "Entry %d: Service %d runs in us-central1 with 99.95%% uptime SLA.\n", i, i % 10
  }
}')

call_and_measure() {
  local label="$1"
  local question="$2"
  local input="${SHARED_CONTEXT}"$'\n\n'"${question}"

  local resp
  resp=$(jq -n --arg input "$input" '{model: "gemini-4-neon", input: $input}' \
  | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Content-Type: application/json" \
      -d @-)

  echo "$resp" | jq -r --arg label "$label" '
    (.usage.total_input_tokens // 0) as $in |
    (.usage.total_cached_tokens // 0) as $cached |
    "\($label): cached=\($cached), uncached=\($in - $cached), total_in=\($in), hit_rate=\((if $in > 0 then ($cached / $in * 1000 | round / 10) else 0 end))%"'
}

call_and_measure "Call 1" "Which region hosts Service 3?"
call_and_measure "Call 2" "What is the uptime SLA for Service 7?"
```

:::


`total_cached_tokens` 为 `0` 或低于预期时，请按顺序检查以下五种原因：

1. 输入低于最小 token 下限：检查 `usage.total_input_tokens` 或调用 `count_tokens`。Gemini 4 需要至少 4,096 个输入 token 才会激活隐式缓存。
2. 更改 `thinking_level` 或结构化输出模式：更改 `thinking_level` 会使 100% 的前缀失效，因为它最先序列化。切换 `response_format` JSON 模式（或在有 schema 与无 schema 输出之间切换）会使第 1 步起的前缀失效。仅更改 JSON schema 会保持第 1 步到第 3 步以及先前轮次的缓存，只在最新用户轮次之前的位置断开前缀。
3. 改动工具或 `system_instruction`：添加、删除或重新排列未延迟的 `tools` 会同时破坏 `system_instruction` 和对话历史。请检查 `system_instruction` 和 JSON 工具 schema 中是否存在时间戳、UUID 或不稳定的键顺序。
4. `previous_interaction_id` 轮次缺少参数：确认每个有状态的后续轮次都重新发送相同的 `tools`、`system_instruction` 和 `generation_config`。
5. 后续轮次过短或流量冷淡：当后续轮次新增不足 2,050 个 token 时，Gemini 会按标准费率重新处理末尾的 2,050 个 token。稀疏的请求也可能在缓存被驱逐之后才到达。

## 最佳实践

* 让每个请求按从静态到易变的顺序排列：保持 `thinking_level`、未延迟的 `tools`、`system_instruction` 和共享文件固定不变，并将时间戳、请求 ID 和用户查询放在最后一条消息中。
* 在每一轮重新发送相同的 `tools`、`system_instruction` 和 `generation_config`，以保持 `previous_interaction_id` 轮次一致。
* 使用 `{"type": "tool_search"}` 和 `defer_loading: true` 延迟加载大型工具库，使已加载的 schema 内联追加，而不会使工具前缀失效。
* 使用 [Files API](/docs/files)一次性上传可复用的文档、音频和视频，并按一致的顺序将文件 URI 放在可变文本之前。
* 将共享前缀的请求在时间上集中发送，以在缓存驱逐前最大化命中。
* 在生产日志中监控 `total_cached_tokens / total_input_tokens`，以发现会降低缓存命中率的提示词修改。

## 局限性

* 尽力保留：隐式缓存在内存中的尽力 TTL 最长可达 24 小时，且不保证节省费用。在 Gemini 4 模型上，从内存驱逐的前缀可能会留在加密的 SSD 持久化存储中，自创建起的尽力 TTL 最长可达 12 小时。条目可能因容量和请求路由而在任一层更早被驱逐，预热请求或周期性保活请求并不能保证保留。
* 最小 token 下限：在 Gemini 4 和 Gemini 3 模型上，请求需要至少 4,096 个输入 token；在 Gemini 2.5 模型上为 2,048 个 token。
* Gemini 4 的末尾 2,050 token 窗口：每个请求至少按标准输入费率重新计算末尾 2,050 token 的窗口。当多轮后续轮次新增不足 2,050 个 token 时，Gemini 会按标准输入费率重新处理上一轮最后 2,050 个 token。
* Gemini 4 和 Interactions API 不支持显式缓存：要创建带自定义 TTL 的显式缓存对象，请在 `generateContent` 上使用 Gemini 3 或 Gemini 2.5 模型。
* 适用标准配额：缓存的 token 按 1:1 计入标准每分钟 token 数（TPM）限制和上下文窗口大小，并按折扣后的缓存 token 费率计入[基于花费的速率限制](/docs/rate-limits#spend-rate-limits)。

## 后续步骤

* 在[定价](/docs/pricing)中比较各模型的缓存输入费率。
* 在 [GenerateContent API 上下文缓存](/docs/caching?generate-content=true#explicit-caching)中了解如何在 Gemini 3 和 Gemini 2.5 上创建显式缓存。
* 使用[工具检索](/docs/tool-retrieval)在不破坏前缀的情况下精简大型工具目录。
* 使用[长解码](/docs/long-decode)在超过 64K token 时运行多跳推理。
* 使用 [Files API](/docs/files)一次性上传可复用的媒体。
* 在[零数据留存](/docs/zdr)中查看隐私和 `store=False` 控制项。
* 在[了解并统计 token](/docs/tokens)中了解如何在发送请求前估算提示词长度。
