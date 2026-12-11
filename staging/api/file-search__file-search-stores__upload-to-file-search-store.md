---
title: 上传到文件搜索存储
description: 
updated: 2026-12-11
---

`POST` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore`

Uploads data to a FileSearchStore, preprocesses and chunks before storing
it in a FileSearchStore Document.


## Parameters  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `fileSearchStore` | `string` | 是 | The file search store ID. Forms the resource name `fileSearchStores/{fileSearchStore}`. |


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `displayName` | `string` | 否 | Optional. Display name of the created document. |
| `customMetadata` | `CustomMetadata array` | 否 | Custom metadata to be associated with the data. |
| `customMetadata.key` | `string` | 是 | The key of the metadata to store. |
| `customMetadata.value` | `Union type` | 否 | Union field `value` can be only one of the following: |
| `customMetadata.value.stringValue` | `string` | 否 | The string value of the metadata to store. |
| `customMetadata.value.stringListValue` | `StringList` | 否 | The StringList value of the metadata to store. |
| `customMetadata.value.stringListValue.values` | `string array` | 否 | The string values of the metadata to store. |
| `customMetadata.value.numericValue` | `number` | 否 | The numeric value of the metadata to store. |
| `chunkingConfig` | `ChunkingConfig` | 否 | Optional. Config for telling the service how to chunk the data. If not provided, the service will use default parameters. |
| `chunkingConfig.config` | `Union type` | 否 | The chunking configuration to use. Union field `config` can be only one of the following: |
| `chunkingConfig.config.whiteSpaceConfig` | `WhiteSpaceConfig` | 否 | White space chunking configuration. |
| `chunkingConfig.config.whiteSpaceConfig.maxTokensPerChunk` | `integer` | 否 | Maximum number of tokens per chunk. Tokens are defined as words for this chunking algorithm. Note: we are defining tokens as words split by whitespace as opposed to the output of a tokenizer. The context window of the latest gemini embedding model as of 2025-04-17 is currently 8192 tokens. We assume that the average word is 5 characters. Therefore, we set the upper limit to 2**9, which is 512 words, or 2560 tokens, assuming worst case a character per token. This is a conservative estimate meant to prevent context window overflow. |
| `chunkingConfig.config.whiteSpaceConfig.maxOverlapTokens` | `integer` | 否 | Maximum number of overlapping tokens between two adjacent chunks. |
| `mimeType` | `string` | 否 | Optional. MIME type of the data. If not provided, it will be inferred from the uploaded content. |


**Example request** 


:::tabs

@tab REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID:uploadToFileSearchStore" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

:::


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `error` | `Status` | 否 | The error result of the operation in case of failure or cancellation. |
| `error.code` | `integer` | 否 | The status code, which should be an enum value of google.rpc.Code. |
| `error.message` | `string` | 否 | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |
| `error.details` | `object array` | 否 | A list of messages that carry the error details. There is a common set of message types for APIs to use. |
| `response` | `UploadToFileSearchStoreResponse` | 否 | — |
| `response.parent` | `string` | 否 | The name of the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) containing `Document`s. Example: `fileSearchStores/my-file-search-store-123` |
| `response.documentName` | `string` | 否 | Immutable. Identifier. The identifier for the `Document` imported. Example: `fileSearchStores/my-file-search-store-123a456b789c` |
| `response.mimeType` | `string` | 否 | MIME type of the file. |
| `response.sizeBytes` | `string` | 否 | Size of the file in bytes. |
| `name` | `string` | 否 | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `metadata` | `UploadToFileSearchStoreMetadata` | 否 | — |
| `done` | `boolean` | 否 | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |


**Example response** 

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
