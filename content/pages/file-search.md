---
title: 文件搜索
description: 建立托管文档索引，让模型检索你的私有资料并给出引用。
updated: 2026-12-11
---

文件搜索（File Search）是托管式的检索增强：你上传文档、建立索引，模型在回答时自动检索相关片段。相比自建向量库，它省去了切分、嵌入与检索服务的维护。

## 工作流程

```text
上传文档 → 建立索引 → 发起提问 → 自动检索相关片段 → 带引用的回答
```

## 建立索引

```python
from google import genai

client = genai.Client()

store = client.file_search_stores.create(name="产品知识库")

client.file_search_stores.upload_to_file_search_store(
    file_search_store_name=store.name,
    file="manual.pdf",
    config={"display_name": "产品手册"},
)
```

对多个文件重复上传，直到资料齐全。

## 提问

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="保修期是多长？哪些情况不在保修范围内？",
    tools=[{
        "type": "file_search",
        "file_search_store_names": [store.name],
    }],
)

print(interaction.output_text)
```

回答会附带命中的文档片段与来源，便于核对。

## 文档准备建议

- **按主题拆分**：一个知识库对应一个领域，减少跨库干扰。
- **清理版式**：表格与多栏排版会影响切分质量，必要时先转成结构化文本。
- **更新策略**：文档更新后重新上传并替换旧版本，避免答案引用过期内容。
- **权限边界**：不同权限的资料放入不同知识库，按用户授权选择可检索的库。

## 与嵌入方案对比

| 维度 | 文件搜索 | 自建向量库 |
| --- | --- | --- |
| 维护成本 | 低，托管索引 | 需维护切分、嵌入与检索 |
| 灵活性 | 标准检索流程 | 可定制排序与混合检索 |
| 可移植性 | 依赖平台 | 可迁移到任意环境 |
| 适合规模 | 中小型知识库 | 大规模、复杂权限体系 |

:::note
文件搜索的存储与检索会产生相应费用，且随时间累积。定期清理不再使用的索引与文件。
:::

## 相关页面

:::cards
- [嵌入](/docs/embeddings) — 自建检索管线的方案。
- [文档理解](/docs/document-processing) — 单文档直接分析。
- [工具概览](/docs/tools) — 与搜索、代码执行组合。
:::
