---
title: Interactions 破坏性变更（2026-05）
description: 记录 2026 年 5 月 Interactions API 的破坏性变更，包括 outputs 改为 steps 的时间线 schema 以及 response_format 输出格式配置的调整与迁移方法。
updated: 2026-12-11
---

:::warning
本指南记录的是一次已完成的迁移。Interactions API 已于 2026 年 6 月 8 日移除旧版 `outputs` schema，`steps` 是唯一受支持的 schema。携带 `Api-Revision: 2026-05-07` 请求头的请求，或来自低于 2.0.0 的 Python 或 JavaScript SDK 版本的请求，都会失败并返回 HTTP `400`（`invalid_request`）错误。有关升级说明，请参阅[如何迁移到新 schema](/docs/interactions-breaking-changes-may-2026#how-to-migrate)。
:::


**适用对象**：如果你维护的是旧版 `v1beta` Interactions API 集成，可使用这份历史参考来更新代码。2026 年 5 月，API 重构了其 schema，以支持中途引导和异步工具调用等能力。本指南通过两类变更的前后代码示例记录了具体改动：

1. [**Steps 架构**](/docs/interactions-breaking-changes-may-2026#steps-schema)：新的 `steps` 数组取代 `outputs` 数组，为每个交互轮次提供结构化时间线。
2. [**输出格式配置**](/docs/interactions-breaking-changes-may-2026#output-format-config)：新的多态 `response_format` 整合了所有输出格式控制，并移除了 `response_mime_type`。

请按照[如何迁移到新 schema](/docs/interactions-breaking-changes-may-2026#how-to-migrate)中的步骤更新你的集成。

## 核心变更：从 `outputs` 到 `steps`

新 schema 用 `steps` 数组取代了 `outputs` 数组。

- **旧版**：响应返回一个扁平的 `outputs` 数组，仅包含模型生成的内容。
- **新 schema**：响应返回 `steps` 数组，其中包含带有类型判别字段的结构化步骤。

`POST /interactions` 仅返回输出步骤。`GET /interactions/{id}` 返回完整的步骤时间线，包括初始的 `user_input` 步骤。

### 基本输入/输出（一元）

#### 旧版（变更前）


:::tabs

@tab Python

```python
# Request
interaction = client.interactions.create(
    model="gemini-3.8-flash", input="Tell me a joke."
)

# Response access
print(interaction.outputs[-1].text)
```

@tab JavaScript

```javascript
// Request
const interaction = await client.interactions.create({
    model: 'gemini-3.8-flash',
    input: 'Tell me a joke.'
});

// Response access
console.log(interaction.outputs[-1].text);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Tell me a joke."
  }'
```

```none
// Response
{
  "id": "int_123",
  "role": "model",
  {{ '<strong>' }}"outputs": [
    {
      "type": "text",
      "text": "Why did the chicken cross the road?"
    }
  ]{{ '</strong>' }}
}
```

:::


#### 新 schema（变更后）


:::tabs

@tab Python

```python
# Request
interaction = client.interactions.create(
    model="gemini-3.8-flash", input="Tell me a joke."
)

# Response access (Recommended sugar)
print(interaction.output_text)
```

@tab JavaScript

```javascript
// Request
const interaction = await client.interactions.create({
    model: 'gemini-3.8-flash',
    input: 'Tell me a joke.'
});

// Response access (Recommended sugar)
console.log(interaction.output_text);
```

注意：有关 SDK 便捷属性（包括 `.output_text`、`.output_image` 和 `.output_audio`）的详细信息，请参阅概览中的
  [使用 SDK 便捷属性访问输出](/docs/interactions-overview#sdk-sugar)。

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Tell me a joke."
  }'
```

```html
// POST Response
{
  "id": "int_123",
  {{ '<strong>' }}"steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Why did the chicken cross the road?"
        }
      ]
    }
  ]{{ '</strong>' }}
}

// GET /v1beta/interactions/int_123 (returns full timeline including input)
{
  "id": "int_123",
  "steps": [
    {
      "type": "user_input",
      "content": [
        { "type": "text", "text": "Tell me a joke." }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Why did the chicken cross the road?"
        }
      ]
    }
  ]
}
```

:::


### 函数调用

请求结构保持不变，但响应以结构化步骤取代了扁平的 `outputs` 内容。

#### 旧版（变更前）


:::tabs

@tab Python

```python
# Accessing function call in legacy schema
for output in interaction.outputs:
    if output.type == "function_call":
        print(f"Calling {output.name} with {output.arguments}")
