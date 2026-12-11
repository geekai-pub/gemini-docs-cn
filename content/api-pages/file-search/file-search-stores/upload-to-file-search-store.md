---
title: 上传到文件搜索存储
description: 上传到文件搜索存储：`POST /v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore` 的参数、请求体与响应字段的中文说明。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore`

向 FileSearchStore 上传数据，在存入 FileSearchStore Document 之前先进行预处理和分块（chunking）。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | 文件搜索存储 ID。用于构成资源名 `fileSearchStores/{fileSearchStore}`。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `displayName` | `string` | 否 | 可选。所创建文档的显示名称。 |
| `customMetadata` | `CustomMetadata array` | 否 | 要与该数据关联的自定义元数据。 |
| `customMetadata.key` | `string` | 是 | 要存储的元数据的键。 |
| `customMetadata.value` | `Union type` | 否 | 联合字段 `value` 只能是以下各项之一： |
| `customMetadata.value.stringValue` | `string` | 否 | 要存储的元数据的字符串值。 |
| `customMetadata.value.stringListValue` | `StringList` | 否 | 要存储的元数据的 StringList 值。 |
| `customMetadata.value.stringListValue.values` | `string array` | 否 | 要存储的元数据的字符串值列表。 |
| `customMetadata.value.numericValue` | `number` | 否 | 要存储的元数据的数值。 |
| `chunkingConfig` | `ChunkingConfig` | 否 | 可选。用于告知服务如何对数据分块的配置。如果未提供，服务将使用默认参数。 |
| `chunkingConfig.config` | `Union type` | 否 | 要使用的分块配置。联合字段 `config` 只能是以下各项之一： |
| `chunkingConfig.config.whiteSpaceConfig` | `WhiteSpaceConfig` | 否 | 空白字符分块配置。 |
| `chunkingConfig.config.whiteSpaceConfig.maxTokensPerChunk` | `integer` | 否 | 每个分块的最大 token 数量。对于该分块算法，token 按词（word）来定义。注意：我们在这里把 token 定义为按空白字符切分的词，而非分词器（tokenizer）的输出。截至 2025-04-17，最新的 Gemini 嵌入模型的上下文窗口为 8192 个 token。我们假设平均每个词为 5 个字符。因此，我们把上限设为 2**9，即 512 个词；若按最坏情况每个字符对应一个 token 计算，则为 2560 个 token。这是一个保守估计，旨在防止上下文窗口溢出。 |
| `chunkingConfig.config.whiteSpaceConfig.maxOverlapTokens` | `integer` | 否 | 两个相邻分块之间重叠 token 的最大数量。 |
| `mimeType` | `string` | 否 | 可选。数据的 MIME 类型。如果未提供，将根据上传的内容推断。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID:uploadToFileSearchStore" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `error` | `Status` | 否 | 操作失败或取消时的错误结果。 |
| `error.code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `error.message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化，并通过 google.rpc.Status.details 字段传递，或者由客户端进行本地化。 |
| `error.details` | `object array` | 否 | 携带错误详情的一组消息。API 可以使用一组通用的消息类型。 |
| `response` | `UploadToFileSearchStoreResponse` | 否 | — |
| `response.parent` | `string` | 否 | 包含 `Document`s 的 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的名称。示例：`fileSearchStores/my-file-search-store-123` |
| `response.documentName` | `string` | 否 | 不可变。标识符。所导入 `Document` 的标识符。示例：`fileSearchStores/my-file-search-store-123a456b789c` |
| `response.mimeType` | `string` | 否 | 该文件的 MIME 类型。 |
| `response.sizeBytes` | `string` | 否 | 该文件的大小（以字节为单位）。 |
| `name` | `string` | 否 | 由服务器分配的名称，仅在最初返回它的同一服务内唯一。如果使用默认的 HTTP 映射，`name` 应为以 `operations/{unique_id}` 结尾的资源名。 |
| `metadata` | `UploadToFileSearchStoreMetadata` | 否 | — |
| `done` | `boolean` | 否 | 如果该值为 `false`，表示操作仍在进行中。如果为 `true`，表示操作已完成，此时 `error` 或 `response` 之一可用。 |


**示例响应**

```json
{
  "error": {
    "code": 0,
    "message": "string",
    "details": [
      {}
    ]
  },
  "response": {
    "parent": "string",
    "documentName": "string",
    "mimeType": "string",
    "sizeBytes": "string"
  },
  "name": "string",
  "metadata": {},
  "done": true
}
```
