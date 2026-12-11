---
title: 创建文件搜索存储
description: 创建一个空的 `FileSearchStore`：说明请求体中的显示名称与嵌入模型，以及响应中各字段的含义。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores`

创建一个空的 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore)。


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `displayName` | `string` | 否 | 可选。供人阅读的 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 显示名称。显示名称长度不得超过 512 个字符（含空格）。示例："Docs on Semantic Retriever" |
| `embeddingModel` | `string` | 否 | 可选。用于 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的嵌入模型。即该模型的资源名，用作要使用的模型的 ID。格式：`models/{model}`。若未指定，将使用默认的嵌入模型。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/fileSearchStores" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | 仅用于输出。不可变。标识符。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的资源名。它是一个 ID（即不含 "fileSearchStores/" 前缀的名称），最多可包含 40 个字符，字符为小写字母、数字或短横线（-）。该字段仅用于输出。唯一名称会基于 `display_name` 派生，并附加 12 个字符的随机后缀。示例：`fileSearchStores/my-awesome-file-search-store-123a456b789c`；若未提供 `display_name`，名称将随机生成。 |
| `displayName` | `string` | 否 | 可选。供人阅读的 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 显示名称。显示名称长度不得超过 512 个字符（含空格）。示例："Docs on Semantic Retriever" |
| `createTime` | `string` | 否 | 仅用于输出。该 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的创建时间戳。 |
| `updateTime` | `string` | 否 | 仅用于输出。该 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 最后一次更新的时间戳。 |
| `activeDocumentsCount` | `string` | 否 | 仅用于输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中处于活跃状态且可供检索的文档数量。 |
| `pendingDocumentsCount` | `string` | 否 | 仅用于输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中正在处理的文档数量。 |
| `failedDocumentsCount` | `string` | 否 | 仅用于输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中处理失败的文档数量。 |
| `sizeBytes` | `string` | 否 | 仅用于输出。写入 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的原始字节大小。这是 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中所有文档的总大小。 |
| `embeddingModel` | `string` | 否 | 可选。用于 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的嵌入模型。即该模型的资源名，用作要使用的模型的 ID。格式：`models/{model}`。若未指定，将使用默认的嵌入模型。 |


**示例响应**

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
