---
title: 列出语音
description: 列出调用方拥有的自定义语音（最新在前），以及 Google 语音目录中的系统预置语音。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段。端点位于 `/v1beta/` 下。
:::

`GET` `https://generativelanguage.googleapis.com/v1beta/voices`

列出调用方拥有的自定义存储语音（按最新优先排序），随后是来自 Google 语音目录的系统预置语音。

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `accent` | `string array` | 否 | 可选。按口音描述筛选（例如 "American"、"British"）。大小写不敏感的精确匹配。若指定多个值，则匹配具有任一指定口音的语音（OR）。 |
| `context` | `string array` | 否 | 可选。按预期语境或领域筛选（例如 "News, Commercial"）。大小写不敏感的精确匹配。若指定多个值，则匹配具有任一指定语境的语音（OR）。 |
| `gender` | `string array` | 否 | 可选。按性别表现筛选（例如 "female"、"male"、"neutral"）。大小写不敏感的精确匹配。若指定多个值，则匹配具有任一指定性别的语音（OR）。 |
| `language_code` | `string array` | 否 | 可选。按 BCP-47 语言代码筛选（例如 "en-US"）。大小写不敏感的精确匹配。若指定多个值，则匹配具有任一指定语言代码的语音（OR）。 |
| `page_size` | `integer` | 否 | 可选。每页返回的语音数量上限。服务返回的数量可能少于此值。若未指定，最多返回 50 个语音。最大值为 1000；超过 1000 的值会被强制调整为 1000。 |
| `page_token` | `string` | 否 | 可选。从之前一次列出语音的调用中收到的页令牌。提供该令牌以获取后续页。分页时，所有过滤查询参数（`language_code`、`region_code`、`accent`、`persona`、`context`、`gender`、`pitch`、`type` 和 `search`）都必须与返回该令牌的调用一致，否则请求将失败并返回 `INVALID_ARGUMENT`。`page_size` 可在页与页之间变化。 |
| `persona` | `string array` | 否 | 可选。按声音角色筛选（例如 "Warm, Friendly"）。大小写不敏感的精确匹配。若指定多个值，则匹配具有任一指定角色的语音（OR）。 |
| `pitch` | `string array` | 否 | 可选。按音高筛选。接受 `"low"`、`"medium"`、`"high"`（大小写不敏感）。若指定多个值，则匹配具有任一指定音高的语音（OR）。 |
| `region_code` | `string array` | 否 | 可选。按 ISO 3166-1 alpha-2 或 UN M.49 地区代码筛选（例如 "US"、"001"）。大小写不敏感的精确匹配。若指定多个值，则匹配具有任一指定地区代码的语音（OR）。 |
| `search` | `string` | 否 | 可选。自由文本子串搜索查询，以大小写不敏感方式同时匹配 `display_name` 和 `description`。最大 2048 字节。 |
| `type` | `string array` | 否 | 可选。按语音类型筛选。接受 `"prebuilt"`、`"replicated"`、`"prompted"`（大小写不敏感）。若指定多个值，则匹配具有任一指定类型的语音（OR）。 |

**请求示例**

:::tabs

@tab REST

```sh
curl -X GET https://generativelanguage.googleapis.com/v1beta/voices \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.voices.list()
for voice in response.voices or []:
  print(voice.id, voice.display_name)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.voices.list();
for (const voice of response.voices ?? []) {
  console.log(voice.id, voice.display_name);
}
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Voices.List(ctx, operations.ListVoicesRequest{})
    if err != nil {
        log.Fatal(err)
    }

    if res.ListVoicesResponse != nil {
        for _, voice := range res.ListVoicesResponse.Voices {
            if voice.ID != nil && voice.DisplayName != nil {
                fmt.Println(*voice.ID, *voice.DisplayName)
            }
        }
    }
}
```

