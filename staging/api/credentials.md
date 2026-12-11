---
title: 凭证概览
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


The Credentials API allows you to create, retrieve, update, list, and delete server-managed credentials (such as API keys, OAuth2 tokens, HTTP Bearer tokens, and environment variables) to authenticate tool calls and MCP servers.

## Methods  


| Method | HTTP request |
| --- | --- |
| [Creating a credential](/api-reference/credentials/create-credential) | `POST``/v1beta/credentials` Creates a new credential. |
| [Listing credentials](/api-reference/credentials/list-credentials) | `GET``/v1beta/credentials` Lists credentials. |
| [Getting a credential](/api-reference/credentials/get-credential) | `GET``/v1beta/credentials/{id}` Gets a credential by ID. |
| [Updating a credential](/api-reference/credentials/update-credential) | `PATCH``/v1beta/credentials/{id}` Updates a credential. |
| [Deleting a credential](/api-reference/credentials/delete-credential) | `DELETE``/v1beta/credentials/{id}` Deletes a credential. |


## Resources  

### Credential  

Server-managed credential resource stored in Secret Manager.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Output only. Identifier. Unique identifier for the credential. |
| `type` | `string enum` | 是 | Output only. The type of credential. 可选值： `bearer_token`: Static token injected as header. No refresh logic. `oauth2`: Auto-refresh expired access tokens using stored refresh token. `environment_variable`: Environment variable injected into sandbox container. |
| `status` | `string enum` | 否 | Output only. Current status of the credential. 可选值： `active`: The credential is active and valid for use. `revoked`: The credential has been revoked and is no longer valid. |
| `create_time` | `string` | 否 | Output only. The timestamp when the credential was created. |
| `update_time` | `string` | 否 | Output only. The timestamp when the credential was last updated. |
