---
title: Webhooks
description: 用事件回调替代轮询，及时接收长任务与批处理的完成通知。
updated: 2026-12-11
---

批处理、长视频生成、智能体任务都可能运行数分钟到数小时。轮询状态既浪费请求也增加延迟；Webhooks 让平台在任务状态变化时主动回调你的服务。

## 工作方式

```text
你的服务注册 Webhook 端点
        │
任务状态变化（完成 / 失败）
        │
平台 POST 事件到你的端点
        │
你的服务校验签名 → 处理事件 → 返回 2xx
```

## 注册端点

1. 准备一个公网可访问的 HTTPS 端点。
2. 在控制台或通过 API 注册回调地址与订阅的事件类型。
3. 保存平台返回的签名密钥，用于验签。

事件通常包含：事件类型、任务 ID、状态与错误信息（如有）。

## 处理事件

```python
from flask import Flask, request, abort
import hmac, hashlib

app = Flask(__name__)
SECRET = b"<从平台获取的签名密钥>"

@app.post("/webhooks/gemini")
def handle():
    signature = request.headers.get("X-Signature", "")
    expected = hmac.new(SECRET, request.data, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, expected):
        abort(401)

    event = request.get_json()
    if event["type"] == "batch.succeeded":
        enqueue_download(event["task_id"])
    return "", 204
```

## 可靠性设计

- **幂等处理**：同一事件可能重复投递，按事件 ID 去重。
- **快速应答**：先返回 2xx，再把耗时处理放进队列；超时会被判定为失败。
- **失败重试**：为非 2xx 响应实现重试与告警；多次失败后检查端点可用性。
- **补偿对账**：每天定时拉取任务列表，与收到的事件对账，避免漏事件。

## 安全要点

:::important
- 必须验签，拒绝来源不明的回调。
- 端点只暴露必要逻辑，不在回调中执行高权限操作。
- 记录原始事件与处理结果，保留审计日志。
:::

## 何时不用 Webhooks

本地开发或无公网入口的环境，可以继续使用轮询；也可以把轮询作为 Webhook 的兜底。具体支持的事件类型以官方 API 参考为准。

## 相关页面

:::cards
- [Batch API](/docs/batch-api) — 最典型的异步任务。
- [优化概览](/docs/optimization) — 用事件替代轮询。
- [故障排查](/docs/troubleshoot-ai-studio) — 任务失败时的排查路径。
:::
