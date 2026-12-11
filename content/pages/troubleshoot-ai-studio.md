---
title: AI Studio 故障排查
description: 诊断 Google AI Studio 的访问阻止、验证错误、配额与套餐不匹配、响应被阻止及 IAM 权限问题。
updated: 2026-12-11
---

使用本指南诊断 Google AI Studio 中的访问阻止、账户与年龄验证错误、配额或套餐不匹配、被阻止的响应、Build 分享错误以及 Google Cloud IAM 权限问题。关于 Gemini API SDK 或 HTTP 错误码，请参阅 [API 故障排查指南](/docs/troubleshooting)与 [API 错误](/docs/api-errors)。

## 快速症状排查

将你在 Google AI Studio 中看到的错误信息或症状与其原因和修复方法对应起来。

| 症状或错误 | 可能原因 | 解决方法 |
| :--- | :--- | :--- |
| 打开 AI Studio 时被重定向到年龄要求 | Google 账户未满 18 岁或未经验证 | [验证年龄要求](/docs/troubleshoot-ai-studio#age-requirements) |
| 在 AI Studio 上出现 `403 Access Restricted` | 不受支持的地区、VPN/代理路由、服务条款问题或浏览器账户冲突 | [了解 403 Access Restricted 错误](/docs/troubleshoot-ai-studio#understand-403-errors) |
| 共享的 Build 应用 URL 上出现 `403 Access Restricted` | 隐私类浏览器扩展或应用构建损坏 | [修复共享 Build 应用上的 403 错误](/docs/troubleshoot-ai-studio#build-sharing-403) |
| `We are sorry, but you do not have access to Google AI Studio` | Google Workspace 管理员为你的账户禁用了 AI Studio | [解决 Workspace 访问阻止](/docs/troubleshoot-ai-studio#workspace-and-verification) |
| `403`（`FREE_TIER_VERIFICATION_REQUIRED`）或账户验证提示 | 免费层项目或账户需要移动设备验证 | [完成验证或升级到付费层](/docs/troubleshoot-ai-studio#workspace-and-verification) |
| `429` 速率限制、模型缺失或每日配额用尽 | 已达到免费层或 Google AI 套餐限制，或模型需要付费 API 密钥 | [解决配额、套餐与计费问题](/docs/troubleshoot-ai-studio#quota-and-billing) |
| Playground 中的 `No Content` 响应 | 安全设置阻止了响应，或内容违反了服务条款 | [解决 No Content 响应](/docs/troubleshoot-ai-studio#resolve-no-content) |
| `PERMISSION_DENIED`，或 Projects、Keys、Usage、Billing 页面按钮被禁用 | 缺少 Google Cloud IAM 角色或项目权限 | [检查 Google Cloud IAM 权限](/docs/troubleshoot-ai-studio#iam-permissions) |

## 理解 403 Access Restricted 错误

如果在打开 Google AI Studio 时看到 `403 Access Restricted` 错误，说明你的会话未满足某项访问要求：

* **不受支持的地区或 VPN：**确认你位于[受支持的地区](/docs/available-regions)，并关闭任何通过不受支持地区路由流量的 VPN 或代理。
* **服务条款：**确认你的账户已接受并遵守[服务条款](/docs/terms)。
* **多个已登录的 Google 账户：**在隐私或无痕窗口中打开 [Google AI Studio](https://aistudio.google.com/)，并且只登录你打算使用的单一 Google 账户。

### 修复共享 Build 应用上的 403 错误

如果最终用户在打开共享的 [Build 模式](/docs/aistudio-build-mode)应用 URL 时遇到 `403 Access Restricted` 错误，请检查两种原因：

* **浏览器扩展：**Privacy Badger 之类的隐私扩展可能会阻止共享应用的框架。请对 `aistudio.google.com` 禁用该扩展并重新加载。
* **应用代码中的构建错误：**在 Build 模式中，提示智能体修复当前代码的任何构建问题，然后重新分享应用 URL。

## 验证 Google 账户的年龄要求

你必须年满 18 岁才能使用 Google AI Studio。如果你在尝试登录时被 AI Studio 重定向到本节，请确认你的 Google 账户满足年龄要求：

* **检查你的生日：**确认你的[生日设置](https://myaccount.google.com/birthday)中设置的出生日期为 18 岁或以上。
* **验证你的年龄：**在你的 Google 账户上完成[年龄验证](https://accounts.google.com/AccountChooser?faa=1&continue=https://myaccount.google.com/age-verification%3Favl%3D1%26p%3D68)。有关验证选项，请参阅[在 Google 账户上验证你的年龄](https://support.google.com/accounts/answer/10071085)。
* **与证件出生日期一致：**如果你使用身份证件验证年龄，请确认你的[生日](https://myaccount.google.com/birthday)与证件上的日期一致。
* **Google Workspace 账户：**对于 Google Workspace for Education 账户，请联系管理员确认你的账户被标记为 18 岁或以上。详情请参阅[使用 Workspace 账户访问 Google AI Studio](/docs/workspace)。

## 解决 Workspace 与验证阻止

* **Google Workspace 已禁用：**如果你看到 `We are sorry, but you do not have access to Google AI Studio. Please contact your Organization Administrator for access.`，说明你的 Workspace 管理员关闭了 AI Studio 服务。请把 [Google Workspace 访问指南](/docs/workspace)分享给管理员，以便其为你的组织单位或计费组启用 AI Studio。
* **项目或账户验证（`FREE_TIER_VERIFICATION_REQUIRED`）：**部分免费层项目和存在异常活动的账户需要通过二维码进行移动设备验证。请按照[项目与账户验证](/docs/verification)使用 Android 手机或 iPhone 完成验证，或者[设置计费](/docs/billing#setup-billing)以在不验证的情况下使用付费层。

## 解决配额、套餐与计费问题

如果请求因 `429` 配额错误失败、模型不可用，或者你在 AI Studio 中达到每日限额：

* **订阅配额与付费 API 密钥：**[Google AI Pro 与 Ultra 套餐](/docs/google-ai-plans)仅在个人 Google 账户上为 AI Studio 提供每日网页配额。它们不会改变 [Gemini API 用量层级](/docs/billing)，也不涵盖托管智能体或 Workspace 账户。当你达到每日订阅限制或需要使用仅付费可用的模型与智能体时，请关联付费的 [Gemini API 密钥](/docs/api-key)。
* **领取额度需要预付费余额：**在[预付费](/docs/billing#prepay)计费账户中，你的付费额度余额必须保持在 $0 以上，促销性 Google Cloud 额度才会生效。
* **Starter Tier 发布不可用：**Google Cloud Starter Tier 不适用于 Google Workspace 账户、当前或曾经拥有付费 Cloud Billing 账户的账户，或活动历史不足的账户。请关联一个计费账户，并[使用付费 Google Cloud 项目发布](/docs/aistudio-deploying#standard-deployment)。
* **检查服务状态与限制：**查看 [AI Studio 状态页](https://aistudio.google.com/status)了解当前故障，并查阅[速率限制](/docs/rate-limits)了解各模型的用量上限。

## 解决 Google AI Studio 中的 No Content 响应


:::warning
如果响应因任何原因被阻止，Google AI Studio 中会出现 **No Content** 提示。将指针悬停在 **No Content** 上并点击 **Safety** 即可查看详情。
:::


​如果响应是被[安全设置](/docs/safety-settings)阻止的，并且你已经查看了适用于你的用例的[安全风险](/docs/safety-guidance)，请调整[安全设置](/docs/safety-settings#safety-settings-ai-studio)并重试。

如果响应被阻止的原因与安全设置无关，则提示词或响应可能违反了[服务条款](/docs/terms)，或者不受支持。

## 检查 token 用量与限制

当你在 Playground 中打开提示词时，查看提示词栏或 **Text Preview** 按钮中显示的 token 数量，以将当前提示词长度与模型的最大上下文窗口进行比较。详情请参阅 [Token 计数](/docs/tokens)。

## AI Studio 所需的 Google Cloud IAM 权限

Google Cloud 项目的成员需要特定的身份与访问管理（IAM）权限，才能在 Google AI Studio 中执行操作。关于 IAM 身份的背景知识，请参阅 [IAM 主体概览](https://docs.cloud.google.com/iam/docs/principals-overview)。

在关联的 Google Cloud 项目中拥有 **Editor**（`roles/editor`）或 **Owner**（`roles/owner`）角色的用户拥有查看仪表盘和管理 Gemini API 密钥的完整权限。拥有 **Viewer**（`roles/viewer`）角色的用户可以查看仪表盘和 API 密钥，但不能创建、更新或删除它们。

如需细粒度的访问控制，请授予下面列出的确切权限。关于授予角色的说明，请参阅[授予、更改和撤销对资源的访问权限](https://cloud.google.com/iam/docs/granting-changing-revoking-access)。


| AI Studio 功能 | 所需的 IAM 权限 | 其他要求 |
| --- | --- | --- |
| **创建项目** | `resourcemanager.projects.create`（对于 Google Workspace 与 Cloud Identity 账户，作用于组织层级，包含在 `roles/resourcemanager.projectCreator` 中）`serviceusage.services.enable`（作用于新项目，用于启用 Generative Language API） | Google Workspace 与 Cloud Identity 账户还要求在 Admin console 中开启 Google Cloud，并具备兼容的组织政策。请参阅[排查项目创建权限问题](/docs/api-key#project-permission)与[管理员与 Workspace 故障排查](/docs/workspace#admin-troubleshooting)。 |
| **搜索项目**（导入项目） | `resourcemanager.projects.get` |  |
| **重命名项目** | `resourcemanager.projects.update` |  |
| **验证项目** | `resourcemanager.projects.get` `resourcemanager.projects.update` | 适用于免费层项目。请参阅[项目与账户验证](/docs/verification#verify-project)。 |
| **显示配额层级** | 不适用 |  |
| **创建 API 密钥** | 拥有 **搜索项目**权限，并且：`apikeys.keys.create` `serviceusage.services.enable` `iam.serviceAccountApiKeyBindings.create` `iam.serviceAccounts.create` |  |
| **列出 API 密钥** | 拥有 **搜索项目**权限，并且：`apikeys.keys.list` `serviceusage.services.get` | Google Cloud 项目必须已启用 [Generative Language API](https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com)。 |
| **重命名 API 密钥** | `apikeys.keys.update` |  |
| **删除 API 密钥** | `apikeys.keys.delete` |  |
| **用量仪表盘** | 拥有 **搜索项目**权限，并且：`monitoring.timeSeries.list` |  |
| **速率限制仪表盘** | 拥有 **用量仪表盘**权限，并且：`cloudquotas.quotas.get` |  |
| **支出（计费上限）** | `billing.resourceCosts.get`（查看支出）`billing.resourcebudgets.read`（查看上限）`billing.resourcebudgets.write`（设置上限） |  |
| **计费仪表盘** | `billing.accounts.get` |  |
| **查看日志与数据集** | `logging.buckets.list` `logging.buckets.get` `logging.logEntries.list` `logging.logs.list` `logging.views.get` `logging.views.list`（包含在 **Logs Viewer** 中，即 `roles/logging.viewer`） | 同时授予在 AI Studio 中创建和删除数据集的权限。不存在严格只读的数据集权限集。请参阅[日志与数据集](/docs/logs-datasets)。 |
| **导出数据集** | 拥有 **查看日志与数据集**权限，并且：`logging.logEntries.download`（包含在 **Logs View Accessor** 中，即 `roles/logging.viewAccessor`） | 从 AI Studio 导出已存储的数据集时需要此权限。 |
| **启用或禁用日志记录** | `logging.logEntries.create`（包含在 **Logs Writer** 中，即 `roles/logging.logWriter`） | 在 AI Studio 中开启或关闭 Gemini API 请求日志记录时需要此权限。请参阅[数据日志记录与共享](/docs/logs-policy#shared-data)。 |
| **自定义域名** | `roles/owner` 或 `roles/editor`，或以下全部：`roles/domains.admin` `roles/dns.admin` `roles/run.admin` `serviceusage.services.get` 与 `serviceusage.services.enable`（如果 Cloud Domains、Cloud DNS 和 Cloud Run API 尚未启用） | 需要一个有效的 Cloud Billing 账户。请参阅 [Google AI Studio 中的自定义域名](/docs/aistudio-custom-domains)。 |
| **自定义域名配额提升** | `serviceusage.quotas.update` 或 `cloudquotas.quotas.update` | 需要一个有效的 Cloud Billing 账户。请参阅[申请更多域名](/docs/aistudio-custom-domains#request-additional-domains)。 |


### 其他访问检查

除了 Google Cloud IAM 权限之外，AI Studio 还会执行安全与合规检查。如果你不满足以下要求，可能会在 AI Studio 界面或 API 响应中遇到 `PERMISSION_DENIED` 或访问受限错误：

* **安全检查：**你的请求必须通过自动化安全检查。
* **移动设备验证：**部分免费层项目以及存在异常活动的账户必须完成[项目或账户验证](/docs/verification)。
* **服务条款：**你必须接受 Google 服务条款和 [Gemini API 附加服务条款](/docs/terms)。
* **受支持的地区：**你必须位于[受支持的地区](/docs/available-regions)。
* **年龄要求：**你的 Google 账户必须满足[年龄要求](/docs/troubleshoot-ai-studio#age-requirements)（18 岁以上）。
* **信任与安全：**Google Cloud 项目不得因滥用而被标记。
* **Workspace 与组织政策：**对于 Google Workspace 与 Cloud Identity 账户，管理员必须开启 AI Studio 与 Google Cloud。组织政策还必须允许创建项目和启用 Generative Language API。请参阅[管理员与 Workspace 故障排查](/docs/workspace#admin-troubleshooting)。
