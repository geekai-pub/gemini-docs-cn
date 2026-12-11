---
title: Files API 概览
description: Files API 概览：文件上传与复用说明，以及全部方法索引与 File、Status 资源模型字段。
updated: 2026-12-11
---

Gemini API 支持独立于提示输入上传媒体文件，使你的媒体可在多个请求和多个提示中重复使用。更多细节请参阅[使用媒体进行提示](/docs/file-input-methods)指南。

## 方法


| 方法 | HTTP 请求 |
| --- | --- |
| [Getting a file](/api-reference/files/get-file) | `GET``/v1beta/files/{file}` 获取指定 [`File`](/api-reference/files#Resource:File) 的元数据。 |
| [Listing files](/api-reference/files/list-files) | `GET``/v1beta/files` 列出发起请求的项目所拥有的 [`File`](/api-reference/files#Resource:File) 元数据。 |
| [Deleting a file](/api-reference/files/delete-file) | `DELETE``/v1beta/files/{file}` 删除该 [`File`](/api-reference/files#Resource:File)。 |
| [Registering files](/api-reference/files/register-files) | `POST``/v1beta/files:register` 向 FileService 注册 Google Cloud Storage 文件。 |
| [Creating a file](/api-reference/files/create-file) | `POST``/v1beta/files` 创建一个 [`File`](/api-reference/files#Resource:File)。 |


## 资源

### File

上传到 API 的文件。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `metadata` | `Union type` | 否 | File 的元数据。联合字段 `metadata` 只能是以下之一： |
| `metadata.videoMetadata` | `VideoFileMetadata` | 否 | 仅输出。视频的元数据。 |
| `metadata.videoMetadata.videoDuration` | `string` | 否 | 视频的时长。 |
| `name` | `string` | 否 | 不可变。标识符。[`File`](/api-reference/files#Resource:File) 资源名。ID（即去掉 "files/" 前缀后的名称）最多可包含 40 个字符，且只能是小写字母、数字或连字符（-）。ID 不能以连字符开头或结尾。如果创建时名称为空，将生成一个唯一名称。示例：`files/123-456` |
| `displayName` | `string` | 否 | 可选。[`File`](/api-reference/files#Resource:File) 的人类可读显示名称。显示名称长度不得超过 512 个字符（含空格）。示例："Welcome Image" |
| `mimeType` | `string` | 否 | 仅输出。文件的 MIME 类型。 |
| `sizeBytes` | `string` | 否 | 仅输出。文件大小（字节）。 |
| `createTime` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 创建时的时间戳。 |
| `updateTime` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 最后更新时的时间戳。 |
| `expirationTime` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 将被删除时的时间戳。仅当该 [`File`](/api-reference/files#Resource:File) 计划过期时设置。 |
| `sha256Hash` | `string` | 否 | 仅输出。已上传字节的 SHA-256 哈希值。 |
| `uri` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 的 uri。 |
| `downloadUri` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 的下载 uri。 |
| `state` | `string enum` | 否 | 仅输出。File 的处理状态。可选值： `STATE_UNSPECIFIED`：默认值。省略状态时使用该值。 `PROCESSING`：文件正在处理中，尚不能用于推理。 `ACTIVE`：文件已处理完成，可用于推理。 `FAILED`：文件处理失败。 |
| `source` | `string enum` | 否 | File 的来源。可选值： `SOURCE_UNSPECIFIED`：未指定来源时使用。 `UPLOADED`：表示文件由用户上传。 `GENERATED`：表示文件由 Google 生成。 `REGISTERED`：表示文件是注册的文件，即 Google Cloud Storage 文件。 |
| `error` | [`Status`](/api-reference/files#Resource:Status) | 否 | 仅输出。File 处理失败时的错误状态。 |


## 数据模型

### Status

[`Status`](/api-reference/files#Resource:Status) 类型定义了一种逻辑错误模型，适用于不同的编程环境，包括 REST API 和 RPC API。它由 [gRPC](https://github.com/grpc) 使用。每个 [`Status`](/api-reference/files#Resource:Status) 消息包含三部分数据：错误码、错误消息和错误详情。

你可以查阅 [API 设计指南](https://cloud.google.com/apis/design/errors)，进一步了解这种错误模型以及如何使用它。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化后通过 google.rpc.Status.details 字段发送，或由客户端进行本地化。 |
| `details` | `object array` | 否 | 携带错误详情的消息列表。API 有一组通用的消息类型可供使用。 |
