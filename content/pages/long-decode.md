---
title: 长解码
description: 通过后台执行或客户端续接，把输出上限提升到 64K 以上直至 1M 上下文窗口。
updated: 2026-12-11
---

默认情况下，Gemini 4 模型（`gemini-4-carbon`、`gemini-4-argon`、`gemini-4-neon` 和 `gemini-4-hydrogen`）每次响应最多生成 64K token（65,536）的思考与输出。长解码让你可以把 `max_output_tokens` 提高到 64K 以上，用于困难的推理、数学和编码任务，最高可到统一的 1M token 上下文窗口（输入、思考和输出共享 1,048,576 token）。在 Interactions API 上，你可以配合[后台执行](/docs/background-execution)运行长解码，由我们的服务器为你执行每一跳；也可以在前台使用[客户端续接](/docs/long-decode#client-side-continuation)。

## 长解码的工作方式

生成数十万 token 所需的时间可能长于单次 HTTP 请求能保持打开的时间，因此长解码会把生成拆分为连续的跳，每一跳从上一跳停止的位置继续：在后台调用、流式调用以及 `gemini-4-neon` 和 `gemini-4-hydrogen` 的非流式调用中，每跳最多 64K token（65,536）；在 `gemini-4-carbon` 和 `gemini-4-argon` 上，每个非流式跳最多 32K token（32,768）。

当你在 Interactions API 上设置 `background: true` 且 `max_output_tokens` 大于 65,536 时：

1. 请求异步运行，并返回一个 `status="in_progress"` 的交互。
2. 如果响应在未完成的情况下达到 64K token，服务器会用目前已生成的 token 启动一个续接跳。
3. 如此重复，直到模型完成或达到 `max_output_tokens`。
4. 当你轮询该交互时，会在单个交互中得到所有跳合并后的思考和输出。

如需改由你的客户端运行续接跳，请参阅[选择长解码的运行方式](/docs/long-decode#choose-how-to-run-long-decode)。


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="Write a complete, rigorous proof of the prime number theorem.",
    background=True,
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)

while interaction.status in ("in_progress", "queued"):
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)

# Each hop adds a model_output step, so join the text of all of them.
text = "".join(
    content.text
    for step in interaction.steps
    if step.type == "model_output"
    for content in step.content
    if content.type == "text"
)
print(text)
print("Status:", interaction.status)
print("Usage:", interaction.usage)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

let interaction = await client.interactions.create({
  model: "gemini-4-carbon",
  input: "Write a complete, rigorous proof of the prime number theorem.",
  background: true,
  generation_config: {
    max_output_tokens: 262144,
    thinking_level: "high",
  },
});

while (interaction.status === "in_progress" || interaction.status === "queued") {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  interaction = await client.interactions.get(interaction.id);
}

// Each hop adds a model_output step, so join the text of all of them.
const text = interaction.steps
  .filter((step) => step.type === "model_output")
  .flatMap((step) => step.content ?? [])
  .filter((content) => content.type === "text")
  .map((content) => content.text)
  .join("");
console.log(text);
console.log("Status:", interaction.status);
console.log("Usage:", interaction.usage);
```

@tab REST

```bash
# 1. Create the background interaction. It returns an ID right away.
ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-carbon",
    "input": "Write a complete, rigorous proof of the prime number theorem.",
    "background": true,
    "generation_config": {"max_output_tokens": 262144, "thinking_level": "high"}
  }' | jq -r '.id')

# 2. Poll until the status is no longer in_progress or queued.
#    The REST response has no output_text field, so join the text of every model_output step.
while true; do
  RESP=$(curl -s "https://generativelanguage.googleapis.com/v1beta/interactions/$ID" \
    -H "x-goog-api-key: $GEMINI_API_KEY")
  STATUS=$(echo "$RESP" | jq -r '.status')
  if [[ "$STATUS" != "in_progress" && "$STATUS" != "queued" ]]; then
    echo "$RESP" | jq -r '[.steps[]? | select(.type == "model_output") | .content[]? | select(.type == "text") | .text] | join("")'
    echo "$RESP" | jq '{status, usage}'
    break
  fi
  sleep 5
