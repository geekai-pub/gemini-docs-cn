---
title: 删除文档
description: 
updated: 2026-12-11
---

`DELETE` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}`

Deletes a [`Document`](/api-reference/file-search/documents#Resource:Document).


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `document` | `string` | 是 | The document ID. Forms the resource name `fileSearchStores/{fileSearchStore}/documents/{document}`. |
| `fileSearchStore` | `string` | 是 | The file search store ID. Forms the resource name `fileSearchStores/{fileSearchStore}`. |
| `force` | `boolean` | 否 | Optional. If set to true, any `Chunk`s and objects related to this [`Document`](/api-reference/file-search/documents#Resource:Document) will also be deleted. If false (the default), a `FAILED_PRECONDITION` error will be returned if [`Document`](/api-reference/file-search/documents#Resource:Document) contains any `Chunk`s. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID/documents/$DOCUMENT_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  
