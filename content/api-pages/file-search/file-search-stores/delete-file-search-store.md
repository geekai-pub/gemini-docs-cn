---
title: 删除文件搜索存储
description: 删除指定的文件搜索存储，可选择级联删除其中的文档与对象。
updated: 2026-12-11
---

`DELETE` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}`

删除指定的 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore)。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | 文件搜索存储 ID。用于组成资源名称 `fileSearchStores/{fileSearchStore}`。 |
| `force` | `boolean` | 否 | 可选。若设为 true，则与该 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 相关的所有 `Document` 及对象也会被删除。若为 false（默认值），当该 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 包含任何 `Document` 时，将返回 `FAILED_PRECONDITION` 错误。 |


**请求示例** 


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应  
