---
title: 创建决策
description: 创建决策：`POST /v1beta/decisions` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「创建决策」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `POST` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/decisions` |
| 路径 | `/v1beta/decisions` |

## 请求体

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |
| `input` | `DecisionInputContent / DecisionInputContent array / string` | 是 | 输入内容 |
| `questions` | `object` | 是 | — |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `answers` | `object` | 否 | — |
| `usage` | `Usage` | 否 | 用量信息 |
| `prompt_feedback` | `PromptFeedback` | 否 | — |

### 响应结构示例

```json
{
    "answers": {
      "needs_billing_refund": {
        "type": "noul",
        "confidence": 0.97,
        "noul": 0.97
      }
    },
    "usage": {
      "input_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 152
        }
      ],
      "total_input_tokens": 152,
      "total_output_tokens": 0,
      "total_tokens": 152
    }
  }
```

## 数据模型

### PromptFeedback

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `block_reason` | `string enum` | 否 | — |
| `block_reason_message` | `string` | 否 | — |

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [决策概览](/api-reference/decisions) — 本页所属服务的方法与数据模型。
