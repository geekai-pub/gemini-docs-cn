---
title: 自定义域名
description: 在 AI Studio Build 模式中为已发布的 Web 应用购买、连接和管理自定义域名，包含注册、DNS、SSL 与配额说明。
updated: 2026-12-11
---

在 Google AI Studio Build 模式中发布的 Web 应用会获得一个免费的 `ai.studio`
子域名。你也可以在 **Publish** 面板中购买并连接自己的自定义域名，例如
`example.com`。

AI Studio 通过
[Cloud Domains](https://cloud.google.com/domains)注册你的域名，并在你的 Google Cloud 项目中配置
[Cloud DNS](https://cloud.google.com/dns) 的路由。
随后它会为你的
[Cloud Run](https://cloud.google.com/run) 服务创建托管式 SSL 证书。

[在 AI Studio 中打开 Build](https://aistudio.google.com/apps)

## 前提条件

在购买或绑定自定义域名之前，请确认你的项目满足以下三项要求：

1. **付费的 Google Cloud 项目**：自定义域名需要
   [付费的 Google Cloud 项目](/docs/aistudio-deploying#standard-deployment)，
   并绑定生效中的 Cloud Billing 账号。自定义域名不适用于
   [Google Cloud Starter Tier](/docs/aistudio-deploying#about-the-starter-tier)。
   如果你的应用使用 Starter Tier，请在 **Publish** 面板的 **自定义域名**
   卡片上点击 **Upgrade to continue** 以绑定结算账号。
2. **IAM 权限**：你的 Google 账号需要在项目上拥有 **Owner**（`roles/owner`）或
   **Editor**（`roles/editor`）角色。或者，也可以授予 **Cloud
   Domains Admin**（`roles/domains.admin`）、**DNS Administrator**
   （`roles/dns.admin`）和 **Cloud Run Admin**（`roles/run.admin`）。如果
   Cloud Domains、Cloud DNS 和 Cloud Run API 尚未启用，请授予 **Service
   Usage Admin**（`roles/serviceusage.serviceUsageAdmin`）或
   `serviceusage.services.enable` 权限。
3. **可用的域名注册配额**：每个 Google Cloud 项目对生效中的域名注册数量都有一个
   默认上限，具体数值因项目历史而异。如果你达到了项目上限，
   请[申请更多域名配额](/docs/aistudio-custom-domains#request-additional-domains)。

:::note
绑定 Cloud Billing 账号会将 Starter Tier 项目升级为标准
付费 Google Cloud 项目。升级之后，你的账号将不再符合
Google Cloud Starter Tier 的资格。
:::

## 定价与计费

Google 会将自定义域名的费用计入与你的
Google Cloud 项目关联的 Cloud Billing 账号。总费用由年度域名注册价格
和持续的 Cloud DNS 托管费用组成。

| 收费项 | 价格 | 计费方式 |
| :--- | :--- | :--- |
| **域名注册** | 每年 $12.00 起（因顶级域名而异，例如 `.com`、`.net`、`.app` 或 `.cloud`） | 预付 1 年费用。除非取消，否则每年自动续费 |
| **Cloud DNS 托管区域** | 每年 $2.40 起（每个托管区域每月 $0.20），另加[查询用量费用](https://cloud.google.com/dns/pricing) | 按活跃区域数量和 DNS 查询量按月计费 |

:::warning
AI Studio 会在你的 Google Cloud 项目中创建一个 Cloud DNS 托管区域，用于将流量从你的域名路由到 Cloud Run。在自定义域名连接期间，请保持该托管区域完整无损，否则访问者将无法访问你的应用。
域名一旦注册成功即不可退款。
:::

## 购买并连接域名

你可以在首次发布应用时购买新域名，也可以为已发布的应用添加域名。以下小节还涵盖邮箱验证与 SSL 证书签发。

1. 在 [Build 模式](https://aistudio.google.com/apps)中打开你的 Web 应用，然后点击
   右上角的 **Publish**。
2. 启动自定义域名流程：
   * **未发布的应用**：确认你的 Google Cloud 项目和结算账号，
     点击 **Continue**，然后在 **自定义域名** 卡片上点击 **Purchase a domain**。
   * **已发布的应用**：在 **App URL** 旁边点击 **+**（**Add custom domain**），
     然后选择 **Buy a new domain**。如需替换已连接的域名，请打开三点菜单
     **Custom domain options**，然后选择
     **Change custom domain > Purchase a domain**。

3. 在 **Search for a domain** 中输入你想要的域名，然后按 **Enter**
   或点击搜索按钮。AI Studio 会显示可用的域名及其
   年度注册价格。
4. 在你想要的域名旁边点击 **Select**。点击 **Cost breakdown** 可
   查看域名注册费用和 Cloud DNS 基础费用。
5. 勾选确认框，表示你接受
   [Squarespace 服务条款](https://www.squarespace.com/terms-of-service)
   和 [Google Cloud 条款](https://cloud.google.com/terms)（在项目中首次
   购买域名时显示），然后点击 **Continue**。
6. 填写注册人联系信息。输入你的姓名、电子邮箱、电话
   号码（例如 `+1 888 555 0123`）和邮寄地址。你的联系
   信息默认保密，不会出现在公开的 WHOIS 查询中。
7. 点击 **Purchase domain for `<price>`+ /year**（例如 **Purchase
   domain for $14.40+ /year**）。部分 Cloud Run 区域不支持域名
   映射。如有需要，AI Studio 会在将你的服务迁移到受支持
   区域之前询问你。
8. 出现确认横幅后，点击 **Continue**（如果你
   是首次发布，再点击 **Publish your app**）以连接该域名。

### 邮箱验证

购买域名后，你必须在
**15 天**内验证注册人邮箱地址，否则注册商将暂停该域名。请查找来自
`no-reply@squarespace.com`（Cloud Domains 的注册商合作伙伴）的邮件，并点击其中的
验证链接。

验证仍未完成期间，AI Studio 会在 **Publish** 面板中你的域名旁
显示一个警告图标。验证邮件可能需要数分钟才能
送达。如果你找不到该邮件，请点击域名旁的三点菜单
**Custom domain options**，选择 **Manage subscription**，然后从 Google Cloud 控制台
重新发送验证邮件。

### SSL 证书签发

购买完成后，AI Studio 会分三个阶段连接你的域名，进度会显示在
**App URL(s)** 下域名旁的状态指示器中：

1. **Purchasing domain（购买域名）**：在 Cloud Domains 中注册该域名。
2. **Connecting domain to your app（将域名连接到应用）**：创建 Cloud DNS 托管区域、设置
   DNS 记录，并将域名映射到你的 Cloud Run 服务。
3. **Provisioning SSL certificate（签发 SSL 证书）**：签发由 Google 托管的 SSL 证书，
   使你的域名可以处理 HTTPS 流量。

DNS 与 SSL 配置需要 15 到 30 分钟。DNS 变更的传播可能需要更长时间。
在配置完成前，你的应用仍可通过其 `ai.studio` URL 访问。如果域名绑定遇到临时错误，
请点击域名所在行旁的 **Retry**。

## 复用已有域名

你可以在同一个 Google Cloud 项目中连接此前通过 Google AI Studio 购买的任何域名，
无论它是闲置在你的域名组合中，
还是已关联到另一个 AI Studio 应用。

1. 打开目标应用的 **Publish** 面板。
2. 在 **自定义域名** 卡片上选择 **Use a domain bought in AI Studio**
   （或者在已发布应用中点击 **App URL** 旁的 **+**，然后选择 **Use a domain bought in AI
   Studio**）。
3. 从列表中选择该域名。如果它已关联到另一个应用，请确认
   **Move domain** 提示。
4. 点击 **Continue**。然后点击 **Publish your app**（首次发布时）或
   **Finish**（替换域名时）。

AI Studio 会将迁移的域名从原应用上解除绑定，并将流量路由到
新应用。原应用仍可通过其 `ai.studio` URL 访问。

## 管理或取消订阅

要管理已连接的自定义域名，请打开已发布应用的 **Publish** 面板，
然后在 **App URL(s)** 下的域名旁点击三点菜单 **Custom domain options**：

* **Manage subscription（管理订阅）**：在
  [Cloud Domains 控制台](https://console.cloud.google.com/net-services/domains/registrations/list)中打开你的域名注册。
  使用该页面可以编辑联系信息、重新发送验证邮件、
  检查 DNS 设置，或更改年度自动续费设置。
* **Change custom domain（更改自定义域名）**：通过购买新
  域名（**Purchase a domain**）或从项目中挑选其他域名
  （**Use a domain bought in AI Studio**）来替换应用的自定义域名。AI Studio 会询问是保留还是
  取消被替换域名的订阅。
* **Remove custom domain（移除自定义域名）**：解除自定义域名的绑定，让你的应用使用其
  内置的 `ai.studio` URL，然后提示你选择如何处理域名的
  计费：
  * **Cancel domain subscription（取消域名订阅）**：关闭年度自动续费。域名
    仍归你所有，直到当前的 1 年期限结束，之后到期不再
    续费。取消操作不会删除该域名的
    [Cloud DNS 托管区域](https://console.cloud.google.com/net-services/dns/zones)。
    如果要停止每月 $0.20 的费用，且不再复用该域名，请在 Cloud DNS 中删除该托管区域。
  * **Keep domain subscription（保留域名订阅）**：保持年度自动续费开启，并将
    该域名保留在你的项目域名组合中，以便日后将其关联到其他应用。

如果应用已关联自定义域名，取消发布或从
[Apps 页面](https://aistudio.google.com/apps)删除该应用时会显示相同的提示。
你可以在应用被取消发布或删除之前，选择取消或保留域名订阅。

## 申请更多域名

每个 Google Cloud 项目都有一个默认的 **Domain registrations** 配额，具体额度取决于
账号与结算历史。如果你达到了上限，请在
Google Cloud 控制台中申请更高的配额。

[打开域名注册配额页面](https://console.cloud.google.com/iam-admin/quotas?service=domains.googleapis.com&metric=domain-registrations)

提交申请之前，请确认你的项目已绑定生效中的 Cloud Billing
账号。你的 Google 账号还需要 `serviceusage.quotas.update` 或
`cloudquotas.quotas.update` 权限。拥有该权限的预定义角色包括
**Owner**、**Editor**、**Cloud Quotas Admin**（`roles/cloudquotas.admin`）和
**Quota Administrator**（`roles/servicemanagement.quotaAdmin`）。

要申请更高的域名上限：

1. 打开 Google Cloud 控制台中的
   [Domain registrations 配额](https://console.cloud.google.com/iam-admin/quotas?service=domains.googleapis.com&metric=domain-registrations)
   页面。
2. 在控制台顶部的项目选择器中，选择与你的 AI Studio 应用关联的 Google Cloud
   项目。
3. 勾选 **Domain registrations**（位于 **Cloud Domains API** 下）旁边的复选框，
   然后点击 **Edit**（铅笔图标）。如果出现提示，请点击 **Apply for higher
   quota**。
4. 在 **New value** 中输入所需的域名总数，在
   **Request description** 中描述你的使用场景，然后点击 **Done**。
5. 点击 **Next**，如有提示请确认联系信息，然后点击 **Submit
   request**。

较新的 Google Cloud 项目上的申请需要人工审核，耗时 1 到 2
个工作日。审核完成后，Google Cloud 支持团队会给你发送邮件。
你可以在
[Increase Requests 标签页](https://console.cloud.google.com/iam-admin/quotas/qirs)中查看待处理的申请。

在 AI Studio 中从应用移除域名后，该注册仍会保持有效，直到
其已付费的 1 年期限结束。即使选择了 **Cancel domain subscription**，该域名在到期前
仍会计入你的配额上限。如果要更早释放配额，请将
域名转移到其他注册商，并在
[Cloud Domains](https://console.cloud.google.com/net-services/domains/registrations/list)中将其删除。

## 疑难解答

| 现象 | 原因与解决方法 |
| :--- | :--- |
| **域名注册配额超限** | 你的项目已达到生效中的域名注册上限。请使用 **Use a domain bought in AI Studio** 复用现有域名，或[申请更多域名配额](/docs/aistudio-custom-domains#request-additional-domains)。 |
| **警告图标：需要邮箱验证** | 注册人邮箱尚未验证。请打开来自 `no-reply@squarespace.com` 的邮件，或点击 **Custom domain options > Manage subscription** 从 Google Cloud 控制台重新发送验证邮件。 |
| **状态显示 Failed 并带有 `Retry` 按钮** | 域名配置或 DNS 传播超时。请点击域名行旁的 **Retry**。 |
| **应用提示需要迁移到新区域** | Cloud Run 域名映射仅在受支持的区域可用。确认后会重新部署你的应用到受支持的区域。你的 `ai.studio` URL 和自定义域名将继续可用，但底层的 `run.app` 服务 URL 会发生变化。 |

## 限制

* **在 AI Studio 之外注册的域名**：只有在同一个 Google Cloud 项目中通过 Google AI
  Studio 购买的域名，才会出现在 **Use a domain bought
  in AI Studio** 下。我们计划在未来支持从外部注册商转移或连接域名。
* **仅限付费项目上的 Web 应用**：自定义域名适用于在付费 Google Cloud 项目上
  发布的 Web 应用，不适用于 Android 应用或 Starter Tier
  应用。
* **支持的顶级域名与长度**：搜索结果仅包含
  支持私有 WHOIS 保护的顶级域名。域名长度
  最多为 63 个字符。
* **每个应用一个自定义域名**：为应用连接新的自定义域名
  会替换该应用上已关联的任何自定义域名。

## 后续步骤

* 进一步了解
  [在 Google AI Studio 中发布应用](/docs/aistudio-deploying)。
* 查看付费 Google Cloud 项目的[计费](/docs/billing)说明。
* 阅读
  [Google Cloud 配额文档](https://docs.cloud.google.com/docs/quotas/view-manage)，
  了解通用的项目配额管理。
