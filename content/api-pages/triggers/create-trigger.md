---
title: 创建触发器
description: 创建触发器：`POST /v1beta/triggers` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「创建触发器」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `POST` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/triggers` |
| 路径 | `/v1beta/triggers` |

## 请求体

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `schedule` | `string` | 是 | — |
| `time_zone` | `string` | 是 | — |
| `interaction` | `CreateAgentInteractionParams` | 是 | — |
| `display_name` | `string` | 否 | 显示名称 |
| `environment_id` | `string` | 否 | — |
| `max_consecutive_failures` | `integer` | 否 | — |
| `execution_timeout_seconds` | `integer` | 否 | — |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `schedule` | `string` | 是 | — |
| `time_zone` | `string` | 是 | — |
| `interaction` | `CreateAgentInteractionParams` | 是 | — |
| `id` | `string` | 是 | 标识 |
| `display_name` | `string` | 否 | 显示名称 |
| `environment_id` | `string` | 否 | — |
| `max_consecutive_failures` | `integer` | 否 | — |
| `execution_timeout_seconds` | `integer` | 否 | — |
| `consecutive_failure_count` | `integer` | 否 | — |
| `create_time` | `string` | 否 | 创建时间 |
| `update_time` | `string` | 否 | 更新时间 |
| `last_run_time` | `string` | 否 | — |
| `next_run_time` | `string` | 否 | — |
| `last_pause_time` | `string` | 否 | — |
| `last_resume_time` | `string` | 否 | — |
| `previous_interaction_id` | `string` | 否 | 上一交互 ID |
| `status` | `string enum` | 否 | 状态 |

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [触发器概览](/api-reference/triggers) — 本页所属服务的方法与数据模型。
