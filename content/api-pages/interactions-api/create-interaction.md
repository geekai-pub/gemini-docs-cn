---
title: 创建交互
description: 创建新的交互（Interaction），支持模型与智能体两种模式、多模态输入、工具调用以及流式输出。
updated: 2026-12-11
---

:::note
你正在查看 Interactions API 的 Beta 版本，端点位于 `/v1beta/` 路径下。稳定的 [v1 版本](/api-reference/interactions-api/create-interaction?api-version=v1)同样可用。
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/interactions`

创建一个新的交互。


## 请求体


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `ModelOption` | 否 | 用于生成交互的 `Model` 名称。**如果未提供 `agent`，则必填。** 可选值： `gemma-4-26b-a4b-it`：Gemma 4 26B A4B IT。 `gemma-4-31b-it`：Gemma 4 31B IT。 `gemini-flash-latest`：Gemini Flash 的最新版本。 `gemini-flash-lite-latest`：Gemini Flash-Lite 的最新版本。 `gemini-pro-latest`：Gemini Pro 的最新版本。 `gemini-2.5-flash`：我们的首个混合推理模型，支持 1M token 的上下文窗口并具有思考预算。 `gemini-2.5-pro`：我们最先进的多用途模型，擅长编码和复杂推理任务。 `gemini-2.5-flash-lite`：我们最小且最具成本效益的模型，专为大规模使用而构建。 `gemini-3.5-flash-lite`：Gemini 3.5 Flash-Lite——我们最快的、最具成本效益的 3.5 模型，适用于高吞吐量执行。 `gemini-2.5-flash-image`：我们的原生图像生成模型，针对速度、灵活性和上下文理解进行了优化。文本输入和输出的定价与 2.5 Flash 相同。 `gemini-3-flash-preview`：我们最智能的模型，为速度而构建，将前沿智能与卓越的搜索和 grounding 能力相结合。 `gemini-3.1-pro-preview`：我们最新的 SOTA 推理模型，具有前所未有的深度和细微度，以及强大的多模态理解和编码能力。 `gemini-3.1-pro-preview-customtools`：针对自定义工具使用优化的 Gemini 3.1 Pro Preview。 `gemini-3.1-flash-lite`：我们最具成本效率的模型，针对大批量智能体任务、翻译和简单数据处理进行了优化。 `gemini-3.1-flash-lite-image`：Gemini 3.1 Flash Lite Image。 `gemini-3-pro-image`：Gemini 3 Pro Image。 `nano-banana-pro-preview`：Gemini 3 Pro Image Preview。 `gemini-3.1-flash-image`：Gemini 3.1 Flash Image。 `gemini-nano-banana-2.1`：Gemini Nano Banana 2.1。 `gemini-nano-banana-3`：Gemini Nano Banana 3。 `gemini-3.1-flash-tts-preview`：Gemini 3.1 Flash TTS：强大、低延迟的语音生成。享受自然的输出、可操控的提示以及全新的表现力音频标签，实现精确的旁白控制。 `gemini-3.5-flash`：Gemini 3.5 Flash——我们较早的 Flash 模型，专为常规高吞吐量工作负载下的速度和基础性能而构建。 `gemini-3.6-flash`：Gemini 3.6 Flash——我们的上一代 Flash 模型，在通用智能体和日常任务中兼顾速度与多模态能力。 `gemini-3.7-flash`：Gemini 3.7 Flash——我们的高速、高效 Flash 模型，专为日常编码、智能体工具使用和可靠的多步执行而构建。 `gemini-3.8-flash`：Gemini 3.8 Flash——我们最智能的 Flash 模型，专为长周期软件工程、自主智能体和复杂企业工作流而设计。 `gemini-4-argon`：Gemini 4 Argon——我们的新前沿模型，旨在以深度和精度解决真实软件工程和知识工作中的最困难问题。 `gemini-4-carbon`：Gemini 4 Carbon——我们能力最强的推理模型，专为持续智能体编码、多模态知识工作、科学发现和网络安全防御而构建。 `gemini-4-hydrogen`：Gemini 4 Hydrogen——具备前沿智能水平的模型，专为编码、智能体工作流和多模态知识工作中的快速、可靠执行而构建。 `gemini-4-neon`：Gemini 4 Neon——前沿智能，可在复杂软件工程、分析和科学工作流中快速完成端到端任务。 `gemini-3.8-flash-tts`：Gemini 3.8 Flash TTS——用于语音设计和双人剧本控制的旗舰 TTS 模型。可提示自定义声音人设、逐行指导表达，并添加发声效果。 `gemini-3.8-flash-lite-tts`：Gemini 3.8 Flash Lite TTS——高速且经济高效，非常适合快速配音、媒体本地化和高吞吐量语音智能体。可直接替代 gemini-3.1-flash-tts-preview。 `gemini-3.5-transcribe`：Gemini 3.5 Transcribe——低延迟语音转文本模型，具有基于话语的语言检测、说话人区分、词级时间戳和自定义词汇偏置功能。 `gemini-transcribe-1`：Gemini Transcribe 1——用于最长 8 小时预录制音频的语音转文本模型，具有词级时间戳、8 说话人区分、1,000 词条自定义词汇和智能转写功能。 `lyria-3-clip-preview`：我们的低延迟音乐生成模型，针对高保真音频片段和精确的节奏控制进行了优化。 `lyria-3-pro-preview`：我们先进的全曲生成模型，具有深入的作曲理解能力，针对跨多种音乐风格的精确结构控制和复杂过渡进行了优化。 `gemini-robotics-er-1.6-preview`：Gemini Robotics-ER 1.6 Preview。 `gemini-robotics-er-2-preview`：Gemini Robotics Embodied Reasoning 2 Preview。 `lyria-3.5`：我们的旗舰音乐生成模型，针对具有复杂结构连贯性的全长歌曲进行了优化。 `gemini-omni-1.2-flash`：Gemini Omni 1.2 Flash——我们最新的多模态模型，用于快速、对话式的视频生成、编辑和电影级控制。 `gemini-omni-1.1-flash`：我们的高性能多模态模型，专为快速、对话式的视频生成、编辑和电影级控制而设计。 `gemini-omni-flash-preview`：我们用于对话式视频生成、编辑和电影级控制的多模态模型的预览版。 |
| `agent` | `AgentOption` | 否 | 用于生成交互的 `Agent` 名称。**如果未提供 `model`，则必填。** 可选值： `deep-research-preview-04-2026`：Gemini Deep Research 智能体。 `deep-research-max-preview-04-2026`：Gemini Deep Research Max 智能体。 `antigravity-preview-05-2026`：使用 Antigravity 托管智能体执行需要推理、文件操作和工具使用的多步骤任务。 `antigravity-preview-09-2026`：使用 Antigravity 托管智能体执行需要推理、文件操作和工具使用的多步骤任务。 |
| `input` | [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) or [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) `array` or [`Step`](/api-reference/interactions-api/create-interaction#Resource:Step) `array` or `string` | 是 | 交互的输入（`model` 和 `agent` 通用）。 |
| `generation_config` | `GenerationConfig` | 否 | **模型配置** 模型交互的配置参数。*`agent_config` 的替代方案。仅在设置了 `model` 时适用。* |
| `generation_config.seed` | `integer` | 否 | 解码时用于保证可复现性的随机种子。 |
| `generation_config.stop_sequences` | `string array` | 否 | 一组字符序列，出现时停止输出交互。 |
| `generation_config.tool_choice` | [`ToolChoiceConfig`](/api-reference/interactions-api/create-interaction#Resource:ToolChoiceConfig) or `string enum` | 否 | 工具选择配置。**可能的类型：** |
| `generation_config.tool_choice.allowed_tools` | `AllowedTools` | 否 | 允许使用的工具。 |
| `generation_config.tool_choice.allowed_tools.mode` | `string enum` | 否 | 工具选择模式。可选值： `auto`：自动选择工具。 `any`：任选工具。 `none`：不选择工具。 `validated`：经验证的工具选择。 |
| `generation_config.tool_choice.allowed_tools.tools` | `string array` | 否 | 允许使用的工具名称。 |
| `generation_config.stream_function_call_arguments` | `boolean` | 否 | 为 true 时，单个函数调用的参数会以多个 `arguments_delta` 片段流式输出。与工具选择模式无关。 |
| `generation_config.thinking_level` | `ThinkingLevel` | 否 | 模型应生成的思考 token 级别。可选值： `minimal`：几乎不思考。 `low`：低思考级别。 `medium`：中等思考级别。 `high`：高思考级别。 `xhigh`：超高思考级别，高于 `high`。 |
| `generation_config.thinking_summaries` | `ThinkingSummaries` | 否 | 是否在响应中包含思考摘要。 可选值： `auto`：自动生成思考摘要。 `none`：不生成思考摘要。 |
| `generation_config.max_output_tokens` | `integer` | 否 | 响应中包含的最大 token 数。 |
| `generation_config.video_config` | `VideoConfig` | 否 | 视频生成的配置。 |
| `generation_config.video_config.task` | `string enum` | 否 | 可选的视频生成任务模式。如果未指定，模型会根据提供的文本提示和输入媒体自动确定合适的模式。可选值： `text_to_video`：仅根据文本提示生成视频。 `image_to_video`：根据一到两张源图像生成视频。第一张图像定义起始帧，可选的第二张图像定义结束帧。 `reference_to_video`：使用参考媒体（如图像、音频或视频）生成视频。 `edit`：修改已有的输入视频。 `extend`：延长已有的输入视频。 |
| `generation_config.transcription_config` | `TranscriptionConfig` | 否 | 可选。语音识别（转写）的配置。如果提供，则启用 ASR。 |
| `generation_config.transcription_config.language_codes` | `string array` | 否 | 可选。BCP-47 语言代码，提供音频中出现的语言的提示。如果省略或为空，默认为自动语言检测。 |
| `generation_config.transcription_config.custom_vocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语。 |
| `generation_config.transcription_config.mode` | `TranscriptionMode` or `string enum` | 否 | 区分式转写模式的选项或枚举。**可能的类型：** |
| `generation_config.transcription_config.mode.type` | `object` | 是 | 值：`smart`；值：`verbatim` |
| `generation_config.transcription_config.mode.source_text` | `string` | 否 | 要通过语音指令编辑或重写的源文本。如果提供，模型将执行语音驱动的编辑并输出最终确定的替换文本。 |
| `generation_config.transcription_config.mode.timestamp_granularities` | `string array` | 否 | 可选。转写输出中包含的时间戳粒度。支持的值："word"。如果为空，则不生成时间戳。 |
| `generation_config.transcription_config.mode.diarization_mode` | `string` | 否 | 可选。配置说话人区分。支持的值："speaker"。 |
| `generation_config.structured_speech_config` | `SpeakerConfig` or `SpeechConfig array` | 否 | 语音和多说话人配置。**可能的类型：** |
| `generation_config.structured_speech_config.speakers` | `SpeechConfig array` | 否 | 各个说话人的配置。 |
| `generation_config.structured_speech_config.speakers.voice` | `string` | 否 | 说话人的声音。 |
| `generation_config.structured_speech_config.speakers.language` | `string` | 否 | 语音的语言。 |
| `generation_config.structured_speech_config.speakers.speaker` | `string` | 否 | 说话人的名称，应与提示中给出的说话人名称一致。 |
| `generation_config.structured_speech_config.text_normalization` | `string enum` | 否 | 控制语音合成前的文本规范化。可选值： `auto`：根据模型和语音模式自动决定是否应用文本规范化。 `enabled`：对数字、货币、日期和单位启用文本规范化。 `disabled`：对已预规范化或音素化的输入禁用文本规范化。 |
| `generation_config.structured_speech_config.voice` | `string` | 否 | 说话人的声音。 |
| `generation_config.structured_speech_config.language` | `string` | 否 | 语音的语言。 |
| `generation_config.structured_speech_config.speaker` | `string` | 否 | 说话人的名称，应与提示中给出的说话人名称一致。 |
| `agent_config` | `AntigravityAgentConfig` or `DeepResearchAgentConfig` or `DynamicAgentConfig` | 否 | **智能体配置** 智能体的配置。*`generation_config` 的替代方案。仅在设置了 `agent` 时适用。* **可能的类型：** |
| `agent_config.type` | `object` | 是 | 值：`antigravity`；值：`deep-research`；值：`dynamic` |
| `agent_config.model` | `string` | 否 | 用于智能体推理的模型。 |
| `agent_config.max_total_tokens` | `string` | 否 | 智能体运行期间的最大总 tokens 数。 |
| `agent_config.thinking_summaries` | `ThinkingSummaries` | 否 | 是否在响应中包含思考摘要。 可选值： `auto`：自动生成思考摘要。 `none`：不生成思考摘要。 |
| `agent_config.visualization` | `string enum` | 否 | 是否在响应中包含可视化。 可选值： `off`：不包含可视化。 `auto`：自动包含可视化。 |
| `agent_config.collaborative_planning` | `boolean` | 否 | 为 Deep Research 智能体启用人工介入规划。如果设为 true，Deep Research 智能体将在响应中提供研究计划。只有在用户于下一轮确认该计划后，智能体才会继续执行。 |
| `cache_control` | `RequestCacheControl` or `string enum` | 否 | 仅输入。此轮次的请求级前缀缓存控制。省略时，应用项目或平台默认值。不会存储，也不会跨 `previous_interaction_id` 轮次继承。**可能的类型：** |
| `cache_control.mode` | `string enum` | 是 | 请求级前缀缓存模式。省略 `cache_control` 时应用项目或平台默认值。可选值： `off`：在此轮次禁用所有缓存写入，但仍允许缓存读取查找。 |
| `system_instruction` | `string` | 否 | 交互的系统指令。 |
| `tools` | [`Tool`](/api-reference/interactions-api/create-interaction#Resource:Tool) `array` | 否 | 模型在交互期间可以调用的工具声明列表。 |
| `response_format` | [`ResponseFormat`](/api-reference/interactions-api/create-interaction#Resource:ResponseFormat) or [`ResponseFormat`](/api-reference/interactions-api/create-interaction#Resource:ResponseFormat) `array` | 否 | 强制生成的响应为符合此字段中指定的 JSON schema 的 JSON 对象。**可能的类型：** |
| `previous_interaction_id` | `string` | 否 | 上一个交互的 ID（如果有）。 |
| `environment` | [`EnvironmentConfig`](/api-reference/interactions-api/create-interaction#Resource:EnvironmentConfig) or `string` | 否 | 交互的环境配置。可以是用于指定远程环境源的对象，也可以是引用现有环境 ID 的字符串。**可能的类型：** |
| `environment.type` | `object` | 是 | 值：`remote` |
| `environment.sources` | `Source array` | 否 | — |
| `environment.sources.type` | `string enum` | 否 | 可选值： `gcs`：Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `environment.sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，这里是 Cloud Storage 路径；对于 GitHub，这里是 GitHub 路径。 |
| `environment.sources.target` | `string` | 否 | 该来源应出现在环境中的位置。 |
| `environment.sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `environment.sources.encoding` | `string` | 否 | 内联内容可选的编码方式（例如 `base64`）。 |
| `environment.network` | [`EnvironmentNetworkEgressAllowlist`](/api-reference/interactions-api/create-interaction#Resource:EnvironmentNetworkEgressAllowlist) or `string enum` | 否 | 该环境的网络配置。**可能的类型：** |
| `environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设置为 `"disabled"` 可阻断所有网络出站流量。**可能的类型：** |
| `environment.network.allowlist.domain` | `string` | 是 | 允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 可允许所有域名。 |
| `environment.network.allowlist.transform` | `object` | 否 | 要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头的值（例如 "Bearer your-token"）。 |
| `environment.network.allowlist.credential` | `string` | 否 | 可选。通过 ID 引用由服务端托管的 Credential 资源。 |
| `environment.environment_id` | `string` | 否 | 可选。该交互的环境 ID。若指定，请求将更新已有环境而不是创建新环境；恢复已有环境时，仅用于创建的字段（`env` 与 `sources`）无法更新。 |
| `environment.env` | `object` or `string` | 否 | 要在沙箱环境中设置的环境变量。**可能的类型：** |
| `environment.mode` | `string enum` | 否 | 该环境的计算生命周期模式。可选值： `on_demand`：该环境的计算生命周期模式。 `self_hosted`：该环境的计算生命周期模式。 |
| `environment.custom_config` | `object` | 否 | 可选。由客户自定义的任意 JSON 配置，会透传给自托管环境的轮询器。仅在 `mode` 为 `SELF_HOSTED` 时受支持。 |
| `service_tier` | `ServiceTier` | 否 | 交互的服务层级。 可选值： `flex`：Flex 服务层级。 `standard`：标准服务层级。 `priority`：优先服务层级。 |
| `webhook_config` | `WebhookConfig` | 否 | 可选。用于在交互完成时接收通知的 Webhook 配置。 |
| `webhook_config.uris` | `string array` | 否 | 可选。如果设置，这些 Webhook URI 将用于 Webhook 事件，而不是已注册的 Webhook。 |
| `webhook_config.user_metadata` | `object` | 否 | 可选。每次向 Webhook 发送事件时返回的用户元数据。 |
| `safety_settings` | `SafetySetting array` | 否 | 交互的安全设置。 |
| `safety_settings.type` | `HarmCategory` | 是 | 要屏蔽的危害类别类型。 可选值： `hate_speech`：基于特定属性煽动针对个人或群体的暴力或仇恨的内容。 `dangerous_content`：宣传、促成或允许危险活动的内容。 `harassment`：辱骂、威胁或意图欺凌、折磨或嘲弄的内容。 `sexually_explicit`：包含色情露骨材料的内容。 `jailbreak`：旨在绕过安全过滤器的提示词。 |
| `safety_settings.threshold` | `string enum` | 是 | 屏蔽内容的阈值。如果危害概率超过此阈值，内容将被屏蔽。 可选值： `block_low_and_above`：屏蔽危害概率为低或更高的内容。 `block_medium_and_above`：屏蔽危害概率为中或更高的内容。 `block_only_high`：屏蔽危害概率为高的内容。 `off`：完全关闭安全过滤器。 |
| `safety_settings.method` | `string enum` | 否 | 可选。屏蔽内容的方法。如果未指定，默认行为是使用概率分数。 可选值： `severity`：危害屏蔽方法同时使用概率和严重程度分数。 `probability`：危害屏蔽方法使用概率分数。 |
| `labels` | `object` | 否 | 请求中用户自定义元数据的标签。标签键和值的长度不能超过 63 个字符（Unicode 码点），且只能包含小写字母、数字字符、下划线和短横线。允许使用国际字符。标签值可选。标签键必须以字母开头。 |
| `continuation_token` | `string` | 否 | 用于恢复长时间解码的不透明令牌。输出：当状态为 REQUIRES_CONTINUATION 且可以恢复解码时设置。输入：在创建下一个交互以继续解码时，将最新的令牌原样传回。 |
| `stream` | `boolean` | 否 | 仅输入。交互是否以流式方式传输。 |
| `store` | `boolean` | 否 | 仅输入。是否存储响应和请求以便后续检索。 |
| `background` | `boolean` | 否 | 仅输入。是否在后台运行模型交互。 |


**请求示例**


:::tabs

@tab 简单请求

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Hello, how are you?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Hello, how are you?",
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  input: 'Hello, how are you?',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;

Client client = new Client();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .input(InteractionsInput.of("Hello, how are you?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Hello, how are you?")),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 多轮对话

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": [
      { "type": "user_input", "content": [{ "type": "text", "text": "Hello!" }] },
      { "type": "model_output", "content": [{ "type": "text", "text": "Hi there! How can I help you today?" }] },
      { "type": "user_input", "content": [{ "type": "text", "text": "What is the capital of France?" }] }
    ]
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    input=[
        {
            "type": "user_input",
            "content": [{"type": "text", "text": "Hello!"}],
        },
        {
            "type": "model_output",
            "content": [{
                "type": "text",
                "text": "Hi there! How can I help you today?",
            }],
        },
        {
            "type": "user_input",
            "content": [
                {"type": "text", "text": "What is the capital of France?"}
            ],
        },
    ],
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  input: [
    {type: 'user_input', content: [{type: 'text', text: 'Hello'}]},
    {
      type: 'model_output',
      content: [
        {type: 'text', text: 'Hi there! How can I help you today?'},
      ],
    },
    {
      type: 'user_input',
      content: [{type: 'text', text: 'What is the capital of France?'}],
    },
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.UserInputStep;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
List<Step> conversation =
    List.of(
        UserInputStep.builder()
            .content(List.of(TextContent.builder().text("Hello!").build()))
            .build(),
        ModelOutputStep.builder()
            .content(
                List.of(
                    TextContent.builder().text("Hi there! How can I help you today?").build()))
            .build(),
        UserInputStep.builder()
            .content(
                List.of(TextContent.builder().text("What is the capital of France?").build()))
            .build());
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .input(InteractionsInput.ofStep(conversation))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    history := []gaos_interactions.Step{
        gaos_interactions.NewStep(gaos_interactions.UserInputStep{
            Content: []gaos_interactions.Content{
                gaos_interactions.NewContent(gaos_interactions.TextContent{
                    Text: "Hello!",
                }),
            },
        }),
        gaos_interactions.NewStep(gaos_interactions.ModelOutputStep{
            Content: []gaos_interactions.Content{
                gaos_interactions.NewContent(gaos_interactions.TextContent{
                    Text: "Hi there! How can I help you today?",
                }),
            },
        }),
        gaos_interactions.NewStep(gaos_interactions.UserInputStep{
            Content: []gaos_interactions.Content{
                gaos_interactions.NewContent(gaos_interactions.TextContent{
                    Text: "What is the capital of France?",
                }),
            },
        }),
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput(history)),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 图像输入

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": [
      {
        "type": "text",
        "text": "What is in this picture?"
      },
      {
        "type": "image",
        "data": "BASE64_ENCODED_IMAGE",
        "mime_type": "image/png"
      }
    ]
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    input=[
        {"type": "text", "text": "What is in this picture?"},
        {
            "type": "image",
            "data": "BASE64_ENCODED_IMAGE",
            "mime_type": "image/png",
        },
    ],
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  input: [
    {type: 'text', text: 'What is in this picture?'},
    {type: 'image', data: 'BASE64_ENCODED_IMAGE', mime_type: 'image/png'},
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
List<Content> content =
    List.of(
        TextContent.builder().text("What is in this picture?").build(),
        ImageContent.builder()
            .data("BASE64_ENCODED_IMAGE")
            .mimeType(ImageContentMimeType.IMAGE_PNG)
            .build());
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .input(InteractionsInput.ofContent(content))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    contents := []gaos_interactions.Content{
        gaos_interactions.NewContent(gaos_interactions.TextContent{
            Text: "What is in this picture?",
        }),
        gaos_interactions.NewContent(gaos_interactions.ImageContent{
            Data:     genai.Ptr("BASE64_ENCODED_IMAGE"),
            MimeType: gaos_interactions.ImageContentMimeTypeImagePng.ToPointer(),
        }),
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput(contents)),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 函数调用

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [
      {
        "type": "function",
        "name": "get_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
          "type": "object",
          "properties": {
            "location": {
              "type": "string",
              "description": "The city and state, e.g. San Francisco, CA"
            }
          },
          "required": [
            "location"
          ]
        }
      }
    ],
    "input": "What is the weather like in Boston, MA?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{
        "type": "function",
        "name": "get_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": (
                        "The city and state, e.g. San Francisco, CA"
                    ),
                }
            },
            "required": ["location"],
        },
    }],
    input="What is the weather like in Boston, MA?",
)
print(response.steps[-1])
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'function',
      name: 'get_weather',
      description: 'Get the current weather in a given location',
      parameters: {
        type: 'object',
        properties: {
          location: {
            type: 'string',
            description: 'The city and state, e.g. San Francisco, CA',
          },
        },
        required: ['location'],
      },
    },
  ],
  input: 'What is the weather like in Boston, MA?',
});
console.log(interaction.steps.at(-1));
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Function;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;
import java.util.Map;

Client client = new Client();
Map<String, Object> parameters =
    Map.of(
        "type", "object",
        "properties",
            Map.of(
                "location",
                Map.of(
                    "type", "string",
                    "description", "The city and state, e.g. San Francisco, CA")),
        "required", List.of("location"));
Function functionTool =
    Function.builder()
        .name("get_weather")
        .description("Get the current weather in a given location")
        .parameters(parameters)
        .build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(functionTool))
        .input(InteractionsInput.of("What is the weather like in Boston, MA?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
List<Step> steps = interaction.steps().orElse(List.of());
if (!steps.isEmpty()) {
  System.out.println(steps.get(steps.size() - 1));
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
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    function := gaos_interactions.Function{
        Name:        genai.Ptr("get_weather"),
        Description: genai.Ptr("Get the current weather in a given location"),
        Parameters: map[string]any{
            "type": "object",
            "properties": map[string]any{
                "location": map[string]any{
                    "type":        "string",
                    "description": "The city and state, e.g. San Francisco, CA",
                },
            },
            "required": []string{"location"},
        },
    }

    tool := gaos_interactions.NewTool(function)

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the weather like in Boston, MA?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil {
        for _, step := range res.Interaction.Steps {
            if step.FunctionCallStep != nil {
                fmt.Println("Function Call:", step.FunctionCallStep.Name)
                fmt.Println("Arguments:", step.FunctionCallStep.Arguments)
            }
        }
    }
}
```

:::

@tab 深度研究

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "deep-research-preview-04-2026",
    "input": "Find a cure to cancer",
    "background": true
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
interaction = client.interactions.create(
    agent="deep-research-preview-04-2026",
    input="find a cure to cancer",
    background=True,
)
print(interaction.status)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  agent: 'deep-research-preview-04-2026',
  input: 'find a cure to cancer',
  background: true,
});
console.log(interaction.status);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionStatus;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;

Client client = new Client();
CreateAgentInteraction params =
    CreateAgentInteraction.builder()
        .agent(AgentOption.of("deep-research-preview-04-2026"))
        .input(InteractionsInput.of("find a cure to cancer"))
        .background(true)
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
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
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateAgentInteraction{
        Agent:      gaos_interactions.AgentOption("deep-research-preview-04-2026"),
        Input:      genai.Ptr(gaos_interactions.NewInteractionsInput("find a cure to cancer")),
        Background: genai.Ptr(true),
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil {
        fmt.Println(res.Interaction.Status)
    }
}
```

:::

@tab Antigravity 智能体

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Read Hacker News, summarize the top 5 stories, and save results as a markdown file.",
    "environment": "remote"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input=(
        "Read Hacker News, summarize the top 5 stories, and save results as"
        " a markdown file."
    ),
    environment="remote",
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const interaction = await ai.interactions.create({
  agent: 'antigravity-preview-09-2026',
  input:
    'Read Hacker News, summarize the top 5 stories, and save results as a markdown file.',
  environment: 'remote',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
CreateAgentInteraction params =
    CreateAgentInteraction.builder()
        .agent(AgentOption.of("antigravity-preview-09-2026"))
        .input(
            InteractionsInput.of(
                "Read Hacker News, summarize the top 5 stories, and save results as a markdown"
                    + " file."))
        .environment(CreateAgentInteractionEnvironment.of("remote"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateAgentInteraction{
        Agent:       gaos_interactions.AgentOption("antigravity-preview-09-2026"),
        Input:       genai.Ptr(gaos_interactions.NewInteractionsInput("Read Hacker News, summarize the top 5 stories, and save results as a markdown file.")),
        Environment: genai.Ptr(gaos_interactions.NewCreateAgentInteractionEnvironment("remote")),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 复用环境

:::tabs

@tab REST

```sh
# Step 1: Create an interaction with a fresh remote environment.
RESPONSE=$(curl -s -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Write a hello world script at /workspace/hello.py.",
    "environment": "remote"
  }')
INTERACTION_ID=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin)['id'])")
ENV_ID=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin)['environment_id'])")

