---
title: Google AI 套餐
description: 在 Google AI Studio 使用 Google AI 订阅套餐，并直接在应用内领取每月 Gemini API 赠金。
updated: 2026-12-11
---

你可以在 Google AI Studio 中使用自己的 Google AI 订阅套餐，无需离开应用即可领取每月 Gemini API 赠金。

Google AI Pro 与 Ultra 套餐提供更高的每日使用额度、更多模型访问权限，以及用于 Gemini API 的每月 Google Cloud 赠金。若要在 Google AI Studio 中注册或升级，请点击左侧菜单中的 **Upgrade**，或访问 [Google AI 套餐页面](https://one.google.com/about/google-ai-plans/)。

## 套餐权益

Google AI Pro 与 Ultra 订阅可在 [Playground](https://aistudio.google.com/prompts/new_chat) 和 [Build](https://aistudio.google.com/apps) 界面解锁付费模型与更高的每日速率限制，包括 [Build 模式](/docs/aistudio-build-mode)中的代码助手（Code Assistant）。每日额度每天重置，而不是使用滚动窗口。

两个套餐还都包含来自 [Google 开发者计划](https://developers.google.com/program)的每月促销型 Google Cloud 赠金。你可以在 AI Studio 中领取这些赠金，并将其用于任意付费 Gemini API 密钥。

| 套餐 | AI Studio 每日配额 | 模型访问 | 每月 API 赠金 |
| :--- | :--- | :--- | :--- |
| **Free** | 适度的配额 | 基础访问权限，包含 [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen)。 | 无 |
| **AI Pro** | 更高的配额 | 可访问 [Gemini 4 Neon](/docs/models/gemini-4-neon)、[Gemini Nano Banana 3](/docs/models/gemini-nano-banana-3) 和 [Lyria 3.5](/docs/models/lyria-3.5)。 | 每月 $10 |
| **AI Ultra** | 最高配额 | 最高限额与前沿模型，包括 [Gemini 4 Carbon](/docs/models/gemini-4-carbon) 和 [Gemini 4 Neon](/docs/models/gemini-4-neon)。 | 每月 $40（Ultra 5x）或每月 $100（Ultra 20x） |

## 在 AI Studio 中领取每月 API 赠金

Google AI Pro 与 Ultra 订阅者可按照 AI Studio 内的引导流程领取每月 Google Cloud 赠金。每笔每月赠金有效期为 12 个月，可用于你在 Playground、Build 模式、外部应用以及其他 Google Cloud 服务中的付费 Gemini API 密钥。

开始之前，请确认你具备以下条件：

* 在主要订阅者账号上拥有生效中的 Google AI Pro 或 Google AI Ultra 套餐。
* 使用同一个 `@gmail.com` Google 账号登录 [Google AI Studio](https://aistudio.google.com/)。
* 如果你要新建一个 Prepay（预付）Cloud Billing 账号，需要提供支付方式以支付 $5 的最低[预付](/docs/billing#prepay)充值金额。

![Google AI Studio 中的「Claim Google Cloud Credits」对话框，显示 Claim credits 步骤](https://www.gstatic.com/cloud-cms/4290d23d482411fbc878465380262ca1.png)

要领取并开始使用赠金：

1. 在 [Google AI Studio](https://aistudio.google.com/) 中，点击左侧菜单的 **Claim monthly credits**（如果你已有开发者资料和结算账号，则为 **Redeem** 赠金卡片）。
2. 选择一个现有的 Google Cloud 项目和 API 密钥，或保留自动创建的 **Default Gemini Project** 及其密钥。
3. 点击 **Set up billing** 以关联或创建 Cloud Billing 账号。对于 Prepay 账号，请至少购买 $5 的赠金以激活你的付费余额。
4. 查看 Google 开发者计划服务条款，然后点击 **Redeem and Continue**（或 **Redeem** / **Redeem all**）。保持勾选 **Auto-apply future Google Developer Program credits to this billing account**，以便今后的每月赠金自动应用。
5. 点击 **Select key** 以在 AI Studio 中关联你的付费 API 密钥。在 Playground 中，提示框中的钥匙图标可确认付费密钥已生效。在 Build 模式中，请在出现提示时关联密钥，或在应用的 **Secrets** 标签页中设置 `GEMINI_API_KEY`。

:::note
Prepay 结算账号的付费余额必须大于 $0，促销型 Google Cloud 赠金才能生效。Google 会先使用符合条件的促销赠金，然后再动用你的 $5 付费余额。如果你的 Prepay 付费余额降至 $0，促销赠金将暂停，直到你充值为止。详情请参阅[结算方案](/docs/billing#billing-plans)。
:::

[领取 Google AI 套餐赠金的分步可视化指南](https://aistudio.google.com/learn/claim-google-ai-plan-credits-in-ai-studio)提供了图文并茂的操作演示，你也可以直接查看。

## Gemini API 用量与支出控制

关联付费 API 密钥后，你可以随时在订阅额度与按量付费（pay-as-you-go）的 API 用量之间切换。当你达到每日 AI Studio 订阅限额、构建外部应用，或需要使用依赖 API 计费的模型和[智能体](/docs/agents)时，请使用付费密钥。

* **查看赠金余额：** 在 [AI Studio Billing](https://aistudio.google.com/billing) 页面、AI Studio 账号菜单，或你的 [Google 开发者计划](https://me.developers.google.com/)资料页中查看剩余促销赠金、到期日期和付费余额。
* **监控用量：** 在 [AI Studio Usage](https://aistudio.google.com/usage) 和 [Projects](https://aistudio.google.com/projects) 页面按项目或 API 密钥跟踪请求量与成本。
* **设置支出上限：** 在 [AI Studio Spend](https://aistudio.google.com/spend) 页面添加[每月项目支出上限](/docs/billing#project-spend-caps)，在达到你设定的预算后停止付费 API 请求。

如果你想在尚未设置 Cloud Billing 的情况下构建并部署全栈应用，请查看是否符合 [Starter Tier 项目](https://docs.cloud.google.com/docs/starter-tier)的资格。

## 限制

* **仅限个人 Google 账号：** 本页介绍的套餐适用于个人 Google 账号。AI Studio 中的 AI Pro 与 AI Ultra 权益[不包含在 Google Workspace](https://one.google.com/about/google-ai-plans/#:~:text=I%E2%80%99m%20a%20Google%20Workspace%20customer%2C%20can%20I%20sign%20up%20for%20Google%20AI%20plans%3F)套餐以及与之关联的账号中。若需要更高的速率限制和全部模型的访问权限，推荐使用 [Gemini API 密钥](https://aistudio.google.com/apikey)。
* **订阅配额与 API 赠金：** 你的 AI Studio 订阅配额仅适用于 Google AI Studio 网页界面。个人 Google AI Ultra 订阅者在固定的 30 天试点期内（截至 2027 年 1 月 9 日）还可获得用于[符合条件的第三方编程智能体](/docs/google-ai-plan-in-other-apps)的额外每月额度。在此期间订阅不会影响试点结束后你的 Google AI Ultra 套餐对 Google 应用的访问权限。已领取的 Google Cloud 赠金可用于使用付费 API 密钥发出的 Gemini API 请求，无论是在 AI Studio 内还是在外部应用中。
* **与 API 计费不同：** AI Studio 的 Google AI 套餐与 [Gemini API 用量层级](/docs/billing)相互独立，后者决定 API 速率限制与支出上限。
* **仅限主要订阅者：** 每月 API 赠金仅发放给主要订阅者的 Google 账号，且只能应用于单个 Cloud Billing 账号。家庭套餐成员和 Google AI Plus 套餐不具备 Google 开发者计划 API 赠金的资格。
* **Google One AI 赠金：** [Google One AI 赠金](https://support.google.com/googleone/answer/16287445)是独立的消费者赠金体系，无法在 AI Studio 中使用，也不与 Google Cloud 赠金重叠。
* **Gemini 4 访问权限：** [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen) 在所有套餐（包括 Free）中均可用。[Gemini 4 Neon](/docs/models/gemini-4-neon) 在 AI Pro 和 AI Ultra 中可用。[Gemini 4 Carbon](/docs/models/gemini-4-carbon) 在 AI Studio 中需要 AI Ultra 套餐，或使用[付费 API 密钥](/docs/billing#setup-billing)。
* **智能体访问：** Google AI 套餐不包含 Deep Research 或 Antigravity Preview 等智能体的订阅配额。这些功能需要[付费 API 密钥](/docs/billing#setup-billing)，可从你已领取的 API 赠金中扣费。

## 后续步骤

* 在固定的 30 天试点期内（截至 2027 年 1 月 9 日），[在符合条件的编程智能体中使用 Google AI Ultra 套餐](/docs/google-ai-plan-in-other-apps)。
* 按照可视化指南[在 AI Studio 中领取 Google AI 套餐赠金](https://aistudio.google.com/learn/claim-google-ai-plan-credits-in-ai-studio)。
* 了解 [Gemini API 计费、预付与支出上限](/docs/billing)。
* 进一步了解 [AI Studio Build 模式](/docs/aistudio-build-mode)。
* 进一步了解 [Starter Tier](https://docs.cloud.google.com/docs/starter-tier)。
* 浏览可用的 [Gemini 模型](/docs/models)。
