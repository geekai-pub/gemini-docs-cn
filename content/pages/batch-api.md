---
title: Batch API
description: 用异步批处理完成大规模离线任务，通常可节省约一半费用。
updated: 2026-12-11
---

Batch API 面向「量大、时效要求低」的任务：把成百上千条请求打包提交，异步获取结果。批处理通常享有显著的价格折扣，代价是需要等待任务完成。

## 适用场景

- 批量内容分类、打标与清洗
- 大批量文档摘要与翻译
- 离线评测集回归
- 历史数据补跑

不适合：实时对话、需要立即拿到结果的请求。

## 提交批处理任务

批处理以 JSONL 文件描述请求列表，每行一个请求：

```json
{"custom_id": "req-001", "request": {"model": "gemini-4-hydrogen", "input": "给这条评论分类：物流很快，包装破损。"}}
{"custom_id": "req-002", "request": {"model": "gemini-4-hydrogen", "input": "给这条评论分类：颜色和图片一致，满意。"}}
```

```python
from google import genai

client = genai.Client()

batch = client.batches.create(
    model="gemini-4-hydrogen",
    src="requests.jsonl",
    config={"display_name": "评论分类-批次1"},
)

print(batch.name, batch.state)
```

## 获取结果

1. 定期查询任务状态，或使用 [Webhooks](/docs/webhooks) 接收完成通知。
2. 完成后下载结果文件，按 `custom_id` 与原始请求对应。
3. 失败的条目会带有错误信息，可修复后重新提交。

```python
batch = client.batches.get(name=batch.name)
if batch.state == "SUCCEEDED":
    client.batches.download(name=batch.name, dest="results.jsonl")
```

## 最佳实践

- **控制批次规模**：单批过大时失败重试成本高，建议按业务维度分批。
- **可重试设计**：消费结果时以 `custom_id` 幂等处理。
- **估算时长**：批处理不保证完成时间，UI 上应提示「稍后推送结果」。
- **区分优先级**：紧急数据不要走批处理，用在线接口或优先推理。

:::note
批处理的折扣比例与完成时间随服务策略变化，以官方价格页与 API 文档为准。
:::

## 相关页面

:::cards
- [优化概览](/docs/optimization) — 与其他优化手段的组合。
- [Webhooks](/docs/webhooks) — 任务完成事件通知。
- [Token 计数](/docs/tokens) — 提前估算批次规模。
:::
