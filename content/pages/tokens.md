---
title: Token 计数
description: 在发送请求前统计 token，控制成本并避免超出上下文上限。
updated: 2026-12-11
---

Token 是计费与上下文长度的单位。提前统计 token 能帮你：估算成本、裁剪过长的输入、选择合适大小的模型，以及避免请求因超限被拒绝。

## 使用 count_tokens

```python
from google import genai

client = genai.Client()

count = client.models.count_tokens(
    model="gemini-4-carbon",
    contents="你的提示词或文档内容……",
)

print(count.total_tokens)
```

对于带文件或多模态内容的请求，把同样的 `contents` 交给 `count_tokens` 即可，无需单独按模态估算。

## 粗估规则

| 内容 | 粗略估算 |
| --- | --- |
| 英文文本 | 约 4 个字符 ≈ 1 token |
| 中文文本 | 约 1–2 个汉字 ≈ 1 token |
| 图像 | 按分辨率切片计费，小图数百 token 起 |
| PDF 页面 | 版式越复杂，token 越多 |
| 音视频 | 按采样时长换算 |

:::note
上表仅用于快速心算。正式估算请调用 `count_tokens`，以返回结果为准。
:::

## 在什么环节计数

1. **请求前**：预估输入规模，超限时先裁剪或分段。
2. **缓存前**：判断长文档是否值得建立[上下文缓存](/docs/caching)。
3. **批处理前**：统计整个批次的输入量，估算成本。
4. **上线后**：结合响应中的 usage 字段核对实际消耗。

## 控制输入规模

- 删除重复示例与冗余说明。
- 长文档先摘要，再针对章节提问。
- 多轮对话裁剪早期历史，或使用会话压缩。
- 图像降低分辨率（在不影响任务的前提下）。

## 控制输出规模

- 设置合理的最大输出 token。
- 明确要求「用 5 条要点回答」，减少自由发挥。
- 结构化输出通常比散文更短、更稳定。

:::tip
把「输入 token 预算」写进系统指令，例如「回答不超过 300 字」，能显著降低输出成本。
:::

## 相关页面

:::cards
- [价格](/docs/pricing) — 把 token 换算成费用。
- [上下文缓存](/docs/caching) — 长输入的复用方案。
- [长上下文](/docs/long-context) — 1M 上下文的组织策略。
:::
