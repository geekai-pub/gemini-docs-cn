---
title: 计算 Token 数
description: 计算 Token 数：`POST /v1beta/models/{model}:countTokens` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「计算 Token 数」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `POST` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/models/{model}:countTokens` |
| 路径 | `/v1beta/models/{model}:countTokens` |

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |

## 请求体

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `contents` | `Content array` | 否 | 内容列表 |
| `generateContentRequest` | `GenerateContentRequest` | 否 | — |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `totalTokens` | `integer` | 否 | — |
| `cachedContentTokenCount` | `integer` | 否 | — |
| `promptTokensDetails` | `ModalityTokenCount array` | 否 | — |
| `cacheTokensDetails` | `ModalityTokenCount array` | 否 | — |

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [Token 计数概览](/api-reference/tokens) — 本页所属服务的方法与数据模型。
