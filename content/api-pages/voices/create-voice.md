---
title: 创建语音
description: 创建语音：`POST /v1beta/voices` 的请求体、响应字段与 Voice 资源模型的中文说明。
updated: 2026-12-11
---

:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/voices`

根据自然语言 prompt（`VOICE_TYPE_PROMPTED`）或根据参考音频与同意录音（`VOICE_TYPE_REPLICATED`）创建自定义语音。


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `voice` | [`Voice`](/api-reference/voices/create-voice#Resource:Voice) | 是 | 要创建的语音。`voice.model` 为可选；若省略，服务会选择默认的语音创建模型。[`Voice`](/api-reference/voices/create-voice#Resource:Voice) 上的仅输出字段（`id`、`key`、`expire_time`、`usage`）若被设置将被忽略。 |
| `store` | `boolean` | 否 | 可选。所创建的语音是否由 Google 持久化保存并管理。 - 当为 `true` 时，Google 会存储该语音并返回 `Voice.id`（例如 `voice_abc123def456`），你可以获取、列出和删除该语音，并在合成请求中按 ID 引用它。已存储的语音在闲置 1 年后过期；在语音合成中使用已存储语音，或在创建另一个语音时把它作为 `base_voice` 使用，都会延长其 `expire_time`。项目受最大活跃已存储语音配额限制；超出配额会返回 `RESOURCE_EXHAUSTED`。 - 当为 `false`（默认值）时，该语音不会由 Google 存储，而是返回 `Voice.key`（例如 `voicekey_...`）供客户端存储并用于合成。当 `store` 为 `false` 时，`voice` 上的可选发现类元数据字段不会被持久化，也不会返回。 - 当 `voice.type` 为 `"prompted"` 时必须为 `true`（否则会以 `INVALID_ARGUMENT` 失败）。 |


**示例请求**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/voices \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "store": true,
    "voice": {
      "type": "prompted",
      "display_name": "Warm Narrator",
      "language_code": "en-US",
      "prompted": {
        "input": "A warm, friendly narrator voice with a calm pace."
      }
    }
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
voice = client.voices.create(
    store=True,
    voice={
        "type": "prompted",
        "display_name": "Warm Narrator",
        "language_code": "en-US",
        "prompted": {
            "input": "A warm, friendly narrator voice with a calm pace.",
        },
    },
)
print(voice.id)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const voice = await ai.voices.create({
  store: true,
  voice: {
    type: 'prompted',
    display_name: 'Warm Narrator',
    language_code: 'en-US',
    prompted: {
      input: 'A warm, friendly narrator voice with a calm pace.',
    },
  },
});
console.log(voice.id);
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_voices "google.golang.org/genai/interactions/models/voices"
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

    req := operations.CreateVoiceRequest{
        Body: gaos_voices.CreateVoiceRequest{
            Store: genai.Ptr(true),
            Voice: gaos_voices.VoiceInput{
                Type:         gaos_voices.VoiceTypePrompted,
                DisplayName:  genai.Ptr("Warm Narrator"),
                LanguageCode: genai.Ptr("en-US"),
                Prompted: &gaos_voices.PromptedVoice{
                    Input: "A warm, friendly narrator voice with a calm pace.",
                },
            },
        },
    }

    res, err := client.Voices.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Voice != nil && res.Voice.ID != nil {
        fmt.Println(*res.Voice.ID)
    }
}
```

:::


