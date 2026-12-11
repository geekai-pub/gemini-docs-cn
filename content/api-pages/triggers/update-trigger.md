---
title: 更新触发器
description: 更新指定触发器的状态或显示名称，并可通过更新掩码仅修改指定字段。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段。端点位于 `/v1beta/` 下。
:::

`PATCH` `https://generativelanguage.googleapis.com/v1beta/triggers/{id}`

更新触发器。

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | `string` | 是 | 触发器的资源名。 |

## 请求体

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `trigger` | `TriggerUpdate` | 是 | 要更新的触发器。 |
| `trigger.status` | `string enum` | 否 | 可选。触发器的状态。可选值：`active`：触发器处于活动状态，将按计划触发。`paused`：触发器已暂停，不会触发。`error`：由于连续失败，触发器已进入错误状态。 |
| `trigger.display_name` | `string` | 否 | 可选。触发器的显示名称。 |
| `id` | `string` | 是 | 要更新的触发器的 ID。 |
| `update_mask` | `string` | 否 | 可选。应用于该资源的更新掩码。 |

**请求示例**

:::tabs

@tab REST

```sh
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/triggers/$TRIGGER_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "trigger": {
    "status": "active"
  },
  "id": "string"
}'
```

:::

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `schedule` | `string` | 是 | 触发器应运行的 cron 计划。标准 cron 格式。 |
| `time_zone` | `string` | 是 | 解释该计划所用的时区。 |
| `interaction` | `CreateAgentInteractionParams` | 是 | 要执行的交互请求模板。 |
| `interaction.agent` | `AgentOption` | 是 | 用于生成该交互的 `Agent` 的名称。可选值：`deep-research-preview-04-2026`：Gemini Deep Research 智能体 `deep-research-max-preview-04-2026`：Gemini Deep Research Max 智能体 `antigravity-preview-05-2026`：使用 Antigravity 托管智能体执行需要推理、文件操作和工具使用的多步骤任务。`antigravity-preview-09-2026`：使用 Antigravity 托管智能体执行需要推理、文件操作和工具使用的多步骤任务。 |
| `interaction.input` | `Content` or `Content array` or `Step array` or `string` | 是 | 交互的输入。 |
| `interaction.agent_config` | `AntigravityAgentConfig` or `DeepResearchAgentConfig` or `DynamicAgentConfig` | 否 | 智能体交互的配置参数。**可能的类型：** |
| `interaction.agent_config.type` | `object` | 是 | 值：`antigravity`；值：`deep-research`；值：`dynamic` |
| `interaction.agent_config.model` | `string` | 否 | 用于智能体推理的模型。 |
| `interaction.agent_config.max_total_tokens` | `string` | 否 | 智能体运行的最大总 token 数。 |
| `interaction.agent_config.thinking_summaries` | `ThinkingSummaries` | 否 | 是否在响应中包含思考摘要。可选值：`auto`：自动生成思考摘要。`none`：不生成思考摘要。 |
| `interaction.agent_config.visualization` | `string enum` | 否 | 是否在响应中包含可视化内容。可选值：`off`：不包含可视化内容。`auto`：自动包含可视化内容。 |
| `interaction.agent_config.collaborative_planning` | `boolean` | 否 | 为 Deep Research 智能体启用人在回路（human-in-the-loop）规划。若设为 true，Deep Research 智能体会在响应中提供研究计划。智能体仅在用户在下一轮确认该计划后才继续执行。 |
| `interaction.id` | `string` | 否 | 必填。仅输出。交互完成的唯一标识符。 |
| `interaction.status` | `string enum` | 否 | 必填。仅输出。交互的状态。可选值：`in_progress`：交互正在进行中。`requires_action`：交互需要用户执行操作或提供输入。`completed`：交互已完成。`failed`：交互失败。`cancelled`：交互已取消。`incomplete`：交互已完成，但结果不完整（例如达到 max_tokens）。`requires_continuation`：交互至少还需要一次请求才能完成。下一次请求应将 continuation_token 设置为本次请求返回的令牌。 |
| `interaction.created` | `string` | 否 | 必填。仅输出。响应创建的时间，ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `interaction.updated` | `string` | 否 | 必填。仅输出。响应最后更新的时间，ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。 |
| `interaction.system_instruction` | `string` | 否 | 交互的系统指令。 |
| `interaction.tools` | `Tool array` | 否 | 模型在交互期间可调用的工具声明列表。**可能的类型：** |
| `interaction.tools.type` | `object` | 是 | 值：`code_execution`；值：`computer_use`；值：`file_search`；值：`function`；值：`google_maps`；值：`google_search`；值：`mcp_server`；值：`tool_search`；值：`url_context` |
| `interaction.tools.environment` | `string enum` | 否 | 所使用的操作环境。可选值：`browser`：在 Web 浏览器中操作。`mobile`：在移动环境中操作。`desktop`：在桌面环境中操作。 |
| `interaction.tools.excluded_predefined_functions` | `string array` | 否 | 从模型调用中排除的预定义函数列表。 |
| `interaction.tools.enable_prompt_injection_detection` | `boolean` | 否 | 是否在计算机使用请求上启用提示注入检测检查。 |
| `interaction.tools.disabled_safety_policies` | `string enum array` | 否 | 可选。计算机使用中已禁用的安全策略。可选值：`financial_transactions`：金融交易的安全策略。`sensitive_data_modification`：敏感数据修改的安全策略。`communication_tool`：通信工具（例如 Gmail、Chat、Meet）的安全策略。`account_creation`：账户创建的安全策略。`data_modification`：数据修改的安全策略。`user_consent_management`：用户同意管理的安全策略。`legal_terms_and_agreements`：法律条款和协议的安全策略。 |
| `interaction.tools.file_search_store_names` | `string array` | 否 | 要搜索的文件搜索存储名称。 |
| `interaction.tools.top_k` | `integer` | 否 | 要检索的语义检索分块数量。 |
| `interaction.tools.metadata_filter` | `string` | 否 | 应用于语义检索文档和分块的元数据过滤器。 |
| `interaction.tools.name` | `string` | 否 | 函数名称。；MCPServer 的名称。；函数名称。仅在客户端执行时设置。 |
| `interaction.tools.description` | `string` | 否 | 函数的说明。；函数的说明。仅在客户端执行时设置。 |
| `interaction.tools.parameters` | `object` | 否 | 函数参数的 JSON Schema。支持 JSON Schema 的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 会被忽略且不强制执行。；函数参数的 JSON Schema。仅在客户端执行时设置。 |
| `interaction.tools.defer_loading` | `boolean` | 否 | 若为 true，则延迟加载该函数。；若为 true，则延迟加载此 MCP 服务器上的工具。 |
| `interaction.tools.short_description` | `string` | 否 | 函数的简短说明，作为将 `defer_loading` 设为 true 的函数的简短摘要展示给模型。 |
| `interaction.tools.enable_widget` | `boolean` | 否 | 是否在响应的工具调用结果中返回 widget 上下文令牌。 |
| `interaction.tools.latitude` | `number` | 否 | 用户所在位置的纬度。 |
| `interaction.tools.longitude` | `number` | 否 | 用户所在位置的经度。 |
| `interaction.tools.search_types` | `string enum array` | 否 | 要启用的搜索接地类型。可选值：`web_search`：设置该字段即启用网页搜索。仅返回文本结果。`image_search`：设置该字段即启用图像搜索。返回图像字节。 |
| `interaction.tools.url` | `string` | 否 | MCPServer 端点的完整 URL。示例："https://api.example.com/mcp" |
| `interaction.tools.headers` | `object` | 否 | 可选：按需用于身份验证请求头、超时等配置的字段。 |
| `interaction.tools.allowed_tools` | `AllowedTools array` | 否 | 允许使用的工具。 |
| `interaction.tools.allowed_tools.mode` | `string enum` | 否 | 工具选择模式。可选值：`auto`：自动选择工具。`any`：任意选择工具。`none`：不选择工具。`validated`：经验证的工具选择。 |
| `interaction.tools.allowed_tools.tools` | `string array` | 否 | 允许使用的工具名称。 |
| `interaction.tools.credential` | `string` | 否 | 可选。按 ID 引用服务器管理的 Credential 资源。 |
| `interaction.tools.execution` | `string enum` | 否 | 工具搜索的执行模式。可选值：`server`：服务端执行模式。默认。`client`：客户端执行模式。 |
| `interaction.response_format` | `ResponseFormat` or `ResponseFormat array` | 否 | 强制生成的响应为符合该字段中指定 JSON schema 的 JSON 对象。**可能的类型：** |
| `interaction.response_format.type` | `object` | 是 | 值：`audio`；值：`image`；值：`text`；值：`video` |
| `interaction.response_format.mime_type` | `string enum` | 否 | 音频输出的 MIME 类型。可选值：`audio/mp3`：MP3 音频格式。`audio/ogg_opus`：OGG Opus 音频格式。`audio/l16`：原始 PCM（L16）音频格式。`audio/wav`：WAV 音频格式。`audio/alaw`：A-law 音频格式。`audio/mulaw`：Mu-law 音频格式。；图像输出的 MIME 类型。可选值：`image/jpeg`：JPEG 图像格式。`image/png`：PNG 图像格式。；文本输出的 MIME 类型。可选值：`application/json`：JSON 输出格式。`text/plain`：纯文本输出格式。 |
| `interaction.response_format.delivery` | `string enum` | 否 | 音频输出的交付方式。可选值：`inline`：音频数据内联返回在响应中。`uri`：音频数据以 URI 形式返回。；图像输出的交付方式。可选值：`inline`：图像数据内联返回在响应中。`uri`：图像数据以 URI 形式返回。；视频输出的交付方式。可选值：`inline`：视频数据内联返回在响应中。`uri`：视频数据以 URI 形式返回。 |
| `interaction.response_format.sample_rate` | `integer` | 否 | 采样率（Hz）。 |
| `interaction.response_format.bit_rate` | `integer` | 否 | 比特率，单位为比特每秒（bps）。仅适用于压缩格式（MP3、Opus）。 |
| `interaction.response_format.aspect_ratio` | `string enum` | 否 | 图像输出的宽高比。可选值：`1:1`：1:1 宽高比。`2:3`：2:3 宽高比。`3:2`：3:2 宽高比。`3:4`：3:4 宽高比。`4:3`：4:3 宽高比。`4:5`：4:5 宽高比。`5:4`：5:4 宽高比。`9:16`：9:16 宽高比。`16:9`：16:9 宽高比。`21:9`：21:9 宽高比。`1:8`：1:8 宽高比。`8:1`：8:1 宽高比。`1:4`：1:4 宽高比。`4:1`：4:1 宽高比。；视频输出的宽高比。可选值：`16:9`：16:9 宽高比。`9:16`：9:16 宽高比。 |
| `interaction.response_format.image_size` | `string enum` | 否 | 图像输出的尺寸。可选值：`512`：512px 图像尺寸。`1K`：1K 图像尺寸。`2K`：2K 图像尺寸。`4K`：4K 图像尺寸。`8K`：8K 图像尺寸。 |
| `interaction.response_format.background` | `string enum` | 否 | 图像输出的背景透明度模式。可选值：`auto`：模型根据提示自动决定背景是透明还是不透明。当输出 MIME 类型为 `image/png`、`image/jpeg` 或未设置时支持（未设置时，透明图像以 `image/png` 返回，不透明图像以 `image/jpeg` 返回）。`transparent`：生成透明背景的图像。当输出 MIME 类型为 `image/png` 或未设置时支持（未设置时返回 `image/png`）；当输出 MIME 类型为 `image/jpeg` 时会以 `INVALID_ARGUMENT` 失败。`opaque`：生成不透明背景的图像。 |
| `interaction.response_format.schema` | `object` | 否 | 输出应遵循的 JSON schema。仅当 mime_type 为 application/json 时适用。支持 JSON Schema 的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 会被忽略且不强制执行；请在你的应用中自行校验。`minItems` 和 `maxItems` 会被强制执行。过于复杂而无法强制执行的 schema（例如嵌套数组上较大的 `maxItems`）会返回 400 INVALID_ARGUMENT 错误。 |
| `interaction.response_format.duration` | `string` | 否 | 视频输出的时长。 |
| `interaction.response_format.resolution` | `string enum` | 否 | 视频输出分辨率。默认为 720p。可选值：`360p`：360p 分辨率。`720p`：720p 分辨率。`1080p`：1080p 分辨率。`4k`：4K 分辨率。 |
| `interaction.previous_interaction_id` | `string` | 否 | 上一个交互的 ID（如有）。 |
| `interaction.environment` | `EnvironmentConfig` or `string` | 否 | 交互的环境配置。可以是指定远程环境来源的对象，也可以是引用现有环境 ID 的字符串。**可能的类型：** |
| `interaction.environment.type` | `object` | 是 | 值：`remote` |
| `interaction.environment.sources` | `Source array` | 否 | — |
| `interaction.environment.sources.type` | `string enum` | 否 | 可选值：`gcs`：Cloud Storage 存储桶。`inline`：内联内容。`repository`：通用代码仓库。来源 URL 中的协议前缀标识提供方（例如 github://、gcs://）。 |
| `interaction.environment.sources.source` | `string` | 否 | 环境来源。对于 Cloud Storage，这是 Cloud Storage 路径。对于 GitHub，这是 GitHub 路径。 |
| `interaction.environment.sources.target` | `string` | 否 | 来源在环境中应出现的位置。 |
| `interaction.environment.sources.content` | `string` | 否 | 当 `type` 为 `INLINE` 时的内联内容。 |
| `interaction.environment.sources.encoding` | `string` | 否 | 内联内容的可选编码（例如 `base64`）。 |
| `interaction.environment.network` | `EnvironmentNetworkEgressAllowlist` or `string enum` | 否 | 环境的网络配置。**可能的类型：** |
| `interaction.environment.network.allowlist` | `EgressRule array` or `string enum` | 否 | 允许的域名及其配置列表。设为 `"disabled"` 可阻止所有网络出口。**可能的类型：** |
| `interaction.environment.network.allowlist.domain` | `string` | 是 | 允许向其发出出站请求的域名。支持通配符（例如 '*.googleapis.com'）。使用 '*' 允许所有域名。 |
| `interaction.environment.network.allowlist.transform` | `object` | 否 | 要注入到匹配此规则的请求中的请求头。键：请求头名称（例如 "Authorization"）。值：请求头值（例如 "Bearer your-token"）。 |
| `interaction.environment.network.allowlist.credential` | `string` | 否 | 可选。按 ID 引用服务器管理的 Credential 资源。 |
| `interaction.environment.environment_id` | `string` | 否 | 可选。该交互的环境 ID。若指定，请求将更新现有环境而不是创建新环境；在恢复现有环境时，仅创建时可用的字段（`env` 和 `sources`）不能被更新。 |
| `interaction.environment.env` | `object` or `string` | 否 | 要在沙箱环境中设置的环境变量。**可能的类型：** |
| `interaction.environment.mode` | `string enum` | 否 | 此环境的计算生命周期模式。可选值：`on_demand`：此环境的计算生命周期模式。`self_hosted`：此环境的计算生命周期模式。 |
| `interaction.environment.custom_config` | `object` | 否 | 可选。任意客户定义的 JSON 配置，会透传给自托管环境轮询器。仅在 `mode` 为 `SELF_HOSTED` 时支持。 |
| `interaction.environment_id` | `string` | 否 | 仅输出。该交互的环境 ID。仅当请求中设置了环境配置时才填充。 |
| `interaction.service_tier` | `ServiceTier` | 否 | 交互的服务层级。可选值：`flex`：Flex 服务层级。`standard`：标准服务层级。`priority`：优先级服务层级。 |
| `interaction.webhook_config` | `WebhookConfig` | 否 | 可选。用于在交互完成时接收通知的 Webhook 配置。 |
| `interaction.webhook_config.uris` | `string array` | 否 | 可选。若设置，将使用这些 Webhook URI 接收 Webhook 事件，而不再使用已注册的 Webhook。 |
| `interaction.webhook_config.user_metadata` | `object` | 否 | 可选。每次向 Webhook 发送事件时都会返回的用户元数据。 |
| `interaction.safety_settings` | `SafetySetting array` | 否 | 交互的安全设置。 |
| `interaction.safety_settings.type` | `HarmCategory` | 是 | 要拦截的有害内容类别。可选值：`hate_speech`：基于某些属性煽动针对个人或群体的暴力或仇恨的内容。`dangerous_content`：宣传、协助或促成危险活动的内容。`harassment`：辱骂、威胁或意图欺凌、折磨或嘲弄的内容。`sexually_explicit`：包含色情材料的内容。`jailbreak`：旨在绕过安全过滤器的提示。 |
| `interaction.safety_settings.threshold` | `string enum` | 是 | 拦截内容的阈值。若有害概率超过该阈值，内容将被拦截。可选值：`block_low_and_above`：拦截低或更高有害概率的内容。`block_medium_and_above`：拦截中等或更高有害概率的内容。`block_only_high`：仅拦截高有害概率的内容。`off`：完全关闭安全过滤器。 |
| `interaction.safety_settings.method` | `string enum` | 否 | 可选。拦截内容的方法。若未指定，默认行为是使用概率分数。可选值：`severity`：有害内容拦截方法同时使用概率和严重程度分数。`probability`：有害内容拦截方法使用概率分数。 |
| `interaction.labels` | `object` | 否 | 请求中用户自定义元数据的标签。标签键和值的长度不得超过 63 个字符（Unicode 码点），且只能包含小写字母、数字、下划线和连字符。允许使用国际字符。标签值可选。标签键必须以字母开头。 |
| `interaction.continuation_token` | `string` | 否 | 用于恢复长解码的不透明令牌。输出：当状态为 REQUIRES_CONTINUATION 且可恢复解码时设置。输入：在创建下一个交互以继续解码时，原样传回最新的令牌。 |
| `interaction.stream` | `boolean` | 否 | 仅输入。交互是否以流式方式返回。 |
| `interaction.store` | `boolean` | 否 | 仅输入。是否存储响应和请求以便后续检索。 |
| `interaction.background` | `boolean` | 否 | 仅输入。是否在后台运行模型交互。 |
| `id` | `string` | 是 | 仅输出。标识符。触发器的 ID。 |
| `display_name` | `string` | 否 | 可选。触发器的显示名称。 |
| `environment_id` | `string` | 否 | 可选。触发器执行所用的环境 ID。 |
| `max_consecutive_failures` | `integer` | 否 | 可选。在触发器被自动暂停（状态变为 ERROR）之前允许的最大连续失败次数。 |
| `execution_timeout_seconds` | `integer` | 否 | 可选。触发的交互的执行超时时间。 |
| `consecutive_failure_count` | `integer` | 否 | 仅输出。自上次成功执行以来发生的连续失败次数。 |
| `create_time` | `string` | 否 | 仅输出。触发器的创建时间。 |
| `update_time` | `string` | 否 | 仅输出。触发器的最后更新时间。 |
| `last_run_time` | `string` | 否 | 仅输出。触发器上次运行的时间。 |
| `next_run_time` | `string` | 否 | 仅输出。触发器下次计划运行的时间。 |
| `last_pause_time` | `string` | 否 | 仅输出。触发器上次暂停的时间。 |
| `last_resume_time` | `string` | 否 | 仅输出。触发器上次恢复的时间。 |
| `previous_interaction_id` | `string` | 否 | 仅输出。此触发器创建的最后一个交互的 ID。 |
| `status` | `string enum` | 否 | 仅输出。触发器的当前状态。可选值：`active`：触发器处于活动状态，将按计划触发。`paused`：触发器已暂停，不会触发。`error`：由于连续失败，触发器已进入错误状态。 |

