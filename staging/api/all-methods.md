---
title: 全部方法
description: 
updated: 2026-12-11
---

Every REST method in the Gemini API, grouped by reference page.
All paths below are relative to `https://generativelanguage.googleapis.com`.

## Gemini Interactions API  

See the [Gemini Interactions API reference](/api-reference/interactions-api) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating an interaction](/api-reference/interactions-api/create-interaction) | `POST``/v1beta/interactions` Creates a new interaction. |
| [Canceling an interaction](/api-reference/interactions-api/cancel-interaction-by-id) | `POST``/v1beta/interactions/{id}/cancel` Cancels an interaction by id. |
| [Getting an interaction](/api-reference/interactions-api/get-interaction-by-id) | `GET``/v1beta/interactions/{id}` Retrieves the full details of a single interaction based on its `Interaction.id`. |
| [Deleting an interaction](/api-reference/interactions-api/delete-interaction) | `DELETE``/v1beta/interactions/{id}` Deletes the interaction by id. |


## Gemini Agents API  

See the [Gemini Agents API reference](/api-reference/agents) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating an agent](/api-reference/agents/create-agent) | `POST``/v1beta/agents` Creates a new Agent (Typed version for SDK). |
| [Listing agents](/api-reference/agents/list-agents) | `GET``/v1beta/agents` Lists all Agents. |
| [Getting an agent](/api-reference/agents/get-agent) | `GET``/v1beta/agents/{agentsId}` Gets a specific Agent. |
| [Deleting an agent](/api-reference/agents/delete-agent) | `DELETE``/v1beta/agents/{agentsId}` Deletes an Agent. |


## Gemini Webhooks API  

See the [Gemini Webhooks API reference](/api-reference/webhooks) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating a webhook](/api-reference/webhooks/create-webhook) | `POST``/v1beta/webhooks` Creates a new Webhook. |
| [Pinging a webhook](/api-reference/webhooks/ping-webhook) | `POST``/v1beta/webhooks/{id}:ping` Sends a ping event to a Webhook. |
| [Rotating a webhook signing secret](/api-reference/webhooks/rotate-signing-secret) | `POST``/v1beta/webhooks/{id}:rotateSigningSecret` Generates a new signing secret for a Webhook. |
| [Listing webhooks](/api-reference/webhooks/list-webhooks) | `GET``/v1beta/webhooks` Lists all Webhooks. |
| [Getting a webhook](/api-reference/webhooks/get-webhook) | `GET``/v1beta/webhooks/{id}` Gets a specific Webhook. |
| [Updating a webhook](/api-reference/webhooks/update-webhook) | `PATCH``/v1beta/webhooks/{id}` Updates an existing Webhook. |
| [Deleting a webhook](/api-reference/webhooks/delete-webhook) | `DELETE``/v1beta/webhooks/{id}` Deletes a Webhook. |


## Gemini Triggers API  

See the [Gemini Triggers API reference](/api-reference/triggers) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating a trigger](/api-reference/triggers/create-trigger) | `POST``/v1beta/triggers` Creates a new trigger that will invoke the specified agent on the given cron schedule. |
| [Running a trigger](/api-reference/triggers/run-trigger) | `POST``/v1beta/triggers/{triggerId}/executions` Runs a trigger immediately. |
| [Listing triggers](/api-reference/triggers/list-triggers) | `GET``/v1beta/triggers` Lists triggers for a project. |
| [Getting a trigger](/api-reference/triggers/get-trigger) | `GET``/v1beta/triggers/{id}` Gets details of a single trigger. |
| [Listing trigger executions](/api-reference/triggers/list-trigger-executions) | `GET``/v1beta/triggers/{triggerId}/executions` Lists executions for a trigger. |
| [Updating a trigger](/api-reference/triggers/update-trigger) | `PATCH``/v1beta/triggers/{id}` Updates a trigger. |
| [Deleting a trigger](/api-reference/triggers/delete-trigger) | `DELETE``/v1beta/triggers/{id}` Deletes a trigger. |


## Gemini Environments API  

See the [Gemini Environments API reference](/api-reference/environments) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating an environment](/api-reference/environments/create-environment) | `POST``/v1beta/environments` Creates an environment. |
| [Listing environments](/api-reference/environments/list-environments) | `GET``/v1beta/environments` Lists environments. |
| [Getting environment files](/api-reference/environments/get-environment-files) | `GET``/v1beta/environments/{environment}/files/{path}` Retrieves file metadata or directory contents from an environment's snapshot. |
| [Getting an environment](/api-reference/environments/get-environment) | `GET``/v1beta/environments/{id}` Gets an environment. |
| [Uploading an environment file](/api-reference/environments/start-environment-file-upload) | `PUT``/upload/v1beta/environments/{environment}/files/{path}` Starts a resumable upload session for a file in an environment workspace. |
| [Deleting an environment](/api-reference/environments/delete-environment) | `DELETE``/v1beta/environments/{id}` Deletes an environment. |


