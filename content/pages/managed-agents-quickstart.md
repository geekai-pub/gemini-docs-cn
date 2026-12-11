---
title: 智能体快速开始
description: 用一次请求让托管智能体完成调研、写代码与生成文件。
updated: 2026-12-11
---

本页带你发出第一个 Managed Agents 请求。智能体会在托管环境中规划任务、执行动作，并返回结果。

## 前置条件

- 已创建 API 密钥。
- SDK 版本支持 Interactions API 与托管智能体（建议使用最新版 `google-genai`）。
- Python 或 JavaScript 环境。

## 第一个智能体请求

:::tabs
@tab Python
```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input=(
        "调研三个可持续时尚品牌，对比它们的材料与价格档位，"
        "并在 analysis.html 中生成一个可交互的对比看板。"
    ),
    environment="remote",
)

print(interaction.output_text)
```
@tab JavaScript
```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const interaction = await ai.interactions.create({
  agent: "antigravity-preview-09-2026",
  input:
    "调研三个可持续时尚品牌，对比它们的材料与价格档位，并在 analysis.html 中生成一个可交互的对比看板。",
  environment: "remote",
});

console.log(interaction.output_text);
```
:::

## 你会得到什么

- **执行过程**：智能体会自行拆分步骤，可能包含搜索、写文件、运行命令。
- **产出物**：生成的文件位于托管沙箱中，可通过返回的引用访问。
- **总结**：`output_text` 包含任务完成情况与关键结论。

## 观察执行过程

长任务建议开启流式事件，实时查看智能体在做什么：

```python
stream = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="分析这份销售数据并生成图表",
    environment="remote",
    stream=True,
)

for event in stream:
    print(event.type, event.summary)
```

## 任务描述技巧

1. **明确产出**：告诉智能体最终交付物是什么（文件、报告、表格）。
2. **给出约束**：数据来源、格式要求、时间范围。
3. **控制范围**：一次只安排一个主目标，复杂任务拆成多次调用。
4. **要求自检**：让智能体在结束前检查产出物是否满足要求。

:::warning
托管智能体可以在沙箱中执行代码。不要让它接触真实生产凭据；需要连接外部服务时，使用独立的、最小权限的凭据。
:::

## 相关页面

:::cards
- [智能体概览](/docs/agents) — 理解 Agent、Environment 与 Hooks。
- [构建托管智能体](/docs/custom-agents) — 自定义指令与工具。
- [流式输出](/docs/streaming) — 实时事件的结构。
:::