:::

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `voices` | [`Voice`](/api-reference/voices/list-voices#Resource:Voice) `array` | 否 | 指定集合中的语音。 |
| `next_page_token` | `string` | 否 | 可作为 `page_token` 发送以获取下一页的令牌。若为空，则没有后续页。 |

## 资源

### Voice

语音资源，表示你创建的自定义语音，或预置的系统语音（在列出语音时返回）。

**属性：**

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `VoiceType` | 是 | 语音的类型。创建语音时必须为 `"replicated"` 或 `"prompted"`。列出语音时也可能为 `"prebuilt"`。可选值：`replicated`：基于参考音频样本和说话人同意录音复刻的自定义语音。`prompted`：根据自然语言文本提示生成的自定义语音（可选择编辑或重混 `base_voice`）。`prebuilt`：来自 Google 语音目录的内置系统语音（例如 `Puck`、`Charon`）。在响应中返回；创建语音时不能指定为该类型。 |
| `id` | `string` | 否 | 仅输出。语音的唯一标识符。- 对于 Google 托管的自定义语音（`store = true`），这是带 `voice_` 前缀的生成 ID（例如 `voice_abc123def456`）。在获取或删除语音时，将 `voices/{id}` 作为 `name` 传入；在语音合成期间，将 `{id}` 直接传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。- 对于预置目录语音（列出语音时返回的 `"prebuilt"`），这是说话人名称（例如 `Puck` 或 `Charon`）。- 当语音以 `store = false` 创建时，该字段未设置。 |
| `model` | `string` | 否 | 可选。用于设计或复刻语音的模型。创建语音时若省略，默认为最新支持的语音设计模型。在创建、获取或列出自定义语音（`"prompted"` 和 `"replicated"`）时返回；对于 `"prebuilt"` 语音不设置。已创建的语音可在任何受支持的 TTS 合成模型上合成。 |
| `key` | `string` | 否 | 仅输出。客户端管理的语音复刻密钥（前缀为 `voicekey_`）。仅在使用 `type` 为 `"replicated"` 且 `store` 为 `false` 创建语音时返回。在语音合成期间，将该密钥传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。 |
| `replicated` | `ReplicatedVoice` | 否 | 仅输入。复刻语音生成的参数。当 `type` 为 `"replicated"` 时，输入中必填。响应中不返回。 |
| `replicated.source_audio` | `AudioData` | 是 | 要复刻的说话人声音的参考音频样本。必须是成年人类声音的未修改录音。 |
| `replicated.source_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `replicated.source_audio.data` | `string` | 是 | 原始音频字节。 |
| `replicated.consent_audio` | `AudioData` | 是 | 同一位说话人朗读所需同意短语的录音，用于确认授权复刻该语音。 |
| `replicated.consent_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `replicated.consent_audio.data` | `string` | 是 | 原始音频字节。 |
| `expire_time` | `string` | 否 | 仅输出。自定义存储语音（`store = true`）或复刻语音密钥（`store = false`）的过期时间戳。对于自定义存储语音（`store = true`），当该语音用于语音合成或作为创建其他语音时的 `base_voice` 时，过期时间会顺延。对于预置目录语音（`"prebuilt"`）不设置，此类语音不会过期。 |
| `display_name` | `string` | 否 | 可选。用户为存储语音（`store = true`）提供的显示名称，或预置语音的目录名称。 |
| `prompted` | `PromptedVoice` | 否 | 提示生成语音的参数。使用 `type` 为 `"prompted"` 创建语音时必填。在创建、获取或列出提示生成语音时返回。 |
| `prompted.input` | `string` | 是 | 描述目标语音的自然语言提示，例如 "A deep, booming male voice of a massive evil ogre in his middle years." |
| `prompted.base_voice` | `string` | 否 | 可选。要编辑或重混的现有基础语音的名称或 ID。预置语音使用语音名称（例如 `Puck`），之前创建的语音使用语音 ID（例如 `voice_abc123`）。可以是用户有权访问的任何提示生成或复刻语音。存在时，`input` 描述对基础语音所做的相对调整。 |
| `language_code` | `string` | 否 | 可选。主要 BCP-47 语言标签（例如 "en-US"、"fr-FR"）。 |
| `region_code` | `string` | 否 | 可选。ISO 3166-1 alpha-2 或 UN M.49 地理地区代码（例如 "US"、"GB"、"001"）。 |
| `accent` | `string` | 否 | 可选。地区口音描述（例如 "American"、"British"）。 |
| `persona` | `string` | 否 | 可选。预期的角色或人物原型（例如 "Warm, Friendly"、"Narrator"）。 |
| `context` | `string` | 否 | 可选。最佳使用语境或领域（例如 "Conversational"、"Audiobook"、"News"）。 |
| `gender` | `string` | 否 | 可选。感知到的语音性别表现（例如 "female"、"male"、"neutral"）。 |
| `pitch` | `Pitch` | 否 | 可选。语音音高分类。可选值：`low`：较低音高的语音。`medium`：中等音高的语音。`high`：较高音高的语音。 |
| `description` | `string` | 否 | 可选。对音色、个性和语气的中性描述。 |
| `usage` | `Usage` | 否 | 仅输出。语音创建请求的 token 用量统计。仅在使用 `type` 为 `"prompted"` 创建语音时的响应中填充；对于 `"replicated"` 以及在获取或列出语音时不设置。 |
| `usage.total_input_tokens` | `integer` | 否 | 提示（上下文）中的 token 数量。 |
| `usage.initial_input_tokens` | `integer` | 否 | 此交互第一轮中使用的输入 token 数量。 |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值：`text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_cached_tokens` | `integer` | 否 | 提示中缓存部分（缓存内容）的 token 数量。 |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值：`text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_output_tokens` | `integer` | 否 | 所有生成响应中的 token 总数。 |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值：`text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_tool_use_tokens` | `integer` | 否 | 工具使用提示中存在的 token 数量。 |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值：`text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考 token 数量。 |
| `usage.total_tokens` | `integer` | 否 | 交互请求的 token 总数（提示 + 响应 + 其他内部 token）。 |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | 接地（grounding）工具计数。 |
| `usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的接地工具类型。可选值：`google_search`：使用 Google 网页搜索和图像搜索进行接地，以及企业版 Web Grounding。`google_maps`：使用 Google 地图进行接地。 |
| `usage.grounding_tool_count.count` | `integer` | 否 | 接地工具调用的次数。 |
| `sample_audio` | `AudioData` | 否 | 仅输出。为提示生成语音生成的示例音频（合成器提示音频）。仅在使用 `type` 为 `"prompted"` 创建或获取语音时填充；列出语音时以及对于 `"replicated"` 或 `"prebuilt"` 语音不设置。 |
| `sample_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `sample_audio.data` | `string` | 是 | 原始音频字节。 |
