---
title: 文件搜索文档概览
description: 文件搜索文档（Document）资源：文档的列出、获取与删除方法，以及字段说明中文速查。
updated: 2026-12-11
---

File Search API 将你的原始源文件（即文档）引用为临时 File 对象。

## 方法

| 方法 | HTTP 请求 |
| --- | --- |
| [删除文档](/api-reference/file-search/documents/delete-document) | `DELETE``/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}` 删除一个 [`Document`](/api-reference/file-search/documents#Resource:Document)。 |
| [获取文档](/api-reference/file-search/documents/get-document) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}` 获取特定 [`Document`](/api-reference/file-search/documents#Resource:Document) 的信息。 |
| [列出文档](/api-reference/file-search/documents/list-documents) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/documents` 列出 `Corpus` 中的所有 [`Document`](/api-reference/file-search/documents#Resource:Document)。 |

## 资源

### Document

[`Document`](/api-reference/file-search/documents#Resource:Document) 是 `Chunk` 的集合。

**属性：**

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
