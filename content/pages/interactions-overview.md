---
title: Interactions API
description: 理解 Gemini API 的默认接口：会话状态、输入输出与从 generateContent 迁移。
updated: 2026-12-11
---

Interactions API 自 2026 年 6 月起成为 Gemini API 的默认接口。它把一次「输入 → 模型处理 → 输出」抽象为 Interaction 资源，统一了文本、工具调用、媒体生成与智能体任务的调用方式。

## 核心概念

| 概念 | 说明 |
| --- | --- |
| Interaction | 一次交互记录，包含输入、输出与状态 |
| input | 文本或多模态内容数组 |
| output_text | 文本输出 |
| output_tool_calls | 工具调用请求 |
| previous_interaction_id | 引用上一次交互，延续会话 |
| response_format | 约束输出类型（文本、JSON、图像等） |

## 基本调用

```python
from google import genai

client = genai.Client()

first = client.interactions.create(
    model="gemini-4-hydrogen",
    input="我在计划一次三天的杭州旅行。",
)

second = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=first.id,
    input="第二天想安排亲子活动，给个方案。",
)

print(second.output_text)
```

会话状态保存在服务端，客户端不需要手动拼接历史消息。

## 从 generateContent 迁移

旧接口 `generateContent` 仍然可用，但新项目应使用 Interactions。迁移时的对应关系：

| generateContent | Interactions |
| --- | --- |
| `contents` 消息数组 | `input` 内容数组或 `previous_interaction_id` |
| `systemInstruction` | `system_instruction` |
| `generationConfig.maxOutputTokens` | 请求级输出配置 |
| `tools` / 函数调用回填 | `tools` + `tool_results` |
| 自行维护对话历史 | 服务端会话 + `previous_interaction_id` |

迁移步骤：

1. 升级 SDK 到支持 Interactions 的版本。
2. 把「拼接历史」的代码替换为交互 ID 续接。
3. 逐条迁移提示词与工具声明，保持行为一致。
4. 用回归集对比迁移前后的输出。

## 流式交互

设置 `stream=True` 后，响应变成事件流：增量文本、思考片段、工具调用与完成事件依次到达。详见[流式输出](/docs/streaming)。

## 错误与重试

- **4xx**：请求本身有问题（参数、鉴权、配额），修正后再试。
- **5xx**：服务端瞬时问题，指数退避重试。
- **工具调用回传**：确保 `tool_call_id` 一一对应，否则会话会报错。

:::tip
把稳定的系统指令与参考资料抽出来做[上下文缓存](/docs/caching)，Interactions 会话可以引用缓存内容，进一步降低成本。
:::

## 相关页面

:::cards
- [流式输出](/docs/streaming) — 事件的类型与处理。
- [OpenAI 兼容](/docs/openai) — 用 OpenAI SDK 调用。
- [智能体快速开始](/docs/managed-agents-quickstart) — 用 Interactions 驱动托管智能体。
:::
