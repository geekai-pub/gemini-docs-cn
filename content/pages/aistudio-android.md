---
title: Android 应用
description: 在 Google AI Studio 中用自然语言构建原生 Android 应用，支持浏览器内模拟器、ADB 真机安装与 Play 商店内测发布。
updated: 2026-12-11
---

Google AI Studio 让你通过一句自然语言提示（prompt）构建原生 Android 应用。你只需描述想要的应用，[Antigravity Agent](/docs/aistudio-build-mode#antigravity-agent) 就会生成一个完整的 Kotlin 与 [Jetpack Compose](https://developer.android.com/develop/ui/compose) 项目。在浏览器中，你可以在基于浏览器的 Android 模拟器里预览应用、把它安装到实体设备，并发布以供测试。

Android 应用还支持 [Firebase 集成](/docs/aistudio-android#firebase-integration)，可用 Firebase AI Logic 与 App Check 调用 Gemini 模型、把数据存储在 Cloud Firestore 中，并通过 Firebase Authentication 让用户登录。


:::note
 注意：AI Studio 中的 Android 应用仅在客户端运行。需要服务端运行时的功能，例如 [Google Workspace API](/docs/aistudio-fullstack#workspace)、[密钥管理](/docs/aistudio-fullstack#secrets) 和 [多人协作](/docs/aistudio-fullstack#multiplayer)，只在 Web 应用中提供。
:::


## 快速开始

要开始构建 Android 应用：

1. 使用左侧导航面板，前往 Google AI Studio 中的 [Build mode](https://aistudio.google.com/apps)。
2. 在平台选择器中选择 **Android**。
3. 输入一段描述你想构建的应用的提示词（例如：*"创建一个带本地存储的每日任务追踪器"* 或 *"构建一个使用 AI 根据食材推荐菜谱的应用"*）。
4. 智能体生成项目，并在基于浏览器的 Android 模拟器中启动它。

此后你可以像 Web 体验一样，通过聊天面板不断迭代你的应用。智能体会管理 Android 项目中的所有文件，并把改动同步到整个代码库。

## Firebase 集成

Google AI Studio 集成了 [Firebase](https://firebase.google.com/docs/ai-assistance/ai-studio-integration)，因此你的 Android 应用可以安全地调用 Gemini 模型、持久化数据并验证用户身份，而无需自建服务端后端。当你要求智能体构建需要生成式 AI、数据库或登录的功能时，它可以在你的 Firebase 项目中自动开通并配置以下服务：

- **[Firebase AI Logic](https://firebase.google.com/docs/ai-logic) 与 [Firebase App Check](https://firebase.google.com/docs/ai-logic/app-check)**：直接从 Android 应用调用 Gemini 模型，而无需在 APK 中嵌入原始 API key。AI Studio 会自动配置 App Check，以验证请求确实来自你应用的真实实例：

  -   **测试与分享（debug 构建）**：在基于浏览器的模拟器中预览、通过 USB 安装或分享给测试人员时，使用由 AI Studio 自动管理的 App Check 调试令牌（debug token）。
  -   **发布到 Google Play（release 构建）**：为 Google Play 构建 release 版本时，自动切换到使用预配置站点密钥的 reCAPTCHA Enterprise。

- **Cloud Firestore**：在 NoSQL 云数据库中存储并同步数据，包括自动生成的 Firestore 安全规则（`firestore.rules`）。

- **Firebase Authentication**：添加 "Sign in with Google"（使用 Google 账号登录）流程来验证用户身份。


当你请求上述功能时，可以通过聊天中出现的设置卡片启用 Firebase，也可以随时在 **Settings > Integrations** 下启用。有关项目设置、共享配额以及 App Check 生命周期的详细信息，参见 [Add Firebase to your Google AI Studio app](https://firebase.google.com/docs/ai-assistance/ai-studio-integration)。

## 基于浏览器的 Android 模拟器

Android 模拟器完全在云端运行，并以流式方式传输到你的浏览器。你无需安装 Android SDK、Android Studio 或本地模拟器。

模拟器提供：

- **类 Pixel 设备模拟**：像在真实设备上一样点击、滚动并与应用交互。

- **旋转支持**：在竖屏与横屏方向之间切换。

- **实时预览**：当智能体修改代码时，应用会重新构建，模拟器会自动刷新。


### 模拟器限制

基于浏览器的模拟器并不支持全部硬件功能。以下功能在模拟器中不可用：

- 相机与拍照
- NFC 与蓝牙
- GPS（位置为模拟值）
- Google Play 服务（Google Sign-In、Maps 及其他 Play 服务功能在真机上可用，但在模拟器中不可用）

## 通过 ADB 安装到设备

你可以把构建好的 APK 直接安装到通过 USB 连接到电脑的实体 Android 设备上。此过程使用 [WebUSB](https://developer.chrome.com/docs/capabilities/usb) 通过浏览器与设备通信，无需在本地安装 ADB。

### 前置条件

- 支持 WebUSB 的 Chrome 或 Edge 浏览器。

- 已启用 [开发者选项与 USB 调试](https://developer.android.com/studio/debug/dev-options) 的 Android 设备。

- 一根把设备连接到电脑的 USB 数据线。


### 在设备上安装应用

1. 在预览面板中点击 **Install on Device**。
2. 在浏览器的 USB 设备选择器中选择你的 Android 设备。
3. APK 会被传输并安装到你的设备上。
4. 应用会自动启动。


:::note
注意：首次连接时，你的设备可能会弹出 **"Allow USB debugging"** 提示。你必须接受该提示才能继续。
:::


## 发布到 Play 商店

你可以把 Android 应用发布到 [Google Play Console](https://play.google.com/console) 的内部测试轨道，从而将应用分发给最多 100 名测试人员。

### 前置条件

- 一个 [Google Play 开发者账号](https://play.google.com/console/signup)（需一次性支付 25 美元注册费）。

- 在 Play Console 中填写完整的开发者资料。


### 发布你的应用

1. 在 Google AI Studio 中打开 **Settings > Publish**。

2. 点击 **Publish to Play Store**。

3. 使用你的 Google Play 开发者账号进行身份验证。

4. AI Studio 会对 APK 签名、创建应用商品详情（或上传新版本），并发布到内部测试轨道。

5. 你会收到一个可分享给测试人员的链接。


AI Studio 使用托管的密钥库（keystore）自动管理 APK 签名。你之后可以在 Play Console 中自定义应用商品详情（图标、截图、描述）。


:::note
注意：发布仅限 **内部测试轨道**。正式版发布必须直接在 Google Play Console 中管理。
:::


## 生成的内容

构建 Android 应用时，智能体会生成一个标准的基于 Gradle 的项目，其结构如下：

- **构建配置**：使用 Kotlin DSL 的 `build.gradle.kts` 文件（项目级与应用级）。

- **UI 层**：采用 [Material 3](https://m3.material.io/) 主题的 [Jetpack Compose](https://developer.android.com/develop/ui/compose) 组件。

- **架构**：采用 ViewModel 与数据类的单 Activity 架构。

- **资源**：`AndroidManifest.xml`、drawable、字符串及其他 Android 资源。

- **Firebase 配置**（启用 Firebase 时）：`google-services.json`、`firebase_applet_config.xml` 和 `firestore.rules`。


智能体会自动管理 Gradle 依赖，按需从 Maven 与 Google 仓库添加软件包。

你可以使用预览面板中的 **Code** 标签页查看并编辑生成的代码。若要在 Android Studio 中继续开发，请把项目下载为 **ZIP 文件**。

## 限制

在 AI Studio 中构建 Android 应用存在以下限制：

### 平台限制

- **仅客户端**：Android 应用不包含服务端组件。需要服务端运行时的功能（密钥管理、多人协作、Google Workspace API）不可用。

- **单 Activity 架构**：仅支持单 Activity、单模块项目。

- **仅限 Jetpack Compose**：应用使用 Kotlin 与 Jetpack Compose。不支持 Java 与 XML 布局。

- **不支持 NDK 或原生代码**：不支持 C 与 C++ 代码。

- **不支持 Wear OS 或 Android TV**：仅支持手机与平板形态。


### 导出限制

- **仅 ZIP 下载**：你可以把项目下载为 ZIP 文件。Android 项目暂不支持导出到 GitHub。

## 下一步

- [在 Google AI Studio 中构建应用](/docs/aistudio-build-mode)
- [开发全栈应用](/docs/aistudio-fullstack)（Web）
- 在 [App Gallery](https://aistudio.google.com/apps?source=showcase) 中查看示例。
