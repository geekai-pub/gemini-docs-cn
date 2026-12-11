---
title: Antigravity 智能体
description: 了解 Gemini API 上的通用托管智能体 Antigravity：能力、工具、模型选择、后台执行与计费。
updated: 2026-12-11
---

Antigravity 智能体是 Gemini API 提供的通用托管智能体（managed agent）。给它一条指令，平台会在 Google 托管的 Linux 沙箱中启动一个「规划—执行—观察」循环：写代码、跑命令、读写文件、抓取网页，直到任务完成。底层默认使用 Gemini 4 Hydrogen，与 Antigravity IDE 共用同一套 agent harness，可通过 `agent_config` 切换 Gemini 4 系列中的其他模型。接入方式是 [Interactions API](/docs/interactions-overview)。

## 最小可用示例

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="读取 Hacker News，总结前 10 条新闻，并保存为 PDF 文件。",
    environment="remote",
)

print(interaction.output_text)
```

等价的 REST 调用为 `POST https://generativelanguage.googleapis.com/v1beta/interactions`，请求体与上面的参数一一对应（`agent`、`input`、`environment`），用 `x-goog-api-key` 请求头携带密钥。

:::note
`agent` 固定为 `antigravity-preview-09-2026`。`environment="remote"` 表示新建一个平台托管沙箱；换成已有环境 ID 即可复用文件与已安装依赖。
:::

## 能力范围

- **代码执行**：Bash、Python、Node.js 命令，可安装依赖、跑测试、构建项目。
- **文件操作**：在沙箱内读、写、编辑、检索、列出文件，文件在多次交互之间保留。
- **联网访问**：Google Search 与 URL 抓取。
- **上下文压缩**：接近 ~135k token 时自动压缩，支撑长时间、多轮的任务而不丢上下文。

## 默认工具与白名单

不传 `tools` 时，智能体可使用代码执行、搜索、URL 抓取；一旦设置 `environment`，文件系统工具自动启用。若要缩小权限面，传入非空 `tools` 列表即可只保留列出的工具；`tools: []` 仍视为「全部默认工具」。

| 工具 | `type` 取值 | 说明 |
| --- | --- | --- |
| 代码执行 | `code_execution` | 运行 shell、Python、Node，捕获 stdout/stderr |
| Google 搜索 | `google_search` | 检索公开网页 |
| URL 上下文 | `url_context` | 抓取并阅读指定网页 |
| 文件系统 | 由 `environment` 自动启用 | 读、写、编辑、检索沙箱内文件 |
| 自定义函数 | `function` | 由你的服务端执行的函数 |
| 远程 MCP | `mcp_server` | 注册外部 MCP 服务器 |

`code_execution` 与文件系统工具的执行可以交给 [智能体钩子](/docs/agent-hooks)拦截和校验。

## 多模态输入

目前仅支持 `text` 与 `image` 两种输入，图片需以 inline base64 字符串通过 `data` 传入：

```python
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input=[
        {"type": "text", "text": "分析这张图表的趋势并给出结论。"},
        {"type": "image", "data": base64_image, "mime_type": "image/png"},
    ],
    environment="remote",
)
```

## 自定义函数与 MCP

函数调用采用两轮交互：第一轮智能体返回 `function_call`（状态为 `requires_action`），你的代码执行函数后，以 `function_result` 形式在第二轮回填；续轮必须复用同一个 `previous_interaction_id`，并原样传递第一轮的 `tools` 列表。注意文件系统类调用也会以 function call 形式出现，但它们由环境自动执行，无需你回应。

远程 MCP 服务器需通过 streamable HTTP 注册，字段如下：

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `type` | 是 | 固定为 `mcp_server` |
| `name` | 是 | 服务器标识，仅允许小写字母、数字、`_`、`-`（`^[a-z0-9_-]+$`） |
| `url` | 是 | MCP 端点地址 |
| `headers` | 否 | 附加请求头 |
| `allowed_tools` | 否 | 允许执行的工具名单，省略代表全部 |

:::important
MCP 服务器名若包含大写字母，会得到笼统的 `400 Bad Request`；SSE 传输不受支持，请改用 Streamable HTTP。
:::

## 模型选择与预算

`agent_config` 同时控制底层模型与 token 预算：

```python
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="总结函数式与面向对象编程的核心差异。",
    environment="remote",
    agent_config={
        "type": "antigravity",
        "model": "gemini-4-carbon",
        "max_total_tokens": 50000,
    },
)
```

`max_total_tokens` 限制输入、输出与思考 token 的总和（缓存 token 不计入）。达到上限后交互以 `status: "incomplete"` 结束；由于检查发生在模型步骤之间，实际用量可能超出上限约一个完整步骤。模型取舍可参考[选择模型](/docs/choosing-a-model)。

## 后台执行

复杂任务耗时可达数分钟，用 `background=True` 立即拿到交互 ID，再轮询状态：

```python
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="对仓库做一次完整分析。",
    environment="remote",
    background=True,
)

while interaction.status == "in_progress":
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)
```

后台执行要求 `store=True`。进度也可以改用 [SSE 流式输出](/docs/streaming)实时观察。

## 环境与触发器

`environment` 支持三种写法：`"remote"` 新建沙箱、环境 ID 复用已有沙箱、配置对象自定义来源与网络规则，详见[智能体环境](/docs/agent-environment)。触发器（trigger）可把智能体、环境、提示词与 cron 计划绑定为常驻资源，每次执行复用同一环境；全天候运行的任务应引用[凭证](/docs/agent-credentials)而非内联密钥。

## 计费与成本估算

按 Gemini 模型 token 与工具用量计费，单次交互往往触发多轮推理。预览期内沙箱计算资源不计费。

| 任务类型 | 输入 token | 输出 token | 典型费用 |
| --- | --- | --- | --- |
| 调研与信息综合 | 100k–500k | 10k–40k | $0.30–$1.00 |
| 文档与内容生成 | 100k–500k | 15k–50k | $0.30–$1.30 |
| 流程与系统设计 | 100k–400k | 10k–30k | $0.25–$0.80 |
| 数据处理与分析 | 300k–3M | 30k–150k | $0.70–$3.25 |

大量工具调用的复杂流程，单次交互可累积 300–500 万 token，费用可达约 $5；其中 50%–70% 的输入 token 通常可命中缓存。

## 已知限制

- 预览功能：智能体与 Interactions API 的 schema 仍可能调整。
- 不支持 `temperature`、`top_p`、`top_k`、`stop_sequences`、`max_output_tokens`、`thinking_level`、`thinking_summaries`，传入会返回 400。
- 不支持结构化输出，也不支持 `file_search`、`computer_use`、`google_maps`。
- 函数调用仅在状态化模式下可用，必须用 `previous_interaction_id` 续轮，不能手工重建历史。
- 多模态仅限文本与图片，音频、视频、文档输入尚未开放。

## 相关页面

:::cards
- [智能体环境](/docs/agent-environment) — 沙箱来源、网络与生命周期。
- [智能体凭证](/docs/agent-credentials) — 安全注入第三方密钥。
- [智能体钩子](/docs/agent-hooks) — 在沙箱内做拦截与审计。
- [托管智能体快速开始](/docs/managed-agents-quickstart) — 多轮对话与流式输出。
- [构建托管智能体](/docs/custom-agents) — 用 AGENTS.md 与技能定制。
- [Deep Research 智能体](/docs/deep-research) — 长程研究任务。
:::
