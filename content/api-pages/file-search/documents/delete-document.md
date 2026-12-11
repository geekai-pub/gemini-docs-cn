---
title: 删除文档
description: 删除文件搜索存储中的指定文档，可选择级联删除其关联的分块。
updated: 2026-12-11
---

`DELETE` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}`

删除指定的 [`Document`](/api-reference/file-search/documents#Resource:Document)。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `document` | `string` | 是 | 文档 ID。用于组成资源名称 `fileSearchStores/{fileSearchStore}/documents/{document}`。 |
| `fileSearchStore` | `string` | 是 | 文件搜索存储 ID。用于组成资源名称 `fileSearchStores/{fileSearchStore}`。 |
| `force` | `boolean` | 否 | 可选。若设为 true，则与该 [`Document`](/api-reference/file-search/documents#Resource:Document) 相关的所有 `Chunk` 及对象也会被删除。若为 false（默认值），当该 [`Document`](/api-reference/file-search/documents#Resource:Document) 包含任何 `Chunk` 时，将返回 `FAILED_PRECONDITION` 错误。 |


**请求示例** 


:::tabs

@tab REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID/documents/$DOCUMENT_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应  