done
```

:::


## 输出上限

流式和非流式交互默认的输出 token 上限为 64K，因此不超过 64K token 的响应无需修改代码。要生成超过 64K token 的内容，请提高 `max_output_tokens`，并使用后台执行或客户端续接。

| 你如何创建交互 | 输出上限 |
| :--- | :--- |
| `background: false`，未设置 `max_output_tokens` | 65,536 token |
| `background: false`，`max_output_tokens` 大于 65,536，`automatic_continuation: true`（SDK 默认） | 你的 `max_output_tokens`，最高为 1,048,576 减去你的输入 |
| `background: false`，`max_output_tokens` 大于 65,536，`automatic_continuation: false` 或使用 REST | 每个流式跳 65,536 token（或在 `gemini-4-neon` 和 `gemini-4-hydrogen` 上的非流式跳），或在 `gemini-4-carbon` 和 `gemini-4-argon` 上每个非流式跳 32,768。用 `continuation_token` 循环，可生成到你设置的 `max_output_tokens`。 |
| `background: true`，未设置 `max_output_tokens` | 65,536 token |
| `background: true`，`max_output_tokens` 大于 65,536 | 你的 `max_output_tokens`，最高为 1,048,576 减去你的输入 |


:::warning
长解码时请始终把 `max_output_tokens` 设为大于 65,536。同时检查你的智能体框架或评估工具中的该值。过低的值（例如 8,192）会让模型在思考完成前就停止。
:::


## 何时使用长解码

大多数请求会在 64K token 内完成。只有当单个响应需要超过该数量的思考和输出时，才使用长解码。

| 工作负载 | 是否使用长解码？ | 原因 |
| :--- | :--- | :--- |
| 困难的数学、科学、研究和形式证明 | 是 | 模型可以花费超过 64K 的 token 来探索和检查其推理。 |
| 最困难的编码和智能体任务 | 是 | 有些任务在单个响应中需要超过 64K token 的思考和代码。大多数编码和智能体任务会在 64K 以内完成。 |
| 会在输出上限处停止的评估工具 | 是 | 当模型把整个 64K 响应都用于思考时，长解码可以防止答案被截断。 |
| 聊天、问答、摘要、分类和提取 | 否 | 这些任务会在远低于 32K token 的范围内完成。 |
| 固定长度的请求，例如"写一本 70 万字的书" | 否 | 模型不会遵循长度目标。 |
| 在多个短轮次中调用工具的智能体 | 否 | 每一轮都很短。每轮的大输出会迅速占满共享的上下文窗口。 |
| 接近输入上限的提示词 | 否 | 输出只能使用 1,048,576 token 减去你的输入。 |
| 对延迟敏感的请求 | 否 | 长解码可能运行数分钟。 |

设置较高的 `max_output_tokens` 会给模型留出在难题上思考更久的空间，但模型仍会自行决定写多少。要控制模型使用的推理投入量，请设置 [`thinking_level`](/docs/thinking)。

## 选择长解码的运行方式

在 Interactions API 上，后台执行是运行长解码最简单的方式。我们的服务器会执行每一跳，因此客户端连接中断不会中断生成。客户端续接（由 Google GenAI SDK 或你自己的代码启动每一跳）也可用于 Interactions API，适用于前台调用、无状态请求，或需要自行管理重试韧性的场景。

|  | 后台执行（Interactions API） | 客户端续接（Interactions API） |
| :--- | :--- | :--- |
| **谁启动每一跳** | 我们的服务器 | Google GenAI SDK（默认），或你自己的代码 |
| **每次请求的 token 数** | 你的 `max_output_tokens`，在单个交互中完成（每个内部跳最多 64K） | 每个流 64K（以及在 `gemini-4-neon` 和 `gemini-4-hydrogen` 上的非流式请求）；在 `gemini-4-carbon` 和 `gemini-4-argon` 上每个非流式请求 32K |
| **运行时长** | 最长 24 小时 | 每个流式跳 20 分钟，每个非流式跳 10 分钟 |
| **存储** | 需要 `store: true` | 默认存储（`store: true`），或使用 `store: false` 转为无状态 |
| **最适合** | 运行长解码最简单的方式 | 前台调用、无状态应用，或对重试进行更细粒度控制，以便自行实现退避、错误处理和韧性 |

如果你改用 GenerateContent API，请参阅[使用 GenerateContent API 的长解码](/docs/long-decode?generate-content=true)。

## 客户端续接

以下各节适用于 `background: false`（默认值）的情况。此时由你的客户端驱动每个续接跳，而不是我们的服务器：既可以借助 Google GenAI SDK 自动完成，也可以使用你自己的循环。

### 使用 SDK 自动续接


:::note
客户端续接需要 Google GenAI SDK Python 2.34.0+、JavaScript 2.32.0+、Go 1.77.0+、Java 1.80.0+ 或 .NET 1.28.0+。
:::


**当 `max_output_tokens` 超过单跳上限时**，Google GenAI SDK 会运行续接跳，并返回一个合并后的交互。如需使用 REST 或自定义循环控制，请参阅[使用自己的循环进行客户端续接](/docs/long-decode#client-side-loop)。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="Write a complete, rigorous proof of the prime number theorem.",
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)

print(interaction.output_text)
print("Status:", interaction.status)
print("Usage:", interaction.usage)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-carbon",
  input: "Write a complete, rigorous proof of the prime number theorem.",
  generation_config: {
    max_output_tokens: 262144,
    thinking_level: "high",
  },
});

console.log(interaction.output_text);
console.log("Status:", interaction.status);
console.log("Usage:", interaction.usage);
```

