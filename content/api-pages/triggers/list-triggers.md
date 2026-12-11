---
title: 列出触发器
description: 列出触发器：`GET /v1beta/triggers` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「列出触发器」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `GET` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/triggers` |
| 路径 | `/v1beta/triggers` |

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `filter` | `string` | 否 | — |
| `page_size` | `integer` | 否 | 分页大小 |
| `page_token` | `string` | 否 | 分页令牌 |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `triggers` | `Trigger / array` | 否 | — |
| `next_page_token` | `string` | 否 | 下一页令牌 |

### 响应结构示例

```json
{
    "triggers": [
      {
        "schedule": "string",
        "time_zone": "string",
        "interaction": {
          "agent": "deep-research-preview-04-2026",
          "input": {
            "type": "...",
            "data": "...",
            "uri": "...",
            "channels": "...",
            "sample_rate": "...",
            "processing": "...",
            "mime_type": "..."
          },
          "agent_config": {
            "type": "antigravity",
            "model": "string",
            "max_total_tokens": "string"
          },
          "id": "string",
          "status": "in_progress",
          "created": "string",
          "updated": "string",
          "system_instruction": "string",
          "tools": [
            {
              "type": "..."
            }
          ],
          "response_format": {
            "type": "audio",
            "mime_type": "audio/mp3",
            "delivery": "inline",
            "sample_rate": 0,
            "bit_rate": 0
          },
          "previous_interaction_id": "string",
          "environment": {
            "type": "remote",
            "sources": [
              "..."
            ],
            "network": {
              "allowlist": "..."
            },
            "environment_id": "string",
            "env": {},
            "mode": "on_demand",
            "custom_config": {}
          },
          "environment_id": "string",
          "service_tier": "flex",
          "webhook_config": {
            "uris": [
              "string"
            ],
            "user_metadata": {}
          },
          "safety_settings": [
            {
              "type": "...",
              "threshold": "block_low_and_above",
              "method": "severity"
            }
          ],
          "labels": {},
          "continuation_token": "string",
          "stream": true,
          "store": true,
          "background": true
        },
        "id": "string",
        "display_name": "string",
        "environment_id": "string",
        "max_consecutive_failures": 0,
        "execution_timeout_seconds": 0,
        "consecutive_failure_count": 0,
        "create_time": "string",
        "update_time": "string",
        "last_run_time": "string",
        "next_run_time": "string",
        "last_pause_time": "string",
        "last_resume_time": "string",
        "previous_interaction_id": "string",
        "status": "active"
      }
    ],
    "next_page_token": "string"
  }
```

## 资源模型

### Trigger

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