## 响应


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `VoiceType` | 是 | 语音的类型。创建语音时，必须为 `"replicated"` 或 `"prompted"`。列出语音时，还可能是 `"prebuilt"`。可选值： `replicated`：根据参考音频样本和说话人同意录音复制出的自定义语音。 `prompted`：根据自然语言文本 prompt 生成的自定义语音（可选地对 `base_voice` 进行编辑或混音）。 `prebuilt`：来自 Google 语音目录的内置系统语音（例如 `Puck`、`Charon`）。在响应中返回；创建语音时不能指定为该类型。 |
| `id` | `string` | 否 | 仅输出。该语音的唯一标识符。 - 对于由 Google 托管的自定义语音（`store = true`），这是带 `voice_` 前缀的生成 ID（例如 `voice_abc123def456`）。在获取或删除该语音时，把 `voices/{id}` 作为 `name` 传入；在语音合成期间，把 `{id}` 直接传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。 - 对于预置目录语音（列出语音时返回的 `"prebuilt"`），这是说话人名称（例如 `Puck` 或 `Charon`）。 - 当语音以 `store = false` 创建时，该字段未设置。 |
| `model` | `string` | 否 | 可选。用于设计或复制该语音的模型。如果创建语音时省略，则默认为最新支持的语音设计模型。在创建、获取或列出自定义语音（`"prompted"` 与 `"replicated"`）时返回；对于 `"prebuilt"` 语音则不设置。所创建的语音可在任何受支持的 TTS 合成模型上进行合成。 |
| `key` | `string` | 否 | 仅输出。由客户端管理的语音复制密钥（前缀为 `voicekey_`）。仅在以 `type` 为 `"replicated"` 且 `store` 为 `false` 创建语音时返回。在语音合成期间，将该密钥传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。 |
| `expire_time` | `string` | 否 | 仅输出。自定义已存储语音（`store = true`）或复制语音密钥（`store = false`）到期的时间戳。对于自定义已存储语音（`store = true`），当该语音被用于语音合成或作为创建另一个语音时的 `base_voice` 使用时，该到期时间会被延长。对于预置目录语音（`"prebuilt"`）则不设置，它们不会过期。 |
| `display_name` | `string` | 否 | 可选。用户为已存储语音（`store = true`）提供的显示名称，或预置语音的目录名称。 |
| `prompted` | `PromptedVoice` | 否 | 提示语音（prompted voice）生成的参数。当以 `type` 为 `"prompted"` 创建语音时必填。在创建、获取或列出提示语音时返回。 |
| `prompted.input` | `string` | 是 | 描述所需语音的自然语言 prompt，例如「一个中年巨型邪恶食人魔的深沉、轰鸣的男声」。 |
| `prompted.base_voice` | `string` | 否 | 可选。要编辑或混音的现有基础语音的名称或 ID。预置语音使用语音名称（例如 `Puck`），此前创建的语音使用语音 ID（例如 `voice_abc123`）。这可以是用户有权访问的任何提示语音或复制语音。当该字段存在时，`input` 描述要对基础语音所做的相对改动。 |
| `language_code` | `string` | 否 | 可选。主 BCP-47 语言标签（例如 "en-US"、"fr-FR"）。 |
| `region_code` | `string` | 否 | 可选。ISO 3166-1 alpha-2 或 UN M.49 地理区域代码（例如 "US"、"GB"、"001"）。 |
| `accent` | `string` | 否 | 可选。地区口音描述（例如「美式」、「英式」）。 |
| `persona` | `string` | 否 | 可选。预期的角色设定或角色原型（例如「温暖、友好」、「旁白」）。 |
| `context` | `string` | 否 | 可选。最佳使用场景或领域（例如「对话」、「有声书」、「新闻」）。 |
| `gender` | `string` | 否 | 可选。感知到的语音性别呈现（例如 "female"、"male"、"neutral"）。 |
| `pitch` | `Pitch` | 否 | 可选。语音音高分类。可选值： `low`：较低音高的语音。 `medium`：中等音高的语音。 `high`：较高音高的语音。 |
| `description` | `string` | 否 | 可选。对音色、个性与语调的描述性总结。 |
| `usage` | `Usage` | 否 | 仅输出。语音创建请求的 token 用量统计。仅当以 `type` 为 `"prompted"` 创建语音时的响应中填充；对于 `"replicated"` 以及获取或列出语音时不设置。 |
| `usage.total_input_tokens` | `integer` | 否 | prompt（上下文）中的 token 数量。 |
| `usage.initial_input_tokens` | `integer` | 否 | 该交互第一轮中使用的输入 token 数量。 |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_cached_tokens` | `integer` | 否 | prompt 缓存部分（缓存内容）中的 token 数量。 |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_output_tokens` | `integer` | 否 | 所有生成响应合计的 token 总数。 |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_tool_use_tokens` | `integer` | 否 | 工具使用（tool-use）prompt 中出现的 token 数量。 |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考内容 token 数量。 |
| `usage.total_tokens` | `integer` | 否 | 该交互请求的 token 总数（prompt + 响应 + 其他内部 token）。 |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding 工具计数。 |
| `usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的 grounding 工具类型。可选值： `google_search`：使用 Google 网页搜索与图片搜索的 grounding，以及 Web Grounding for Enterprise。 `google_maps`：使用 Google 地图的 grounding。 |
| `usage.grounding_tool_count.count` | `integer` | 否 | grounding 工具的计数数量。 |
| `sample_audio` | `AudioData` | 否 | 仅输出。为提示语音生成的示例音频（合成器 prompt 音频）。仅当以 `type` 为 `"prompted"` 创建或获取语音时填充；列出语音时以及对于 `"replicated"` 或 `"prebuilt"` 语音不设置。 |
| `sample_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `sample_audio.data` | `string` | 是 | 原始音频字节。 |


## 资源

### Voice

语音资源，表示你创建的自定义语音，或预置的系统语音（在列出语音时返回）。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `VoiceType` | 是 | 语音的类型。创建语音时，必须为 `"replicated"` 或 `"prompted"`。列出语音时，还可能是 `"prebuilt"`。可选值： `replicated`：根据参考音频样本和说话人同意录音复制出的自定义语音。 `prompted`：根据自然语言文本 prompt 生成的自定义语音（可选地对 `base_voice` 进行编辑或混音）。 `prebuilt`：来自 Google 语音目录的内置系统语音（例如 `Puck`、`Charon`）。在响应中返回；创建语音时不能指定为该类型。 |
| `id` | `string` | 否 | 仅输出。该语音的唯一标识符。 - 对于由 Google 托管的自定义语音（`store = true`），这是带 `voice_` 前缀的生成 ID（例如 `voice_abc123def456`）。在获取或删除该语音时，把 `voices/{id}` 作为 `name` 传入；在语音合成期间，把 `{id}` 直接传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。 - 对于预置目录语音（列出语音时返回的 `"prebuilt"`），这是说话人名称（例如 `Puck` 或 `Charon`）。 - 当语音以 `store = false` 创建时，该字段未设置。 |
| `model` | `string` | 否 | 可选。用于设计或复制该语音的模型。如果创建语音时省略，则默认为最新支持的语音设计模型。在创建、获取或列出自定义语音（`"prompted"` 与 `"replicated"`）时返回；对于 `"prebuilt"` 语音则不设置。所创建的语音可在任何受支持的 TTS 合成模型上进行合成。 |
| `key` | `string` | 否 | 仅输出。由客户端管理的语音复制密钥（前缀为 `voicekey_`）。仅在以 `type` 为 `"replicated"` 且 `store` 为 `false` 创建语音时返回。在语音合成期间，将该密钥传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。 |
| `replicated` | `ReplicatedVoice` | 否 | 仅输入。复制语音（replicated voice）生成的参数。当 `type` 为 `"replicated"` 时，在输入中必填。不会在响应中返回。 |
| `replicated.source_audio` | `AudioData` | 是 | 要复制的说话人声音的参考音频样本。必须是成年人类声音的未经修改的录音。 |
| `replicated.source_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `replicated.source_audio.data` | `string` | 是 | 原始音频字节。 |
| `replicated.consent_audio` | `AudioData` | 是 | 同一说话人朗读所需同意语句的录音，用于确认复制该语音的授权。 |
| `replicated.consent_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `replicated.consent_audio.data` | `string` | 是 | 原始音频字节。 |
| `expire_time` | `string` | 否 | 仅输出。自定义已存储语音（`store = true`）或复制语音密钥（`store = false`）到期的时间戳。对于自定义已存储语音（`store = true`），当该语音被用于语音合成或作为创建另一个语音时的 `base_voice` 使用时，该到期时间会被延长。对于预置目录语音（`"prebuilt"`）则不设置，它们不会过期。 |
| `display_name` | `string` | 否 | 可选。用户为已存储语音（`store = true`）提供的显示名称，或预置语音的目录名称。 |
| `prompted` | `PromptedVoice` | 否 | 提示语音（prompted voice）生成的参数。当以 `type` 为 `"prompted"` 创建语音时必填。在创建、获取或列出提示语音时返回。 |
| `prompted.input` | `string` | 是 | 描述所需语音的自然语言 prompt，例如「一个中年巨型邪恶食人魔的深沉、轰鸣的男声」。 |
| `prompted.base_voice` | `string` | 否 | 可选。要编辑或混音的现有基础语音的名称或 ID。预置语音使用语音名称（例如 `Puck`），此前创建的语音使用语音 ID（例如 `voice_abc123`）。这可以是用户有权访问的任何提示语音或复制语音。当该字段存在时，`input` 描述要对基础语音所做的相对改动。 |
| `language_code` | `string` | 否 | 可选。主 BCP-47 语言标签（例如 "en-US"、"fr-FR"）。 |
| `region_code` | `string` | 否 | 可选。ISO 3166-1 alpha-2 或 UN M.49 地理区域代码（例如 "US"、"GB"、"001"）。 |
| `accent` | `string` | 否 | 可选。地区口音描述（例如「美式」、「英式」）。 |
| `persona` | `string` | 否 | 可选。预期的角色设定或角色原型（例如「温暖、友好」、「旁白」）。 |
| `context` | `string` | 否 | 可选。最佳使用场景或领域（例如「对话」、「有声书」、「新闻」）。 |
| `gender` | `string` | 否 | 可选。感知到的语音性别呈现（例如 "female"、"male"、"neutral"）。 |
| `pitch` | `Pitch` | 否 | 可选。语音音高分类。可选值： `low`：较低音高的语音。 `medium`：中等音高的语音。 `high`：较高音高的语音。 |
| `description` | `string` | 否 | 可选。对音色、个性与语调的描述性总结。 |
| `usage` | `Usage` | 否 | 仅输出。语音创建请求的 token 用量统计。仅当以 `type` 为 `"prompted"` 创建语音时的响应中填充；对于 `"replicated"` 以及获取或列出语音时不设置。 |
| `usage.total_input_tokens` | `integer` | 否 | prompt（上下文）中的 token 数量。 |
| `usage.initial_input_tokens` | `integer` | 否 | 该交互第一轮中使用的输入 token 数量。 |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_cached_tokens` | `integer` | 否 | prompt 缓存部分（缓存内容）中的 token 数量。 |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_output_tokens` | `integer` | 否 | 所有生成响应合计的 token 总数。 |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_tool_use_tokens` | `integer` | 否 | 工具使用（tool-use）prompt 中出现的 token 数量。 |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考内容 token 数量。 |
| `usage.total_tokens` | `integer` | 否 | 该交互请求的 token 总数（prompt + 响应 + 其他内部 token）。 |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding 工具计数。 |
| `usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的 grounding 工具类型。可选值： `google_search`：使用 Google 网页搜索与图片搜索的 grounding，以及 Web Grounding for Enterprise。 `google_maps`：使用 Google 地图的 grounding。 |
| `usage.grounding_tool_count.count` | `integer` | 否 | grounding 工具的计数数量。 |
| `sample_audio` | `AudioData` | 否 | 仅输出。为提示语音生成的示例音频（合成器 prompt 音频）。仅当以 `type` 为 `"prompted"` 创建或获取语音时填充；列出语音时以及对于 `"replicated"` 或 `"prebuilt"` 语音不设置。 |
| `sample_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `sample_audio.data` | `string` | 是 | 原始音频字节。 |
