---
title: 全部方法
description: 全部方法：全部方法索引与数据模型字段的中文速查。
updated: 2026-12-11
---

本页汇总「全部方法」的方法索引与数据模型字段，内容按上游 API 定义整理；字段名与类型保持原样，未列出的嵌套结构请以上游定义为最终依据。

## Interactions API

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建交互](/api-reference/interactions-api/create-interaction) | `POST` | `/v1beta/interactions` |
| [取消交互](/api-reference/interactions-api/cancel-interaction-by-id) | `POST` | `/v1beta/interactions/{id}/cancel` |
| [获取交互](/api-reference/interactions-api/get-interaction-by-id) | `GET` | `/v1beta/interactions/{id}` |
| [删除交互](/api-reference/interactions-api/delete-interaction) | `DELETE` | `/v1beta/interactions/{id}` |

## 智能体 API（Agents）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建智能体](/api-reference/agents/create-agent) | `POST` | `/v1beta/agents` |
| [列出智能体](/api-reference/agents/list-agents) | `GET` | `/v1beta/agents` |
| [获取智能体](/api-reference/agents/get-agent) | `GET` | `/v1beta/agents/{agentsId}` |
| [删除智能体](/api-reference/agents/delete-agent) | `DELETE` | `/v1beta/agents/{agentsId}` |

## Webhooks API

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建 Webhook](/api-reference/webhooks/create-webhook) | `POST` | `/v1beta/webhooks` |
| [测试 Webhook](/api-reference/webhooks/ping-webhook) | `POST` | `/v1beta/webhooks/{id}:ping` |
| [轮换签名密钥](/api-reference/webhooks/rotate-signing-secret) | `POST` | `/v1beta/webhooks/{id}:rotateSigningSecret` |
| [列出 Webhook](/api-reference/webhooks/list-webhooks) | `GET` | `/v1beta/webhooks` |
| [获取 Webhook](/api-reference/webhooks/get-webhook) | `GET` | `/v1beta/webhooks/{id}` |
| [更新 Webhook](/api-reference/webhooks/update-webhook) | `PATCH` | `/v1beta/webhooks/{id}` |
| [删除 Webhook](/api-reference/webhooks/delete-webhook) | `DELETE` | `/v1beta/webhooks/{id}` |

## 触发器 API（Triggers）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建触发器](/api-reference/triggers/create-trigger) | `POST` | `/v1beta/triggers` |
| [运行触发器](/api-reference/triggers/run-trigger) | `POST` | `/v1beta/triggers/{triggerId}/executions` |
| [列出触发器](/api-reference/triggers/list-triggers) | `GET` | `/v1beta/triggers` |
| [获取触发器](/api-reference/triggers/get-trigger) | `GET` | `/v1beta/triggers/{id}` |
| [列出触发器执行记录](/api-reference/triggers/list-trigger-executions) | `GET` | `/v1beta/triggers/{triggerId}/executions` |
| [更新触发器](/api-reference/triggers/update-trigger) | `PATCH` | `/v1beta/triggers/{id}` |
| [删除触发器](/api-reference/triggers/delete-trigger) | `DELETE` | `/v1beta/triggers/{id}` |

## 环境 API（Environments）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建环境](/api-reference/environments/create-environment) | `POST` | `/v1beta/environments` |
| [列出环境](/api-reference/environments/list-environments) | `GET` | `/v1beta/environments` |
| [获取环境文件列表](/api-reference/environments/get-environment-files) | `GET` | `/v1beta/environments/{environment}/files/{path}` |
| [获取环境](/api-reference/environments/get-environment) | `GET` | `/v1beta/environments/{id}` |
| [开始上传环境文件](/api-reference/environments/start-environment-file-upload) | `PUT` | `—` |
| [删除环境](/api-reference/environments/delete-environment) | `DELETE` | `/v1beta/environments/{id}` |

## 语音 API（Voices）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建语音](/api-reference/voices/create-voice) | `POST` | `/v1beta/voices` |
| [列出语音](/api-reference/voices/list-voices) | `GET` | `/v1beta/voices` |
| [获取语音](/api-reference/voices/get-voice) | `GET` | `/v1beta/voices/{voicesId}` |
| [删除语音](/api-reference/voices/delete-voice) | `DELETE` | `/v1beta/voices/{voicesId}` |

## 凭证 API（Credentials）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建凭证](/api-reference/credentials/create-credential) | `POST` | `/v1beta/credentials` |
| [列出凭证](/api-reference/credentials/list-credentials) | `GET` | `/v1beta/credentials` |
| [获取凭证](/api-reference/credentials/get-credential) | `GET` | `/v1beta/credentials/{id}` |
| [更新凭证](/api-reference/credentials/update-credential) | `PATCH` | `/v1beta/credentials/{id}` |
| [删除凭证](/api-reference/credentials/delete-credential) | `DELETE` | `/v1beta/credentials/{id}` |

## 决策 API（Decisions）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建决策](/api-reference/decisions/create-decision) | `POST` | `/v1beta/decisions` |

## GenerateContent（内容生成）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [生成内容](/api-reference/generate-content/generate-content) | `POST` | `/v1beta/models/{model}:generateContent` |
| [流式生成内容](/api-reference/generate-content/stream-generate-content) | `POST` | `/v1beta/models/{model}:streamGenerateContent` |
| [创建临时令牌](/api-reference/generate-content/create-token) | `POST` | `/v1beta/auth_tokens` |

