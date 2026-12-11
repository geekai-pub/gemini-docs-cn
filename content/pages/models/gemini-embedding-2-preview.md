---
title: Gemini Embedding 2 preview model
description: 已弃用的多模态嵌入预览模型，自 2026 年 11 月 6 日起请求将路由到 Gemini Embedding 2。
updated: 2026-12-11
---

:::warning
Gemini Embedding 2 Preview（`gemini-embedding-2-preview`）已[弃用](/docs/deprecations#embedding-deprecated-models)。自 2026 年 11 月 6 日起，发往 `gemini-embedding-2-preview` 的 API 请求将按 [Gemini Embedding 2 的价格](/docs/pricing#gemini-embedding-2)路由到 [Gemini Embedding 2（`gemini-embedding-2`）](/docs/models/gemini-embedding-2)。请将你的模型字符串更新为 `gemini-embedding-2`。`gemini-embedding-2` 使用相同的 API 模式、价格和嵌入空间，因此无需其他代码更改，也无需重建向量索引。
:::


我们的首个多模态嵌入模型，可高效地将文本、图像、视频、音频和 PDF 进行数值映射，统一到同一个嵌入空间。Gemini Embedding 2 模型最适合跨模态语义搜索、文档检索和推荐系统，这些场景需要在大规模多模态数据集上快速、可扩展地计算相似度。

## 文档

访问[嵌入](/docs/embeddings)页面，了解功能与能力的完整说明。

## gemini-embedding-2-preview


| 属性 | 说明 |
| --- | --- |
| 模型代码 | **Gemini API** `gemini-embedding-2-preview` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频、PDF **输出** 文本嵌入 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 8,192 **输出维度大小** 灵活，支持：128 - 3072，推荐：768、1536、3072 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。* 已弃用：`gemini-embedding-2-preview`（自 2026 年 11 月 6 日起路由到 `gemini-embedding-2`） |
| 最新更新 | 2026 年 3 月 |
| 价格 | 见下方[价格](/docs/models/gemini-embedding-2-preview#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 文本输入价格 | 免费 | $0.20 |
| 图像输入价格 | 免费 | $0.45（每张图像 $0.00012） |
| 音频输入价格 | 免费 | $6.50（每秒 $0.00016） |
| 视频输入价格 | 免费 | $12.00（每帧 $0.00079） |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 文本输入价格 | 不可用 | $0.10 |
| 图像输入价格 | 不可用 | $0.225（每张图像 $0.00006） |
| 音频输入价格 | 不可用 | $3.25（每秒 $0.00008） |
| 视频输入价格 | 不可用 | $6.00（每帧 $0.000395） |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::
