---
title: 全栈 Web 应用
description: Google AI Studio 现已支持全栈开发：借助服务端运行时管理密钥、连接外部 API，并构建实时多人协作体验。
updated: 2026-12-11
---

Google AI Studio 现已支持全栈开发，让你构建的应用不再局限于客户端原型。借助服务端运行时，你可以管理密钥、连接外部 API，并打造实时多人协作体验。

## 服务端运行时

Google AI Studio 应用现在可以包含服务端组件（Node.js）。这让你能够：

- **执行服务端逻辑**：运行不应暴露给客户端的代码。

- **访问 npm 包**：[Antigravity Agent](https://antigravity.google/docs/agent) 可以安装并使用庞大的 npm 生态中的包。

- **处理密钥**：安全地使用 API key 和凭据。


### 使用 npm 包

你无需手动运行 `npm install`。只要让 Agent 添加需要某个包的功能，它就会自行处理安装与导入。

**示例**：>「使用 `axios` 从外部 API 获取数据。」

## 安全管理密钥

借助服务端代码与密钥管理，你现在可以构建与真实世界交互的应用。

### Gemini API 密钥

当你创建一个使用 Gemini API 的新应用时，AI Studio 会自动将你的 `GEMINI_API_KEY` 配置为服务端密钥——无需任何手动设置。你可以在设置中的 **Secrets** 面板查看该密钥。应用的 Gemini API 调用通过服务端代码使用该密钥发起，因此它绝不会暴露在浏览器中。

### 第三方 API 密钥

对于其他服务，你可以手动添加 API key：

- **第三方 API**：连接 Stripe、SendGrid 或自定义 REST API 等服务。

- **数据库**：连接外部数据库（例如通过 Supabase、Firebase 或 MongoDB Atlas），以在会话之外持久化数据。


构建真实应用时，你经常需要连接要求 API key 的第三方服务（如 Twilio、Slack 或数据库）。你可以按以下步骤手动添加密钥：

1. **添加密钥**：前往 Google AI Studio 的 **Settings** 菜单，找到 Secrets 部分。

2. **保存密钥**：在这里添加你的 API key 或密钥 token。

3. **在代码中访问**：Agent 可以编写安全访问这些密钥的服务端代码（通常通过环境变量），确保它们绝不会暴露给客户端浏览器。


需要时，只要出现新的密钥需求，或在项目的环境变量中检测到新密钥，Agent 还会在聊天中显示一张卡片，提示你添加密钥。

### 用于数据库与身份验证的 Firebase 集成

Google AI Studio 现在可以通过 [Firebase 集成](https://firebase.google.com/docs/ai-assistance/ai-studio-integration)，轻松为你的应用添加数据库或身份验证。Antigravity Agent 可以自动为你开通并配置以下服务：

- **Firestore 数据库**：一个灵活、可扩展的 NoSQL 云数据库，可为客户端与服务端开发存储并同步数据。

- **Firebase Authentication**：让用户通过「使用 Google 登录」流程安全地登录你的应用。


只需让 Agent「为我的应用添加数据库」或「设置 Google 登录」，它就会为你完成必要的配置与代码生成。构建 [Android 应用](/docs/aistudio-android#firebase-integration)时，Firebase 集成还会开通 **Firebase AI Logic** 和 **Firebase App Check**，以便安全地发起客户端 Gemini API 调用。

Firebase 让你可以免费起步，并在你准备好获取更多配额或使用付费功能时，随时选择升级到付费账号扩容。

## Google Workspace API

Google AI Studio 让你构建可连接 Google Workspace API 的应用，这样你的用户就能在自己的应用中使用真实数据：电子邮件、电子表格、文档、日历活动等。你不再需要创建 Google Cloud 项目、配置 OAuth 或手动管理 API。

### 工作原理

你可以通过两种方式添加 Workspace 集成：

- **在聊天面板中描述**：只需在底部的聊天面板中告诉 Agent 你想要什么。例如，*「构建一个报销记录工具，把收据记录到我的 Google Sheets」* 或 *「创建一个仪表盘，汇总我未读的 Gmail 邮件。」*
- **从集成面板中选择**：打开 Build 模式右侧边栏中的 **Integrations** 面板，启用你想连接的 Workspace 应用。

当你添加某个 Workspace 应用时，AI Studio 会自动：

1. 为你的应用接通所需的 Google API。
2. 生成调用该 API 的服务端代码。
3. 添加安全的「使用 Google 登录」流程，让你应用的最终用户可以授权访问自己的数据。

### 支持的应用

以下 Google Workspace 应用可供使用：

| 应用 | 可以构建什么 |
| --- | --- |
| Google Calendar | 读取、创建和管理活动与日历 |
| Google Chat | 读取会话与群组空间并与之交互 |
| Google Docs | 创建、读取、更新和格式化文档 |
| Google Drive | 整理、搜索和管理文件与文件夹 |
| Google Forms | 创建问卷、更新问题并获取回复 |
| Gmail | 读取、发送和管理邮件内容 |
| Google Keep | 管理便签、清单和附件 |
| Google Meet | 安排和管理视频通话 |
| Contacts | 同步和管理联系人 |
| Google Sheets | 读取、写入和格式化电子表格数据 |
| Google Slides | 创建和修改演示文稿 |
| Google Tasks | 创建、管理和整理任务 |

### 身份验证与权限

作为构建者，你无需配置 OAuth 客户端、管理凭据或创建 Google Cloud 项目。AI Studio 会为你处理这一切。

集成了 Workspace API 的应用使用「使用 Google 登录」对最终用户进行身份验证。当用户打开你的应用时，系统会提示其登录并授予应用所需的特定权限（例如对其日历的只读访问权，或编辑电子表格的权限）。你的应用只会访问当前使用者的数据。每位用户授权访问的都是自己的账号。

### 示例提示词

以下是上手 Workspace 集成的几个想法：

- *「构建一个读取我的 Google Calendar、并为每个会议在 Gmail 中起草准备邮件的应用。」*

- *「创建一个工具，接收一份 Google Docs 文档，并在 Google Slides 中生成 5 页的摘要演示文稿。」*

- *「做一个报销记录工具：我上传收据，Gemini 提取其中的细节，然后在我的 Google Sheets 中记录一行新数据。」*


### 设置 OAuth

密钥管理的一个关键用例是设置 OAuth，以连接其他网站或应用。当你的提示词包含关于连接需要 OAuth 身份验证的第三方应用的说明时，Agent 会给出为该应用设置 OAuth 的指引。这些指引会包含配置 OAuth 应用所需的回调 URL。你也可以在设置面板的 **Integrations** 下找到这些回调 URL。

## 构建多人体验

全栈运行时支持实时协作功能。

- **实时状态**：你可以让 Agent 构建诸如「实时聊天」「协作白板」或「多人游戏」之类的功能。

- **同步会话**：服务器负责管理状态，允许多个用户实时与同一个应用实例交互。


**示例提示词**：>「把这个应用做成多人游戏，让玩家可以看到彼此的鼠标指针。」

### 测试多人应用的技巧

在部署应用之前，你可以通过两种方式测试多人模式。

1. 在多个标签页中打开 Google AI Studio Build 模式下的应用。在 Build 模式中开发时，你的应用运行在开发容器中。在多个标签页中打开应用，就能模拟多个玩家同时使用你的应用。

2. 使用右上角的 **Share** 菜单与他人分享应用，然后使用 **Share** 菜单中 **Integrations** 标签页提供的 **Shared URL**，与已分享该应用的其他玩家一起使用它。


## 最佳实践

- **Gemini API 调用**：你的 `GEMINI_API_KEY` 已自动配置为服务端密钥。请使用该密钥从服务端代码发起 Gemini API 调用。你可以在 **Secrets** 面板中查看它。

- **密钥安全**：敏感密钥务必使用 Secrets 管理器。切勿把它们硬编码在文件中。

- **关注点分离**：把 UI 逻辑保留在客户端框架（React/Angular）中，把业务逻辑与数据处理保留在服务端。

- **错误处理**：确保你的服务端代码能够稳健地处理外部 API 调用产生的错误，以免应用崩溃。


## 后续步骤

- [在 Google AI Studio 中构建应用](/docs/aistudio-build-mode)
- [在 Google AI Studio 中发布应用](/docs/aistudio-deploying)
- [应用画廊](https://aistudio.google.com/apps?source=showcase)
