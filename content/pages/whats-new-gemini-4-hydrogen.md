---
title: Gemini 4 Hydrogen 新特性
description: Gemini 4 Hydrogen 是默认主力模型，在免费层与付费层提供快速的编码与智能体能力。
updated: 2026-12-11
---

`gemini-4-hydrogen` 是 Gemini 4 家族里的默认选择：速度与成本友好，同时具备接近前沿的编码和智能体执行能力。它在免费层和付费层都可用，也是托管智能体（Antigravity）当前默认使用的模型。

## 模型卡片

| 项目 | 值 |
| --- | --- |
| 模型代码 | `gemini-4-hydrogen` |
| 思考等级 | `low`、`medium`、`high`（默认）、`xhigh` |
| 输入价格 | $1.50 / 1M token（免费层 $0） |
| 输出价格（含思考 token） | $7.50 / 1M token（免费层 $0） |
| 上下文 | 1,048,576 token（统一） |
| 同步输出上限 | 65,536 token |

## 关键改进

- **更少的虚构结论**：相比 Gemini 3.8 Flash，虚构断言减少 5 倍以上——缺少上下文时它会明说而不是猜；读写类工具调用会并行批量发起，工具失败后的恢复也更好。
- **四级思考**：新增 `xhigh`，配合默认的 `high` 形成「延迟—成本—深度」的连续调节。
- **为多模型编排而生**：可单独使用，也可与 Carbon / Neon 组成「执行 + 验证」的并行智能体，用更低延迟完成子任务而不推高 token 成本。
- **更强的多模态推理**：表格、图表、密集 PDF、图像、音频与视频的读取更准确，并能通过[智能体式视频理解](/docs/video-understanding)按需查看具体帧。
- **统一 1M 窗口与长解码**：单次响应可突破 64K，直到 1M 减去输入。
- **托管智能体默认模型**：Antigravity 智能体现在默认由 Hydrogen 驱动。

## 快速上手

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="构建一个单文件 HTML 的令牌桶限流模拟器，带突发容量与请求流量的实时滑块。",
)

print(interaction.output_text)
```

不指定思考等级时按 `high` 运行，同步输出上限 64K。

## 思考等级

| 等级 | 特点 | 适用 |
| --- | --- | --- |
| `low` | token 最少、延迟最低 | 快速对话、高吞吐处理；智能体任务仍可用 |
| `medium` | 更省 token、响应更快 | 交互式编码、实时原型、对话式工具调用 |
| `high`（默认） | 智能与速度平衡 | 大多数复杂编码、智能体执行与多模态知识工作 |
| `xhigh` | token 最多、推理最深 | `high` 不够的硬核多步问题 |

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="审计这段支付重试队列的竞态问题，并重写锁获取逻辑。",
    generation_config={"thinking_level": "xhigh"}
)
```

:::note
`xhigh` 会显著增加延迟和 token。在简单的文本或 JSON 抽取任务上，它可能「想太多」甚至用尽 `max_output_tokens`。评测时请把输出上限调高，避免答案被截断。
:::

## 长输出与单跳差异

Hydrogen 的流式与非流式单跳都是 65,536 token，比 Carbon / Argon 的 32,768 非流式单跳更宽松。要生成更长内容：

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="为这个服务生成完整的多模块迁移规范与测试套件。",
    background=True,
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)
```

每一跳都会产生一个 `model_output` 步骤，最终需要把各步骤的文本拼接。完整做法见[长解码](/docs/long-decode)。

## 在托管智能体中使用

Antigravity 默认就是 Hydrogen，无需配置 `agent_config`：

```python
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="审计 https://web.dev 的性能、Core Web Vitals 与 SEO，输出带优先级的评分表。",
    environment="remote",
)
```

需要换模型时，在 `agent_config` 里指定即可。

## 迁移检查表

**从 Gemini 3.8 Flash 及更早版本升级：**

- 模型代码改为 `gemini-4-hydrogen`。
- 上下文改为统一窗口：移除写死的低 `max_output_tokens`，或至少提到 65,536。
- `thinking_level` 默认从 `medium` 变为 `high`，新增 `xhigh`，传 `minimal` 会报错。
- 显式缓存不可用，改用默认开启的隐式缓存（输入命中按 95% 折扣）。
- 移除 `temperature`、`top_p`、`top_k`；范围内取值会被忽略，越界返回 `400`。
- 工具与结构化输出必须原生声明；不要让系统指令「口头约定」JSON 工具格式，否则可能返回 `MALFORMED_FUNCTION_CALL`。
- 多轮与工具调用用 `previous_interaction_id`；自管历史时原样回传思考签名，不要把同一个签名复制到多个并行 `functionCall` 上。
- 超过 64K 的输出使用后台执行或客户端续写。

**从其他 Gemini 4 模型切换：** 请求结构不变，只需改 `model`。注意 Carbon / Argon 默认 `medium` 且最高 `high`，Hydrogen / Neon 默认 `high` 且支持 `xhigh`。

## 价格

| 项目 | 免费层 | 付费层（每 1M token，USD） |
| --- | --- | --- |
| 输入 | 免费 | $1.50 |
| 输出（含思考 token） | 免费 | $7.50 |
| 上下文缓存 | 免费 | $0.075，仅隐式缓存 |

:::important
免费层的数据可能被用于改进产品，付费层不会。上线前请确认所用层级符合你的数据合规要求。
:::

## 相关页面

- [最新模型](/docs/latest-model) — 横向对比。
- [Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon) — 需要更深推理时。
- [Gemini 4 Neon](/docs/whats-new-gemini-4-neon) — 需要前沿质量与更快完成时。
- [思考](/docs/thinking) 与 [长解码](/docs/long-decode)。
- [智能体](/docs/agents) 与 [Antigravity 智能体](/docs/antigravity-agent)。
