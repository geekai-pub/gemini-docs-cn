---
title: 全部方法
description: 按参考页面分组的 Gemini API 全部 REST 方法列表。
updated: 2026-12-11
---

Gemini API 中的每个 REST 方法，按参考页面分组。以下所有路径均相对于 `https://generativelanguage.googleapis.com`。

## Gemini 交互 API

有关请求和响应的详细信息，请参阅 [Gemini 交互 API 参考](/api-reference/interactions-api)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建交互](/api-reference/interactions-api/create-interaction) | `POST``/v1beta/interactions` 创建新的交互。 |
| [取消交互](/api-reference/interactions-api/cancel-interaction-by-id) | `POST``/v1beta/interactions/{id}/cancel` 按 ID 取消交互。 |
| [获取交互](/api-reference/interactions-api/get-interaction-by-id) | `GET``/v1beta/interactions/{id}` 根据 `Interaction.id` 检索单个交互的完整详细信息。 |
| [删除交互](/api-reference/interactions-api/delete-interaction) | `DELETE``/v1beta/interactions/{id}` 按 ID 删除交互。 |


## Gemini 智能体 API

有关请求和响应的详细信息，请参阅 [Gemini 智能体 API 参考](/api-reference/agents)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建智能体](/api-reference/agents/create-agent) | `POST``/v1beta/agents` 创建新的 Agent（SDK 的类型化版本）。 |
| [列出智能体](/api-reference/agents/list-agents) | `GET``/v1beta/agents` 列出所有 Agent。 |
| [获取智能体](/api-reference/agents/get-agent) | `GET``/v1beta/agents/{agentsId}` 获取指定的 Agent。 |
| [删除智能体](/api-reference/agents/delete-agent) | `DELETE``/v1beta/agents/{agentsId}` 删除 Agent。 |


## Gemini Webhook API

有关请求和响应的详细信息，请参阅 [Gemini Webhook API 参考](/api-reference/webhooks)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建 Webhook](/api-reference/webhooks/create-webhook) | `POST``/v1beta/webhooks` 创建新的 Webhook。 |
| [对 Webhook 执行 Ping](/api-reference/webhooks/ping-webhook) | `POST``/v1beta/webhooks/{id}:ping` 向 Webhook 发送 ping 事件。 |
| [轮换 Webhook 签名密钥](/api-reference/webhooks/rotate-signing-secret) | `POST``/v1beta/webhooks/{id}:rotateSigningSecret` 为 Webhook 生成新的签名密钥。 |
| [列出 Webhook](/api-reference/webhooks/list-webhooks) | `GET``/v1beta/webhooks` 列出所有 Webhook。 |
| [获取 Webhook](/api-reference/webhooks/get-webhook) | `GET``/v1beta/webhooks/{id}` 获取指定的 Webhook。 |
| [更新 Webhook](/api-reference/webhooks/update-webhook) | `PATCH``/v1beta/webhooks/{id}` 更新现有的 Webhook。 |
| [删除 Webhook](/api-reference/webhooks/delete-webhook) | `DELETE``/v1beta/webhooks/{id}` 删除 Webhook。 |


## Gemini 触发器 API

有关请求和响应的详细信息，请参阅 [Gemini 触发器 API 参考](/api-reference/triggers)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建触发器](/api-reference/triggers/create-trigger) | `POST``/v1beta/triggers` 创建新的触发器，它将在给定的 cron 计划上调用指定的智能体。 |
| [运行触发器](/api-reference/triggers/run-trigger) | `POST``/v1beta/triggers/{triggerId}/executions` 立即运行触发器。 |
| [列出触发器](/api-reference/triggers/list-triggers) | `GET``/v1beta/triggers` 列出项目的触发器。 |
| [获取触发器](/api-reference/triggers/get-trigger) | `GET``/v1beta/triggers/{id}` 获取单个触发器的详细信息。 |
| [列出触发器执行记录](/api-reference/triggers/list-trigger-executions) | `GET``/v1beta/triggers/{triggerId}/executions` 列出触发器的执行记录。 |
| [更新触发器](/api-reference/triggers/update-trigger) | `PATCH``/v1beta/triggers/{id}` 更新触发器。 |
| [删除触发器](/api-reference/triggers/delete-trigger) | `DELETE``/v1beta/triggers/{id}` 删除触发器。 |


