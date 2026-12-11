---
title: 获取语音
description: 按资源名称获取自定义的已存储语音，并返回语音类型、属性与用量信息。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段，端点位于 `/v1beta/` 下。
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/voices/{voicesId}`

按资源名称获取自定义的已存储语音（`store = true`）。
预构建的目录语音（`VOICE_TYPE_PREBUILT`）无法通过此方式获取；
请改用列出语音的接口。


## 请求参数  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `voicesId` | `string` | 是 | 要获取的自定义已存储语音的资源名称（例如 `voices/voice_abc123def456`）。 |


**请求示例** 


:::tabs

@tab REST

```sh
curl -X GET https://generativelanguage.googleapis.com/v1beta/voices/voice_abc123 \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
voice = client.voices.get(id="voice_abc123")
print(voice.id, voice.display_name)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const voice = await ai.voices.get('voice_abc123');
console.log(voice.id, voice.display_name);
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

    res, err := client.Voices.Get(ctx, operations.GetVoiceRequest{
        ID: "voice_abc123",
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Voice != nil && res.Voice.ID != nil && res.Voice.DisplayName != nil {
        fmt.Println(*res.Voice.ID, *res.Voice.DisplayName)
    }
}
```

:::


## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `VoiceType` | 是 | 语音的类型。创建语音时，必须为 `"replicated"` 或 `"prompted"`。列出语音时，也可能为 `"prebuilt"`。 可选值： `replicated`：从参考音频样本和说话人同意录音复刻的自定义语音。 `prompted`：根据自然语言文本提示词生成的自定义语音（可选地编辑或混音 `base_voice`）。 `prebuilt`：Google 语音目录中的内置系统语音（例如 `Puck`、`Charon`）。在响应中返回；创建语音时不能将其指定为类型。 |
| `id` | `string` | 否 | 仅输出。语音的唯一标识符。 - 对于 Google 托管的自定义语音（`store = true`），这是以 `voice_` 为前缀的生成 ID（例如 `voice_abc123def456`）。在获取或删除语音时，将 `voices/{id}` 作为 `name` 传入；在语音合成期间，将 `{id}` 直接传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。 - 对于预构建的目录语音（列出语音时返回的 `"prebuilt"`），这是说话人名称（例如 `Puck` 或 `Charon`）。 - 当语音以 `store = false` 创建时，该字段未设置。 |
| `model` | `string` | 否 | 可选。用于设计或复刻语音的模型。若在创建语音时省略，默认使用最新的受支持语音设计模型。在创建、获取或列出自定义语音（`"prompted"` 和 `"replicated"`）时返回；对于 `"prebuilt"` 语音不设置。所创建的语音可以在任何受支持的 TTS 合成模型上合成。 |
| `key` | `string` | 否 | 仅输出。客户端管理的语音复刻密钥（前缀为 `voicekey_`）。仅当创建 `type` 为 `"replicated"` 且 `store` 为 `false` 的语音时返回。在语音合成期间，将此密钥传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。 |
| `expire_time` | `string` | 否 | 仅输出。自定义已存储语音（`store = true`）或复刻语音密钥（`store = false`）的过期时间戳。对于自定义已存储语音（`store = true`），当该语音用于语音合成或作为创建其他语音时的 `base_voice` 使用时，此过期时间会延长。对于预构建的目录语音（`"prebuilt"`）不设置，它们不会过期。 |
| `display_name` | `string` | 否 | 可选。用户为已存储语音（`store = true`）提供的显示名称，或预构建语音的目录名称。 |
| `prompted` | `PromptedVoice` | 否 | 提示词语音生成的参数。创建 `type` 为 `"prompted"` 的语音时必填。在创建、获取或列出提示词语音时返回。 |
| `prompted.input` | `string` | 是 | 描述所需语音的自然语言提示词，例如 "A deep, booming male voice of a massive evil ogre in his middle years." |
| `prompted.base_voice` | `string` | 否 | 可选。要编辑或混音的现有基础语音的名称或 ID。预构建语音使用语音名称（例如 `Puck`），先前创建的语音使用语音 ID（例如 `voice_abc123`）。可以是用户有权访问的任何提示词语音或复刻语音。存在该字段时，`input` 描述要对该基础语音进行的相对修改。 |
| `language_code` | `string` | 否 | 可选。主 BCP-47 语言标签（例如 "en-US"、"fr-FR"）。 |
| `region_code` | `string` | 否 | 可选。ISO 3166-1 alpha-2 或 UN M.49 地理区域代码（例如 "US"、"GB"、"001"）。 |
| `accent` | `string` | 否 | 可选。地区口音描述（例如 "American"、"British"）。 |
| `persona` | `string` | 否 | 可选。预期的人设或角色原型（例如 "Warm, Friendly"、"Narrator"）。 |
| `context` | `string` | 否 | 可选。最佳使用场景或领域（例如 "Conversational"、"Audiobook"、"News"）。 |
| `gender` | `string` | 否 | 可选。感知的语音性别呈现（例如 "female"、"male"、"neutral"）。 |
| `pitch` | `Pitch` | 否 | 可选。语音音高分类。 可选值： `low`：较低音高的语音。 `medium`：中等音高的语音。 `high`：较高音高的语音。 |
| `description` | `string` | 否 | 可选。对音色、个性和语调的描述性总结。 |
| `usage` | `Usage` | 否 | 仅输出。语音创建请求的令牌用量统计。仅在创建 `type` 为 `"prompted"` 的语音时于响应中填充；对于 `"replicated"` 以及获取或列出语音时不设置。 |
| `usage.total_input_tokens` | `integer` | 否 | 提示词（上下文）中的令牌数量。 |
| `usage.initial_input_tokens` | `integer` | 否 | 此交互第一轮使用的输入令牌数量。 |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入令牌用量明细。 |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与令牌计数关联的模态。 可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图片。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的令牌数量。 |
| `usage.total_cached_tokens` | `integer` | 否 | 提示词缓存部分（缓存内容）中的令牌数量。 |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存令牌用量明细。 |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与令牌计数关联的模态。 可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图片。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的令牌数量。 |
| `usage.total_output_tokens` | `integer` | 否 | 所有生成的响应中的令牌总数。 |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出令牌用量明细。 |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与令牌计数关联的模态。 可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图片。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的令牌数量。 |
| `usage.total_tool_use_tokens` | `integer` | 否 | 工具使用提示词中出现的令牌数量。 |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用令牌用量明细。 |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与令牌计数关联的模态。 可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图片。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的令牌数量。 |
| `usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考令牌数量。 |
| `usage.total_tokens` | `integer` | 否 | 交互请求的总令牌数（提示词 + 响应 + 其他内部令牌）。 |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | 接地工具计数。 |
| `usage.grounding_tool_count.type` | `string enum` | 否 | 与计数关联的接地工具类型。 可选值： `google_search`：使用 Google 网页搜索和图片搜索进行接地，以及 Web Grounding for Enterprise。 `google_maps`：使用 Google 地图进行接地。 |
| `usage.grounding_tool_count.count` | `integer` | 否 | 接地工具的数量。 |
| `sample_audio` | `AudioData` | 否 | 仅输出。为提示词语音生成的示例音频（合成器提示词音频）。仅在创建或获取 `type` 为 `"prompted"` 的语音时填充；列出语音以及 `"replicated"` 或 `"prebuilt"` 语音时不设置。 |
| `sample_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `sample_audio.data` | `string` | 是 | 原始音频字节。 |