**响应示例**

```json
{
  "schedule": "string",
  "time_zone": "string",
  "interaction": {
    "agent": "deep-research-preview-04-2026",
    "input": {
      "type": "audio",
      "data": "string",
      "uri": "string",
      "channels": 0,
      "sample_rate": 0,
      "processing": {
        "type": "static",
        "start_offset": "string",
        "end_offset": "string"
      },
      "mime_type": "audio/wav"
    },
    "agent_config": {
      "type": "antigravity",
      "model": "string",
      "max_total_tokens": "string"
    },
    "id": "string",
    "status": "in_progress",
    "created": "string",
    "updated": "string",
    "system_instruction": "string",
    "tools": [
      {
        "type": "code_execution"
      }
    ],
    "response_format": {
      "type": "audio",
      "mime_type": "audio/mp3",
      "delivery": "inline",
      "sample_rate": 0,
      "bit_rate": 0
    },
    "previous_interaction_id": "string",
    "environment": {
      "type": "remote",
      "sources": [
        {
          "type": "gcs",
          "source": "string",
          "target": "string",
          "content": "string",
          "encoding": "string"
        }
      ],
      "network": {
        "allowlist": [
          {
            "domain": "...",
            "transform": "...",
            "credential": "..."
          }
        ]
      },
      "environment_id": "string",
      "env": {},
      "mode": "on_demand",
      "custom_config": {}
    },
    "environment_id": "string",
    "service_tier": "flex",
    "webhook_config": {
      "uris": [
        "string"
      ],
      "user_metadata": {}
    },
    "safety_settings": [
      {
        "type": "hate_speech",
        "threshold": "block_low_and_above",
        "method": "severity"
      }
    ],
    "labels": {},
    "continuation_token": "string",
    "stream": true,
    "store": true,
    "background": true
  },
  "id": "string",
  "display_name": "string",
  "environment_id": "string",
  "max_consecutive_failures": 0,
  "execution_timeout_seconds": 0,
  "consecutive_failure_count": 0,
  "create_time": "string",
  "update_time": "string",
  "last_run_time": "string",
  "next_run_time": "string",
  "last_pause_time": "string",
  "last_resume_time": "string",
  "previous_interaction_id": "string",
  "status": "active"
}
```
