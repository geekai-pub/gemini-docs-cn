---
title: 文件搜索存储概览
description: 
updated: 2026-12-11
---

The File Search API provides a hosted question answering service for building Retrieval Augmented Generation (RAG) systems using Google's infrastructure.

## Methods  


| Method | HTTP request |
| --- | --- |
| [Creating a file search store](/api-reference/file-search/file-search-stores/create-file-search-store) | `POST``/v1beta/fileSearchStores` Creates an empty [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). |
| [Deleting a file search store](/api-reference/file-search/file-search-stores/delete-file-search-store) | `DELETE``/v1beta/fileSearchStores/{fileSearchStore}` Deletes a [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). |
| [Getting a file search store](/api-reference/file-search/file-search-stores/get-file-search-store) | `GET``/v1beta/fileSearchStores/{fileSearchStore}` Gets information about a specific [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). |
| [Listing file search stores](/api-reference/file-search/file-search-stores/list-file-search-stores) | `GET``/v1beta/fileSearchStores` Lists all `FileSearchStores` owned by the user. |
| [Importing a file](/api-reference/file-search/file-search-stores/import-file) | `POST``/v1beta/fileSearchStores/{fileSearchStore}:importFile` Imports a `File` from File Service to a [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). |
| [Getting an operation](/api-reference/file-search/file-search-stores/get-file-search-store-operation) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/operations/{operation}` Gets the latest state of a long-running operation. |
| [Getting an upload operation](/api-reference/file-search/file-search-stores/get-file-search-store-upload-operation) | `GET``/v1beta/fileSearchStores/{fileSearchStoresId}/upload/operations/{operationsId}` Gets the latest state of a long-running operation. |
| [Uploading to a file search store](/api-reference/file-search/file-search-stores/upload-to-file-search-store) | `POST``/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore` Uploads data to a FileSearchStore, preprocesses and chunks before storing it in a FileSearchStore Document. |


## Resources  

### FileSearchStore  

A [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) is a collection of `Document`s.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 否 | Output only. Immutable. Identifier. The [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) resource name. It is an ID (name excluding the "fileSearchStores/" prefix) that can contain up to 40 characters that are lowercase alphanumeric or dashes (-). It is output only. The unique name will be derived from `display_name` along with a 12 character random suffix. Example: `fileSearchStores/my-awesome-file-search-store-123a456b789c` If `display_name` is not provided, the name will be randomly generated. |
| `displayName` | `string` | 否 | Optional. The human-readable display name for the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). The display name must be no more than 512 characters in length, including spaces. Example: "Docs on Semantic Retriever" |
| `createTime` | `string` | 否 | Output only. The Timestamp of when the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) was created. |
| `updateTime` | `string` | 否 | Output only. The Timestamp of when the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) was last updated. |
| `activeDocumentsCount` | `string` | 否 | Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) that are active and ready for retrieval. |
| `pendingDocumentsCount` | `string` | 否 | Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) that are being processed. |
| `failedDocumentsCount` | `string` | 否 | Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) that have failed processing. |
| `sizeBytes` | `string` | 否 | Output only. The size of raw bytes ingested into the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). This is the total size of all the documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). |
| `embeddingModel` | `string` | 否 | Optional. The embedding model to use for the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). The model's resource name. This serves as an ID for the Model to use. Format: `models/{model}`. If not specified, the default embedding model will be used. |
