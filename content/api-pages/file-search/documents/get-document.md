---
title: 获取文档
description: 获取文件搜索存储中指定文档的详细信息，包括显示名称、自定义元数据与处理状态。
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}`

获取特定 [`Document`](/api-reference/file-search/documents#Resource:Document) 的信息。

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `document` | `string` | 是 | 文档 ID。用于构成资源名 `fileSearchStores/{fileSearchStore}/documents/{document}`。 |
| `fileSearchStore` | `string` | 是 | 文件搜索存储 ID。用于构成资源名 `fileSearchStores/{fileSearchStore}`。 |

**请求示例**

:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID/documents/$DOCUMENT_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | 不可变。标识符。[`Document`](/api-reference/file-search/documents#Resource:Document) 的资源名。其中 ID（即名称去掉 "fileSearchStores/*/documents/" 前缀后的部分）最多可包含 40 个字符，只能是小写字母数字或连字符（-），且不能以连字符开头或结尾。若创建时名称留空，系统会基于 `display_name` 加上 12 个字符的随机后缀生成唯一名称。示例：`fileSearchStores/{file_search_store_id}/documents/my-awesome-doc-123a456b789c` |
| `displayName` | `string` | 否 | 可选。[`Document`](/api-reference/file-search/documents#Resource:Document) 的可读显示名称。显示名称长度不得超过 512 个字符（含空格）。示例："Semantic Retriever Documentation" |
| `customMetadata` | `CustomMetadata array` | 否 | 可选。用户提供的自定义元数据，以键值对形式存储，用于查询。一个 [`Document`](/api-reference/file-search/documents#Resource:Document) 最多可拥有 20 个 `CustomMetadata`。 |
| `customMetadata.key` | `string` | 是 | 要存储的元数据的键。 |
| `customMetadata.value` | `Union type` | 否 | 联合字段 `value` 只能是以下之一： |
| `customMetadata.value.stringValue` | `string` | 否 | 要存储的元数据的字符串值。 |
| `customMetadata.value.stringListValue` | `StringList` | 否 | 要存储的元数据的 StringList 值。 |
| `customMetadata.value.stringListValue.values` | `string array` | 否 | 要存储的元数据的字符串值列表。 |
| `customMetadata.value.numericValue` | `number` | 否 | 要存储的元数据的数值。 |
| `updateTime` | `string` | 否 | 仅输出。[`Document`](/api-reference/file-search/documents#Resource:Document) 最后更新的时间戳。 |
| `createTime` | `string` | 否 | 仅输出。[`Document`](/api-reference/file-search/documents#Resource:Document) 创建的时间戳。 |
| `state` | `string enum` | 否 | 仅输出。[`Document`](/api-reference/file-search/documents#Resource:Document) 的当前状态。可选值：`STATE_UNSPECIFIED`：默认值，省略 state 时使用该值。`STATE_PENDING`：[`Document`](/api-reference/file-search/documents#Resource:Document) 的部分 `Chunks` 正在处理中（嵌入与向量存储）。`STATE_ACTIVE`：[`Document`](/api-reference/file-search/documents#Resource:Document) 的所有 `Chunks` 均已处理完成，可用于查询。`STATE_FAILED`：[`Document`](/api-reference/file-search/documents#Resource:Document) 的部分 `Chunks` 处理失败。 |
| `sizeBytes` | `string` | 否 | 仅输出。摄取到该 Document 中的原始字节大小。 |
| `mimeType` | `string` | 否 | 仅输出。该 Document 的 MIME 类型。 |

**响应示例**

```json
{
  "name": "string",
  "displayName": "string",
  "customMetadata": [
    {
      "key": "string",
      "stringValue": "string",
      "stringListValue": {
        "values": [
          "string"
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
```
