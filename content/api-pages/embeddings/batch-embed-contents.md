---
title: 批量生成嵌入
description: 批量生成嵌入：`POST /v1beta/models/{model}:batchEmbedContents` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「批量生成嵌入」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `POST` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/models/{model}:batchEmbedContents` |
| 路径 | `/v1beta/models/{model}:batchEmbedContents` |

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |

## 请求体

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `requests` | `EmbedContentRequest array` | 是 | — |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `embeddings` | `ContentEmbedding / array` | 否 | — |
| `usageMetadata` | `EmbeddingUsageMetadata` | 否 | 用量元数据 |

## 数据模型

### ContentEmbedding

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `values` | `number array` | 否 | — |
| `shape` | `integer array` | 否 | — |

### EmbedContentConfig

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `title` | `string` | 否 | — |
| `taskType` | `TaskType` | 否 | — |
| `autoTruncate` | `boolean` | 否 | — |
| `outputDimensionality` | `integer` | 否 | — |
| `documentOcr` | `boolean` | 否 | — |
| `audioTrackExtraction` | `boolean` | 否 | — |

### EmbeddingUsageMetadata

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `promptTokenCount` | `integer` | 否 | — |
| `promptTokenDetails` | `ModalityTokenCount array` | 否 | — |

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [嵌入概览](/api-reference/embeddings) — 本页所属服务的方法与数据模型。
