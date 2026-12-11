---
title: 项目与账号验证
description: 了解免费层级项目与账号为何需要移动设备验证、如何完成验证，以及如何改为使用付费层级。
updated: 2026-12-11
---

在某些免费层级项目与账号上，Google AI Studio 和 Gemini API 要求进行移动设备验证。此校验有助于防止自动化滥用，并让免费层级能持续面向开发者开放。你只需用手机扫描二维码即可，无需提供电话号码，也无需安装任何应用。

付费层级项目无需进行项目验证。你可以随时[设置结算](/docs/billing#setup-billing)以改用付费层级。

[在 AI Studio 中打开 Projects](https://aistudio.google.com/projects)

## 验证要求

你可能在两种情况下需要完成移动设备验证：

* **项目验证**：在额外创建的项目或不在 Google AI Studio 中创建的项目上使用免费层级时必需。未验证的项目会在 [Projects](https://aistudio.google.com/projects) 中显示 **Verification needed**（需要验证），并返回 `403`（`FREE_TIER_VERIFICATION_REQUIRED`）。
* **账号验证**：当 Google AI Studio 检测到你的 Google 账号存在异常活动时必需。Google AI Studio 会显示「Account verification required to restore access」（需验证账号以恢复访问）消息，并附有 **Verify your account** 链接。

当免费层级项目需要进行验证时，API 会返回一条错误消息，其中包含你项目的验证链接：

```none
Project 123456789012 must be verified before it can use the Gemini API Free tier. Verify the project at https://aistudio.google.com/verify?project=123456789012, or set up billing at https://aistudio.google.com/billing to use the paid tier instead. Learn more at https://ai.google.dev/gemini-api/docs/verification.
```

## 验证免费层级项目

你需要拥有编辑 Google Cloud 项目的权限才能进行验证。请确保你的账号在该项目上具有 **Owner** 或 **Editor** IAM 角色。

1. 打开错误消息中的验证链接（`https://aistudio.google.com/verify?project=PROJECT_NUMBER`），或在 [Projects](https://aistudio.google.com/projects) 页面点击 **Verify project**。
2. 点击 **Verify device**。
3. 用你的 Android 手机或 iPhone 相机扫描二维码，然后按手机上的提示操作。
4. 等待出现「Project verified」（项目已验证）确认，然后重试你的 API 请求，或点击 **Get API key**。


:::note
在同一未验证项目中创建新的 API key 并不能绕过验证。Google 是在 Google Cloud 项目层级实施验证的。
:::


## 免验证使用付费层级

如果你不想使用移动设备验证，可将项目升级到付费层级：

1. 在验证页面或对话框中，或者在 [Projects](https://aistudio.google.com/projects) 或 [API keys](https://aistudio.google.com/api-keys) 中项目旁，点击 **Set up billing**。
2. 为你的项目选择或创建一个有效的 Cloud Billing 账号，并按提示添加[预付费额度](/docs/billing#prepay)。

Google 会按 [Gemini API 价格](/docs/pricing)对付费层级用量计费，或从符合条件的额度中扣除。Google Cloud 免费试用账号在升级之前会一直停留在免费层级。预付费账号还需要有正数的额度余额。

## 验证你的账号

如果 Google AI Studio 因异常活动提示你验证 Google 账号：

1. 在登录受影响 Google 账号的状态下，打开 [aistudio.google.com/verify-account](https://aistudio.google.com/verify-account)。
2. 点击 **Verify device**，并用你的 Android 手机或 iPhone 相机扫描二维码。
3. 按手机上的提示操作，验证成功后点击 **Go to AI Studio**。

如果你不想验证账号，可改为[设置结算](/docs/billing#setup-billing)，并在 Google AI Studio 中使用付费层级的 API key。

## 设备要求

移动设备验证使用 Google reCAPTCHA 在实体手机上检查设备完整性：

* **Android**：一台装有 Google Play 服务且联网的 Android 手机。已 root 的手机或解锁了引导加载程序的手机无法通过验证。
* **iPhone**：一台运行 iOS 16.4 或更高版本、联网且已开启 App Clips 的 iPhone。扫描二维码会打开一个轻量级的 App Clip，无需安装应用。

台式电脑、模拟器和虚拟设备无法完成验证。

## 排查验证问题

使用下表解决 Google AI Studio 中常见的验证提示。

| 错误消息 | 原因 | 解决方法 |
| :--- | :--- | :--- |
| `We couldn't verify this project with your device` | 你的手机达到了跨项目的验证次数上限，或未通过设备安全检查。 | 换用另一台符合条件的手机、稍后重试，或[设置结算](/docs/billing#setup-billing)以使用付费层级。在 iPhone 上，请在 **Settings > Screen Time > Content & Privacy Restrictions > Content Restrictions > App Clips** 中允许 App Clips。 |
| `We couldn't verify your account with this device` | 你的手机达到了近期的验证次数上限，或未通过设备安全检查。 | 换用另一台符合条件的手机、稍后重试，或[设置结算](/docs/billing#setup-billing)并使用付费层级的 API key。在 iPhone 上，请在 **Settings > Screen Time > Content & Privacy Restrictions > Content Restrictions > App Clips** 中允许 App Clips。 |
| `Something went wrong while verifying your device` | 某条网络规则或浏览器扩展插件拦截了 Google reCAPTCHA 脚本。 | 在 `aistudio.google.com` 上允许 `google.com` 和 `gstatic.com`、关闭广告拦截器，或在隐私窗口中重试。 |
| `You need permission to edit this project to verify it` | 你的 Google 账号可以查看该项目，但缺少 `resourcemanager.projects.update` 权限。 | 请项目 **Owner** 或 **Editor** 进行验证。自定义角色需要 `resourcemanager.projects.get` 和 `resourcemanager.projects.update`（参见 [IAM 权限](/docs/troubleshoot-ai-studio#iam-permissions)）。 |
| `Project not found` | 项目编号无效、项目未启用，或你的 Google 账号缺少 `resourcemanager.projects.get` 访问权限。 | 登录拥有该项目访问权限的 Google 账号，或在 [Projects](https://aistudio.google.com/projects) 中选择一个有效项目。 |

## 限制

* 每台移动设备在一个滚动周期内可验证的项目或账号数量有限。
* 验证需要受支持的 Android 手机或 iPhone，不支持短信、语音通话或硬件安全密钥。

## 接下来

* [使用 Gemini API key](/docs/api-key)：为已验证的项目创建并管理 API key。
* [计费](/docs/billing)：将项目升级到付费层级并管理预付费额度。
* [故障排查指南](/docs/troubleshooting)：诊断其他 `403` 与 API 错误。
