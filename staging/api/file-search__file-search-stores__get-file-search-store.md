---
title: 获取文件搜索存储
description: 
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}`

Gets information about a specific [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore).


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | The file search store ID. Forms the resource name `fileSearchStores/{fileSearchStore}`. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | Output only. Immutable. Identifier. The [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) resource name. It is an ID (name excluding the "fileSearchStores/" prefix) that can contain up to 40 characters that are lowercase alphanumeric or dashes (-). It is output only. The unique name will be derived from `display_name` along with a 12 character random suffix. Example: `fileSearchStores/my-awesome-file-search-store-123a456b789c` If `display_name` is not provided, the name will be randomly generated. |
| `displayName` | `string` | 否 | Optional. The human-readable display name for the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). The display name must be no more than 512 characters in length, including spaces. Example: "Docs on Semantic Retriever" |
| `createTime` | `string` | 否 | Output only. The Timestamp of when the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) was created. |
| `updateTime` | `string` | 否 | Output only. The Timestamp of when the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) was last updated. |
| `activeDocumentsCount` | `string` | 否 | Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) that are active and ready for retrieval. |
| `pendingDocumentsCount` | `string` | 否 | Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) that are being processed. |
| `failedDocumentsCount` | `string` | 否 | Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) that have failed processing. |
| `sizeBytes` | `string` | 否 | Output only. The size of raw bytes ingested into the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). This is the total size of all the documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). |
| `embeddingModel` | `string` | 否 | Optional. The embedding model to use for the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). The model's resource name. This serves as an ID for the Model to use. Format: `models/{model}`. If not specified, the default embedding model will be used. |


**Example response** 

```json
{
  "name": "string",
  "displayName": "string",
  "createTime": "string",
  "updateTime": "string",
  "activeDocumentsCount": "string",
  "pendingDocumentsCount": "string",
  "failedDocumentsCount": "string",
  "sizeBytes": "string",
  "embeddingModel": "string"
}
```
