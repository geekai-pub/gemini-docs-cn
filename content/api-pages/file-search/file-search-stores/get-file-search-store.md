---
title: 获取文件搜索存储
description: 获取文件搜索存储（fileSearchStores.get）接口说明：路径参数、响应字段与示例的中文翻译。
updated: 2026-12-11
---


`GET` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}`

获取指定 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的信息。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | 文件搜索存储 ID。用于组成资源名 `fileSearchStores/{fileSearchStore}`。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | 仅输出。不可变。标识符。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的资源名。它是一个 ID（即去掉 “fileSearchStores/” 前缀的名称），最多可包含 40 个字符，字符为小写字母、数字或短横线（-）。该字段仅输出。唯一名称将基于 `display_name` 派生，并附加 12 个字符的随机后缀。示例：`fileSearchStores/my-awesome-file-search-store-123a456b789c`。若未提供 `display_name`，名称将随机生成。 |
| `displayName` | `string` | 否 | 可选。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的人类可读显示名称。显示名称长度不得超过 512 个字符（含空格）。示例：“Docs on Semantic Retriever” |
| `createTime` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的创建时间戳。 |
| `updateTime` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的最后更新时间戳。 |
| `activeDocumentsCount` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中已激活且可供检索的文档数量。 |
| `pendingDocumentsCount` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中正在处理的文档数量。 |
| `failedDocumentsCount` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中处理失败的文档数量。 |
| `sizeBytes` | `string` | 否 | 仅输出。已导入到 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的原始字节大小，即 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中所有文档的总大小。 |
| `embeddingModel` | `string` | 否 | 可选。用于 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的嵌入模型。这里是模型的资源名，用作所选 Model 的 ID。格式：`models/{model}`。若未指定，将使用默认嵌入模型。 |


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
