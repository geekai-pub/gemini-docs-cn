---
title: 环境概览
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


Environments provide isolated execution contexts for running agent code, tools, and services securely.

## Methods  


| Method | HTTP request |
| --- | --- |
| [Creating an environment](/api-reference/environments/create-environment) | `POST``/v1beta/environments` Creates an environment. |
| [Listing environments](/api-reference/environments/list-environments) | `GET``/v1beta/environments` Lists environments. |
| [Getting environment files](/api-reference/environments/get-environment-files) | `GET``/v1beta/environments/{environment}/files/{path}` Retrieves file metadata or directory contents from an environment's snapshot. |
| [Getting an environment](/api-reference/environments/get-environment) | `GET``/v1beta/environments/{id}` Gets an environment. |
| [Uploading an environment file](/api-reference/environments/start-environment-file-upload) | `PUT``/upload/v1beta/environments/{environment}/files/{path}` Starts a resumable upload session for a file in an environment workspace. |
| [Deleting an environment](/api-reference/environments/delete-environment) | `DELETE``/v1beta/environments/{id}` Deletes an environment. |


## Resources  

### Environment  

An execution environment for an agent.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | Output only. The ID of the environment. |
| `sources` | `Source array` | 否 | Sources to be mounted into the environment. |
| `sources.type` | `string enum` | 否 | 可选值： `gcs`: A Cloud Storage bucket. `inline`: Inline content. `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://). |
| `sources.source` | `string` | 否 | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `sources.target` | `string` | 否 | Where the source should appear in the environment. |
| `sources.content` | `string` | 否 | The inline content if `type` is `INLINE`. |
| `sources.encoding` | `string` | 否 | Optional encoding for inline content (e.g. `base64`). |
| `created` | `string` | 否 | Output only. The time at which the environment was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `updated` | `string` | 否 | Output only. The time at which the environment was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `last_accessed` | `string` | 否 | Output only. The time at which the environment was last accessed in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `status` | `string enum` | 否 | Output only. The status of the environment container. 可选值： `active`: Output only. The status of the environment container. `expired`: Output only. The status of the environment container. |
| `network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | Network configuration for the environment. **Possible Types:** |
| `network.allowlist` | `EgressRule array` or `string enum` | 否 | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. **Possible Types:** |
| `network.allowlist.domain` | `string` | 是 | Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains. |
| `network.allowlist.transform` | `object` | 否 | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |
| `network.allowlist.credential` | `string` | 否 | Optional. Reference to a server-managed Credential resource by ID. |
| `file_count` | `string` | 否 | Output only. The number of files in the environment, output only. |
| `size_bytes` | `string` | 否 | Output only. The total size of the environment files in bytes, output only. |
| `mode` | `string enum` | 否 | Output only. The compute lifecycle mode for this environment. 可选值： `on_demand`: Output only. The compute lifecycle mode for this environment. `self_hosted`: Output only. The compute lifecycle mode for this environment. |
| `custom_config` | `object` | 否 | Output only. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only populated for `self_hosted` environments when configured. |
| `environment_key` | `string` | 否 | Output only. Secret token generated upon environment creation for self_hosted environments. Used by the self-hosted sandbox daemon to authenticate polling and streaming requests. Only returned when the environment is created; omitted when getting or listing environments later. |