## Gemini Voices API  

See the [Gemini Voices API reference](/api-reference/voices) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating a voice](/api-reference/voices/create-voice) | `POST``/v1beta/voices` Creates a custom voice from a natural-language prompt (`VOICE_TYPE_PROMPTED`) or from reference and consent audio recordings (`VOICE_TYPE_REPLICATED`). |
| [Listing voices](/api-reference/voices/list-voices) | `GET``/v1beta/voices` Lists custom stored voices owned by the caller (ordered newest first) followed by prebuilt system voices from Google's voice catalog. |
| [Getting a voice](/api-reference/voices/get-voice) | `GET``/v1beta/voices/{voicesId}` Gets a custom stored voice (`store = true`) by resource name. |
| [Deleting a voice](/api-reference/voices/delete-voice) | `DELETE``/v1beta/voices/{voicesId}` Deletes a custom stored voice (`store = true`) by resource name. |


## Gemini Credentials API  

See the [Gemini Credentials API reference](/api-reference/credentials) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating a credential](/api-reference/credentials/create-credential) | `POST``/v1beta/credentials` Creates a new credential. |
| [Listing credentials](/api-reference/credentials/list-credentials) | `GET``/v1beta/credentials` Lists credentials. |
| [Getting a credential](/api-reference/credentials/get-credential) | `GET``/v1beta/credentials/{id}` Gets a credential by ID. |
| [Updating a credential](/api-reference/credentials/update-credential) | `PATCH``/v1beta/credentials/{id}` Updates a credential. |
| [Deleting a credential](/api-reference/credentials/delete-credential) | `DELETE``/v1beta/credentials/{id}` Deletes a credential. |


## Gemini Decisions API  

See the [Gemini Decisions API reference](/api-reference/decisions) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating a decision](/api-reference/decisions/create-decision) | `POST``/v1beta/decisions` Evaluates a batch of structured decision questions against a shared input. |


## Generating content  

See the [Generating content reference](/api-reference/generate-content) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Generating content](/api-reference/generate-content/generate-content) | `POST``/v1beta/models/{model}:generateContent` Generates a model response given an input `GenerateContentRequest`. |
| [Streaming generated content](/api-reference/generate-content/stream-generate-content) | `POST``/v1beta/models/{model}:streamGenerateContent` Generates a [streamed response](/docs/text-generation#streaming-responses) from the model given an input `GenerateContentRequest`. |
| [Creating an ephemeral auth token](/api-reference/generate-content/create-token) | `POST``/v1beta/auth_tokens` Creates a token that can be used to constrain the behavior of a BidiGenerateContent session. |


## Models  

See the [Models reference](/api-reference/models) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Getting a model](/api-reference/models/get-model) | `GET``/v1beta/models/{model}` Gets information about a specific `Model` such as its version number, token limits, [parameters](/docs/prompting-strategies#model-parameters) and other metadata. |
| [Listing models](/api-reference/models/list-models) | `GET``/v1beta/models` Lists the [`Model`s](/docs/models) available through the Gemini API. |


## Batch API  

See the [Batch API reference](/api-reference/batch-api) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating a content generation batch](/api-reference/batch-api/batch-generate-content) | `POST``/v1beta/models/{model}:batchGenerateContent` Enqueues a batch of `GenerateContent` requests for batch processing. |
| [Creating an embedding batch](/api-reference/batch-api/async-batch-embed-content) | `POST``/v1beta/models/{model}:asyncBatchEmbedContent` Enqueues a batch of `EmbedContent` requests for batch processing. |
| [Getting a batch](/api-reference/batch-api/get-batch) | `GET``/v1beta/batches/{generateContentBatch}` Gets the latest state of a long-running operation. |
| [Listing batches](/api-reference/batch-api/list-batches) | `GET``/v1beta/batches` Lists operations that match the specified filter in the request. |
| [Cancelling a batch](/api-reference/batch-api/cancel-batch) | `POST``/v1beta/batches/{generateContentBatch}:cancel` Starts asynchronous cancellation on a long-running operation. |
| [Deleting a batch](/api-reference/batch-api/delete-batch) | `DELETE``/v1beta/batches/{generateContentBatch}` Deletes a long-running operation. |
| [Updating a content generation batch](/api-reference/batch-api/update-generate-content-batch) | `PATCH``/v1beta/batches/{generateContentBatch}:updateGenerateContentBatch` Updates a batch of GenerateContent requests for batch processing. |
| [Updating an embedding batch](/api-reference/batch-api/update-embed-content-batch) | `PATCH``/v1beta/batches/{generateContentBatch}:updateEmbedContentBatch` Updates a batch of EmbedContent requests for batch processing. |


## Using files  

