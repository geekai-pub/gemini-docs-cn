---
title: 列出文档
description: 列出文档：`GET /v1beta/fileSearchStores/{fileSearchStore}/documents` 的参数、响应字段与 Document 资源模型的中文说明。
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}/documents`

列出 `Corpus` 中的所有 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document)。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | 文件搜索存储 ID。用于构成资源名 `fileSearchStores/{fileSearchStore}`。 |
| `pageSize` | `integer` | 否 | 可选。返回的 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 最大数量（每页）。服务返回的 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 数量可能更少。如果未指定，最多返回 10 个 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document)。每页的上限为 20 个 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document)。 |
| `pageToken` | `string` | 否 | 可选。分页令牌，来自上一次 `ListDocuments` 调用。将响应中返回的 `next_page_token` 作为下一次请求的参数传入，以获取下一页。分页时，传给 `ListDocuments` 的其他所有参数都必须与提供该分页令牌的那次调用一致。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID/documents" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `documents` | [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) `array` | 否 | 返回的 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 列表。 |
| `nextPageToken` | `string` | 否 | 一个令牌，可作为 `page_token` 传入以获取下一页。如果该字段被省略，表示没有更多页了。 |


**示例响应**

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


## 资源

### Document

[`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 是一组 `Chunk` 的集合。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | 不可变。标识符。[`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 的资源名。ID（即去掉 "fileSearchStores/*/documents/" 前缀后的名称）最多可包含 40 个字符，字符可为小写字母数字或短横线（-）。ID 不能以短横线开头或结尾。如果创建时名称为空，将根据 `display_name` 派生出一个唯一名称，并附加 12 个字符的随机后缀。示例：`fileSearchStores/{file_search_store_id}/documents/my-awesome-doc-123a456b789c` |
| `displayName` | `string` | 否 | 可选。[`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 的人类可读显示名称。显示名称的长度不得超过 512 个字符（含空格）。示例："Semantic Retriever Documentation" |
| `customMetadata` | `CustomMetadata array` | 否 | 可选。用户提供的、以键值对形式存储的自定义元数据，用于查询。一个 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 最多可拥有 20 个 `CustomMetadata`。 |
| `customMetadata.key` | `string` | 是 | 要存储的元数据的键。 |
| `customMetadata.value` | `Union type` | 否 | 联合字段 `value` 只能是以下各项之一： |
| `customMetadata.value.stringValue` | `string` | 否 | 要存储的元数据的字符串值。 |
| `customMetadata.value.stringListValue` | `StringList` | 否 | 要存储的元数据的 StringList 值。 |
| `customMetadata.value.stringListValue.values` | `string array` | 否 | 要存储的元数据的字符串值列表。 |
| `customMetadata.value.numericValue` | `number` | 否 | 要存储的元数据的数值。 |
| `updateTime` | `string` | 否 | 仅输出。该 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 最后一次更新的时间戳。 |
| `createTime` | `string` | 否 | 仅输出。该 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 创建时的时间戳。 |
| `state` | `string enum` | 否 | 仅输出。该 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 的当前状态。可选值： `STATE_UNSPECIFIED`：默认值。当状态被省略时使用该值。 `STATE_PENDING`：该 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 的部分 `Chunks` 正在处理中（嵌入和向量存储）。 `STATE_ACTIVE`：该 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 的所有 `Chunks` 均已处理完成，可供查询。 `STATE_FAILED`：该 [`Document`](/api-reference/file-search/documents/list-documents#Resource:Document) 的部分 `Chunks` 处理失败。 |
| `sizeBytes` | `string` | 否 | 仅输出。摄入到该 Document 中的原始字节大小。 |
| `mimeType` | `string` | 否 | 仅输出。该 Document 的 mime 类型。 |
