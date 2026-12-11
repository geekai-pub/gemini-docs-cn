---
title: 文档理解
description: 将 PDF、Office 与纯文本交给 Gemini 分析、总结与问答。
updated: 2026-12-11
---

Gemini 模型可以直接理解 PDF、Word、Excel、PowerPoint 等文档的版式与内容，适合合同审阅、论文精读、报告生成与长篇问答。

## 输入方式

| 方式 | 适用场景 | 说明 |
| --- | --- | --- |
| 内联数据 | 小文件（几 MB 以内） | 将文件字节直接放入请求 |
| Files API | 大文件或复用文件 | 先上传获得 URI，再在多个请求中引用 |
| URL 输入 | 公开可访问的文件 | 通过 URL 上下文工具获取 |

## 上传并分析 PDF

```python
from google import genai

client = genai.Client()

file = client.files.upload(file="report.pdf")

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input=[
        {"type": "file", "uri": file.uri},
        {"type": "text", "text": "总结这份报告的核心结论，并列出三处数据风险。"},
    ],
)

print(interaction.output_text)
```

## 处理长文档

- 扫描版 PDF 会被当作图像处理，消耗的 token 更多；必要时先做 OCR 或在提示中说明只关注特定页面。
- 对几十页以上的文档，建议先用较短提示让模型生成目录与摘要，再针对章节追问。
- 多文档对比时，把文档作为数组输入，并在提示词中明确对比维度。

## 引用与溯源

要求模型在回答中标注来源页码或章节，例如：

```text
回答规则：
1. 每个结论后用 [页码] 标注出处。
2. 找不到依据时回答「文档中未提及」，不要猜测。
```

这能显著减少幻觉，也方便人工复核。

## Token 估算

文档按页和版式计算 token。图片较多、排版复杂的文档消耗更高。接入前用 [Token 计数](/docs/tokens) 估算典型文档的规模，再决定是否启用[上下文缓存](/docs/caching)。

:::warning
上传的文件会暂存在服务端，并按保留策略过期。涉及敏感信息时请阅读官方数据处理条款，必要时在发送前脱敏。
:::

## 相关页面

:::cards
- [文件搜索](/docs/file-search) — 对文档库建立可检索索引。
- [长上下文](/docs/long-context) — 1M 上下文的使用策略。
- [结构化输出](/docs/structured-output) — 从文档中抽取结构化字段。
:::
