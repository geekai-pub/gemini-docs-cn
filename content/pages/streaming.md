---
title: 流式输出
description: 实时接收增量文本、思考过程与工具调用事件，提升交互体验。
updated: 2026-12-11
---

流式输出把生成结果拆成事件逐个推送：用户不必等待整段完成，首字延迟显著降低；长输出场景也能边生成边处理。

## 开启流式

```python
from google import genai

client = genai.Client()

stream = client.interactions.create(
    model="gemini-4-hydrogen",
    input="写一篇 800 字的雨林徒步游记",
    stream=True,
)

for event in stream:
    if event.type == "text.delta":
        print(event.text, end="", flush=True)
```

REST 场景使用 SSE（`text/event-stream`）接收同样的事件流。

## 事件类型

| 事件 | 内容 |
| --- | --- |
| `text.delta` | 增量文本片段 |
| `thought.delta` | 模型的思考片段（如模型支持展示） |
| `tool_call` | 工具调用请求 |
| `usage` | token 用量统计 |
| `done` | 生成结束 |

事件的具体命名可能随版本调整，处理时应忽略未知类型，保证向前兼容。

## 前端接入

1. 后端代理事件流，避免把 API 密钥暴露给浏览器。
2. 使用 `fetch` + `ReadableStream` 或 SSE 库解析事件。
3. 增量渲染 Markdown，注意未闭合的代码块与列表。
4. 支持中断：用户离开或点击停止时取消请求。

## 取消与超时

- 长连接需要设置读超时，并处理半开连接。
- 取消后释放资源，不要继续消费已取消的流。
- 对工具调用的流式事件，按 `tool_call_id` 聚合参数后再执行。

## 流式 + 结构化输出

结构化输出同样可以流式返回（增量 JSON 片段）。此时不要直接解析不完整的 JSON，应等待完整对象或使用增量解析器。

:::tip
流式 ≠ 更快完成：总耗时基本不变，但感知延迟大幅降低。对「先看到字」敏感的产品优先启用。
:::

## 相关页面

:::cards
- [Interactions API](/docs/interactions-overview) — 会话与输出格式。
- [Live 最佳实践](/docs/live-api/best-practices) — 语音场景的低延迟。
- [提示词工程](/docs/prompting-strategies) — 结合流式的提示设计。
:::