## Gemini 环境 API

有关请求和响应的详细信息，请参阅 [Gemini 环境 API 参考](/api-reference/environments)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建环境](/api-reference/environments/create-environment) | `POST``/v1beta/environments` 创建环境。 |
| [列出环境](/api-reference/environments/list-environments) | `GET``/v1beta/environments` 列出环境。 |
| [获取环境文件](/api-reference/environments/get-environment-files) | `GET``/v1beta/environments/{environment}/files/{path}` 从环境的快照中检索文件元数据或目录内容。 |
| [获取环境](/api-reference/environments/get-environment) | `GET``/v1beta/environments/{id}` 获取环境。 |
| [上传环境文件](/api-reference/environments/start-environment-file-upload) | `PUT``/upload/v1beta/environments/{environment}/files/{path}` 为环境工作区中的文件启动可续传的上传会话。 |
| [删除环境](/api-reference/environments/delete-environment) | `DELETE``/v1beta/environments/{id}` 删除环境。 |


## Gemini 语音 API

有关请求和响应的详细信息，请参阅 [Gemini 语音 API 参考](/api-reference/voices)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建语音](/api-reference/voices/create-voice) | `POST``/v1beta/voices` 根据自然语言提示词（`VOICE_TYPE_PROMPTED`）或参考音频与同意音频录音（`VOICE_TYPE_REPLICATED`）创建自定义语音。 |
| [列出语音](/api-reference/voices/list-voices) | `GET``/v1beta/voices` 列出调用方拥有的已存储自定义语音（按从新到旧排序），随后是来自 Google 语音目录的预构建系统语音。 |
| [获取语音](/api-reference/voices/get-voice) | `GET``/v1beta/voices/{voicesId}` 按资源名获取已存储的自定义语音（`store = true`）。 |
| [删除语音](/api-reference/voices/delete-voice) | `DELETE``/v1beta/voices/{voicesId}` 按资源名删除已存储的自定义语音（`store = true`）。 |


## Gemini 凭证 API

有关请求和响应的详细信息，请参阅 [Gemini 凭证 API 参考](/api-reference/credentials)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建凭证](/api-reference/credentials/create-credential) | `POST``/v1beta/credentials` 创建新的凭证。 |
| [列出凭证](/api-reference/credentials/list-credentials) | `GET``/v1beta/credentials` 列出凭证。 |
| [获取凭证](/api-reference/credentials/get-credential) | `GET``/v1beta/credentials/{id}` 按 ID 获取凭证。 |
| [更新凭证](/api-reference/credentials/update-credential) | `PATCH``/v1beta/credentials/{id}` 更新凭证。 |
| [删除凭证](/api-reference/credentials/delete-credential) | `DELETE``/v1beta/credentials/{id}` 删除凭证。 |


## Gemini 决策 API

有关请求和响应的详细信息，请参阅 [Gemini 决策 API 参考](/api-reference/decisions)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建决策](/api-reference/decisions/create-decision) | `POST``/v1beta/decisions` 针对共享输入评估一批结构化决策问题。 |


## 生成内容

有关请求和响应的详细信息，请参阅 [生成内容参考](/api-reference/generate-content)。


