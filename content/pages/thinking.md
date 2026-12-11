---
title: 思考
description: 理解 Gemini 的思考步骤、thinking_level 等级、思考摘要、签名与计费方式。
updated: 2026-12-11
---

思考（thinking）让模型在给出答案之前先在内部推理。对编码、数学、数据分析这类需要多步规划的任务，它带来的质量提升非常明显。在 Interactions API 中，这些内部推理以独立的 `thought` 步骤出现在 `steps` 数组里，与用户输入、模型输出、函数调用按时间顺序交错。

## 一个 thought 步骤长什么样

| 字段 | 是否必填 | 说明 |
| --- | --- | --- |
| `signature` | 是 | 内部推理状态的加密表示。即使模型几乎没推理，这个字段也存在 |
| `summary` | 否 | 推理过程的可读摘要（文本和/或图像）。是否为空取决于 `thinking_summaries` 配置、推理量以及内容类型 |

:::note
两个 API 对思考的处理方式不同：`generateContent` 没有独立的 thought 区块，签名是挂在任意 part 上的元数据（例如某个 `functionCall` 或回复的最后一段）；Interactions API 则把思考提升为一等公民，签名只出现在 `thought` 步骤与内置工具步骤（如 `google_search_call` / `google_search_result`）中，不会粘在用户输入、模型输出或普通函数调用上。
:::

## 发起一次带思考的请求

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="求前 50 个质数的和。",
)
print(interaction.output_text)
```

不配置任何参数时，模型按自己的默认等级思考。

## 用 thinking_level 控制深度

`thinking_level` 是调节质量、延迟与花费的主要旋钮：

| 模型 | 默认 | 支持等级 |
| --- | --- | --- |
| `gemini-4-carbon` | 开启（`medium`） | `low`、`medium`、`high` |
| `gemini-4-argon` | 开启（`medium`） | `low`、`medium`、`high` |
| `gemini-4-neon` | 开启（`high`） | `low`、`medium`、`high`、`xhigh` |
| `gemini-4-hydrogen` | 开启（`high`） | `low`、`medium`、`high`、`xhigh` |
| `gemini-3.8-flash` | 开启（`medium`） | `low`、`medium`、`high` |
| `gemini-3.6-flash` | 开启（`medium`） | `minimal`、`low`、`medium`、`high` |
| `gemini-3.5-flash-lite` | 开启（`minimal`） | `minimal`、`low`、`medium`、`high` |
| `gemini-nano-banana-3` | 开启（`medium`） | `minimal`、`medium`、`high` |

## 各等级的含义

| 等级 | 特点 | 典型用途 |
| --- | --- | --- |
| `minimal` | 接近关闭，延迟最低 | 高吞吐分类、抽取、路由；Gemini 4 与 3.8 Flash 不支持 |
| `low` | token 最少 | 快速对话、高并发处理；智能体任务仍可用 |
| `medium` | 更省 token、响应更快 | 交互式编码、实时 UI 原型、对话式工具调用 |
| `high` | 平衡 | Gemini 4 Neon / Hydrogen 的默认值；Gemini 4 Carbon / Argon 与 Gemini 3 的最高档 |
| `xhigh` | token 最多、推理最深 | 仅 Neon / Hydrogen；留给 `high` 仍不够的多步难题 |

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="审计这段支付重试队列的竞态问题并重写锁逻辑。",
    generation_config={"thinking_level": "xhigh"}
)
```

:::tip
评测时请把 `max_output_tokens` 设得足够高，让四个等级都跑完整；然后挑满足质量线的最低等级。`xhigh` 在简单的 JSON 抽取上反而容易过度思考、耗尽输出预算。
:::

## 打开思考摘要

默认只返回最终答案。让模型把推理摘要一起吐出来，调试提示词会方便很多：

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="前 50 个质数的和是多少？",
    generation_config={"thinking_summaries": "auto"}
)

for step in interaction.steps:
    if step.type == "thought":
        print("思考摘要：")
        if step.summary:
            for block in step.summary:
                if block.type == "text":
                    print(block.text)
    elif step.type == "model_output":
        for block in step.content:
            if block.type == "text":
                print("答案：")
                print(block.text)
```

## 输出预算：64K 与 32K

- 输入、思考、输出共享同一个 1,048,576 token 的窗口。`max_output_tokens` 是「思考 + 输出」的合计上限；若输入加该上限超过 1,048,576，服务端会自动把上限压到剩余空间。
- `background=False` 时默认上限为 65,536 token：Neon / Hydrogen 的流式与非流式单跳都是 65,536；Carbon / Argon 的非流式单跳只有 32,768。
- 要突破 65,536，把 `max_output_tokens` 调大并配合 `background=True` 或客户端续写，详见[长解码](/docs/long-decode)。

## 思考签名：有状态与无状态

签名是维持多轮推理连续性的关键。

- **有状态模式（推荐）**：设置 `store: true` 并在后续回合传 `previous_interaction_id`，服务端自动保存与回传所有思考块和签名，你无需处理。
- **无状态模式**：自己管理历史时，必须把收到的 `thought` 块**原样**回传，不得删除或编辑；切换模型时也要回传上一个模型的思考块，兼容性由后端处理。

:::important
内置工具（如 Google 搜索）的调用与结果块可能带有各自独立的签名。无状态模式下，这些工具结果签名也要一并回传，否则推理链会断。
:::

## 计费

开启思考后，费用 = 输出 token + 思考 token。思考 token 通过 `total_thought_tokens` 读取：

```python
print("Thoughts tokens:", interaction.usage.total_thought_tokens)
print("Output tokens:", interaction.usage.total_output_tokens)
```

## 最佳实践

- **看摘要定位问题**：失败案例先读思考摘要，往往能发现提示词的歧义或缺失的上下文。
- **按难度分档**：事实查询用 `minimal` / `low`，概念比较用默认档，复杂编码与多步规划用最高档。
- **长输出场景反向约束**：明确告诉模型「直接给结果，不要展开推理」，比单纯加预算更省钱。
- **别在同一请求里混用 `thinking_budget` 与 `thinking_level`**：旧参数仍兼容，但官方推荐统一用字符串枚举。

## 相关页面

- [思考签名](/docs/thought-signatures) — Interactions API 下的简化模型。
- [长解码](/docs/long-decode) — 突破 64K 输出的方法。
- [选择模型](/docs/choosing-a-model) — 推理深度与成本权衡。
- [提示策略](/docs/prompting-strategies) — 不靠参数也能提升质量。
