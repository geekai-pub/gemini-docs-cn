---
title: 运行触发器
description: 运行触发器：`POST /v1beta/triggers/{triggerId}/executions` 的参数与响应字段说明。
updated: 2026-12-11
---

:::note
该 API 处于 Beta 阶段，端点位于 `/v1beta/` 下。
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/triggers/{triggerId}/executions`

立即运行触发器。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `triggerId` | `string` | 是 | 触发器的资源名。 |


**请求示例**


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/triggers/$TRIGGER_ID/executions" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅输出。标识符。该触发器执行的 ID。 |
| `trigger_id` | `string` | 是 | 仅输出。标识符。创建此次执行的触发器 ID。 |
| `scheduled_time` | `string` | 否 | 仅输出。该执行计划运行的时间。 |
| `start_time` | `string` | 否 | 仅输出。该执行开始的时间。 |
| `end_time` | `string` | 否 | 仅输出。该执行结束的时间。 |
| `status` | `string enum` | 否 | 仅输出。执行的状态。可选值： `in_progress`：执行正在进行中。 `completed`：执行已成功完成。 `failed`：执行失败。 `skipped`：执行被跳过（例如上一次执行仍在运行）。 `timed_out`：执行超时。 |
| `interaction_id` | `string` | 否 | 仅输出。此次执行创建的交互 ID（若有）。 |
| `environment_id` | `string` | 否 | 仅输出。该执行使用的环境 ID。 |
| `error` | `string` | 否 | 仅输出。执行失败时的错误消息。 |


**响应示例**

```json
{
  "id": "string",
  "trigger_id": "string",
  "scheduled_time": "string",
  "start_time": "string",
  "end_time": "string",
  "status": "in_progress",
  "interaction_id": "string",
  "environment_id": "string",
  "error": "string"
}
```