| 方法 | HTTP 请求 |
| --- | --- |
| [生成内容](/api-reference/generate-content/generate-content) | `POST``/v1beta/models/{model}:generateContent` 根据输入 `GenerateContentRequest` 生成模型响应。 |
| [流式生成内容](/api-reference/generate-content/stream-generate-content) | `POST``/v1beta/models/{model}:streamGenerateContent` 根据输入 `GenerateContentRequest` 从模型生成[流式响应](/docs/text-generation#streaming-responses)。 |
| [创建临时身份验证令牌](/api-reference/generate-content/create-token) | `POST``/v1beta/auth_tokens` 创建可用于约束 BidiGenerateContent 会话行为的令牌。 |


## 模型

有关请求和响应的详细信息，请参阅 [模型参考](/api-reference/models)。


| 方法 | HTTP 请求 |
| --- | --- |
| [获取模型](/api-reference/models/get-model) | `GET``/v1beta/models/{model}` 获取特定 `Model` 的信息，例如其版本号、token 限制、[参数](/docs/prompting-strategies#model-parameters) 和其他元数据。 |
| [列出模型](/api-reference/models/list-models) | `GET``/v1beta/models` 列出可通过 Gemini API 使用的 [`Model`](/docs/models)。 |


## 批处理 API

有关请求和响应的详细信息，请参阅 [批处理 API 参考](/api-reference/batch-api)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建内容生成批处理](/api-reference/batch-api/batch-generate-content) | `POST``/v1beta/models/{model}:batchGenerateContent` 将一批 `GenerateContent` 请求加入队列以进行批处理。 |
| [创建嵌入批处理](/api-reference/batch-api/async-batch-embed-content) | `POST``/v1beta/models/{model}:asyncBatchEmbedContent` 将一批 `EmbedContent` 请求加入队列以进行批处理。 |
| [获取批处理](/api-reference/batch-api/get-batch) | `GET``/v1beta/batches/{generateContentBatch}` 获取长时间运行操作的最新状态。 |
| [列出批处理](/api-reference/batch-api/list-batches) | `GET``/v1beta/batches` 列出请求中与指定过滤条件匹配的操作。 |
| [取消批处理](/api-reference/batch-api/cancel-batch) | `POST``/v1beta/batches/{generateContentBatch}:cancel` 对长时间运行操作启动异步取消。 |
| [删除批处理](/api-reference/batch-api/delete-batch) | `DELETE``/v1beta/batches/{generateContentBatch}` 删除长时间运行操作。 |
| [更新内容生成批处理](/api-reference/batch-api/update-generate-content-batch) | `PATCH``/v1beta/batches/{generateContentBatch}:updateGenerateContentBatch` 更新一批用于批处理的 GenerateContent 请求。 |
| [更新嵌入批处理](/api-reference/batch-api/update-embed-content-batch) | `PATCH``/v1beta/batches/{generateContentBatch}:updateEmbedContentBatch` 更新一批用于批处理的 EmbedContent 请求。 |


## 使用文件

有关请求和响应的详细信息，请参阅 [使用文件参考](/api-reference/files)。


| 方法 | HTTP 请求 |
| --- | --- |
| [获取文件](/api-reference/files/get-file) | `GET``/v1beta/files/{file}` 获取给定 `File` 的元数据。 |
| [列出文件](/api-reference/files/list-files) | `GET``/v1beta/files` 列出发起请求的项目拥有的 `File` 的元数据。 |
| [删除文件](/api-reference/files/delete-file) | `DELETE``/v1beta/files/{file}` 删除 `File`。 |
| [注册文件](/api-reference/files/register-files) | `POST``/v1beta/files:register` 向 FileService 注册 Google Cloud Storage 文件。 |
| [创建文件](/api-reference/files/create-file) | `POST``/v1beta/files` 创建 `File`。 |


## 统计 token

有关请求和响应的详细信息，请参阅 [统计 token 参考](/api-reference/tokens)。


| 方法 | HTTP 请求 |
| --- | --- |
| [统计 token](/api-reference/tokens/count-tokens) | `POST``/v1beta/models/{model}:countTokens` 对输入 `Content` 运行模型的分词器并返回 token 数。 |


## 缓存

有关请求和响应的详细信息，请参阅 [缓存参考](/api-reference/caching)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建缓存内容](/api-reference/caching/create-cached-content) | `POST``/v1beta/cachedContents` 创建 CachedContent 资源。 |
| [列出缓存内容](/api-reference/caching/list-cached-contents) | `GET``/v1beta/cachedContents` 列出 CachedContent。 |
| [获取缓存内容](/api-reference/caching/get-cached-content) | `GET``/v1beta/cachedContents/{id}` 读取 CachedContent 资源。 |
| [更新缓存内容](/api-reference/caching/update-cached-content) | `PATCH``/v1beta/cachedContents/{id}` 更新 CachedContent 资源（仅过期时间可更新）。 |
| [删除缓存内容](/api-reference/caching/delete-cached-content) | `DELETE``/v1beta/cachedContents/{id}` 删除 CachedContent 资源。 |