# Step 2: Reuse the same environment in a follow-up interaction.
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"agent\": \"antigravity-preview-09-2026\",
    \"input\": \"Modify the script to accept a name argument and greet the user.\",
    \"environment\": \"$ENV_ID\",
    \"previous_interaction_id\": \"$INTERACTION_ID\"
  }"
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# Step 1: Create an interaction with a fresh remote environment.
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Write a hello world script at /workspace/hello.py.",
    environment="remote",
)
print(f"Environment ID: {interaction.environment_id}")

# Step 2: Reuse the same environment in a follow-up interaction.
interaction_2 = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Modify the script to accept a name argument and greet the user.",
    environment=interaction.environment_id,
    previous_interaction_id=interaction.id,
)
print(interaction_2.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});

// Step 1: Create an interaction with a fresh remote environment.
const interaction = await ai.interactions.create({
  agent: 'antigravity-preview-09-2026',
  input: 'Write a hello world script at /workspace/hello.py.',
  environment: 'remote',
});
console.log(`Environment ID: ${interaction.environment_id}`);

// Step 2: Reuse the same environment in a follow-up interaction.
const interaction2 = await ai.interactions.create({
  agent: 'antigravity-preview-09-2026',
  input: 'Modify the script to accept a name argument and greet the user.',
  environment: interaction.environment_id,
  previous_interaction_id: interaction.id,
});
console.log(interaction2.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

// Step 1: Create an interaction with a fresh remote environment.
CreateAgentInteraction params1 =
    CreateAgentInteraction.builder()
        .agent(AgentOption.of("antigravity-preview-09-2026"))
        .input(InteractionsInput.of("Write a hello world script at /workspace/hello.py."))
        .environment(CreateAgentInteractionEnvironment.of("remote"))
        .build();
CreateInteractionResponse response1 =
    client.interactions.create(CreateInteractionRequestBody.of(params1));
Interaction interaction1 =
    response1.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println("Environment ID: " + interaction1.environmentId().orElse(""));

// Step 2: Reuse the same environment in a follow-up interaction.
CreateAgentInteraction params2 =
    CreateAgentInteraction.builder()
        .agent(AgentOption.of("antigravity-preview-09-2026"))
        .input(
            InteractionsInput.of(
                "Modify the script to accept a name argument and greet the user."))
        .environment(
            CreateAgentInteractionEnvironment.of(interaction1.environmentId().orElse("")))
        .previousInteractionId(interaction1.id().orElse(null))
        .build();
CreateInteractionResponse response2 =
    client.interactions.create(CreateInteractionRequestBody.of(params2));
Interaction interaction2 =
    response2.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction2.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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

    // Step 1: Create an interaction with a fresh remote environment.
    body1 := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateAgentInteraction{
        Agent:       gaos_interactions.AgentOption("antigravity-preview-09-2026"),
        Input:       genai.Ptr(gaos_interactions.NewInteractionsInput("Write a hello world script at /workspace/hello.py.")),
        Environment: genai.Ptr(gaos_interactions.NewCreateAgentInteractionEnvironment("remote")),
    })

    res1, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body1})
    if err != nil {
        log.Fatal(err)
    }

    if res1.Interaction == nil || res1.Interaction.EnvironmentID == nil {
        log.Fatal("No environment ID returned")
    }
    fmt.Printf("Environment ID: %s\n", *res1.Interaction.EnvironmentID)

    // Step 2: Reuse the same environment in a follow-up interaction.
    body2 := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateAgentInteraction{
        Agent:                 gaos_interactions.AgentOption("antigravity-preview-09-2026"),
        Input:                 genai.Ptr(gaos_interactions.NewInteractionsInput("Modify the script to accept a name argument and greet the user.")),
        Environment:           genai.Ptr(gaos_interactions.NewCreateAgentInteractionEnvironment(*res1.Interaction.EnvironmentID)),
        PreviousInteractionID: res1.Interaction.ID,
    })

    res2, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body2})
    if err != nil {
        log.Fatal(err)
    }

    if res2.Interaction != nil && res2.Interaction.OutputText != nil {
        fmt.Println(*res2.Interaction.OutputText)
    }
}
```

:::

@tab 带来源

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "antigravity-preview-09-2026",
    "input": "List all files under /workspace and summarize what you find.",
    "environment": {
      "type": "remote",
      "sources": [
        {
          "type": "repository",
          "source": "https://github.com/octocat/Spoon-Knife",
          "target": "/workspace/repo"
        },
        {
          "type": "inline",
          "content": "Focus on Python files only.",
          "target": "/workspace/notes.txt"
        }
      ]
    }
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="List all files under /workspace and summarize what you find.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "repository",
                "source": "https://github.com/octocat/Spoon-Knife",
                "target": "/workspace/repo",
            },
            {
                "type": "inline",
                "content": "Focus on Python files only.",
                "target": "/workspace/notes.txt",
            },
        ],
    },
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const interaction = await ai.interactions.create({
  agent: 'antigravity-preview-09-2026',
  input: 'List all files under /workspace and summarize what you find.',
  environment: {
    type: 'remote',
    sources: [
      {
        type: 'repository',
        source: 'https://github.com/octocat/Spoon-Knife',
        target: '/workspace/repo',
      },
      {
        type: 'inline',
        content: 'Focus on Python files only.',
        target: '/workspace/notes.txt',
      },
    ],
  },
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
com.google.genai.gaos.models.interactions.Environment env =
    com.google.genai.gaos.models.interactions.Environment.builder()
        .sources(
            List.of(
                Source.builder()
                    .type(SourceType.REPOSITORY)
                    .source("https://github.com/octocat/Spoon-Knife")
                    .target("/workspace/repo")
                    .build(),
                Source.builder()
                    .type(SourceType.INLINE)
                    .content("Focus on Python files only.")
                    .target("/workspace/notes.txt")
                    .build()))
        .build();
CreateAgentInteraction params =
    CreateAgentInteraction.builder()
        .agent(AgentOption.of("antigravity-preview-09-2026"))
        .input(
            InteractionsInput.of(
                "List all files under /workspace and summarize what you find."))
        .environment(CreateAgentInteractionEnvironment.of(env))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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

    env := gaos_interactions.Environment{
        Sources: []gaos_interactions.Source{
            {
                Type:   genai.Ptr(gaos_interactions.SourceTypeRepository),
                Source: genai.Ptr("https://github.com/octocat/Spoon-Knife"),
                Target: genai.Ptr("/workspace/repo"),
            },
            {
                Type:    genai.Ptr(gaos_interactions.SourceTypeInline),
                Content: genai.Ptr("Focus on Python files only."),
                Target:  genai.Ptr("/workspace/notes.txt"),
            },
        },
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateAgentInteraction{
        Agent:       gaos_interactions.AgentOption("antigravity-preview-09-2026"),
        Input:       genai.Ptr(gaos_interactions.NewInteractionsInput("List all files under /workspace and summarize what you find.")),
        Environment: genai.Ptr(gaos_interactions.NewCreateAgentInteractionEnvironment(env)),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 自定义智能体

:::tabs

@tab REST

```sh
# Step 1: Create a custom agent.
curl -X POST https://generativelanguage.googleapis.com/v1beta/agents \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "code-reviewer",
    "base_agent": "antigravity-preview-09-2026",
    "system_instruction": "You are a senior code reviewer. Check every file for bugs, style issues, and security vulnerabilities.",
    "base_environment": {
      "type": "remote",
      "sources": [{
        "type": "repository",
        "source": "https://github.com/octocat/Spoon-Knife",
        "target": "/workspace/repo"
      }]
    }
  }'

# Step 2: Use the custom agent.
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "code-reviewer",
    "input": "Review the latest changes in /workspace/repo/src and file a summary.",
    "environment": "remote"
  }'
```

@tab Python

```python
import uuid
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# Step 1: Create a custom agent.
agent_id = f"code-reviewer-{uuid.uuid4().hex[:8]}"
client.agents.create(
    id=agent_id,
    base_agent="antigravity-preview-09-2026",
    system_instruction=(
        "You are a senior code reviewer. Check every file for bugs, style"
        " issues, and security vulnerabilities."
    ),
    base_environment={
        "type": "remote",
        "sources": [{
            "type": "repository",
            "source": "https://github.com/octocat/Spoon-Knife",
            "target": "/workspace/repo",
        }],
    },
)

# Step 2: Use the custom agent.
result = client.interactions.create(
    agent=agent_id,
    input=(
        "Review the latest changes in /workspace/repo/src and file a"
        " summary."
    ),
    environment="remote",
)
print(result.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});

// Step 1: Create a custom agent.
const agentId = `code-reviewer-${crypto.randomUUID().slice(0, 8)}`;
await ai.agents.create({
  id: agentId,
  base_agent: 'antigravity-preview-09-2026',
  system_instruction:
    'You are a senior code reviewer. Check every file for bugs, style issues, and security vulnerabilities.',
  base_environment: {
    type: 'remote',
    sources: [
      {
        type: 'repository',
        source: 'https://github.com/octocat/Spoon-Knife',
        target: '/workspace/repo',
      },
    ],
  },
});