:::


**请记住以下 SDK 行为：**

* **保存合并后的响应：**`interactions.create` 会合并所有跳的文本、步骤和 usage，并使用最后一跳的 `id`。由于每一跳都会单独存储，`interactions.get` 只返回最后一跳的输出，因此请保存 `create` 的响应。在下一轮把该 `id` 作为 `previous_interaction_id` 传入，即可保留完整历史。
* **超时：**客户端 `http_options` 设置每一跳的 HTTP 超时。向 `interactions.create` 传入 `timeout` 会限制所有跳的总时长。
* **运行中断：**如果某一跳在已有进展之后失败，SDK 会抛出 `ContinuationInterruptedError`。对于非流式调用，`partial_interaction` 中保存了已完成各跳的合并输出。要恢复，请把该错误的交互 ID 和 `continuation_token` 传给 `interactions.create`（当 `store` 为 `false` 时改为重新发送 `input`）。

### 使用自己的循环进行客户端续接

要直接调用 REST，或在跳与跳之间自行管理重试、退避和日志，请在你的代码中运行续接循环（在 SDK 中则禁用 `automatic_continuation`）。每一跳都保持相同的模型、工具、系统指令和生成配置；如果禁用了存储，请重新发送提示词而不是上一交互 ID。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="Write a complete, rigorous proof of the prime number theorem.",
    automatic_continuation=False,
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)
full_text = interaction.output_text or ""

while interaction.status == "requires_continuation":
    interaction = client.interactions.create(
        model="gemini-4-carbon",
        previous_interaction_id=interaction.id,
        continuation_token=interaction.continuation_token,
        automatic_continuation=False,
        generation_config={
            "max_output_tokens": 262144,
            "thinking_level": "high",
        },
    )
    full_text += interaction.output_text or ""

print(full_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

let interaction = await client.interactions.create({
  model: "gemini-4-carbon",
  input: "Write a complete, rigorous proof of the prime number theorem.",
  automatic_continuation: false,
  generation_config: {
    max_output_tokens: 262144,
    thinking_level: "high",
  },
});
let fullText = interaction.output_text ?? "";

while (interaction.status === "requires_continuation") {
  interaction = await client.interactions.create({
    model: "gemini-4-carbon",
    previous_interaction_id: interaction.id,
    continuation_token: interaction.continuation_token,
    automatic_continuation: false,
    generation_config: {
      max_output_tokens: 262144,
      thinking_level: "high",
    },
  });
  fullText += interaction.output_text ?? "";
}

console.log(fullText);
```

@tab REST

```bash
RESP=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-carbon",
    "input": "Write a complete, rigorous proof of the prime number theorem.",
    "generation_config": {"max_output_tokens": 262144, "thinking_level": "high"}
  }')

while [[ "$(echo "$RESP" | jq -r '.status')" == "requires_continuation" ]]; do
  echo "$RESP" | jq -rj '[.steps[]? | select(.type == "model_output") | .content[]? | select(.type == "text") | .text] | join("")'
  PREV_ID=$(echo "$RESP" | jq -r '.id')
  TOKEN=$(echo "$RESP" | jq -r '.continuation_token')
  RESP=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{
      \"model\": \"gemini-4-carbon\",
      \"previous_interaction_id\": \"$PREV_ID\",
      \"continuation_token\": \"$TOKEN\",
      \"generation_config\": {\"max_output_tokens\": 262144, \"thinking_level\": \"high\"}
    }")
