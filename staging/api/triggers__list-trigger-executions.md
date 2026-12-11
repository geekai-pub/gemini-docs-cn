---
title: 列出触发器执行记录
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/triggers/{triggerId}/executions`

Lists executions for a trigger.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `triggerId` | `string` | 是 | The trigger ID to list executions from. |
| `filter` | `string` | 否 | Optional. Filter expression. |
| `page_size` | `integer` | 否 | The maximum number of executions to return per page. |
| `page_token` | `string` | 否 | A page token from a previous call to list trigger executions. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/triggers/$TRIGGER_ID/executions" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `trigger_executions` | `TriggerExecution array` | 否 | The list of trigger executions. |
| `trigger_executions.id` | `string` | 是 | Output only. Identifier. The ID of the trigger execution. |
| `trigger_executions.trigger_id` | `string` | 是 | Output only. Identifier. The ID of the trigger that created this execution. |
| `trigger_executions.scheduled_time` | `string` | 否 | Output only. The time when the execution was scheduled to run. |
| `trigger_executions.start_time` | `string` | 否 | Output only. The time when the execution started. |
| `trigger_executions.end_time` | `string` | 否 | Output only. The time when the execution finished. |
| `trigger_executions.status` | `string enum` | 否 | Output only. The status of the execution. 可选值： `in_progress`: The execution is currently in progress. `completed`: The execution completed successfully. `failed`: The execution failed. `skipped`: The execution was skipped (e.g., previous execution still running). `timed_out`: The execution timed out. |
| `trigger_executions.interaction_id` | `string` | 否 | Output only. The ID of the interaction created by this execution, if any. |
| `trigger_executions.environment_id` | `string` | 否 | Output only. The environment ID used for the execution. |
| `trigger_executions.error` | `string` | 否 | Output only. The error message if the execution failed. |
| `next_page_token` | `string` | 否 | A token to retrieve the next page of trigger executions. Pass it as `page_token` in the next request. If empty, there are no more pages. |


**Example response** 

```json
{
  "trigger_executions": [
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
  ],
  "next_page_token": "string"
}
```