## 模型服务（Models）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [获取模型](/api-reference/models/get-model) | `GET` | `/v1beta/models/{model}` |
| [列出模型](/api-reference/models/list-models) | `GET` | `/v1beta/models` |

## Batch API

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [批量生成内容](/api-reference/batch-api/batch-generate-content) | `POST` | `/v1beta/models/{model}:batchGenerateContent` |
| [异步批量生成嵌入](/api-reference/batch-api/async-batch-embed-content) | `POST` | `/v1beta/models/{model}:asyncBatchEmbedContent` |
| [获取批处理任务](/api-reference/batch-api/get-batch) | `GET` | `/v1beta/batches/{generateContentBatch}` |
| [列出批处理任务](/api-reference/batch-api/list-batches) | `GET` | `/v1beta/batches` |
| [取消批处理任务](/api-reference/batch-api/cancel-batch) | `POST` | `/v1beta/batches/{generateContentBatch}:cancel` |
| [删除批处理任务](/api-reference/batch-api/delete-batch) | `DELETE` | `/v1beta/batches/{generateContentBatch}` |
| [更新内容批处理](/api-reference/batch-api/update-generate-content-batch) | `PATCH` | `/v1beta/batches/{generateContentBatch}:updateGenerateContentBatch` |
| [更新嵌入批处理](/api-reference/batch-api/update-embed-content-batch) | `PATCH` | `/v1beta/batches/{generateContentBatch}:updateEmbedContentBatch` |

## Files API（文件）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [获取文件](/api-reference/files/get-file) | `GET` | `/v1beta/files/{file}` |
| [列出文件](/api-reference/files/list-files) | `GET` | `/v1beta/files` |
| [删除文件](/api-reference/files/delete-file) | `DELETE` | `/v1beta/files/{file}` |
| [注册文件](/api-reference/files/register-files) | `POST` | `/v1beta/files:register` |
| [创建文件](/api-reference/files/create-file) | `POST` | `/v1beta/files` |

## Token 计数

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [计算 Token 数](/api-reference/tokens/count-tokens) | `POST` | `/v1beta/models/{model}:countTokens` |

## 上下文缓存（Caching）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建缓存内容](/api-reference/caching/create-cached-content) | `POST` | `/v1beta/cachedContents` |
| [列出缓存内容](/api-reference/caching/list-cached-contents) | `GET` | `/v1beta/cachedContents` |
| [获取缓存内容](/api-reference/caching/get-cached-content) | `GET` | `/v1beta/cachedContents/{id}` |
| [更新缓存内容](/api-reference/caching/update-cached-content) | `PATCH` | `/v1beta/cachedContents/{id}` |
| [删除缓存内容](/api-reference/caching/delete-cached-content) | `DELETE` | `/v1beta/cachedContents/{id}` |

## 嵌入（Embeddings）

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [生成嵌入](/api-reference/embeddings/embed-content) | `POST` | `/v1beta/models/{model}:embedContent` |
| [批量生成嵌入](/api-reference/embeddings/batch-embed-contents) | `POST` | `/v1beta/models/{model}:batchEmbedContents` |
| [异步批量生成嵌入](/api-reference/embeddings/async-batch-embed-content) | `POST` | `/v1beta/models/{model}:asyncBatchEmbedContent` |

## 文件搜索存储

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [创建文件搜索存储](/api-reference/file-search/file-search-stores/create-file-search-store) | `POST` | `/v1beta/fileSearchStores` |
| [删除文件搜索存储](/api-reference/file-search/file-search-stores/delete-file-search-store) | `DELETE` | `/v1beta/fileSearchStores/{fileSearchStore}` |
| [获取文件搜索存储](/api-reference/file-search/file-search-stores/get-file-search-store) | `GET` | `/v1beta/fileSearchStores/{fileSearchStore}` |
| [列出文件搜索存储](/api-reference/file-search/file-search-stores/list-file-search-stores) | `GET` | `/v1beta/fileSearchStores` |
| [导入文件](/api-reference/file-search/file-search-stores/import-file) | `POST` | `/v1beta/fileSearchStores/{fileSearchStore}:importFile` |
| [获取存储操作状态](/api-reference/file-search/file-search-stores/get-file-search-store-operation) | `GET` | `/v1beta/fileSearchStores/{fileSearchStore}/operations/{operation}` |
| [获取上传操作状态](/api-reference/file-search/file-search-stores/get-file-search-store-upload-operation) | `GET` | `/v1beta/fileSearchStores/{fileSearchStoresId}/upload/operations/{operationsId}` |
| [上传到文件搜索存储](/api-reference/file-search/file-search-stores/upload-to-file-search-store) | `POST` | `/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore` |

## 文件搜索文档

| 方法 | HTTP | 路径 |
| --- | --- | --- |
| [删除文档](/api-reference/file-search/documents/delete-document) | `DELETE` | `/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}` |
| [获取文档](/api-reference/file-search/documents/get-document) | `GET` | `/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}` |
| [列出文档](/api-reference/file-search/documents/list-documents) | `GET` | `/v1beta/fileSearchStores/{fileSearchStore}/documents` |

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