// Step 2: Use the custom agent.
const result = await ai.interactions.create({
  agent: agentId,
  input:
    'Review the latest changes in /workspace/repo/src and file a summary.',
  environment: 'remote',
});
console.log(result.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.BaseEnvironment;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

// Step 1: Create a custom agent.
String agentId = "code-reviewer-" + UUID.randomUUID().toString().substring(0, 8);
com.google.genai.gaos.models.interactions.Environment baseEnv =
    com.google.genai.gaos.models.interactions.Environment.builder()
        .sources(
            List.of(
                Source.builder()
                    .type(SourceType.REPOSITORY)
                    .source("https://github.com/octocat/Spoon-Knife")
                    .target("/workspace/repo")
                    .build()))
        .build();
Agent customAgent =
    Agent.builder()
        .id(agentId)
        .baseAgent("antigravity-preview-09-2026")
        .systemInstruction(
            "You are a senior code reviewer. Check every file for bugs, style issues, and"
                + " security vulnerabilities.")
        .baseEnvironment(BaseEnvironment.of(baseEnv))
        .build();
client.agents.create(customAgent);

// Step 2: Use the custom agent.
CreateAgentInteraction params =
    CreateAgentInteraction.builder()
        .agent(AgentOption.of(agentId))
        .input(
            InteractionsInput.of(
                "Review the latest changes in /workspace/repo/src and file a summary."))
        .environment(CreateAgentInteractionEnvironment.of("remote"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "time"
    "google.golang.org/genai"
    gaos_agents "google.golang.org/genai/interactions/models/agents"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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

    // Step 1: Create a custom agent.
    agentID := fmt.Sprintf("code-reviewer-%d", time.Now().UnixNano())
    baseEnv := gaos_interactions.Environment{
        Sources: []gaos_interactions.Source{
            {
                Type:   genai.Ptr(gaos_interactions.SourceTypeRepository),
                Source: genai.Ptr("https://github.com/octocat/Spoon-Knife"),
                Target: genai.Ptr("/workspace/repo"),
            },
        },
    }

    _, err = client.Agents.Create(ctx, operations.CreateAgentRequest{
        Body: gaos_agents.Agent{
            ID:                genai.Ptr(agentID),
            BaseAgent:         genai.Ptr("antigravity-preview-09-2026"),
            SystemInstruction: genai.Ptr("You are a senior code reviewer. Check every file for bugs, style issues, and security vulnerabilities."),
            BaseEnvironment:   genai.Ptr(gaos_agents.NewBaseEnvironment(baseEnv)),
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    // Step 2: Use the custom agent.
    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateAgentInteraction{
        Agent:       gaos_interactions.AgentOption(agentID),
        Input:       genai.Ptr(gaos_interactions.NewInteractionsInput("Review the latest changes in /workspace/repo/src and file a summary.")),
        Environment: genai.Ptr(gaos_interactions.NewCreateAgentInteractionEnvironment("remote")),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 文档

:::tabs

@tab REST

```sh
# Write the request to a file: inline base64 data can exceed the shell's
# argument size limit.
cat > request.json <<EOF
{
  "model": "gemini-4-hydrogen",
  "input": [
    {"type": "text", "text": "Summarize this document."},
    {
      "type": "document",
      "mime_type": "application/pdf",
      "data": "$(base64 -w0 report.pdf)"
    }
  ]
}
EOF

curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d @request.json
```

@tab Python

```python
import pathlib
from google import genai


client = genai.Client()
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "Summarize this document."},
        {
            "type": "document",
            "data": pathlib.Path("report.pdf"),
            "mime_type": "application/pdf",
        },
    ],
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'fs';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-4-hydrogen',
  input: [
    {type: 'text', text: 'Summarize this document.'},
    {
      type: 'document',
      data: fs.readFileSync('report.pdf', 'base64'),
      mime_type: 'application/pdf',
    },
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Base64;
import java.util.List;

Client client = new Client();
Path path = Path.of("report.pdf");


String data = Base64.getEncoder().encodeToString(Files.readAllBytes(path));
List<Content> content =
    List.of(
        TextContent.builder().text("Summarize this document.").build(),
        DocumentContent.builder()
            .data(data)
            .mimeType(DocumentContentMimeType.APPLICATION_PDF)
            .build());
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.ofContent(content))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }


    data, err := os.ReadFile("report.pdf")
    if err != nil {
        log.Fatal(err)
    }

    contents := []gaos_interactions.Content{
        gaos_interactions.NewContent(gaos_interactions.TextContent{
            Text: "Summarize this document.",
        }),
        gaos_interactions.NewContent(gaos_interactions.DocumentContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(data)),
            MimeType: gaos_interactions.DocumentContentMimeTypeApplicationPdf.ToPointer(),
        }),
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-4-hydrogen"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput(contents)),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 文档页码范围

:::tabs

@tab REST

```sh
# Only send pages 2 through 3 (1-indexed, inclusive).
cat > request.json <<EOF
{
  "model": "gemini-4-hydrogen",
  "input": [
    {"type": "text", "text": "Summarize these pages."},
    {
      "type": "document",
      "mime_type": "application/pdf",
      "data": "$(base64 -w0 report.pdf)",
      "processing": {
        "type": "static",
        "page_options": {"start_page": 2, "end_page": 3}
      }
    }
  ]
}
EOF

curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d @request.json
```

@tab Python

```python
import pathlib
from google import genai


client = genai.Client(http_options={"api_version": "v1beta"})
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "Summarize these pages."},
        {
            "type": "document",
            "data": pathlib.Path("report.pdf"),
            "mime_type": "application/pdf",
            # Only send pages 2 through 3 (1-indexed, inclusive).
            "processing": {
                "type": "static",
                "page_options": {"start_page": 2, "end_page": 3},
            },
        },
    ],
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'fs';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const interaction = await ai.interactions.create({
  model: 'gemini-4-hydrogen',
  input: [
    {type: 'text', text: 'Summarize these pages.'},
    {
      type: 'document',
      data: fs.readFileSync('report.pdf', 'base64'),
      mime_type: 'application/pdf',
      // Only send pages 2 through 3 (1-indexed, inclusive).
      processing: {
        type: 'static',
        page_options: {start_page: 2, end_page: 3},
      },
    },
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.DocumentMediaProcessing;
import com.google.genai.gaos.models.interactions.DocumentProcessing;
import com.google.genai.gaos.models.interactions.DocumentStaticMediaProcessing;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.PageProcessingOptions;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Base64;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
Path path = Path.of("report.pdf");


String data = Base64.getEncoder().encodeToString(Files.readAllBytes(path));
List<Content> content =
    List.of(
        TextContent.builder().text("Summarize these pages.").build(),
        DocumentContent.builder()
            .data(data)
            .mimeType(DocumentContentMimeType.APPLICATION_PDF)
            // Only send pages 2 through 3 (1-indexed, inclusive).
            .processing(
                DocumentProcessing.of(
                    DocumentMediaProcessing.of(
                        DocumentStaticMediaProcessing.builder()
                            .pageOptions(
                                PageProcessingOptions.builder().startPage(2).endPage(3).build())
                            .build())))
            .build());
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.ofContent(content))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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


    data, err := os.ReadFile("report.pdf")
    if err != nil {
        log.Fatal(err)
    }

    contents := []gaos_interactions.Content{
        gaos_interactions.NewContent(gaos_interactions.TextContent{
            Text: "Summarize these pages.",
        }),
        gaos_interactions.NewContent(gaos_interactions.DocumentContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(data)),
            MimeType: gaos_interactions.DocumentContentMimeTypeApplicationPdf.ToPointer(),
            // Only send pages 2 through 3 (1-indexed, inclusive).
            Processing: genai.Ptr(gaos_interactions.NewDocumentProcessing(
                gaos_interactions.NewDocumentMediaProcessing(gaos_interactions.DocumentStaticMediaProcessing{
                    PageOptions: &gaos_interactions.PageProcessingOptions{
                        StartPage: genai.Ptr(2),
                        EndPage:   genai.Ptr(3),
                    },
                }),
            )),
        }),
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-4-hydrogen"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput(contents)),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 文档仅文本

:::tabs

@tab REST

```sh
# Send the extracted page text, without page images.
cat > request.json <<EOF
{
  "model": "gemini-4-hydrogen",
  "input": [
    {"type": "text", "text": "List the section headings."},
    {
      "type": "document",
      "mime_type": "application/pdf",
      "data": "$(base64 -w0 report.pdf)",
      "processing": {
        "type": "static",
        "page_options": {"content_layers": ["page_text"]}
      }
    }
  ]
}
EOF

curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d @request.json
```

@tab Python

```python
import pathlib
from google import genai


client = genai.Client(http_options={"api_version": "v1beta"})
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "List the section headings."},
        {
            "type": "document",
            "data": pathlib.Path("report.pdf"),
            "mime_type": "application/pdf",
            # Send the extracted page text, without page images.
            "processing": {
                "type": "static",
                "page_options": {"content_layers": ["page_text"]},
            },
        },
    ],
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'fs';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const interaction = await ai.interactions.create({
  model: 'gemini-4-hydrogen',
  input: [
    {type: 'text', text: 'List the section headings.'},
    {
      type: 'document',
      data: fs.readFileSync('report.pdf', 'base64'),
      mime_type: 'application/pdf',
      // Send the extracted page text, without page images.
      processing: {
        type: 'static',
        page_options: {content_layers: ['page_text']},
      },
    },
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.DocumentMediaProcessing;
import com.google.genai.gaos.models.interactions.DocumentProcessing;
import com.google.genai.gaos.models.interactions.DocumentStaticMediaProcessing;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.PageProcessingOptions;
import com.google.genai.gaos.models.interactions.PageProcessingOptionsContentLayer;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Base64;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
Path path = Path.of("report.pdf");


String data = Base64.getEncoder().encodeToString(Files.readAllBytes(path));
List<Content> content =
    List.of(
        TextContent.builder().text("List the section headings.").build(),
        DocumentContent.builder()
            .data(data)
            .mimeType(DocumentContentMimeType.APPLICATION_PDF)
            // Send the extracted page text, without page images.
            .processing(
                DocumentProcessing.of(
                    DocumentMediaProcessing.of(
                        DocumentStaticMediaProcessing.builder()
                            .pageOptions(
                                PageProcessingOptions.builder()
                                    .contentLayers(
                                        List.of(PageProcessingOptionsContentLayer.PAGE_TEXT))
                                    .build())
                            .build())))
            .build());
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.ofContent(content))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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


    data, err := os.ReadFile("report.pdf")
    if err != nil {
        log.Fatal(err)
    }

    contents := []gaos_interactions.Content{
        gaos_interactions.NewContent(gaos_interactions.TextContent{
            Text: "List the section headings.",
        }),
        gaos_interactions.NewContent(gaos_interactions.DocumentContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(data)),
            MimeType: gaos_interactions.DocumentContentMimeTypeApplicationPdf.ToPointer(),
            // Send the extracted page text, without page images.
            Processing: genai.Ptr(gaos_interactions.NewDocumentProcessing(
                gaos_interactions.NewDocumentMediaProcessing(gaos_interactions.DocumentStaticMediaProcessing{
                    PageOptions: &gaos_interactions.PageProcessingOptions{
                        ContentLayers: []gaos_interactions.PageProcessingOptionsContentLayer{
                            gaos_interactions.PageProcessingOptionsContentLayerPageText,
                        },
                    },
                }),
            )),
        }),
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-4-hydrogen"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput(contents)),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 文档分辨率

:::tabs

@tab REST

```sh
# Skim the page images at low resolution.
cat > request.json <<EOF
{
  "model": "gemini-4-hydrogen",
  "input": [
    {"type": "text", "text": "Which pages contain tables?"},
    {
      "type": "document",
      "mime_type": "application/pdf",
      "data": "$(base64 -w0 report.pdf)",
      "resolution": "low",
      "processing": {
        "type": "static",
        "page_options": {"content_layers": ["page_image"]}
      }
    }
  ]
}
EOF

curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d @request.json
```

@tab Python

```python
import pathlib
from google import genai


client = genai.Client(http_options={"api_version": "v1beta"})
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "Which pages contain tables?"},
        {
            "type": "document",
            "data": pathlib.Path("report.pdf"),
            "mime_type": "application/pdf",
            # Skim the page images at low resolution.
            "resolution": "low",
            "processing": {
                "type": "static",
                "page_options": {"content_layers": ["page_image"]},
            },
        },
    ],
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'fs';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const interaction = await ai.interactions.create({
  model: 'gemini-4-hydrogen',
  input: [
    {type: 'text', text: 'Which pages contain tables?'},
    {
      type: 'document',
      data: fs.readFileSync('report.pdf', 'base64'),
      mime_type: 'application/pdf',
      // Skim the page images at low resolution.
      resolution: 'low',
      processing: {
        type: 'static',
        page_options: {content_layers: ['page_image']},
      },
    },
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.DocumentMediaProcessing;
import com.google.genai.gaos.models.interactions.DocumentProcessing;
import com.google.genai.gaos.models.interactions.DocumentStaticMediaProcessing;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.MediaResolution;
import com.google.genai.gaos.models.interactions.PageProcessingOptions;
import com.google.genai.gaos.models.interactions.PageProcessingOptionsContentLayer;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Base64;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
Path path = Path.of("report.pdf");


String data = Base64.getEncoder().encodeToString(Files.readAllBytes(path));
List<Content> content =
    List.of(
        TextContent.builder().text("Which pages contain tables?").build(),
        DocumentContent.builder()
            .data(data)
            .mimeType(DocumentContentMimeType.APPLICATION_PDF)
            // Skim the page images at low resolution.
            .resolution(MediaResolution.LOW)
            .processing(
                DocumentProcessing.of(
                    DocumentMediaProcessing.of(
                        DocumentStaticMediaProcessing.builder()
                            .pageOptions(
                                PageProcessingOptions.builder()
                                    .contentLayers(
                                        List.of(PageProcessingOptionsContentLayer.PAGE_IMAGE))
                                    .build())
                            .build())))
            .build());
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.ofContent(content))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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


    data, err := os.ReadFile("report.pdf")
    if err != nil {
        log.Fatal(err)
    }

    contents := []gaos_interactions.Content{
        gaos_interactions.NewContent(gaos_interactions.TextContent{
            Text: "Which pages contain tables?",
        }),
        gaos_interactions.NewContent(gaos_interactions.DocumentContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(data)),
            MimeType: gaos_interactions.DocumentContentMimeTypeApplicationPdf.ToPointer(),
            // Skim the page images at low resolution.
            Resolution: gaos_interactions.MediaResolutionLow.ToPointer(),
            Processing: genai.Ptr(gaos_interactions.NewDocumentProcessing(
                gaos_interactions.NewDocumentMediaProcessing(gaos_interactions.DocumentStaticMediaProcessing{
                    PageOptions: &gaos_interactions.PageProcessingOptions{
                        ContentLayers: []gaos_interactions.PageProcessingOptionsContentLayer{
                            gaos_interactions.PageProcessingOptionsContentLayerPageImage,
                        },
                    },
                }),
            )),
        }),
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-4-hydrogen"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput(contents)),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 文档 Office

:::tabs

@tab REST

```sh
cat > request.json <<EOF
{
  "model": "gemini-4-hydrogen",
  "input": [
    {"type": "text", "text": "Summarize the first page."},
    {
      "type": "document",
      "mime_type": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
      "data": "$(base64 -w0 demo.docx)",
      "processing": {
        "type": "static",
        "page_options": {"start_page": 1, "end_page": 1}
      }
    }
  ]
}
EOF

curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d @request.json
```

@tab Python

```python
import pathlib
from google import genai


client = genai.Client(http_options={"api_version": "v1beta"})
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "Summarize the first page."},
        {
            "type": "document",
            "data": pathlib.Path("demo.docx"),
            "mime_type": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            "processing": {
                "type": "static",
                "page_options": {"start_page": 1, "end_page": 1},
            },
        },
    ],
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'fs';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const interaction = await ai.interactions.create({
  model: 'gemini-4-hydrogen',
  input: [
    {type: 'text', text: 'Summarize the first page.'},
    {
      type: 'document',
      data: fs.readFileSync('demo.docx', 'base64'),
      mime_type:
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
      processing: {
        type: 'static',
        page_options: {start_page: 1, end_page: 1},
      },
    },
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.DocumentMediaProcessing;
import com.google.genai.gaos.models.interactions.DocumentProcessing;
import com.google.genai.gaos.models.interactions.DocumentStaticMediaProcessing;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.PageProcessingOptions;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Base64;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
Path path = Path.of("demo.docx");


String data = Base64.getEncoder().encodeToString(Files.readAllBytes(path));
List<Content> content =
    List.of(
        TextContent.builder().text("Summarize the first page.").build(),
        DocumentContent.builder()
            .data(data)
            .mimeType(
                DocumentContentMimeType
                    .APPLICATION_VND_OPENXMLFORMATS_OFFICEDOCUMENT_WORDPROCESSINGML_DOCUMENT)
            .processing(
                DocumentProcessing.of(
                    DocumentMediaProcessing.of(
                        DocumentStaticMediaProcessing.builder()
                            .pageOptions(
                                PageProcessingOptions.builder().startPage(1).endPage(1).build())
                            .build())))
            .build());
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.ofContent(content))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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


    data, err := os.ReadFile("demo.docx")
    if err != nil {
        log.Fatal(err)
    }

    contents := []gaos_interactions.Content{
        gaos_interactions.NewContent(gaos_interactions.TextContent{
            Text: "Summarize the first page.",
        }),
        gaos_interactions.NewContent(gaos_interactions.DocumentContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(data)),
            MimeType: gaos_interactions.DocumentContentMimeTypeApplicationVndOpenxmlformatsOfficedocumentWordprocessingmlDocument.ToPointer(),
            Processing: genai.Ptr(gaos_interactions.NewDocumentProcessing(
                gaos_interactions.NewDocumentMediaProcessing(gaos_interactions.DocumentStaticMediaProcessing{
                    PageOptions: &gaos_interactions.PageProcessingOptions{
                        StartPage: genai.Ptr(1),
                        EndPage:   genai.Ptr(1),
                    },
                }),
            )),
        }),
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-4-hydrogen"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput(contents)),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

@tab 文档电子表格

:::tabs

@tab REST

```sh
cat > request.json <<EOF
{
  "model": "gemini-4-hydrogen",
  "input": [
    {"type": "text", "text": "Which country has the highest sales?"},
    {
      "type": "document",
      "mime_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
      "data": "$(base64 -w0 financials.xlsx)",
      "processing": {
        "type": "static",
        "spreadsheet_options": {
          "sheet_index": 1,
          "visible_cells": "A1:P50",
          "content_layers": ["data", "formulas"]
        }
      }
    }
  ]
}
EOF

curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d @request.json
```

@tab Python

```python
import pathlib
from google import genai


client = genai.Client(http_options={"api_version": "v1beta"})
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "text", "text": "Which country has the highest sales?"},
        {
            "type": "document",
            "data": pathlib.Path("financials.xlsx"),
            "mime_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            "processing": {
                "type": "static",
                "spreadsheet_options": {
                    "sheet_index": 1,
                    "visible_cells": "A1:P50",
                    "content_layers": ["data", "formulas"],
                },
            },
        },
    ],
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'fs';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const interaction = await ai.interactions.create({
  model: 'gemini-4-hydrogen',
  input: [
    {type: 'text', text: 'Which country has the highest sales?'},
    {
      type: 'document',
      data: fs.readFileSync('financials.xlsx', 'base64'),
      mime_type:
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
      processing: {
        type: 'static',
        spreadsheet_options: {
          sheet_index: 1,
          visible_cells: 'A1:P50',
          content_layers: ['data', 'formulas'],
        },
      },
    },
  ],
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.DocumentMediaProcessing;
import com.google.genai.gaos.models.interactions.DocumentProcessing;
import com.google.genai.gaos.models.interactions.DocumentStaticMediaProcessing;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.SpreadsheetProcessingOptions;
import com.google.genai.gaos.models.interactions.SpreadsheetProcessingOptionsContentLayer;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.HttpOptions;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Base64;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
Path path = Path.of("financials.xlsx");


String data = Base64.getEncoder().encodeToString(Files.readAllBytes(path));
List<Content> content =
    List.of(
        TextContent.builder().text("Which country has the highest sales?").build(),
        DocumentContent.builder()
            .data(data)
            .mimeType(
                DocumentContentMimeType
                    .APPLICATION_VND_OPENXMLFORMATS_OFFICEDOCUMENT_SPREADSHEETML_SHEET)
            .processing(
                DocumentProcessing.of(
                    DocumentMediaProcessing.of(
                        DocumentStaticMediaProcessing.builder()
                            .spreadsheetOptions(
                                SpreadsheetProcessingOptions.builder()
                                    .sheetIndex(1)
                                    .visibleCells("A1:P50")
                                    .contentLayers(
                                        List.of(
                                            SpreadsheetProcessingOptionsContentLayer.DATA,
                                            SpreadsheetProcessingOptionsContentLayer.FORMULAS))
                                    .build())
                            .build())))
            .build());
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.ofContent(content))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "os"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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


    data, err := os.ReadFile("financials.xlsx")
    if err != nil {
        log.Fatal(err)
    }

    contents := []gaos_interactions.Content{
        gaos_interactions.NewContent(gaos_interactions.TextContent{
            Text: "Which country has the highest sales?",
        }),
        gaos_interactions.NewContent(gaos_interactions.DocumentContent{
            Data:     genai.Ptr(base64.StdEncoding.EncodeToString(data)),
            MimeType: gaos_interactions.DocumentContentMimeTypeApplicationVndOpenxmlformatsOfficedocumentSpreadsheetmlSheet.ToPointer(),
            Processing: genai.Ptr(gaos_interactions.NewDocumentProcessing(
                gaos_interactions.NewDocumentMediaProcessing(gaos_interactions.DocumentStaticMediaProcessing{
                    SpreadsheetOptions: &gaos_interactions.SpreadsheetProcessingOptions{
                        SheetIndex:   genai.Ptr(1),
                        VisibleCells: genai.Ptr("A1:P50"),
                        ContentLayers: []gaos_interactions.SpreadsheetProcessingOptionsContentLayer{
                            gaos_interactions.SpreadsheetProcessingOptionsContentLayerData,
                            gaos_interactions.SpreadsheetProcessingOptionsContentLayerFormulas,
                        },
                    },
                }),
            )),
        }),
    }

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-4-hydrogen"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput(contents)),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{Body: body})
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

:::

## 响应

返回 [`Interaction`](/api-reference/interactions-api/create-interaction#Resource:Interaction) 资源。

流式传输时，改为返回[服务器发送事件](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)（`text/event-stream`）流，每个事件的 `data` 都是一个 [`InteractionSseEvent`](/api-reference/interactions-api/create-interaction#Resource:InteractionSseEvent)。


**响应示例**


:::tabs

@tab 简单请求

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
          "text": "Hello! I'm functioning perfectly and ready to assist you.\n\nHow are you doing today?"
        }
      ]
    }
  ],
  "updated": "2025-11-26T12:25:15Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 7
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 7,
    "total_output_tokens": 20,
    "total_thought_tokens": 22,
    "total_tokens": 49,
    "total_tool_use_tokens": 0
  }
}
```

@tab 多轮对话

```json
{
  "created": "2025-11-26T12:22:47Z",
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
          "text": "The capital of France is Paris."
        }
      ]
    }
  ],
  "updated": "2025-11-26T12:22:47Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 50
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 50,
    "total_output_tokens": 10,
    "total_thought_tokens": 0,
    "total_tokens": 60,
    "total_tool_use_tokens": 0
  }
}
```

@tab 图像输入

```json
{
  "created": "2025-11-26T12:22:47Z",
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
          "text": "A white humanoid robot with glowing blue eyes stands holding a red skateboard."
        }
      ]
    }
  ],
  "updated": "2025-11-26T12:22:47Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 10
      },
      {
        "modality": "image",
        "tokens": 258
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 268,
    "total_output_tokens": 20,
    "total_thought_tokens": 0,
    "total_tokens": 288,
    "total_tool_use_tokens": 0
  }
}
```

@tab 函数调用

```json
{
  "created": "2025-11-26T12:22:47Z",
  "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
  "model": "gemini-3.8-flash",
  "object": "interaction",
  "status": "requires_action",
  "steps": [
    {
      "name": "get_weather",
      "type": "function_call",
      "arguments": {
        "location": "Boston, MA"
      },
      "id": "gth23981"
    }
  ],
  "updated": "2025-11-26T12:22:47Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 100
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 100,
    "total_output_tokens": 25,
    "total_thought_tokens": 0,
    "total_tokens": 125,
    "total_tool_use_tokens": 50
  }
}
```

@tab 深度研究

```json
{
  "agent": "deep-research-preview-04-2026",
  "created": "2025-11-26T12:22:47Z",
  "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
  "object": "interaction",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Here is a comprehensive research report on the current state of cancer research..."
        }
      ]
    }
  ],
  "updated": "2025-11-26T12:22:47Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 20
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 20,
    "total_output_tokens": 1000,
    "total_thought_tokens": 500,
    "total_tokens": 1520,
    "total_tool_use_tokens": 0
  }
}
```

@tab Antigravity 智能体

```json
{
  "agent": "antigravity-preview-09-2026",
  "created": "2025-11-26T12:22:47Z",
  "environment_id": "env_abc123",
  "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
  "object": "interaction",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "I've summarized the top 5 Hacker News stories and saved the results to /workspace/summary.md."
        }
      ]
    }
  ],
  "updated": "2025-11-26T12:22:47Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 50
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 50,
    "total_output_tokens": 500,
    "total_thought_tokens": 200,
    "total_tokens": 750,
    "total_tool_use_tokens": 0
  }
}
```

@tab 复用环境

```json
{
  "agent": "antigravity-preview-09-2026",
  "created": "2025-11-26T12:23:00Z",
  "environment_id": "env_abc123",
  "id": "v1_Chd2ZTJhYmNkZWZnaGlqa2xtbm9wcXJzdHV2d3h5ejAxMjM0NTY3ODkwMTIzNDU2Nzg",
  "object": "interaction",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "I've updated /workspace/hello.py to accept a name argument and greet the user."
        }
      ]
    }
  ],
  "updated": "2025-11-26T12:23:00Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 80
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 80,
    "total_output_tokens": 200,
    "total_thought_tokens": 100,
    "total_tokens": 380,
    "total_tool_use_tokens": 0
  }
}
```

:::


## 资源

### Interaction

Interaction 资源。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 仅输出。交互完成结果的唯一标识符。 |
| `status` | `string enum` | 是 | 仅输出。交互的状态。可选值： `in_progress`：交互正在进行中。 `requires_action`：交互需要用户执行操作/提供输入。 `completed`：交互已完成。 `failed`：交互失败。 `cancelled`：交互已取消。 `incomplete`：交互已完成，但包含不完整的结果（例如达到 max_tokens 上限）。 `requires_continuation`：交互至少还需要一次请求才能完成。下一次请求应将 continuation_token 设置为此请求返回的值。 |
| `created` | `string` | 是 | 仅输出。响应创建的时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `updated` | `string` | 是 | 仅输出。响应最后更新的时间，采用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `steps` | [`Step`](/api-reference/interactions-api/create-interaction#Resource:Step) `array` | 是 | 仅输出。构成该交互的各个步骤（当响应中包含时）。 |
| `model` | `ModelOption` | 否 | 用于生成交互的 `Model` 名称。可选值： `gemma-4-26b-a4b-it`：Gemma 4 26B A4B IT。 `gemma-4-31b-it`：Gemma 4 31B IT。 `gemini-flash-latest`：Gemini Flash 的最新版本。 `gemini-flash-lite-latest`：Gemini Flash-Lite 的最新版本。 `gemini-pro-latest`：Gemini Pro 的最新版本。 `gemini-2.5-flash`：我们的首个混合推理模型，支持 1M token 的上下文窗口并具有思考预算。 `gemini-2.5-pro`：我们最先进的多用途模型，擅长编码和复杂推理任务。 `gemini-2.5-flash-lite`：我们最小且最具成本效益的模型，专为大规模使用而构建。 `gemini-3.5-flash-lite`：Gemini 3.5 Flash-Lite——我们最快的、最具成本效益的 3.5 模型，适用于高吞吐量执行。 `gemini-2.5-flash-image`：我们的原生图像生成模型，针对速度、灵活性和上下文理解进行了优化。文本输入和输出的定价与 2.5 Flash 相同。 `gemini-3-flash-preview`：我们最智能的模型，为速度而构建，将前沿智能与卓越的搜索和 grounding 能力相结合。 `gemini-3.1-pro-preview`：我们最新的 SOTA 推理模型，具有前所未有的深度和细微度，以及强大的多模态理解和编码能力。 `gemini-3.1-pro-preview-customtools`：针对自定义工具使用优化的 Gemini 3.1 Pro Preview。 `gemini-3.1-flash-lite`：我们最具成本效率的模型，针对大批量智能体任务、翻译和简单数据处理进行了优化。 `gemini-3.1-flash-lite-image`：Gemini 3.1 Flash Lite Image。 `gemini-3-pro-image`：Gemini 3 Pro Image。 `nano-banana-pro-preview`：Gemini 3 Pro Image Preview。 `gemini-3.1-flash-image`：Gemini 3.1 Flash Image。 `gemini-nano-banana-2.1`：Gemini Nano Banana 2.1。 `gemini-nano-banana-3`：Gemini Nano Banana 3。 `gemini-3.1-flash-tts-preview`：Gemini 3.1 Flash TTS：强大、低延迟的语音生成。享受自然的输出、可操控的提示以及全新的表现力音频标签，实现精确的旁白控制。 `gemini-3.5-flash`：Gemini 3.5 Flash——我们较早的 Flash 模型，专为常规高吞吐量工作负载下的速度和基础性能而构建。 `gemini-3.6-flash`：Gemini 3.6 Flash——我们的上一代 Flash 模型，在通用智能体和日常任务中兼顾速度与多模态能力。 `gemini-3.7-flash`：Gemini 3.7 Flash——我们的高速、高效 Flash 模型，专为日常编码、智能体工具使用和可靠的多步执行而构建。 `gemini-3.8-flash`：Gemini 3.8 Flash——我们最智能的 Flash 模型，专为长周期软件工程、自主智能体和复杂企业工作流而设计。 `gemini-4-argon`：Gemini 4 Argon——我们的新前沿模型，旨在以深度和精度解决真实软件工程和知识工作中的最困难问题。 `gemini-4-carbon`：Gemini 4 Carbon——我们能力最强的推理模型，专为持续智能体编码、多模态知识工作、科学发现和网络安全防御而构建。 `gemini-4-hydrogen`：Gemini 4 Hydrogen——具备前沿智能水平的模型，专为编码、智能体工作流和多模态知识工作中的快速、可靠执行而构建。 `gemini-4-neon`：Gemini 4 Neon——前沿智能，可在复杂软件工程、分析和科学工作流中快速完成端到端任务。 `gemini-3.8-flash-tts`：Gemini 3.8 Flash TTS——用于语音设计和双人剧本控制的旗舰 TTS 模型。可提示自定义声音人设、逐行指导表达，并添加发声效果。 `gemini-3.8-flash-lite-tts`：Gemini 3.8 Flash Lite TTS——高速且经济高效，非常适合快速配音、媒体本地化和高吞吐量语音智能体。可直接替代 gemini-3.1-flash-tts-preview。 `gemini-3.5-transcribe`：Gemini 3.5 Transcribe——低延迟语音转文本模型，具有基于话语的语言检测、说话人区分、词级时间戳和自定义词汇偏置功能。 `gemini-transcribe-1`：Gemini Transcribe 1——用于最长 8 小时预录制音频的语音转文本模型，具有词级时间戳、8 说话人区分、1,000 词条自定义词汇和智能转写功能。 `lyria-3-clip-preview`：我们的低延迟音乐生成模型，针对高保真音频片段和精确的节奏控制进行了优化。 `lyria-3-pro-preview`：我们先进的全曲生成模型，具有深入的作曲理解能力，针对跨多种音乐风格的精确结构控制和复杂过渡进行了优化。 `gemini-robotics-er-1.6-preview`：Gemini Robotics-ER 1.6 Preview。 `gemini-robotics-er-2-preview`：Gemini Robotics Embodied Reasoning 2 Preview。 `lyria-3.5`：我们的旗舰音乐生成模型，针对具有复杂结构连贯性的全长歌曲进行了优化。 `gemini-omni-1.2-flash`：Gemini Omni 1.2 Flash——我们最新的多模态模型，用于快速、对话式的视频生成、编辑和电影级控制。 `gemini-omni-1.1-flash`：我们的高性能多模态模型，专为快速、对话式的视频生成、编辑和电影级控制而设计。 `gemini-omni-flash-preview`：我们用于对话式视频生成、编辑和电影级控制的多模态模型的预览版。 |
| `generation_config` | `GenerationConfig` | 否 | 仅输入。模型交互的配置参数。 |
| `generation_config.seed` | `integer` | 否 | 解码时用于保证可复现性的随机种子。 |
| `generation_config.stop_sequences` | `string array` | 否 | 一组字符序列，出现时停止输出交互。 |
| `generation_config.tool_choice` | [`ToolChoiceConfig`](/api-reference/interactions-api/create-interaction#Resource:ToolChoiceConfig) or `string enum` | 否 | 工具选择配置。**可能的类型：** |
| `generation_config.tool_choice.allowed_tools` | `AllowedTools` | 否 | 允许使用的工具。 |
| `generation_config.tool_choice.allowed_tools.mode` | `string enum` | 否 | 工具选择模式。可选值： `auto`：自动选择工具。 `any`：任选工具。 `none`：不选择工具。 `validated`：经验证的工具选择。 |
| `generation_config.tool_choice.allowed_tools.tools` | `string array` | 否 | 允许使用的工具名称。 |
| `generation_config.stream_function_call_arguments` | `boolean` | 否 | 为 true 时，单个函数调用的参数会以多个 `arguments_delta` 片段流式输出。与工具选择模式无关。 |
| `generation_config.thinking_level` | `ThinkingLevel` | 否 | 模型应生成的思考 token 级别。可选值： `minimal`：几乎不思考。 `low`：低思考级别。 `medium`：中等思考级别。 `high`：高思考级别。 `xhigh`：超高思考级别，高于 `high`。 |
| `generation_config.thinking_summaries` | `ThinkingSummaries` | 否 | 是否在响应中包含思考摘要。 可选值： `auto`：自动生成思考摘要。 `none`：不生成思考摘要。 |
| `generation_config.max_output_tokens` | `integer` | 否 | 响应中包含的最大 token 数。 |
| `generation_config.video_config` | `VideoConfig` | 否 | 视频生成的配置。 |
| `generation_config.video_config.task` | `string enum` | 否 | 可选的视频生成任务模式。如果未指定，模型会根据提供的文本提示和输入媒体自动确定合适的模式。可选值： `text_to_video`：仅根据文本提示生成视频。 `image_to_video`：根据一到两张源图像生成视频。第一张图像定义起始帧，可选的第二张图像定义结束帧。 `reference_to_video`：使用参考媒体（如图像、音频或视频）生成视频。 `edit`：修改已有的输入视频。 `extend`：延长已有的输入视频。 |
| `generation_config.transcription_config` | `TranscriptionConfig` | 否 | 可选。语音识别（转写）的配置。如果提供，则启用 ASR。 |
| `generation_config.transcription_config.language_codes` | `string array` | 否 | 可选。BCP-47 语言代码，提供音频中出现的语言的提示。如果省略或为空，默认为自动语言检测。 |
| `generation_config.transcription_config.custom_vocabulary` | `string array` | 否 | 可选。自定义词汇短语列表，用于引导语音识别模型识别特定术语。 |
| `generation_config.transcription_config.mode` | `TranscriptionMode` or `string enum` | 否 | 区分式转写模式的选项或枚举。**可能的类型：** |
| `generation_config.transcription_config.mode.type` | `object` | 是 | 值：`smart`；值：`verbatim` |
| `generation_config.transcription_config.mode.source_text` | `string` | 否 | 要通过语音指令编辑或重写的源文本。如果提供，模型将执行语音驱动的编辑并输出最终确定的替换文本。 |
| `generation_config.transcription_config.mode.timestamp_granularities` | `string array` | 否 | 可选。转写输出中包含的时间戳粒度。支持的值："word"。如果为空，则不生成时间戳。 |
| `generation_config.transcription_config.mode.diarization_mode` | `string` | 否 | 可选。配置说话人区分。支持的值："speaker"。 |
| `generation_config.structured_speech_config` | `SpeakerConfig` or `SpeechConfig array` | 否 | 语音和多说话人配置。**可能的类型：** |
| `generation_config.structured_speech_config.speakers` | `SpeechConfig array` | 否 | 各个说话人的配置。 |
| `generation_config.structured_speech_config.speakers.voice` | `string` | 否 | 说话人的声音。 |
| `generation_config.structured_speech_config.speakers.language` | `string` | 否 | 语音的语言。 |
| `generation_config.structured_speech_config.speakers.speaker` | `string` | 否 | 说话人的名称，应与提示中给出的说话人名称一致。 |
| `generation_config.structured_speech_config.text_normalization` | `string enum` | 否 | 控制语音合成前的文本规范化。可选值： `auto`：根据模型和语音模式自动决定是否应用文本规范化。 `enabled`：对数字、货币、日期和单位启用文本规范化。 `disabled`：对已预规范化或音素化的输入禁用文本规范化。 |
| `generation_config.structured_speech_config.voice` | `string` | 否 | 说话人的声音。 |
| `generation_config.structured_speech_config.language` | `string` | 否 | 语音的语言。 |
| `generation_config.structured_speech_config.speaker` | `string` | 否 | 说话人的名称，应与提示中给出的说话人名称一致。 |
| `cache_control` | `RequestCacheControl` or `string enum` | 否 | 仅输入。此轮次的请求级前缀缓存控制。省略时，应用项目或平台默认值。不会存储，也不会跨 `previous_interaction_id` 轮次继承。**可能的类型：** |
| `cache_control.mode` | `string enum` | 是 | 请求级前缀缓存模式。省略 `cache_control` 时应用项目或平台默认值。可选值： `off`：在此轮次禁用所有缓存写入，但仍允许缓存读取查找。 |
| `system_instruction` | `string` | 否 | 交互的系统指令。 |
| `tools` | [`Tool`](/api-reference/interactions-api/create-interaction#Resource:Tool) `array` | 否 | 模型在交互期间可以调用的工具声明列表。 |
| `input` | [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) or [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) `array` or [`Step`](/api-reference/interactions-api/create-interaction#Resource:Step) `array` or `string` | 否 | 交互的输入。 |
| `usage` | `Usage` | 否 | 仅输出。交互请求的 token 使用统计。 |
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
| `response_format` | [`ResponseFormat`](/api-reference/interactions-api/create-interaction#Resource:ResponseFormat) or [`ResponseFormat`](/api-reference/interactions-api/create-interaction#Resource:ResponseFormat) `array` | 否 | 强制生成的响应为符合此字段中指定的 JSON schema 的 JSON 对象。**可能的类型：** |
| `previous_interaction_id` | `string` | 否 | 上一个交互的 ID（如果有）。 |
| `environment` | [`EnvironmentConfig`](/api-reference/interactions-api/create-interaction#Resource:EnvironmentConfig) or `string` | 否 | 交互的环境配置。可以是用于指定远程环境源的对象，也可以是引用现有环境 ID 的字符串。**可能的类型：** |
| `environment.type` | `object` | 是 | 值：`remote` |
| `environment.sources` | `Source array` | 否 | — |
| `environment.sources.type` | `string enum` | 否 | 可选值： `gcs`：Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `environment.sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，这里是 Cloud Storage 路径；对于 GitHub，这里是 GitHub 路径。 |
| `environment.sources.target` | `string` | 否 | 该来源应出现在环境中的位置。 |
| `environment.sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `environment.sources.encoding` | `string` | 否 | 内联内容可选的编码方式（例如 `base64`）。 |
| `environment.network` | [`EnvironmentNetworkEgressAllowlist`](/api-reference/interactions-api/create-interaction#Resource:EnvironmentNetworkEgressAllowlist) or `string enum` | 否 | 该环境的网络配置。**可能的类型：** |
| `environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设置为 `"disabled"` 可阻断所有网络出站流量。**可能的类型：** |
| `environment.network.allowlist.domain` | `string` | 是 | 允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 可允许所有域名。 |
| `environment.network.allowlist.transform` | `object` | 否 | 要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头的值（例如 "Bearer your-token"）。 |
| `environment.network.allowlist.credential` | `string` | 否 | 可选。通过 ID 引用由服务端托管的 Credential 资源。 |
| `environment.environment_id` | `string` | 否 | 可选。该交互的环境 ID。若指定，请求将更新已有环境而不是创建新环境；恢复已有环境时，仅用于创建的字段（`env` 与 `sources`）无法更新。 |
| `environment.env` | `object` or `string` | 否 | 要在沙箱环境中设置的环境变量。**可能的类型：** |
| `environment.mode` | `string enum` | 否 | 该环境的计算生命周期模式。可选值： `on_demand`：该环境的计算生命周期模式。 `self_hosted`：该环境的计算生命周期模式。 |
| `environment.custom_config` | `object` | 否 | 可选。由客户自定义的任意 JSON 配置，会透传给自托管环境的轮询器。仅在 `mode` 为 `SELF_HOSTED` 时受支持。 |
| `environment_id` | `string` | 否 | 仅输出。交互的环境 ID。仅当请求中设置了环境配置时才会填充。 |
| `service_tier` | `ServiceTier` | 否 | 交互的服务层级。 可选值： `flex`：Flex 服务层级。 `standard`：标准服务层级。 `priority`：优先服务层级。 |
| `webhook_config` | `WebhookConfig` | 否 | 可选。用于在交互完成时接收通知的 Webhook 配置。 |
| `webhook_config.uris` | `string array` | 否 | 可选。如果设置，这些 Webhook URI 将用于 Webhook 事件，而不是已注册的 Webhook。 |
| `webhook_config.user_metadata` | `object` | 否 | 可选。每次向 Webhook 发送事件时返回的用户元数据。 |
| `safety_settings` | `SafetySetting array` | 否 | 交互的安全设置。 |
| `safety_settings.type` | `HarmCategory` | 是 | 要屏蔽的危害类别类型。 可选值： `hate_speech`：基于特定属性煽动针对个人或群体的暴力或仇恨的内容。 `dangerous_content`：宣传、促成或允许危险活动的内容。 `harassment`：辱骂、威胁或意图欺凌、折磨或嘲弄的内容。 `sexually_explicit`：包含色情露骨材料的内容。 `jailbreak`：旨在绕过安全过滤器的提示词。 |
| `safety_settings.threshold` | `string enum` | 是 | 屏蔽内容的阈值。如果危害概率超过此阈值，内容将被屏蔽。 可选值： `block_low_and_above`：屏蔽危害概率为低或更高的内容。 `block_medium_and_above`：屏蔽危害概率为中或更高的内容。 `block_only_high`：屏蔽危害概率为高的内容。 `off`：完全关闭安全过滤器。 |
| `safety_settings.method` | `string enum` | 否 | 可选。屏蔽内容的方法。如果未指定，默认行为是使用概率分数。 可选值： `severity`：危害屏蔽方法同时使用概率和严重程度分数。 `probability`：危害屏蔽方法使用概率分数。 |
| `labels` | `object` | 否 | 请求中用户自定义元数据的标签。标签键和值的长度不能超过 63 个字符（Unicode 码点），且只能包含小写字母、数字字符、下划线和短横线。允许使用国际字符。标签值可选。标签键必须以字母开头。 |
| `errors` | `Error array` | 否 | 仅输出。记录在交互上的诊断故障/平台错误。 |
| `errors.code` | `string` | 否 | 标识错误类型的 URI。 |
| `errors.message` | `string` | 否 | 人类可读的错误消息。 |
| `continuation_token` | `string` | 否 | 用于恢复长时间解码的不透明令牌。输出：当状态为 REQUIRES_CONTINUATION 且可以恢复解码时设置。输入：在创建下一个交互以继续解码时，将最新的令牌原样传回。 |
| `stream` | `boolean` | 否 | 仅输入。交互是否以流式方式传输。 |
| `store` | `boolean` | 否 | 仅输入。是否存储响应和请求以便后续检索。 |
| `background` | `boolean` | 否 | 仅输入。是否在后台运行模型交互。 |
| `agent` | `AgentOption` | 否 | 用于生成交互的 `Agent` 名称。 可选值： `deep-research-preview-04-2026`：Gemini Deep Research 智能体 `deep-research-max-preview-04-2026`：Gemini Deep Research Max 智能体 `antigravity-preview-05-2026`：使用 Antigravity 托管智能体执行需要推理、文件操作和工具使用的多步骤任务。 `antigravity-preview-09-2026`：使用 Antigravity 托管智能体执行需要推理、文件操作和工具使用的多步骤任务。 |
| `agent_config` | `AntigravityAgentConfig` or `DeepResearchAgentConfig` or `DynamicAgentConfig` | 否 | 智能体交互的配置参数。**可能的类型：** |
| `agent_config.type` | `object` | 是 | 值：`antigravity`；值：`deep-research`；值：`dynamic` |
| `agent_config.model` | `string` | 否 | 用于智能体推理的模型。 |
| `agent_config.max_total_tokens` | `string` | 否 | 智能体运行期间的最大总 tokens 数。 |
| `agent_config.thinking_summaries` | `ThinkingSummaries` | 否 | 是否在响应中包含思考摘要。 可选值： `auto`：自动生成思考摘要。 `none`：不生成思考摘要。 |
| `agent_config.visualization` | `string enum` | 否 | 是否在响应中包含可视化。 可选值： `off`：不包含可视化。 `auto`：自动包含可视化。 |
| `agent_config.collaborative_planning` | `boolean` | 否 | 为 Deep Research 智能体启用人工介入规划。如果设为 true，Deep Research 智能体将在响应中提供研究计划。只有在用户于下一轮确认该计划后，智能体才会继续执行。 |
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

