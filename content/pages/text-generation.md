---
title: 文本生成
description: 使用系统指令、多模态输入与流式输出构建可靠的文本生成应用。
updated: 2026-12-11
---

文本生成是 Gemini API 最基础的能力：给定指令与输入，模型返回文本。要做出可用于生产的效果，关键在于写好系统指令、组织好多模态输入，并处理好流式返回。

## 基本调用

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    system_instruction="你是一名严谨的技术编辑，回答时先给结论，再列依据。",
    input="解释一下上下文缓存适合哪些场景。",
)

print(interaction.output_text)
```

- `system_instruction` 定义角色与规则，优先于用户输入。
- `input` 可以是纯文本，也可以是图文交错的内容数组。
- 多轮对话时，复用同一会话即可保留历史（见 [Interactions API](/docs/interactions-overview)）。

## 多模态输入

在 `input` 中按顺序组合文本与媒体：

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "这张图里的错误是什么？"},
        {"type": "image", "uri": "https://example.com/screenshot.png"},
        {"type": "text", "text": "请用列表指出，并给出修改建议。"},
    ],
)
```

支持的媒体类型包括图像、音频、视频与 PDF/Office 文档。媒体越大，消耗的输入 token 越多。

## 控制输出

| 目标 | 做法 |
| --- | --- |
| 更长输出 | 提高最大输出 token；使用「逐步展开」提示 |
| 更短输出 | 明确字数或要点数；设置较低的最大输出 |
| 固定格式 | 使用[结构化输出](/docs/structured-output) |
| 更快首字 | 使用[流式输出](/docs/streaming) |
| 更强推理 | 选择 Carbon 模型，或要求模型先列思考提纲 |

## 常用提示模式

1. **先结论后依据**：适合报告与评审意见。
2. **角色 + 约束 + 示例**：适合风格统一的文案。
3. **分步指令**：复杂任务拆成「分析 → 方案 → 校验」三段提示。
4. **自检**：要求模型在结尾检查是否遗漏约束条件。

:::tip
把稳定的规则放进系统指令，把每次变化的内容放进用户输入。这样配合上下文缓存可以显著降低重复成本。
:::

## 相关页面

:::cards
- [提示词工程](/docs/prompting-strategies) — 系统化的提示词方法。
- [结构化输出](/docs/structured-output) — 让输出可直接被程序消费。
- [文档理解](/docs/document-processing) — 处理 PDF 与 Office 文件。
- [流式输出](/docs/streaming) — 实时呈现生成结果。
:::
