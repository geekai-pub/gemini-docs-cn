---
title: 模型服务概览
description: 
updated: 2026-12-11
---

The models endpoint provides a way for you to programmatically list the available models, and retrieve extended metadata such as supported functionality and context window sizing. Read more in [the Models guide](/docs/models).

## Methods  


| Method | HTTP request |
| --- | --- |
| [Getting a model](/api-reference/models/get-model) | `GET``/v1beta/models/{model}` Gets information about a specific [`Model`](/api-reference/models#Resource:Model) such as its version number, token limits, [parameters](/docs/prompting-strategies#model-parameters) and other metadata. |
| [Listing models](/api-reference/models/list-models) | `GET``/v1beta/models` Lists the [`Model`s](/docs/models) available through the Gemini API. |


## Resources  

### Model  

Information about a Generative Language Model.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 是 | The resource name of the [`Model`](/api-reference/models#Resource:Model). Refer to [Model variants](/docs/models#model-versions) for all allowed values. Format: `models/{model}` with a `{model}` naming convention of: - "{base_model_id}-{version}" Examples: `models/gemini-1.5-flash-001` |
| `baseModelId` | `string` | 是 | The name of the base model, pass this to the generation request. Examples: `gemini-1.5-flash` |
| `version` | `string` | 是 | The version number of the model. This represents the major version (`1.0` or `1.5`) |
| `displayName` | `string` | 否 | The human-readable name of the model. E.g. "Gemini 1.5 Flash". The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `description` | `string` | 否 | A short description of the model. |
| `inputTokenLimit` | `integer` | 否 | Maximum number of input tokens allowed for this model. |
| `outputTokenLimit` | `integer` | 否 | Maximum number of output tokens available for this model. |
| `supportedGenerationMethods` | `string array` | 否 | The model's supported generation methods. The corresponding API method names are defined as Pascal case strings, such as `generateMessage` and `generateContent`. |
| `temperature` | `number` | 否 | Controls the randomness of the output. Values can range over `[0.0,max_temperature]`, inclusive. A higher value will produce responses that are more varied, while a value closer to `0.0` will typically result in less surprising responses from the model. This value specifies default to be used by the backend while making the call to the model. |
| `maxTemperature` | `number` | 否 | The maximum temperature this model can use. |
| `topP` | `number` | 否 | For [Nucleus sampling](/docs/prompting-strategies#model-parameters). Nucleus sampling considers the smallest set of tokens whose probability sum is at least `top_p`. This value specifies default to be used by the backend while making the call to the model. |
| `topK` | `integer` | 否 | For Top-k sampling. Top-k sampling considers the set of `top_k` most probable tokens. This value specifies default to be used by the backend while making the call to the model. If empty, indicates the model doesn't use top-k sampling, and `top_k` isn't allowed as a generation parameter. |
| `thinking` | `boolean` | 否 | Whether the model supports thinking. |
