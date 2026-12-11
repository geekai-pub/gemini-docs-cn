---
title: Gemini 4 Neon 新特性
description: Gemini 4 Neon 在统一的 1M 上下文中提供前沿智能，默认 high 思考并新增 xhigh 等级。
updated: 2026-12-11
---

`gemini-4-neon` 定位在 Hydrogen 与 Carbon 之间：它要达到前沿级别的效果，但更强调「端到端更快完成」，适合复杂软件工程、知识工作与科学计算这类高频高难度任务。输入、思考与输出共享同一个 1,048,576 token 的窗口，单次响应可以通过长解码突破 64K。

## 模型卡片

| 项目 | 值 |
| --- | --- |
| 模型代码 | `gemini-4-neon` |
| 思考等级 | `low`、`medium`、`high`（默认）、`xhigh` |
| 输入价格 | $3.00 / 1M token |
| 输出价格（含思考 token） | $15.00 / 1M token |
| 上下文 | 1,048,576 token（统一） |
| 同步输出上限 | 65,536 token |

Neon 不在免费层提供，需要付费项目。

## 主要提升

- **端到端更快的前沿质量**：在复杂工程、知识工作与科研任务上以更精简的 token 消耗完成，少读冗余文件、少走重复步骤。
- **仓库级调试与重构**：多文件改动更干净，长会话中的上下文压缩更可靠，虚构结论与「抄近路」明显减少。
- **密集文档综合**：将 PDF、表格、图表与多步工具输出整合为结构化交付物，在法务、金融、科研与定量分析上表现稳定。
- **安全方向**：生成的代码漏洞更少，根因修复更准确；防御性攻防能力可通过 Fairwind 计划申请。
- **四种思考等级**：比 Carbon / Argon 多出 `xhigh`，可以按工作负载逐级调整推理深度。
- **托管智能体支持**：Antigravity 智能体可以直接运行在 Neon 上，也可以和 Hydrogen 组成多模型流水线。

## 快速上手

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-neon",
    input="构建一个单文件 HTML 的令牌桶限流模拟器，带突发容量与请求流量的实时滑块。",
)

print(interaction.output_text)
```

:::note
不指定 `thinking_level` 时按 `high` 运行，同步输出上限为 64K。想跑满 1M 输出必须配合后台执行或客户端续写，见[长解码](/docs/long-decode)。
:::

## 思考等级怎么选

| 等级 | Token 消耗 | 适用场景 |
| --- | --- | --- |
| `low` | 最少，延迟最低 | 成本敏感的高吞吐处理、快速问答；智能体任务仍可用 |
| `medium` | 较少，响应更快 | 交互式编码、实时 UI 原型、对话式工具调用 |
| `high`（默认） | 平衡 | 多数任务的推荐值：复杂编码、智能体执行、多模态知识工作 |
| `xhigh` | 最多，推理最深 | `high` 仍不够的多步工程、分析与科学难题 |

```python
interaction = client.interactions.create(
    model="gemini-4-neon",
    input="审计这段支付重试队列的竞态问题，并重写锁获取逻辑。",
    generation_config={
        "thinking_level": "xhigh"
    }
)
```

实践建议：先用 `high` 跑全套评测，再对失败样本试 `xhigh`。评测时把 `max_output_tokens` 设大，避免限制截断答案；最后保留满足质量要求的最低等级。`xhigh` 在简单的 JSON 抽取类提示上可能「想太多」，甚至耗尽输出预算。

## 超过 64K 的输出

Neon 的单跳上限是 65,536 token。要生成更长内容，把 `max_output_tokens` 设到 65,536 以上（上限为 1,048,576 减去输入 token），并打开 `background=true`，由服务端按 64K 一跳续写：

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-neon",
    input="为这个服务生成完整的多模块迁移规范与测试套件。",
    background=True,
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)

while interaction.status in ("in_progress", "queued"):
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)

# 每一跳都会追加一个 model_output 步骤，需要把文本拼接起来
text = "".join(
    content.text
    for step in interaction.steps
    if step.type == "model_output"
    for content in step.content
    if content.type == "text"
)
print(text)
```

:::important
只设置 `background=true` 而不提高 `max_output_tokens`，服务端仍会在 65,536 token 处停下。
:::

## 迁移检查表

**从 Carbon / Argon / Hydrogen 切换：** 请求结构完全不变，改 `model` 为 `gemini-4-neon` 即可。注意 Neon 默认 `high` 且支持 `xhigh`，而 Carbon / Argon 默认 `medium`、最高 `high`。

**从 Gemini 3.8 Flash 及更早版本升级：**

- 上下文从「1M 输入 + 64K 输出」变为统一窗口，去掉代码中写死的低 `max_output_tokens`。
- `thinking_level` 默认 `high`（不再是 `medium`），新增 `xhigh`，不支持 `minimal`。
- 显式缓存（`cachedContents`、`caches.create`）不可用，改为默认开启的隐式缓存（≥4,096 token 的提示，命中后输入按 95% 折扣）。
- 移除 `temperature`、`top_p`、`top_k`；越界值会返回 `400`。工具与 JSON 输出必须原生声明，否则可能得到 `MALFORMED_FUNCTION_CALL`。
- 多轮与工具调用统一用 `previous_interaction_id` 维持状态；在自管历史中必须原样回传思考签名。
- 硬提示可能跑几分钟，把 HTTP 超时调到 15 分钟以上，或使用后台执行。

## 价格要点

| 项目 | 付费层（每 1M token，USD） |
| --- | --- |
| 输入 / 输出（含思考 token） | $3.00 / $15.00 |
| 上下文缓存 | $0.15，仅隐式缓存 |
| Google 搜索接地 | 每月 5,000 次免费（Gemini 3 及以上共享），之后 $14 / 1,000 次 |

所有被模型处理的 token 都会计费，包括思考 token，以及使用接地工具时的系统指令与函数声明。Neon 没有免费层。

## 相关页面

- [最新模型](/docs/latest-model) — 四款主力模型横向对比。
- [思考](/docs/thinking) — 等级、摘要与签名机制。
- [长解码](/docs/long-decode) — 流式、重连与 token 计数。
- [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon) — 需要极限推理深度时。
- [Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen) — 需要成本与速度时。
