---
title: 列出模型
description: 列出可通过 Gemini API 使用的 `Model` 资源。
updated: 2026-12-11
---

`GET` `https://generativelanguage.googleapis.com/v1beta/models`

列出可通过 Gemini API
使用的 [`Model`](/docs/models)。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `pageSize` | `integer` | 否 | （每页）要返回的 `Models` 最大数量。如果未指定，每页将返回 50 个模型。即使传入更大的 page_size，此方法每页最多返回 1000 个模型。 |
| `pageToken` | `string` | 否 | 页面 token，来自之前的 `ListModels` 调用。将某次请求返回的 `page_token` 作为下一次请求的参数传入，以获取下一页。分页时，提供给 `ListModels` 的所有其他参数必须与提供该页面 token 的调用一致。 |


**示例请求**


:::tabs

@tab REST

```sh
curl https://generativelanguage.googleapis.com/v1beta/models?key=$GEMINI_API_KEY
```

@tab Python

```python
from google import genai

client = genai.Client()

print("List of models that support generateContent:\n")
for m in client.models.list():
  for action in m.supported_actions:
    if action == "generateContent":
      print(m.name)

print("List of models that support embedContent:\n")
for m in client.models.list():
  for action in m.supported_actions:
    if action == "embedContent":
      print(m.name)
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

// Retrieve the list of models.
models, err := client.Models.List(ctx, &genai.ListModelsConfig{})
if err != nil {
    log.Fatal(err)
}

fmt.Println("List of models that support generateContent:")
for _, m := range models.Items {
    for _, action := range m.SupportedActions {
        if action == "generateContent" {
            fmt.Println(m.Name)
            break
        }
    }
}

fmt.Println("\nList of models that support embedContent:")
for _, m := range models.Items {
    for _, action := range m.SupportedActions {
        if action == "embedContent" {
            fmt.Println(m.Name)
            break
        }
    }
}
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `models` | [`Model`](/api-reference/models/list-models#Resource:Model) `array` | 否 | 返回的 Models。 |
| `nextPageToken` | `string` | 否 | 一个 token，可作为 `page_token` 发送以获取下一页。如果省略此字段，则表示没有更多页面。 |


## 资源

### Model

关于生成式语言模型的信息。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 是 | [`Model`](/api-reference/models/list-models#Resource:Model) 的资源名称。有关所有允许的取值，请参阅[模型变体](/docs/models#model-versions)。格式：`models/{model}`，其中 `{model}` 的命名约定为： - "{base_model_id}-{version}" 示例：`models/gemini-1.5-flash-001` |
| `baseModelId` | `string` | 是 | 基础模型的名称，将其传给生成请求。示例：`gemini-1.5-flash` |
| `version` | `string` | 是 | 模型的版本号。这表示主版本（`1.0` 或 `1.5`） |
| `displayName` | `string` | 否 | 模型的人类可读名称。例如 "Gemini 1.5 Flash"。名称最长可达 128 个字符，可由任意 UTF-8 字符组成。 |
| `description` | `string` | 否 | 模型的简短说明。 |
| `inputTokenLimit` | `integer` | 否 | 此模型允许的最大输入 token 数。 |
| `outputTokenLimit` | `integer` | 否 | 此模型可用的最大输出 token 数。 |
| `supportedGenerationMethods` | `string array` | 否 | 模型支持的生成方法。相应 API 方法名称以帕斯卡命名法字符串定义，例如 `generateMessage` 和 `generateContent`。 |
| `temperature` | `number` | 否 | 控制输出的随机性。取值范围为 `[0.0,max_temperature]`（含端点）。值越高，生成的响应越多样化；而越接近 `0.0` 的值通常会使模型的响应越不出人意料。此值指定后端在调用模型时使用的默认值。 |
| `maxTemperature` | `number` | 否 | 此模型可使用的最高温度。 |
| `topP` | `number` | 否 | 用于[Nucleus 采样](/docs/prompting-strategies#model-parameters)。Nucleus 采样考虑概率总和至少为 `top_p` 的最小 token 集合。此值指定后端在调用模型时使用的默认值。 |
| `topK` | `integer` | 否 | 用于 Top-k 采样。Top-k 采样考虑 `top_k` 个最可能的 token 集合。此值指定后端在调用模型时使用的默认值。如果为空，表示模型不使用 top-k 采样，且 `top_k` 不允许作为生成参数。 |
| `thinking` | `boolean` | 否 | 模型是否支持思考。 |