See the [Using files reference](/api-reference/files) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Getting a file](/api-reference/files/get-file) | `GET``/v1beta/files/{file}` Gets the metadata for the given `File`. |
| [Listing files](/api-reference/files/list-files) | `GET``/v1beta/files` Lists the metadata for `File`s owned by the requesting project. |
| [Deleting a file](/api-reference/files/delete-file) | `DELETE``/v1beta/files/{file}` Deletes the `File`. |
| [Registering files](/api-reference/files/register-files) | `POST``/v1beta/files:register` Registers a Google Cloud Storage files with FileService. |
| [Creating a file](/api-reference/files/create-file) | `POST``/v1beta/files` Creates a `File`. |


## Counting tokens  

See the [Counting tokens reference](/api-reference/tokens) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Counting tokens](/api-reference/tokens/count-tokens) | `POST``/v1beta/models/{model}:countTokens` Runs a model's tokenizer on input `Content` and returns the token count. |


## Caching  

See the [Caching reference](/api-reference/caching) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating cached content](/api-reference/caching/create-cached-content) | `POST``/v1beta/cachedContents` Creates CachedContent resource. |
| [Listing cached content](/api-reference/caching/list-cached-contents) | `GET``/v1beta/cachedContents` Lists CachedContents. |
| [Getting cached content](/api-reference/caching/get-cached-content) | `GET``/v1beta/cachedContents/{id}` Reads CachedContent resource. |
| [Updating cached content](/api-reference/caching/update-cached-content) | `PATCH``/v1beta/cachedContents/{id}` Updates CachedContent resource (only expiration is updatable). |
| [Deleting cached content](/api-reference/caching/delete-cached-content) | `DELETE``/v1beta/cachedContents/{id}` Deletes CachedContent resource. |


## Embeddings  

See the [Embeddings reference](/api-reference/embeddings) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Embedding content](/api-reference/embeddings/embed-content) | `POST``/v1beta/models/{model}:embedContent` Generates a text embedding vector from the input `Content` using the specified [Gemini Embedding model](/docs/models#specialized-task-models). |
| [Embedding a batch of contents](/api-reference/embeddings/batch-embed-contents) | `POST``/v1beta/models/{model}:batchEmbedContents` Generates multiple embedding vectors from the input `Content` which consists of a batch of strings represented as `EmbedContentRequest` objects. |
| [Creating an embedding batch](/api-reference/embeddings/async-batch-embed-content) | `POST``/v1beta/models/{model}:asyncBatchEmbedContent` Enqueues a batch of `EmbedContent` requests for batch processing. |


## File Search Stores  

See the [File Search Stores reference](/api-reference/file-search/file-search-stores) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Creating a file search store](/api-reference/file-search/file-search-stores/create-file-search-store) | `POST``/v1beta/fileSearchStores` Creates an empty `FileSearchStore`. |
| [Deleting a file search store](/api-reference/file-search/file-search-stores/delete-file-search-store) | `DELETE``/v1beta/fileSearchStores/{fileSearchStore}` Deletes a `FileSearchStore`. |
| [Getting a file search store](/api-reference/file-search/file-search-stores/get-file-search-store) | `GET``/v1beta/fileSearchStores/{fileSearchStore}` Gets information about a specific `FileSearchStore`. |
| [Listing file search stores](/api-reference/file-search/file-search-stores/list-file-search-stores) | `GET``/v1beta/fileSearchStores` Lists all `FileSearchStores` owned by the user. |
| [Importing a file](/api-reference/file-search/file-search-stores/import-file) | `POST``/v1beta/fileSearchStores/{fileSearchStore}:importFile` Imports a `File` from File Service to a `FileSearchStore`. |
| [Getting an operation](/api-reference/file-search/file-search-stores/get-file-search-store-operation) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/operations/{operation}` Gets the latest state of a long-running operation. |
| [Getting an upload operation](/api-reference/file-search/file-search-stores/get-file-search-store-upload-operation) | `GET``/v1beta/fileSearchStores/{fileSearchStoresId}/upload/operations/{operationsId}` Gets the latest state of a long-running operation. |
| [Uploading to a file search store](/api-reference/file-search/file-search-stores/upload-to-file-search-store) | `POST``/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore` Uploads data to a FileSearchStore, preprocesses and chunks before storing it in a FileSearchStore Document. |


## Documents  

See the [Documents reference](/api-reference/file-search/documents) for request and response details.


| Method | HTTP request |
| --- | --- |
| [Deleting a document](/api-reference/file-search/documents/delete-document) | `DELETE``/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}` Deletes a `Document`. |
| [Getting a document](/api-reference/file-search/documents/get-document) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}` Gets information about a specific `Document`. |
| [Listing documents](/api-reference/file-search/documents/list-documents) | `GET``/v1beta/fileSearchStores/{fileSearchStore}/documents` Lists all `Document`s in a `Corpus`. |
