---
title: 库
description: 官方 Google GenAI SDK 支持的语言、安装方式、正式可用状态与旧版库迁移建议。
updated: 2026-12-11
---

使用 Gemini API 开发时，我们推荐使用 **Google GenAI SDK**。这些是我们为最流行的语言开发并维护的官方、生产可用的库。它们已进入[正式可用](/docs/libraries#new-libraries)阶段，并被用于我们所有的官方文档与示例中。

如果你是 Gemini API 新手，请按照我们的[快速开始指南](/docs/get-started)上手。


:::note
注意：如果你正在使用我们的某个旧版库，我们强烈建议你[迁移](/docs/migrate)到 Google GenAI SDK。更多信息请参阅[旧版库](/docs/libraries#previous-sdks)一节。如果你正在使用 AI 编程助手，请安装 [Gemini API 开发技能](/docs/coding-agents)，让你的智能体能够访问最新文档与最佳实践。
:::


## 语言支持与安装

Google GenAI SDK 提供 Python、JavaScript/TypeScript、Go 和 Java 版本。你可以使用包管理器安装各语言的库，或访问它们的 GitHub 仓库获取更多信息：


:::tabs

@tab Python

* 库：[`google-genai`](https://pypi.org/project/google-genai)

* GitHub 仓库：[googleapis/python-genai](https://github.com/googleapis/python-genai)

* 安装：`pip install google-genai`

@tab JavaScript

* 库：[`@google/genai`](https://www.npmjs.com/package/@google/genai)

* GitHub 仓库：[googleapis/js-genai](https://github.com/googleapis/js-genai)

* 安装：`npm install @google/genai`

@tab Go

* 库：[`google.golang.org/genai`](https://pkg.go.dev/google.golang.org/genai)

* GitHub 仓库：[googleapis/go-genai](https://github.com/googleapis/go-genai)

* 安装：`go get google.golang.org/genai`

@tab Java

* 库：`google-genai`

* GitHub 仓库：[googleapis/java-genai](https://github.com/googleapis/java-genai)

* 安装：如果你使用 Maven，请将以下内容添加到你的依赖中：

  ```xml
  <dependencies>
    <dependency>
      <groupId>com.google.genai</groupId>
      <artifactId>google-genai</artifactId>
      <version>1.0.0</version>
    </dependency>
  </dependencies>
  ```

@tab C# (.NET)

* 库：`Google.GenAI`

* GitHub 仓库：[googleapis/dotnet-genai](https://googleapis.github.io/dotnet-genai/)

* 安装：`dotnet add package Google.GenAI`

:::


:::note
对于不需要 SDK 依赖的 shell 脚本、CI 流水线和本地编程智能体，请使用 [Gemini API CLI](/docs/cli)（`gemini-api`）。
:::


## 正式可用

截至 2025 年 5 月，Google GenAI SDK 已在所有受支持的平台上达到正式可用（GA），是访问 Gemini API 的推荐库。它们稳定、完全支持生产使用，并处于积极维护中。它们提供对最新功能的访问，并在使用 Gemini 时带来最佳性能。

如果你正在使用我们的某个旧版库，我们强烈建议你迁移，以便能够访问最新功能并在使用 Gemini 时获得最佳性能。更多信息请参阅[旧版库](/docs/libraries#previous-sdks)一节。

## 旧版库与迁移

如果你正在使用我们的某个旧版库，我们建议你[迁移到新库](/docs/migrate)。

旧版库无法访问近期功能（例如 [Live API](/docs/live-api) 和 [Veo](/docs/video)），并已于 2025 年 11 月 30 日弃用。

各旧版库的支持状态有所不同，详见下表：

| 语言 | 旧版库 | 支持状态 | 推荐库 |
| :--- | :--- | :--- | :--- |
| **Python** | [`google-generativeai`](https://github.com/google-gemini/deprecated-generative-ai-python) | 未积极维护 | [`google-genai`](https://github.com/googleapis/python-genai) |
| **JavaScript/TypeScript** | [`@google/generativeai`](https://github.com/google-gemini/generative-ai-js) | 未积极维护 | [`@google/genai`](https://github.com/googleapis/js-genai) |
| **Go** | [`google.golang.org/generative-ai`](https://github.com/google/generative-ai-go) | 未积极维护 | [`google.golang.org/genai`](https://github.com/googleapis/go-genai) |
| **Dart 与 Flutter** | [`google_generative_ai`](https://pub.dev/packages/google_generative_ai/install) | 未积极维护 | 使用 [Genkit Dart](https://genkit.dev/docs/dart/get-started/) 或 [Firebase AI Logic](https://pub.dev/packages/firebase_ai) |
| **Swift** | [`generative-ai-swift`](https://github.com/google/generative-ai-swift) | 未积极维护 | 使用 [Firebase AI Logic](https://firebase.google.com/products/firebase-ai-logic) |
| **Android** | [`generative-ai-android`](https://github.com/google-gemini/generative-ai-android) | 未积极维护 | 使用 [Firebase AI Logic](https://firebase.google.com/products/firebase-ai-logic) |

**给 Java 开发者的说明：**Gemini API 此前没有 Google 提供的旧版 Java SDK，因此不需要从旧版 Google 库迁移。你可以直接在[语言支持与安装](/docs/libraries#install)一节中使用新库。