```

@tab JavaScript

```javascript
// Accessing function call in legacy schema
for (const output of interaction.outputs) {
    if (output.type === 'function_call') {
        console.log(`Calling ${output.name} with ${JSON.stringify(output.arguments)}`);
    }
}
```

@tab REST

```json
// Response
{
  "id": "int_001",
  "role": "model",
  "status": "requires_action",
  {{ '<strong>' }}"outputs": [
    {
      "type": "thought",
      "signature": "abc123..."
    },
    {
      "type": "function_call",
      "id": "fc_1",
      "name": "get_weather",
      "arguments": { "location": "Boston, MA" }
    }
  ]{{ '</strong>' }}
}
```

:::


#### 新 schema（变更后）


:::tabs

@tab Python

```python
# Accessing function call in new steps schema
for step in interaction.steps:
    if step.type == "function_call":
        print(f"Calling {step.name} with {step.arguments}")
```

@tab JavaScript

```javascript
// Accessing function call in new steps schema
for (const step of interaction.steps) {
    if (step.type === 'function_call') {
        console.log(`Calling ${step.name} with ${JSON.stringify(step.arguments)}`);
    }
}
```

@tab REST

```json
// POST Response
{
  "id": "int_001",
  "status": "requires_action",
  {{ '<strong>' }}"steps": [
    {
      "type": "thought",
      "summary": [{
        "type": "text",
        "text": "I need to check the weather in Boston..."
      }],
      "signature": "abc123..."
    },
    {
      "type": "function_call",
      "id": "fc_1",
      "name": "get_weather",
      "arguments": { "location": "Boston, MA" }
    }
  ]{{ '</strong>' }}
}
```

:::


### 服务端工具

服务端工具（如 Google 搜索或代码执行）现在会在 `steps` 数组中产生特定的步骤类型。旧版 schema 将这些操作作为特定内容类型返回到 `outputs` 数组中，而新 schema 将它们移入 `steps` 数组。以下示例使用 Google 搜索。

#### 旧版（变更前）


:::tabs

@tab Python

```python
# Accessing search results in legacy schema
for output in interaction.outputs:
    if output.type == "google_search_call":
        print(f"Searched for: {output.arguments.queries}")
    elif output.type == "google_search_result":
        print(f"Found results: {output.result.rendered_content}")
