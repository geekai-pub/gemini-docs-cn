---
title: 语音概览
description: 语音（Voices）API 概览：方法索引与 Voice 资源模型（语音类型、复刻参数、用量统计等）字段说明的中文翻译。
updated: 2026-12-11
---


:::note
该 API 处于 Beta 阶段，接口位于 `/v1beta/` 路径下。
:::


**Voices API** 允许你通过自然语言 prompt（Voice Design，语音设计）或通过参考音频与说话人同意录音（Voice Replication，语音复刻）创建自定义语音，还可以列出、获取和管理用于文本转语音（TTS）合成的自定义语音与预置语音。

## 方法


| 方法 | HTTP 请求 |
| --- | --- |
| [创建语音](/api-reference/voices/create-voice) | `POST``/v1beta/voices` 从自然语言 prompt（`VOICE_TYPE_PROMPTED`）或从参考音频与同意录音（`VOICE_TYPE_REPLICATED`）创建自定义语音。 |
| [列出语音](/api-reference/voices/list-voices) | `GET``/v1beta/voices` 列出调用方拥有的自定义存储语音（最新创建在前），随后是来自 Google 语音目录的预置系统语音。 |
| [获取语音](/api-reference/voices/get-voice) | `GET``/v1beta/voices/{voicesId}` 按资源名获取自定义存储语音（`store = true`）。 |
| [删除语音](/api-reference/voices/delete-voice) | `DELETE``/v1beta/voices/{voicesId}` 按资源名删除自定义存储语音（`store = true`）。 |


## 资源

### Voice  

