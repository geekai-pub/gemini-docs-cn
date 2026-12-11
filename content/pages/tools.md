---
title: 工具概览
description: 了解 Gemini 模型的内置工具（搜索、地图、代码执行、URL 上下文、计算机操作、文件搜索、工具检索）及其计费与执行流程。
updated: 2026-12-11
---

工具可以扩展 Gemini 模型的能力，使其能够作用于现实世界、访问实时信息并执行复杂的计算任务。模型既可以在标准的请求-响应交互中使用工具，也可以在通过 [Live API](/docs/live-api/tools) 进行的实时流式会话中使用工具。

工具是模型可用于回答查询的具体能力（例如 Google 搜索或代码执行）。Gemini API 提供了一整套全托管的内置工具，你也可以通过 [Function Calling](/docs/function-calling) 自定义工具。

要构建多步骤、面向目标的系统，请参阅[智能体概览](/docs/agents)。

## 可用的内置工具


| 工具 | 说明 | 使用场景 |
| --- | --- | --- |
| [Google 搜索](/docs/google-search) | 让回答基于网络上的时事与事实，以减少幻觉。 | 回答关于近期事件的问题，通过多个来源核实事实。 |
| [Google 地图](/docs/maps-grounding) | 构建具备位置感知能力的助手，可以查找地点、获取路线并提供丰富的本地信息。 | 规划包含多个途经点的旅行行程，根据用户条件查找本地商家。 |
| [代码执行](/docs/code-execution) | 让模型编写并运行 Python 代码，以准确解决数学问题或处理数据。 | 求解复杂的数学方程，精确地处理和分析文本数据。 |
| [URL 上下文](/docs/url-context) | 指示模型读取并分析特定网页或文档中的内容。 | 基于特定 URL 或文档回答问题，跨不同网页检索信息。 |
| [计算机操作](/docs/computer-use) | 让 Gemini 能够查看屏幕并生成操作，与 Web 浏览器界面交互（客户端执行）。 | 自动化重复的 Web 工作流，测试 Web 应用的用户界面。 |
| [文件搜索](/docs/file-search) | 为你的自有文档建立索引并搜索，从而实现检索增强生成（RAG）。 | 搜索技术手册，对专有数据做问答。 |
| [工具检索（预览版）](/docs/tool-retrieval) | 让模型搜索你的工具库，只加载它需要的 schema。 | 拥有数十个函数或连接了多个 MCP 服务器的智能体。 |


