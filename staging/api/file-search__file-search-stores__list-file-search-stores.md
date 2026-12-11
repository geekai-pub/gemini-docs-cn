---
title: 列出文件搜索存储
description: 
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores`

Lists all `FileSearchStores` owned by the user.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `pageSize` | `integer` | 否 | Optional. The maximum number of `FileSearchStores` to return (per page). The service may return fewer `FileSearchStores`. If unspecified, at most 10 `FileSearchStores` will be returned. The maximum size limit is 20 `FileSearchStores` per page. |
| `pageToken` | `string` | 否 | Optional. A page token, received from a previous `ListFileSearchStores` call. Provide the `next_page_token` returned in the response as an argument to the next request to retrieve the next page. When paginating, all other parameters provided to `ListFileSearchStores` must match the call that provided the page token. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/fileSearchStores" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStores` | [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) `array` | 否 | The returned rag_stores. |
| `nextPageToken` | `string` | 否 | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no more pages. |


**Example response** 

```json
{
  "fileSearchStores": [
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
  ],
  "nextPageToken": "string"
}
```


## Resources  

### FileSearchStore  

A [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) is a collection of `Document`s.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | Output only. Immutable. Identifier. The [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) resource name. It is an ID (name excluding the "fileSearchStores/" prefix) that can contain up to 40 characters that are lowercase alphanumeric or dashes (-). It is output only. The unique name will be derived from `display_name` along with a 12 character random suffix. Example: `fileSearchStores/my-awesome-file-search-store-123a456b789c` If `display_name` is not provided, the name will be randomly generated. |
| `displayName` | `string` | 否 | Optional. The human-readable display name for the [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore). The display name must be no more than 512 characters in length, including spaces. Example: "Docs on Semantic Retriever" |
| `createTime` | `string` | 否 | Output only. The Timestamp of when the [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) was created. |
| `updateTime` | `string` | 否 | Output only. The Timestamp of when the [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) was last updated. |
| `activeDocumentsCount` | `string` | 否 | Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) that are active and ready for retrieval. |
| `pendingDocumentsCount` | `string` | 否 | Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) that are being processed. |
| `failedDocumentsCount` | `string` | 否 | Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) that have failed processing. |
| `sizeBytes` | `string` | 否 | Output only. The size of raw bytes ingested into the [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore). This is the total size of all the documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore). |
| `embeddingModel` | `string` | 否 | Optional. The embedding model to use for the [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore). The model's resource name. This serves as an ID for the Model to use. Format: `models/{model}`. If not specified, the default embedding model will be used. |