## 嵌入

有关请求和响应的详细信息，请参阅 [嵌入参考](/api-reference/embeddings)。


| 方法 | HTTP 请求 |
| --- | --- |
| [生成内容嵌入](/api-reference/embeddings/embed-content) | `POST``/v1beta/models/{model}:embedContent` 使用指定的 [Gemini 嵌入模型](/docs/models#specialized-task-models) 从输入 `Content` 生成文本嵌入向量。 |
| [批量生成内容嵌入](/api-reference/embeddings/batch-embed-contents) | `POST``/v1beta/models/{model}:batchEmbedContents` 从输入 `Content` 生成多个嵌入向量，该输入由一批以 `EmbedContentRequest` 对象表示的字符串组成。 |
| [创建嵌入批处理](/api-reference/embeddings/async-batch-embed-content) | `POST``/v1beta/models/{model}:asyncBatchEmbedContent` 将一批 `EmbedContent` 请求加入队列以进行批处理。 |


## 文件搜索存储

有关请求和响应的详细信息，请参阅 [文件搜索存储参考](/api-reference/file-search/file-search-stores)。


| 方法 | HTTP 请求 |
| --- | --- |
| [创建文件搜索存储](/api-reference/file-search/file-search-stores/create-file-search-store) | `POST``/v1beta/fileSearchStores` 创建空的 `FileSearchStore`。 |
| [删除文件搜索存储](/api-reference/file-search/file-search-stores/delete-file-search-store) | `DELETE``/v1beta/fileSearchStores/{fileSearchStore}` 删除 `FileSearchStore`。 |
| [获取文件搜索存储](/api-reference/file-search/file-search-stores/get-file-search-store) | `GET``/v1beta/fileSearchStores/{fileSearchStore}` 获取特定 `FileSearchStore` 的信息。 |
| [列出文件搜索存储](/api-reference/file-search/file-search-stores/list-file-search-stores) | `GET``/v1beta/fileSearchStores` 列出用户拥有的所有 `FileSearchStore`。 |
| [导入文件](/api-reference/file-search/file-search-stores/import-file) | `POST``/v1beta/fileSearchStores/{fileSearchStore}:importFile` 将 `File` 从文件服务导入到 `FileSearchStore`。 |
| [获取操作](/api-reference/file-search/file-search-stores/get-file-search-store-operation) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/operations/{operation}` 获取长时间运行操作的最新状态。 |
| [获取上传操作](/api-reference/file-search/file-search-stores/get-file-search-store-upload-operation) | `GET``/v1beta/fileSearchStores/{fileSearchStoresId}/upload/operations/{operationsId}` 获取长时间运行操作的最新状态。 |
| [上传到文件搜索存储](/api-reference/file-search/file-search-stores/upload-to-file-search-store) | `POST``/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore` 将数据上传到 FileSearchStore，在存储到 FileSearchStore 的 Document 之前进行预处理和分块。 |


## 文档

有关请求和响应的详细信息，请参阅 [文档参考](/api-reference/file-search/documents)。


| 方法 | HTTP 请求 |
| --- | --- |
| [删除文档](/api-reference/file-search/documents/delete-document) | `DELETE``/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}` 删除 `Document`。 |
| [获取文档](/api-reference/file-search/documents/get-document) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}` 获取特定 `Document` 的信息。 |
| [列出文档](/api-reference/file-search/documents/list-documents) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/documents` 列出 `Corpus` 中的所有 `Document`。 |
