---
title: 获取模型
description: 获取模型：`GET /v1beta/models/{model}` 的参数、响应字段与调用示例的中文说明。
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/models/{model}`

获取特定 [`Model`](/api-reference/models#Resource:Model) 的信息，例如其版本号、token 上限、[参数](/docs/prompting-strategies#model-parameters)以及其他元数据。详细的模型信息请参阅 [Gemini 模型指南](/docs/models)。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型 ID，例如 `gemini-2.5-flash`。用于构成资源名 `models/{model}`。 |


**示例请求**


:::tabs

@tab REST

```sh
curl https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash?key=$GEMINI_API_KEY
```

@tab Python

```python
from google import genai

client = genai.Client()
model_info = client.models.get(model="gemini-3.8-flash")
print(model_info)
```

@tab Go

```go
ctx := context.Background()
client, err := genai.NewClient(ctx, &genai.ClientConfig{
    APIKey:  os.Getenv("GEMINI_API_KEY"),
    Backend: genai.BackendGeminiAPI,
})
if err != nil {
    log.Fatal(err)
}

modelInfo, err := client.Models.Get(ctx, "gemini-3.8-flash", nil)
if err != nil {
    log.Fatal(err)
}

fmt.Println(modelInfo)
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 是 | [`Model`](/api-reference/models#Resource:Model) 的资源名。关于所有允许的取值，请参阅[模型变体](/docs/models#model-versions)。格式为 `models/{model}`，其中 `{model}` 的命名约定为： - "{base_model_id}-{version}" 示例：`models/gemini-1.5-flash-001` |
| `baseModelId` | `string` | 是 | 基础模型的名称，将其传入生成请求。示例：`gemini-1.5-flash` |
| `version` | `string` | 是 | 该模型的版本号。它表示主版本（`1.0` 或 `1.5`）。 |
| `displayName` | `string` | 否 | 该模型的人类可读名称。例如 "Gemini 1.5 Flash"。该名称最长可达 128 个字符，可由任意 UTF-8 字符组成。 |
| `description` | `string` | 否 | 对该模型的简短描述。 |
| `inputTokenLimit` | `integer` | 否 | 该模型允许的最大输入 token 数量。 |
| `outputTokenLimit` | `integer` | 否 | 该模型可用的最大输出 token 数量。 |
| `supportedGenerationMethods` | `string array` | 否 | 该模型支持的生成方法。相应的 API 方法名以 Pascal 命名法字符串表示，例如 `generateMessage` 和 `generateContent`。 |
| `temperature` | `number` | 否 | 控制输出的随机性。取值范围为 `[0.0,max_temperature]`（含两端）。较高的值会产生更多样的响应，而接近 `0.0` 的值通常会让模型给出更不出人意料的响应。该值指定了后端在调用该模型时使用的默认值。 |
| `maxTemperature` | `number` | 否 | 该模型可使用的最高温度值。 |
| `topP` | `number` | 否 | 用于[核采样（Nucleus sampling）](/docs/prompting-strategies#model-parameters)。核采样考虑的是概率之和至少为 `top_p` 的最小 token 集合。该值指定了后端在调用该模型时使用的默认值。 |
| `topK` | `integer` | 否 | 用于 Top-k 采样。Top-k 采样考虑概率最高的 `top_k` 个 token 组成的集合。该值指定了后端在调用该模型时使用的默认值。若为空，表示该模型不使用 top-k 采样，且 `top_k` 不允许作为生成参数。 |
| `thinking` | `boolean` | 否 | 该模型是否支持思考（thinking）。 |
