---
title: 列出文件
description: 列出请求方项目所拥有的文件的元数据，支持分页。
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/files`

列出请求方项目所拥有的 [`File`](/api-reference/files/list-files#Resource:File) 的元数据。


## 请求参数  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `pageSize` | `integer` | 否 | 可选。每页返回的 [`File`](/api-reference/files/list-files#Resource:File) 数量上限。若未指定，默认为 10。`page_size` 的最大值为 100。 |
| `pageToken` | `string` | 否 | 可选。来自先前一次 `ListFiles` 调用的分页令牌。 |


**请求示例** 


:::tabs

@tab REST

```sh
echo "My files: "

curl "https://generativelanguage.googleapis.com/v1beta/files?key=$GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client()
print("My files:")
for f in client.files.list():
  print("  ", f.name)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
console.log('My files:');
// Using the pager style to list files
const pager = await ai.files.list({config: {pageSize: 10}});
let page = pager.page;
const names = [];
while (true) {
  for (const f of page) {
    console.log('  ', f.name);
    names.push(f.name);
  }
  if (!pager.hasNextPage()) break;
  page = await pager.nextPage();
}
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:  os.Getenv("GEMINI_API_KEY"),
    Backend: genai.BackendGeminiAPI,
})
if err != nil {
    log.Fatal(err)
}
fmt.Println("My files:")
page, err := client.Files.List(ctx, nil)
if err != nil {
    log.Fatal(err)
}
for _, f := range page.Items {
    fmt.Println("  ", f.Name)
}
```

:::


## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `files` | [`File`](/api-reference/files/list-files#Resource:File) `array` | 否 | [`File`](/api-reference/files/list-files#Resource:File) 的列表。 |
| `nextPageToken` | `string` | 否 | 可作为 `page_token` 传入后续 `ListFiles` 调用的令牌。 |


## 资源  


### File  

上传到 API 的文件。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `metadata` | `Union type` | 否 | 文件的元数据。联合字段 `metadata` 只能是以下之一： |
| `metadata.videoMetadata` | `VideoFileMetadata` | 否 | 仅输出。视频的元数据。 |
| `metadata.videoMetadata.videoDuration` | `string` | 否 | 视频的时长。 |
| `name` | `string` | 否 | 不可变。标识符。[`File`](/api-reference/files/list-files#Resource:File) 资源名称。ID（不含 "files/" 前缀的名称）最多可包含 40 个字符，字符为小写字母数字或短划线（-）。ID 不能以短划线开头或结尾。若创建时名称为空，将生成唯一名称。示例：`files/123-456` |
| `displayName` | `string` | 否 | 可选。[`File`](/api-reference/files/list-files#Resource:File) 的人类可读显示名称。显示名称长度不得超过 512 个字符（含空格）。示例："Welcome Image" |
| `mimeType` | `string` | 否 | 仅输出。文件的 MIME 类型。 |
| `sizeBytes` | `string` | 否 | 仅输出。文件大小（字节）。 |
| `createTime` | `string` | 否 | 仅输出。创建 [`File`](/api-reference/files/list-files#Resource:File) 的时间戳。 |
| `updateTime` | `string` | 否 | 仅输出。最后一次更新 [`File`](/api-reference/files/list-files#Resource:File) 的时间戳。 |
| `expirationTime` | `string` | 否 | 仅输出。将删除 [`File`](/api-reference/files/list-files#Resource:File) 的时间戳。仅当 [`File`](/api-reference/files/list-files#Resource:File) 计划过期时才设置。 |
| `sha256Hash` | `string` | 否 | 仅输出。所上传字节的 SHA-256 哈希值。 |
| `uri` | `string` | 否 | 仅输出。[`File`](/api-reference/files/list-files#Resource:File) 的 URI。 |
| `downloadUri` | `string` | 否 | 仅输出。[`File`](/api-reference/files/list-files#Resource:File) 的下载 URI。 |
| `state` | `string enum` | 否 | 仅输出。文件的处理状态。 可选值： `STATE_UNSPECIFIED`：默认值。省略状态时使用该值。 `PROCESSING`：文件正在处理中，尚不能用于推理。 `ACTIVE`：文件已处理完成，可用于推理。 `FAILED`：文件处理失败。 |
| `source` | `string enum` | 否 | 文件的来源。 可选值： `SOURCE_UNSPECIFIED`：未指定来源时使用。 `UPLOADED`：表示文件由用户上传。 `GENERATED`：表示文件由 Google 生成。 `REGISTERED`：表示文件是已注册文件，即 Google Cloud Storage 文件。 |
| `error` | [`Status`](/api-reference/files/list-files#Resource:Status) | 否 | 仅输出。文件处理失败时的错误状态。 |


## 数据模型  


### Status  

[`Status`](/api-reference/files/list-files#Resource:Status) 类型定义了一个逻辑错误模型，适用于包括 REST API 和 RPC API 在内的不同编程环境。它被 [gRPC](https://github.com/grpc) 使用。每个 [`Status`](/api-reference/files/list-files#Resource:Status) 消息包含三部分数据：错误代码、错误消息和错误详情。

你可以通过 [API Design Guide](https://cloud.google.com/apis/design/errors) 进一步了解此错误模型以及如何使用它。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `code` | `integer` | 否 | 状态代码，应为 google.rpc.Code 的枚举值。 |
| `message` | `string` | 否 | 面向开发者的错误消息，应为英文。任何面向用户的错误消息都应本地化，并通过 google.rpc.Status.details 字段发送，或由客户端本地化。 |
| `details` | `object array` | 否 | 携带错误详情的消息列表。API 可使用一套通用的消息类型。 |
