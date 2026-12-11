---
title: 文件输入方式
description: 对比内联数据、Files API、Cloud Storage 注册与外部 URL 四种媒体输入路径的适用场景与限制。
updated: 2026-12-11
---

向 Gemini API 传入图像、音频、视频或文档，一共有四条路径。它们不只影响请求写法，还决定了文件能有多大、能复用多久、是否需要额外的权限配置。四种方式在 Batch、Interactions 与 Live API 中均可使用。

## 四种方式对比

| 方式 | 适用场景 | 单文件上限 | 持久性 |
| :--- | :--- | :--- | :--- |
| **内联数据** | 快速验证、小文件、实时场景 | 每次请求 100 MB（PDF 为 50 MB） | 无，每次请求都要带上 |
| **Files API 上传** | 大文件、需要多次引用 | 单文件 2 GB，单项目累计 20 GB | 48 小时 |
| **Files API 注册 GCS URI** | 数据已在 Google Cloud Storage，且需反复使用 | 单文件 2 GB，无总量限制 | 无（每次请求拉取）；一次注册最长可授权 30 天 |
| **外部 URL** | 公网可访问的数据，或云存储签名链接，免去重新上传 | 单文件 15 MB | 无（每次请求拉取） |

:::note
上表的上限是参考值。实际上限会随文件类型、所用模型与分词器版本变化，未支持的类型会直接报错。
:::

## 内联数据

小于 100 MB（PDF 为 50 MB）的文件可以直接塞进请求体，以 base64 字符串形式传递。这也是最简单的做法：读取本地文件 → 编码 → 作为内容项放入 `input`。

```python
from google import genai
import pathlib
import base64

client = genai.Client()

filepath = pathlib.Path('my_local_file.pdf')

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "Summarize this document"},
        {
            "type": "document",
            "data": base64.b64encode(filepath.read_bytes()).decode('utf-8'),
            "mime_type": "application/pdf"
        }
    ]
)
print(interaction.output_text)
```

如果文件在公网可访问，也可以先用 `httpx.get(doc_url).content` 下载为字节，再按同样方式编码传入。需要注意，内联会显著放大请求体（base64 约膨胀 33%），同一个文件在多轮请求中反复使用时，改用 Files API 更划算。

## Files API 上传

适合 2 GB 以内、需要在多个请求中复用的文件。调用 `client.files.upload(file=...)` 上传后得到 `uri`，后续请求以 `{"type": "document", "uri": doc_file.uri, "mime_type": doc_file.mime_type}` 引用即可，无需重新传输字节。文件在 48 小时后自动过期，完整的上传、查询、列出与删除操作见 [Files API](/docs/files)。

## 注册 Cloud Storage 文件

如果数据已经在 Google Cloud Storage 中，可以跳过下载再上传的步骤，直接注册桶内对象。配置分三步：

1. **启用 Gemini API**（在目标 Google Cloud 项目中）。
2. **创建服务代理**：

   ```bash
   gcloud beta services identity create --service=generativelanguage.googleapis.com --project=<your_project>
   ```

3. **授予读取权限**：把 `Storage Object Viewer` IAM 角色授予该服务代理，作用范围限定在需要使用的桶上。

这项授权默认不会过期，但可以随时调整。之后用具备该权限的服务账号完成认证，即可调用注册接口（Go SDK 为 `client.Files.RegisterFiles`，传入 `gs://` 列表与凭证），注册结果可直接作为内容项的 `uri` 使用。

若代码运行在 Google Cloud 之外（例如本地桌面），需要先下载服务账号的 JSON 密钥文件：

1. 打开 [Service Account 控制台](https://console.cloud.google.com/iam-admin/serviceaccounts)。
2. 选择目标服务账号，进入 **Keys** 标签页，选择 **Add key → Create new key**。
3. 密钥类型选 **JSON**，记下下载路径。

:::important
服务账号密钥是长期凭证。优先在 Google Cloud 内部使用默认凭证（如 Workload Identity），把密钥文件的使用限定在必要场景，并定期轮换。
:::

## 外部 HTTP 与签名 URL

对不想重新上传的文件，可以直接在请求里传公网 HTTPS 地址或预签名 URL。Gemini API 会在处理过程中安全地拉取内容。

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "document", "uri": "https://example.com/sample.pdf", "mime_type": "application/pdf"},
        {"type": "text", "text": "Summarize this file"},
    ],
)
```

限制与注意点：

- 单文件最大 **15 MB**，更大的文件请改用 Files API。
- Gemini 2.0 系列模型不支持该方式。
- URL 必须可匿名访问，不能落在登录墙或付费墙之后；私有资源请生成带正确权限与有效期的签名 URL。
- 系统会对目标 URL 做内容审核。若未通过，返回的 `url_retrieval_status` 为 `URL_RETRIEVAL_STATUS_UNSAFE`。

## 支持的内容类型

以下清单是初始参考，实际支持范围会随模型变化，未列入的类型可能报错。通过 URL 拉取时，仅支持公网可访问的资源。

| 类别 | MIME 类型 |
| :--- | :--- |
| 文本 | `text/html`、`text/css`、`text/plain`、`text/xml`、`text/csv`、`text/rtf`、`text/javascript` |
| 应用 | `application/json`、`application/pdf` |
| 图像 | `image/bmp`、`image/jpeg`、`image/png`、`image/webp` |
| 音频 | `audio/wav`、`audio/mp3`、`audio/aiff`、`audio/aac`、`audio/ogg`、`audio/flac`、`audio/mpeg`、`audio/m4a`、`audio/l16`、`audio/opus`、`audio/alaw`、`audio/mulaw`、`audio/webm` |
| 视频 | `video/mp4`、`video/mpeg`、`video/quicktime`、`video/avi`、`video/x-flv`、`video/mpg`、`video/webm`、`video/wmv`、`video/3gpp` |

## 最佳实践

- **按需求选路径**：小且一次性的文件用内联；大或需复用的用 Files API；已在云上托管的用注册或外部 URL。
- **始终正确标注 MIME 类型**：类型缺失或错误会导致解析失败或内容被忽略。
- **做好错误处理**：覆盖网络失败、文件不可读、URL 不可达、内容审核未通过等情况，并区分「可重试」与「不可重试」。
- **大文件先确认就绪**：Files API 上传完成后状态可能仍为 `PROCESSING`，需要等 `ACTIVE` 再调用模型；外部 URL 则限 15 MB 且仅支持特定内容类型。

## 相关页面

- [Files API](/docs/files)：上传与文件生命周期管理。
- [媒体分辨率](/docs/media-resolution)：控制每个媒体的 token 开销。
- [图像理解](/docs/image-understanding)
- [音频理解](/docs/audio)
- [文档理解](/docs/document-processing)
