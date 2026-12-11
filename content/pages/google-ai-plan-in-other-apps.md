---
title: 编码智能体中的 Google AI Ultra
description: 如何在符合条件的第三方编程智能体中使用个人 Google AI Ultra 套餐访问 Gemini 4 模型，含 30 天试点规则与故障排查。
updated: 2026-12-11
---

使用你的个人 Google AI Ultra 套餐，在符合条件的第三方编程工具和智能体中访问 Gemini 4 模型。在这段固定的 30 天试点期内（到 2027 年 1 月 9 日为止），Ultra 订阅用户会获得一份额外的每月额度，且对你在 Gemini 应用、Google AI Studio 或 Google Antigravity 中现有的用量限制没有任何影响。


:::cards
- [获取 Google AI Ultra 套餐](#) — 订阅个人 Google AI Ultra 套餐，即可在 30 天试点期内于符合条件的编程智能体中试用 Gemini 4 模型。适用试点配额限制。
:::


[获取 Google AI Ultra](https://ai.dev/ultra)


对于繁重的日常编码，[Google Antigravity](https://antigravity.google/) 仍是你的 Google AI Ultra 套餐的主要归属，它提供我们最高的每周用量限制和最深入的 Gemini 4 集成。在本次试点期间，你会获得一份额外的每月额度，因此可以在符合条件的第三方编程智能体中试用 Gemini 4 模型，而不会动用你的 Google AI 核心限额。

要开始使用，请打开某个符合条件的编程智能体的模型提供商设置，选择 **Google AI Ultra plan**，并连接与你的订阅绑定的个人 Google 账号（`@gmail.com`）。如果连接的个人 Google 账号没有有效的 Google AI Ultra 套餐，系统会提示你先升级再继续。


:::note
符合条件的应用、模型可用性、配额、符合条件的套餐以及未来的试点时长，都可能根据我们的经验而调整。在此期间订阅不会影响试点结束后你的 Google AI Ultra 套餐对 Google 应用的访问权限。
:::


## 符合条件的编程智能体

你可以在以下官方列出的符合条件应用中连接你的个人 Google AI Ultra 套餐：


:::cards
- [Amp](https://ampcode.com) — Amp Frontier
- [fx](https://fx.sh) — Vercel
- [Hermes Agent](https://hermesagent.com) — Nous Research
- [omp](https://stencil.so) — Stencil Labs
- [OpenClaw](https://openclaw.ai) — OpenClaw Foundation
- [OpenCode](https://opencode.ai) — Anomaly
- [Pi](https://pi.dev) — Earendil
:::


:::warning
请只将你的 Google AI Ultra 套餐连接到上面官方列出的符合条件应用。在未列出的应用、非官方插件或代理中使用你的订阅，可能导致永久失去对该功能的访问权限。
:::


:::note
你不需要本次试点就能使用 [T3 Code](https://t3.codes)。T3 Code 通过 [Agent Client Protocol (ACP)](https://antigravity.google/docs/cli/acp/) 运行官方的 [Google Antigravity](https://antigravity.google/) 运行时。请通过 T3 Code 内置的 Antigravity 提供商登录，以使用你的 Google Antigravity 限额。其他允许的 Antigravity 集成请参阅 [Antigravity 常见问题](https://antigravity.google/docs/faq/)。
:::


## 符合条件的套餐

连接符合条件的第三方应用，需要一份个人 Google AI Ultra 订阅，它位于个人 Google 账号（`@gmail.com`）下，并由订阅者本人或支付费用的家庭群组方案管理员直接持有。共享的 Google Family 群组方案在试点期间不符合条件。

| 套餐或账号类型 | 是否符合条件 | 如何获得访问权限 |
| :--- | :--- | :--- |
| Google AI Ultra（个人订阅者或家庭群组方案的付费管理员） | 符合 | 在符合条件应用的模型提供商设置中连接你的个人 Google AI Ultra 套餐。 |
| Google AI Ultra（家庭群组的共享成员） | 不符合 | 只有付费的家庭群组方案管理员符合条件。请连接另一个持有自身 [Google AI Ultra](https://ai.dev/ultra) 套餐的个人 Google 账号（`@gmail.com`），或连接 [Gemini API 密钥](https://aistudio.google.com/apikey)。 |
| Google AI Pro 或 Google AI Plus | 不符合 | 在连接时或通过 Google One 升级到个人 [Google AI Ultra](https://ai.dev/ultra) 套餐，或连接 [Gemini API 密钥](https://aistudio.google.com/apikey)。 |
| 无 Google AI 套餐 | 不符合 | 订阅个人 [Google AI Ultra](https://ai.dev/ultra) 套餐，或连接 [Gemini API 密钥](https://aistudio.google.com/apikey)。 |
| Google Workspace、Education 或 Google AI Ultra for Business | 不符合 | 如需用于工作或商业代码，请连接由 Google Cloud Billing 支持的付费 [Gemini API 密钥](https://aistudio.google.com/apikey)。个人项目请连接使用 [Google AI Ultra](https://ai.dev/ultra) 的个人 Google 账号（`@gmail.com`）。 |


连接符合条件的应用，在这段固定的 30 天试点期内（到 2027 年 1 月 9 日为止）除你的 Google AI Ultra 套餐费用外，Google 不额外收取任何费用。在此期间订阅不会影响试点结束后你的 Google AI Ultra 套餐对 Google 应用（例如 Gemini 应用、Google AI Studio 或 Google Antigravity）的访问权限。符合条件的应用可能会就其可选的云端托管、工具或功能单独收费。


:::note
如果你的 Google 账号既是 Google Family 方案的非付费成员，又持有自己的 Google AI Ultra 订阅，连接仍可能在同意环节被阻止。此时请改为连接 [Gemini API 密钥](https://aistudio.google.com/apikey)，或连接一个未接受共享家庭方案的个人 Google 账号。
:::


## 连接符合条件的应用

1. 在符合条件的编程智能体的模型提供商设置中，选择 **Google AI Ultra plan**（某些 CLI 菜单会显示 **Sign in with Google (AI Ultra)** 或 **Continue with Google**）。
2. 在系统浏览器中选择与你的 Google AI Ultra 套餐绑定的个人 Google 账号（`@gmail.com`）。
3. 确认同意屏幕中显示的是该符合条件应用的名称和徽标，然后选择 **Connect**，以授予仅用于推理的访问权限，让你套餐上的 Gemini 模型可用于推理。
4. 返回应用，在 **Google AI Ultra plan** 下选择某个 Gemini 4 模型。


:::note
使用远程 SSH 机器、云端开发机或容器？Google 会将每个连接会话绑定到你启动设置时所在的机器。把保存的凭据文件复制到另一台机器是无效的。请在远程机器上运行连接命令，并通过 SSH 转发回调端口（`ssh -L <port>:127.0.0.1:<port> user@remote-host`），或在本地打开打印出的链接，再把最终的 `http://127.0.0.1:...` 回调 URL 粘贴到远程终端中。
:::


## 权限与数据处理

建立连接会授予符合条件的应用仅用于推理的权限，以便在你的 Google AI Ultra 套餐上运行 Gemini 模型请求。该连接不会授予对你的 Gmail、Google Drive、Google Chat、Gemini 应用对话、Cloud Billing 或 Gemini API 密钥的访问权限。

| 与应用共享 | 绝不与应用共享 |
| :--- | :--- |
| **基本账号资料**（姓名、电子邮件地址以及个人头像，在被请求时提供），以便应用显示连接的是哪个 Google 账号。 | **你的 Gemini 对话与偏好设置**（位于 [gemini.google.com](https://gemini.google.com)、Gemini 移动应用或 Google 任何其他官方 Gemini 产品中）。 |
| **仅用于推理的 Gemini 套餐权限**，用于在你的设备上运行你在该应用中发起的 Gemini 模型请求。 | **你的 Google Workspace 或 Cloud 数据**（Gmail、Google Drive、Google Chat、Docs、Photos 或 Google Cloud Billing）以及**你的 Google 密码或 Gemini API 密钥**。 |

* **数据条款**：在符合条件的第三方应用中使用 Google AI Ultra 套餐发起的请求，遵循 [Gemini API 未付费服务附加服务条款](/docs/terms#unpaid-services)。提示词、代码上下文、工具调用和响应可能会被记录，并用于改进和开发 Google 产品与模型。
* **商业数据治理**：不要使用个人 Google AI Ultra 套餐发送机密或受监管的企业代码。请改为连接由 Google Cloud Billing 支持的付费 [Gemini API 密钥](https://aistudio.google.com/apikey)，并遵循[付费服务条款](/docs/terms#paid-services)。
* **应用隐私**：本地编程工具会在你的计算机上读取文件并运行命令，这受应用开发者自身的服务条款和隐私政策约束。请只连接你信任的应用。

## 试点配额限制如何运作

* **Google Antigravity 仍是你的主要编码场所**：[Google Antigravity](https://antigravity.google/) 仍是在你的 Google AI Ultra 套餐上进行繁重日常编码的主要场所，它提供我们最高的每周用量限制和最深入的 Gemini 4 集成。
* **为符合条件应用增加的每月额度**：在这段固定的 30 天试点期内（到 2027 年 1 月 9 日为止），Ultra 订阅用户会获得一份额外的每月额度，用于在符合条件的应用中试用 Gemini 4 模型，且对 Gemini 应用（[gemini.google.com](https://gemini.google.com)）、Google AI Studio 或 Google Antigravity 中现有的用量限制没有任何影响。
* **所有符合条件的应用与模型共享一个池**：所有可用模型以及已连接的符合条件应用，都从同一份每月的第三方配额额度中支取。
* **在达到配额之后或试点结束之后继续使用**：如果你达到了每月额度，或在试点结束后仍想继续使用第三方应用，可随时连接 [Gemini API 密钥](https://aistudio.google.com/apikey)。你还可以领取[个人 Google AI Ultra 订阅中包含的每月 API 额度](/docs/google-ai-plans#claim-api-credits)。在试点期间及之后，你的 Google AI Ultra 套餐对 Google 应用（包括 [Google Antigravity](https://antigravity.google/)、Gemini 应用和 Google AI Studio）的访问权限都不受影响。

连接你的 Google AI Ultra 套餐后，即可使用针对智能体工作流不同阶段量身定制的 Gemini 模型：

| 可用模型 | 模型 ID | 最适合 |
| :--- | :--- | :--- |
| [Gemini 4 Neon](/docs/models/gemini-4-neon) | `gemini-4-neon` | 深度推理，并在软件工程、知识工作和科学领域快速端到端完成任务。 |
| [Gemini 4 Carbon](/docs/models/gemini-4-carbon) | `gemini-4-carbon` | 能力最强的推理模型，适用于最困难的长周期项目、深度调试和复杂研究。 |
| [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen) | `gemini-4-hydrogen` | 为日常交互式编码和智能体工作流提供速度与效率。 |
| [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite) | `gemini-flash-lite-latest`、`gemini-3.5-flash-lite` | 低延迟、高吞吐性能，适用于快速搜索和轻量后台任务。 |

所有可用模型共享你的每月第三方配额额度，而更大的推理模型消耗得更快。切换任务时请开启新会话，日常事务请使用 Gemini 4 Hydrogen 或 Gemini 3.5 Flash-Lite，以延长配额的可用时长。


:::note
在符合条件的应用中连接 Google AI Ultra 套餐，不支持 Google 搜索接地（`google_search`）、服务端 Deep Research、File Search、图像生成或文本转语音（TTS）。使用这些功能的请求会返回 `400`、`403` 或配额为零的 `429` 错误。如需使用它们，请连接 [Gemini API 密钥](https://aistudio.google.com/apikey)。
:::


## 断开应用连接

* **仅在此设备上退出登录**：在应用设置的 **Google AI Ultra plan** 下选择 **Sign out on this device**，仅从该计算机上移除凭据。
* **在所有位置断开连接**：在应用设置中选择 **Disconnect Google Account**，或打开 [Google 账号 > 第三方应用与服务](https://myaccount.google.com/connections)，选择该应用，然后选择 **Delete all connections you have with [App Name]**。断开连接会立即阻断该应用后续的 Gemini 请求。删除本地或应用持有的历史记录请使用应用自身的设置。

## 故障排查

* **账号不符合条件（设置过程中被阻止或出现 `403`）**：确认你连接的是持有有效 Google AI Ultra 套餐的个人 Google 账号（`@gmail.com`）（个人订阅者或家庭群组方案的付费管理员，而非家庭群组的共享成员）。既是家庭方案非付费成员、又持有自身 Google AI Ultra 订阅的账号，仍可能被阻止。否则，请在 [Google AI 套餐](https://ai.dev/ultra)处订阅或升级，或在应用中连接 **Gemini API 密钥**。
* **已达每月配额额度（`429`）**：所有可用模型与已连接的符合条件应用共享同一份每月第三方配额额度，因此切换模型不会重置该限制。可随时连接 [Gemini API 密钥](https://aistudio.google.com/apikey)以继续使用，并领取[个人 Google AI Ultra 订阅中包含的每月 API 额度](/docs/google-ai-plans#claim-api-credits)。你在 [Google Antigravity](https://antigravity.google/) 中的完整每周用量限制不受影响。
* **短暂的速率限制暂停（`429`）**：即使你还有每月配额额度，高频的工具调用循环也可能触及每分钟的突发限制。请等待 15 到 60 秒，应用会自动重试。
* **不支持的功能错误（`400`、`403` 或配额为零的 `429`）**：在符合条件的应用中连接 Google AI Ultra 套餐，不支持 Google 搜索接地（`google_search`）、服务端 Deep Research、File Search、图像生成或文本转语音（TTS）等功能。请停用不支持的功能，或连接 [Gemini API 密钥](https://aistudio.google.com/apikey)。
* **系统要求重新连接（`invalid_grant` 或 `invalid_dpop_proof`）**：Google 要求每 7 天重新连接一次以续期访问权限。如果更早被提示，请在运行该应用的机器上执行连接流程，而不要在机器之间复制凭据文件，并确认你的计算机或虚拟机通过 NTP 自动同步时钟。
* **模型不受支持（`400`）**：应用请求的模型在你的 Google AI Ultra 套餐于符合条件应用中的可用范围内不存在。请在应用的模型选择器中选择本页列出的某个可用模型。如果应用没有提供这些模型，请将应用更新到最新版本。
* **"User location is not supported"（`400`）**：请查看[可用区域](/docs/available-regions)，并关闭通过不受支持区域路由流量的 VPN 或代理。

## 与 Google Antigravity 的关系

你的 Google AI Ultra 套餐支持两种互不共享凭据或配额的编码界面：

* **Google Antigravity（主要归属）**：你在 Google AI Ultra 上的核心智能体编码环境，提供我们最高的每周用量限制，并在 Antigravity 自身的应用与官方集成（例如受支持编辑器中的 [Agent Client Protocol (ACP)](https://antigravity.google/docs/cli/acp/)、[T3 Code](https://t3.codes) 之类的应用，或 CLI 无头模式）中提供最深入的 Gemini 4 集成。
* **符合条件的第三方编程智能体（30 天试点，到 2027 年 1 月 9 日为止）**：一份通过 Google AI Studio 管理的额外每月额度，用于在这段固定的 30 天试点期内，在七个官方列出的符合条件应用中试用 Gemini 4 模型。连接符合条件的应用会使用其自身的授权和 token，对你在 Google Antigravity 的限额、以及试点结束后 Google AI Ultra 套餐对 Google 应用的访问权限都没有任何影响。

**请将两种连接保持独立**：通过符合条件应用内置的 **Google AI Ultra plan** 选项连接你的 Google AI Ultra 套餐是官方支持的，并且独立于 Google Antigravity。在官方 Antigravity 运行时之外复用 Google Antigravity 登录、OAuth token，或使用非官方插件、代理，即使是在符合条件的应用内，也违反 [Google Antigravity 附加服务条款](https://antigravity.google/terms)。这样做可能导致你的 Antigravity 访问权限被暂停。

**如何确认你使用的是官方连接**：连接时查看浏览器中 Google 的同意屏幕。官方连接显示的是该符合条件应用的名称和徽标（例如 OpenCode 或 Hermes Agent），而绝不会是 Antigravity 的。有关允许的 Antigravity 集成以及暂停申诉，请参阅 [Antigravity 常见问题](https://antigravity.google/docs/faq/)。

## 常见问题

关于在符合条件的编程智能体中连接个人 Google AI Ultra 套餐的常见问题。

### 我可以在其他编程工具或非官方插件中使用我的 Google AI Ultra 套餐吗？

不可以。请只将你的 Google AI Ultra 套餐连接到本页官方列出的符合条件应用（Amp、来自 Vercel 的 fx、Hermes Agent、omp、OpenClaw、OpenCode 和 Pi）。使用未列出的应用、非官方插件或代理违反我们的服务条款，可能导致永久失去对该功能的访问权限。对于任何其他编程工具，请连接 [Gemini API 密钥](https://aistudio.google.com/apikey)。

像 [T3 Code](https://t3.codes) 这样的工具不需要本次试点。它们通过 [Agent Client Protocol (ACP)](https://antigravity.google/docs/cli/acp/) 运行官方的 [Google Antigravity](https://antigravity.google/) 运行时。请通过它们内置的 Antigravity 集成登录，以使用你的 Google Antigravity 限额。

请移除任何在官方 Antigravity 运行时之外复用 Antigravity OAuth token 的非官方插件、代理或 token 桥接，并退出这些未经授权的集成。

### 本次试点持续多久，之后会新增更多应用吗？

这是一段固定的 30 天试点，将于 2027 年 1 月 9 日结束，起初包含 Amp、来自 Vercel 的 fx、Hermes Agent、omp、OpenClaw、OpenCode 和 Pi。符合条件的应用、模型可用性、配额、符合条件的套餐以及未来的试点时长，都可能根据我们的经验而调整。

在此期间订阅 Google AI Ultra 不会影响试点结束后你的 Google AI Ultra 套餐对 Google 应用（包括 Gemini 应用、Google AI Studio 和 Google Antigravity）的访问权限。如要在其他工具中使用 Gemini 模型，或在试点结束后继续在第三方应用中使用，请连接 [Gemini API 密钥](https://aistudio.google.com/apikey)。你还可以领取[个人 Google AI Ultra 订阅中包含的每月 API 额度](/docs/google-ai-plans#claim-api-credits)。

### 我可以使用 Google AI Pro 或其他 Google One 套餐吗？

不可以。本次试点仅面向个人 Google AI Ultra 订阅者。使用任何套餐的开发者都可以通过 [Gemini API 密钥](https://aistudio.google.com/apikey)在第三方工具中使用 Gemini 模型。

### 为什么 Google AI Ultra 家庭群组成员无法连接？

在本次试点期间，共享的 Google Family 方案不符合条件。只有个人订阅者，或持有个人 Google 账号（`@gmail.com`）的付费家庭群组方案管理员，才能连接符合条件的应用。

如果你的 Google 账号既是 Google Family 方案的非付费成员，又持有自己的 Google AI Ultra 订阅，连接仍可能在同意环节被阻止。这种情况下，请连接 [Gemini API 密钥](https://aistudio.google.com/apikey)，或连接一个未接受共享家庭方案的个人 Google 账号。

### 我可以使用 Google Workspace、Education 或 Google AI Ultra for Business 账号吗？

不可以。本次试点支持持有 Google AI Ultra 的个人 Google 账号（`@gmail.com`）。如需用于工作或商业代码，请连接由 Google Cloud Billing 支持的付费 [Gemini API 密钥](https://aistudio.google.com/apikey)，并遵循[付费服务条款](/docs/terms#paid-services)。个人项目请连接使用 [Google AI Ultra](https://ai.dev/ultra) 的个人 Google 账号（`@gmail.com`）。

### 有哪些年龄和地区要求？

要连接符合条件的应用，你的个人 Google 账号必须满足 [Google AI Studio 访问要求](/docs/troubleshoot-ai-studio#other-access-checks)：

* **年龄验证（18 岁以上）**：你必须年满 18 岁，且 Google 账号上的年龄已完成验证（包括在欧盟/欧洲经济区和英国）。请参阅[验证年龄要求](/docs/troubleshoot-ai-studio#age-requirements)。
* **受支持的地区**：你必须位于同时支持 Google AI Ultra 和 Gemini API 的国家或地区。请查看[可用区域](/docs/available-regions)，并关闭通过不受支持区域路由流量的 VPN 或代理。

### 第三方用量会占用我的 Gemini 应用、Google AI Studio 或 Google Antigravity 限额吗？

不会。符合条件的第三方应用中的用量从一份额外的每月额度中支取，该额度在 Amp、来自 Vercel 的 fx、Hermes Agent、omp、OpenClaw、OpenCode 和 Pi 之间共享。在符合条件的应用中触及限制，对你在 Gemini 应用、Google AI Studio 或 Google Antigravity 中现有的用量限制没有任何影响。

### 我在哪里可以查看剩余配额？

用量计量器即将推出。所有可用模型与已连接的符合条件应用共享同一份每月第三方配额额度。如果你的额度用完了，可随时连接 [Gemini API 密钥](https://aistudio.google.com/apikey)以继续使用。你还可以领取[个人 Google AI Ultra 订阅中包含的每月 API 额度](/docs/google-ai-plans#claim-api-credits)。你在 [Google Antigravity](https://antigravity.google/) 中的完整每周用量限制不受影响。

### 本次试点有等待名单吗？

没有。符合条件的个人 Google AI Ultra 订阅者可以立即连接 Amp、来自 Vercel 的 fx、Hermes Agent、omp、OpenClaw、OpenCode 或 Pi。

### 连接符合条件的应用需要额外付费吗？

在这段固定的 30 天试点期内（到 2027 年 1 月 9 日为止），Google 除你的 Google AI Ultra 套餐费用外不收取任何额外费用，且在此期间订阅不会影响试点结束后你的 Google AI Ultra 套餐对 Google 应用的访问权限。符合条件的应用不会因连接你的套餐而收费，但可能会就其自身可选的云端托管或付费功能单独计费。

## 后续步骤

* [Google AI 套餐](/docs/google-ai-plans)：比较各套餐权益，并在 Google AI Studio 中领取你的每月 API 额度。
* [使用 Gemini API 密钥](/docs/api-key)：为商业用途或按量付费使用配置 API 密钥。