有关特定工具相关费用的详细信息，请参阅下文的[价格](/docs/tools#pricing)。

## 价格


| 功能 | 免费层 | 付费层，每 100 万 tokens（美元） |
| --- | --- | --- |
| [Google 搜索](/docs/google-search#pricing) | 每天 500 次请求（RPD）免费（Flash 与 Flash-Lite 共享该限额）。Pro 不可用。 | Gemini 2.5 模型：每天 1,500 次请求（RPD）免费（Flash 与 Flash-Lite 共享限额）。之后为每 1,000 次有依据的提示词（grounded prompt）$35。Gemini 3 及更新模型：每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14。（在 Gemini Developer API 上，每个项目默认每天最多 1,500 次请求（RPD）。） |
| [Google 地图](/docs/maps-grounding#pricing-and-rate-limits) | 每天 500 次请求（RPD），Pro 不可用。 | Gemini 2.5 模型：每天 1,500 次请求（RPD）免费（Flash 与 Flash-Lite 共享限额），Pro 每天 10,000 次请求免费。之后为每 1,000 次有依据的提示词 $25。Gemini 3 及更新模型：每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| [代码执行](/docs/code-execution#billing) | 免费 | 代码执行按所选模型的标准 token 费率计费。费用完全由工具使用情况决定；会话运行时长不产生费用。生成的代码与执行结果在产生时按**输出 token**计费，在模型迭代推理过程中被使用时按**输入 token**计费。 |
| [URL 上下文](/docs/url-context#limitations) | 免费 | 按各模型定价作为输入 token 计费。 |
| [计算机操作](/docs/computer-use) | 不可用 | 按各模型定价作为普通 token 计费（例如标准的 [Gemini 3.8 Flash](/docs/pricing#gemini-3.8-flash) 价格）。 |
| [文件搜索](/docs/file-search#pricing) | 免费 | 嵌入按 [Gemini Embedding](/docs/pricing#gemini-embedding)（$0.15 / 100 万 tokens）或 [Gemini Embedding 2](/docs/pricing#gemini-embedding-2) 的费率计费。检索到的文档 token 按各模型定价作为普通 token 计费。 |
| [工具检索](/docs/tool-retrieval#pricing) | 免费 | 不单独收费。延迟加载的工具列表、工具搜索指令以及已加载的工具 schema 按各模型定价作为输入 token 计费。每次服务端工具搜索都会额外运行一次模型调用，其提示词按工具使用 token 上报，并按输入 token 费率计费。 |
| [自定义工具端点（Gemini 3.1 Pro Preview）](/docs/models/gemini-3.1-pro-preview) | 不可用 | 与 [Gemini 3.1 Pro Preview](/docs/pricing#gemini-3.1-pro-preview) 价格相同 |


## 工具的执行方式

工具让模型可以在对话过程中请求执行操作。具体流程取决于该工具是内置的（由 Google 管理）还是自定义的（由你管理）。

### 内置工具流程

对于内置工具（Google 搜索、Google 地图、URL 上下文、文件搜索、代码执行），整个过程在一次 API 调用中完成：

1. **你**发送一个提示词：「GOOG 最新股价的平方根是多少？」

2. **Gemini** 判断需要使用工具，并在 Google 的服务器上执行它们（例如先搜索股价，再运行 Python 代码计算平方根）。

3. **Gemini** 返回基于工具结果的最终答案。

### 自定义工具流程（Function calling）

对于自定义工具和计算机操作，由你的应用负责执行：

1. **你**发送一个提示词，并附带函数（工具）声明。

2. **Gemini** 可能返回结构化 JSON 来调用某个特定函数（例如 `{"name": "get_order_status", "args": {"order_id": "123"}}`），且始终带有唯一的 `id`。

3. **你**在你的应用或环境中执行该函数。

4. **你**将函数结果连同与函数调用相同的 `id` 一起发送回 Gemini。

5. **Gemini** 使用这些结果生成最终响应或另一次工具调用。


:::note
预览版：对于同时使用 bash 和自定义工具进行构建的开发者，Gemini 3.1 Pro Preview 提供了一个可通过 API 使用的独立端点 [`gemini-3.1-pro-preview-customtools`](/docs/models/gemini-3.1-pro-preview#gemini-31-pro-preview-customtools)。
:::


[Function calling 指南](/docs/function-calling)中有更多说明。

### 组合内置工具与自定义工具的流程


:::note
预览版：Gemini 4 和 Gemini 3 系列模型支持在单轮中组合使用内置工具与自定义工具。
:::


**对于组合内置工具与自定义工具（函数调用）的请求**，模型会使用[工具上下文循环](/docs/tool-combination)来协调不同环境中的执行：

1. **你**发送一个提示词，声明想要启用的内置工具和自定义函数，并设置标志以开启组合支持。

2. **Gemini** 执行内置工具；如果生成了任何客户端函数调用，它会将控制权交还给用户（哪一方先执行取决于提示词和模型的判断）。它会返回一个响应，其中包含：

   *    工具调用的确认信息

   *    工具响应的结果（如果模型生成了两个并行的函数调用，这部分可能在 JSON 之后返回）

   *    用于调用你的函数的结构化 JSON

   *    用于保留上下文的加密思考签名（thought signature）


3. **你**在你的应用或环境中执行该函数。

4. **你**返回 Gemini 响应的所有部分，以及你的函数调用结果。

5. **Gemini** 利用所有组合后的上下文生成最终响应。


阅读[工具组合指南](/docs/tool-combination)，了解如何开启内置工具与自定义工具组合支持，以及上下文循环的示例。

## 结构化输出与 function calling 的对比

Gemini 提供两种生成结构化输出的方法。当模型需要通过连接你自己的工具或数据系统来执行中间步骤时，请使用 [Function calling](/docs/function-calling)。当你严格需要模型的最终响应遵循特定 schema（例如用于渲染自定义 UI）时，请使用 [Structured Outputs](/docs/structured-output)。

## 配合工具使用结构化输出


:::note
预览版：此功能仅适用于 Gemini 4 和 Gemini 3 系列模型。
:::


[Structured Outputs](/docs/structured-output)可以与内置工具组合使用，以确保基于外部数据或计算得出的模型响应仍遵循严格的 schema。

有关代码示例，请参阅[配合工具使用结构化输出](/docs/structured-output?example=recipe#tools)。
