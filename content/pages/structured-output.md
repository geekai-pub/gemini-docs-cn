---
title: 结构化输出
description: 使用 JSON Schema 约束模型输出，获得可直接入库和渲染的结构化数据。
updated: 2026-12-11
---

结构化输出让模型严格按照你给定的 JSON Schema 返回数据，省去脆弱的字符串解析与重试逻辑。适合信息抽取、表单填充、分类结果与 API 响应生成。

## 定义输出结构

在请求中提供 `response_format`，模型会按 schema 返回 JSON：

```python
from google import genai

client = genai.Client()

schema = {
    "type": "object",
    "properties": {
        "sentiment": {"type": "string", "enum": ["positive", "neutral", "negative"]},
        "confidence": {"type": "number"},
        "keywords": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["sentiment", "confidence", "keywords"],
}

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="请分析这条评论的情感：物流很快，但包装有破损。",
    response_format={
        "type": "json_schema",
        "json_schema": schema,
    },
)

import json
data = json.loads(interaction.output_text)
print(data["sentiment"], data["confidence"])
```

## Schema 设计建议

- **字段少而清晰**：字段越多，模型越容易在边缘情况出错。
- **用枚举约束取值**：把分类值固定为 `enum`，避免同义词漂移。
- **必填与可选分开**：确实可缺省的字段不要放进 `required`。
- **嵌套不超过三层**：更深的结构建议拆成多次调用。
- **字段名用英文**：内部字段用英文更稳定；展示文本可以放在字符串字段中。

## 抽取复杂对象

```text
从简历文本中抽取候选人的教育经历，返回 JSON：
- schools: 学校名称数组
- degrees: 学位数组
- years: 起止年份数组
找不到的字段返回 null，不要编造。
```

配合上方 schema 使用，即可得到可直接入库的结果。

## 常见问题

| 现象 | 原因 | 解决 |
| --- | --- | --- |
| 返回的 JSON 缺字段 | 字段未被标记为必填，或提示未强调 | 放入 `required` 并在指令中重申 |
| 数值超出范围 | schema 未限制 | 使用 `minimum` / `maximum` |
| 混入解释文字 | 请求未使用结构化模式 | 确认 `response_format` 生效 |
| 长文本被截断 | 输出超限 | 提高最大输出或分块抽取 |

:::note
并非所有 JSON Schema 关键字都被支持。使用前请查阅 API 参考中的 schema 支持清单，避免使用不被识别的关键字。
:::

## 相关页面

:::cards
- [函数调用](/docs/function-calling) — 让模型调用工具而不是直接输出数据。
- [文档理解](/docs/document-processing) — 从 PDF 中抽取结构化字段。
- [Token 计数](/docs/tokens) — schema 与输出同样消耗 token。
:::