## 数据模型

### Content

响应的内容。

**多态类型：**


****[AudioContent](/api-reference/interactions-api/create-interaction#Resource:AudioContent)****

音频内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`audio` |
| `data` | `string` | 否 | 音频内容。 |
| `uri` | `string` | 否 | 音频的 URI。 |
| `channels` | `integer` | 否 | 音频的声道数。 |
| `sample_rate` | `integer` | 否 | 音频的采样率。 |
| `processing` | `AudioMediaProcessing` or `string enum` | 否 | 模型如何处理此音频以进行理解。**可能的类型：** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | 可选。片段开始时间，相对于音频流的起点。以十进制秒数加 's' 后缀表示，例如 "10.5s"。必须为非负数。 |
| `processing.end_offset` | `string` | 否 | 可选。片段结束时间，相对于音频流的起点。以十进制秒数加 's' 后缀表示，例如 "30s"。必须为正数，且在设置了 `start_offset` 时必须大于 `start_offset`。 |
| `mime_type` | `string enum` | 否 | 音频的 MIME 类型。可选值： `audio/wav`：WAV 音频格式。 `audio/mp3`：MP3 音频格式。 `audio/aiff`：AIFF 音频格式。 `audio/aac`：AAC 音频格式。 `audio/ogg`：OGG 音频格式。 `audio/flac`：FLAC 音频格式。 `audio/mpeg`：MPEG 音频格式。 `audio/m4a`：M4A 音频格式。 `audio/l16`：L16 音频格式。 `audio/opus`：OPUS 音频格式。 `audio/alaw`：ALAW 音频格式。 `audio/mulaw`：MULAW 音频格式。 `audio/webm`：WEBM 音频格式。 |


**示例**

**音频**

```json
{
  "type": "audio",
  "data": "BASE64_ENCODED_AUDIO",
  "mime_type": "audio/wav"
}
```


****[DocumentContent](/api-reference/interactions-api/create-interaction#Resource:DocumentContent)****

文档内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`document` |
| `data` | `string` | 否 | 文档内容。 |
| `uri` | `string` | 否 | 文档的 URI。 |
| `resolution` | `MediaResolution` | 否 | 媒体的分辨率。当 content_layers 中选择 PAGE_IMAGE 时适用。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `processing` | `DocumentMediaProcessing` or `string enum` | 否 | 模型如何处理此文档以进行理解。**可能的类型：** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.page_options` | `PageProcessingOptions` | 否 | 分页文档的选项。仅对分页文档 MIME 类型（例如 PDF、Office 文档和演示文稿）有效。 |
| `processing.page_options.start_page` | `integer` | 否 | 可选。从 1 开始的起始页码（含）。 |
| `processing.page_options.end_page` | `integer` | 否 | 可选。从 1 开始的结束页码（含）。如果设置了 `start_page`，则必须 >= `start_page`。 |
| `processing.page_options.content_layers` | `string enum array` | 否 | 可选。要从分页文档中提取的内容层。可选值： `page_image`：页面的渲染图像。 `page_text`：页面的文本。 |
| `processing.spreadsheet_options` | `SpreadsheetProcessingOptions` | 否 | 电子表格的选项。仅对电子表格 MIME 类型（.xlsx、.xls、.ods）有效。 |
| `processing.spreadsheet_options.visible_cells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的整个已占用区域。 |
| `processing.spreadsheet_options.sheet_index` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始计数），按工作簿顺序排列。如果未设置，则提取所有工作表。 |
| `processing.spreadsheet_options.content_layers` | `string enum array` | 否 | 可选。要从电子表格中提取的内容层。可选值： `visual`：工作表的渲染图像。 `data`：单元格值、合并和格式。 `formulas`：公式表达式及其计算结果。 |
| `mime_type` | `string enum` | 否 | 文档的 MIME 类型。可选值： `application/pdf`：PDF 文档格式。 `text/csv`：CSV 文档格式。 `application/vnd.openxmlformats-officedocument.presentationml.presentation`：PPTX 演示文稿格式。 `application/vnd.ms-powerpoint`：PPT 演示文稿格式。 `application/vnd.oasis.opendocument.presentation`：ODP 演示文稿格式。 `application/vnd.openxmlformats-officedocument.wordprocessingml.document`：DOCX 文档格式。 `application/msword`：DOC 文档格式。 `application/vnd.openxmlformats-officedocument.wordprocessingml.template`：DOTX 文档模板格式。 `application/vnd.oasis.opendocument.text`：ODT 文档格式。 `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`：XLSX 电子表格格式。 `application/vnd.ms-excel`：XLS 电子表格格式。 `application/vnd.oasis.opendocument.spreadsheet`：ODS 电子表格格式。 |


**示例**

**文档**

```json
{
  "type": "document",
  "data": "BASE64_ENCODED_DOCUMENT",
  "mime_type": "application/pdf"
}
```


****[ImageContent](/api-reference/interactions-api/create-interaction#Resource:ImageContent)****

图像内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`image` |
| `data` | `string` | 否 | 图像内容。 |
| `uri` | `string` | 否 | 图像的 URI。 |
| `resolution` | `MediaResolution` | 否 | 媒体的分辨率。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `annotations` | `ImageAnnotation array` | 否 | 此图像的元数据和注释。**可能的类型：** |
| `annotations.type` | `object` | 是 | 值：`image_metadata`；值：`url_citation` |
| `annotations.reference_type` | `string enum` | 否 | 模型如何使用此图像。可选值： `base_image`：要编辑的图像；掩码将应用于此图像。每轮最多一个。如果没有标记任何图像，模型会选择要编辑的图像。 `mask`：基础图像上的掩码。白色像素标记要编辑的区域。每次掩码编辑恰好一个；必须与基础图像的尺寸一致。 |
| `annotations.url` | `string` | 否 | URL。 |
| `annotations.title` | `string` | 否 | URL 的标题。 |
| `annotations.image_url` | `string` | 否 | 用于 grounding 的来源中图像的 URL。 |
| `mime_type` | `string enum` | 否 | 图像的 MIME 类型。可选值： `image/png`：PNG 图像格式。 `image/jpeg`：JPEG 图像格式。 `image/webp`：WebP 图像格式。 `image/heic`：HEIC 图像格式。 `image/heif`：HEIF 图像格式。 `image/gif`：GIF 图像格式。 `image/bmp`：BMP 图像格式。 `image/tiff`：TIFF 图像格式。 |


**示例**

**图像**

```json
{
  "type": "image",
  "data": "BASE64_ENCODED_IMAGE",
  "mime_type": "image/png"
}
```


****[TextContent](/api-reference/interactions-api/create-interaction#Resource:TextContent)****

文本内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `text` | `string` | 是 | 文本内容。 |
| `type` | `object` | 是 | 值：`text` |
| `annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `annotations.file_name` | `string` | 否 | 文件的名称。 |
| `annotations.source` | `string` | 否 | 文本某一部分的来源归属。 |
| `annotations.custom_metadata` | `object` | 否 | 用户提供的关于检索上下文的元数据。 |
| `annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `annotations.media_id` | `string` | 否 | 图像引用情况下的媒体 ID（如适用）。 |
| `annotations.start_index` | `integer` | 否 | 归属于此来源的响应片段的起点。索引表示片段起点，以字节为单位。 |
| `annotations.end_index` | `integer` | 否 | 归属片段的终点（不含）。 |
| `annotations.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `annotations.name` | `string` | 否 | 地点的标题。 |
| `annotations.url` | `string` | 否 | 地点的 URI 引用。；URL。 |
| `annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成有关 Google 地图中特定地点功能回答的评论摘录。 |
| `annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `annotations.review_snippets.review_id` | `string` | 否 | 评论摘录的 ID。 |
| `annotations.speaker` | `string` | 否 | 与此轮次关联的说话人。；可选。此单词的说话人标签（例如 "spk_1"、"spk_2"）。在 TranscriptionConfig 中设置 diarization_mode 时提供。 |
| `annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `annotations.title` | `string` | 否 | URL 的标题。 |
| `annotations.image_url` | `string` | 否 | 用于 grounding 的来源中图像的 URL。 |
| `annotations.text` | `string` | 否 | 转写的单词。 |
| `annotations.start_offset` | `string` | 否 | 单词相对于音频起点的时间开始偏移。当 timestamp_granularities 包含 "word" 时提供。 |
| `annotations.end_offset` | `string` | 否 | 单词相对于音频起点的时间结束偏移。当 timestamp_granularities 包含 "word" 时提供。 |
| `annotations.language_code` | `string` | 否 | 可选。表示此单词或片段所检测语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `verbatim` 转写模式下自动填充。 |


**示例**

**文本**

```json
{
  "type": "text",
  "text": "Hello, how are you?"
}
```


****[VideoContent](/api-reference/interactions-api/create-interaction#Resource:VideoContent)****

视频内容块。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`video` |
| `data` | `string` | 否 | 视频内容。 |
| `uri` | `string` | 否 | 视频的 URI。 |
| `resolution` | `MediaResolution` | 否 | 媒体的分辨率。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `processing` | `MediaProcessing` or `string enum` | 否 | 模型如何处理此视频以进行理解。**可能的类型：** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | 可选。片段开始时间。以十进制秒数加 's' 后缀表示，例如 "10.5s"。必须为非负数。 |
| `processing.end_offset` | `string` | 否 | 可选。片段结束时间。以十进制秒数加 's' 后缀表示，例如 "30s"。必须为非负数，且在设置了 `start_offset` 时必须大于 `start_offset`。 |
| `processing.fps` | `number` | 否 | 可选。视频帧率采样密度。 |
| `processing.content_layers` | `string enum array` | 否 | 可选。要从视频中提取的内容层。可选值： `frames`：视频帧。 `audio`：视频的音频。 `transcript`：音轨的转写文本。 |
| `name` | `string` | 否 | 此内容块的用户定义名称。模型可以在最终响应中引用它。 |
| `mime_type` | `string enum` | 否 | 视频的 MIME 类型。可选值： `video/mp4`：MP4 视频格式。 `video/mpeg`：MPEG 视频格式。 `video/mpg`：MPG 视频格式。 `video/mov`：MOV 视频格式。 `video/avi`：AVI 视频格式。 `video/x-flv`：FLV 视频格式。 `video/webm`：WebM 视频格式。 `video/wmv`：WMV 视频格式。 `video/3gpp`：3GPP 视频格式。 |


**示例**

**视频**

```json
{
  "type": "video",
  "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
}
```


### Tool

模型可使用的工具。

**多态类型：**


****CodeExecution****

模型可用于执行代码的工具。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`code_execution` |


**示例**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "code_execution"
    }],
    "input": "Calculate the first 10 Fibonacci numbers"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{"type": "code_execution"}],
    input="Calculate the first 10 Fibonacci numbers",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [{type: 'code_execution'}],
  input: 'Calculate the first 10 Fibonacci numbers',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CodeExecution;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(new CodeExecution()))
        .input(InteractionsInput.of("Calculate the first 10 Fibonacci numbers"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.CodeExecution{})

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Calculate the first 10 Fibonacci numbers")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****ComputerUse****

模型可用于与计算机交互的工具。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`computer_use` |
| `environment` | `string enum` | 否 | 操作所在的环境。 可选值： `browser`：在 Web 浏览器中操作。 `mobile`：在移动环境中操作。 `desktop`：在桌面环境中操作。 |
| `excluded_predefined_functions` | `string array` | 否 | 从模型调用中排除的预定义函数列表。 |
| `enable_prompt_injection_detection` | `boolean` | 否 | 是否对计算机使用请求启用提示注入检测检查。 |
| `disabled_safety_policies` | `string enum array` | 否 | 可选。计算机使用中被禁用的安全策略。 可选值： `financial_transactions`：金融交易的安全策略。 `sensitive_data_modification`：敏感数据修改的安全策略。 `communication_tool`：通信工具（例如 Gmail、Chat、Meet）的安全策略。 `account_creation`：账户创建的安全策略。 `data_modification`：数据修改的安全策略。 `user_consent_management`：用户同意管理的安全策略。 `legal_terms_and_agreements`：法律条款和协议的安全策略。 |


**示例**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "computer_use"
    }],
    "input": "Find a flight to Tokyo"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{"type": "computer_use"}],
    input="Find a flight to Tokyo",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [{type: 'computer_use'}],
  input: 'Find a flight to Tokyo',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.ComputerUse;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(new ComputerUse()))
        .input(InteractionsInput.of("Find a flight to Tokyo"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.ComputerUse{})

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Find a flight to Tokyo")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****FileSearch****

模型可用于搜索文件的工具。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`file_search` |
| `file_search_store_names` | `string array` | 否 | 要搜索的文件搜索存储名称。 |
| `top_k` | `integer` | 否 | 要检索的语义检索分块数量。 |
| `metadata_filter` | `string` | 否 | 应用于语义检索文档和分块的元数据过滤器。 |


**示例**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "file_search",
      "file_search_store_names": ["fileSearchStores/m64d1sevsr4y-xfyawui3fxqg"]
    }],
    "input": "Who is the author of the book?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()

