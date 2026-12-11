---
title: 凭证概览
description: 凭证（Credentials）API 概览：方法索引与 Credential 资源模型字段说明的中文翻译。
updated: 2026-12-11
---

:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


**凭证（Credentials）API** 让你能够创建、获取、更新、列出和删除由服务端托管的凭证（例如 API key、OAuth2 token、HTTP Bearer token 以及环境变量），用于对工具调用和 MCP server 进行认证。

## 方法


| 方法 | HTTP 请求 |
| --- | --- |
| [创建凭证](/api-reference/credentials/create-credential) | `POST``/v1beta/credentials` 创建一个新凭证。 |
| [列出凭证](/api-reference/credentials/list-credentials) | `GET``/v1beta/credentials` 列出凭证。 |
| [获取凭证](/api-reference/credentials/get-credential) | `GET``/v1beta/credentials/{id}` 按 ID 获取某个凭证。 |
| [更新凭证](/api-reference/credentials/update-credential) | `PATCH``/v1beta/credentials/{id}` 更新某个凭证。 |
| [删除凭证](/api-reference/credentials/delete-credential) | `DELETE``/v1beta/credentials/{id}` 删除某个凭证。 |


## 资源

### Credential

存储在 Secret Manager 中的、由服务端托管的凭证资源。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅输出。标识符。该凭证的唯一标识符。 |
| `type` | `string enum` | 是 | 仅输出。凭证的类型。可选值： `bearer_token`：以请求头形式注入的静态 token，没有刷新逻辑。 `oauth2`：使用存储的 refresh token 自动刷新已过期的 access token。 `environment_variable`：注入到沙箱容器中的环境变量。 |
| `status` | `string enum` | 否 | 仅输出。该凭证的当前状态。可选值： `active`：该凭证处于活跃状态且可用于使用。 `revoked`：该凭证已被撤销，不再有效。 |
| `create_time` | `string` | 否 | 仅输出。该凭证创建时的时间戳。 |
| `update_time` | `string` | 否 | 仅输出。该凭证最后一次更新时的时间戳。 |
