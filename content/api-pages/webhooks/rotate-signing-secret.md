---
title: 轮换签名密钥
description: 轮换签名密钥：`POST /v1beta/webhooks/{id}:rotateSigningSecret` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「轮换签名密钥」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `POST` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}:rotateSigningSecret` |
| 路径 | `/v1beta/webhooks/{id}:rotateSigningSecret` |

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 标识 |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `secret` | `string` | 否 | — |

### 响应结构示例

```json
{
    "secret": "string"
  }
```

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [Webhooks 概览](/api-reference/webhooks) — 本页所属服务的方法与数据模型。