# Create a file search store so we have a valid one to use.
store = client.file_search_stores.create()

response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[
        {"type": "file_search", "file_search_store_names": [store.name]}
    ],
    input="What documents are available?",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});

// Create a file search store so we have a valid one to use.
const store = await ai.fileSearchStores.create({});
if (!store.name) {
  throw new Error('Store creation failed: Name is undefined');
}

const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'file_search',
      file_search_store_names: [store.name],
    },
  ],
  input: 'What documents are available?',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.FileSearch;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import com.google.genai.types.CreateFileSearchStoreConfig;
import com.google.genai.types.FileSearchStore;
import java.util.List;

Client client = new Client();

// Create a file search store so we have a valid one to use.
FileSearchStore store =
    client.fileSearchStores.create(CreateFileSearchStoreConfig.builder().build());
String storeName = store.name().orElseThrow();

FileSearch tool = FileSearch.builder().fileSearchStoreNames(List.of(storeName)).build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(tool))
        .input(InteractionsInput.of("What documents are available?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }


    tool := gaos_interactions.NewTool(gaos_interactions.FileSearch{
        FileSearchStoreNames: []string{store.Name},
    })

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What documents are available?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****[Function](/api-reference/interactions-api/create-interaction#Resource:Function)****

模型可使用的工具。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`function` |
| `name` | `string` | 否 | 函数的名称。 |
| `description` | `string` | 否 | 对该函数的描述。 |
| `parameters` | `object` | 否 | 该函数参数的 JSON Schema。支持 JSON Schema 的一个子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 会被忽略且不强制执行。 |
| `defer_loading` | `boolean` | 否 | 如果为 true，则延迟加载该函数。 |
| `short_description` | `string` | 否 | 对该函数的简短描述，会作为 `defer_loading` 设为 true 的函数的摘要展示给模型。 |


**示例**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "function",
      "name": "get_weather",
      "description": "Get the current weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. San Francisco, CA"
          }
        },
        "required": ["location"]
      }
    }],
    "input": "What is the weather like in Boston, MA?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{
        "type": "function",
        "name": "get_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": (
                        "The city and state, e.g. San Francisco, CA"
                    ),
                }
            },
            "required": ["location"],
        },
    }],
    input="What is the weather like in Boston?",
)
print(response.steps[-1])
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'function',
      name: 'get_weather',
      description: 'Get the current weather in a given location',
      parameters: {
        type: 'object',
        properties: {
          location: {
            type: 'string',
            description: 'The city and state, e.g. San Francisco, CA',
          },
        },
        required: ['location'],
      },
    },
  ],
  input: 'What is the weather like in Boston?',
});
console.log(interaction.steps.at(-1));
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Function;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;
import java.util.Map;

Client client = new Client();
Map<String, Object> parameters =
    Map.of(
        "type", "object",
        "properties",
            Map.of(
                "location",
                Map.of(
                    "type", "string",
                    "description", "The city and state, e.g. San Francisco, CA")),
        "required", List.of("location"));
Function functionTool =
    Function.builder()
        .name("get_weather")
        .description("Get the current weather in a given location")
        .parameters(parameters)
        .build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(functionTool))
        .input(InteractionsInput.of("What is the weather like in Boston?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
List<Step> steps = interaction.steps().orElse(List.of());
if (!steps.isEmpty()) {
  System.out.println(steps.get(steps.size() - 1));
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
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    function := gaos_interactions.Function{
        Name:        genai.Ptr("get_weather"),
        Description: genai.Ptr("Get the current weather in a given location"),
        Parameters: map[string]any{
            "type": "object",
            "properties": map[string]any{
                "location": map[string]any{
                    "type":        "string",
                    "description": "The city and state, e.g. San Francisco, CA",
                },
            },
            "required": []string{"location"},
        },
    }

    tool := gaos_interactions.NewTool(function)

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the weather like in Boston, MA?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil {
        for _, step := range res.Interaction.Steps {
            if step.FunctionCallStep != nil {
                fmt.Println("Function Call:", step.FunctionCallStep.Name)
                fmt.Println("Arguments:", step.FunctionCallStep.Arguments)
            }
        }
    }
}
```

:::


****GoogleMaps****

模型可用于调用 Google 地图的工具。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`google_maps` |
| `enable_widget` | `boolean` | 否 | 是否在响应的工具调用结果中返回微件上下文令牌。 |
| `latitude` | `number` | 否 | 用户所在位置的纬度。 |
| `longitude` | `number` | 否 | 用户所在位置的经度。 |


**示例**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "google_maps",
      "latitude": 37.7749,
      "longitude": -122.4194
    }],
    "input": "What is the best food near me?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[
        {"type": "google_maps", "latitude": 37.7749, "longitude": -122.4194}
    ],
    input="What is the best food near me?",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'google_maps',
      latitude: 37.7749,
      longitude: -122.4194,
    },
  ],
  input: 'What is the best food near me?',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GoogleMaps;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
GoogleMaps tool = GoogleMaps.builder().latitude(37.7749).longitude(-122.4194).build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(tool))
        .input(InteractionsInput.of("What is the best food near me?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.GoogleMaps{
        Latitude:  genai.Ptr(37.7749),
        Longitude: genai.Ptr(-122.4194),
    })

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the best food near me?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****GoogleSearch****

模型可用于搜索 Google 的工具。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`google_search` |
| `search_types` | `string enum array` | 否 | 要启用的搜索 grounding 类型。可选值： `web_search`：设置该字段将启用网页搜索，仅返回文本结果。 `image_search`：设置该字段将启用图片搜索，会返回图片字节。 |


**示例**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "google_search"
    }],
    "input": "Who is the current president of France?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{"type": "google_search"}],
    input="Who is the current president of France?",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [{type: 'google_search'}],
  input: 'Who is the current president of France?',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(new GoogleSearch()))
        .input(InteractionsInput.of("Who is the current president of France?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.GoogleSearch{})

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Who is the current president of France?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****McpServer****

MCPServer 是一个可供模型调用以执行操作的服务器。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`mcp_server` |
| `name` | `string` | 否 | MCPServer 名称。 |
| `url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `headers` | `object` | 否 | 可选：如需使用，用于认证请求头、超时等设置的字段。 |
| `allowed_tools` | `AllowedTools array` | 否 | 允许使用的工具。 |
| `allowed_tools.mode` | `string enum` | 否 | 工具选择模式。可选值： `auto`：自动选择工具。 `any`：任选工具。 `none`：不选择工具。 `validated`：经验证的工具选择。 |
| `allowed_tools.tools` | `string array` | 否 | 允许使用的工具名称。 |
| `defer_loading` | `boolean` | 否 | 如果为 true，则延迟加载此 MCP 服务器上的工具。 |
| `credential` | `string` | 否 | 可选，通过 ID 引用由服务端托管的 Credential 资源。 |


**示例**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "mcp_server",
      "name": "weather_service",
      "url": "https://gemini-api-demos.uc.r.appspot.com/mcp"
    }],
    "input": "Today is 12-05-2025, what is the temperature today in London?"
  }'
```

@tab Python

```python
import os

from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{
        "type": "mcp_server",
        "name": "weather_service",
        "url": "https://gemini-api-demos.uc.r.appspot.com/mcp",
    }],
    input="Today is 12-05-2025, what is the temperature today in London?",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'mcp_server',
      name: 'weather_service',
      url: 'https://gemini-api-demos.uc.r.appspot.com/mcp',
    },
  ],
  input: 'Today is 12-05-2025, what is the temperature today in London?',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.MCPServer;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