```

@tab JavaScript

```javascript
// Accessing search results in legacy schema
for (const output of interaction.outputs) {
    if (output.type === 'google_search_call') {
        console.log(`Searched for: ${output.arguments.queries}`);
    } else if (output.type === 'google_search_result') {
        console.log(`Found results: ${output.result.renderedContent}`);
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Who won the last Super Bowl?",
    "tools": [
      { "type": "google_search" }
    ]
  }'
```

```html
// Response
{
  "id": "int_456",
  {{ '<strong>' }}"outputs": [
    {
      "type": "google_search_call",
      "id": "gs_1",
      "arguments": { "queries": ["last Super Bowl winner"] }
    },
    {
      "type": "google_search_result",
      "call_id": "gs_1",
      "result": {
        "rendered_content": "...",
        "url": "https://www.nfl.com/super-bowl"
      }
    },
    {
      "type": "text",
      "text": "The Kansas City Chiefs won the last Super Bowl.",
      "annotations": [
        {
          "start_index": 4,
          "end_index": 22,
          "source": "https://www.nfl.com/super-bowl"
        }
      ]
    }
  ]{{ '</strong>' }},
  "status": "completed"
}
```

:::


#### 新 schema（变更后）


:::tabs

@tab Python

```python
# Accessing search results in new steps schema
for step in interaction.steps:
    if step.type == "google_search_call":
        print(f"Searched for: {step.arguments.queries}")
    elif step.type == "google_search_result":
        print(f"Found results: {step.result[0].search_suggestions}")
```

@tab JavaScript

```javascript
// Accessing search results in new steps schema
for (const step of interaction.steps) {
    if (step.type === 'google_search_call') {
        console.log(`Searched for: ${step.arguments.queries}`);
    } else if (step.type === 'google_search_result') {
        console.log(`Found results: ${step.result[0].search_suggestions}`);
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Who won the last Super Bowl?",
    "tools": [
      { "type": "google_search" }
    ]
  }'
```

```html
// POST Response
{
  "id": "int_456",
  {{ '<strong>' }}"steps": [
    {
      "type": "google_search_call",
      "id": "gs_1",
      "arguments": { "queries": ["last Super Bowl winner"] },
      "signature": "abc123..."
    },
    {
      "type": "google_search_result",
      "call_id": "gs_1",
      "result": {
        "search_suggestions": "..."
      },
      "signature": "abc123..."
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "The Kansas City Chiefs won the last Super Bowl.",
          "annotations": [
            {
              "type": "url_citation",
              "url": "https://www.nfl.com/super-bowl",
              "title": "NFL.com",
              "start_index": 4,
              "end_index": 22
            }
          ]
        }
      ]
    }
  ]{{ '</strong>' }},
  "status": "completed"
}
```

:::


### 流式传输

流式传输引入了新的事件类型：

#### 新事件类型

-  `interaction.created`
-  `interaction.completed`
-  `step.start`
-  `step.delta`
-  `step.stop`

`interaction.status_update` 保持不变。它携带新的 `status`（例如 `in_progress` 或 `requires_action`）。每个事件都在 JSON 负载的 `event_type` 字段中标明其类型，与 SSE 的 `event:` 行一致。

`interaction.requires_action` 和 `interaction.failed` 是[网络钩子事件名称](/docs/webhooks#event-catalog)，而 SSE 流通过 `interaction.status_update` 事件报告状态转换。

#### 已弃用的事件类型

以下旧版事件类型已被上面列出的新事件取代：

-  `interaction.start` → `interaction.created`
-  `content.start` → `step.start`
-  `content.delta` → `step.delta`
-  `content.stop` → `step.stop`
-  `interaction.complete` → `interaction.completed`

**流式函数调用**：当你在函数调用中使用流式传输时，`step.start` 事件会提供函数名称，`step.delta` 事件则以部分 JSON 字符串的形式流式传输参数（使用 `arguments_delta`）。你必须累积这些增量才能获得完整参数。这与一元调用不同——在一元调用中你会一次性收到完整的函数调用对象。

#### 示例

#### 旧版（变更前）


:::tabs

@tab Python

```python
# Legacy streaming used content.delta
stream = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain quantum entanglement in simple terms.",
    stream=True,
)

for chunk in stream:
    if chunk.event_type == "content.delta":
        if chunk.delta.type == "text":
            print(chunk.delta.text, end="", flush=True)
```

@tab JavaScript

```javascript
// Legacy streaming used content.delta
const stream = await client.interactions.create({
    model: 'gemini-3.8-flash',
    input: 'Explain quantum entanglement in simple terms.',
    stream: true,
});

