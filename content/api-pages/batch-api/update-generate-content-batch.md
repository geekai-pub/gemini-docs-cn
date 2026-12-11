---
title: 更新内容批处理
description: 更新内容批处理：`PATCH /v1beta/batches/{generateContentBatch}:updateGenerateContentBatch` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「更新内容批处理」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `PATCH` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/batches/{generateContentBatch}:updateGenerateContentBatch` |
| 路径 | `/v1beta/batches/{generateContentBatch}:updateGenerateContentBatch` |

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `generateContentBatch` | `string` | 是 | — |
| `updateMask` | `string` | 否 | — |

## 请求体

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |
| `displayName` | `string` | 是 | 显示名称 |
| `inputConfig` | `InputConfig` | 是 | — |
| `priority` | `string` | 否 | 优先级 |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |
| `displayName` | `string` | 是 | 显示名称 |
| `inputConfig` | `InputConfig` | 是 | — |
| `name` | `string` | 否 | 资源名 / 标识 |
| `output` | `GenerateContentBatchOutput` | 否 | 输出内容 / 结果 |
| `createTime` | `string` | 否 | 创建时间 |
| `endTime` | `string` | 否 | — |
| `updateTime` | `string` | 否 | 更新时间 |
| `batchStats` | `BatchStats` | 否 | — |
| `state` | `BatchState` | 否 | 状态 |
| `priority` | `string` | 否 | 优先级 |

### 响应结构示例

```json
{
    "model": "string",
    "displayName": "string",
    "inputConfig": {
      "fileName": "string",
      "requests": {
        "requests": [
          {
            "request": {
              "model": "...",
              "contents": "...",
              "systemInstruction": "...",
              "tools": "...",
              "toolConfig": "...",
              "safetySettings": "...",
              "generationConfig": "...",
              "cachedContent": "...",
              "serviceTier": "...",
              "store": "...",
              "continuationToken": "...",
              "labels": "..."
            },
            "metadata": {}
          }
        ]
      }
    },
    "name": "string",
    "output": {
      "responsesFile": "string",
      "inlinedResponses": {
        "inlinedResponses": [
          {
            "error": {
              "code": "...",
              "message": "...",
              "details": "..."
            },
            "response": {
              "candidates": "...",
              "promptFeedback": "...",
              "usageMetadata": "...",
              "modelVersion": "...",
              "responseId": "...",
              "modelStatus": "..."
            },
            "metadata": {}
          }
        ]
      }
    },
    "createTime": "string",
    "endTime": "string",
    "updateTime": "string",
    "batchStats": {
      "requestCount": "string",
      "successfulRequestCount": "string",
      "failedRequestCount": "string",
      "pendingRequestCount": "string"
    },
    "state": "BATCH_STATE_UNSPECIFIED",
    "priority": "string"
  }
```

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [Batch API 概览](/api-reference/batch-api) — 本页所属服务的方法与数据模型。
