---
title: 合作伙伴与库集成
description: 在 Gemini API 之上构建库、平台与网关的架构取舍：GenAI SDK、Direct API 与 OpenAI 兼容层。
updated: 2026-12-11
---

本指南介绍在 Gemini API 之上构建库、平台和网关的架构策略。它详细说明在使用官方 GenAI SDK、Direct API（REST/gRPC）以及 OpenAI 兼容层之间的技术取舍。

如果你正在为其他开发者构建工具，例如开源框架、企业网关或 SaaS 聚合平台，并且需要针对依赖整洁度、打包体积或功能对等性进行优化，本指南适合你。

## 什么是合作伙伴集成？

注意：如果你正在构建面向最终用户的应用（例如客服机器人、旅行规划器），请跳过本指南，改用 [Gemini API 快速开始指南](/docs/get-started)。对你来说，[GenAI SDK](/docs/libraries) 是推荐选择。

合作伙伴是指任何在 Gemini API 与最终用户开发者之间构建集成的一方。我们将合作伙伴分为四种原型。判断你与哪一种最接近，有助于你选择正确的集成路径。

#### 生态系统框架

* **你是谁：**开源框架（例如 LangChain、LlamaIndex、Spring AI）或特定语言客户端的维护者。

* **你的目标：**广泛的兼容性。你希望你的库能在用户选择的任何环境中运行，而不会强制产生冲突。


#### 运行时与边缘平台

* **你是谁：**SaaS 平台、AI 网关或云基础设施提供商（例如 Vercel、Cloudflare、Zapier），其代码执行发生在受限环境中。

* **你的目标：**性能。你需要低延迟、最小的打包体积和快速的冷启动。


#### 聚合器

* **你是谁：**平台、代理或内部的"模型花园"，将众多不同 LLM 提供商（例如 OpenAI、Anthropic、Google）的访问统一规范化到单一接口中。

* **你的目标：**可移植性与一致性。


#### 企业网关

* **你是谁：**大公司内部的平台工程团队，为数百名内部开发者构建"黄金路径"。

* **你的目标：**标准化、治理和统一认证。


## 一览对比

