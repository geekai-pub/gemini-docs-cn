---
title: 发布应用
description: 从 Build 模式把全栈 Web 应用发布到托管在 Cloud Run 上的可分享 URL，并了解 Starter 层级、自定义域名与安全建议。
updated: 2026-12-11
---

Google AI Studio 让你可以直接从 Build 模式发布全栈 Web 应用。发布应用后，AI Studio 会将其托管在可扩展的托管式 Cloud Run 服务上，并提供一个可分享的 URL。

## 发布选项

当你在 AI Studio Build 模式中发布应用时，所需条件取决于你使用的项目层级：

* [**Google Cloud Starter 层级**](https://docs.cloud.google.com/docs/starter-tier)：
  让符合条件的账号无需设置 Google Cloud 项目或结算账号，即可发布最多 2 个全栈应用。

* **付费 Google Cloud 项目**：要求有一个与你的 AI Studio 账号关联、且已启用 Cloud Billing 的 Google Cloud 项目。


## Starter 层级概览

[Starter 层级](https://docs.cloud.google.com/docs/starter-tier)提供了一条无需设置 Google Cloud 项目或结算账号即可发布应用的途径。符合条件的用户会获得一个由 Google 管理的 Starter 层级项目，并可使用[受支持的 Google Cloud 及 Google 服务](https://docs.cloud.google.com/docs/starter-tier#supported-products)。如果你的应用需要不受支持的服务，请使用标准 Google Cloud 项目，或升级你的 Starter 层级项目。

每个已发布的应用都会作为 Cloud Run 中的一项服务运行。Starter 层级应用在你的项目范围内有以下限制：

* 总共最多发布两个应用。
* 将应用托管在[单个 Cloud Run 区域](https://docs.cloud.google.com/run/docs/locations)中。

### Starter 层级资格

并非所有账号都符合 Google Cloud Starter 层级的资格。如果你的账号存在以下任一情况，可能不具备资格：

* 你使用 Google Workspace 账号登录（包括付费或免费的 Google Workspace、Google Workspace for Education 或 Google for Nonprofits）。
* 你拥有当前有效或曾经使用过的付费 Google Cloud 结算账号。
* 我们尚无法从你的账号活动中获得足够的证据来授予 Starter 层级访问权限。

Google AI Studio 支持团队无法覆盖 Starter 层级的资格判定。如果你的账号不符合资格，请关联结算账号，并[使用付费 Google Cloud 项目发布](/docs/aistudio-deploying#standard-deployment)。

## 使用 Starter 层级发布

在 Build 模式中构建好应用后，使用 Starter 层级发布它：

1. 点击右上角的**发布**。
2. 点击**开始使用**（如果显示），然后确认你的项目并点击**继续**。
3. 点击**使用免费 URL 继续**（如果显示），然后点击**发布你的应用**。

发布完成后，AI Studio 会提供一个公开 URL，任何人都可以在其中打开你的在线应用。


:::note
如果你已经在 Starter 层级上发布了 2 个应用，请先取消发布其中一个，或升级到付费 Google Cloud 项目，然后再发布其他应用。
:::


## AI Studio 的自定义 URL

发布 Web 应用时，Google AI Studio 提供两种自定义 URL 选项：

* **`ai.studio` 子域名**：免费的内置子域名（例如
  `https://your-app-name.ai.studio`），在 Google Cloud Starter 层级和付费 Google Cloud 项目上均可使用。
* **自定义域名**：你自己注册的域名（例如
  `https://example.com`），仅适用于付费 Google Cloud 项目。

以下小节介绍如何配置每种选项，以及如何报告商标问题。

### ai.studio 下的子域名

每个 `ai.studio` 子域名在整个 AI Studio 范围内都是唯一的，按先到先得的原则分配。如果某个名称不可用，请在**发布**面板中选择其他名称。取消发布或删除应用后，其子域名将被释放，任何人都可以认领。

在发布时设置 `ai.studio` 子域名的步骤如下：

1. 在 Google AI Studio 的 **Build** 模式中打开你的应用，并点击右上角的**发布**。
2. 确认你的项目，然后点击**继续**（如果提示）。展开**免费 .ai.studio URL** 并输入你偏好的子域名，或保留建议的 URL。
3. 点击**使用免费 URL 继续**（如果显示），然后点击**发布你的应用**。

要把 `ai.studio` 子域名迁移到另一个应用，请先取消发布或删除当前应用，然后使用该子域名发布新应用。

### 自定义域名

在付费 Google Cloud 项目上，你可以从**发布**面板购买并连接一个域名（例如 `example.com`）。你也可以复用已在 AI Studio 中购买的域名。我们还计划在未来支持迁移已有域名。

AI Studio 会在 Cloud Domains 中注册该域名、配置 Cloud DNS 路由，并创建托管式 SSL 证书。你的应用也会保留其 `ai.studio` 子域名 URL。有关定价、设置步骤、订阅管理和配额申请，请参阅 [Google AI Studio 中的自定义域名](/docs/aistudio-custom-domains)。

### 报告商标或版权问题

自定义子域名必须遵守
[Google 服务条款](https://policies.google.com/terms)。如果发现某个自定义 URL 未经许可使用了商标或受版权保护的名称，请通过
[Google 法律问题排查工具](https://support.google.com/legal/troubleshooter/1114905)进行举报。

## 使用付费 Google Cloud 项目发布

随着应用规模增长，你可能需要超出 Starter 层级的能力，包括[自定义域名](/docs/aistudio-custom-domains)、更高的配额、更多计算资源以及其他 Google Cloud 产品。要使用这些能力，请将你的 Starter 层级项目转换为标准 Google Cloud 项目。

升级会保留你已发布的应用和项目资源。请按照步骤
[创建 Cloud Billing 账号](https://docs.cloud.google.com/billing/docs/how-to/create-billing-account#create-new-billing-account)，
接受 Google Cloud 服务条款，并
[升级为标准的 Google Cloud 项目](https://docs.cloud.google.com/docs/starter-tier#upgrade)。
更多信息请参阅
[付费账号的设置](https://docs.cloud.google.com/billing/docs/in-product-billing-setup#paid-setup)。

要了解更多关于结算层级的信息，请参阅[结算](/docs/billing)。

## 删除你的应用

在 Google AI Studio 中删除应用的步骤如下：

1. 在 Google AI Studio 中打开[应用页面](https://aistudio.google.com/apps)。
2. 将指针悬停在要删除的应用上，然后点击右侧的垃圾桶图标。
3. 确认删除。如果已连接[自定义域名](/docs/aistudio-custom-domains#manage-domain)，请先选择是取消还是保留你的域名订阅。

## 保障已发布应用的安全

从 AI Studio 发布的应用，其安全是一项共同责任。Google 负责管理和保护托管你应用的 Cloud Run 基础设施。你需要负责应用的代码及其依赖项，包括 AI Studio 为你生成的代码和软件包。

安全研究人员会定期在开源软件包中发现新的漏洞。要保护你的应用免受已知漏洞影响，请执行以下操作：

* 定期将应用的依赖项（例如 npm 软件包）更新到包含最新安全修复的版本。
* 更新依赖项后重新发布应用，使应用的在线版本包含这些修复。
* 快速响应有关你的应用或其依赖项的安全通知。

有关你和 Google 之间如何划分责任的更多信息，请参阅
[Google Cloud 上的共享责任与共享命运](https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate)。

## 后续步骤

* 在
  [Google AI Studio 中的自定义域名](/docs/aistudio-custom-domains)中购买并连接你自己的域名。
* 进一步了解
  [Google Cloud Starter 层级](https://docs.cloud.google.com/docs/starter-tier)。
* 阅读 Gemini API 中的[结算](/docs/billing)说明。
* 了解
  [Google Cloud 上的共享责任与共享命运](https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate)。
