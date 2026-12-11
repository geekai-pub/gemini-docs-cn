# -*- coding: utf-8 -*-
"""Extra description translations merged into the shared dict."""

EXTRA = {
    "The type of the voice. When creating a voice, must be `\"replicated\"` or `\"prompted\"`. When listing voices, may also be `\"prebuilt\"`. 可选值： `replicated`: A custom voice replicated from a reference audio sample and speaker consent recording. `prompted`: A custom voice generated from a natural-language text prompt (optionally editing or remixing a `base_voice`). `prebuilt`: A built-in system voice from Google's voice catalog (e.g., `Puck`, `Charon`). Returned in responses; cannot be specified as the type when creating a voice.":
        "语音类型。创建语音时必须是 \"replicated\" 或 \"prompted\"；列出语音时也可能是 \"prebuilt\"。可选值： `replicated`：基于参考音频样本与说话人同意录音复刻的自定义语音。 `prompted`：由自然语言文本 prompt 生成的自定义语音（可选地对 `base_voice` 进行编辑或混音）。 `prebuilt`：来自 Google 语音目录的内置系统语音（例如 `Puck`、`Charon`）。该值会出现在响应中；创建语音时不能将其指定为类型。",
    "Output only. The unique identifier of the voice. - For Google-managed custom voices (`store = true`), this is a generated ID with prefix `voice_` (for example, `voice_abc123def456`). Pass `voices/{id}` as the `name` when getting or deleting the voice, and pass `{id}` directly to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis. - For prebuilt catalog voices (`\"prebuilt\"` returned when listing voices), this is the speaker name (for example, `Puck` or `Charon`). - Unset when the voice is created with `store = false`.":
        "仅输出。该语音的唯一标识符。- 对于由 Google 托管的自定义语音（`store = true`），这是以 `voice_` 为前缀生成的 ID（例如 `voice_abc123def456`）。获取或删除该语音时，请将 `voices/{id}` 作为 `name` 传入；进行语音合成时，请直接将 `{id}` 传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。- 对于预置目录语音（列出语音时返回的 \"prebuilt\"），这是说话人名称（例如 `Puck` 或 `Charon`）。- 当语音以 `store = false` 创建时，该字段未设置。",
    "Optional. The model used to design or replicate the voice. If omitted when creating a voice, defaults to the latest supported voice design model. Returned when creating, getting, or listing custom voices (`\"prompted\"` and `\"replicated\"`); unset for `\"prebuilt\"` voices. Created voices can be synthesized across any supported TTS synthesis model.":
        "可选。用于设计或复刻该语音的模型。创建语音时若省略，默认为最新支持的语音设计模型。在创建、获取或列出自定义语音（\"prompted\" 与 \"replicated\"）时返回；对于 \"prebuilt\" 语音该字段未设置。创建出的语音可以在任意受支持的 TTS 合成模型上合成。",
    "Output only. The client-managed voice replication key (with prefix `voicekey_`). Returned only when creating a voice with `type` `\"replicated\"` and `store` `false`. Pass this key to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis.":
        "仅输出。由客户端管理的语音复刻密钥（前缀为 `voicekey_`）。仅当以 `type` 为 \"replicated\" 且 `store` 为 `false` 创建语音时返回。合成语音时请将该密钥传给 `SpeechConfig.voice_config.voice`（或 `SpeechConfig.voice`）。",
    "Input only. Parameters for replicated voice generation. Required on input when `type` is `\"replicated\"`. Not returned in responses.":
        "仅输入。复刻语音生成的参数。当 `type` 为 \"replicated\" 时，在输入中必填。不会在响应中返回。",
    "The reference audio sample of the speaker's voice to replicate. Must be an unmodified recording of an adult human voice.":
        "要复刻的说话人语音的参考音频样本。必须是未经修改的成年真人语音录音。",
    "The IANA MIME type of the audio data (for example, `audio/wav` or `audio/mpeg`).":
        "音频数据的 IANA MIME 类型（例如 `audio/wav` 或 `audio/mpeg`）。",
    "The raw audio bytes.": "原始音频字节。",
    "Audio recording of the same speaker reading the required consent phrase, confirming authorization to replicate the voice.":
        "同一说话人朗读所需同意语句的录音，用于确认其授权复刻该语音。",
    "Output only. The timestamp at which a custom stored voice (`store = true`) or replicated voice key (`store = false`) expires. For custom stored voices (`store = true`), this expiration time is extended when the voice is used for speech synthesis or as a `base_voice` when creating another voice. Unset for prebuilt catalog voices (`\"prebuilt\"`), which do not expire.":
        "仅输出。自定义存储语音（`store = true`）或复刻语音密钥（`store = false`）的过期时间戳。对于自定义存储语音（`store = true`），当该语音被用于语音合成，或在创建其他语音时作为 `base_voice` 使用时，该过期时间会延长。对于不会过期的预置目录语音（\"prebuilt\"），该字段未设置。",
    "Optional. User-provided display name for a stored voice (`store = true`), or the catalog name for a prebuilt voice.":
        "可选。用户为存储语音（`store = true`）提供的显示名称，或预置语音的目录名称。",
    "Parameters for prompted voice generation. Required when creating a voice with `type` `\"prompted\"`. Returned when creating, getting, or listing prompted voices.":
        "提示语音（prompted）生成的参数。以 `type` 为 \"prompted\" 创建语音时必填。在创建、获取或列出提示语音时返回。",
    "The natural-language prompt describing the desired voice, e.g. \"A deep, booming male voice of a massive evil ogre in his middle years.\"":
        "描述所需语音的自然语言 prompt，例如 “A deep, booming male voice of a massive evil ogre in his middle years.”（一个中年庞大邪恶食人魔低沉浑厚的男声）。",
    "Optional. The name or ID of an existing base voice to edit or remix. Use the voice name for prebuilt voices (e.g., `Puck`) or the voice ID for previously created voices (e.g., `voice_abc123`). This can be any prompted or replicated voice that the user has access to. When present, `input` describes relative alterations to make to the base voice.":
        "可选。要编辑或混音的基础语音的名称或 ID。预置语音请使用语音名称（例如 `Puck`），此前创建的自定义语音请使用语音 ID（例如 `voice_abc123`）。它可以是用户有权访问的任意提示语音或复刻语音。提供该字段时，`input` 描述的是要对该基础语音做出的相对调整。",
    "Optional. Primary BCP-47 language tag (e.g. \"en-US\", \"fr-FR\").":
        "可选。主要的 BCP-47 语言标签（例如 \"en-US\"、\"fr-FR\"）。",
    "Optional. ISO 3166-1 alpha-2 or UN M.49 geographic region code (e.g. \"US\", \"GB\", \"001\").":
        "可选。ISO 3166-1 alpha-2 或 UN M.49 地理区域代码（例如 \"US\"、\"GB\"、\"001\"）。",
    "Optional. Regional accent descriptor (e.g. \"American\", \"British\").":
        "可选。地区口音描述（例如 \"American\"、\"British\"）。",
    "Optional. Intended persona or character archetype (e.g. \"Warm, Friendly\", \"Narrator\").":
        "可选。预期的人设或角色原型（例如 \"Warm, Friendly\"、\"Narrator\"）。",
    "Optional. Optimal usage context or domain (e.g. \"Conversational\", \"Audiobook\", \"News\").":
        "可选。最佳使用场景或领域（例如 \"Conversational\"、\"Audiobook\"、\"News\"）。",
    "Optional. Perceived voice gender presentation (e.g. \"female\", \"male\", \"neutral\").":
        "可选。语音听感上的性别呈现（例如 \"female\"、\"male\"、\"neutral\"）。",
    "Optional. Voice pitch classification. 可选值： `low`: Lower pitch voice. `medium`: Medium pitch voice. `high`: Higher pitch voice.":
        "可选。语音音高分类。可选值： `low`：较低音高的语音。 `medium`：中等音高的语音。 `high`：较高音高的语音。",
    "Optional. Descriptive summary of vocal timbre, personality, and tone.":
        "可选。对音色、个性与语调的描述性摘要。",
    "Output only. Token usage statistics for the voice creation request. Populated only in the response when creating a voice with `type` `\"prompted\"`; unset for `\"replicated\"` and when getting or listing voices.":
        "仅输出。语音创建请求的 token 用量统计。仅在以 `type` 为 \"prompted\" 创建语音时的响应中填写；对 \"replicated\" 以及获取或列出语音时该字段未设置。",
    "Number of tokens in the prompt (context).": "prompt（上下文）中的 tokens 数量。",
    "Number of input tokens used in the first turn of this interaction.":
        "本次交互第一轮使用的输入 tokens 数量。",
    "A breakdown of input token usage by modality.": "按模态划分的输入 token 用量明细。",
    "The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents.":
        "与该 token 计数关联的模态。可选值： `text`：表示模型应返回文本。 `image`：表示模型应返回图片。 `audio`：表示模型应返回音频。 `video`：表示模型应返回视频。 `document`：表示模型应返回文档。",
    "Number of tokens for the modality.": "该模态的 tokens 数量。",
    "Number of tokens in the cached part of the prompt (the cached content).":
        "prompt 中被缓存部分（缓存内容）的 tokens 数量。",
    "A breakdown of cached token usage by modality.": "按模态划分的缓存 token 用量明细。",
    "Total number of tokens across all the generated responses.":
        "所有已生成响应的 tokens 总数。",
    "A breakdown of output token usage by modality.": "按模态划分的输出 token 用量明细。",
    "Number of tokens present in tool-use prompt(s).": "工具使用 prompt 中出现的 tokens 数量。",
    "A breakdown of tool-use token usage by modality.": "按模态划分的工具使用 token 用量明细。",
    "Number of tokens of thoughts for thinking models.": "思考型模型的思考 tokens 数量。",
    "Total token count for the interaction request (prompt + responses + other internal tokens).":
        "交互请求的 token 总数（prompt + 响应 + 其他内部 tokens）。",
    "Grounding tool count.": "Grounding 工具计数。",
    "The grounding tool type associated with the count. 可选值： `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise. `google_maps`: Grounding with Google Maps.":
        "与该计数关联的 grounding 工具类型。可选值： `google_search`：使用 Google 网页搜索与图片搜索进行 grounding，以及企业版 Web Grounding。 `google_maps`：使用 Google 地图进行 grounding。",
    "The number of grounding tool counts.": "grounding 工具的计数数量。",
    "Output only. Sample audio (synthesizer prompt audio) generated for a prompted voice. Populated only when creating or getting a voice with `type` `\"prompted\"`; unset when listing voices and for `\"replicated\"` or `\"prebuilt\"` voices.":
        "仅输出。为提示语音生成的示例音频（合成器 prompt 音频）。仅当以 `type` 为 \"prompted\" 创建或获取语音时填写；列出语音时以及对于 \"replicated\" 或 \"prebuilt\" 语音该字段未设置。",
    'Duration of the video.': '视频的时长。',
    'Immutable. Identifier. The [`File`](/api-reference/files/create-file#Resource:File) resource name. The ID (name excluding the "files/" prefix) can contain up to 40 characters that are lowercase alphanumeric or dashes (-). The ID cannot start or end with a dash. If the name is empty on create, a unique name will be generated. Example: `files/123-456`': '不可变。标识符。[`File`](/api-reference/files/create-file#Resource:File) 的资源名。该 ID（即去掉 “files/” 前缀的名称）最多可包含 40 个字符，字符为小写字母、数字或短横线（-）。ID 不能以短横线开头或结尾。若创建时名称为空，将生成一个唯一名称。示例：`files/123-456`',
    'Metadata for the File. Union field `metadata` can be only one of the following:': '该 File 的元数据。Union 字段 `metadata` 只能是以下之一：',
    'Metadata for the created file.': '所创建文件的元数据。',
    'Metadata for the created file': '所创建文件的元数据。',
    'Optional. Metadata for the file to create.': '可选。要创建的文件的元数据。',
    'Optional. The human-readable display name for the [`File`](/api-reference/files/create-file#Resource:File). The display name must be no more than 512 characters in length, including spaces. Example: "Welcome Image"': '可选。[`File`](/api-reference/files/create-file#Resource:File) 的人类可读显示名称。显示名称长度不得超过 512 个字符（含空格）。示例：“Welcome Image”',
    'Output only. Error status if File processing failed.': '仅输出。文件处理失败时的错误状态。',
    'Output only. MIME type of the file.': '仅输出。文件的 MIME 类型。',
    'Output only. Metadata for a video.': '仅输出。视频的元数据。',
    'Output only. Processing state of the File. 可选值： `STATE_UNSPECIFIED`: The default value. This value is used if the state is omitted. `PROCESSING`: File is being processed and cannot be used for inference yet. `ACTIVE`: File is processed and available for inference. `FAILED`: File failed processing.': '仅输出。文件处理状态。可选值： `STATE_UNSPECIFIED`：默认值。省略 state 时使用该值。 `PROCESSING`：文件正在处理中，尚不能用于推理。 `ACTIVE`：文件已处理完成，可用于推理。 `FAILED`：文件处理失败。',
    'Output only. SHA-256 hash of the uploaded bytes.': '仅输出。所上传字节的 SHA-256 哈希值。',
    'Output only. Size of the file in bytes.': '仅输出。文件大小（字节）。',
    'Output only. The download uri of the [`File`](/api-reference/files/create-file#Resource:File).': '仅输出。[`File`](/api-reference/files/create-file#Resource:File) 的下载 URI。',
    'Output only. The timestamp of when the [`File`](/api-reference/files/create-file#Resource:File) was created.': '仅输出。[`File`](/api-reference/files/create-file#Resource:File) 的创建时间戳。',
    'Output only. The timestamp of when the [`File`](/api-reference/files/create-file#Resource:File) was last updated.': '仅输出。[`File`](/api-reference/files/create-file#Resource:File) 的最后更新时间戳。',
    'Output only. The timestamp of when the [`File`](/api-reference/files/create-file#Resource:File) will be deleted. Only set if the [`File`](/api-reference/files/create-file#Resource:File) is scheduled to expire.': '仅输出。[`File`](/api-reference/files/create-file#Resource:File) 将被删除的时间戳。仅当该 [`File`](/api-reference/files/create-file#Resource:File) 被安排了过期时间时才会设置。',
    'Output only. The uri of the [`File`](/api-reference/files/create-file#Resource:File).': '仅输出。[`File`](/api-reference/files/create-file#Resource:File) 的 URI。',
    'Source of the File. 可选值： `SOURCE_UNSPECIFIED`: Used if source is not specified. `UPLOADED`: Indicates the file is uploaded by the user. `GENERATED`: Indicates the file is generated by Google. `REGISTERED`: Indicates the file is a registered, i.e. a Google Cloud Storage file.': '文件的来源。可选值： `SOURCE_UNSPECIFIED`：未指定来源时使用。 `UPLOADED`：表示该文件由用户上传。 `GENERATED`：表示该文件由 Google 生成。 `REGISTERED`：表示该文件是已注册的文件，即 Google Cloud Storage 文件。',
}
