---
title: 创建交互
description: 创建交互：`POST /v1beta/interactions` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「创建交互」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `POST` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/interactions` |
| 路径 | `/v1beta/interactions` |

## 请求体

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `ModelOption` | 否 | 模型代码 |
| `agent` | `AgentOption` | 否 | — |
| `input` | `Content / array / Step` | 是 | 输入内容 |
| `generation_config` | `GenerationConfig` | 否 | 生成配置 |
| `agent_config` | `AntigravityAgentConfig / DeepResearchAgentConfig / DynamicAgentConfig` | 否 | — |
| `cache_control` | `RequestCacheControl / string enum` | 否 | — |
| `system_instruction` | `string` | 否 | 系统指令 |
| `tools` | `Tool / array` | 否 | 工具列表 |
| `response_format` | `ResponseFormat / array` | 否 | — |
| `previous_interaction_id` | `string` | 否 | 上一交互 ID |
| `environment` | `EnvironmentConfig / string` | 否 | — |
| `service_tier` | `ServiceTier` | 否 | — |
| `webhook_config` | `WebhookConfig` | 否 | — |
| `safety_settings` | `SafetySetting array` | 否 | 安全设置 |
| `labels` | `object` | 否 | 标签 |
| `continuation_token` | `string` | 否 | — |
| `stream` | `boolean` | 否 | 是否流式 |
| `store` | `boolean` | 否 | 是否存储 |
| `background` | `boolean` | 否 | — |

## 响应（结构示例）

```json
{
    "created": "2025-11-26T12:25:15Z",
    "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
    "model": "gemini-3.8-flash",
    "object": "interaction",
    "status": "completed",
    "steps": [
      {
        "type": "model_output",
        "content": [
          {
            "type": "text",
            "text": "Hello! I'm functioning perfectly and ready to assist you.\n\nHow are you doing today?"
          }
        ]
      }
    ],
    "updated": "2025-11-26T12:25:15Z",
    "usage": {
      "input_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 7
        }
      ],
      "total_cached_tokens": 0,
      "total_input_tokens": 7,
      "total_output_tokens": 20,
      "total_thought_tokens": 22,
      "total_tokens": 49,
      "total_tool_use_tokens": 0
    }
  }
