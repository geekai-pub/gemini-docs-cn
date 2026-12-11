---
title: 删除文件搜索存储
description: 
updated: 2026-12-11
---

`DELETE` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}`

Deletes a [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore).


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | The file search store ID. Forms the resource name `fileSearchStores/{fileSearchStore}`. |
| `force` | `boolean` | 否 | Optional. If set to true, any `Document`s and objects related to this [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) will also be deleted. If false (the default), a `FAILED_PRECONDITION` error will be returned if [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) contains any `Document`s. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  
