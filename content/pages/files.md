---
title: Files API
description: 上传、查询、列出与删除媒体文件，并掌握文件类提示词的设计要点。
updated: 2026-12-11
---

Gemini 可以同时处理文本、图像、音频、视频与文档。当一次请求的总大小（文件 + 提示词 + 系统指令等）超过 **100 MB**，或者你希望同一个文件在多轮请求中复用时，就应改用 Files API 上传，而不是把数据内联进请求。PDF 文件的上传上限为 50 MB。

本页讲文件的基本生命周期操作；如果你想比较「内联数据 / Files API / 外部 URL」各自的取舍，见[文件输入方式](/docs/file-input-methods)。

## 上传文件

```python
from google import genai

client = genai.Client()

myfile = client.files.upload(file="path/to/sample.mp3")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "Describe this audio clip"},
        {"type": "audio", "uri": myfile.uri, "mime_type": myfile.mime_type}
    ]
)

print(interaction.output_text)
```

REST 上传使用可续传协议（resumable）：先向 `https://generativelanguage.googleapis.com/upload/v1beta/files` 发送 `X-Goog-Upload-Protocol: resumable` 与 `X-Goog-Upload-Command: start`，声明 `X-Goog-Upload-Header-Content-Length` 与 `Content-Type: audio/mpeg`；再从响应头取得上传 URL，把二进制发到该 URL 并带上 `X-Goog-Upload-Command: upload, finalize`。

:::note
`files.upload` 与 `files.get` 返回的文件 URI（形如 `/v1/files/<id>` 与 `/v1beta/files/<id>`）在 `v1` 与 `v1beta` 请求之间可以互换使用。
:::

## 查询文件元数据

上传后可以用 `files.get` 确认服务端已保存成功，并读取元数据：

```python
myfile = client.files.get(name=file_name)   # file_name 来自上传结果中的 myfile.name
print(myfile)
```

对应的 REST 调用为 `GET https://generativelanguage.googleapis.com/v1beta/$name`，请求头带 `x-goog-api-key`。

返回对象中的关键字段：

| 字段 | 含义 |
| :--- | :--- |
| `name` | 文件资源名，后续查询与删除都用它 |
| `uri` | 在请求中引用文件时使用的 URI |
| `mimeType` | 文件类型 |
| `sizeBytes` | 文件大小 |
| `state` | 处理状态，`PROCESSING` 表示尚不可用，`ACTIVE` 表示就绪 |
| `expirationTime` | 过期时间（上传后 48 小时） |

:::tip
大文件（尤其是长视频或大 PDF）上传后可能短暂处于 `PROCESSING`。在状态变为 `ACTIVE` 之前就发起生成请求，会得到错误或空结果。生产代码应轮询到 `ACTIVE` 再调用模型。
:::

## 列出已上传文件

```python
print('My files:')
for f in client.files.list():
    print(' ', f.name)
```

列表接口为 `GET /v1beta/files`，支持分页；JavaScript SDK 用 `config: { pageSize: 10 }` 控制每页数量，Java 与 Go 通过迭代器自动翻页。

## 删除文件

文件在 **48 小时**后自动删除。也可以主动清理：

```python
client.files.delete(name=myfile.name)
```

对应 `DELETE /v1beta/files/{name}`。

## 配额与限制

| 项目 | 限制 |
| :--- | :--- |
| 单项目存储总量 | 20 GB |
| 单文件大小 | 2 GB |
| 保留时长 | 48 小时 |
| 内联请求（而非上传）上限 | 总计 100 MB；PDF 50 MB |
| 费用 | 在 Gemini API 覆盖的所有地区免费提供 |

两点容易被忽略：用户上传的文件**无法下载**，Files API 只提供元数据与引用；而模型生成的文件（如视频）可以通过 `files.download` 取回。

## 文件类提示词的设计要点

把媒体交给模型只是第一步，输出质量取决于提示写法：

- **指令要具体**：泛泛的「描述这张图」只会得到泛泛的描述。需要从航班信息板提取时间和城市时，直接写出要求，并说明输出为列表。
- **给几个示例**：先给出两组「图片 → `city: Rome, landmark: the Colosseum.`」的样例，再放目标图片，模型就会沿用同样的键值格式，而不是写成一整段散文。
- **拆成步骤**：同时需要视觉理解与推理时，逐步引导更可靠。与其问「这卷纸能用多久」，不如先让它数出数量，再根据包装信息推算每日消耗。
- **明确输出格式**：提前说明要 JSON、表格还是列表，并给出字段名；需要机器解析时配合[结构化输出](/docs/structured-output)。
- **单图场景把图片放在前面**：Gemini 可以在任意顺序下理解图文，但只放一张图时，把图片放在文本提示之前通常效果更好。

## 输出不理想时怎么排查

| 现象 | 处理方式 |
| :--- | :--- |
| 模型没有从图片的相关区域取信息 | 在提示中明确指出应该看图中的哪一部分，以及推算依据 |
| 输出过于笼统、与图片关联弱 | 先要求模型逐张详细描述图片内容，再提出原本的问题；或要求它引用图片里的具体内容 |
| 输出格式每次都不一样 | 加入 1–2 个示例，或直接给出输出模板 |
| 多图对比时结论模糊 | 让模型先逐图列出关键事实，再做对比 |

:::note
同一提示多次生成的结果可能不同。若某个提示只在偶发情况下表现不佳，先多跑几次确认是稳定性问题还是提示问题。
:::

## 相关页面

- [文件输入方式](/docs/file-input-methods)：内联、Files API 与外部 URL 的对比。
- [图像理解](/docs/image-understanding)
- [音频理解](/docs/audio)
- [文档理解](/docs/document-processing)
- [媒体分辨率](/docs/media-resolution)：控制每个媒体消耗的 token。
