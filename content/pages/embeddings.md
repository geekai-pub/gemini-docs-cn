---
title: 嵌入
description: 用 Gemini Embedding 将文本转换为向量，构建语义检索与 RAG 应用。
updated: 2026-12-11
---

嵌入（Embeddings）把文本映射为高维向量，语义相近的文本在向量空间中距离更近。它是语义搜索、聚类、去重与检索增强生成（RAG）的基础。

## 典型用途

- **语义搜索**：按含义而不是关键词匹配文档。
- **RAG**：检索相关资料后交给生成模型作答。
- **聚类与分类**：对客服工单、评论、文章自动分组。
- **去重**：发现语义重复的内容。

## 生成嵌入

:::tabs
@tab Python
```python
from google import genai

client = genai.Client()

result = client.models.embed_content(
    model="gemini-embedding",
    contents=[
        "退款政策：购买后 30 天内可无理由退款。",
        "如何申请退款？",
        "今天天气不错。",
    ],
)

for embedding in result.embeddings:
    print(len(embedding.values))
```
@tab REST
```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding:embedContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "models/gemini-embedding",
    "content": { "parts": [{ "text": "退款政策：购买后 30 天内可无理由退款。" }] }
  }'
```
:::

## 构建一个检索流程

1. **切分文档**：按语义边界切成 300–800 字的片段，保留重叠部分。
2. **离线索引**：为每个片段生成嵌入，写入向量数据库（如 pgvector、FAISS、Pinecone）。
3. **在线检索**：将用户问题向量化，取回最相似的 Top-K 片段。
4. **拼装上下文**：把片段与问题一起交给 Gemini 生成回答，并附上引用来源。

```python
import math

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb)

# 假设 chunks 与 query 已完成向量化
ranked = sorted(chunks, key=lambda c: cosine(query_vec, c.vec), reverse=True)
top = ranked[:5]
```

## 最佳实践

- **查询与文档用相同模型**：不同模型的向量空间不可比较。
- **归一化**：做余弦相似度前先归一化向量，减少长度偏差。
- **批处理**：一次请求提交多个文本，提高吞吐。
- **评估召回率**：用人工标注的「问题 → 正确片段」集检验检索质量，再调整切分策略。

:::note
嵌入模型有输入 token 上限与单请求条数限制，具体数值见模型页。超长文本请先切分再向量化。
:::

## 相关页面

:::cards
- [文件搜索](/docs/file-search) — 托管式检索，无需自建向量库。
- [长上下文](/docs/long-context) — 适合一次性分析的场景。
- [Token 计数](/docs/tokens) — 估算嵌入前的输入规模。
:::
