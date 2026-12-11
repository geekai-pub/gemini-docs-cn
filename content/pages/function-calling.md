---
title: 函数调用
description: 声明工具函数，让模型在需要时请求调用你的代码与数据。
updated: 2026-12-11
---

函数调用（Function Calling）让模型与外部世界交互：你把可用的函数「声明」给模型，模型在需要时返回调用请求，你的程序执行后把结果回传，模型再基于结果继续作答。

## 工作流程

```text
用户提问
   │
   ▼
模型判断是否需要调用函数
   │ 需要
   ▼
返回函数名与参数（JSON）
   │
   ▼
你的服务执行函数，把结果回传
   │
   ▼
模型整合结果，生成最终回答
```

## 声明工具

```python
from google import genai

client = genai.Client()

get_weather = {
    "name": "get_weather",
    "description": "查询指定城市的实时天气",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {"type": "string", "description": "城市名称，如 Beijing"},
            "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
        },
        "required": ["city"],
    },
}

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="北京现在多少度？",
    tools=[{"type": "function", "function": get_weather}],
)
```

## 处理调用请求

模型返回工具调用后，按顺序处理：

1. 读取函数名与参数。
2. 校验参数（长度、类型、权限），拒绝不合法调用。
3. 执行函数。
4. 将结果回传给模型，继续会话。

```python
for call in interaction.output_tool_calls or []:
    if call.name == "get_weather":
        result = run_weather(call.arguments["city"])
        interaction = client.interactions.create(
            model="gemini-4-hydrogen",
            previous_interaction_id=interaction.id,
            tool_results=[{"tool_call_id": call.id, "output": result}],
        )
```

## 设计原则

- **描述要具体**：函数的 `description` 决定模型何时调用它，写清用途、副作用与返回格式。
- **参数做枚举**：能枚举的参数不要用自由文本。
- **幂等优先**：模型可能重复请求同一调用，写操作要幂等或先确认。
- **并行调用**：模型可以一次返回多个工具调用，可以并行执行以降低延迟。
- **限制工具数量**：工具过多会增加误用概率，按场景裁剪。

## 与结构化输出的区别

| 能力 | 用途 |
| --- | --- |
| 结构化输出 | 让模型的最终回答符合固定格式 |
| 函数调用 | 让模型在回答过程中获取外部数据或执行操作 |

两者可以组合：模型先调用工具取数，再以结构化格式输出结果。

:::warning
不要把危险操作（转账、删除数据、对外发消息）直接暴露给模型。执行前加入人工确认或白名单校验。
:::

## 相关页面

:::cards
- [Google 搜索](/docs/google-search) — 内置的联网工具。
- [代码执行](/docs/code-execution) — 在沙箱中运行模型生成的代码。
- [组合工具](/docs/tools) — 同时使用内置工具与自定义函数。
:::
