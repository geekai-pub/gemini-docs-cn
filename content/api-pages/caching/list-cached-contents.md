---
title: 列出缓存内容
description: 列出缓存内容：`GET /v1beta/cachedContents` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「列出缓存内容」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `GET` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/cachedContents` |
| 路径 | `/v1beta/cachedContents` |

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `pageSize` | `integer` | 否 | 分页大小 |
| `pageToken` | `string` | 否 | 分页令牌 |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `cachedContents` | `CachedContent / array` | 否 | — |
| `nextPageToken` | `string` | 否 | 下一页令牌 |

## 资源模型

### CachedContent

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |
| `expiration` | `Union type` | 否 | — |
| `name` | `string` | 否 | 资源名 / 标识 |
| `displayName` | `string` | 否 | 显示名称 |
| `systemInstruction` | `Content` | 否 | 系统指令 |
| `contents` | `Content array` | 否 | 内容列表 |
| `tools` | `Tool array` | 否 | 工具列表 |
| `toolConfig` | `ToolConfig` | 否 | 工具配置 |
| `createTime` | `string` | 否 | 创建时间 |
| `updateTime` | `string` | 否 | 更新时间 |
| `usageMetadata` | `CachedContentUsageMetadata` | 否 | 用量元数据 |

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [上下文缓存概览](/api-reference/caching) — 本页所属服务的方法与数据模型。
