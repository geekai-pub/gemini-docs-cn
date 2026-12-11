---
title: API 参考
description: Gemini API（v1beta）的资源、方法与调用约定速查：鉴权、请求结构、错误码与限流。
updated: 2026-12-11
---

本页是 Gemini API 的中文参考索引：按资源列出常用方法与 REST 端点，并给出鉴权、错误处理与限流约定。字段级细节与最新参数以上游官方 API reference 为准。

## 基础信息

| 项目 | 值 |
| --- | --- |
| REST 基址 | `https://generativelanguage.googleapis.com/v1beta` |
| 鉴权请求头 | `x-goog-api-key: $GEMINI_API_KEY` |
| 请求 / 响应格式 | JSON（文件上传使用 multipart） |
| 当前公开版本 | `v1beta` |
| OpenAI 兼容基址 | `https://generativelanguage.googleapis.com/v1beta/openai/` |

:::note
API 密钥只应保存在服务端环境变量中，不要写入前端代码、日志或公开仓库。
:::

## 资源总览

| 资源 | 用途 | 常用方法 |
| --- | --- | --- |
| `interactions` | 默认生成接口，支持文本、多模态、工具与智能体 | create、get |
| `models` | 查询模型、文本嵌入与 token 计数 | list、get、embedContent、countTokens |
| `files` | 上传并在多个请求中引用大文件 | upload、get、list、delete |
| `caches` | 上下文缓存的创建与生命周期管理 | create、get、delete |
| `batches` | 异步批处理大规模请求 | create、get、download |
| `auth_tokens` | 为 Live 会话签发临时令牌 | create |

## Interactions

Interactions 自 2026 年 6 月起是默认接口，一次调用对应一个 Interaction 资源，会话状态由服务端维护。

| 操作 | REST | Python SDK |
| --- | --- | --- |
| 创建交互 | `POST /interactions` | `client.interactions.create(...)` |
| 获取交互 | `GET /interactions/{id}` | `client.interactions.get(id=...)` |
| 流式输出 | 请求体设置 `stream: true` | `client.interactions.create(..., stream=True)` |

:::tabs
@tab Python
```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="总结这份报告的三个风险点",
)

print(interaction.output_text)
```
@tab JavaScript
```javascript
const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: "总结这份报告的三个风险点",
});

console.log(interaction.output_text);
```
@tab REST
```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "总结这份报告的三个风险点"
  }'
```
:::

常用请求字段：

| 字段 | 说明 |
| --- | --- |
| `model` | 模型代码，例如 `gemini-4-hydrogen` |
| `input` | 文本或多模态内容数组 |
| `system_instruction` | 系统指令 |
| `previous_interaction_id` | 续接上一次交互，延续会话 |
| `tools` / `tool_results` | 工具声明与调用结果回填 |
| `stream` | 是否返回事件流 |

## Models

| 操作 | REST | Python SDK |
| --- | --- | --- |
| 列出模型 | `GET /models` | `client.models.list()` |
| 查询模型 | `GET /models/{model}` | `client.models.get(model=...)` |
| 文本嵌入 | `POST /models/{model}:embedContent` | `client.models.embed_content(...)` |
| Token 计数 | `POST /models/{model}:countTokens` | `client.models.count_tokens(...)` |

旧版文本生成仍可通过 `POST /models/{model}:generateContent` 调用，但新项目应使用 Interactions。

## Files

```python
file = client.files.upload(file="report.pdf")

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input=[
        {"type": "file", "uri": file.uri},
        {"type": "text", "text": "总结这份报告的核心结论。"},
    ],
)
```

上传成功后返回 `name` 与 `uri`；`uri` 可在多个请求中复用，适合大文件与批处理场景。

## Caches

```python
cache = client.caches.create(
    model="gemini-4-carbon",
    config={
        "contents": [{"type": "file", "uri": document_file.uri}],
        "ttl": "3600s",
    },
)

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="这份合同的违约条款有哪些风险？",
    cached_content=cache.name,
)
```

缓存按 TTL 过期并按时长计费，任务结束后建议显式删除。

## Batches

| 操作 | Python SDK |
| --- | --- |
| 提交批处理 | `client.batches.create(...)` |
| 查询状态 | `client.batches.get(name=...)` |
| 下载结果 | `client.batches.download(name=..., dest=...)` |

批处理以 JSONL 描述请求列表，每行包含 `custom_id` 与 `request`；完成后按 `custom_id` 对齐结果，失败条目可修复后重新提交。

## Live 会话

Live 通过 WebSocket 建立双向流式连接。浏览器等不可信环境应使用服务端签发的临时令牌，而不是长期 API 密钥：

```python
token = client.auth_tokens.create(
    config={"expire_time": "2026-12-11T12:00:00Z", "uses": 1},
)
```

## 错误码

| 状态码 | 含义 | 处理建议 |
| --- | --- | --- |
| 400 | 请求无效 | 检查参数、格式与 schema |
| 401 | 未认证 | 检查 `x-goog-api-key` 是否缺失或失效 |
| 403 | 无权限 | 检查项目权限、计费与区域限制 |
| 404 | 资源不存在 | 检查模型代码与端点路径 |
| 429 | 配额或速率超限 | 指数退避加抖动后重试 |
| 5xx | 服务端瞬时错误 | 退避重试，避免放大流量 |

## 分页与重试

- 列表接口使用 `pageSize` 与 `pageToken` 分页，响应返回 `nextPageToken`；为空表示已到末页。
- 429 与 5xx 建议指数退避重试；其余 4xx 通常不应重试，先修正请求。
- 批处理等长任务通过状态轮询或 [Webhooks](/docs/webhooks) 获取完成通知。

## 速率与配额

速率限制通常同时约束 RPM（每分钟请求）与 TPM（每分钟 token）。突发流量需要削峰时可以：

1. 客户端限流并使用请求队列；
2. 大批量离线任务改用 [Batch API](/docs/batch-api) 或 Flex 模式；
3. 对稳定前缀使用[上下文缓存](/docs/caching)降低 token 消耗。

:::tip
本站提供常用调用约定与中文速查；字段级细节、SDK 类型定义与最新端点以上游官方 API reference 为准。
:::

## 相关页面

:::cards
- [Interactions API](/docs/interactions-overview) — 默认接口与会话状态。
- [流式输出](/docs/streaming) — 事件流的处理方式。
- [OpenAI 兼容](/docs/openai) — 用 OpenAI SDK 调用 Gemini。
- [Batch API](/docs/batch-api) — 异步大规模任务。
- [Live API 概览](/docs/live-api) — 实时双向音频。
:::
