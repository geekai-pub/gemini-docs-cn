---
title: 列出批处理任务
description: 
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/batches`

Lists operations that match the specified filter in the request. If the
server doesn't support this method, it returns `UNIMPLEMENTED`.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `filter` | `string` | 否 | The standard list filter. |
| `pageSize` | `integer` | 否 | The standard list page size. |
| `pageToken` | `string` | 否 | The standard list page token. |
| `returnPartialSuccess` | `boolean` | 否 | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/batches" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `operations` | `Operation array` | 否 | A list of operations that matches the specified filter in the request. |
| `operations.error` | `Status` | 否 | The error result of the operation in case of failure or cancellation. |
| `operations.error.code` | `integer` | 否 | The status code, which should be an enum value of google.rpc.Code. |
| `operations.error.message` | `string` | 否 | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |
| `operations.error.details` | `object array` | 否 | A list of messages that carry the error details. There is a common set of message types for APIs to use. |
| `operations.response` | `object` | 否 | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. |
| `operations.name` | `string` | 否 | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `operations.metadata` | `object` | 否 | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. |
| `operations.done` | `boolean` | 否 | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `nextPageToken` | `string` | 否 | The standard List next-page token. |
| `unreachable` | `string array` | 否 | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |


**Example response** 

```json
{
  "operations": [
    {
      "error": {
        "code": 0,
        "message": "string",
        "details": [
          {}
        ]
      },
      "response": {},
      "name": "string",
      "metadata": {},
      "done": true
    }
  ],
  "nextPageToken": "string",
  "unreachable": [
    "string"
  ]
}
```
