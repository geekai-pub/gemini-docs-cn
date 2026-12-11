---
title: 模型服务概览
description: 模型服务：以程序化方式列出可用模型，并获取功能支持与上下文窗口等扩展元数据。
updated: 2026-12-11
---

模型端点提供了一种以程序化方式列出可用模型，并获取受支持功能和上下文窗口大小等扩展元数据的方法。更多信息请参阅[模型指南](/docs/models)。

## 方法

| 方法 | HTTP 请求 |
| --- | --- |
| [获取模型](/api-reference/models/get-model) | `GET``/v1beta/models/{model}` 获取特定 [`Model`](/api-reference/models#Resource:Model) 的信息，例如其版本号、token 限制、[参数](/docs/prompting-strategies#model-parameters)及其他元数据。 |
| [列出模型](/api-reference/models/list-models) | `GET``/v1beta/models` 列出通过 Gemini API 可用的 [`Model`](/docs/models)。 |

## 资源

### Model

关于生成式语言模型的信息。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 是 | [`Model`](/api-reference/models#Resource:Model) 的资源名。所有允许的取值请参阅[模型变体](/docs/models#model-versions)。格式：`models/{model}`，其中 `{model}` 的命名约定为：- "{base_model_id}-{version}" 示例：`models/gemini-1.5-flash-001` |
| `baseModelId` | `string` | 是 | 基础模型的名称，在生成请求中传入该名称。示例：`gemini-1.5-flash` |
| `version` | `string` | 是 | 模型的版本号，表示主版本（`1.0` 或 `1.5`）。 |
| `displayName` | `string` | 否 | 模型的可读名称，例如 "Gemini 1.5 Flash"。名称最长可达 128 个字符，可包含任意 UTF-8 字符。 |
| `description` | `string` | 否 | 模型的简短说明。 |
| `inputTokenLimit` | `integer` | 否 | 此模型允许的最大输入 token 数。 |
| `outputTokenLimit` | `integer` | 否 | 此模型可用的最大输出 token 数。 |
| `supportedGenerationMethods` | `string array` | 否 | 模型支持的生成方法。对应的 API 方法名为 Pascal 命名法字符串，例如 `generateMessage` 和 `generateContent`。 |
| `temperature` | `number` | 否 | 控制输出的随机性。取值范围为 `[0.0,max_temperature]`（含边界）。取值越高，产生的响应越多样；取值越接近 `0.0`，模型的响应通常越不令人意外。该值指定后端在调用模型时使用的默认值。 |
| `maxTemperature` | `number` | 否 | 此模型可使用的最高温度。 |
| `topP` | `number` | 否 | 用于[核采样](/docs/prompting-strategies#model-parameters)。核采样会考虑概率之和至少为 `top_p` 的最小 token 集合。该值指定后端在调用模型时使用的默认值。 |
| `topK` | `integer` | 否 | 用于 Top-k 采样。Top-k 采样会考虑概率最高的 `top_k` 个 token 组成的集合。该值指定后端在调用模型时使用的默认值。若为空，表示该模型不使用 Top-k 采样，且 `top_k` 不允许作为生成参数。 |
| `thinking` | `boolean` | 否 | 模型是否支持思考。 |
