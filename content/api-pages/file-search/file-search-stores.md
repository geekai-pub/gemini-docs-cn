---
title: 文件搜索存储概览
description: 文件搜索存储（FileSearchStore）资源：存储的创建、删除、查询与导入上传方法及字段说明。
updated: 2026-12-11
---

File Search API 提供托管的问答服务，可基于 Google 的基础设施构建检索增强生成（RAG）系统。

## 方法

| 方法 | HTTP 请求 |
| --- | --- |
| [创建文件搜索存储](/api-reference/file-search/file-search-stores/create-file-search-store) | `POST``/v1beta/fileSearchStores` 创建一个空的 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore)。 |
| [删除文件搜索存储](/api-reference/file-search/file-search-stores/delete-file-search-store) | `DELETE``/v1beta/fileSearchStores/{fileSearchStore}` 删除一个 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore)。 |
| [获取文件搜索存储](/api-reference/file-search/file-search-stores/get-file-search-store) | `GET``/v1beta/fileSearchStores/{fileSearchStore}` 获取特定 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的信息。 |
| [列出文件搜索存储](/api-reference/file-search/file-search-stores/list-file-search-stores) | `GET``/v1beta/fileSearchStores` 列出用户拥有的所有 `FileSearchStore`。 |
| [导入文件](/api-reference/file-search/file-search-stores/import-file) | `POST``/v1beta/fileSearchStores/{fileSearchStore}:importFile` 从 File Service 将一个 `File` 导入到 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore)。 |
| [获取操作状态](/api-reference/file-search/file-search-stores/get-file-search-store-operation) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/operations/{operation}` 获取长时间运行操作的最新状态。 |
| [获取上传操作状态](/api-reference/file-search/file-search-stores/get-file-search-store-upload-operation) | `GET``/v1beta/fileSearchStores/{fileSearchStoresId}/upload/operations/{operationsId}` 获取长时间运行操作的最新状态。 |
| [上传到文件搜索存储](/api-reference/file-search/file-search-stores/upload-to-file-search-store) | `POST``/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore` 将数据上传到 FileSearchStore，先进行预处理与分块，再存储为 FileSearchStore 中的 Document。 |

## 资源

### FileSearchStore

[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 是 `Document` 的集合。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | 仅输出。不可变。标识符。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的资源名。它是一个 ID（即名称去掉 "fileSearchStores/" 前缀后的部分），最多可包含 40 个字符，只能是小写字母数字或连字符（-）。该字段仅输出。唯一名称将基于 `display_name` 加上 12 个字符的随机后缀生成。示例：`fileSearchStores/my-awesome-file-search-store-123a456b789c` 若未提供 `display_name`，名称将随机生成。 |
| `displayName` | `string` | 否 | 可选。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的可读显示名称。显示名称长度不得超过 512 个字符（含空格）。示例："Docs on Semantic Retriever" |
| `createTime` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 创建的时间戳。 |
| `updateTime` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 最后更新的时间戳。 |
| `activeDocumentsCount` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中已激活且可供检索的文档数量。 |
| `pendingDocumentsCount` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中正在处理中的文档数量。 |
| `failedDocumentsCount` | `string` | 否 | 仅输出。[`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中处理失败的文档数量。 |
| `sizeBytes` | `string` | 否 | 仅输出。摄取到 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中的原始字节大小。这是 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 中所有文档的总大小。 |
| `embeddingModel` | `string` | 否 | 可选。用于该 [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) 的嵌入模型。即模型的资源名，作为要使用的 Model 的 ID。格式：`models/{model}`。若未指定，将使用默认嵌入模型。 |
