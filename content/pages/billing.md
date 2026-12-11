---
title: 计费信息
description: 了解 Gemini API 的计费方案（预付费与后付费）、层级资格、支出上限、用量监控、退款政策与常见计费问题。
updated: 2026-12-11
---

本指南概述 Gemini API 的各类计费选项，说明如何启用结算并监控用量，并解答有关计费的常见问题（FAQ）。

## 关于计费与层级

Gemini API 的计费取决于你的付款历史。

| 使用层级 | [预付费](/docs/billing#prepay)资格 | [后付费](/docs/billing#postpay)资格 | [计费层级上限](/docs/billing#spend-caps) |
| :--- | :--- | :--- | :--- |
| **免费** | [有效项目](/docs/api-key#google-cloud-projects)或免费试用；部分项目需要[验证](/docs/verification) | 与预付费相同 | 不适用 |
| **Tier 1** | [设置结算](/docs/billing#setup-billing)并向预付费余额充值至少 $5 | [设置并关联一个有效的计费账号](/docs/billing#setup-billing) | $250 |
| **Tier 2** | 向预付费余额累计充值 $100（无等待期） | 已支付 $100，且距首次成功付款已满 3 天 | $2,000 |
| **Tier 3** | 向预付费余额累计充值 $1,000（无等待期） | 已支付 $1,000，且距首次成功付款已满 30 天 | $20,000 - $100,000+ |

新账号从免费层级开始，可在 Gemini API 与 AI Studio 中访问[特定模型](/docs/pricing)，直至达到这些模型的免费层级[速率限制](https://aistudio.google.com/rate-limit)。

若想直接从 Build 模式发布应用，符合条件的账号可以使用 **Google Cloud Starter Tier**。该层级允许你在无需设置 Google Cloud 项目或计费账号的情况下发布最多 2 个全栈应用。资格详情请参见[在 Google AI Studio 中发布应用](/docs/aistudio-deploying#starter-tier-eligibility)，更多信息请参阅 [Google Cloud Starter Tier 文档](https://docs.cloud.google.com/docs/starter-tier)。

若要访问更高的速率限制、使用高级模型，并确保你的提示词与响应**不会**被用于改进 Google 产品*，你可以[关联一个计费账号](/docs/billing#setup-billing)并[预付费](/docs/billing#prepay)以转入付费层级。在预付费模式下，升级到 Tier 2 和 Tier 3 取决于你向预付费余额累计充值的总额（手动购买与自动充值之和，减去任何拒付或退款冲正）。付款一经清算，额度即被计入。你无需先消费这些额度，也没有等待期。在付费模式下，你则根据累计的 Google Cloud 付款金额以及距首次成功付款的时间升至更高层级。如需申请不限额度的层级或限额更高的自定义层级，请[提交申请](https://docs.google.com/forms/d/e/1FAIpQLSdiP6BWJyNNN65lnwnlOr-5Kv0MOFp0jLQyqi_ixVCfddqWBw/viewform)。

层级、速率限制和计费账号上限均在[计费账号](/docs/billing#cloud-billing)层级决定。

* *企业级数据隐私：有关付费服务数据使用的更多信息，请参见[服务条款](/docs/terms#data-use-paid)。*

## 设置结算以使用付费层级

你可以创建一个项目并设置结算，或导入现有项目，从而在 [Google AI Studio](https://aistudio.google.com/projects) 中升级到付费层级。从免费层级升级到付费层级意味着关联一个计费账号并通过[预付费](/docs/billing#prepay)向账号添加至少 $5（或其他货币等值）的额度。

1. 前往 AI Studio 的 [API keys](https://aistudio.google.com/api-keys) 页面、[Projects](https://aistudio.google.com/projects) 页面，或 AI Studio 中任何显示 **Set up billing** 按钮的位置。

   * 新用户会默认获得一个为其创建的[项目和 API key](/docs/api-key#google-cloud-projects)。

   * 如果你需要新的 key，请点击[**创建 API key**](https://aistudio.google.com/api-keys)，并按对话框提示向表格中添加一个 key-项目对。


2. 找到你想升级到付费层级的免费层级项目，然后在 *Billing Tier* 列下点击 **Set up billing**。

3. 如果你此前从未设置过 Google 计费账号：

   * 系统会要求你选择所在国家/地区以同意服务条款。
   * 然后填写或确认你的联系信息和付款方式以继续。

4. 如果你过去设置过 Google 计费账号：

   * 系统会要求你从现有计费账号中选择一个。
   * 如果你不想使用任何现有账号，请点击 **Add new billing account**，并填写或确认联系信息和付款方式以继续。

5. 接下来，你将会：

   * 被要求预付费至少 $5 以完成结算设置（这意味着你的账号会被自动分配到[预付费](/docs/billing#prepay)计费方案），

   * 或者获得在[预付费](/docs/billing#prepay)与[后付费](/docs/billing#postpay)计费方案之间进行选择的机会。

   * 或者被分配到一个[后付费](/docs/billing#postpay)计费方案作为过渡期安排，直到新的预付费系统推广至所有用户（自 2026 年 3 月 23 日起）。


6. 预付费或选择后付费后，你的账号设置即告完成。


### 升级到下一个付费层级

如果你已在付费层级，且满足下一层级的[条件](/docs/billing#about-billing)，你的账号会自动升级（受[处理时间](/docs/billing#processing-times)约束）。在[预付费](/docs/billing#prepay)模式下，一旦你的预付费额度累计购买额达到 $100 或 $1,000 且付款清算，升级到 Tier 2 和 Tier 3 无需等待期，即便你尚未消费这些额度。如需申请不限额度的层级或限额更高的自定义层级，请[提交申请](https://docs.google.com/forms/d/e/1FAIpQLSdiP6BWJyNNN65lnwnlOr-5Kv0MOFp0jLQyqi_ixVCfddqWBw/viewform)。

## 核实结算状态

在你将[计费账号关联](/docs/billing#setup-billing)到项目之后，可以在 [AI Studio Billing 页面](https://aistudio.google.com/billing)监控其状态。与免费层级不同，付费层级状态是动态的；虽然你的使用层级由账号历史决定，但只有当你的[预付费](/docs/billing#prepay)额度余额为正数时，Gemini API 才会处理请求。

在 [Projects](https://aistudio.google.com/projects) 页面上的 *Billing Tier* 列下，你可以看到项目的层级和计费方案。项目可能需要你执行的任何结算状态操作都会显示在 *Billing Tier* 或 *Status* 列中：

* 「***Set up billing***」（设置结算），如果项目尚未关联计费账号。

* 「***Set up Prepay***」（设置预付费），如果项目已关联计费账号，但需要使用尚未设置的[预付费](/docs/billing#prepay)计费方案。

* 「***No credits***」（无额度），如果计费账号需要购买额度，但预付费付款账号尚未设置或可用额度余额已耗尽。


点击任意这些消息即可继续执行相应操作。

## 监控用量

你可以在 [Google AI Studio](https://aistudio.google.com/usage) 的 **Dashboard** > **Usage** 中监控 Gemini API 的用量。

## 计费方案

Gemini API 与 AI Studio 的计费方案分为两类，决定了你在何时为用量付款：预付费（Prepay）与后付费（Postpay）。你可以在 [AI Studio Billing](https://aistudio.google.com/billing) 页面查看被分配的计费方案并管理付款方式。

重要提示：预付费与后付费计费方案自 **2026 年 3 月 23 日**起开始生效。

*  在引入预付费与后付费计费方案之前创建的账号将接受评估并被分配方案，或被提供在方案之间进行选择的机会。

*  在生效日期之后创建的账号可能不会立即受到影响；你可能先被分配为后付费账号，并在新的计费方案系统全面发布后切换为预付费。详情参见[迁移到预付费](/docs/billing#migrate-to-prepay)。

*  如果你使用的是预付费计费账号，必须先向账号充值，然后才能使用促销性的 Cloud Credits。充值后，你的促销额度会先于预付款项被消耗。


### 预付费（Prepay）

在预付费计费方案中，你在使用 Gemini API 之前先购买额度充实预付费余额，API 使用费用会在[接近实时](/docs/billing#processing-times)地从你的预付费额度余额中扣除。你可以通过[添加额度](/docs/billing#buy-credits)到账号或设置[自动充值](/docs/billing#auto-reload)来进行预付费。额度购买后，未使用的额度将在 12 个月后过期且[不予退款](/docs/billing#refunds)，除非你[切换为后付费账号](/docs/billing#postpay)。

当计费账号上的预付费额度余额降为 0 时，与该计费账号关联的所有项目中的所有 API key 都会同时停止工作。此后请求会以 [HTTP 402 Payment Required](/docs/api-errors) 错误失败，直到你添加额度。预付费额度仅适用于 Gemini API 的使用费用；你不能用它支付其他 Google Cloud 服务。


:::note
注意：由于大约 10 分钟的计费流水线延迟，预付费计费可能会出现超额使用。诸如[批处理模式](/docs/batch-api)和智能体等长时间运行的任务可能会在系统处理并停止用量之前，持续消耗超出你余额的额度。
:::


**新用户**默认使用预付费计费方案。在引入预付费与后付费计费方案之前创建的项目，可能需要先[更新项目的计费详情](/docs/billing#verify-billing)才能继续使用 Gemini API。

*请注意，预付费不适用于[发票（或离线）](https://docs.cloud.google.com/billing/docs/concepts#billing_account_types)账号。*

#### 为现有后付费账号添加预付费

如果你现有的 Cloud Billing 账号使用**后付费**方案，你可以添加**预付费**能力以提前购买额度。这些预付费额度让你无需创建新的 Cloud Billing 账号即可使用 Gemini API。

在为现有账号添加**预付费**的设置过程中，系统会显示一个强制性的确认界面，说明你选定的 Cloud Billing 账号将被修改。

系统必须在*你提交预付款之前*修改你的账号状态。因此，在确认修改之后、完成预付费设置之前取消该流程，可能会导致已关联到该 Cloud Billing 账号的项目出现临时服务中断。在确认转换之前，请确保你已准备好完成预付款流程。如果遇到问题，请参阅[取消**预付费**设置后服务中断](https://docs.cloud.google.com/billing/docs/in-product-billing-setup#prepay-issue)。

如果你符合条件并手动从**预付费**周期切换到**后付费**周期，任何剩余的预付费额度余额将自动退还至该预付款所使用的原始付款方式。但是，如果你因其他任何原因关闭 Cloud Billing 账号，则任何剩余的预付费额度将被没收且不予退还。

#### 购买额度

你可以提前手动购买额度，将其充入你的预付费账号额度余额，以备 Gemini API 使用。

要购买额度，请前往 [AI Studio Billing](https://aistudio.google.com/billing) 页面并选择 **Buy credits**。最低购买金额为 $5。你可以预付的最高额度金额为 $5,000。


:::note
注意：预付费用户必须先[购买预付额度](/docs/billing#buy-credits)，然后才能使用任何适用于 Gemini API 的 Google Cloud 额度。一旦你的预付费额度余额处于有效状态，符合条件的 Google Cloud 额度会先于你的预付费额度余额被消耗。当计费账号上的预付费额度余额降为 0 时，Google Cloud 额度将不再被消耗。
:::


#### 自动充值

自动充值是一项可选功能，可在你的预付费额度余额不足时自动充值。这有助于防止服务中断。

你可以在 [AI Studio Billing](https://aistudio.google.com/billing) 页面的 *Available credits* 卡片中设置自动充值并查看自动充值状态。点击 **Setup auto-reload** 或 **Manage auto-reload**，设置你的付款方式、充值金额以及触发充值付款的最低余额。

#### 每月自动扣费上限

每月自动扣费上限面向预付费用户提供，有助于防止频繁自动充值带来意外费用。使用该功能可以为单个计费周期内的自动充值设置最高限额。一旦一个计费周期内的自动充值总额达到该上限，系统会停用自动充值，直至下个月开始。你手动发起的一次性付款不计入该上限。

在启用自动充值的情况下设置每月自动扣费上限：

1. 前往 [AI Studio Billing](https://aistudio.google.com/billing) 页面。
2. 点击 **Manage auto-reload**。
3. 展开 **Monthly Limit** 部分并输入自动充值的每月最高限额。
4. 点击 **Save**。

### 后付费（Postpay）

在后付费计费方案中，你的 Cloud Billing 账号会累积费用，并在月末或当你的费用达到根据账号层级[自动分配的支出上限](/docs/billing#tier-spend-caps)时自动扣款。付款会从关联到你后付费付款账号的付款方式中扣除，你可以在 [AI Studio Billing](https://aistudio.google.com/billing) 页面上管理该付款方式。在 **Billing** 页面上，你可以查看余额、到期日和过往付款，也可以进行付款并管理付款方式。

为新项目[设置结算](/docs/billing#setup-billing)时，如果你符合后付费资格，可以在[结算设置](/docs/billing#setup-billing)对话框中选择预付费或后付费。

将 Cloud Billing 账号切换为后付费计费方案后，所有关联到该计费账号的项目都会切换为后付费方案。你可以按照[迁移到预付费](/docs/billing#migrate-to-prepay)中的步骤将符合条件的账号迁移到预付费。你也可以将项目迁移到使用不同计费方案的计费账号，以更改该项目的收费周期；请访问 Cloud 文档中关于[管理项目结算](https://docs.cloud.google.com/billing/docs/how-to/modify-project)的内容。

你可以在 [Cloud Billing 指南](https://docs.cloud.google.com/billing/docs/how-to/billing-cycle)中进一步了解后付费收费周期。

### 迁移到预付费

Google AI Studio 正在将开发者账号的 Gemini API 使用从后付费计费转为预付费计费。此变更仅适用于 Gemini API；关联到你计费账号的其他 Google Cloud 服务仍保持后付费。

请在你账号通知中的切换日期之前切换到预付费并添加额度，以避免服务中断。仅使用免费层级功能的账号无需采取任何操作。

将现有后付费账号切换为预付费：

1. 前往 [AI Studio Billing](https://aistudio.google.com/billing) 页面。

2. 为你的计费账号选择 **Switch to Prepay**。

3. [购买额度](/docs/billing#buy-credits)（最低 $5）以载入起始余额。


为防止切换后出现服务中断，请配置[自动充值](/docs/billing#auto-reload)，在额度余额不足时自动补充。

## 支出上限

Gemini API 支持在计费账号层级和项目层级设置每月支出上限。这些控制措施旨在保护你的账号免于意外超额费用，并保障整个生态的服务可用性。

*请注意，支出上限不适用于[发票（或离线）](https://docs.cloud.google.com/billing/docs/concepts#billing_account_types)账号。*

### 项目支出上限

实验性功能：该功能处于实验阶段且范围有限。在大约 10 分钟的延迟期间内，你仍可能出现超额使用。

你可以在 AI Studio 中设置自己的[项目级](/docs/api-key#google-cloud-projects)支出上限。如果你在同一计费账号下有多个项目，并希望确保每个项目都能使用足够的累计支出额度，这会很有用。

拥有项目 editor、owner 或 admin [角色](https://docs.cloud.google.com/iam/docs/roles-overview)的账号可以在 AI Studio 的 [Spend](https://aistudio.google.com/spend) 页面中，通过 **Monthly spend cap** > **Edit spend cap** 为每个项目设置支出上限。

有关在 AI Studio 中查看或编辑支出上限及计费信息所需的特定 Google Cloud IAM 权限的详情，请参阅 [AI Studio 故障排查指南](/docs/troubleshoot-ai-studio#iam-permissions)。

如果你[将项目迁移到另一个计费账号](https://docs.cloud.google.com/billing/docs/how-to/modify-project#change_the_billing_account_for_a_project)，你已为该目设置的任何支出上限都会保留，但已累计的支出会为新计费周期重置为 $0。

诸如[批处理模式](/docs/batch-api)补全和智能体会话等长时间运行的任务，可能会产生超出项目支出上限的超额费用。

AI Studio 中的计费数据处理时间可能延迟，最长约 10 分钟。如果在产生更多费用之前计费数据尚未处理完成，你可能出现超出项目上限的超额使用。

### 计费账号层级支出上限

每个[层级](/docs/billing#about-billing)都有每月最高支出限额：

| 使用层级 | 支出上限 |
| :--- | :--- |
| **免费** | 不适用 |
| **Tier 1** | $250 |
| **Tier 2** | $2,000 |
| **Tier 3** | $20,000 - $100,000 |

Gemini API 的每月用量上限在[计费账号](/docs/billing#cloud-billing)层级执行。虽然默认限额已预设，你仍可[提交申请](https://docs.google.com/forms/d/e/1FAIpQLSdiP6BWJyNNN65lnwnlOr-5Kv0MOFp0jLQyqi_ixVCfddqWBw/viewform)以获得不限层级的上限或自定义的更高限额。总支出会汇总到所有启用了 Gemini API 服务的关联项目。当账号累计总额达到层级限额后，关联到该计费账号的所有项目都会暂停服务，直至下一个计费周期开始（每月 1 日）。

#### 评估你计费账号的支出

要评估你的历史每月支出，以判断新的[计费账号层级支出上限](/docs/billing#tier-spend-caps)是否会影响你正在进行的项目，请按以下步骤操作：

1. 在 Google Cloud 控制台中，查看你的 [Cloud Billing 账号报表](https://console.cloud.google.com/billing/reports)页面。

   * 如果你有多个计费账号，请在提示处选择你希望查看费用报表的 Cloud Billing 账号。

2. 报表默认按「Current month」（当前月）的 "Group by Service" 显示。你会在表格的 **Service** 列看到 **Gemini API**，并在 **Usage cost** 列看到总支出。

3. 要查看仅限 Gemini API 用量的细粒度费用，请将 **Group by** 筛选器设置为按 **SKU** 分组，并将 **Services** 筛选器设置为 **Gemini API**。

4. 将 **Time range by usage date** 筛选器调整到你想要的时间范围，以评估某一时间段内的历史支出。


## 处理时间

计费信号与更新并不总是实时发生。

* **额度使用**：用量费用通常会在几分钟内从你的余额中扣除。

* **付款确认**：虽然大多数银行卡付款是即时的，但某些付款方式（如银行转账）可能需要数天才能清算。只有在额度购买被正式确认后，服务才会恢复或升级。

* **层级升级**：在符合条件的预付费额度购买清算（预付费）或满足[升级条件](/docs/billing#about-billing)（后付费）之后，层级升级通常会在 10 分钟内生效。拒付或退款冲正会减少你的预付费合格总额，并可能导致账号回退到较低层级。

* **总费用明细图表**：[Billing](https://aistudio.google.com/billing) 页面和 [Spend](https://aistudio.google.com/spend) 页面上的总费用明细图表最多可能需要 24 小时才能更新。


阅读 Cloud Billing 关于[收费周期](https://docs.cloud.google.com/billing/docs/how-to/billing-cycle#delayed-billing)和[交易](https://docs.cloud.google.com/billing/docs/how-to/view-history#missing-transactions)延迟的指南，以进一步了解可能的计费延迟。

## 退款

**预付费**计费账号不允许退款，切换账号类型的情况除外。

**当预付费账号切换为后付费账号类型时**（在你满足[条件](/docs/billing#about-billing)并[手动升级](/docs/billing#postpay)账号之后），预付费账号会被关闭，任何剩余的预付款额度会自动退还至归档的付款方式。

如果你出于升级后付费之外的任何原因[关闭](https://docs.cloud.google.com/billing/docs/how-to/close-or-reopen-billing-account#close-a-billing-account)预付费账号，任何剩余的预付款额度将被没收。

已购买的额度在 1 年后过期。过期后额度将被没收且无法找回。

**后付费**账号遵循 [Google Cloud 退款政策](https://docs.cloud.google.com/billing/docs/how-to/resolve-issues#request_a_refund)。

## Cloud Billing 账号

Gemini API 使用 [Cloud Billing 账号](https://cloud.google.com/billing/docs/concepts)提供计费服务，你可以[直接在 AI Studio 中设置](/docs/billing#setup-billing)。你可以使用 AI Studio 跟踪支出、了解费用并进行付款。


:::note
注意：新用户可能会在其新的 Google Cloud Billing 账号中获得 [$300 欢迎额度](https://docs.cloud.google.com/billing/docs/in-product-billing-setup#welcome-credits)。如果你的账号是在 **2026 年 3 月 2 日之后**开通的，则不能使用这些额度支付 Gemini API 和 AI Studio 的用量，但可以在 [Google Cloud 控制台](https://console.cloud.google.com/)中将其用于[其他 Google Cloud 产品](https://docs.cloud.google.com/free/docs/free-cloud-features)。
:::


**层级、速率限制和计费账号上限**均由计费账号层级决定。

### 项目与 API key

关联到某个 Cloud Billing 账号的所有[项目](/docs/api-key#google-cloud-projects)都会继承该计费账号的使用层级，以及相关的速率限制和账号上限。如果你[将项目](https://docs.cloud.google.com/billing/docs/how-to/modify-project#change_the_billing_account_for_a_project)从一个计费账号迁移到另一个，其层级以及随之而来的速率限制和账号上限都会切换为新计费账号的层级。

对于预付费账号，向计费账号累计充值的预付费额度总额（手动购买与自动充值之和，减去任何拒付或退款冲正）在付款清算后即计入[层级资格](/docs/billing#about-billing)，即便你尚未消费这些额度。对于后付费账号，针对所有 Google Cloud 产品的累计付款额以及跨所有关联项目距首次成功付款的时间，都会计入该计费账号的[层级资格](/docs/billing#about-billing)。

你可以[取消关联项目](https://docs.cloud.google.com/billing/docs/how-to/modify-project#disable_billing_for_a_project)与其计费账号的绑定，从而回到免费层级。

[API key](/docs/api-key)是在项目内生成的凭据。它们没有独立的计费设置，而是继承项目的层级限额和计费状态。某个项目内所有 key 的累计用量都会计入该项目的支出上限以及计费账号的总支出。

## 常见问题

以下各节提供常见问题的解答。

### 我会为什么付费？

Gemini API 的定价基于以下内容：

- 输入 token 数量
- 输出 token 数量
- 缓存 token 数量
- 缓存 token 的存储时长

有关定价信息，请参阅[定价页面](/docs/pricing)。

### 我在哪里可以查看我的配额？

你可以在 [AI Studio](https://aistudio.google.com/usage) 中查看你的配额和系统限制。

### 如何升级到更高的速率限制层级，或申请更多配额？

当你的账号满足下一[层级要求](/docs/rate-limits#usage-tiers)时，系统会自动授予你更多配额。预付费账号在预付费额度累计购买额达到 $100 或 $1,000 且付款清算后，会在你消费这些额度之前自动升级到 Tier 2 和 Tier 3，无需等待期。如需无限层级或自定义的更高限额，请[提交申请](https://docs.google.com/forms/d/e/1FAIpQLSdiP6BWJyNNN65lnwnlOr-5Kv0MOFp0jLQyqi_ixVCfddqWBw/viewform)。

### 我可以在 EEA（含欧盟）、英国和瑞士免费使用 Gemini API 吗？

可以，我们在[许多地区](/docs/available-regions)提供免费层级和付费层级。

### 如果我为 Gemini API 设置了结算，我的 Google AI Studio 用量会被收费吗？

AI Studio 的用量保持免费，除非用户关联了付费 API key 以访问付费功能。一旦你在 AI Studio 中为付费项目关联了付费 API key，该 key 的 AI Studio 用量就会向你收费。你可以通过使用各自类型所关联的 API key，在付费层级项目与免费层级项目之间按需切换。

### 如果我在免费层级，如何升级到更高层级？

要访问更高层级，你必须在项目上设置结算。在 Google AI Studio 中点击[**设置结算**](/docs/billing#setup-billing)。这会引导你选择或创建 Cloud Billing 账号。如果你被要求使用预付费计费模式，**Set up billing** 流程会引导你完成创建与 Cloud Billing 账号关联的预付费账号。

### 我可以在免费层级使用 1M tokens 吗？

Gemini API 的免费层级因所选模型而异。目前，你可以通过以下方式试用 1M token 上下文窗口：

- 在 Google AI Studio 中
- 使用部分模型的免费方案
- 使用后付费方案

### 升级到更高（付费）层级后，我可以退回免费层级吗？

要降级到免费层级，你可以对希望降级的每个项目[停用结算](https://docs.cloud.google.com/billing/docs/how-to/modify-project#disable_billing_for_a_project)。部分项目可能需要先完成[项目验证](/docs/verification)才能使用免费层级。

### 如何计算我正在使用的 token 数量？

使用 [`countTokens`](/api-reference/tokens/count-tokens) 方法统计 token 数量。有关 tokens 的更多信息，请参阅 [Tokens 指南](/docs/tokens)。

### 如果我通过 AI Studio 注册我的第一个 Cloud Billing 账号，我还能获得 Google Cloud 免费试用吗？

当你注册有史以来的第一个 Cloud Billing 账号时，你的 [Google Cloud 免费试用](https://docs.cloud.google.com/free/docs/free-cloud-features#free-trial)会启动，你将获得 $300 的[欢迎额度](https://docs.cloud.google.com/billing/docs/in-product-billing-setup#welcome-credits)。但这些额度不能用于支付 AI Studio 的用量。你可以使用欢迎额度支付 Google Cloud 内其他符合条件的服务（请注意，一旦这些额度被消耗或在 90 天内过期，任何额外的使用费用将自动计入你已建立的付款方式）。

### 我可以在 Gemini API 中使用 Google Cloud 欢迎额度吗？

不可以，Google Cloud [欢迎额度](https://docs.cloud.google.com/billing/docs/in-product-billing-setup#welcome-credits)或免费试用额度不能用于 Gemini API 或 AI Studio。

如果你在欢迎额度失去适用资格之前已获得该额度，则可以在额度过期（90 天后）之前将剩余额度用于 Gemini API 和 AI Studio。

### Google Cloud 免费试用适用于 Gemini API 用量吗？

不适用。自 2026 年 3 月起，Gemini API 的使用费用被明确排除在 [$300 Google Cloud 免费试用](https://docs.cloud.google.com/free/docs/free-cloud-features#free-trial)计划之外。

### Google Cloud 额度在预付费模式下如何运作？

预付费用户必须先[购买预付额度](/docs/billing#buy-credits)，之后任何符合条件的 Google Cloud 额度才能应用于 Gemini API 用量。一旦你的预付费额度余额处于有效状态，适用于 Gemini API 的 Google Cloud 额度会先于你的预付费额度余额被消耗。当计费账号上的预付费额度余额降为 0 时，Google Cloud 额度将不再被消耗。

并非所有 Google Cloud 额度（例如 [Google Cloud 欢迎额度](/docs/billing#cloud-credits)）都能用于 Gemini API 和 AI Studio。

### 计费是如何处理的？

Gemini API 的计费由 [Cloud Billing](https://cloud.google.com/billing/docs/concepts) 系统处理。请在 [Cloud Billing 文档](https://docs.cloud.google.com/billing/docs/in-product-billing-setup)中了解产品内的 Cloud Billing 设置。

### 失败、被拦截或取消的请求会收费吗？

收费取决于请求如何结束。

| 情形 | 输入 tokens | 输出与思考 tokens |
| :--- | :--- | :--- |
| HTTP 4xx 或 5xx 错误（请求仍计入配额） | 不计费 | 不计费 |
| HTTP 200 且提示词被拦截（`promptFeedback.blockReason`，无候选） | 不计费 | 不计费 |
| HTTP 200 且 `finishReason: SAFETY` | 计费（缓存 tokens 按缓存费率） | 不计费（或仅对更早的流式分块计费） |
| HTTP 200 且带有其他非标准 `finishReason`（非流式或首个流式分块） | 不计费 | 不计费 |
| HTTP 200 且带有其他非标准 `finishReason`（在更早的流式分块之后） | 计费（缓存 tokens 按缓存费率） | 仅对更早流式分块中的 tokens 计费 |
| 在首个分块之前取消流 | 不计费 | 不计费 |
| 在一个或多个分块之后取消流 | 可能计费 | 可能计费，最多计至最后一个已交付的分块 |

除 `STOP`、`MAX_TOKENS`、`CONTINUATION` 或 `SAFETY` 之外的任何 `finishReason` 都适用上表中的非标准情形。示例包括 `PROHIBITED_CONTENT`、`RECITATION`、`MALFORMED_FUNCTION_CALL`、`MALFORMED_RESPONSE` 和 `OTHER`。

对于已停止的流，你需要为截止之前交付的分块中的 `candidatesTokenCount` 和 `thoughtsTokenCount` 付费。你不为最终停止分块中的 tokens 付费。当你为输入 tokens 付费时，`cachedContentTokenCount` 保持缓存输入的费率。


:::note
注意：在输入不计费的 HTTP 200 响应中，API 仍可能填充 `usageMetadata`，包括 `promptTokenCount`。响应中不包含表明输入 tokens 未收费的字段。
:::


### `GetTokens` 会计费吗？

对 `GetTokens` API 的请求不计费，也不计入推理配额。

### 如果我有付费 API 账号，我的 Google AI Studio 数据会如何处理？

有关启用 Cloud 结算时数据如何处理的信息，请参阅[服务条款](/docs/terms#paid-services)（参见 "Paid Services" 下的 "How Google Uses Your Data"）。请注意，只要至少有 1 个 API 项目启用了结算，你的 Google AI Studio 提示词就会按同样的 "Paid Services" 条款处理；你可以在 [Gemini API key 页面](https://aistudio.google.com/api-keys)中验证这一点——如果看到有项目在 "Plan" 下被标记为 "Paid"，即表示满足条件。

### 什么是预付费计费，谁必须使用预付费计费模式？

预付费计费允许 AI Studio 中的 Gemini API 用户预先购买额度。自 2026 年 3 月 23 日起，AI Studio 的新用户可能会被要求使用预付费计费方案。在 AI Studio 的[设置结算](/docs/billing#setup-billing)流程中，界面会引导你完成结算设置，并提示你是否需要预付费。

### 我如何购买预付费额度，是否有最低或最高金额限制？

你可以在 AI Studio Billing 页面[购买额度](/docs/billing#buy-credits)。在购买过程中，界面会显示你所在地区和层级所需的最低预购金额，以及账号中同时可持有的最高金额。

### 我可以配置预付费账号，让它按需自动购买更多额度吗？

可以，我们建议你在 AI Studio Billing 设置中配置[自动充值](/docs/billing#auto-reload)。你需要指定一个「触发」额度余额（例如「当我的余额低于 $30 时」）和一个「充值金额」（例如「添加 $100」）。

### 我可以限制自动充值的扣费金额吗？

可以，预付费用户可以在 **Auto-Reload** 组件中设置[每月自动扣费上限](/docs/billing#monthly-auto-charge-limit)。当一个计费周期内的自动充值总额达到该上限时，系统会停用自动充值，直至下个月。手动购买额度不计入该上限。

### 我可以为未使用的额度申请退款吗？

所有预付费 API 额度在 1 年后过期且不可退款。请阅读[预付费账号的退款政策](/docs/billing#refunds)。

### 我的预付费额度会过期吗？

会，额度在购买日期 12 个月后过期。

### 当我的预付费额度余额降为 0 时会发生什么？

由该 Cloud Billing 预付费账号付款的所有项目中的所有 Gemini API 服务会立即停止，以防止产生更多费用。你的项目不会被自动降级到免费层级。

要在当前付费层级恢复服务，你必须[购买额外额度](/docs/billing#buy-credits)。购买额度后，你应该就能够使用 Gemini API 了。请注意，我们的系统更新以反映你的额度余额可能需要一段[延迟](/docs/billing#processing-times)。

你也可以选择降级到免费层级，对希望降级的项目[停用结算](https://docs.cloud.google.com/billing/docs/how-to/modify-project#disable_billing_for_a_project)。

### 为什么我的预付费额度余额大于 $0，用量却停止了？

你可能已经触及当前层级的[用量上限](/docs/billing#tier-spend-caps)。随着你升入更高层级，用量上限会自动提高。你的 Gemini API 与 AI Studio 用量也可能因[你 Cloud Billing 账号的状态](/docs/billing#missed-payment)而受到影响。

### 为什么我的预付费账号额度余额是负数？

由于我们的计费和系统处理较为复杂，在你用完所有额度后，我们切断用量可能存在[延迟](/docs/billing#processing-times)。这部分超额使用可能在你 AI Studio 计费仪表盘中显示为负的额度余额。如果发生这种情况，你的服务会被暂停，负余额将从你的下一次额度购买中扣除。

为避免 Gemini API 服务暂停，我们建议设置[自动充值](/docs/billing#auto-reload)，在额度余额低于你指定的值时自动购买更多额度。

### 我可以将预付费额度用于其他 Google Cloud 服务（例如 Gemini Enterprise Agent Platform）吗？

不可以，预付费额度严格限定用于 Gemini API 用量。你使用的任何其他 Google Cloud 服务（Compute、Storage、Gemini Enterprise Agent Platform）均按标准 [Cloud 收费周期](https://docs.cloud.google.com/billing/docs/how-to/billing-cycle)计费。

### 我可以从预付费计费切换为后付费计费吗？

不可以，不支持从预付费计费方案切换为后付费计费方案。

### 我可以从后付费计费切换为预付费计费吗？

可以，你可以在 [AI Studio Billing](https://aistudio.google.com/billing) 页面迁移现有的后付费账号。操作说明参见[迁移到预付费](/docs/billing#migrate-to-prepaid)。

### 如果我切换为后付费，我的预付额度会怎样？

当你升级到[后付费](/docs/billing#postpay)时，Cloud Billing 会关闭你的预付费付款账号、关闭[自动充值](/docs/billing#auto-reload)，并自动将任何未使用的预付费额度退还给你（受标准退款处理时间约束）。

### 我在哪里可以查看当前的预付费额度余额和交易历史？

Gemini API 的所有余额管理和交易历史都必须直接在 Google AI Studio Billing 标签页中完成。

### 为什么我看到「The billing account type is inactive or unsupported」？

如果你选择的计费账号类型或计费账号状态不符合 AI Studio 付费层级的资格，[AI Studio Billing 页面](https://aistudio.google.com/billing)上的付款交互可能会被阻止，并替换为「The billing account type is inactive or unsupported」消息。

请检查 [Cloud Console](https://console.cloud.google.com/billing/) 以查看你计费账号的状态。一种不符合资格的类型可能是*免费试用账号*，这种情况下你可以在 AI Studio 中[启用结算](/docs/billing#setup-billing)以获得资格。一种未激活状态可能是*已关闭*，这种情况下你可以[重新开通该账号](https://docs.cloud.google.com/billing/docs/how-to/close-or-reopen-billing-account)。

### 我的 Gemini API 用量费用会显示在 Google Cloud 控制台中吗？

会，Gemini API 的费用，以及由你的 Cloud Billing 账号支付的其他任何 Google Cloud 服务的相关费用，都可以在 [Cloud Billing 控制台](https://console.cloud.google.com/billing)的[费用管理页面](https://docs.cloud.google.com/billing/docs/how-to/split-charging-cycle#cost-reports)中查看。请注意，你只能在 AI Studio 中管理预付费额度余额。

### 为什么我在 Cloud Billing 控制台看不到 Gemini API 用量，而我在 AI Studio Billing 中能看到，还有我的额度消耗？

Google Cloud 和 AI Studio 以不同的时间间隔向 Cloud Billing 上报用量数据。由于我们的计费和系统处理较为复杂，你可能会看到从使用服务到用量与费用在 Cloud Billing 中可查看之间的延迟。通常，你的费用明细会在一天内可用，但有时可能需要超过 24 小时。请在 [Cloud Billing 文档](https://docs.cloud.google.com/billing/docs/how-to/billing-cycle#delayed-billing)中进一步了解延迟计费。

### 如果我使用其他受后付费收费周期约束的 Google Cloud 服务，而我错过了付款会怎样？

其他 Google Cloud 服务错过付款可能会导致你在 AI Studio 中的 Gemini API 访问被暂停，**无论你持有多少预付额度**。AI Studio 的用量由 Google Cloud Billing 账号提供支持，该账号可以同时承载 AI Studio 的预付费计费和其他 Cloud 服务的后付费计费。后付费余额出现问题会中止与该账号绑定的所有服务。如果你的 Cloud Billing 账号因以下问题被标记，你的 Gemini API 用量将被暂停：

* 欠费或逾期未付的余额
* 付款被拒绝
* 无效或已过期的付款方式

要恢复服务，你必须在 Google Cloud Billing 控制台中[解决后付费账号问题](https://docs.cloud.google.com/billing/docs/how-to/resolve-issues#resolving-declined-payments)。问题解决后，你将重新获得对预付的 Gemini API 额度与服务的访问权限。

### 为什么我取消预付费设置后我的项目出现了中断？

**问题：** 你启动了为现有后付费计费账号添加预付费能力的流程，但在完成预付款设置之前关闭了窗口或取消了进程。关联到该计费账号的其他项目失去了对 Gemini API 的访问。

**原因：** 在转换流程中，支持预付费的基础设施会在你接受确认对话框后立即在你的计费账号上创建。如果你没有完成预付款步骤，该配置会停留在无法扣费的状态。由于此状态作用于计费账号层级，它会限制关联到该计费账号、依赖预付费服务的所有项目的访问。

**解决办法：** 由于账号状态已经改变，如果你放弃付款流程，则没有自动方式恢复状态。要为你关联的项目恢复服务，请采取以下任一操作：

* **完成设置：** 返回 Google AI Studio，重新启动结算设置流程，并完成预付款流程。付款处理完成后，预付费计费方案即会激活，服务也会恢复。
* **联系支持：** 如果你不想使用预付费计费方案，并希望将计费账号恢复为后付费，请[联系 Cloud Billing 支持](https://cloud.google.com/support/billing)手动重置你的账号状态。

### 我在哪里可以获得计费方面的帮助？

要获得计费方面的帮助，请参阅[获取 Cloud 计费支持](https://cloud.google.com/support/billing)。
