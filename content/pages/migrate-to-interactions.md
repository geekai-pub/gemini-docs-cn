---
title: 迁移到 Interactions API
description: 将 generateContent 调用改写为 Interactions API 的实用对照，涵盖输入输出、多轮、多模态、工具调用与流式。
updated: 2026-12-11
---

本页面向已有 `generateContent` 代码的开发者，说明如何迁移到 Interactions API。`generateContent` 仍受支持，但新项目建议直接使用 Interactions API：它为智能体流程、服务端会话状态与复杂的多模态多轮对话而设计，同时也能处理简单的单轮请求。

## 为什么要迁移

- **服务端历史管理**：默认保存交互（`store=true`），下一轮只需携带 `previous_interaction_id`；需要无状态时传 `store=false`。
- **可观测的执行步骤**：响应是一串带类型的 `steps`，便于调试、回放与渲染中间事件。
- **面向智能体**：多步工具使用、编排与推理过程以结构化步骤呈现。

## 概念对照

| generateContent | Interactions API |
| --- | --- |
| `contents` | `input` |
| `candidates[0].content.parts` | `steps` 中的 `model_output` |
| `response_mime_type` + `response_schema` | `response_format` |
| `:streamGenerateContent` 端点 | 同一端点加 `"stream": true` |

## 基础请求

```python
from google import genai
client = genai.Client()
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Tell me a joke.",
)
print(interaction.output_text)
```

REST 返回的资源包含时间线：`user_input` 记录输入，`model_output` 记录回复。`output_text` 只拼接模型回复末尾连续的文本块；若回复中间夹着思考、图像或工具调用，需要遍历 `steps`，以免丢失靠前的文本。

## 多轮对话

不再手动维护 `contents` 数组，把上一轮的 `id` 传给 `previous_interaction_id`：

```python
first = client.interactions.create(
    model="gemini-4-hydrogen", input="Hi, my name is Phil."
)
second = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=first.id,
    input="What is my name?",
)
```

`input` 接受内容数组，文本与图片、视频等模态可以混合排列；输出侧从 `model_output` 步骤的 `content` 读取对应类型条目，解析方式与输入一致。

## 结构化输出

输出格式控制移到顶层 `response_format`；请求多种输出类型时传入格式对象数组：

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Give me a recipe for chocolate chip cookies.",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": Recipe.model_json_schema(),
    },
)
```

## 服务端工具

使用 Google 搜索等内置工具时，调用与结果分别成为 `google_search_call`、`google_search_result` 步骤。引用不再是独立元数据里的字符区间，而是文本条目自带的 `annotations`：

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Who won Euro 2024?",
    tools=[{"type": "google_search"}],
)
for step in interaction.steps:
    if step.type == "model_output":
        print(step.content[0].text, step.content[0].annotations)
```

## 函数调用

工具声明仍在 `tools` 中，调用与结果改为独立步骤。执行函数后用 `function_result` 续写交互，并通过 `call_id` 关联调用步骤：

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=interaction.id,
    input=[{
        "type": "function_result",
        "call_id": call_step.id,
        "name": call_step.name,
        "result": [{"type": "text", "text": "52°F and rain"}],
    }],
)
```

其中 `call_step` 是响应中类型为 `function_call` 的步骤；`tools` 的声明方式与 `generateContent` 类似。

## 流式输出

流式使用同一接口加 `stream=True`，事件通过 SSE 推送，类型包括 `interaction.created`、`interaction.completed`、`step.start`、`step.delta`、`step.stop`。文本与媒体增量在 `step.delta` 中到达，函数参数则以 `arguments_delta` 逐段推送。

函数调用的参数在流式模式下需要自行累积为完整 JSON；非流式调用则一次返回完整 `function_call`。

:::note
参数结构、步骤类型与事件名在版本间调整过。若从早期 `v1beta` 升级，请同时阅读 [Interactions 破坏性变更（2026-05）](/docs/interactions-breaking-changes-may-2026)。
:::

## 相关页面

- [Interactions API 概览](/docs/interactions-overview)：核心概念与完整能力。
- [函数调用](/docs/function-calling)：工具声明与调用循环。
- [流式输出](/docs/streaming)：事件处理与增量渲染。
- [后台执行](/docs/background-execution)：长任务的 `background` 模式。