MCPServer mcpTool =
    MCPServer.builder()
        .name("weather_service")
        .url("https://gemini-api-demos.uc.r.appspot.com/mcp")
        .build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(mcpTool))
        .input(
            InteractionsInput.of(
                "Today is 12-05-2025, what is the temperature today in London?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "os"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    mcpServer := gaos_interactions.MCPServer{
        Name: genai.Ptr("weather_service"),
        URL:  genai.Ptr("https://gemini-api-demos.uc.r.appspot.com/mcp"),
    }
    tool := gaos_interactions.NewTool(mcpServer)

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Today is 12-05-2025, what is the temperature today in London?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::


****ToolSearch****

允许模型按需动态搜索工具并将其加载到模型上下文中的工具。这使客户端无需预先加载所有工具定义，并有助于减少整体 token 使用量和成本。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`tool_search` |
| `name` | `string` | 否 | 函数的名称。仅在客户端执行时设置。 |
| `description` | `string` | 否 | 函数的描述。仅在客户端执行时设置。 |
| `parameters` | `object` | 否 | 函数参数的 JSON Schema。仅在客户端执行时设置。 |
| `execution` | `string enum` | 否 | 工具搜索的执行模式。 可选值： `server`：服务端执行模式。默认。 `client`：客户端执行模式。 |


****UrlContext****

模型可用于获取 URL 上下文的工具。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`url_context` |


**示例**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "url_context"
    }],
    "input": "Summarize https://www.example.com"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{"type": "url_context"}],
    input="Summarize https://www.example.com",
)
print(response.output_text)
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [{type: 'url_context'}],
  input: 'Summarize https://www.example.com',
});
console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.URLContext;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;