for await (const chunk of stream) {
    if (chunk.event_type === 'content.delta') {
        if (chunk.delta.type === 'text') {
            process.stdout.write(chunk.delta.text);
        }
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Explain quantum entanglement in simple terms.",
    "stream": true
  }'
```

```none
// Response (SSE Lines)
// event: interaction.start
// data: {"id": "int_123", "status": "in_progress"}
//
// event: content.start
// data: {"index": 0, "type": "text"}
//
// event: content.delta
// data: {"delta": {"type": "text", "text": "Quantum entanglement is..."}}
//
// event: content.stop
// data: {"index": 0}
//
// event: interaction.complete
// data: {"id": "int_123", "status": "done", "usage": {"total_tokens": 42}}
```

:::


#### 新 schema（变更后）


:::tabs

@tab Python

```python
# Consuming stream and handling new event types
for event in client.interactions.create(
    model="gemini-3.8-flash",
    input="Tell me a story.",
    stream=True,
):
    if event.event_type == "step.delta":  # CHANGED: step.delta instead of content.delta
        if event.delta.type == "text":
            print(event.delta.text, end="")
```

@tab JavaScript

```javascript
// Consuming stream and handling new event types
const stream = await client.interactions.create({
    model: 'gemini-3.8-flash',
    input: 'Tell me a story.',
    stream: true,
});

for await (const event of stream) {
    if (event.event_type === 'step.delta') {  // CHANGED: step.delta instead of content.delta
        if (event.delta.type === 'text') {
            process.stdout.write(event.delta.text);
        }
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Tell me a story.",
    "stream": true
  }'
```

```none
// Response (SSE Lines)
// event: interaction.created
// data: {"interaction": {"id": "int_xyz", "status": "in_progress", "object": "interaction", "model": "gemini-3.8-flash"}, "event_type": "interaction.created"}
//
// event: interaction.status_update
// data: {"interaction_id": "int_xyz", "status": "in_progress", "event_type": "interaction.status_update"}
//
// event: step.start
// data: {"index": 0, "step": {"type": "thought", "signature": "abc123..."}, "event_type": "step.start"}
//
// event: step.stop
// data: {"index": 0, "event_type": "step.stop"}
//
// event: step.start
// data: {"index": 1, "step": {"content": [{"text": "Once upon", "type": "text"}], "type": "model_output"}, "event_type": "step.start"}
//
// event: step.delta
// data: {"index": 1, "delta": {"text": " a time...", "type": "text"}, "event_type": "step.delta"}
//
// event: step.stop
// data: {"index": 1, "event_type": "step.stop"}
//
// event: interaction.completed
// data: {"interaction": {"id": "int_xyz", "status": "completed", "usage": {"total_input_tokens": 10, "total_output_tokens": 5, "total_tokens": 15}}, "event_type": "interaction.completed"} // NEW: Dedicated completion event
```

:::


### 无状态对话历史

如果你在客户端手动管理对话历史（无状态用例），则必须更新串联之前轮次的方式。

- **旧版**：开发者通常从响应中收集 `outputs` 数组，并在下一轮将其放回 `input` 字段中发送。
- **新 schema**：现在应从响应中收集 `steps` 数组，并在下一个请求的 `input` 字段中传递，同时将新的用户轮次作为 `user_input` 步骤追加。

## 输出格式配置：`response_format` 变更

更新后的 API 将所有输出格式控制整合到一个统一的多态 `response_format` 字段中。这将输出配置集中到顶层，并使 `generation_config` 专注于模型行为（如 temperature、top_p 和思考功能）。

### 关键变更

- **API 移除了 `response_mime_type`。** 现在你需要按格式条目在 `response_format` 内指定 MIME 类型。
- **`response_format` 现在是多态对象（或数组）。** 每个条目都有一个 `type` 判别字段（`text`、`audio`、`image`）以及类型专属字段。要请求多种输出模态，请传递格式条目数组。
- **`image_config` 从 `generation_config` 移至 `response_format`。** 现在你在带 `"type": "image"` 的 `response_format` 条目中指定 `aspect_ratio` 和 `image_size` 等图像输出设置。

### 结构化输出（JSON）

新 schema 移除了 `response_mime_type` 字段。取而代之的是，在带 `"type": "text"` 的 `response_format` 对象中指定 MIME 类型和 JSON schema。

#### 旧版（变更前）


:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Summarize this article.",
    response_mime_type="application/json",
    response_format={
        "type": "object",
        "properties": {
            "summary": {"type": "string"}
        }
    },
)

print(interaction.outputs[-1].text)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    model: 'gemini-3.8-flash',
    input: 'Summarize this article.',
    response_mime_type: 'application/json',
    response_format: {
        type: 'object',
        properties: {
            summary: { type: 'string' }
        }
    },
});

console.log(interaction.outputs[-1].text);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Summarize this article.",
    "response_mime_type": "application/json",
    "response_format": {
      "type": "object",
      "properties": {
        "summary": { "type": "string" }
      }
    }
  }'
```

:::


#### 新 schema（变更后）


:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Summarize this article.",
    # response_mime_type is removed -- specify mime_type inside response_format
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": {
            "type": "object",
            "properties": {
                "summary": {"type": "string"}
            }
        }
    },
)

