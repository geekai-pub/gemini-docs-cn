---
title: 导入文件
description: 把 File Service 中的 `File` 导入到 `FileSearchStore`：说明路径参数、请求体（元数据与分块配置）以及长时间运行操作的响应字段。
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}:importFile`

把一个 `File` 从 File Service 导入到 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore)。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | 文件搜索存储 ID。用于构成资源名 `fileSearchStores/{fileSearchStore}`。 |


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileName` | `string` | 是 | 要导入的 `File` 的名称。示例：`files/abc-123` |
| `customMetadata` | `CustomMetadata array` | 否 | 要与该文件关联的自定义元数据。 |
| `customMetadata.key` | `string` | 是 | 要存储的元数据的键。 |
| `customMetadata.value` | `Union type` | 否 | 联合字段 `value` 只能取以下值之一： |
| `customMetadata.value.stringValue` | `string` | 否 | 要存储的元数据的字符串值。 |
| `customMetadata.value.stringListValue` | `StringList` | 否 | 要存储的元数据的 StringList 值。 |
| `customMetadata.value.stringListValue.values` | `string array` | 否 | 要存储的元数据的字符串取值列表。 |
| `customMetadata.value.numericValue` | `number` | 否 | 要存储的元数据的数值。 |
| `chunkingConfig` | `ChunkingConfig` | 否 | 可选。用于告知服务如何对该文件进行分块的配置。若未提供，服务将使用默认参数。 |
| `chunkingConfig.config` | `Union type` | 否 | 要使用的分块配置。联合字段 `config` 只能取以下值之一： |
| `chunkingConfig.config.whiteSpaceConfig` | `WhiteSpaceConfig` | 否 | 空白符分块配置。 |
| `chunkingConfig.config.whiteSpaceConfig.maxTokensPerChunk` | `integer` | 否 | 每个分块的最大 tokens 数。对于该分块算法，token 按单词计算。注意：这里把 token 定义为按空白符切分的单词，而不是分词器的输出。截至 2025-04-17，最新 Gemini 嵌入模型的上下文窗口为 8192 tokens。我们假设平均每个单词 5 个字符，因此将上限设为 2**9，即 512 个单词，或按最坏情况每字符一个 token 计算为 2560 tokens。这是一个保守估计，用于防止上下文窗口溢出。 |
| `chunkingConfig.config.whiteSpaceConfig.maxOverlapTokens` | `integer` | 否 | 两个相邻分块之间允许的最大重叠 tokens 数。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID:importFile" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "fileName": "string"
}'
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `error` | `Status` | 否 | 操作失败或被取消时返回的错误结果。 |
| `error.code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `error.message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化，并通过 google.rpc.Status.details 字段传递，或由客户端本地化。 |
| `error.details` | `object array` | 否 | 承载错误详情的消息列表。API 可使用一组通用的消息类型。 |
| `response` | `ImportFileResponse` | 否 | — |
| `response.parent` | `string` | 否 | 包含 `Document` 的 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 名称。示例：`fileSearchStores/my-file-search-store-123` |
| `response.documentName` | `string` | 否 | 不可变。标识符。所导入 `Document` 的标识符。示例：`fileSearchStores/my-file-search-store-123/documents/my-awesome-doc-123a456b789c` |
| `name` | `string` | 否 | 由服务器分配的名称，仅在其最初返回的同一服务内唯一。如果使用默认的 HTTP 映射，`name` 应为以 `operations/{unique_id}` 结尾的资源名。 |
| `metadata` | `ImportFileMetadata` | 否 | — |
| `done` | `boolean` | 否 | 若值为 `false`，表示操作仍在进行中。若为 `true`，表示操作已完成，此时 `error` 或 `response` 之一可用。 |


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
    "documentName": "string"
  },
  "name": "string",
  "metadata": {},
  "done": true
}
```
