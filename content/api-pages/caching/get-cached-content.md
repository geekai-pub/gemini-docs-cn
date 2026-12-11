---
title: 获取缓存内容
description: 读取指定的缓存内容（CachedContent）资源及其配置信息。
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/cachedContents/{id}`

读取 CachedContent 资源。


## 请求参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 缓存内容 ID。构成资源名称 `cachedContents/{id}`。 |


**请求示例**


:::tabs

@tab REST

```sh
curl "https://generativelanguage.googleapis.com/v1beta/$CACHE_NAME?key=$GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
document = client.files.upload(file=media / "a11.txt")
model_name = "gemini-3.8-flash"

cache = client.caches.create(
    model=model_name,
    config={
        "contents": [document],
        "system_instruction": "You are an expert analyzing transcripts.",
    },
)
print(client.caches.get(name=cache.name))
```

@tab JavaScript

```javascript
// Make sure to include the following import:
// import {GoogleGenAI} from '@google/genai';
const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  apiVersion: 'v1beta',
});
const filePath = path.join(media, 'a11.txt');
const document = await ai.files.upload({
  file: filePath,
  config: {mimeType: 'text/plain'},
});
console.log('Uploaded file name:', document.name);
const modelName = 'gemini-3.8-flash';

const contents = [
  createUserContent(createPartFromUri(document.uri, document.mimeType)),
];

const cache = await ai.caches.create({
  model: modelName,
  config: {
    contents: contents,
    systemInstruction: 'You are an expert analyzing transcripts.',
  },
});
const retrievedCache = await ai.caches.get({name: cache.name});
console.log('Retrieved Cache:', retrievedCache);
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:      os.Getenv("GEMINI_API_KEY"),
    Backend:     genai.BackendGeminiAPI,
    HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
})
if err != nil {
    log.Fatal(err)
}

modelName := "gemini-3.8-flash"
document, err := client.Files.UploadFromPath(
    ctx,
    filepath.Join(getMedia(), "a11.txt"),
    &genai.UploadFileConfig{
        MIMEType: "text/plain",
    },
)
if err != nil {
    log.Fatal(err)
}
parts := []*genai.Part{
    genai.NewPartFromURI(document.URI, document.MIMEType),
}
contents := []*genai.Content{
    genai.NewContentFromParts(parts, genai.RoleUser),
}

cache, err := client.Caches.Create(ctx, modelName, &genai.CreateCachedContentConfig{
    Contents: contents,
    SystemInstruction: genai.NewContentFromText(
        "You are an expert analyzing transcripts.", genai.RoleUser,
    ),
})
if err != nil {
    log.Fatal(err)
}

cache, err = client.Caches.Get(ctx, cache.Name, &genai.GetCachedContentConfig{})
if err != nil {
    log.Fatal(err)
}
fmt.Println("Retrieved cache:")
fmt.Println(cache)
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 不可变。用于缓存内容的 `Model` 名称。格式：`models/{model}` |
| `expiration` | `Union type` | 否 | 指定此资源的过期时间。联合字段 `expiration` 只能是以下之一： |
| `expiration.expireTime` | `string` | 否 | 资源被视为过期的时间戳（UTC）。无论输入中发送了什么，输出中*始终*会提供此值。 |
| `name` | `string` | 否 | 仅输出。标识符。引用缓存内容的资源名称。格式：`cachedContents/{id}` |
| `displayName` | `string` | 否 | 可选。不可变。用户为缓存内容生成的有意义的显示名称。最多 128 个 Unicode 字符。 |
| `createTime` | `string` | 否 | 仅输出。缓存条目的创建时间。 |
| `updateTime` | `string` | 否 | 仅输出。缓存条目最近一次更新的时间（UTC）。 |
| `usageMetadata` | `CachedContentUsageMetadata` | 否 | 仅输出。缓存内容使用情况的元数据。 |
| `usageMetadata.totalTokenCount` | `integer` | 否 | 缓存内容消耗的 token 总数。 |
