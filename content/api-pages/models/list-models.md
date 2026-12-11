---
title: 列出模型
description: 列出模型：`GET /v1beta/models` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「列出模型」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `GET` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/models` |
| 路径 | `/v1beta/models` |

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `pageSize` | `integer` | 否 | 分页大小 |
| `pageToken` | `string` | 否 | 分页令牌 |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `models` | `Model / array` | 否 | — |
| `nextPageToken` | `string` | 否 | 下一页令牌 |

## 资源模型

### Model

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 是 | 资源名 / 标识 |
| `baseModelId` | `string` | 是 | — |
| `version` | `string` | 是 | — |
| `displayName` | `string` | 否 | 显示名称 |
| `description` | `string` | 否 | 说明 |
| `inputTokenLimit` | `integer` | 否 | — |
| `outputTokenLimit` | `integer` | 否 | — |
| `supportedGenerationMethods` | `string array` | 否 | — |
| `temperature` | `number` | 否 | 采样温度 |
| `maxTemperature` | `number` | 否 | — |
| `topP` | `number` | 否 | 核采样阈值 |
| `topK` | `integer` | 否 | Top-K 采样 |
| `thinking` | `boolean` | 否 | — |

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [模型服务概览](/api-reference/models) — 本页所属服务的方法与数据模型。