```

## 资源模型

### Interaction

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 标识 |
| `status` | `string enum` | 是 | 状态 |
| `created` | `string` | 是 | — |
| `updated` | `string` | 是 | — |
| `steps` | `Step / array` | 是 | — |
| `model` | `ModelOption` | 否 | 模型代码 |
| `generation_config` | `GenerationConfig` | 否 | 生成配置 |
| `cache_control` | `RequestCacheControl / string enum` | 否 | — |
| `system_instruction` | `string` | 否 | 系统指令 |
| `tools` | `Tool / array` | 否 | 工具列表 |
| `input` | `Content / array / Step` | 否 | 输入内容 |
| `usage` | `Usage` | 否 | 用量信息 |
| `response_format` | `ResponseFormat / array` | 否 | — |
| `previous_interaction_id` | `string` | 否 | 上一交互 ID |
| `environment` | `EnvironmentConfig / string` | 否 | — |
| `environment_id` | `string` | 否 | — |
| `service_tier` | `ServiceTier` | 否 | — |
| `webhook_config` | `WebhookConfig` | 否 | — |
| `safety_settings` | `SafetySetting array` | 否 | 安全设置 |
| `labels` | `object` | 否 | 标签 |
| `errors` | `Error array` | 否 | — |
| `continuation_token` | `string` | 否 | — |
| `stream` | `boolean` | 否 | 是否流式 |
| `store` | `boolean` | 否 | 是否存储 |

另有 4 个字段未展开，完整列表以上游 API 定义为准。

## 数据模型

### Content

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 类型 |
| `data` | `string` | 否 | — |
| `uri` | `string` | 否 | 资源 URI |
| `channels` | `integer` | 否 | — |
| `sample_rate` | `integer` | 否 | — |
| `processing` | `AudioMediaProcessing / string enum` | 否 | — |
| `mime_type` | `string enum` | 否 | MIME 类型 |
| `resolution` | `MediaResolution` | 否 | — |
| `annotations` | `ImageAnnotation array` | 否 | — |
| `name` | `string` | 否 | 资源名 / 标识 |

### Tool

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 类型 |
| `environment` | `string enum` | 否 | — |
| `excluded_predefined_functions` | `string array` | 否 | — |
| `enable_prompt_injection_detection` | `boolean` | 否 | — |
| `disabled_safety_policies` | `string enum array` | 否 | — |
| `file_search_store_names` | `string array` | 否 | — |
| `top_k` | `integer` | 否 | Top-K 采样 |
| `metadata_filter` | `string` | 否 | — |
| `name` | `string` | 否 | 资源名 / 标识 |
| `description` | `string` | 否 | 说明 |
| `parameters` | `object` | 否 | — |
| `defer_loading` | `boolean` | 否 | — |
| `short_description` | `string` | 否 | — |
| `enable_widget` | `boolean` | 否 | — |
| `latitude` | `number` | 否 | — |
| `longitude` | `number` | 否 | — |
| `search_types` | `string enum array` | 否 | — |
| `url` | `string` | 否 | 地址 |
| `headers` | `object` | 否 | 请求头 |
| `allowed_tools` | `AllowedTools array` | 否 | — |
| `credential` | `string` | 否 | — |
| `execution` | `string enum` | 否 | — |

### InteractionSseEvent

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `event_type` | `object` | 是 | — |
| `error` | `Error` | 否 | 错误信息 |
| `event_id` | `string` | 否 | — |
| `status` | `string enum` | 是 | 状态 |
| `continuation_token` | `string` | 否 | — |
| `usage` | `Usage` | 否 | 用量信息 |
| `delta` | `StepDeltaData` | 是 | — |
| `metadata` | `StepDeltaMetadata` | 否 | 元数据 |
| `step` | `Step` | 是 | — |
| `step_usage` | `Usage` | 否 | — |

### ResponseFormat

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 类型 |
| `mime_type` | `string enum` | 否 | MIME 类型 |
| `delivery` | `string enum` | 否 | — |
| `sample_rate` | `integer` | 否 | — |
| `bit_rate` | `integer` | 否 | — |
| `aspect_ratio` | `string enum` | 否 | — |
| `image_size` | `string enum` | 否 | — |
| `background` | `string enum` | 否 | — |
| `schema` | `object` | 否 | — |
| `duration` | `string` | 否 | — |
| `resolution` | `string enum` | 否 | — |

### Step

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `arguments` | `CodeExecutionCallStepArguments` | 是 | 调用参数 |
| `id` | `string` | 是 | 标识 |
| `type` | `object` | 是 | 类型 |
| `signature` | `string` | 否 | — |
| `call_id` | `string` | 是 | — |
| `is_error` | `boolean` | 否 | — |
| `name` | `string` | 否 | 资源名 / 标识 |
| `search_type` | `string enum` | 否 | — |
| `server_name` | `string` | 是 | — |
| `content` | `Content / array` | 否 | 内容 |
| `added_tools` | `Tool / array` | 否 | — |
| `removed_tools` | `Tool / array` | 否 | — |
| `summary` | `Content / array` | 否 | — |
| `result` | `Function / array` | 否 | — |

### EnvironmentConfig

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 类型 |
| `sources` | `Source array` | 否 | — |
| `network` | `EnvironmentNetworkEgressAllowlist / string enum` | 否 | — |
| `environment_id` | `string` | 否 | — |
| `env` | `object / string` | 否 | — |
| `mode` | `string enum` | 否 | — |
| `custom_config` | `object` | 否 | — |

### EnvironmentNetworkEgressAllowlist

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `allowlist` | `EgressRule array / string enum` | 否 | — |

### ToolChoiceConfig

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `allowed_tools` | `AllowedTools` | 否 | — |

### AudioContent

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 类型 |
| `data` | `string` | 否 | — |
| `uri` | `string` | 否 | 资源 URI |
| `channels` | `integer` | 否 | — |
| `sample_rate` | `integer` | 否 | — |
| `processing` | `AudioMediaProcessing / string enum` | 否 | — |
| `mime_type` | `string enum` | 否 | MIME 类型 |

### DocumentContent

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 类型 |
| `data` | `string` | 否 | — |
| `uri` | `string` | 否 | 资源 URI |
| `resolution` | `MediaResolution` | 否 | — |
| `processing` | `DocumentMediaProcessing / string enum` | 否 | — |
| `mime_type` | `string enum` | 否 | MIME 类型 |

### Function

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 类型 |
| `name` | `string` | 否 | 资源名 / 标识 |
| `description` | `string` | 否 | 说明 |
| `parameters` | `object` | 否 | — |
| `defer_loading` | `boolean` | 否 | — |
| `short_description` | `string` | 否 | — |

### ImageContent

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 类型 |
| `data` | `string` | 否 | — |
| `uri` | `string` | 否 | 资源 URI |
| `resolution` | `MediaResolution` | 否 | — |
| `annotations` | `ImageAnnotation array` | 否 | — |
| `mime_type` | `string enum` | 否 | MIME 类型 |

:::note
本页为便于阅读做了字段数量截取；未被截取的模型请参考上游参考页的完整定义。
:::

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [Interactions API 概览](/api-reference/interactions-api) — 本页所属服务的方法与数据模型。
