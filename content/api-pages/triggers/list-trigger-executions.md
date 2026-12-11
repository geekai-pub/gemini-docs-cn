---
title: 列出触发器执行记录
description: 列出触发器执行记录（triggers.executions.list）接口说明：参数、响应字段与状态枚举的中文翻译。
updated: 2026-12-11
---


:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/triggers/{triggerId}/executions`

列出一个触发器的执行记录。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `triggerId` | `string` | 是 | 要列出执行记录的触发器 ID。 |
| `filter` | `string` | 否 | 可选。过滤表达式。 |
| `page_size` | `integer` | 否 | 每页返回的执行记录最大数量。 |
| `page_token` | `string` | 否 | 来自上一次列出触发器执行记录调用返回的分页 token。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/triggers/$TRIGGER_ID/executions" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `trigger_executions` | `TriggerExecution array` | 否 | 触发器执行记录的列表。 |
| `trigger_executions.id` | `string` | 是 | 仅输出。标识符。触发器执行记录的 ID。 |
| `trigger_executions.trigger_id` | `string` | 是 | 仅输出。标识符。创建该执行记录的触发器 ID。 |
| `trigger_executions.scheduled_time` | `string` | 否 | 仅输出。该执行记录计划运行的时间。 |
| `trigger_executions.start_time` | `string` | 否 | 仅输出。该执行记录开始的时间。 |
| `trigger_executions.end_time` | `string` | 否 | 仅输出。该执行记录结束的时间。 |
| `trigger_executions.status` | `string enum` | 否 | 仅输出。该执行记录的状态。可选值： `in_progress`：该执行记录正在进行中。 `completed`：该执行记录已成功完成。 `failed`：该执行记录失败。 `skipped`：该执行记录被跳过（例如上一次执行仍在运行）。 `timed_out`：该执行记录超时。 |
| `trigger_executions.interaction_id` | `string` | 否 | 仅输出。该执行记录所创建的交互 ID（若有）。 |
| `trigger_executions.environment_id` | `string` | 否 | 仅输出。该执行记录所使用的环境 ID。 |
| `trigger_executions.error` | `string` | 否 | 仅输出。执行失败时的错误消息。 |
| `next_page_token` | `string` | 否 | 用于获取下一页触发器执行记录的 token。在下次请求中作为 `page_token` 传入。若为空，表示没有更多页。 |


**示例响应**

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