**全局最佳实践：**无论选择哪条路径，所有合作伙伴都必须发送 [`x-goog-api-client` 请求头](/docs/partner-integration#client-id)。


| 如果你是…… | 推荐路径 | 主要优势 | 主要取舍 | 最佳实践 |
| --- | --- | --- | --- | --- |
| **企业网关、生态系统框架** | **[Google GenAI SDK](/docs/partner-integration#genai-sdk)** | **与 Gemini Enterprise Agent Platform 对等且速度快。**内置对类型、认证和复杂功能（例如文件上传）的处理。可无缝迁移到 Google Cloud。 | **依赖重量。**传递依赖可能很复杂，且不受你控制。仅限受支持的语言（Python/Node/Go/Java）。 | **锁定版本。**在内部基础镜像中固定 SDK 版本，以确保各团队之间的稳定性。 |
| **生态系统框架、边缘平台和聚合器** | **[Direct API](/docs/partner-integration#rest)** *（REST / gRPC）* | **零依赖。**由你掌控 HTTP 客户端和确切的打包体积。可完全访问所有 API 与模型功能。 | **开发者开销高。**JSON 结构可能嵌套很深，需要严格的手动校验和类型检查。 | **使用 OpenAPI 规范。**使用我们的官方规范自动生成类型，而不是手写。 |
| **仅需要基于文本工作流的、使用 OpenAI SDK 的聚合器** *（为旧版可移植性优化）* | **[OpenAI 兼容](/docs/partner-integration#openai)** | **即时可移植。**复用现有的 OpenAI 兼容代码或库。 | **功能上限。**模型特有的功能（原生视频、缓存）可能不可用。 | **制定迁移计划。**用它进行快速验证，但应计划升级到 Direct API 以获得完整的 API 功能。 |


## Google GenAI SDK 集成

对框架而言，实现 [Google GenAI SDK](/docs/libraries)通常是简单的路径，因为它在受支持的语言中所需的代码行数最少。

对内部平台团队而言，你的主要交付物通常是一条"黄金路径"，让产品工程师在遵守安全策略的同时快速推进。

**优势：**

* **面向 Gemini Enterprise Agent Platform 迁移的统一接口：**内部开发者通常用 API 密钥（Gemini API）进行原型验证，再部署到 Gemini Enterprise Agent Platform（IAM）以满足生产合规要求。SDK 抽象掉了这些认证差异。框架也是同理，你可以实现一条代码路径，同时支持两类用户。

* **客户端辅助工具：**SDK 包含符合语言习惯的实用工具，可减少复杂任务的样板代码。

  *   *示例：*在提示词中直接支持 `PIL` 图像对象、自动函数调用，以及完善的类型定义。

* **首日功能访问：**新的 API 功能在发布时即可通过 SDK 使用。

* **更好的代码生成支持：**本地安装 SDK 会把类型定义和文档字符串暴露给编程助手（例如 Cursor、Copilot）。与生成原始 REST 请求相比，这些上下文能提升代码生成的准确性。


**取舍：**

* **依赖重量与复杂度：**SDK 有自己的依赖，可能增加打包体积并带来潜在的供应链风险。

* **版本管理：**新的 API 功能通常要求最低 SDK 版本。你可能需要向用户推送更新才能访问新功能或新模型，而在某些情况下，这可能需要变更会影响用户的传递依赖。

* **协议限制：**SDK 仅为主 API 支持 HTTPS，为 Live API 支持 WebSockets（WSS）。使用高层 SDK 客户端不支持 gRPC。

* **语言支持：**SDK 支持*当前*的语言版本。如果你需要支持已停止支持（EOL）的版本（例如 Python 3.9），就需要维护一个分支。


**最佳实践：**

* **锁定版本：**在内部基础镜像中固定 SDK 版本，以确保各团队之间的稳定性。

## Direct API 集成

如果你要把库分发给成千上万的开发者、在受限环境中运行，或构建需要 Gemini 前沿功能的聚合器，你可能需要直接使用 REST 或 gRPC 与 API 集成。

**优势：**

* **完整功能访问：**与 OpenAI 兼容层不同，直接使用 API 可以启用 Gemini 特有的功能，例如上传到 File API、创建内容缓存以及使用双向 Live API。

* **最少的依赖：**在因体积或审计成本而对依赖敏感的环境中，通过 `fetch` 之类的标准库或 `httpx` 之类的封装直接使用 API，可确保你的库保持轻量。

* **与语言无关：**这是 SDK 未覆盖的语言（例如 Rust、PHP 和 Ruby）的唯一路径，因为不存在语言限制。

* **性能：**Direct API 没有初始化开销，可将无服务器函数中的冷启动降到最低。


**取舍：**

* **需要手动实现 Gemini Enterprise Agent Platform：**与 SDK 不同，直接使用 API 不会自动处理 AI Studio（API 密钥）与 Gemini Enterprise Agent Platform（IAM）之间的认证差异。如果要同时支持两种环境，你必须实现各自的认证处理器。

* **没有原生类型或辅助工具：**除非你自己实现，否则请求对象不会有代码补全或编译期检查。这里没有客户端"辅助工具"（例如函数到 schema 的转换器），因此你必须手动编写这些逻辑。


**最佳实践**

我们提供了机器可读的规范，你可以用它为你的库生成类型定义，省去手写的工作。在构建过程中下载该规范，生成类型，然后发布编译后的代码。

* **端点：**`https://generativelanguage.googleapis.com/$discovery/OPENAPI3_0`

## OpenAI SDK 集成

如果你是一个优先考虑统一 schema（OpenAI Chat Completions）而非模型特有功能的平台，这是你最快的路径。

**优势：**

* **低门槛：**通常只需修改 `baseURL` 和 `apiKey` 就能加入 Gemini 支持。这是集成"自带密钥"（Bring Your Own Key）实现的一种快速方式，无需编写新代码即可加入 Gemini 支持。

* **约束：**仅当你受限于 OpenAI SDK，且不需要 File API 之类的高级 Gemini 功能，或手动为 Google 搜索接地等工具添加支持时，才推荐这条路径。


**取舍：**

* **功能限制：**兼容层会限制 Gemini 的核心能力。不同平台可用的服务端工具不同，与 Gemini API 工具配合使用时可能需要手动处理。

* **转换开销：**由于 OpenAI schema 无法与 Gemini 的架构一一对应，依赖兼容层会引入一些复杂性，需要额外的实现工作来解决，例如把用户的"搜索"工具映射到正确的平台工具。如果你需要大量的特殊处理，为每个平台使用专用的 SDK 或 API 可能更有价值。


**最佳实践**

尽可能直接与 Gemini API 集成。不过，为了获得最大兼容性，可以考虑使用了解不同提供商、并能替你处理工具与消息映射的库。

## 面向所有合作伙伴的最佳实践：客户端标识

作为平台或库调用 Gemini API 时，你必须使用 `x-goog-api-client` 请求头来标识你的客户端。

这使 Google 能够识别你特定的流量细分群体；如果你的库产生了特定的错误模式，我们可以主动联系并帮助调试。

请使用 `company-product/version` 格式（例如 `acme-framework/1.2.0`）。

### 实现示例


:::tabs

@tab GenAI SDK

通过提供 API 客户端，SDK 会自动把你的自定义请求头追加到其内部请求头中。

```py
from google import genai

client = genai.Client(
  api_key="...",
  http_options={
      "headers": {
          "x-goog-api-client": "acme-framework/1.2.0",
      }
  }
)
```

@tab Direct API (REST)

```posix-terminal
  curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H 'Content-Type: application/json' \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H 'x-goog-api-client: acme-framework/1.2.0' \
      -d '{...}'
```

@tab OpenAI SDK

```py
from openai import OpenAI

client = OpenAI(
    api_key="...",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    default_headers={
        "x-goog-api-client": "acme-framework-oai/1.2.0",
    }
)
```

:::


## 后续步骤

* 访问[库概览](/docs/libraries)，了解 GenAI SDK

* 浏览 [API 参考](/api-reference)

* 阅读 [OpenAI 兼容指南](/docs/openai)
