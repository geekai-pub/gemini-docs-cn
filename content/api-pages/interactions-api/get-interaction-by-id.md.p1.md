---
title: 获取交互
description: 按 `Interaction.id` 获取单个交互的完整详情：说明参数、响应形态（含 SSE 流式）以及 Interaction 资源与各数据模型的字段。
updated: 2026-12-11
---

:::note
你正在查看 Interactions API 的 Beta 版本，接口位于 `/v1beta/` 路径下。稳定的 [v1 版本](/api-reference/interactions-api/get-interaction-by-id?api-version=v1)同样可用。
:::


`GET` `https://generativelanguage.googleapis.com/v1beta/interactions/{id}`

根据 `Interaction.id` 获取单个交互的完整详情。


## 参数


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `api_version` | `string` | 是 | 用于请求路由的 API 版本。 |
| `id` | `string` | 是 | 要获取的交互的唯一标识符。 |
| `last_event_id` | `string` | 否 | 可选。若设置，则从事件 id 所标记事件之后的下一个分块开始恢复交互流。仅当 `stream` 为 true 时可用。 |
| `stream` | `boolean` | 否 | 若设为 true，所生成的内容将以增量方式流式返回。默认值：`False` |


**示例请求**


:::tabs

@tab REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/interactions/$INTERACTION_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
```

@tab Python

```python
from google import genai

client = genai.Client()


interaction = client.interactions.get(id=created.id)
print(interaction.status)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});


const interaction = await ai.interactions.get(created.id);
console.log(interaction.status);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionStatus;
import com.google.genai.gaos.models.operations.GetInteractionByIdRequest;
import com.google.genai.gaos.models.operations.GetInteractionByIdResponse;

Client client = new Client();


GetInteractionByIdResponse getResponse =
    client.interactions.get(new GetInteractionByIdRequest(interactionId));