done

echo "$RESP" | jq -r '[.steps[]? | select(.type == "model_output") | .content[]? | select(.type == "text") | .text] | join("")'
```

:::


## 流式长解码

要在输出和思考摘要到达时以流式方式接收，请加上 `stream: true` 和 `thinking_summaries: "auto"`。长流可能中断，因此你的客户端必须重新连接。请遵循[后台执行指南](/docs/background-execution)中的重连模式。长解码还增加了以下规则：

* **保存交互 ID：**从 `interaction.created` 事件中读取它。
* **保存每个 `event_id`：**`event_id` 可能出现在 `interaction.status_update` 事件上，而不只是出现在文本增量上。
* **用 `last_event_id` 重连：**带上 `stream: true` 和最后一个 `event_id` 调用 `interactions.get`。流会从该事件之后继续。
* **读到结尾：**重连后，请在检查状态之前把流读到结尾。即使交互已完成，服务器也会重放错过的事件。
* **设置较长的超时：**把 HTTP 读取超时设为每个流 15 到 20 分钟。
* **预期输出以 5K token 为块：**在 `gemini-4-carbon` 和 `gemini-4-argon` 上超过最初的 32K token 之后（或在 `gemini-4-neon` 和 `gemini-4-hydrogen` 上超过 64K token 之后，从第二跳开始），流会在每个检查点以约 5,000 token 的块发送输出。块之间的停顿是正常的。交互并未卡住，请保持连接打开。

对于使用 Google GenAI SDK 的前台流，SDK 会把续接跳串联成单个流：

* **跨跳持续读取：**每一跳都是独立的交互，会发出 `interaction.created` 和 `interaction.completed` 事件。不要在 `interaction.created` 时重置你的流解析器，也不要在状态为 `requires_continuation` 时因 `interaction.completed` 而停止。如果你要延续对话，请保存最后一跳的 ID。
* **处理跳中断连：**如果连接在新增量到达之前于某个检查点断开，SDK 会为你重连。如果流在最新检查点之后已经产出了增量，SDK 会抛出 `ContinuationInterruptedError`，以避免重复输出。

## 交互状态

后台交互最长可运行 24 小时。一旦状态不再为 `in_progress` 或 `queued`，请按下表处理交互状态：

| 状态 | 含义 | 该做什么 |
| :--- | :--- | :--- |
| `completed` | 模型已完成。 | 拼接 `steps` 中的 `model_output` 步骤并读取 `usage`。要延续对话，请把该交互的 `id` 作为 `previous_interaction_id` 传入。 |
| `requires_continuation` | 某个前台跳在还有 token 预算的情况下达到了单次请求上限（`gemini-4-neon` 和 `gemini-4-hydrogen` 的流式与非流式为 64K，`gemini-4-carbon` 和 `gemini-4-argon` 的非流式为 32K）。 | Google GenAI SDK 默认会为你继续。在 REST 中，请带上 `previous_interaction_id` 和 `continuation_token` 发送下一跳。 |
| `requires_action` | 模型请求了工具调用。 | 运行该工具。然后用该交互的 `id` 发送结果。 |
| `incomplete` | 模型用完了全部 `max_output_tokens`。如果模型仍在思考，文本可能为空。 | 带上 `previous_interaction_id`、`continuation_token` 和更高的 `max_output_tokens` 继续，或用更高的 `max_output_tokens` 重新发送请求。 |
| `failed` | 服务器无法完成，或交互运行时间超过 24 小时。 | 重试请求。如果再次失败，请把交互 `id` 提供给支持团队。 |
| `cancelled` | 你取消了该交互。 | 读取 `usage` 查看计费的 token。 |

要停止正在运行的交互，请在 Python 中调用 `client.interactions.cancel(id=interaction.id)`，在 JavaScript 中调用 `client.interactions.cancel(interaction.id)`，或在 REST 中调用 `POST /v1beta/interactions/{id}/cancel`。

## 设置 `max_output_tokens`

`max_output_tokens` 设置整个交互中思考与输出的合并上限。调低它并不会让模型思考得更简洁，反而会更早截断响应。

| 你的工作负载 | 推荐的 `max_output_tokens` |
| :--- | :--- |
| 上限低于 32K 的现有应用 | 提高到 32,768。无需后台执行。 |
| 长时编码和智能体任务 | 从 65,536（默认值）开始。无需后台执行。 |
| 复杂推理、困难数学、科学和证明 | 设置 `background: true`（或使用客户端续接）并从 262,144 开始，最高可到 1,048,576 减去你的输入 token。 |

要使用更少的 token，请降低 `thinking_level`。Carbon 和 Argon 默认为 `medium`，最高支持 `high`。Neon 和 Hydrogen 默认为 `high`，最高支持 `xhigh`。大多数编码和智能体工作请从默认值开始，最困难的推理任务再提高级别。

## 统计 token

`interaction.usage` 报告所有跳的合计值。请读取以下字段：`total_input_tokens`、`total_cached_tokens`、`total_output_tokens`、`total_thought_tokens` 和 `total_tokens`。

`total_input_tokens` 会把每一跳的输入 token 累加起来。每一跳都会把你的提示词以及迄今生成的全部内容作为输入重新发送给模型，因此相同的 token 会在之后的每一跳中被再次计入。例如，一个 1,000 token 的提示词产生 200,000 token 的思考和输出时，会经历四个 64K 跳（或在 `gemini-4-carbon` 和 `gemini-4-argon` 上为七个 32K 非流式跳）：

| 跳 | 发送给模型的输入 | 输入 token |
| :--- | :--- | ---: |
| 1 | 提示词 | 1,000 |
| 2 | 提示词 + 第 1 跳 | 66,536 |
| 3 | 提示词 + 第 1、2 跳 | 132,072 |
| 4 | 提示词 + 第 1 至 3 跳 | 197,608 |
| **总计** |  | **397,216** |

`total_input_tokens` 报告约 397,000 token（重复的跳输入会由隐式缓存自动减免 95%），而实际的上下文大小只有约 201,000 token：1,000 token 的提示词加上 200,000 token 的思考和输出。


:::warning
`total_input_tokens` 是每一跳输入的总和，而不是你的上下文大小。不要用它来决定何时摘要或裁剪对话历史（上下文压缩）。要估算上下文大小，请把你的提示词大小（或在非流式 SDK 响应中的 `usage.initial_input_tokens`）加上 `total_output_tokens` 和 `total_thought_tokens`。
:::


**在流式输出期间**，`interaction.status_update` 和 `interaction.completed` 事件会包含 `usage`（对那一跳是累计值，在后台模式下则是整个交互的值）。在后台流或单个前台跳内，请读取最新的 `usage` 值，而不要把它们相加。在前台流中，每一跳都是独立的交互，因此请把每一跳最终的 `usage` 相加。

## 理解计费

你需要为每一跳中的每个 token 付费，包括只包含思考的跳。

* **缓存折扣：**隐式缓存会把每一跳中重复的输入减免 95%。缓存输入按标准输入价格的 5% 计费。各模型的价格请参阅[定价](/docs/pricing)。
* **已取消和失败的交互：**你需要为交互结束前已完成的所有工作付费。

## 故障排查

| 症状 | 原因与修复 |
| :--- | :--- |
| 输出在 64K 处停止 | 把 `max_output_tokens` 设为大于 65,536，并使用后台执行或升级 Google GenAI SDK。 |
| 输出以状态 `requires_continuation` 停止 | 该跳在还有预算的情况下达到了单次请求上限。请升级 SDK、启用 `automatic_continuation`，或添加续接循环。 |
| 400："store=true is required for background interactions" | 后台执行需要 `store: true`。 |
| 状态为 `incomplete` 且文本为空 | 模型把所有 token 都用在了思考上。请提高 `max_output_tokens` 或降低 `thinking_level`。 |
| 上下文压缩过早开始 | 你的智能体框架或评估工具读取了 `total_input_tokens`。请参阅[统计 token](/docs/long-decode#count-tokens)。 |

## 限制

* **较早的 SDK：**早于 Python 2.34.0、JavaScript 2.32.0、Go 1.77.0、Java 1.80.0 和 .NET 1.28.0 的版本不会续接前台交互。
* **不支持长度目标：**模型不会遵循 token 长度或字数目标。

## 后续步骤

* 了解[最新的 Gemini 模型](/docs/latest-model)
* [后台执行](/docs/background-execution)
* [思考](/docs/thinking)
* [使用 GenerateContent API 的长解码](/docs/long-decode?generate-content=true)
