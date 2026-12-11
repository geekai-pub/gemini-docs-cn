---
title: 运行触发器
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/triggers/{triggerId}/executions`

Runs a trigger immediately.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `triggerId` | `string` | 是 | Resource name of the trigger. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/triggers/$TRIGGER_ID/executions" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Output only. Identifier. The ID of the trigger execution. |
| `trigger_id` | `string` | 是 | Output only. Identifier. The ID of the trigger that created this execution. |
| `scheduled_time` | `string` | 否 | Output only. The time when the execution was scheduled to run. |
| `start_time` | `string` | 否 | Output only. The time when the execution started. |
| `end_time` | `string` | 否 | Output only. The time when the execution finished. |
| `status` | `string enum` | 否 | Output only. The status of the execution. 可选值： `in_progress`: The execution is currently in progress. `completed`: The execution completed successfully. `failed`: The execution failed. `skipped`: The execution was skipped (e.g., previous execution still running). `timed_out`: The execution timed out. |
| `interaction_id` | `string` | 否 | Output only. The ID of the interaction created by this execution, if any. |
| `environment_id` | `string` | 否 | Output only. The environment ID used for the execution. |
| `error` | `string` | 否 | Output only. The error message if the execution failed. |


**Example response** 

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