# Print response
print(interaction.output_text)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    model: 'gemini-3.8-flash',
    input: 'Summarize this article.',
    // response_mime_type is removed -- specify mime_type inside response_format
    response_format: {
        type: 'text',
        mime_type: 'application/json',
        schema: {
            type: 'object',
            properties: {
                summary: { type: 'string' }
            }
        }
    },
});

// Print response
console.log(interaction.output_text);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Summarize this article.",
    "response_format": {
      "type": "text",
      "mime_type": "application/json",
      "schema": {
        "type": "object",
        "properties": {
          "summary": { "type": "string" }
        }
      }
    }
  }'
```

:::


### 图像配置

新 schema 从 `generation_config` 中移除了 `image_config`。现在你在带 `"type": "image"` 的 `response_format` 条目中指定图像输出设置。

#### 旧版（变更前）


:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Generate an image of a sunset over the ocean.",
    generation_config={
        "image_config": {
            "aspect_ratio": "1:1",
            "image_size": "1K"
        }
    },
)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    model: 'gemini-3.8-flash',
    input: 'Generate an image of a sunset over the ocean.',
    generation_config: {
        image_config: {
            aspect_ratio: '1:1',
            image_size: '1K'
        }
    },
});
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Generate an image of a sunset over the ocean.",
    "generation_config": {
      "image_config": {
        "aspect_ratio": "1:1",
        "image_size": "1K"
      }
    }
  }'
```

:::


#### 新 schema（变更后）


:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Generate an image of a sunset over the ocean.",
    # image_config is removed from generation_config -- use response_format
    response_format={
        "type": "image",
        "mime_type": "image/jpeg",
        "aspect_ratio": "1:1",
        "image_size": "1K"
    },
)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    model: 'gemini-3.8-flash',
    input: 'Generate an image of a sunset over the ocean.',
    // image_config is removed from generation_config -- use response_format
    response_format: {
        type: 'image',
        mime_type: 'image/jpeg',
        aspect_ratio: '1:1',
        image_size: '1K'
    },
});
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Generate an image of a sunset over the ocean.",
    "response_format": {
      "type": "image",
      "mime_type": "image/jpeg",
      "aspect_ratio": "1:1",
      "image_size": "1K"
    }
  }'
```

:::


### 音频配置

新 schema 用 `"type": "audio"` 的 `response_format` 条目取代 `response_modalities: ["audio"]`。

#### 旧版（变更前）


:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-3.1-flash-tts-preview",
    input="Say cheerfully: Have a wonderful day!",
    response_modalities=["audio"],
    generation_config={
        "speech_config": [
            {"voice": "Kore"}
        ]
    }
)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    model: 'gemini-3.1-flash-tts-preview',
    input: 'Say cheerfully: Have a wonderful day!',
    response_modalities: ['audio'],
    generation_config: {
        speech_config: [
            { voice: 'Kore' }
        ]
    },
});
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.1-flash-tts-preview",
    "input": "Say cheerfully: Have a wonderful day!",
    "response_modalities": ["audio"],
    "generation_config": {
      "speech_config": [
        { "voice": "Kore" }
      ]
    }
  }'
```

:::


#### 新 schema（变更后）


:::tabs

@tab Python

```python
interaction = client.interactions.create(
    model="gemini-3.1-flash-tts-preview",
    input="Say cheerfully: Have a wonderful day!",
    # response_modalities is removed -- use response_format
    response_format={
        "type": "audio"
    },
    generation_config={
        "speech_config": [
            {"voice": "Kore"}
        ]
    }
)
```

@tab JavaScript

```javascript
const interaction = await client.interactions.create({
    model: 'gemini-3.1-flash-tts-preview',
    input: 'Say cheerfully: Have a wonderful day!',
    // response_modalities is removed -- use response_format
    response_format: {
        type: 'audio'
    },
    generation_config: {
        speech_config: [
            { voice: 'Kore' }
        ]
    },
});
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.1-flash-tts-preview",
    "input": "Say cheerfully: Have a wonderful day!",
    "response_format": {
      "type": "audio"
    },
    "generation_config": {
      "speech_config": [
        { "voice": "Kore" }
      ]
    }
  }'
```

要请求多种输出模态（例如文本和音频同时输出），请向 `response_format` 传递格式条目数组，而不是单个对象。

:::


## 如何迁移到新 schema

### SDK 用户

