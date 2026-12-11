---
title: 对话中系统指令
description: 在长会话中途通过 system_input 追加规则或增删工具，避免重写系统提示导致缓存失效。
updated: 2026-12-11
---

长会话里，规则与可用工具往往在首轮之后才发生变化——用户完成了 OAuth，某个功能被临时下架，或者业务侧新增了一条预算限制。传统做法是修改顶层系统提示再重放整段历史，这会让提示缓存全部失效，成本与延迟随之上升。

Interactions API 提供了另一种方式：发送一个 `system_input` 步骤，把新规则或工具变更**追加**到会话中，此前轮次仍可复用缓存。典型用途包括：在长会话后段重申被模型淡忘的规则、追加会话中途才获知的约束（如预算上限或适用辖区），以及用 `added_tools` / `removed_tools` 启用或停用函数工具。

:::note
该能力处于预览阶段，需要 `v1beta` API 版本，正式发布前接口可能调整。
:::

## 发送一条中途指令

把上一轮的 ID 放进 `previous_interaction_id`，并在 `input` 数组中把 `system_input` 紧挨着放在 `user_input` 之前：

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# 上一轮：first = client.interactions.create(model="gemini-4-hydrogen", input="...")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=first.id,
    input=[
        {
            "type": "system_input",
            "content": [
                {"type": "text", "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice."}
            ],
        },
        {
            "type": "user_input",
            "content": [{"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}],
        },
    ],
)
```

## 多条指令如何叠加

服务端把每个 `system_input` 作为独立步骤写入历史，**不会**替换或删除之前的指令：

- 顶层 `system_instruction` 与所有更早的 `system_input` 会一直留在上下文中。
- 新指令是「追加」，不冲突的规则全部继续生效。
- 出现冲突时，模型倾向于**最新**的指令。但旧指令仍在上下文里，最好显式说明变化，例如「退款功能已恢复，请忽略此前暂停退款的指令」。
- 用 `GET /v1beta/interactions/{id}` 查看返回的 `steps`，可以按顺序核对每轮实际的 `system_input`（含 `added_tools` / `removed_tools`）、`thought` 签名与 `model_output`。

## 发送规则

违反以下任一条都会返回 HTTP 400：`system_input` 必须紧邻 `user_input` 之前；每轮最多一个；不能单独发送，也不能与 `function_result` 同请求（任意顺序都不行）；`content` 只支持文本；除非该步骤只做工具增删，否则 `content` 必须包含文本。

## 无状态模式

如果你在客户端自行管理历史（见[无状态会话](/docs/text-generation)），可以不传 `previous_interaction_id`：设置 `store=false`，每轮自行拼装 `history`。拼装时原样追加模型生成的每一步（含 `thought` 签名、`function_call`、`model_output`），保留历史中已有的 `function_result` 与 `system_input`，并把新的 `system_input` 插到下一个 `user_input` 之前。

:::important
无状态模式下某一轮触发工具调用时，要跑完整循环并等到 `model_output` 步骤，再追加 `system_input` 与下一个 `user_input`。每轮都要传**最初那份** `tools` 列表——包含被 `removed_tools` 移除的工具，但不包含用 `added_tools` 新增的工具。
:::

## 会话中增删工具

工具定义位于提示开头，因此直接改动顶层 `tools` 会让缓存失效。正确做法是每轮都传同一份 `tools`，改用 `system_input` 上的 `added_tools` / `removed_tools` 调整模型实际可调用的函数：

```python
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    previous_interaction_id=first.id,
    tools=tools,  # 始终传原始列表
    input=[
        {
            "type": "system_input",
            "content": [{"type": "text", "text": "Refunds are paused under billing review. Offer to escalate."}],
            "removed_tools": [{"type": "function", "name": "issue_refund"}],
            "added_tools": [
                {
                    "type": "function",
                    "name": "create_escalation_ticket",
                    "description": "Escalate a billing review issue to support.",
                    "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]},
                }
            ],
        },
        {"type": "user_input", "content": [{"type": "text", "text": "Please refund order 12345."}]},
    ],
)
```

### 原地升级 schema

同一步骤内，服务端会**先处理 `removed_tools` 再处理 `added_tools`**。因此只要把同名函数同时写进两个字段，就能在一个轮次里替换它的定义——例如为 `issue_refund` 增加 `dry_run` 参数，让模型先做预演。

### 从零工具开始

也可以一开始不声明任何顶层 `tools`，之后用只含工具的 `system_input` 动态加入。此时 `content` 可以省略，只要提供 `added_tools` 中的完整函数定义（与 `tools` 条目同一 schema）即可。

### 工具更新规则

- 仅支持自定义 `function` 工具；MCP 服务器与内置工具（Google 搜索、代码执行等）不支持。
- `removed_tools` 需要完整工具对象 `{"type": "function", "name": "..."}`，不能用裸字符串。
- 添加一个已激活的函数名，或移除一个当前未激活的函数名，都会返回 400；变更一直生效，直到另一个 `system_input` 再次调整。
- 若移除了所有函数工具，模型会退化为纯文本回复，即使 `tool_choice` 为 `auto` 或 `any`。
- 每轮都要传原始顶层 `tools` 列表（包括已被移除的工具），漏传会在后续轮次返回 400；通过 `added_tools` 加入的工具反之**不要**再写进顶层 `tools`，重复声明同样返回 400。

:::tip
移除工具时顺手补一句说明（例如「退款功能暂时关闭」），模型才能向用户解释为什么这个动作不可用，而不是沉默或编造结果。
:::

## 支持的模型与限制

`system_input` 目前仅在 `gemini-4-carbon`、`gemini-4-neon`、`gemini-4-hydrogen` 上可用，其他模型返回 HTTP 400。此外还有以下限制：

- 仅 Interactions API（`v1beta`）的 `model` 交互支持：`generateContent` 与 `agent` 交互均不支持；客户端自管历史时请使用无状态模式。
- 工具执行过程中无法插入指令：不能与 `function_result` 同请求。
- 没有「单轮临时」作用域：每条 `system_input` 都留在上下文中，直到被后续指令覆盖。
- `system_input.content` 只接受文本，不支持图像、音频、视频或文件。
- `tool_choice` 只作用于初始 `tools` 列表中的工具；通过 `added_tools` 加入的工具仍可被模型调用。

## 相关页面

- [Interactions API](/docs/interactions-overview)：步骤模型与会话状态。
- [函数调用](/docs/function-calling)：工具定义与调用循环。
- [后台执行](/docs/background-execution)：长任务与会话串联。
- [文本生成](/docs/text-generation)：无状态会话的完整写法。
