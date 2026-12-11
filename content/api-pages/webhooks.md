---
title: Webhooks 概览
description: Webhooks 概览：全部方法索引与数据模型字段的中文速查。
updated: 2026-12-11
---

本页汇总「Webhooks 概览」的方法索引与数据模型字段，内容按上游 API 定义整理；字段名与类型保持原样，未列出的嵌套结构请以上游定义为最终依据。

## 方法

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建 Webhook](/api-reference/webhooks/create-webhook) | `POST` | `/v1beta/webhooks` |
| [测试 Webhook](/api-reference/webhooks/ping-webhook) | `POST` | `/v1beta/webhooks/{id}:ping` |
| [轮换签名密钥](/api-reference/webhooks/rotate-signing-secret) | `POST` | `/v1beta/webhooks/{id}:rotateSigningSecret` |
| [列出 Webhook](/api-reference/webhooks/list-webhooks) | `GET` | `/v1beta/webhooks` |
| [获取 Webhook](/api-reference/webhooks/get-webhook) | `GET` | `/v1beta/webhooks/{id}` |
| [更新 Webhook](/api-reference/webhooks/update-webhook) | `PATCH` | `/v1beta/webhooks/{id}` |
| [删除 Webhook](/api-reference/webhooks/delete-webhook) | `DELETE` | `/v1beta/webhooks/{id}` |

## 资源模型

### Webhook

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `uri` | `string` | 是 | 资源 URI |
| `subscribed_events` | `string array` | 是 | — |
| `name` | `string` | 否 | 资源名 / 标识 |
| `create_time` | `string` | 否 | 创建时间 |
| `update_time` | `string` | 否 | 更新时间 |
| `signing_secrets` | `SigningSecret array` | 否 | — |
| `state` | `string enum` | 否 | 状态 |
| `new_signing_secret` | `string` | 否 | — |
| `id` | `string` | 否 | 标识 |

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