Voice 资源，表示你创建的自定义语音，或
预置的系统语音（在列出语音时返回）。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `VoiceType` | 是 | 语音类型。创建语音时必须是 `"replicated"` 或 `"prompted"`；列出语音时也可能是 `"prebuilt"`。可选值： `replicated`：基于参考音频样本与说话人同意录音复刻的自定义语音。 `prompted`：由自然语言文本 prompt 生成的自定义语音（可选地对 `base_voice` 进行编辑或混音）。 `prebuilt`：来自 Google 语音目录的内置系统语音（例如 `Puck`、`Charon`）。该值会出现在响应中；创建语音时不能将其指定为类型。 |
| `id` | `string` | 否 | 仅输出。该语音的唯一标识符。- 对于由 Google 托管的自定义语音（`store = true`），这是以 `voice_` 为前缀生成的 ID（例如 `voice_abc123def456`）。获取或删除该语音时，请将 `voices/{id}` 作为 `name` 传入；进行语音合成时，请直接将 `{id}` 传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。- 对于预置目录语音（列出语音时返回的 `"prebuilt"`），这是说话人名称（例如 `Puck` 或 `Charon`）。- 当语音以 `store = false` 创建时，该字段未设置。 |
| `model` | `string` | 否 | 可选。用于设计或复刻该语音的模型。创建语音时若省略，默认为最新支持的语音设计模型。在创建、获取或列出自定义语音（`"prompted"` 与 `"replicated"`）时返回；对于 `"prebuilt"` 语音该字段未设置。创建出的语音可以在任意受支持的 TTS 合成模型上合成。 |
| `key` | `string` | 否 | 仅输出。由客户端管理的语音复刻密钥（前缀为 `voicekey_`）。仅当以 `type` 为 `"replicated"` 且 `store` 为 `false` 创建语音时返回。合成语音时请将该密钥传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。 |
| `replicated` | `ReplicatedVoice` | 否 | 仅输入。复刻语音生成的参数。当 `type` 为 `"replicated"` 时，在输入中必填。不会在响应中返回。 |
| `replicated.source_audio` | `AudioData` | 是 | 要复刻的说话人语音的参考音频样本。必须是未经修改的成年真人语音录音。 |
| `replicated.source_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `replicated.source_audio.data` | `string` | 是 | 原始音频字节。 |
| `replicated.consent_audio` | `AudioData` | 是 | 同一说话人朗读所需同意语句的录音，用于确认其授权复刻该语音。 |
| `replicated.consent_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `replicated.consent_audio.data` | `string` | 是 | 原始音频字节。 |
| `expire_time` | `string` | 否 | 仅输出。自定义存储语音（`store = true`）或复刻语音密钥（`store = false`）的过期时间戳。对于自定义存储语音（`store = true`），当该语音被用于语音合成，或在创建其他语音时作为 `base_voice` 使用时，该过期时间会延长。对于不会过期的预置目录语音（`"prebuilt"`），该字段未设置。 |
| `display_name` | `string` | 否 | 可选。用户为存储语音（`store = true`）提供的显示名称，或预置语音的目录名称。 |
| `prompted` | `PromptedVoice` | 否 | 提示语音（prompted）生成的参数。以 `type` 为 `"prompted"` 创建语音时必填。在创建、获取或列出提示语音时返回。 |
| `prompted.input` | `string` | 是 | 描述所需语音的自然语言 prompt，例如 “A deep, booming male voice of a massive evil ogre in his middle years.”（一个中年庞大邪恶食人魔低沉浑厚的男声）。 |
| `prompted.base_voice` | `string` | 否 | 可选。要编辑或混音的基础语音的名称或 ID。预置语音请使用语音名称（例如 `Puck`），此前创建的自定义语音请使用语音 ID（例如 `voice_abc123`）。它可以是用户有权访问的任意提示语音或复刻语音。提供该字段时，`input` 描述的是要对该基础语音做出的相对调整。 |
| `language_code` | `string` | 否 | 可选。主要的 BCP-47 语言标签（例如 "en-US"、"fr-FR"）。 |
| `region_code` | `string` | 否 | 可选。ISO 3166-1 alpha-2 或 UN M.49 地理区域代码（例如 "US"、"GB"、"001"）。 |
| `accent` | `string` | 否 | 可选。地区口音描述（例如 "American"、"British"）。 |
| `persona` | `string` | 否 | 可选。预期的人设或角色原型（例如 "Warm, Friendly"、"Narrator"）。 |
| `context` | `string` | 否 | 可选。最佳使用场景或领域（例如 "Conversational"、"Audiobook"、"News"）。 |
| `gender` | `string` | 否 | 可选。语音听感上的性别呈现（例如 "female"、"male"、"neutral"）。 |
| `pitch` | `Pitch` | 否 | 可选。语音音高分类。可选值： `low`：较低音高的语音。 `medium`：中等音高的语音。 `high`：较高音高的语音。 |
| `description` | `string` | 否 | 可选。对音色、个性与语调的描述性摘要。 |
| `usage` | `Usage` | 否 | 仅输出。语音创建请求的 token 用量统计。仅在以 `type` 为 `"prompted"` 创建语音时的响应中填写；对 `"replicated"` 以及获取或列出语音时该字段未设置。 |
| `usage.total_input_tokens` | `integer` | 否 | prompt（上下文）中的 tokens 数量。 |
| `usage.initial_input_tokens` | `integer` | 否 | 本次交互第一轮使用的输入 tokens 数量。 |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图片。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 tokens 数量。 |
| `usage.total_cached_tokens` | `integer` | 否 | prompt 中被缓存部分（缓存内容）的 tokens 数量。 |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图片。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 tokens 数量。 |
| `usage.total_output_tokens` | `integer` | 否 | 所有已生成响应的 tokens 总数。 |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图片。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 tokens 数量。 |
| `usage.total_tool_use_tokens` | `integer` | 否 | 工具使用 prompt 中出现的 tokens 数量。 |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图片。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 tokens 数量。 |
| `usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考 tokens 数量。 |
| `usage.total_tokens` | `integer` | 否 | 交互请求的 token 总数（prompt + 响应 + 其他内部 tokens）。 |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding 工具计数。 |
| `usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的 grounding 工具类型。可选值： `google_search`：使用 Google 网页搜索与图片搜索进行 grounding，以及企业版 Web Grounding。 `google_maps`：使用 Google 地图进行 grounding。 |
| `usage.grounding_tool_count.count` | `integer` | 否 | grounding 工具的计数数量。 |
| `sample_audio` | `AudioData` | 否 | 仅输出。为提示语音生成的示例音频（合成器 prompt 音频）。仅当以 `type` 为 `"prompted"` 创建或获取语音时填写；列出语音时以及对于 `"replicated"` 或 `"prebuilt"` 语音该字段未设置。 |
| `sample_audio.mime_type` | `string` | 是 | 音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。 |
| `sample_audio.data` | `string` | 是 | 原始音频字节。 |
