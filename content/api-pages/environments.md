---
title: 环境概览
description: 环境为智能体提供隔离的执行上下文，本页汇总环境相关方法与 Environment 资源字段说明。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段，端点位于 `/v1beta/` 下。
:::


**环境**提供隔离的执行上下文，用于安全地运行智能体代码、工具和服务。

## 方法  


| 方法 | HTTP 请求 |
| --- | --- |
| [创建环境](/api-reference/environments/create-environment) | `POST``/v1beta/environments` 创建一个环境。 |
| [列出环境](/api-reference/environments/list-environments) | `GET``/v1beta/environments` 列出环境。 |
| [获取环境文件](/api-reference/environments/get-environment-files) | `GET``/v1beta/environments/{environment}/files/{path}` 从环境的快照中检索文件元数据或目录内容。 |
| [获取环境](/api-reference/environments/get-environment) | `GET``/v1beta/environments/{id}` 获取一个环境。 |
| [上传环境文件](/api-reference/environments/start-environment-file-upload) | `PUT``/upload/v1beta/environments/{environment}/files/{path}` 为环境工作区中的文件启动可续传的上传会话。 |
| [删除环境](/api-reference/environments/delete-environment) | `DELETE``/v1beta/environments/{id}` 删除一个环境。 |


## 资源  


### Environment  

智能体的执行环境。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅输出。环境的 ID。 |
| `sources` | `Source array` | 否 | 要挂载到环境中的来源。 |
| `sources.type` | `string enum` | 否 | 可选值： `gcs`：Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，此处为 Cloud Storage 路径；对于 GitHub，此处为 GitHub 路径。 |
| `sources.target` | `string` | 否 | 来源应出现在环境中的位置。 |
| `sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `sources.encoding` | `string` | 否 | 内联内容的可选编码（例如 `base64`）。 |
| `created` | `string` | 否 | 仅输出。环境的创建时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `updated` | `string` | 否 | 仅输出。环境的最后更新时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `last_accessed` | `string` | 否 | 仅输出。环境的最后访问时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `status` | `string enum` | 否 | 仅输出。环境容器的状态。 可选值： `active`：仅输出。环境容器的状态。 `expired`：仅输出。环境容器的状态。 |
| `network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | 环境的网络配置。 **可能的类型：** |
| `network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设为 `"disabled"` 可阻止所有网络出站流量。 **可能的类型：** |
| `network.allowlist.domain` | `string` | 是 | 允许接收出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 表示允许所有域名。 |
| `network.allowlist.transform` | `object` | 否 | 注入到与该规则匹配的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头值（例如 "Bearer your-token"）。 |
| `network.allowlist.credential` | `string` | 否 | 可选。按 ID 引用由服务端管理的 Credential 资源。 |
| `file_count` | `string` | 否 | 仅输出。环境中的文件数量，仅输出。 |
| `size_bytes` | `string` | 否 | 仅输出。环境文件的总大小（字节），仅输出。 |
| `mode` | `string enum` | 否 | 仅输出。此环境的计算生命周期模式。 可选值： `on_demand`：仅输出。此环境的计算生命周期模式。 `self_hosted`：仅输出。此环境的计算生命周期模式。 |
| `custom_config` | `object` | 否 | 仅输出。透传给自托管环境轮询器的、由客户定义的任意 JSON 配置。仅在已配置的 `self_hosted` 环境中填充。 |
| `environment_key` | `string` | 否 | 仅输出。创建自托管环境时生成的密钥令牌，供自托管沙箱守护进程对轮询和流式请求进行身份验证。仅在创建环境时返回；之后获取或列出环境时会省略。 |