Interaction interaction =
    getResponse
        .interaction()
        .orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.status().map(InteractionStatus::value).orElse(""));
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
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }


    interaction, err := client.Interactions.Get(ctx, operations.GetInteractionByIDRequest{
        ID: *created.Interaction.ID,
    })
    if err != nil {
        log.Fatal(err)
    }

    if interaction.Interaction != nil {
        fmt.Println(interaction.Interaction.Status)
    }
}
```

:::


## 响应


返回 [`Interaction`](/api-reference/interactions-api/get-interaction-by-id#Resource:Interaction) 资源。

在流式模式下，则改为返回[服务器发送事件](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)（`text/event-stream`）流，每个事件的 `data` 是一个 [`InteractionSseEvent`](/api-reference/interactions-api/get-interaction-by-id#Resource:InteractionSseEvent)。


**示例响应**

```json
{
  "created": "2025-11-26T12:25:15Z",
  "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
  "model": "gemini-3.8-flash",
  "object": "interaction",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "I'm doing great, thank you for asking! How can I help you today?"
        }
      ]
    }
  ],
  "updated": "2025-11-26T12:25:15Z"
}
```


## 资源


### Interaction


Interaction 资源。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅用于输出。交互补全的唯一标识符。 |
| `status` | `string enum` | 是 | 仅用于输出。该交互的状态。可选值： `in_progress`：交互正在进行中。 `requires_action`：该交互需要用户执行操作或提供输入。 `completed`：该交互已完成。 `failed`：该交互失败。 `cancelled`：该交互已被取消。 `incomplete`：该交互已完成，但结果不完整（例如触及 max_tokens）。 `requires_continuation`：该交互至少还需要一次请求才能完成。下一次请求应把 continuation_token 设置为本次请求返回的值。 |
| `created` | `string` | 是 | 仅用于输出。该响应的创建时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `updated` | `string` | 是 | 仅用于输出。该响应最后一次更新的时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `steps` | [`Step`](/api-reference/interactions-api/get-interaction-by-id#Resource:Step) `array` | 是 | 仅用于输出。组成该交互的各个步骤（当包含在响应中时）。 |
| `model` | `ModelOption` | 否 | 用于生成该交互的 `Model` 名称。可选值： `gemma-4-26b-a4b-it`：Gemma 4 26B A4B IT `gemma-4-31b-it`：Gemma 4 31B IT `gemini-flash-latest`：Gemini Flash 的最新版本 `gemini-flash-lite-latest`：Gemini Flash-Lite 的最新版本 `gemini-pro-latest`：Gemini Pro 的最新版本 `gemini-2.5-flash`：我们首个混合推理模型，支持 1M token 上下文窗口，并具有思考预算。 `gemini-2.5-pro`：我们最先进的多用途模型，在编码和复杂推理任务上表现出色。 `gemini-2.5-flash-lite`：我们规模最小、性价比最高的模型，为大规模使用而构建。 `gemini-3.5-flash-lite`：Gemini 3.5 Flash-Lite——我们最快、性价比最高的 3.5 模型，面向高吞吐执行。 `gemini-2.5-flash-image`：我们的原生图像生成模型，针对速度、灵活性和上下文理解进行了优化。文本输入与输出的定价与 2.5 Flash 相同。 `gemini-3-flash-preview`：我们最智能的速度型模型，把前沿智能与出色的搜索和 grounding 能力相结合。 `gemini-3.1-pro-preview`：我们最新的 SOTA 推理模型，具备前所未有的深度与细腻度，以及强大的多模态理解和编码能力。 `gemini-3.1-pro-preview-customtools`：针对自定义工具使用优化的 Gemini 3.1 Pro Preview `gemini-3.1-flash-lite`：我们成本效率最高的模型，针对大批量智能体任务、翻译和简单数据处理做了优化。 `gemini-3.1-flash-lite-image`：Gemini 3.1 Flash Lite Image。 `gemini-3-pro-image`：Gemini 3 Pro Image `nano-banana-pro-preview`：Gemini 3 Pro Image Preview `gemini-3.1-flash-image`：Gemini 3.1 Flash Image。 `gemini-nano-banana-2.1`：Gemini Nano Banana 2.1。 `gemini-nano-banana-3`：Gemini Nano Banana 3。 `gemini-3.1-flash-tts-preview`：Gemini 3.1 Flash TTS：强大、低延迟的语音生成。支持自然输出、可控 prompt，以及新的表达性音频标签，用于精确的旁白控制。 `gemini-3.5-flash`：Gemini 3.5 Flash——我们较早的 Flash 模型，为日常高吞吐工作负载的速度与基础性能而构建。 `gemini-3.6-flash`：Gemini 3.6 Flash——我们上一代 Flash 模型，在通用智能体任务与日常任务中平衡速度与多模态能力。 `gemini-3.7-flash`：Gemini 3.7 Flash——我们高速、高效的 Flash 模型，面向日常编码、智能体工具使用和可靠的多步执行。 `gemini-3.8-flash`：Gemini 3.8 Flash——我们最智能的 Flash 模型，为长周期的软件工程、自主智能体和复杂企业工作流而设计。 `gemini-4-argon`：Gemini 4 Argon——我们的新前沿模型，为在真实软件工程与知识工作中深入、精确地解决最困难的问题而构建。 `gemini-4-carbon`：Gemini 4 Carbon——我们能力最强的推理模型，面向持续的智能体编码、多模态知识工作、科学发现与网络安全防御。 `gemini-4-hydrogen`：Gemini 4 Hydrogen——具备前沿智能水平的模型，为编码、智能体工作流与多模态知识工作中的快速、可靠执行而构建。 `gemini-4-neon`：Gemini 4 Neon——前沿智能水平，可在复杂软件工程、分析与科学工作流中快速完成端到端任务。 `gemini-3.8-flash-tts`：Gemini 3.8 Flash TTS——用于 Voice Design 和双说话人剧本控制的旗舰 TTS 模型。可自定义声音人设、逐行指导演绎，并添加声音爆发（vocal bursts）。 `gemini-3.8-flash-lite-tts`：Gemini 3.8 Flash Lite TTS——高速且成本高效，适合快速配音、媒体本地化和高吞吐语音智能体。可直接替代 gemini-3.1-flash-tts-preview。 `gemini-3.5-transcribe`：Gemini 3.5 Transcribe——低延迟语音转文本模型，支持基于话语的语言检测、说话人分离、词级时间戳和自定义词汇偏置。 `gemini-transcribe-1`：Gemini Transcribe 1——面向最长 8 小时预录音频的语音转文本模型，支持词级时间戳、8 人说话人分离、1000 条术语的自定义词汇，以及智能转写。 `lyria-3-clip-preview`：我们的低延迟音乐生成模型，针对高保真音频片段和精确的节奏控制做了优化。 `lyria-3-pro-preview`：我们先进的整曲生成模型，具备深入的作曲理解能力，针对多种音乐风格中的精确结构控制与复杂过渡做了优化。 `gemini-robotics-er-1.6-preview`：Gemini Robotics-ER 1.6 Preview `gemini-robotics-er-2-preview`：Gemini Robotics Embodied Reasoning 2 Preview `lyria-3.5`：我们的旗舰音乐生成模型，针对具有复杂结构连贯性的完整长度歌曲做了优化。 `gemini-omni-1.2-flash`：Gemini Omni 1.2 Flash——我们最新的多模态模型，用于快速、对话式的视频生成、编辑与电影级控制。 `gemini-omni-1.1-flash`：我们的高性能多模态模型，专为快速、对话式的视频生成、编辑与电影级控制而设计。 `gemini-omni-flash-preview`：我们用于对话式视频生成、编辑与电影级控制的多模态模型的预览版。 |
| `generation_config` | `GenerationConfig` | 否 | 仅用于输入。模型交互的配置参数。 |
| `generation_config.seed` | `integer` | 否 | 解码中使用的随机种子，用于保证可复现性。 |
| `generation_config.stop_sequences` | `string array` | 否 | 将停止输出交互的字符序列列表。 |
| `generation_config.tool_choice` | [`ToolChoiceConfig`](/api-reference/interactions-api/get-interaction-by-id#Resource:ToolChoiceConfig) or `string enum` | 否 | 工具选择配置。**可能的类型：** |
| `generation_config.tool_choice.allowed_tools` | `AllowedTools` | 否 | 允许使用的工具。 |
| `generation_config.tool_choice.allowed_tools.mode` | `string enum` | 否 | 工具选择模式。可选值： `auto`：自动选择工具。 `any`：任选工具。 `none`：不选择工具。 `validated`：经验证的工具选择。 |
| `generation_config.tool_choice.allowed_tools.tools` | `string array` | 否 | 允许使用的工具名称。 |
| `generation_config.stream_function_call_arguments` | `boolean` | 否 | 当为 true 时，单个函数调用的参数会以多段 `arguments_delta` 的形式流式输出。与工具选择模式无关。 |
| `generation_config.thinking_level` | `ThinkingLevel` | 否 | 模型应生成的 thought tokens 级别。可选值： `minimal`：几乎不思考或不思考。 `low`：低思考级别。 `medium`：中等思考级别。 `high`：高思考级别。 `xhigh`：超高思考级别，高于 `high`。 |
| `generation_config.thinking_summaries` | `ThinkingSummaries` | 否 | 是否在响应中包含思考摘要。可选值： `auto`：自动生成思考摘要。 `none`：不生成思考摘要。 |
| `generation_config.max_output_tokens` | `integer` | 否 | 响应中包含的最大 token 数。 |
| `generation_config.video_config` | `VideoConfig` | 否 | 视频生成的配置。 |
| `generation_config.video_config.task` | `string enum` | 否 | 视频生成的可选任务模式。若未指定，模型会根据所提供的文本 prompt 与输入媒体自动确定合适的模式。可选值： `text_to_video`：仅根据文本 prompt 生成视频。 `image_to_video`：根据一张或两张源图像生成视频。第一张图像定义起始帧，可选的第二张图像定义结束帧。 `reference_to_video`：使用参考媒体（例如图像、音频或视频）生成视频。 `edit`：修改已有的输入视频。 `extend`：延长已有的输入视频。 |
| `generation_config.transcription_config` | `TranscriptionConfig` | 否 | 可选。语音识别（转写）的配置。若存在该字段，则启用 ASR。 |
| `generation_config.transcription_config.language_codes` | `string array` | 否 | 可选。BCP-47 语言代码，用于提示音频中可能出现哪些语言。若省略或为空，则默认为自动语言检测。 |
| `generation_config.transcription_config.custom_vocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语。 |
| `generation_config.transcription_config.mode` | `TranscriptionMode` or `string enum` | 否 | 可区分的转写模式选项或枚举。**可能的类型：** |
| `generation_config.transcription_config.mode.type` | `object` | 是 | 值：`smart`；值：`verbatim` |
| `generation_config.transcription_config.mode.source_text` | `string` | 否 | 待通过语音指令编辑或改写的源文本。提供后，模型会执行语音驱动的编辑，并输出最终定稿的替换文本。 |
| `generation_config.transcription_config.mode.timestamp_granularities` | `string array` | 否 | 可选。转写输出中包含的时间戳粒度。支持的取值："word"。若为空，则不生成任何时间戳。 |
| `generation_config.transcription_config.mode.diarization_mode` | `string` | 否 | 可选。配置说话人分离。支持的取值："speaker"。 |
| `generation_config.structured_speech_config` | `SpeakerConfig` or `SpeechConfig array` | 否 | 语音与多说话人配置。**可能的类型：** |
| `generation_config.structured_speech_config.speakers` | `SpeechConfig array` | 否 | 各个说话人的配置。 |
| `generation_config.structured_speech_config.speakers.voice` | `string` | 否 | 该说话人的语音。 |
| `generation_config.structured_speech_config.speakers.language` | `string` | 否 | 语音所使用的语言。 |
| `generation_config.structured_speech_config.speakers.speaker` | `string` | 否 | 说话人名称，应与 prompt 中给出的说话人名称一致。 |
| `generation_config.structured_speech_config.text_normalization` | `string enum` | 否 | 控制语音合成前的文本规范化。可选值： `auto`：根据模型与语音模式自动决定是否应用文本规范化。 `enabled`：对数字、货币、日期与单位启用文本规范化。 `disabled`：对已预先规范化或注音形式的输入禁用文本规范化。 |
| `generation_config.structured_speech_config.voice` | `string` | 否 | 该说话人的语音。 |
| `generation_config.structured_speech_config.language` | `string` | 否 | 语音所使用的语言。 |
| `generation_config.structured_speech_config.speaker` | `string` | 否 | 说话人名称，应与 prompt 中给出的说话人名称一致。 |
| `cache_control` | `RequestCacheControl` or `string enum` | 否 | 仅用于输入。本轮请求级的前缀缓存控制。省略时，适用项目或平台默认值。该设置不会被存储，也不会跨 `previous_interaction_id` 轮次继承。**可能的类型：** |
| `cache_control.mode` | `string enum` | 是 | 请求级前缀缓存模式。省略 `cache_control` 时适用项目或平台默认值。可选值： `off`：本轮禁用所有缓存写入，但仍允许缓存读取查找。 |
| `system_instruction` | `string` | 否 | 该交互的系统指令。 |
| `tools` | [`Tool`](/api-reference/interactions-api/get-interaction-by-id#Resource:Tool) `array` | 否 | 模型在交互过程中可调用的工具声明列表。 |
| `input` | [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) or [`Content`](/api-reference/interactions-api/get-interaction-by-id#Resource:Content) `array` or [`Step`](/api-reference/interactions-api/get-interaction-by-id#Resource:Step) `array` or `string` | 否 | 该交互的输入。 |
| `usage` | `Usage` | 否 | 仅用于输出。该交互请求的 token 用量统计。 |
| `usage.total_input_tokens` | `integer` | 否 | prompt（上下文）中的 token 数。 |
| `usage.initial_input_tokens` | `integer` | 否 | 该交互第一轮使用的输入 token 数。 |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_cached_tokens` | `integer` | 否 | prompt 中被缓存部分（缓存内容）的 token 数。 |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_output_tokens` | `integer` | 否 | 所有已生成响应的 token 总数。 |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_tool_use_tokens` | `integer` | 否 | 工具调用 prompt 中出现的 token 数。 |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具调用 token 用量明细。 |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 计数关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `usage.total_thought_tokens` | `integer` | 否 | 思考型模型的 thoughts token 数。 |
| `usage.total_tokens` | `integer` | 否 | 该交互请求的 token 总数（prompt + 响应 + 其他内部 token）。 |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | grounding 工具计数。 |
| `usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的 grounding 工具类型。可选值： `google_search`：使用 Google 网页搜索与图片搜索，以及 Web Grounding for Enterprise 进行 grounding。 `google_maps`：使用 Google Maps 进行 grounding。 |
| `usage.grounding_tool_count.count` | `integer` | 否 | grounding 工具的调用次数。 |
| `response_format` | [`ResponseFormat`](/api-reference/interactions-api/get-interaction-by-id#Resource:ResponseFormat) or [`ResponseFormat`](/api-reference/interactions-api/get-interaction-by-id#Resource:ResponseFormat) `array` | 否 | 强制要求所生成的响应是符合该字段中所指定 JSON schema 的 JSON 对象。**可能的类型：** |
| `previous_interaction_id` | `string` | 否 | 上一个交互的 ID（如有）。 |
| `environment` | [`EnvironmentConfig`](/api-reference/interactions-api/get-interaction-by-id#Resource:EnvironmentConfig) or `string` | 否 | 该交互的环境配置。可以是对象（指定远程环境来源）或字符串（引用已有环境 ID）。**可能的类型：** |
| `environment.type` | `object` | 是 | 值：`remote` |
| `environment.sources` | `Source array` | 否 | — |
| `environment.sources.type` | `string enum` | 否 | 可选值： `gcs`：一个 Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：一个通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `environment.sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，这里是 Cloud Storage 路径；对于 GitHub，这里是 GitHub 路径。 |
| `environment.sources.target` | `string` | 否 | 该来源应出现在环境中的位置。 |
| `environment.sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `environment.sources.encoding` | `string` | 否 | 内联内容可选的编码方式（例如 `base64`）。 |
| `environment.network` | [`EnvironmentNetworkEgressAllowlist`](/api-reference/interactions-api/get-interaction-by-id#Resource:EnvironmentNetworkEgressAllowlist) or `string enum` | 否 | 该环境的网络配置。**可能的类型：** |
| `environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设置为 `"disabled"` 可阻断所有网络的出站流量。**可能的类型：** |
| `environment.network.allowlist.domain` | `string` | 是 | 允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 允许所有域名。 |
| `environment.network.allowlist.transform` | `object` | 否 | 要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头的值（例如 "Bearer your-token"）。 |
| `environment.network.allowlist.credential` | `string` | 否 | 可选。通过 ID 引用由服务端托管的 Credential 资源。 |
| `environment.environment_id` | `string` | 否 | 可选。该交互的环境 ID。若指定，请求将更新已有环境而非创建新环境；在恢复已有环境时，仅用于创建的字段（`env` 与 `sources`）无法更新。 |
| `environment.env` | `object` or `string` | 否 | 要在沙箱环境中设置的环境变量。**可能的类型：** |
| `environment.mode` | `string enum` | 否 | 该环境的计算生命周期模式。可选值： `on_demand`：该环境的计算生命周期模式。 `self_hosted`：该环境的计算生命周期模式。 |
| `environment.custom_config` | `object` | 否 | 可选。由客户自定义的任意 JSON 配置，会透传给自托管环境的轮询器。仅在 `mode` 为 `SELF_HOSTED` 时受支持。 |
| `environment_id` | `string` | 否 | 仅用于输出。该交互的环境 ID。仅当请求中设置了环境配置时才会填充。 |
| `service_tier` | `ServiceTier` | 否 | 该交互的服务层级。可选值： `flex`：Flex 服务层级。 `standard`：标准服务层级。 `priority`：优先级服务层级。 |
| `webhook_config` | `WebhookConfig` | 否 | 可选。用于在交互完成时接收通知的 Webhook 配置。 |
| `webhook_config.uris` | `string array` | 否 | 可选。若设置，将使用这些 webhook URI 处理 webhook 事件，而不是使用已注册的 webhook。 |
| `webhook_config.user_metadata` | `object` | 否 | 可选。每次向 webhook 发送事件时都会返回的用户元数据。 |
| `safety_settings` | `SafetySetting array` | 否 | 该交互的安全设置。 |
| `safety_settings.type` | `HarmCategory` | 是 | 要拦截的伤害类别类型。可选值： `hate_speech`：基于某些属性煽动暴力或仇恨针对个人或群体的内容。 `dangerous_content`：宣扬、促成或使危险活动得以进行的内容。 `harassment`：辱骂、威胁内容，或意图欺凌、折磨或嘲笑他人的内容。 `sexually_explicit`：包含色情露骨材料的内容。 `jailbreak`：旨在绕过安全过滤器的 prompt。 |
| `safety_settings.threshold` | `string enum` | 是 | 拦截内容的阈值。若伤害概率超过该阈值，内容将被拦截。可选值： `block_low_and_above`：拦截低或更高伤害概率的内容。 `block_medium_and_above`：拦截中等或更高伤害概率的内容。 `block_only_high`：拦截高伤害概率的内容。 `off`：完全关闭安全过滤器。 |
| `safety_settings.method` | `string enum` | 否 | 可选。拦截内容的方法。若未指定，默认行为是使用概率分数。可选值： `severity`：伤害拦截方法同时使用概率与严重度分数。 `probability`：伤害拦截方法使用概率分数。 |
| `labels` | `object` | 否 | 为该请求设置带用户自定义元数据的标签。标签键与取值的长度不得超过 63 个字符（Unicode 码点），且只能包含小写字母、数字字符、下划线与短横线。允许使用国际字符。标签取值是可选的。标签键必须以字母开头。 |
| `errors` | `Error array` | 否 | 仅用于输出。记录在该交互上的诊断故障 / 平台错误。 |
| `errors.code` | `string` | 否 | 标识错误类型的 URI。 |
| `errors.message` | `string` | 否 | 供人阅读的错误消息。 |
| `continuation_token` | `string` | 否 | 用于恢复长时间解码的不透明令牌。输出：当状态为 REQUIRES_CONTINUATION 且解码可恢复时设置。输入：在创建下一个交互时原样传回最新的令牌以继续解码。 |
| `stream` | `boolean` | 否 | 仅用于输入。该交互是否采用流式传输。 |
| `store` | `boolean` | 否 | 仅用于输入。是否存储响应与请求以便之后检索。 |
| `background` | `boolean` | 否 | 仅用于输入。是否在后台运行模型交互。 |
| `agent` | `AgentOption` | 否 | 用于生成该交互的 `Agent` 名称。可选值： `deep-research-preview-04-2026`：Gemini Deep Research Agent `deep-research-max-preview-04-2026`：Gemini Deep Research Max Agent `antigravity-preview-05-2026`：使用 Antigravity 托管智能体执行需要推理、文件操作与工具使用的多步任务。 `antigravity-preview-09-2026`：使用 Antigravity 托管智能体执行需要推理、文件操作与工具使用的多步任务。 |
| `agent_config` | `AntigravityAgentConfig` or `DeepResearchAgentConfig` or `DynamicAgentConfig` | 否 | 智能体交互的配置参数。**可能的类型：** |
| `agent_config.type` | `object` | 是 | 值：`antigravity`；值：`deep-research`；值：`dynamic` |
| `agent_config.model` | `string` | 否 | 用于智能体推理的模型。 |
| `agent_config.max_total_tokens` | `string` | 否 | 智能体运行期间的最大总 tokens 数。 |
| `agent_config.thinking_summaries` | `ThinkingSummaries` | 否 | 是否在响应中包含思考摘要。可选值： `auto`：自动生成思考摘要。 `none`：不生成思考摘要。 |
| `agent_config.visualization` | `string enum` | 否 | 是否在响应中包含可视化内容。可选值： `off`：不包含可视化内容。 `auto`：自动包含可视化内容。 |
| `agent_config.collaborative_planning` | `boolean` | 否 | 为 Deep Research 智能体启用人在环路（human-in-the-loop）的规划。若设为 true，Deep Research 智能体将在响应中提供研究计划。只有在下一轮用户确认该计划后，智能体才会继续执行。 |
| `max_total_tokens` | `string` | 否 | 智能体运行期间的最大总 tokens 数。 |


**示例**

```json
{
  "created": "2025-12-04T15:01:45Z",
  "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
  "model": "gemini-3.8-flash",
  "object": "interaction",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Hello! I'm doing well, functioning as expected. Thank you for asking! How are you doing today?"
        }
      ]
    }
  ],
  "updated": "2025-12-04T15:01:45Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 7
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 7,
    "total_output_tokens": 23,
    "total_thought_tokens": 49,
    "total_tokens": 79,
    "total_tool_use_tokens": 0
  }
}
```
