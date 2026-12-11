---
title: 列出文件搜索存储
description: 列出文件搜索存储（fileSearchStores.list）接口说明：分页参数、响应字段与 FileSearchStore 资源模型的中文翻译。
updated: 2026-12-11
---


`GET` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores`

列出该用户拥有的所有 `FileSearchStore`。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `pageSize` | `integer` | 否 | 可选。每页最多返回的 `FileSearchStores` 数量。服务可能返回更少的 `FileSearchStores`。若未指定，最多返回 10 个 `FileSearchStores`。每页的上限为 20 个 `FileSearchStores`。 |
| `pageToken` | `string` | 否 | 可选。分页 token，来自上一次 `ListFileSearchStores` 调用。将响应中返回的 `next_page_token` 作为下一次请求的参数传入以获取下一页。分页时，传给 `ListFileSearchStores` 的所有其他参数必须与提供该 page token 的那次调用一致。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/fileSearchStores" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStores` | [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) `array` | 否 | 返回的 rag_stores。 |
| `nextPageToken` | `string` | 否 | 可作为 `page_token` 发送以获取下一页的 token。若省略该字段，表示没有更多页。 |


**示例响应**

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


## 资源

### FileSearchStore  

[`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 是一组 `Document` 的集合。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | 仅输出。不可变。标识符。[`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 的资源名。它是一个 ID（即去掉 “fileSearchStores/” 前缀的名称），最多可包含 40 个字符，字符为小写字母、数字或短横线（-）。该字段仅输出。唯一名称将基于 `display_name` 派生，并附加 12 个字符的随机后缀。示例：`fileSearchStores/my-awesome-file-search-store-123a456b789c`。若未提供 `display_name`，名称将随机生成。 |
| `displayName` | `string` | 否 | 可选。[`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 的人类可读显示名称。显示名称长度不得超过 512 个字符（含空格）。示例：“Docs on Semantic Retriever” |
| `createTime` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 的创建时间戳。 |
| `updateTime` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 的最后更新时间戳。 |
| `activeDocumentsCount` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 中已激活且可供检索的文档数量。 |
| `pendingDocumentsCount` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 中正在处理的文档数量。 |
| `failedDocumentsCount` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 中处理失败的文档数量。 |
| `sizeBytes` | `string` | 否 | 仅输出。已导入到 [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 的原始字节大小，即 [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 中所有文档的总大小。 |
| `embeddingModel` | `string` | 否 | 可选。用于 [`FileSearchStore`](/api-reference/file-search/file-search-stores/list-file-search-stores#Resource:FileSearchStore) 的嵌入模型。这里是模型的资源名，用作所选 Model 的 ID。格式：`models/{model}`。若未指定，将使用默认嵌入模型。 |
