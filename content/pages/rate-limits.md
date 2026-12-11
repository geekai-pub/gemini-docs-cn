---
title: 速率限制
description: 了解 Gemini API 的速率限制机制、用量层级、各模型的具体限额，以及基于消费的限额与提升配额的方式。
updated: 2026-12-11
---

速率限制规定了你在给定时间范围内可以向 Gemini API 发起的请求数量。这些限制有助于维持公平使用、防止滥用，并帮助为所有用户保持系统性能。

[在 AI Studio 中查看你当前的速率限制](https://aistudio.google.com/rate-limit?timeRange=last-28-days)

## 速率限制如何运作

速率限制通常从三个维度衡量：

* 每分钟请求数（**RPM**）
* 每分钟 tokens 数（输入）（**TPM**）
* 每天请求数（**RPD**）

你的用量会按每一项限制进行评估，超过任何一项都会触发速率限制错误。例如，如果你的 RPM 限制是 20，在一分钟内发出 21 个请求就会报错，即使你没有超出 TPM 或其他限制。

速率限制按项目应用，而不是按 API key 应用。每天请求数（**RPD**）配额在太平洋时间午夜重置。

限制会因所使用的具体模型而异，某些限制仅适用于特定模型。例如，每分钟图片数（IPM）只针对能够生成图片的模型（Nano Banana）计算，但其概念与 TPM 类似。其他模型可能有每天 token 数限制（TPD）。内置工具也有各自的速率限制。例如，在 Gemini 3 及更新模型上使用 Google 搜索进行 Grounding 时，在 Gemini Developer API 上每个项目默认每天最多 1,500 次请求（RPD）（参见[使用 Google 搜索进行 Grounding](/docs/google-search#pricing)）。

实验性和预览版模型的速率限制更为严格。

### 基于消费的速率限制

除了每分钟请求数（RPM）和每分钟 tokens 数（TPM）限制之外，Gemini API 还实施基于消费的速率限制，以防止意外费用。这些限制是否适用于你的账号，取决于你的结算记录和[用量层级](/docs/rate-limits#usage-tiers)。

下表列出了各[用量层级](/docs/rate-limits#usage-tiers)的基于消费的速率限制。这些限制按 10 分钟的滚动窗口评估。这些限制是否适用于你的账号，取决于你的结算记录和账号状态。

| 用量层级 | 消费速率限制（每 10 分钟） |
| :--- | :--- |
| **免费** | N/A |
| **Tier 1** | $10 |
| **Tier 2** | $200 |
| **Tier 3** | $200 |

在滚动 10 分钟消费限额的计算中，缓存命中的输入 tokens（`cached_content_token_count` 或 `total_cached_tokens`）按折扣后的缓存 token 费率计入，而未缓存的输入 tokens 和输出 tokens 按各自的标准费率计入。相比之下，标准的每分钟 tokens 数（TPM）限制会将缓存输入 tokens 按 1:1 的比例计入总输入 tokens。

如果你触及基于消费的速率限制，API 会返回 `429 RESOURCE_EXHAUSTED` 错误。要解决此问题：

* 稍等片刻后重试。
* 降低高开销请求的速率，例如使用更小的上下文窗口或更短的输出。
* 如果你在正常使用中持续触及该限制，请[申请提高速率限制](/docs/rate-limits#request-rate-limit-increase)。

## 用量层级

速率限制与你的结算账号用量层级绑定。当你满足资格标准后，账号会自动升级到速率限制更高的层级。

* **预付（Prepay）：** 升级到 Tier 2 和 Tier 3 依据添加到 Prepay 余额的总额度（手动购买和自动充值，减去任何退单或冲正）。款项结清后额度即刻计入。你无需先消费这些额度，也没有等待期。
* **后付（Postpay）：** Tier 2 和 Tier 3 的资格依据你在 Google Cloud 服务（包括但不限于 Gemini API）上的累计付款总额，以及与你项目关联的结算账号从首次成功付款起经过的时间。

| 用量层级 | [Prepay](/docs/billing#prepay) 资格 | [Postpay](/docs/billing#postpay) 资格 | [结算层级上限](/docs/billing#tier-spend-caps) |
| :--- | :--- | :--- | :--- |
| **免费** | [有效项目](/docs/api-key#google-cloud-projects)或免费试用；部分项目需要[验证](/docs/verification) | 与 Prepay 相同 | N/A |
| **Tier 1** | [设置结算](/docs/billing#setup-billing)并向 Prepay 余额充值至少 $5 | [设置并关联一个有效的结算账号](/docs/billing#setup-billing) | $250 |
| **Tier 2** | 向 Prepay 余额累计充值 $100（无等待期） | 已付款 $100 + 首次成功付款后 3 天 | $2,000 |
| **Tier 3** | 向 Prepay 余额累计充值 $1,000（无等待期） | 已付款 $1,000 + 首次成功付款后 30 天 | $20,000 - $100,000+ |

虽然满足所述资格标准通常就足以获得批准，但在极少数情况下，升级请求可能会因审核过程中发现的其他因素而被拒绝。

该系统有助于为所有用户维护 Gemini API 平台的安全与完整性。

## Gemini API 速率限制

速率限制取决于多种因素（例如你的用量层级），并可在 Google AI Studio 中查看。随着你的层级和账号状态随时间变化，你的速率限制会自动更新。

[在 AI Studio 中查看你当前的速率限制](https://aistudio.google.com/rate-limit?timeRange=last-28-days)

所列速率限制并非保证值，实际容量可能有所变化。

### Gemini Transcribe 1 速率限制

以下标准交互式速率限制适用于 [Interactions API](/docs/transcribe)和 [`generateContent`](/docs/transcribe?generate-content=true) API 上的 [`gemini-transcribe-1`](/docs/models/gemini-transcribe-1)：


| 用量层级 | 每分钟请求数（RPM） | 每分钟 tokens 数（TPM） | 每天请求数（RPD） |
| --- | --- | --- | --- |
| 免费 | 30 | 100,000 | 300 |
| Tier 1 | 150 | 1,000,000 | 1,500 |
| Tier 2 | 1,000 | 2,000,000 | 无限制 |
| Tier 3 | 4,000 | 5,000,000 | 无限制 |


Gemini Transcribe 1 不支持 [Batch API](/docs/batch-api)、[Flex 推理](/docs/flex-inference)或 [Priority 推理](/docs/priority-inference)。

### Gemini Transcribe Live 1 速率限制

以下标准交互式速率限制适用于 [Gemini Live API](/docs/live-api/live-transcribe) 上的 [`gemini-transcribe-live-1`](/docs/models/gemini-transcribe-live-1)：


| 用量层级 | 每分钟请求数（RPM） | 每分钟 tokens 数（TPM） | 每天请求数（RPD） |
| --- | --- | --- | --- |
| 免费 | 未设置 | 50,000 | 未设置 |
| Tier 1 | 未设置 | 200,000 | 未设置 |
| Tier 2 | 未设置 | 1,000,000 | 未设置 |
| Tier 3 | 未设置 | 2,000,000 | 未设置 |


### Gemini Nano Banana 3 速率限制

以下标准交互式速率限制适用于 [`gemini-nano-banana-3`](/docs/models/gemini-nano-banana-3)：


| 用量层级 | 每分钟请求数（RPM） | 每分钟 tokens 数（TPM） | 每天请求数（RPD） |
| --- | --- | --- | --- |
| 免费 | 不支持 | 不支持 | 不支持 |
| Tier 1 | 100 | 500,000 | 1,000 |
| Tier 2 | 1,000 | 1,000,000 | 15,000 |
| Tier 3 | 5,000 | 10,000,000 | 无限制 |


### Gemini 4 Live 速率限制

以下标准交互式速率限制适用于 [Gemini Live API](/docs/live-api) 上的 [`gemini-4-live`](/docs/models/gemini-4-live)：


| 用量层级 | 每分钟请求数（RPM） | 每分钟 tokens 数（TPM） | 每天请求数（RPD） |
| --- | --- | --- | --- |
| 免费 | 未设置 | 65,000 | 未设置 |
| Tier 1 | 未设置 | 250,000 | 未设置 |
| Tier 2 | 未设置 | 600,000 | 未设置 |
| Tier 3 | 未设置 | 15,000,000 | 未设置 |


### Gemini 4 Live Translate 速率限制

以下标准交互式速率限制适用于 [Gemini Live API](/docs/live-api/live-translate) 上的 [`gemini-4-live-translate`](/docs/models/gemini-4-live-translate)：


| 用量层级 | 每分钟请求数（RPM） | 每分钟 tokens 数（TPM） | 每天请求数（RPD） |
| --- | --- | --- | --- |
| 免费 | 未设置 | 20,000 | 未设置 |
| Tier 1 | 未设置 | 100,000 | 未设置 |
| Tier 2 | 未设置 | 1,000,000 | 未设置 |
| Tier 3 | 未设置 | 5,000,000 | 未设置 |


### Gemini Omni Flash 速率限制

以下标准交互式速率限制适用于 [`gemini-omni-1.2-flash`](/docs/models/gemini-omni-flash)：


| 用量层级 | 每分钟请求数（RPM） | 每天请求数（RPD） |
| --- | --- | --- |
| 免费 | 不支持 | 不支持 |
| Tier 1 | 8 | 40 |
| Tier 2 | 16 | 200 |
| Tier 3 | 40 | 2,000 |


### Genie 4 速率限制

以下并发会话数与每天请求数限制适用于 [Interactions API](/docs/genie) 上的 [`genie-4`](/docs/models/genie-4)：


| 用量层级 | 并发活跃会话数 | 每天请求数（RPD） |
| --- | --- | --- |
| 免费 | 不支持 | 不支持 |
| Tier 1 | 2 | 50 |
| Tier 2 | 5 | 250 |
| Tier 3 | 10 | 1,000 |


会话内的实时控制消息（`user_action` 与会话中的 `input` 事件）不消耗独立的 RPM 或 RPD 配额。Genie 4 不支持 [Batch API](/docs/batch-api)、[Flex 推理](/docs/flex-inference)或 [Priority 推理](/docs/priority-inference)。

### Gemini Decision 1 速率限制

以下标准交互式速率限制适用于 [Decisions API](/docs/decisions-api) 上的 [Gemini Decision 1](/docs/models/gemini-decision-1)：


| 用量层级 | 每分钟请求数（RPM） | 每分钟 tokens 数（TPM） | 每天请求数（RPD） |
| --- | --- | --- | --- |
| 免费 | 200 | 50,000 | 10,000 |
| Tier 1 | 4,500 | 3,000,000 | 150,000 |
| Tier 2 | 15,000 | 12,000,000 | 无限制 |
| Tier 3 | 90,000 | 60,000,000 | 无限制 |


Gemini Decision 1 不支持 [Batch API](/docs/batch-api)。

## Priority 推理速率限制

[Priority](/docs/priority-inference) 消费拥有独立的速率限制，尽管其消费量也计入整体交互式流量的速率限制。**默认速率限制为：每个模型与层级的[标准速率限制](https://aistudio.google.com/rate-limit)的 0.3 倍**

## Batch API 速率限制

[Batch API](/docs/batch-api) 请求受其自身的速率限制约束，与非批量 API 调用分开计算。

* **并发批处理请求数：** 100
* **输入文件大小限制：** 2GB
* **文件存储限制：** 20GB
* **每个模型的入队 tokens 数：** **批次入队 tokens**表列出了针对给定模型可在你所有活跃批处理任务中入队等待批处理的最大 tokens 数。


:::tabs

@tab Tab

| 模型 | 批次入队 tokens |
| --- | --- |
| Gemini 4 Carbon | 5,000,000 |
| Gemini 4 Argon | 5,000,000 |
| Gemini 4 Neon | 5,000,000 |
| Gemini 4 Hydrogen | 3,000,000 |
| Gemini 3.1 Pro Preview | 5,000,000 |
| Gemini 3.8 Flash | 3,000,000 |
| Gemini 3.6 Flash | 3,000,000 |
| Gemini 3.5 Flash-Lite | 10,000,000 |
| Gemini 3.1 Flash Lite | 10,000,000 |
| Gemini 3.1 Flash Lite Preview | 10,000,000 |
| Gemini 2.5 Pro TTS | 25,000 |
| Gemini 2.5 Flash Image Preview | 3,000,000 |
| Gemini 2.5 Flash TTS | 100,000 |
| Gemini 2.5 Flash Lite | 10,000,000 |
| Gemini 2.5 Flash Lite Preview | 10,000,000 |
| Gemini 2.0 Flash | 10,000,000 |
| Gemini 2.0 Flash Image | 3,000,000 |
| Gemini 2.0 Flash Lite | 10,000,000 |
| Gemini Nano Banana 3 🍌 | 2,000,000 |
| Gemini 3.1 Flash Image Preview 🍌 | 1,000,000 |
| Gemini 3.1 Flash Lite Image 🍌 | 2,000,000 |
| Gemini 3 Pro Image Preview 🍌 | 2,000,000 |
| Gemini Embedding | 500,000 |

@tab Tab

| 模型 | 批次入队 tokens |
| --- | --- |
| Gemini 4 Carbon | 500,000,000 |
| Gemini 4 Argon | 500,000,000 |
| Gemini 4 Neon | 500,000,000 |
| Gemini 4 Hydrogen | 400,000,000 |
| Gemini 3.1 Pro Preview | 500,000,000 |
| Gemini 3.5 Flash-Lite | 500,000,000 |
| Gemini 3.1 Flash Lite | 500,000,000 |
| Gemini 3.1 Flash Lite Preview | 500,000,000 |
| Gemini 3.8 Flash | 400,000,000 |
| Gemini 3.6 Flash | 400,000,000 |
| Gemini 2.5 Pro TTS | 100,000 |
| Gemini 2.5 Flash Image Preview | 400,000,000 |
| Gemini 2.5 Flash TTS | 100,000 |
| Gemini 2.5 Flash Lite | 500,000,000 |
| Gemini 2.5 Flash Lite Preview | 500,000,000 |
| Gemini 2.0 Flash | 1,000,000,000 |
| Gemini 2.0 Flash Image | 400,000,000 |
| Gemini 2.0 Flash Lite | 1,000,000,000 |
| Gemini Nano Banana 3 🍌 | 400,000,000 |
| Gemini 3.1 Flash Image Preview 🍌 | 250,000,000 |
| Gemini 3.1 Flash Lite Image 🍌 | 270,000,000 |
| Gemini 3 Pro Image Preview 🍌 | 270,000,000 |
| Gemini Embedding | 5,000,000 |

@tab Tab

| 模型 | 批次入队 tokens |
| --- | --- |
| Gemini 4 Carbon | 1,000,000,000 |
| Gemini 4 Argon | 1,000,000,000 |
| Gemini 4 Neon | 1,000,000,000 |
| Gemini 4 Hydrogen | 1,000,000,000 |
| Gemini 3.1 Pro Preview | 1,000,000,000 |
| Gemini 3.5 Flash-Lite | 1,000,000,000 |
| Gemini 3.1 Flash Lite | 1,000,000,000 |
| Gemini 3.1 Flash Lite Preview | 1,000,000,000 |
| Gemini 3.8 Flash | 1,000,000,000 |
| Gemini 3.6 Flash | 1,000,000,000 |
| Gemini 2.5 Pro TTS | 1,000,000 |
| Gemini 2.5 Flash Image Preview | 1,000,000,000 |
| Gemini 2.5 Flash TTS | 4,000,000 |
| Gemini 2.5 Flash Lite | 1,000,000,000 |
| Gemini 2.5 Flash Lite Preview | 1,000,000,000 |
| Gemini 2.0 Flash | 5,000,000,000 |
| Gemini 2.0 Flash Image | 1,000,000,000 |
| Gemini 2.0 Flash Lite | 5,000,000,000 |
| Gemini Nano Banana 3 🍌 | 1,000,000,000 |
| Gemini 3.1 Flash Image Preview 🍌 | 750,000,000 |
| Gemini 3.1 Flash Lite Image 🍌 | 1,000,000,000 |
| Gemini 3 Pro Image Preview 🍌 | 1,000,000,000 |
| Gemini Embedding | 10,000,000 |

:::


## 如何升级到下一层级

要从免费层过渡到付费层，你必须先[在 AI Studio 中设置结算](/docs/billing)。

一旦你的结算账号满足[既定标准](/docs/rate-limits#usage-tiers)，就会自动升级到下一层级。在 Prepay 模式下，充值足够的额度以晋级 Tier 2（累计 $100）或 Tier 3（累计 $1,000），款项结清后即会触发升级，无需等待期。信用卡付款通常立即结清，而银行转账可能需要数天。从免费层升级到 Tier 1 通常即时生效，后续的层级升级一般在 10 分钟内体现。请前往 AI Studio 中的[项目页面](https://aistudio.google.com/projects)或[结算页面](https://aistudio.google.com/billing)查看你的层级。

## 申请提高速率限制

每个模型变体都有对应的速率限制（每分钟请求数，RPM）。有关这些速率限制的详细信息，请参阅 [AI Studio Rate Limit](https://aistudio.google.com/rate-limit) 页面。

如果你需要不受限的结算层级上限，或超出 Tier 3 的自定义速率限制，请使用下面的表单提交申请。

[申请提高付费层级速率限制](https://forms.gle/ETzX94k8jf7iSotH9)

我们不保证一定会提高你的速率限制，但我们会尽力审核你的请求。
