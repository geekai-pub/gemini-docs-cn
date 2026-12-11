---
title: 批量生成内容
description: 批量生成内容：`POST /v1beta/models/{model}:batchGenerateContent` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「批量生成内容」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `POST` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/models/{model}:batchGenerateContent` |
| 路径 | `/v1beta/models/{model}:batchGenerateContent` |

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |

## 请求体

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `batch` | `GenerateContentBatch` | 是 | — |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `error` | `Status` | 否 | 错误信息 |
| `response` | `BatchGenerateContentResponse` | 否 | 响应 |
| `name` | `string` | 否 | 资源名 / 标识 |
| `metadata` | `GenerateContentBatch` | 否 | 元数据 |
| `done` | `boolean` | 否 | 是否完成 |

### 响应结构示例

```json
{
    "error": {
      "code": 0,
      "message": "string",
      "details": [
        {}
      ]
    },
    "response": {
      "output": {
        "responsesFile": "string",
        "inlinedResponses": {
          "inlinedResponses": [
            {
              "error": "...",
              "response": "...",
              "metadata": "..."
            }
          ]
        }
      }
    },
    "name": "string",
    "metadata": {
      "model": "string",
      "displayName": "string",
      "inputConfig": {
        "fileName": "string",
        "requests": {
          "requests": [
            {
              "request": "...",
              "metadata": "..."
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
              "error": "...",
              "response": "...",
              "metadata": "..."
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
    },
    "done": true
  }
```

## 资源模型

### GenerateContentBatch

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

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [Batch API 概览](/api-reference/batch-api) — 本页所属服务的方法与数据模型。
