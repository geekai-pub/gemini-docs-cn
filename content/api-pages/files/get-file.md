---
title: 获取文件
description: 获取指定 `File` 资源的元数据，包括 MIME 类型、大小、状态与过期时间。
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/files/{file}`

获取给定 [`File`](/api-reference/files#Resource:File) 的元数据。

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `file` | `string` | 是 | 文件 ID。用于构成资源名 `files/{file}`。 |

**请求示例**

:::tabs

@tab REST

```sh
name=$(jq ".file.name" file_info.json)
# Get the file of interest to check state
curl https://generativelanguage.googleapis.com/v1beta/files/$name > file_info.json
# Print some information about the file you got
name=$(jq ".file.name" file_info.json)
echo name=$name
file_uri=$(jq ".file.uri" file_info.json)
echo file_uri=$file_uri
```

@tab Python

```python
from google import genai

client = genai.Client()
myfile = client.files.upload(file=media / "poem.txt")
file_name = myfile.name
print(file_name)  # "files/*"

myfile = client.files.get(name=file_name)
print(myfile)
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({apiKey: process.env.GEMINI_API_KEY});
const myfile = await ai.files.upload({
  file: path.join(media, 'poem.txt'),
});
const fileName = myfile.name;
console.log(fileName);

const fetchedFile = await ai.files.get({name: fileName});
console.log(fetchedFile);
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
myfile, err := client.Files.UploadFromPath(
    ctx,
    filepath.Join(getMedia(), "poem.txt"),
    &genai.UploadFileConfig{
        MIMEType: "text/plain",
    },
)
if err != nil {
    log.Fatal(err)
}
fileName := myfile.Name
fmt.Println(fileName)
file, err := client.Files.Get(ctx, fileName, nil)
if err != nil {
    log.Fatal(err)
}
fmt.Println(file)
```

:::

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `metadata` | `Union type` | 否 | File 的元数据。联合字段 `metadata` 只能是以下之一： |
| `metadata.videoMetadata` | `VideoFileMetadata` | 否 | 仅输出。视频的元数据。 |
| `metadata.videoMetadata.videoDuration` | `string` | 否 | 视频的时长。 |
| `name` | `string` | 否 | 不可变。标识符。[`File`](/api-reference/files#Resource:File) 的资源名。其中 ID（即名称去掉 "files/" 前缀后的部分）最多可包含 40 个字符，只能是小写字母数字或连字符（-），且不能以连字符开头或结尾。若创建时名称为空，将生成唯一名称。示例：`files/123-456` |
| `displayName` | `string` | 否 | 可选。[`File`](/api-reference/files#Resource:File) 的可读显示名称。显示名称长度不得超过 512 个字符（含空格）。示例："Welcome Image" |
| `mimeType` | `string` | 否 | 仅输出。文件的 MIME 类型。 |
| `sizeBytes` | `string` | 否 | 仅输出。文件大小（字节）。 |
| `createTime` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 创建的时间戳。 |
| `updateTime` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 最后更新的时间戳。 |
| `expirationTime` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 将被删除的时间戳。仅当该 [`File`](/api-reference/files#Resource:File) 已安排过期时才会设置。 |
| `sha256Hash` | `string` | 否 | 仅输出。已上传字节的 SHA-256 哈希值。 |
| `uri` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 的 URI。 |
| `downloadUri` | `string` | 否 | 仅输出。[`File`](/api-reference/files#Resource:File) 的下载 URI。 |
| `state` | `string enum` | 否 | 仅输出。File 的处理状态。可选值：`STATE_UNSPECIFIED`：默认值，省略 state 时使用该值。`PROCESSING`：文件正在处理中，尚不能用于推理。`ACTIVE`：文件已处理完成，可用于推理。`FAILED`：文件处理失败。 |
| `source` | `string enum` | 否 | File 的来源。可选值：`SOURCE_UNSPECIFIED`：未指定 source 时使用。`UPLOADED`：表示该文件由用户上传。`GENERATED`：表示该文件由 Google 生成。`REGISTERED`：表示该文件为已注册文件，即 Google Cloud Storage 文件。 |
| `error` | [`Status`](/api-reference/files/get-file#Resource:Status) | 否 | 仅输出。File 处理失败时的错误状态。 |

## 数据模型

### Status

[`Status`](/api-reference/files/get-file#Resource:Status) 类型定义了一种逻辑错误模型，适用于 REST API 和 RPC API 等不同的编程环境。它被 [gRPC](https://github.com/grpc) 使用。每个 [`Status`](/api-reference/files/get-file#Resource:Status) 消息包含三部分数据：错误码、错误消息和错误详情。

你可以在 [API 设计指南](https://cloud.google.com/apis/design/errors)中进一步了解这种错误模型以及如何使用它。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `code` | `integer` | 否 | 状态码，应为 google.rpc.Code 的枚举值。 |
| `message` | `string` | 否 | 面向开发者的错误消息，应使用英文。任何面向用户的错误消息都应本地化，通过 google.rpc.Status.details 字段发送，或由客户端本地化。 |
| `details` | `object array` | 否 | 携带错误详情的消息列表。API 可使用一组通用的消息类型。 |
