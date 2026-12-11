---
title: 迁移到 GenAI SDK
description: 从旧版 Gemini 库迁移到 Google GenAI SDK 的对照指南，涵盖客户端、生成配置、聊天、工具、文件与缓存。
updated: 2026-12-11
---

Google 在 Gemini 2.0 发布时推出了新一代 [Google GenAI SDK](/docs/libraries)，目前已在各语言平台全面可用。旧版库（`google-generativeai`、`@google/generative-ai` 等）仍可运行，但已不再是推荐路径。本页按主题整理迁移前后的写法差异，示例以 Python 为主。

## 迁移收益

- **统一客户端**：`models`、`chats`、`files`、`caches`、`tunings` 等服务都挂在同一个 `Client` 对象上。
- **配置集中**：可选参数统一放进 `config`，不再分散在构造函数与调用参数中。
- **默认自动函数调用**：`generate_content` 会解析函数签名、执行调用并回填结果。
- **跨平台一致**：与 Gemini Enterprise Agent Platform 共用一套 SDK，只差认证方式（见[迁移到云端平台](/docs/migrate-to-cloud)）。

## 包与客户端

| 语言 | 旧版 | 新版 |
| --- | --- | --- |
| Python | `google-generativeai` | `google-genai` |
| JavaScript | `@google/generative-ai` | `@google/genai` |
| Go | `github.com/google/generative-ai-go` | `google.golang.org/genai` |
| Java | `com.google.ai.client.generativeai` | `com.google.genai:google-genai` |

新版先创建客户端，再通过服务对象调用 API。未显式传密钥时，SDK 读取 `GEMINI_API_KEY` 环境变量：

```python
from google import genai

client = genai.Client()   # 读取 GEMINI_API_KEY
```

## 文本生成与配置

新版把模型名作为调用参数，返回 `pydantic` 对象，`response.text` 直接给出文本。`temperature`、`system_instruction`、`stop_sequences` 等可选参数放进 `config`，可以是 `Config` 类实例或等价的字典：

```python
from google import genai
from google.genai import types

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Tell me a story in 100 words.",
    config=types.GenerateContentConfig(
        system_instruction="you are a story teller for kids under 5 years old",
        max_output_tokens=400,
        temperature=0.5,
        seed=42,
    ),
)
print(response.text)
```

## 聊天与函数调用

聊天状态由 `client.chats` 管理；函数调用默认自动执行，涉及写操作的函数建议显式关闭自动执行，改为自行处理：

```python
chat = client.chats.create(model="gemini-3.8-flash")
chat.send_message("Tell me a story in 100 words")

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="What is the weather like in Boston?",
    config=types.GenerateContentConfig(
        tools=[get_current_weather],
        automatic_function_calling={"disable": True},
    ),
)
function_call = response.candidates[0].content.parts[0].function_call
```

## 内置工具与结构化输出

代码执行、搜索接地等内置工具通过 `types.Tool` 传入；结构化 JSON 输出使用 `response_mime_type` 与 `response_schema`，传入 `pydantic` 类时结果会解析到 `response.parsed`：

```python
# 代码执行
config = types.GenerateContentConfig(
    tools=[types.Tool(code_execution=types.ToolCodeExecution)],
)
# 搜索接地
config = types.GenerateContentConfig(
    tools=[types.Tool(google_search=types.GoogleSearch())],
)
# 结构化输出
class CountryInfo(BaseModel):
    name: str
    population: int
    capital: str

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Give me information of the United States.",
    config={"response_mime_type": "application/json", "response_schema": CountryInfo},
)
```

## 文件、缓存与计数

主要方法名如下，参数与旧版基本对应：

| 能力 | 新版方法 | 关键参数 |
| --- | --- | --- |
| 上传 / 列出 / 获取 / 删除文件 | `client.files.upload`、`list`、`get`、`delete` | `file=` 或 `name=` |
| 创建缓存 | `client.caches.create` | `model=`、`config={'contents': [...], 'system_instruction': ...}` |
| Token 计数 | `client.models.count_tokens` | `model=`、`contents=` |
| 嵌入 | `client.models.embed_content` | `model=`、`contents=` |

图像生成不再需要单独的模型类，改为在 `generate_content` 中设置 `response_modalities=["IMAGE"]`，并从返回的 `parts` 读取内联图像数据。异步场景使用 `client.aio` 下的同名方法，例如 `await client.aio.models.generate_content(...)`。

## 迁移检查清单

:::important
1. 替换依赖包名并锁定主版本，避免后续模型更新带来隐式行为变化。
2. 把 `GenerativeModel(model_name=...)` 改为 `client.models.generate_content(model=...)`。
3. 生成参数全部搬进 `config`，确认 `response.text` 与旧版语义一致。
4. 核对函数调用：新版默认自动执行，写操作类函数务必关闭自动执行或增加人工确认。
:::