请升级到 Python `google-genai` 2.0.0 或更高版本，或 JavaScript `@google/genai` 2.0.0 或更高版本。这些版本仅支持 `steps` schema，因此请按示例所示更新你的响应解析和 `response_format` 配置。来自 Python 1.x.x 或 JavaScript 1.x.x SDK 版本的 Interactions API 请求会返回 HTTP `400`（`invalid_request`）错误。

### REST API 用户

你无需发送 `Api-Revision` 请求头。所有 Interactions API 请求都使用 `steps` schema，旧版 `outputs` schema 不再可用。发送 `Api-Revision: 2026-05-07` 请求头的请求会返回 HTTP `400`（`invalid_request`）错误。

### 时间线

| 日期 | 阶段 | SDK 用户 | REST API 用户 |
| --- | --- | --- | --- |
| **2026 年 5 月 7 日** | 选择启用 | Python 和 JavaScript SDK 2.0.0 或更高版本开始提供，支持 `steps` schema。 | 发送 `Api-Revision: 2026-05-20` 请求头可将请求选择启用 `steps` schema。旧版 `outputs` schema 仍为默认。 |
| **2026 年 5 月 26 日** | 切换为默认 | 已升级的 SDK 无需任何更改。较旧的 SDK（Python 1.x.x、JavaScript 1.x.x）仍返回旧版响应。 | `steps` schema 成为默认。发送 `Api-Revision: 2026-05-07` 请求头可将请求选择启用旧版 schema。 |
| **2026 年 6 月 8 日** | 停用 | 来自 Python 1.x.x 和 JavaScript 1.x.x SDK 的 Interactions API 调用停止工作。这些版本的请求会返回 HTTP `400`（`invalid_request`）错误。 | API 移除了旧版 `outputs` schema。你无需 `Api-Revision` 请求头，发送 `Api-Revision: 2026-05-07` 请求头会返回 HTTP `400`（`invalid_request`）错误。 |


:::note
2026 年 5 月 7 日之后引入的所有功能都使用 `steps` schema。API 不再支持旧版 `outputs` schema。要使用 Interactions API，请迁移到 `steps` schema。
:::


## 迁移检查清单

### Steps 架构（`steps`）

- 更新代码，从 `steps` 数组而不是 `outputs` 读取响应内容。[查看示例](/docs/interactions-breaking-changes-may-2026#basic-unary)。
- 验证你的代码能同时处理 `user_input` 和 `model_output` 步骤类型。[查看示例](/docs/interactions-breaking-changes-may-2026#basic-unary)。
- （函数调用）更新代码，在 `steps` 数组中查找 `function_call` 步骤。[查看示例](/docs/interactions-breaking-changes-may-2026#function-calling)。
- （服务端工具）更新代码以处理工具特定的步骤（例如 `google_search_call`、`google_search_result`）。[查看示例](/docs/interactions-breaking-changes-may-2026#server-side-tools)。
- （无状态历史）更新历史管理逻辑，在下一个请求的 `input` 字段中传递 `steps` 数组。[查看详情](/docs/interactions-breaking-changes-may-2026#stateless-history)。
- （仅流式传输）更新客户端以监听新的 SSE 事件类型（`interaction.created`、`step.delta` 等）。[查看示例](/docs/interactions-breaking-changes-may-2026#streaming)。

### 输出格式配置（`response_format`）

- 用 `response_format` 内的 `mime_type` 字段替换 `response_mime_type`。[查看示例](/docs/interactions-breaking-changes-may-2026#structured-output)。
- 将现有的 `response_format` JSON schema 包裹在 `{"type": "text", "schema": ...}` 对象中。[查看示例](/docs/interactions-breaking-changes-may-2026#structured-output)。
- （图像生成）将 `image_config` 从 `generation_config` 移至 `response_format` 中的 `{"type": "image", ...}` 条目。[查看示例](/docs/interactions-breaking-changes-may-2026#image-config)。
- （语音生成）用 `response_format` 中的 `{"type": "audio"}` 条目替换 `response_modalities=["audio"]`。[查看示例](/docs/interactions-breaking-changes-may-2026#audio-config)。
- （多模态）请求多种输出模态时，将 `response_format` 从单个对象转换为数组。
