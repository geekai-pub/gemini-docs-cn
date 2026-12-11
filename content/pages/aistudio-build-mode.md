---
title: 构建应用概览
description: 了解如何在 Google AI Studio 的 Build 模式中用自然语言快速构建并部署 Web 应用与原生 Android 应用，包括核心功能、限制与常见问题。
updated: 2026-12-11
---

本页介绍如何使用 Google AI Studio 快速构建（即「vibe code」）并部署应用，以体验 Gemini 的最新能力，例如 [Nano Banana](/docs/image-generation) 和 [Live API](/docs/live-api)。Google AI Studio 支持构建带全栈运行时的 **Web 应用**，以及使用 Kotlin 和 Jetpack Compose 的**原生 Android 应用**——这一切都通过自然语言提示完成。

## 快速开始

在 Google AI Studio 的 [Build 模式](https://aistudio.google.com/apps)中开始 vibe coding。你可以通过以下几种方式开始构建：

- **从提示词开始**：在 Build 模式中，使用输入框输入你想要构建内容的描述。选择 AI Chips，即可将图像生成或 Google Maps 数据等特定功能加入提示词。你甚至可以使用语音转文字按钮说出你的需求。

- **「I'm Feeling Lucky」按钮**：如果你需要创意灵感，可以使用「I'm Feeling Lucky」按钮，Gemini 会生成一个包含项目创意的提示词，帮你快速起步。

- **从画廊中 Remix 项目**：从[应用画廊](https://aistudio.google.com/apps?source=showcase)打开一个项目，然后选择 **Copy App**。

- **从 GitHub 导入项目**：在 Build 模式中，从提示词输入框的 **Add files**（+ 图标）菜单中选择 **Import from GitHub**，以导入你现有的代码。


运行提示词后，你会看到所需的代码和文件被生成出来，右侧会出现应用的实时预览。

## 会创建什么？

运行提示词时，AI Studio 会创建一个完整的应用。你可以使用平台选择器选择构建 **Web 应用**或**原生 Android 应用**。

对于 **Web 应用**（默认），AI Studio 会创建一个全栈环境，其中包括：

- **客户端**：一个 Web 前端（默认使用 React）。
- **服务端**：一个 Node.js 运行时，支持安全的 API 调用、数据库连接以及使用 npm 包。

对于 **Android 应用**，AI Studio 会生成一个 Kotlin 和 Jetpack Compose 项目，你可以在基于浏览器的模拟器中预览、将其安装到实体设备上，并发布到 Play Store 进行测试。[进一步了解如何构建 Android 应用](/docs/aistudio-android)。

在右侧预览窗格中选择 **Code** 标签页，即可查看生成的代码。**Antigravity Agent** 会智能地管理整个技术栈中的多个文件，确保变更被正确地传播。

### Antigravity 智能体

**Antigravity Agent** 是 [Google Antigravity](https://antigravity.google) 中的主要 AI 功能，如今其 agent harness 的核心组件正驱动着 Google AI Studio 中的 Build 模式体验。它超越了简单的代码生成：能够维护整个项目的上下文、管理多个文件，并理解复杂指令以构建健壮的全栈应用。

关键能力包括：

- **上下文感知**：维护此前提示词和文件状态的上下文。
- **多文件管理**：处理多个文件之间的依赖关系。
- **经验证的执行**：验证代码更新，以减少幻觉。

## 全栈能力

Google AI Studio 释放了现代 Web 生态的能力，让你构建的不只是客户端原型。

- **服务端运行时与 npm**：使用海量的 npm 包库。智能体会按应用需要自动识别并安装所需的包（例如用于数据可视化或 API 客户端的特定库）。如有需要，你也可以指定要安装的包。

- **密钥管理**：在 **Settings** 菜单中安全地存储 API key 和密钥。它们可在你的服务端代码中访问，从而避免在客户端暴露。

- **多人协作（Multiplayer）**：直接在 AI Studio 内构建实时协作体验。服务端运行时负责管理用户共同交互所需的状态与连接。

- **Firebase Firestore 与 Authentication**：自动置备并配置 Firebase，包括 Firestore 数据库（持久化数据存储）和 Firebase Authentication（登录流程，具体为「使用 Google 登录」）。智能体会处理整个配置过程，甚至会在你的应用中为这些服务编写代码。

- **Google Workspace 集成**：将你的应用连接到 Gmail、Sheets、Docs、Drive、Calendar 等 Google Workspace API。AI Studio 会自动处理所有 OAuth 配置。


[进一步了解全栈应用开发](/docs/aistudio-fullstack)

### Android 应用

你也可以使用 Kotlin 和 Jetpack Compose 构建原生 Android 应用。在基于浏览器的 Android 模拟器中预览应用、在浏览器中通过 ADB 将其安装到实体设备上，并发布到 Play Store 进行内部测试。

AI Studio 还会为 Android 应用集成 [Firebase](https://firebase.google.com/docs/ai-assistance/ai-studio-integration)，自动置备 **Firebase AI Logic** 和 **Firebase App Check**（用于安全地在客户端调用 Gemini API，而无需暴露原始 API key），以及 **Cloud Firestore** 和 **Firebase Authentication**。

[进一步了解如何构建 Android 应用](/docs/aistudio-android)

## 继续构建

Google AI Studio 生成应用的初始代码后，你可以继续对其进行完善：

### 在 Google AI Studio 中构建

- **与 Gemini 迭代**：使用 **Build 模式**中的聊天面板，让 Gemini 进行修改、添加新功能或更改样式。

- **直接编辑代码**：打开预览面板中的 **Code tab** 进行实时编辑。


### 在外部开发

对于更进阶的工作流，你可以同步或导出代码，在你偏好的环境中开发：

- **与 GitHub 同步**：将你的应用连接到一个 GitHub 仓库以启用双向同步。你可以把在 AI Studio 中提示产生的更改直接推送到你的仓库（附带 AI 生成的提交信息），也可以把本地 IDE 或队友所做的更改拉回 AI Studio。随时可在 Settings 的 **GitHub** 标签页中管理同步状态。

- **下载并在本地开发**：将生成的代码导出为 **ZIP 文件**，并导入到你的代码编辑器中。


## 核心功能

Google AI Studio 提供了若干功能，让构建过程更直观、更可视化：

- **创建并迭代全栈应用**：只需一条提示词即可创建全栈应用，并通过聊天或**标注模式（annotation mode）**进行迭代。标注模式允许你高亮应用 UI 的任意部分，并描述你想要的更改。

- **分享并部署应用**：你可以将作品分享给他人以协作或展示。分享时，API 调用会计入你的用量限制；如果使用付费模型，可能会产生费用。当应用准备就绪后，可部署到 Cloud Run。

- **应用画廊**：应用画廊提供了可视化的项目创意库。你可以浏览 Gemini 能实现的效果、即时预览应用，并将它们 remix 成属于你自己的应用。


## 发布或归档应用

应用准备就绪后，你可以发布或导出它：

- **Cloud Run**：将应用发布为可扩缩的服务。[Google Cloud Run](https://cloud.google.com/run) 可能会根据用量计费。进一步了解请参阅[在 Google AI Studio 中发布应用](/docs/aistudio-deploying)。

-   **自定义域名**：在付费 Google Cloud 项目上发布时，可直接从 **Publish** 面板购买并连接你自己的域名。参见 [Google AI Studio 中的自定义域名](/docs/aistudio-custom-domains)。

- **GitHub**：将项目与新的或已有的 GitHub 仓库同步，以管理源代码或与队友协作。


## 限制

本节列出 Google AI Studio 中 Build 模式当前的限制。

### API Key 管理

当你创建使用 Gemini API 的新 Web 应用时，AI Studio 会自动将你的 Gemini API key 配置为应用服务端环境中的密钥。你可以在 **Secrets** 面板中查看和管理该 key。

- **自动配置**：系统会为你设置好 `GEMINI_API_KEY`——无需手动配置即可开始构建。

- **仅限服务端**：API key 会被注入服务端运行时，绝不会包含在客户端代码中。

- **已有应用**：对于 2026 年 5 月 14 日之前构建的应用，下一次你修改应用的 Gemini 功能时，智能体会自动将你的 Gemini API 集成升级为推荐的服务端方案。


#### Android 应用

构建 Android 应用时，AI Studio 使用 [Firebase AI Logic 和 Firebase App Check](/docs/aistudio-android#firebase-integration) 而非原始 API key，因此凭据永远不会被嵌入你的 APK。

### 在 Google AI Studio 之外部署

- **Cloud Run**：当你从 AI Studio 部署到 Cloud Run 时，API key 会被安全地包含在服务端环境中。已部署的应用将使用你的 API key 处理所有用户的 Gemini API 调用。

- **ZIP 下载**：如果你将应用下载为 ZIP 文件拿到别处运行，需要在你自己的托管环境中设置 `GEMINI_API_KEY` 环境变量。由于应用的 Gemini API 调用由服务端代码发起，该 key 不会暴露给最终用户。


### 分享应用时报错

如果你分享了应用，而最终用户在使用分享 URL 时遇到 **403 Access Restricted** 错误，可能是以下原因之一：

- **浏览器扩展**：Privacy Badger 等隐私扩展可能正在拦截该应用。禁用该扩展即可避免此错误。
- **构建问题**：当前代码可能存在一些问题。提示智能体「fix any build issues with the current code」（修复当前代码的构建问题），然后重新分享该 URL。

## 常见问题

### AI Studio 中的 Build 是什么？

AI Studio Build 是一个平台，旨在让你借助 Gemini 从一条简单的提示词出发，得到一个可用于生产、由 AI 驱动的应用。用提示词描述你想构建的内容，Gemini 就会为你生成应用。你还可以浏览我们的画廊，了解 Gemini API 能实现什么，并 remix 应用使其成为你自己的作品。

### Build 如何处理我的 Gemini API key？

当你创建使用 Gemini API 的 Web 应用时，AI Studio 会自动将你的 Gemini API key 设置为服务端密钥。应用的 Gemini API 调用由服务端代码使用该 key 发起，因此它绝不会在浏览器中暴露。你可以在 Settings 的 **Secrets** 面板中查看 API key。对于 Android 应用，AI Studio 使用 [Firebase AI Logic 和 Firebase App Check](/docs/aistudio-android#firebase-integration) 进行安全的客户端调用，而无需在应用二进制中嵌入 API key。

### 分享应用时我的 API key 会暴露吗？

不会。你的 API key 以服务端密钥的形式存储，绝不会包含在客户端代码中。分享应用后，其他用户可以使用它，但无法看到你的 API key。

与他人分享应用时，API 调用会计入你的用量限制。如果使用付费模型，可能会产生费用。如果你的应用可能产生费用，AI Studio 会在配置期间和分享之前向你提示。

### 谁可以看到我的应用？

默认情况下，你的应用是私有的。你可以将应用分享给其他用户，让他们使用。被你分享的用户可以查看应用代码，并出于自己的目的 fork 它。如果你以编辑权限分享应用，其他用户就可以编辑你应用的代码。

### 我可以在 AI Studio 之外运行应用吗？

可以。你可以从 AI Studio 将应用部署到 [Cloud Run](https://cloud.google.com/run)，这会为应用提供一个公开 URL，并在服务端环境中安全地配置好你的 API key。你也可以将应用下载为 ZIP 文件并托管在其他地方，此时需要在托管环境中设置 `GEMINI_API_KEY` 环境变量。由于 Gemini API 调用由服务端代码发起，你的 key 会保持安全。

进一步了解发布选项，请参阅[在 Google AI Studio 中发布应用](/docs/aistudio-deploying)。

### 我可以使用自己的工具在本地开发应用，然后在这里分享吗？

可以。你可以将 AI Studio 应用连接到一个 GitHub 仓库，使用偏好的代码编辑器或 CLI 工具在本地开发，将更改推送到 GitHub，然后通过 Settings 中的 **GitHub** 标签页把这些更新直接拉回 AI Studio。

### 如何在我的应用中使用数据库或其他存储？

AI Studio 应用是运行在 Cloud Run 容器中的标准应用。只要没有防火墙阻止来自动态 IP 范围的访问，你就可以使用任何能通过网络连接的存储方案。

我们正在努力在未来加入对存储的直接支持，届时你将能够直接在 AI Studio 中配置。

### 如何访问麦克风、摄像头和其他 Navigator API？

为确保查看者知晓应用对其摄像头或其他设备的使用，在应用访问这些 [Navigator API](https://developer.mozilla.org/en-US/docs/Web/API/Navigator) 之前，我们需要额外的确认。应用创建者可将这些权限请求添加到应用的 `metadata.json` 文件中。例如：

```json
{
  "name": "My app",
  "requestFramePermissions": [
    "microphone",
    "camera",
    "display-capture",
    "geolocation",
    "bluetooth",
    "clipboard-read",
    "serial",
    "usb"
  ]
}
```

`requestFramePermissions` 支持的取值是标准[策略控制特性](https://github.com/w3c/webappsec-permissions-policy/blob/main/features.md)的一个子集。

### 如何在我的应用中使用 GitHub？

AI Studio 支持与 GitHub 双向同步：

- **导入仓库**：在 Build 模式中，从提示词输入框的 **Add files**（+ 图标）菜单中选择 **Import from GitHub**，以导入现有代码。

- **关联仓库**：在 Settings 中打开 **GitHub** 标签页，从你的应用创建新的 GitHub 仓库，或关联到已有仓库。

- **双向同步**：将 AI Studio 中提示产生的更改直接推送到你的仓库（附带 AI 生成的提交信息），或将外部所做的更改（例如本地 IDE 编辑或队友的 pull request）拉回 AI Studio。

- **解决合并冲突**：如果与 GitHub 同步时出现变更冲突，AI Studio 会提供带并排 diff 查看器的 **Resolve conflicts** 对话框，让你审阅差异，并为每个冲突文件选择保留 AI Studio 版本还是 GitHub 版本。


### 我可以授予其他用户编辑我应用的权限吗？

AI Studio 不支持直接的实时协作编辑。不过，你可以通过将应用关联到共享的 GitHub 仓库与队友协作。队友可以在 GitHub 上推送更改或发起 pull request，你再将这些更新拉取到 AI Studio 中。

### 我的应用为什么因违反政策被标记？

我们有一套自动审核应用的系统，以确保其符合我们的政策。如果我们发现某应用违反政策，该应用将被从 AI Studio 中移除。政策违规包括但不限于：

- 包含恶意软件、网络钓鱼或仿冒内容的应用
- 展示或传播违反儿童性虐待图像政策的内容的应用
- 展示或传播违反骚扰政策的内容的应用
- 展示或传播违反仇恨言论政策的内容的应用
- 展示或传播违反人口贩运政策的内容的应用
- 展示或传播违反色情露骨内容政策的内容的应用
- 展示或传播违反暴力与血腥政策的内容的应用
- 展示或传播违反有害或危险政策的内容的应用

如果你的应用因政策违规被标记，而你认为这是误判，可以提交申诉。反复违反我们的政策可能导致你访问 AI Studio 的权限被终止。

### 作为应用开发者，我有哪些责任？

再次提醒：作为应用的拥有者，你需要对其行为及其处理的所有数据负责。这包括：

- **法律合规与第三方权利：** 确保你的应用遵守所有适用的法律法规，且不侵犯他人的权利，包括知识产权和隐私权。

- **内容监控：** 你的应用使用的其他服务可能适用额外的条款。例如，适用于 Firestore 的 [Google Cloud 服务条款](https://cloud.google.com/terms)要求托管第三方内容的客户发布政策，界定哪些内容被禁止（例如非法内容），并监控此类非法内容的存在。

- **安全实现：** 实现必要的防护措施和审核工具，防止你的应用被滥用。


请留意服务条款中的[使用限制](/docs/terms#use-restrictions)。

### AI Studio 中应用画廊里的应用适用哪些条款？

除另有说明外，使用 AI Studio 应用画廊中展示的应用适用 [Gemini API 附加服务条款](/docs/terms)。

## 接下来

- [开发全栈应用](/docs/aistudio-fullstack)（Web）
- [构建 Android 应用](/docs/aistudio-android)
- 查看[应用画廊](https://aistudio.google.com/apps?source=showcase)中的示例。