Client client = new Client();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(new URLContext()))
        .input(InteractionsInput.of("Summarize https://www.example.com"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    tool := gaos_interactions.NewTool(gaos_interactions.URLContext{})

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Summarize https://www.example.com")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

:::

### InteractionSseEvent

**多态类型：**


****ErrorEvent****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `event_type` | `object` | 是 | 值：`error` |
| `error` | `Error` | 否 | — |
| `error.code` | `string` | 否 | 标识错误类型的 URI。 |
| `error.message` | `string` | 否 | 人类可读的错误消息。 |
| `event_id` | `string` | 否 | 用于从此事件恢复交互流的 event_id token。 |


**示例**

**错误事件**

```json
{
  "error": {
    "code": "not_found",
    "message": "Failed to get completed interaction: Result not found."
  },
  "event_type": "error"
}
```


****InteractionCompletedEvent****

表示交互已完成。当交互收到 Complete/Cancel 或自然终止时发送。此后不能再向该交互发送任何输入。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `interaction` | `InteractionSseEventInteraction` | 是 | 在流末尾发出的部分完成的交互资源。 |
| `interaction.id` | `string` | 是 | 仅输出。交互完成结果的唯一标识符。 |
| `interaction.status` | `string enum` | 是 | 仅用于输出。该交互的状态。可选值： `in_progress`：交互正在进行中。 `requires_action`：该交互需要用户执行操作或提供输入。 `completed`：该交互已完成。 `failed`：该交互失败。 `cancelled`：该交互已被取消。 `incomplete`：该交互已完成，但结果不完整（例如触及 max_tokens）。 |
| `interaction.model` | `string` | 否 | 将补全你的 prompt 的模型。 |
| `interaction.created` | `string` | 否 | 仅用于输出。响应的创建时间，采用 ISO 8601 格式。 |
| `interaction.updated` | `string` | 否 | 仅用于输出。响应的最后更新时间，采用 ISO 8601 格式。 |
| `interaction.usage` | `Usage` | 否 | 仅输出。交互请求的 token 使用统计。 |
| `interaction.usage.total_input_tokens` | `integer` | 否 | prompt（上下文）中的 token 数量。 |
| `interaction.usage.initial_input_tokens` | `integer` | 否 | 该交互第一轮中使用的输入 token 数量。 |
| `interaction.usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `interaction.usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `interaction.usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `interaction.usage.total_cached_tokens` | `integer` | 否 | prompt 缓存部分（缓存内容）中的 token 数量。 |
| `interaction.usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `interaction.usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `interaction.usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `interaction.usage.total_output_tokens` | `integer` | 否 | 所有生成响应合计的 token 总数。 |
| `interaction.usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `interaction.usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `interaction.usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `interaction.usage.total_tool_use_tokens` | `integer` | 否 | 工具使用（tool-use）prompt 中出现的 token 数量。 |
| `interaction.usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `interaction.usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `interaction.usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `interaction.usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考内容 token 数量。 |
| `interaction.usage.total_tokens` | `integer` | 否 | 该交互请求的 token 总数（prompt + 响应 + 其他内部 token）。 |
| `interaction.usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding 工具计数。 |
| `interaction.usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的 grounding 工具类型。可选值： `google_search`：使用 Google 网页搜索与图片搜索的 grounding，以及 Web Grounding for Enterprise。 `google_maps`：使用 Google 地图的 grounding。 |
| `interaction.usage.grounding_tool_count.count` | `integer` | 否 | grounding 工具的计数数量。 |
| `interaction.service_tier` | `ServiceTier` | 否 | 交互的服务层级。 可选值： `flex`：Flex 服务层级。 `standard`：标准服务层级。 `priority`：优先服务层级。 |
| `interaction.steps` | [`Step`](/api-reference/interactions-api/create-interaction#Resource:Step) `array` | 否 | 仅用于输出。构成该交互的各个步骤（如果包含在此事件中）。 |
| `interaction.continuation_token` | `string` | 否 | 用于恢复长时解码的不透明 token。输出：当状态为 INCOMPLETE 且可以恢复解码时设置。输入：在创建下一个交互时原样传回最新的 token 以继续解码。 |
| `interaction.agent` | `string` | 否 | 要与之交互的智能体。 |
| `interaction.object` | `string` | 否 | 仅用于输出。资源类型。 |
| `event_type` | `object` | 是 | 值：`interaction.completed` |
| `event_id` | `string` | 否 | 用于从此事件恢复交互流的 event_id token。 |


**示例**

**交互已完成**

```json
{
  "event_id": "evt_123",
  "event_type": "interaction.completed",
  "interaction": {
    "created": "2025-12-04T15:01:45Z",
    "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
    "model": "gemini-3.8-flash",
    "status": "completed",
    "updated": "2025-12-04T15:01:45Z"
  }
}
```


****InteractionCreatedEvent****

确认已创建新交互的服务器响应。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `interaction` | `InteractionSseEventInteraction` | 是 | 在创建流时发出的部分交互资源。 |
| `interaction.id` | `string` | 是 | 仅输出。交互完成结果的唯一标识符。 |
| `interaction.status` | `string enum` | 是 | 仅用于输出。该交互的状态。可选值： `in_progress`：交互正在进行中。 `requires_action`：该交互需要用户执行操作或提供输入。 `completed`：该交互已完成。 `failed`：该交互失败。 `cancelled`：该交互已被取消。 `incomplete`：该交互已完成，但结果不完整（例如触及 max_tokens）。 |
| `interaction.model` | `string` | 否 | 将补全你的 prompt 的模型。 |
| `interaction.created` | `string` | 否 | 仅用于输出。响应的创建时间，采用 ISO 8601 格式。 |
| `interaction.updated` | `string` | 否 | 仅用于输出。响应的最后更新时间，采用 ISO 8601 格式。 |
| `interaction.usage` | `Usage` | 否 | 仅输出。交互请求的 token 使用统计。 |
| `interaction.usage.total_input_tokens` | `integer` | 否 | prompt（上下文）中的 token 数量。 |
| `interaction.usage.initial_input_tokens` | `integer` | 否 | 该交互第一轮中使用的输入 token 数量。 |
| `interaction.usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `interaction.usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `interaction.usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `interaction.usage.total_cached_tokens` | `integer` | 否 | prompt 缓存部分（缓存内容）中的 token 数量。 |
| `interaction.usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `interaction.usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `interaction.usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `interaction.usage.total_output_tokens` | `integer` | 否 | 所有生成响应合计的 token 总数。 |
| `interaction.usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `interaction.usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `interaction.usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `interaction.usage.total_tool_use_tokens` | `integer` | 否 | 工具使用（tool-use）prompt 中出现的 token 数量。 |
| `interaction.usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `interaction.usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `interaction.usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `interaction.usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考内容 token 数量。 |
| `interaction.usage.total_tokens` | `integer` | 否 | 该交互请求的 token 总数（prompt + 响应 + 其他内部 token）。 |
| `interaction.usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding 工具计数。 |
| `interaction.usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的 grounding 工具类型。可选值： `google_search`：使用 Google 网页搜索与图片搜索的 grounding，以及 Web Grounding for Enterprise。 `google_maps`：使用 Google 地图的 grounding。 |
| `interaction.usage.grounding_tool_count.count` | `integer` | 否 | grounding 工具的计数数量。 |
| `interaction.service_tier` | `ServiceTier` | 否 | 交互的服务层级。 可选值： `flex`：Flex 服务层级。 `standard`：标准服务层级。 `priority`：优先服务层级。 |
| `interaction.steps` | [`Step`](/api-reference/interactions-api/create-interaction#Resource:Step) `array` | 否 | 仅用于输出。构成该交互的各个步骤（如果包含在此事件中）。 |
| `interaction.continuation_token` | `string` | 否 | 用于恢复长时解码的不透明 token。输出：当状态为 INCOMPLETE 且可以恢复解码时设置。输入：在创建下一个交互时原样传回最新的 token 以继续解码。 |
| `interaction.agent` | `string` | 否 | 要与之交互的智能体。 |
| `interaction.object` | `string` | 否 | 仅用于输出。资源类型。 |
| `event_type` | `object` | 是 | 值：`interaction.created` |
| `event_id` | `string` | 否 | 用于从此事件恢复交互流的 event_id token。 |


**示例**

**交互已创建**

```json
{
  "event_id": "evt_123",
  "event_type": "interaction.created",
  "interaction": {
    "created": "2025-12-04T15:01:45Z",
    "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
    "model": "gemini-3.8-flash",
    "status": "in_progress",
    "updated": "2025-12-04T15:01:45Z"
  }
}
```


****InteractionStatusUpdate****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `interaction_id` | `string` | 是 | — |
| `status` | `string enum` | 是 | 可选值： `in_progress`：交互正在进行中。 `requires_action`：该交互需要用户执行操作或提供输入。 `completed`：该交互已完成。 `failed`：该交互失败。 `cancelled`：该交互已被取消。 `incomplete`：该交互已完成，但结果不完整（例如触及 max_tokens）。 `requires_continuation`：该交互至少还需要一次请求才能完成。下一次请求应把 continuation_token 设置为本次请求返回的值。 |
| `event_type` | `object` | 是 | 值：`interaction.status_update` |
| `continuation_token` | `string` | 否 | 可选的不透明 continuation token，用于在流断开后从最新检查点恢复解码。 |
| `usage` | `Usage` | 否 | 截至此检查点的模型用量统计。 |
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
| `event_id` | `string` | 否 | 用于从此事件恢复交互流的 event_id token。 |


**示例**

**交互状态更新**

```json
{
  "event_type": "interaction.status_update",
  "interaction_id": "v1_ChdTMjQ0YWJ5TUF1TzcxZThQdjRpcnFRcxIXUzI0NGFieU1BdU83MWU4UHY0aXJxUXM",
  "status": "in_progress"
}
```


****StepDelta****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 是 | 此增量所适用步骤的从 0 开始的索引。 |
| `delta` | `StepDeltaData` | 是 | **可能的类型：** |
| `delta.type` | `object` | 是 | 值：`arguments_delta`；值：`audio`；值：`code_execution_call`；值：`code_execution_result`；值：`document`；值：`file_search_call`；值：`file_search_result`；值：`function_result`；值：`google_maps_call`；值：`google_maps_result`；值：`google_search_call`；值：`google_search_result`；值：`image_annotation_delta`；值：`image`；值：`mcp_server_tool_call`；值：`mcp_server_tool_result`；值：`processing_call`；值：`processing_result`；值：`text_annotation_delta`；值：`text`；值：`thought_signature`；值：`thought_summary`；值：`tool_search_call`；值：`tool_search_result`；值：`url_context_call`；值：`url_context_result`；值：`video` |
| `delta.arguments` | `string` | 是 | 传递给 Google 地图工具的参数。 |
| `delta.mime_type` | `string enum` | 否 | 可选值： `audio/wav`：WAV 音频格式 `audio/mp3`：MP3 音频格式 `audio/aiff`：AIFF 音频格式 `audio/aac`：AAC 音频格式 `audio/ogg`：OGG 音频格式 `audio/flac`：FLAC 音频格式 `audio/mpeg`：MPEG 音频格式 `audio/m4a`：M4A 音频格式 `audio/l16`：L16 音频格式 `audio/opus`：OPUS 音频格式 `audio/alaw`：ALAW 音频格式 `audio/mulaw`：MULAW 音频格式 `audio/webm`：WEBM 音频格式；可选值： `application/pdf`：PDF 文档格式 `text/csv`：CSV 文档格式 `application/vnd.openxmlformats-officedocument.presentationml.presentation`：PPTX 演示文稿格式 `application/vnd.ms-powerpoint`：PPT 演示文稿格式 `application/vnd.oasis.opendocument.presentation`：ODP 演示文稿格式 `application/vnd.openxmlformats-officedocument.wordprocessingml.document`：DOCX 文档格式 `application/msword`：DOC 文档格式 `application/vnd.openxmlformats-officedocument.wordprocessingml.template`：DOTX 文档模板格式 `application/vnd.oasis.opendocument.text`：ODT 文档格式 `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`：XLSX 电子表格格式 `application/vnd.ms-excel`：XLS 电子表格格式 `application/vnd.oasis.opendocument.spreadsheet`：ODS 电子表格格式；可选值： `image/png`：PNG 图像格式 `image/jpeg`：JPEG 图像格式 `image/webp`：WebP 图像格式 `image/heic`：HEIC 图像格式 `image/heif`：HEIF 图像格式 `image/gif`：GIF 图像格式 `image/bmp`：BMP 图像格式 `image/tiff`：TIFF 图像格式；可选值： `video/mp4`：MP4 视频格式 `video/mpeg`：MPEG 视频格式 `video/mpg`：MPG 视频格式 `video/mov`：MOV 视频格式 `video/avi`：AVI 视频格式 `video/x-flv`：FLV 视频格式 `video/webm`：WebM 视频格式 `video/wmv`：WMV 视频格式 `video/3gpp`：3GPP 视频格式 `video/jpeg2000`：JPEG 2000 视频格式 |
| `delta.data` | `string` | 否 | — |
| `delta.uri` | `string` | 否 | — |
| `delta.sample_rate` | `integer` | 否 | 音频的采样率。 |
| `delta.channels` | `integer` | 否 | 音频的声道数。 |
| `delta.arguments.language` | `string enum` | 否 | `code` 的编程语言。可选值： `python`：Python >= 3.10，提供 numpy 和 simpy。 `bash`：Bash。仅适用于 Gemini 3.0 及更高版本的模型。 |
| `delta.arguments.code` | `string` | 否 | 要执行的代码。 |
| `delta.signature` | `string` | 否 | 用于后端验证的签名哈希。；用于与后端来源匹配、以确定其属于本次生成内容的签名。 |
| `delta.result` | `string` | 是 | **可能的类型：**；Google 地图的结果。 |
| `delta.is_error` | `boolean` | 否 | — |
| `delta.name` | `string` | 是 | — |
| `delta.arguments.queries` | `string array` | 否 | 要执行的查询。；用于后续网页搜索的搜索查询。 |
| `delta.result.places` | `Places array` | 否 | 找到的地点。 |
| `delta.result.places.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `delta.result.places.name` | `string` | 否 | 地点的标题。 |
| `delta.result.places.url` | `string` | 否 | 地点的 URI 引用。 |
| `delta.result.places.review_snippets` | `ReviewSnippet array` | 否 | 用于生成有关 Google 地图中特定地点功能回答的评论摘录。 |
| `delta.result.places.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `delta.result.places.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `delta.result.places.review_snippets.review_id` | `string` | 否 | 评论摘录的 ID。 |
| `delta.result.widget_context_token` | `string` | 否 | Google 地图 widget 上下文 token 的资源名称。 |
| `delta.result.search_suggestions` | `string` | 否 | 可嵌入网页或应用 WebView 的网页内容片段。 |
| `delta.annotations` | `ImageAnnotation array` | 否 | 模型生成的图像内容的引用信息。**可能的类型：**；模型生成内容的引用信息。**可能的类型：** |
| `delta.annotations.type` | `object` | 是 | 值：`image_metadata`；值：`url_citation`；值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`word_info` |
| `delta.annotations.reference_type` | `string enum` | 否 | 模型如何使用此图像。可选值： `base_image`：要编辑的图像；掩码将应用于此图像。每轮最多一个。如果没有标记任何图像，模型会选择要编辑的图像。 `mask`：基础图像上的掩码。白色像素标记要编辑的区域。每次掩码编辑恰好一个；必须与基础图像的尺寸一致。 |
| `delta.annotations.url` | `string` | 否 | URL。；地点的 URI 引用。 |
| `delta.annotations.title` | `string` | 否 | URL 的标题。 |
| `delta.annotations.image_url` | `string` | 否 | 用于 grounding 的来源中图像的 URL。 |
| `delta.resolution` | `MediaResolution` | 否 | 媒体的分辨率。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `delta.server_name` | `string` | 是 | — |
| `delta.annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `delta.annotations.file_name` | `string` | 否 | 文件的名称。 |
| `delta.annotations.source` | `string` | 否 | 文本某一部分的来源归属。 |
| `delta.annotations.custom_metadata` | `object` | 否 | 用户提供的关于检索上下文的元数据。 |
| `delta.annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `delta.annotations.media_id` | `string` | 否 | 图像引用情况下的媒体 ID（如适用）。 |
| `delta.annotations.start_index` | `integer` | 否 | 归属于此来源的响应片段的起点。索引表示片段起点，以字节为单位。 |
| `delta.annotations.end_index` | `integer` | 否 | 归属片段的终点（不含）。 |
| `delta.annotations.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `delta.annotations.name` | `string` | 否 | 地点的标题。 |
| `delta.annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成有关 Google 地图中特定地点功能回答的评论摘录。 |
| `delta.annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `delta.annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `delta.annotations.review_snippets.review_id` | `string` | 否 | 评论摘录的 ID。 |
| `delta.annotations.speaker` | `string` | 否 | 与此轮次关联的说话人。；可选。此单词的说话人标签（例如 "spk_1"、"spk_2"）。在 TranscriptionConfig 中设置 diarization_mode 时提供。 |
| `delta.annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `delta.annotations.text` | `string` | 否 | 转写的单词。 |
| `delta.annotations.start_offset` | `string` | 否 | 单词相对于音频起点的时间开始偏移。当 timestamp_granularities 包含 "word" 时提供。 |
| `delta.annotations.end_offset` | `string` | 否 | 单词相对于音频起点的时间结束偏移。当 timestamp_granularities 包含 "word" 时提供。 |
| `delta.annotations.language_code` | `string` | 否 | 可选。表示此单词或片段所检测语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `verbatim` 转写模式下自动填充。 |
| `delta.text` | `string` | 是 | — |
| `delta.content` | [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) | 否 | 要添加到思考中的新摘要项。 |
| `delta.arguments.function_names` | `string array` | 否 | 要显式加载的函数名称列表。 |
| `delta.arguments.urls` | `string array` | 否 | 要获取的 URL。 |
| `delta.result.url` | `string` | 否 | 已获取的 URL。 |
| `delta.result.status` | `string enum` | 否 | URL 检索的状态。可选值： `success`：URL 检索成功。 `error`：URL 检索因错误而失败。 `paywall`：URL 检索因内容位于付费墙后而失败。 `unsafe`：URL 检索因内容不安全而失败。 |
| `event_type` | `object` | 是 | 值：`step.delta` |
| `event_id` | `string` | 否 | 用于从此事件恢复交互流的 event_id token。 |
| `metadata` | `StepDeltaMetadata` | 否 | — |
| `metadata.total_usage` | `Usage` | 否 | 该交互请求的 token 用量统计。 |
| `metadata.total_usage.total_input_tokens` | `integer` | 否 | prompt（上下文）中的 token 数量。 |
| `metadata.total_usage.initial_input_tokens` | `integer` | 否 | 该交互第一轮中使用的输入 token 数量。 |
| `metadata.total_usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `metadata.total_usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `metadata.total_usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `metadata.total_usage.total_cached_tokens` | `integer` | 否 | prompt 缓存部分（缓存内容）中的 token 数量。 |
| `metadata.total_usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `metadata.total_usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `metadata.total_usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `metadata.total_usage.total_output_tokens` | `integer` | 否 | 所有生成响应合计的 token 总数。 |
| `metadata.total_usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `metadata.total_usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `metadata.total_usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `metadata.total_usage.total_tool_use_tokens` | `integer` | 否 | 工具使用（tool-use）prompt 中出现的 token 数量。 |
| `metadata.total_usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `metadata.total_usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `metadata.total_usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `metadata.total_usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考内容 token 数量。 |
| `metadata.total_usage.total_tokens` | `integer` | 否 | 该交互请求的 token 总数（prompt + 响应 + 其他内部 token）。 |
| `metadata.total_usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding 工具计数。 |
| `metadata.total_usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的 grounding 工具类型。可选值： `google_search`：使用 Google 网页搜索与图片搜索的 grounding，以及 Web Grounding for Enterprise。 `google_maps`：使用 Google 地图的 grounding。 |
| `metadata.total_usage.grounding_tool_count.count` | `integer` | 否 | grounding 工具的计数数量。 |


**示例**

**步骤增量**

```json
{
  "delta": {
    "type": "text",
    "text": "Hello"
  },
  "event_type": "step.delta",
  "index": 0
}
```


****StepStart****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 是 | 从 0 开始的步骤索引。 |
| `step` | [`Step`](/api-reference/interactions-api/create-interaction#Resource:Step) | 是 | — |
| `event_type` | `object` | 是 | 值：`step.start` |
| `event_id` | `string` | 否 | 用于从此事件恢复交互流的 event_id token。 |


**示例**

**步骤开始**

```json
{
  "event_type": "step.start",
  "index": 0,
  "step": {
    "type": "model_output"
  }
}
```


****StepStop****

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 是 | 已停止步骤的从 0 开始的索引。 |
| `event_type` | `object` | 是 | 值：`step.stop` |
| `usage` | `Usage` | 否 | 自会话开始以来的累计模型用量统计。 |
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
| `step_usage` | `Usage` | 否 | 此特定步骤的模型用量统计。 |
| `step_usage.total_input_tokens` | `integer` | 否 | prompt（上下文）中的 token 数量。 |
| `step_usage.initial_input_tokens` | `integer` | 否 | 该交互第一轮中使用的输入 token 数量。 |
| `step_usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `step_usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `step_usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `step_usage.total_cached_tokens` | `integer` | 否 | prompt 缓存部分（缓存内容）中的 token 数量。 |
| `step_usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `step_usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `step_usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `step_usage.total_output_tokens` | `integer` | 否 | 所有生成响应合计的 token 总数。 |
| `step_usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `step_usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `step_usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `step_usage.total_tool_use_tokens` | `integer` | 否 | 工具使用（tool-use）prompt 中出现的 token 数量。 |
| `step_usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `step_usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与该 token 数量关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图像。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。 |
| `step_usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数量。 |
| `step_usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考内容 token 数量。 |
| `step_usage.total_tokens` | `integer` | 否 | 该交互请求的 token 总数（prompt + 响应 + 其他内部 token）。 |
| `step_usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding 工具计数。 |
| `step_usage.grounding_tool_count.type` | `string enum` | 否 | 与该计数关联的 grounding 工具类型。可选值： `google_search`：使用 Google 网页搜索与图片搜索的 grounding，以及 Web Grounding for Enterprise。 `google_maps`：使用 Google 地图的 grounding。 |
| `step_usage.grounding_tool_count.count` | `integer` | 否 | grounding 工具的计数数量。 |
| `event_id` | `string` | 否 | 用于从此事件恢复交互流的 event_id token。 |


**示例**

**步骤停止**

```json
{
  "event_type": "step.stop",
  "index": 0
}
```


### ResponseFormat

**多态类型：**


****AudioResponseFormat****

音频输出格式的配置。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`audio` |
| `mime_type` | `string enum` | 否 | 音频输出的 MIME 类型。可选值： `audio/mp3`：MP3 音频格式。 `audio/ogg_opus`：OGG Opus 音频格式。 `audio/l16`：原始 PCM（L16）音频格式。 `audio/wav`：WAV 音频格式。 `audio/alaw`：A-law 音频格式。 `audio/mulaw`：Mu-law 音频格式。 |
| `delivery` | `string enum` | 否 | 音频输出的交付模式。可选值： `inline`：音频数据在响应中内联返回。 `uri`：音频数据以 URI 形式返回。 |
| `sample_rate` | `integer` | 否 | 采样率（Hz）。 |
| `bit_rate` | `integer` | 否 | 比特率（比特/秒，bps）。仅适用于压缩格式（MP3、Opus）。 |


**示例**

**音频输出**

```json
{
  "type": "audio",
  "sample_rate": 24000
}
```


****ImageResponseFormat****

图像输出格式的配置。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`image` |
| `mime_type` | `string enum` | 否 | 图像输出的 MIME 类型。可选值： `image/jpeg`：JPEG 图像格式。 `image/png`：PNG 图像格式。 |
| `delivery` | `string enum` | 否 | 图像输出的交付模式。可选值： `inline`：图像数据在响应中内联返回。 `uri`：图像数据以 URI 形式返回。 |
| `aspect_ratio` | `string enum` | 否 | 图像输出的宽高比。可选值： `1:1`：1:1 宽高比。 `2:3`：2:3 宽高比。 `3:2`：3:2 宽高比。 `3:4`：3:4 宽高比。 `4:3`：4:3 宽高比。 `4:5`：4:5 宽高比。 `5:4`：5:4 宽高比。 `9:16`：9:16 宽高比。 `16:9`：16:9 宽高比。 `21:9`：21:9 宽高比。 `1:8`：1:8 宽高比。 `8:1`：8:1 宽高比。 `1:4`：1:4 宽高比。 `4:1`：4:1 宽高比。 |
| `image_size` | `string enum` | 否 | 图像输出的尺寸。 可选值： `512`：512px 图像尺寸。 `1K`：1K 图像尺寸。 `2K`：2K 图像尺寸。 `4K`：4K 图像尺寸。 `8K`：8K 图像尺寸。 |
| `background` | `string enum` | 否 | 图像输出的背景透明度模式。 可选值： `auto`：模型根据提示自动决定背景是透明还是不透明。当输出 MIME 类型为 `image/png`、`image/jpeg` 或未设置时受支持（未设置时，透明图像以 `image/png` 返回，不透明图像以 `image/jpeg` 返回）。 `transparent`：生成背景透明的图像。当输出 MIME 类型为 `image/png` 或未设置时受支持（未设置时返回 `image/png`）；当输出 MIME 类型为 `image/jpeg` 时会失败并返回 `INVALID_ARGUMENT`。 `opaque`：生成背景不透明的图像。 |


**示例**

**图像输出**

```json
{
  "type": "image",
  "aspect_ratio": "16:9",
  "image_size": "1K",
  "mime_type": "image/jpeg"
}
```


****TextResponseFormat****

文本输出格式的配置。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`text` |
| `mime_type` | `string enum` | 否 | 文本输出的 MIME 类型。可选值： `application/json`：JSON 输出格式。 `text/plain`：纯文本输出格式。 |
| `schema` | `object` | 否 | 输出应遵循的 JSON schema。仅当 mime_type 为 application/json 时适用。支持 JSON Schema 的一个子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 会被忽略且不强制执行；请在您的应用中校验这些约束。`minItems` 和 `maxItems` 会强制执行。过于复杂而无法强制执行的 schema（例如嵌套数组上较大的 `maxItems`）会返回 400 INVALID_ARGUMENT 错误。 |


**示例**

**文本输出（JSON Schema）**

```json
{
  "type": "text",
  "mime_type": "application/json",
  "schema": {
    "type": "object",
    "properties": {
      "ingredients": {
        "type": "array",
        "items": {
          "type": "string"
        }
      },
      "recipe_name": {
        "type": "string"
      }
    },
    "required": [
      "ingredients",
      "recipe_name"
    ]
  }
}
```


****VideoResponseFormat****

视频输出格式的配置。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`video` |
| `delivery` | `string enum` | 否 | 视频输出的交付模式。可选值： `inline`：视频数据在响应中内联返回。 `uri`：视频数据以 URI 形式返回。 |
| `aspect_ratio` | `string enum` | 否 | 视频输出的宽高比。可选值： `16:9`：16:9 宽高比。 `9:16`：9:16 宽高比。 |
| `duration` | `string` | 否 | 视频输出的时长。 |
| `resolution` | `string enum` | 否 | 视频输出分辨率。默认为 720p。 可选值： `360p`：360p 分辨率。 `720p`：720p 分辨率。 `1080p`：1080p 分辨率。 `4k`：4K 分辨率。 |


**示例**

**视频输出**

```json
{
  "type": "video",
  "aspect_ratio": "16:9",
  "delivery": "inline"
}
```


### Step

交互中的一个步骤。

**多态类型：**


****CodeExecutionCallStep****

代码执行调用步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `arguments` | `CodeExecutionCallStepArguments` | 是 | 传递给代码执行的参数。 |
| `arguments.language` | `string enum` | 否 | `code` 的编程语言。可选值： `python`：Python >= 3.10，提供 numpy 和 simpy。 `bash`：Bash。仅适用于 Gemini 3.0 及更高版本的模型。 |
| `arguments.code` | `string` | 否 | 要执行的代码。 |
| `id` | `string` | 是 | 此特定工具调用的唯一 ID。 |
| `type` | `object` | 是 | 值：`code_execution_call` |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**CodeExecutionCallStep**

```json
{
  "type": "code_execution_call",
  "arguments": {
    "code": "print(sum(range(1, 11)))"
  },
  "id": "code_call_71021"
}
```


****CodeExecutionResultStep****

代码执行结果步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) `array` or `string` | 是 | 代码执行的输出。**可能的类型：** |
| `call_id` | `string` | 是 | 用于匹配函数调用块中 ID 的 ID。 |
| `type` | `object` | 是 | 值：`code_execution_result` |
| `is_error` | `boolean` | 否 | 代码执行是否导致错误。 |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**CodeExecutionResultStep**

```json
{
  "type": "code_execution_result",
  "call_id": "code_call_71021",
  "result": "55\n"
}
```


****FileSearchCallStep****

文件搜索调用步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 此特定工具调用的唯一 ID。 |
| `type` | `object` | 是 | 值：`file_search_call` |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**FileSearchCallStep**

```json
{
  "type": "file_search_call",
  "id": "file_call_88192"
}
```


****FileSearchResultStep****

文件搜索结果步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `call_id` | `string` | 是 | 用于匹配函数调用块中 ID 的 ID。 |
| `type` | `object` | 是 | 值：`file_search_result` |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**FileSearchResultStep**

```json
{
  "type": "file_search_result",
  "call_id": "file_call_88192"
}
```


****FunctionCallStep****

函数工具调用步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 是 | 要调用的工具的名称。 |
| `arguments` | `object` | 是 | 传递给函数的参数。 |
| `id` | `string` | 是 | 此特定工具调用的唯一 ID。 |
| `type` | `object` | 是 | 值：`function_call` |


**示例**

**FunctionCallStep**

```json
{
  "name": "get_weather",
  "type": "function_call",
  "arguments": {
    "location": "Boston, MA"
  },
  "id": "call_98231"
}
```


****FunctionResultStep****

函数工具调用的结果。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | ([`AudioContent`](/api-reference/interactions-api/create-interaction#Resource:AudioContent) or [`DocumentContent`](/api-reference/interactions-api/create-interaction#Resource:DocumentContent) or [`Function`](/api-reference/interactions-api/create-interaction#Resource:Function) or [`ImageContent`](/api-reference/interactions-api/create-interaction#Resource:ImageContent) or [`TextContent`](/api-reference/interactions-api/create-interaction#Resource:TextContent) or [`VideoContent`](/api-reference/interactions-api/create-interaction#Resource:VideoContent)) `array` or `object` or `string` | 是 | 工具调用的结果。**可能的类型：** |
| `call_id` | `string` | 是 | 用于匹配函数调用块中 ID 的 ID。 |
| `type` | `object` | 是 | 值：`function_result` |
| `name` | `string` | 否 | 被调用工具的名称。 |
| `is_error` | `boolean` | 否 | 工具调用是否导致错误。 |


**示例**

**FunctionResultStep**

```json
{
  "name": "get_weather",
  "type": "function_result",
  "call_id": "call_98231",
  "result": [
    {
      "type": "text",
      "text": "{\"weather\":\"sunny\"}"
    }
  ]
}
```


****GoogleMapsCallStep****

Google 地图调用步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 此特定工具调用的唯一 ID。 |
| `type` | `object` | 是 | 值：`google_maps_call` |
| `arguments` | `GoogleMapsCallStepArguments` | 否 | 传递给 Google 地图工具的参数。 |
| `arguments.queries` | `string array` | 否 | 要执行的查询。 |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**GoogleMapsCallStep**

```json
{
  "type": "google_maps_call",
  "arguments": {
    "latitude": 37.7749,
    "longitude": -122.4194
  },
  "id": "maps_call_39201"
}
```


****GoogleMapsResultStep****

Google 地图结果步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | `GoogleMapsResultItem array` | 是 | — |
| `result.places` | `GoogleMapsResultPlaces array` | 否 | — |
| `result.places.place_id` | `string` | 否 | — |
| `result.places.name` | `string` | 否 | — |
| `result.places.url` | `string` | 否 | — |
| `result.places.review_snippets` | `ReviewSnippet array` | 否 | — |
| `result.places.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `result.places.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `result.places.review_snippets.review_id` | `string` | 否 | 评论摘录的 ID。 |
| `result.widget_context_token` | `string` | 否 | — |
| `call_id` | `string` | 是 | 用于匹配函数调用块中 ID 的 ID。 |
| `type` | `object` | 是 | 值：`google_maps_result` |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**GoogleMapsResultStep**

```json
{
  "type": "google_maps_result",
  "call_id": "maps_call_39201",
  "result": [
    {
      "name": "Golden Gate Park",
      "place_id": "ChIJIQBpAG2ahYAR9R7bNdTLg8M",
      "rating": 4.8
    }
  ]
}
```


****GoogleSearchCallStep****

Google 搜索调用步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `arguments` | `GoogleSearchCallStepArguments` | 是 | 传递给 Google 搜索的参数。 |
| `arguments.queries` | `string array` | 否 | 后续网络搜索的网络搜索查询。 |
| `id` | `string` | 是 | 此特定工具调用的唯一 ID。 |
| `type` | `object` | 是 | 值：`google_search_call` |
| `search_type` | `string enum` | 否 | 已启用的搜索 grounding 类型。可选值： `web_search`：设置此字段可启用网页搜索。仅返回文本结果。 `image_search`：设置此字段可启用图像搜索。返回图像字节。 |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**GoogleSearchCallStep**

```json
{
  "type": "google_search_call",
  "arguments": {
    "query": "Who won the men's 100m in Paris 2024?"
  },
  "id": "search_call_19201"
}
```


****GoogleSearchResultStep****

Google 搜索结果步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | `GoogleSearchResultItem array` | 是 | Google 搜索的结果。 |
| `result.search_suggestions` | `string` | 否 | 可嵌入网页或应用 WebView 的网页内容片段。 |
| `call_id` | `string` | 是 | 用于匹配函数调用块中 ID 的 ID。 |
| `type` | `object` | 是 | 值：`google_search_result` |
| `is_error` | `boolean` | 否 | Google 搜索是否导致错误。 |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**GoogleSearchResultStep**

```json
{
  "type": "google_search_result",
  "call_id": "search_call_19201",
  "result": [
    {
      "title": "Paris 2024 Olympics: Noah Lyles wins men's 100m gold",
      "url": "https://olympics.com/en/news/paris-2024-noah-lyles-wins-mens-100m-gold",
      "snippet": "American Noah Lyles won the Olympic men's 100m gold medal in a photo finish."
    }
  ]
}
```


****McpServerToolCallStep****

MCPServer 工具调用步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 是 | 被调用的工具的名称。 |
| `server_name` | `string` | 是 | 使用的 MCP 服务器的名称。 |
| `arguments` | `object` | 是 | 函数参数的 JSON 对象。 |
| `id` | `string` | 是 | 此特定工具调用的唯一 ID。 |
| `type` | `object` | 是 | 值：`mcp_server_tool_call` |


**示例**

**McpServerToolCallStep**

```json
{
  "name": "calculate_tax",
  "type": "mcp_server_tool_call",
  "arguments": {
    "income": 120000,
    "state": "CA"
  },
  "id": "mcp_call_29012",
  "server_name": "financial_mcp_server"
}
```


****McpServerToolResultStep****

MCPServer 工具结果步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | ([`AudioContent`](/api-reference/interactions-api/create-interaction#Resource:AudioContent) or [`DocumentContent`](/api-reference/interactions-api/create-interaction#Resource:DocumentContent) or [`Function`](/api-reference/interactions-api/create-interaction#Resource:Function) or [`ImageContent`](/api-reference/interactions-api/create-interaction#Resource:ImageContent) or [`TextContent`](/api-reference/interactions-api/create-interaction#Resource:TextContent) or [`VideoContent`](/api-reference/interactions-api/create-interaction#Resource:VideoContent)) `array` or `object` or `string` | 是 | MCP 服务器调用的输出。可以是简单文本或富内容。**可能的类型：** |
| `call_id` | `string` | 是 | 用于匹配函数调用块中 ID 的 ID。 |
| `type` | `object` | 是 | 值：`mcp_server_tool_result` |
| `name` | `string` | 否 | 为此特定工具调用所调用的工具名称。 |
| `server_name` | `string` | 否 | 使用的 MCP 服务器的名称。 |


**示例**

**McpServerToolResultStep**

```json
{
  "name": "calculate_tax",
  "type": "mcp_server_tool_result",
  "call_id": "mcp_call_29012",
  "result": {
    "tax_due": 32400
  },
  "server_name": "financial_mcp_server"
}
```


****ModelOutputStep****

模型生成的输出。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`model_output` |
| `content` | [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) `array` | 否 | — |


**示例**

**ModelOutputStep**

```json
{
  "type": "model_output",
  "content": [
    {
      "type": "text",
      "text": "The capital of France is Paris."
    }
  ]
}
```


****ProcessingCallStep****

由服务端发起的、用于媒体分析（例如视频理解）的处理步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 此特定工具调用的唯一 ID。 |
| `type` | `object` | 是 | 值：`processing_call` |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


****ProcessingResultStep****

服务端发起的媒体处理步骤的结果。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `call_id` | `string` | 是 | 用于匹配函数调用块中 ID 的 ID。 |
| `type` | `object` | 是 | 值：`processing_result` |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


****SystemInputStep****

表示对话中途开发者指令的步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`system_input` |
| `content` | [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) `array` | 否 | 系统输入步骤的内容。 |
| `added_tools` | [`Tool`](/api-reference/interactions-api/create-interaction#Resource:Tool) `array` | 否 | 可选。在对话中的此位置动态添加的工具。 |
| `removed_tools` | [`Tool`](/api-reference/interactions-api/create-interaction#Resource:Tool) `array` | 否 | 可选。在对话中的此位置动态移除的工具。 |


**示例**

**SystemInputStep**

```json
{
  "type": "system_input",
  "content": [
    {
      "type": "text",
      "text": "Respond in French."
    }
  ]
}
```


****ThoughtStep****

思考步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`thought` |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |
| `summary` | [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) `array` | 否 | 思考的摘要。 |


**示例**

**ThoughtStep**

```json
{
  "type": "thought",
  "signature": "thought_sig_abcd1234",
  "summary": [
    {
      "type": "text",
      "text": "The model is searching Google for the capital of France."
    }
  ]
}
```


****ToolSearchCallStep****

工具搜索调用步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `arguments` | `ToolSearchCallStepArguments` | 是 | 工具搜索的参数。 |
| `arguments.function_names` | `string array` | 否 | 要显式加载的函数名称列表。 |
| `id` | `string` | 是 | 此特定工具调用的唯一 ID。 |
| `type` | `object` | 是 | 值：`tool_search_call` |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


****ToolSearchResultStep****

工具搜索结果步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `call_id` | `string` | 是 | 用于匹配函数调用块中 ID 的 ID。 |
| `type` | `object` | 是 | 值：`tool_search_result` |
| `result` | [`Function`](/api-reference/interactions-api/create-interaction#Resource:Function) `array` | 否 | 检索到的函数定义。 |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


****UrlContextCallStep****

URL 上下文调用步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `arguments` | `UrlContextCallArguments` | 是 | 传递给 URL 上下文的参数。 |
| `arguments.urls` | `string array` | 否 | 要获取的 URL。 |
| `id` | `string` | 是 | 此特定工具调用的唯一 ID。 |
| `type` | `object` | 是 | 值：`url_context_call` |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**UrlContextCallStep**

```json
{
  "type": "url_context_call",
  "arguments": {
    "urls": [
      "https://www.example.com"
    ]
  },
  "id": "url_call_10219"
}
```


****UrlContextResultStep****

URL 上下文结果步骤。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `result` | `UrlContextResult array` | 是 | URL 上下文的结果。 |
| `result.url` | `string` | 否 | 已获取的 URL。 |
| `result.status` | `string enum` | 否 | URL 检索的状态。可选值： `success`：URL 检索成功。 `error`：URL 检索因错误而失败。 `paywall`：URL 检索因内容位于付费墙后而失败。 `unsafe`：URL 检索因内容不安全而失败。 |
| `call_id` | `string` | 是 | 用于匹配函数调用块中 ID 的 ID。 |
| `type` | `object` | 是 | 值：`url_context_result` |
| `is_error` | `boolean` | 否 | URL 上下文是否导致错误。 |
| `signature` | `string` | 否 | 用于后端验证的签名哈希。 |


**示例**

**UrlContextResultStep**

```json
{
  "type": "url_context_result",
  "call_id": "url_call_10219",
  "result": [
    {
      "title": "Example Domain",
      "url": "https://www.example.com",
      "snippet": "This domain is for use in illustrative examples in documents."
    }
  ]
}
```


****UserInputStep****

用户提供的输入。


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`user_input` |
| `content` | [`Content`](/api-reference/interactions-api/create-interaction#Resource:Content) `array` | 否 | — |


**示例**

**UserInputStep**

```json
{
  "type": "user_input",
  "content": [
    {
      "type": "text",
      "text": "What is the capital of France?"
    }
  ]
}
```


### EnvironmentConfig

自定义环境的配置。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`remote` |
| `sources` | `Source array` | 否 | — |
| `sources.type` | `string enum` | 否 | 可选值： `gcs`：Cloud Storage 存储桶。 `inline`：内联内容。 `repository`：通用仓库。来源 URL 中的协议前缀用于标识提供方（例如 github://、gcs://）。 |
| `sources.source` | `string` | 否 | 环境的来源。对于 Cloud Storage，这里是 Cloud Storage 路径；对于 GitHub，这里是 GitHub 路径。 |
| `sources.target` | `string` | 否 | 该来源应出现在环境中的位置。 |
| `sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `sources.encoding` | `string` | 否 | 内联内容可选的编码方式（例如 `base64`）。 |
| `network` | [`EnvironmentNetworkEgressAllowlist`](/api-reference/interactions-api/create-interaction#Resource:EnvironmentNetworkEgressAllowlist) or `string enum` | 否 | 该环境的网络配置。**可能的类型：** |
| `network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设置为 `"disabled"` 可阻断所有网络出站流量。**可能的类型：** |
| `network.allowlist.domain` | `string` | 是 | 允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 可允许所有域名。 |
| `network.allowlist.transform` | `object` | 否 | 要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头的值（例如 "Bearer your-token"）。 |
| `network.allowlist.credential` | `string` | 否 | 可选。通过 ID 引用由服务端托管的 Credential 资源。 |
| `environment_id` | `string` | 否 | 可选。该交互的环境 ID。若指定，请求将更新已有环境而不是创建新环境；恢复已有环境时，仅用于创建的字段（`env` 与 `sources`）无法更新。 |
| `env` | `object` or `string` | 否 | 要在沙箱环境中设置的环境变量。**可能的类型：** |
| `mode` | `string enum` | 否 | 该环境的计算生命周期模式。可选值： `on_demand`：该环境的计算生命周期模式。 `self_hosted`：该环境的计算生命周期模式。 |
| `custom_config` | `object` | 否 | 可选。由客户自定义的任意 JSON 配置，会透传给自托管环境的轮询器。仅在 `mode` 为 `SELF_HOSTED` 时受支持。 |


**示例**


:::tabs

@tab 内联来源

```json
{
  "type": "remote",
  "sources": [
    {
      "type": "inline",
      "content": "You are a data analyst. Always include visualizations and export results as PDF.",
      "target": ".agents/AGENTS.md"
    },
    {
      "type": "inline",
      "content": "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html",
      "target": ".agents/skills/slide-maker/SKILL.md"
    }
  ]
}
```

@tab 外部来源

```json
{
  "type": "remote",
  "sources": [
    {
      "type": "repository",
      "source": "https://github.com/my-org/my-skills.git",
      "target": ".agents/skills"
    },
    {
      "type": "gcs",
      "source": "gs://my-bucket/my-folder",
      "target": "/workspace/data"
    }
  ]
}
```

@tab 网络允许列表

```json
{
  "type": "remote",
  "network": {
    "allowlist": [
      {
        "domain": "pypi.org"
      },
      {
        "domain": "*.github.com"
      }
    ]
  }
}
```

@tab 代理凭证

```json
{
  "type": "remote",
  "network": {
    "allowlist": [
      {
        "domain": "api.github.com",
        "transform": {
          "Authorization": "Bearer YOUR_GITHUB_TOKEN"
        }
      }
    ]
  }
}
```

:::


### EnvironmentNetworkEgressAllowlist

环境的网络出口配置。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设置为 `"disabled"` 可阻断所有网络出站流量。**可能的类型：** |
| `allowlist.domain` | `string` | 是 | 允许发起出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 可允许所有域名。 |
| `allowlist.transform` | `object` | 否 | 要注入到匹配该规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头的值（例如 "Bearer your-token"）。 |
| `allowlist.credential` | `string` | 否 | 可选。通过 ID 引用由服务端托管的 Credential 资源。 |


**示例**

**网络允许列表**

```json
{
  "allowlist": [
    {
      "domain": "github.com",
      "transform": [
        {
          "Authorization": "Bearer your-token"
        }
      ]
    },
    {
      "domain": "*.googleapis.com"
    }
  ]
}
```


### ToolChoiceConfig

包含允许工具的工具选择配置。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `allowed_tools` | `AllowedTools` | 否 | 允许使用的工具。 |
| `allowed_tools.mode` | `string enum` | 否 | 工具选择模式。可选值： `auto`：自动选择工具。 `any`：任选工具。 `none`：不选择工具。 `validated`：经验证的工具选择。 |
| `allowed_tools.tools` | `string array` | 否 | 允许使用的工具名称。 |


**示例**

```json
{
  "allowed_tools": {
    "mode": "any",
    "tools": [
      "my_tool"
    ]
  }
}
```


### AudioContent

音频内容块。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`audio` |
| `data` | `string` | 否 | 音频内容。 |
| `uri` | `string` | 否 | 音频的 URI。 |
| `channels` | `integer` | 否 | 音频的声道数。 |
| `sample_rate` | `integer` | 否 | 音频的采样率。 |
| `processing` | `AudioMediaProcessing` or `string enum` | 否 | 模型如何处理此音频以进行理解。**可能的类型：** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | 可选。片段开始时间，相对于音频流的起点。以十进制秒数加 's' 后缀表示，例如 "10.5s"。必须为非负数。 |
| `processing.end_offset` | `string` | 否 | 可选。片段结束时间，相对于音频流的起点。以十进制秒数加 's' 后缀表示，例如 "30s"。必须为正数，且在设置了 `start_offset` 时必须大于 `start_offset`。 |
| `mime_type` | `string enum` | 否 | 音频的 MIME 类型。可选值： `audio/wav`：WAV 音频格式。 `audio/mp3`：MP3 音频格式。 `audio/aiff`：AIFF 音频格式。 `audio/aac`：AAC 音频格式。 `audio/ogg`：OGG 音频格式。 `audio/flac`：FLAC 音频格式。 `audio/mpeg`：MPEG 音频格式。 `audio/m4a`：M4A 音频格式。 `audio/l16`：L16 音频格式。 `audio/opus`：OPUS 音频格式。 `audio/alaw`：ALAW 音频格式。 `audio/mulaw`：MULAW 音频格式。 `audio/webm`：WEBM 音频格式。 |


**示例**

**音频**

```json
{
  "type": "audio",
  "data": "BASE64_ENCODED_AUDIO",
  "mime_type": "audio/wav"
}
```


### DocumentContent

文档内容块。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`document` |
| `data` | `string` | 否 | 文档内容。 |
| `uri` | `string` | 否 | 文档的 URI。 |
| `resolution` | `MediaResolution` | 否 | 媒体的分辨率。当 content_layers 中选择 PAGE_IMAGE 时适用。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `processing` | `DocumentMediaProcessing` or `string enum` | 否 | 模型如何处理此文档以进行理解。**可能的类型：** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.page_options` | `PageProcessingOptions` | 否 | 分页文档的选项。仅对分页文档 MIME 类型（例如 PDF、Office 文档和演示文稿）有效。 |
| `processing.page_options.start_page` | `integer` | 否 | 可选。从 1 开始的起始页码（含）。 |
| `processing.page_options.end_page` | `integer` | 否 | 可选。从 1 开始的结束页码（含）。如果设置了 `start_page`，则必须 >= `start_page`。 |
| `processing.page_options.content_layers` | `string enum array` | 否 | 可选。要从分页文档中提取的内容层。可选值： `page_image`：页面的渲染图像。 `page_text`：页面的文本。 |
| `processing.spreadsheet_options` | `SpreadsheetProcessingOptions` | 否 | 电子表格的选项。仅对电子表格 MIME 类型（.xlsx、.xls、.ods）有效。 |
| `processing.spreadsheet_options.visible_cells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。如果未设置，则使用工作表的整个已占用区域。 |
| `processing.spreadsheet_options.sheet_index` | `integer` | 否 | 可选。要提取的工作表索引（从 1 开始计数），按工作簿顺序排列。如果未设置，则提取所有工作表。 |
| `processing.spreadsheet_options.content_layers` | `string enum array` | 否 | 可选。要从电子表格中提取的内容层。可选值： `visual`：工作表的渲染图像。 `data`：单元格值、合并和格式。 `formulas`：公式表达式及其计算结果。 |
| `mime_type` | `string enum` | 否 | 文档的 MIME 类型。可选值： `application/pdf`：PDF 文档格式。 `text/csv`：CSV 文档格式。 `application/vnd.openxmlformats-officedocument.presentationml.presentation`：PPTX 演示文稿格式。 `application/vnd.ms-powerpoint`：PPT 演示文稿格式。 `application/vnd.oasis.opendocument.presentation`：ODP 演示文稿格式。 `application/vnd.openxmlformats-officedocument.wordprocessingml.document`：DOCX 文档格式。 `application/msword`：DOC 文档格式。 `application/vnd.openxmlformats-officedocument.wordprocessingml.template`：DOTX 文档模板格式。 `application/vnd.oasis.opendocument.text`：ODT 文档格式。 `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`：XLSX 电子表格格式。 `application/vnd.ms-excel`：XLS 电子表格格式。 `application/vnd.oasis.opendocument.spreadsheet`：ODS 电子表格格式。 |


**示例**

**文档**

```json
{
  "type": "document",
  "data": "BASE64_ENCODED_DOCUMENT",
  "mime_type": "application/pdf"
}
```


### Function

模型可使用的工具。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`function` |
| `name` | `string` | 否 | 函数的名称。 |
| `description` | `string` | 否 | 对该函数的描述。 |
| `parameters` | `object` | 否 | 该函数参数的 JSON Schema。支持 JSON Schema 的一个子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 会被忽略且不强制执行。 |
| `defer_loading` | `boolean` | 否 | 如果为 true，则延迟加载该函数。 |
| `short_description` | `string` | 否 | 对该函数的简短描述，会作为 `defer_loading` 设为 true 的函数的摘要展示给模型。 |


**示例**


:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "tools": [{
      "type": "function",
      "name": "get_weather",
      "description": "Get the current weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. San Francisco, CA"
          }
        },
        "required": ["location"]
      }
    }],
    "input": "What is the weather like in Boston, MA?"
  }'
```

@tab Python

```python
from google import genai

client = genai.Client()
response = client.interactions.create(
    model="gemini-3.8-flash",
    tools=[{
        "type": "function",
        "name": "get_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": (
                        "The city and state, e.g. San Francisco, CA"
                    ),
                }
            },
            "required": ["location"],
        },
    }],
    input="What is the weather like in Boston?",
)
print(response.steps[-1])
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});
const interaction = await ai.interactions.create({
  model: 'gemini-3.8-flash',
  tools: [
    {
      type: 'function',
      name: 'get_weather',
      description: 'Get the current weather in a given location',
      parameters: {
        type: 'object',
        properties: {
          location: {
            type: 'string',
            description: 'The city and state, e.g. San Francisco, CA',
          },
        },
        required: ['location'],
      },
    },
  ],
  input: 'What is the weather like in Boston?',
});
console.log(interaction.steps.at(-1));
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Function;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.CreateInteractionResponse;
import java.util.List;
import java.util.Map;

Client client = new Client();
Map<String, Object> parameters =
    Map.of(
        "type", "object",
        "properties",
            Map.of(
                "location",
                Map.of(
                    "type", "string",
                    "description", "The city and state, e.g. San Francisco, CA")),
        "required", List.of("location"));
Function functionTool =
    Function.builder()
        .name("get_weather")
        .description("Get the current weather in a given location")
        .parameters(parameters)
        .build();
CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-3.8-flash")
        .tools(List.of(functionTool))
        .input(InteractionsInput.of("What is the weather like in Boston?"))
        .build();
CreateInteractionResponse response =
    client.interactions.create(CreateInteractionRequestBody.of(params));
Interaction interaction =
    response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
List<Step> steps = interaction.steps().orElse(List.of());
if (!steps.isEmpty()) {
  System.out.println(steps.get(steps.size() - 1));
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
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    function := gaos_interactions.Function{
        Name:        genai.Ptr("get_weather"),
        Description: genai.Ptr("Get the current weather in a given location"),
        Parameters: map[string]any{
            "type": "object",
            "properties": map[string]any{
                "location": map[string]any{
                    "type":        "string",
                    "description": "The city and state, e.g. San Francisco, CA",
                },
            },
            "required": []string{"location"},
        },
    }

    tool := gaos_interactions.NewTool(function)

    body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
        Model: gaos_interactions.Model("gemini-3.8-flash"),
        Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the weather like in Boston, MA?")),
        Tools: []gaos_interactions.Tool{tool},
    })

    req := operations.CreateInteractionRequest{
        Body: body,
    }

    res, err := client.Interactions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction != nil {
        for _, step := range res.Interaction.Steps {
            if step.FunctionCallStep != nil {
                fmt.Println("Function Call:", step.FunctionCallStep.Name)
                fmt.Println("Arguments:", step.FunctionCallStep.Arguments)
            }
        }
    }
}
```

:::


### ImageContent

图像内容块。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`image` |
| `data` | `string` | 否 | 图像内容。 |
| `uri` | `string` | 否 | 图像的 URI。 |
| `resolution` | `MediaResolution` | 否 | 媒体的分辨率。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `annotations` | `ImageAnnotation array` | 否 | 此图像的元数据和注释。**可能的类型：** |
| `annotations.type` | `object` | 是 | 值：`image_metadata`；值：`url_citation` |
| `annotations.reference_type` | `string enum` | 否 | 模型如何使用此图像。可选值： `base_image`：要编辑的图像；掩码将应用于此图像。每轮最多一个。如果没有标记任何图像，模型会选择要编辑的图像。 `mask`：基础图像上的掩码。白色像素标记要编辑的区域。每次掩码编辑恰好一个；必须与基础图像的尺寸一致。 |
| `annotations.url` | `string` | 否 | URL。 |
| `annotations.title` | `string` | 否 | URL 的标题。 |
| `annotations.image_url` | `string` | 否 | 用于 grounding 的来源中图像的 URL。 |
| `mime_type` | `string enum` | 否 | 图像的 MIME 类型。可选值： `image/png`：PNG 图像格式。 `image/jpeg`：JPEG 图像格式。 `image/webp`：WebP 图像格式。 `image/heic`：HEIC 图像格式。 `image/heif`：HEIF 图像格式。 `image/gif`：GIF 图像格式。 `image/bmp`：BMP 图像格式。 `image/tiff`：TIFF 图像格式。 |


**示例**

**图像**

```json
{
  "type": "image",
  "data": "BASE64_ENCODED_IMAGE",
  "mime_type": "image/png"
}
```


### TextContent

文本内容块。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `text` | `string` | 是 | 文本内容。 |
| `type` | `object` | 是 | 值：`text` |
| `annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `annotations.file_name` | `string` | 否 | 文件的名称。 |
| `annotations.source` | `string` | 否 | 文本某一部分的来源归属。 |
| `annotations.custom_metadata` | `object` | 否 | 用户提供的关于检索上下文的元数据。 |
| `annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `annotations.media_id` | `string` | 否 | 图像引用情况下的媒体 ID（如适用）。 |
| `annotations.start_index` | `integer` | 否 | 归属于此来源的响应片段的起点。索引表示片段起点，以字节为单位。 |
| `annotations.end_index` | `integer` | 否 | 归属片段的终点（不含）。 |
| `annotations.place_id` | `string` | 否 | 地点的 ID，格式为 `places/{place_id}`。 |
| `annotations.name` | `string` | 否 | 地点的标题。 |
| `annotations.url` | `string` | 否 | 地点的 URI 引用。；URL。 |
| `annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成有关 Google 地图中特定地点功能回答的评论摘录。 |
| `annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `annotations.review_snippets.review_id` | `string` | 否 | 评论摘录的 ID。 |
| `annotations.speaker` | `string` | 否 | 与此轮次关联的说话人。；可选。此单词的说话人标签（例如 "spk_1"、"spk_2"）。在 TranscriptionConfig 中设置 diarization_mode 时提供。 |
| `annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `annotations.title` | `string` | 否 | URL 的标题。 |
| `annotations.image_url` | `string` | 否 | 用于 grounding 的来源中图像的 URL。 |
| `annotations.text` | `string` | 否 | 转写的单词。 |
| `annotations.start_offset` | `string` | 否 | 单词相对于音频起点的时间开始偏移。当 timestamp_granularities 包含 "word" 时提供。 |
| `annotations.end_offset` | `string` | 否 | 单词相对于音频起点的时间结束偏移。当 timestamp_granularities 包含 "word" 时提供。 |
| `annotations.language_code` | `string` | 否 | 可选。表示此单词或片段所检测语言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 语言代码（例如 "en"、"es"）。在 `verbatim` 转写模式下自动填充。 |


**示例**

**文本**

```json
{
  "type": "text",
  "text": "Hello, how are you?"
}
```


### VideoContent

视频内容块。


**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `object` | 是 | 值：`video` |
| `data` | `string` | 否 | 视频内容。 |
| `uri` | `string` | 否 | 视频的 URI。 |
| `resolution` | `MediaResolution` | 否 | 媒体的分辨率。可选值： `low`：低分辨率。 `medium`：中等分辨率。 `high`：高分辨率。 `ultra_high`：超高分辨率。 |
| `processing` | `MediaProcessing` or `string enum` | 否 | 模型如何处理此视频以进行理解。**可能的类型：** |
| `processing.type` | `object` | 是 | 值：`static` |
| `processing.start_offset` | `string` | 否 | 可选。片段开始时间。以十进制秒数加 's' 后缀表示，例如 "10.5s"。必须为非负数。 |
| `processing.end_offset` | `string` | 否 | 可选。片段结束时间。以十进制秒数加 's' 后缀表示，例如 "30s"。必须为非负数，且在设置了 `start_offset` 时必须大于 `start_offset`。 |
| `processing.fps` | `number` | 否 | 可选。视频帧率采样密度。 |
| `processing.content_layers` | `string enum array` | 否 | 可选。要从视频中提取的内容层。可选值： `frames`：视频帧。 `audio`：视频的音频。 `transcript`：音轨的转写文本。 |
| `name` | `string` | 否 | 此内容块的用户定义名称。模型可以在最终响应中引用它。 |
| `mime_type` | `string enum` | 否 | 视频的 MIME 类型。可选值： `video/mp4`：MP4 视频格式。 `video/mpeg`：MPEG 视频格式。 `video/mpg`：MPG 视频格式。 `video/mov`：MOV 视频格式。 `video/avi`：AVI 视频格式。 `video/x-flv`：FLV 视频格式。 `video/webm`：WebM 视频格式。 `video/wmv`：WMV 视频格式。 `video/3gpp`：3GPP 视频格式。 |


**示例**

**视频**

```json
{
  "type": "video",
  "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
}
```
