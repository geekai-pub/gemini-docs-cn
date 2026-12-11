---
title: 列出文档
description: 
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}/documents`

Lists all [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document)s in a `Corpus`.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | The file search store ID. Forms the resource name `fileSearchStores/{fileSearchStore}`. |
| `pageSize` | `integer` | 否 | Optional. The maximum number of [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document)s to return (per page). The service may return fewer [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document)s. If unspecified, at most 10 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document)s will be returned. The maximum size limit is 20 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document)s per page. |
| `pageToken` | `string` | 否 | Optional. A page token, received from a previous `ListDocuments` call. Provide the `next_page_token` returned in the response as an argument to the next request to retrieve the next page. When paginating, all other parameters provided to `ListDocuments` must match the call that provided the page token. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID/documents" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `documents` | [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) `array` | 否 | The returned [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document)s. |
| `nextPageToken` | `string` | 否 | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no more pages. |


**Example response** 

```json
{
  "documents": [
    {
      "name": "string",
      "displayName": "string",
      "customMetadata": [
        {
          "key": "string",
          "stringValue": "string",
          "stringListValue": {
            "values": [
              "..."
            ]
          },
          "numericValue": 0.0
        }
      ],
      "updateTime": "string",
      "createTime": "string",
      "state": "STATE_UNSPECIFIED",
      "sizeBytes": "string",
      "mimeType": "string"
    }
  ],
  "nextPageToken": "string"
}
```


## Resources  

### Document  

A [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) is a collection of `Chunk`s.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | Immutable. Identifier. The [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) resource name. The ID (name excluding the "fileSearchStores/*/documents/" prefix) can contain up to 40 characters that are lowercase alphanumeric or dashes (-). The ID cannot start or end with a dash. If the name is empty on create, a unique name will be derived from `display_name` along with a 12 character random suffix. Example: `fileSearchStores/{file_search_store_id}/documents/my-awesome-doc-123a456b789c` |
| `displayName` | `string` | 否 | Optional. The human-readable display name for the [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document). The display name must be no more than 512 characters in length, including spaces. Example: "Semantic Retriever Documentation" |
| `customMetadata` | `CustomMetadata array` | 否 | Optional. User provided custom metadata stored as key-value pairs used for querying. A [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) can have a maximum of 20 `CustomMetadata`. |
| `customMetadata.key` | `string` | 是 | The key of the metadata to store. |
| `customMetadata.value` | `Union type` | 否 | Union field `value` can be only one of the following: |
| `customMetadata.value.stringValue` | `string` | 否 | The string value of the metadata to store. |
| `customMetadata.value.stringListValue` | `StringList` | 否 | The StringList value of the metadata to store. |
| `customMetadata.value.stringListValue.values` | `string array` | 否 | The string values of the metadata to store. |
| `customMetadata.value.numericValue` | `number` | 否 | The numeric value of the metadata to store. |
| `updateTime` | `string` | 否 | Output only. The Timestamp of when the [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) was last updated. |
| `createTime` | `string` | 否 | Output only. The Timestamp of when the [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) was created. |
| `state` | `string enum` | 否 | Output only. Current state of the [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document). 可选值： `STATE_UNSPECIFIED`: The default value. This value is used if the state is omitted. `STATE_PENDING`: Some `Chunks` of the [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) are being processed (embedding and vector storage). `STATE_ACTIVE`: All `Chunks` of the [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) is processed and available for querying. `STATE_FAILED`: Some `Chunks` of the [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) failed processing. |
| `sizeBytes` | `string` | 否 | Output only. The size of raw bytes ingested into the Document. |
| `mimeType` | `string` | 否 | Output only. The mime type of the Document. |
