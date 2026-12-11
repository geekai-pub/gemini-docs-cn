---
title: Gemini 3.1 Flash-Lite
description: Gemini 3.1 Flash-Lite（`gemini-3.1-flash-lite`）模型规格：数据类型、token 上限、能力支持、价格与开发者指南。
updated: 2026-12-11
---

Gemini 3.1 Flash-Lite 是一款低延迟、高性价比的多模态模型，针对高频、轻量任务进行了优化。该模型支持文本、图像、视频、音频和 PDF 输入，专为大批量智能体工作流、简单数据提取，以及以延迟和 API 成本为主要约束的应用而设计。

[在 Google AI Studio 中试用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-flash-lite)

## gemini-3.1-flash-lite


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-3.1-flash-lite` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频和 PDF **输出** 文本 |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 1,048,576 **输出 token 上限** 65,536 |
| 能力 | [**音频生成**](/docs/speech-generation) 不支持 [**代码执行**](/docs/code-execution) 支持 [**计算机使用**](/docs/computer-use) 不支持 [**上下文缓存**](/docs/caching) 支持 [**文件搜索**](/docs/file-search) 支持 [**函数调用**](/docs/function-calling) 支持 [**Google 地图接地**](/docs/maps-grounding) 支持 [**Google 搜索接地**](/docs/google-search) 支持 [**图像生成**](/docs/image-generation) 不支持 [**Live API**](/docs/live-api) 不支持 [**结构化输出**](/docs/structured-output) 支持 [**思考**](/docs/thinking) 支持 [**URL 上下文**](/docs/url-context) 支持 |
| 使用选项 | [**Batch API**](/docs/batch-api) 支持 [**Flex 推理**](/docs/flex-inference) 支持 [**优先推理**](/docs/priority-inference) 支持 |
| 版本 | 更多细节请阅读[模型版本模式](/docs/models#model-versions)。* `Stable: gemini-3.1-flash-lite` |
| 最新更新 | 2026 年 5 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-1-flash-lite/) |
| 价格 | 见下方[价格](/docs/models/gemini-3.1-flash-lite#pricing)。 |


## 价格


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.25（文本 / 图像 / 视频） $0.50（音频） |
| 输出价格（含思考 token） | 免费 | $1.50 |
| 上下文缓存价格 | 不可用 | $0.025（文本 / 图像 / 视频） $0.05（音频） 每小时 $1.00 / 1,000,000 tokens（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.125（文本 / 图像 / 视频） $0.25（音频） |
| 输出价格（含思考 token） | 免费 | $0.75 |
| 上下文缓存价格 | 不可用 | $0.0125（文本 / 图像 / 视频） $0.025（音频） 每小时 $0.50 / 1,000,000 tokens（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.125（文本 / 图像 / 视频） $0.25（音频） |
| 输出价格（含思考 token） | 免费 | $0.75 |
| 上下文缓存价格 | 不可用 | $0.0125（文本 / 图像 / 视频） $0.025（音频） 每小时 $0.50 / 1,000,000 tokens（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格 | 免费 | $0.45（文本 / 图像 / 视频） $0.90（音频） |
| 输出价格（含思考 token） | 免费 | $2.70 |
| 上下文缓存价格 | 不可用 | $0.045（文本 / 图像 / 视频） $0.09（音频） 每小时 $1.80 / 1,000,000 tokens（存储价格） |
| Google 搜索接地* | 不可用** | 每月 5,000 次免费搜索请求（所有 Gemini 3 及更新模型共享），之后每 1,000 次请求 $14（受[每日上限](/docs/pricing#pricing-for-tools)约束：每天 1,500 次请求）。 |
| Google 地图接地 | 不可用** | 每月 5,000 次请求（免费，所有 Gemini 3 及更新模型共享），之后每 1,000 次搜索查询 $14。 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::


* 客户向 Gemini 提交的一次请求可能会触发一次或多次 Google 搜索查询。每次实际执行的搜索查询都会单独计费。

** 可在 Google AI Studio 中测试。

## 开发者指南

Gemini 3.1 Flash-Lite 最擅长在相当大的规模下处理直截了当的任务。以下是几个最适合 Gemini 3.1 Flash-Lite 的用例：

* **翻译**：快速、低成本、大批量的翻译，例如规模化处理聊天消息、评论和支持工单。你可以使用系统指令将输出限制为仅包含译文，不带额外说明：

  ```python
  from google import genai

  client = genai.Client()
  text = "Hey, are you down to grab some pizza later? I'm starving!"

  interaction = client.interactions.create(
      model="gemini-3.1-flash-lite",
      system_instruction="Only output the translated text",
      input=f"Translate the following text to German: {text}"
  )

  print(interaction.output_text)
  ```

* **转写**：处理录音、语音备忘录或任何需要文字转录的音频内容，无需另建一套语音转文本流水线。该模型支持多模态输入，因此你可以直接传入音频文件进行转写：

  ```python
  from google import genai

  client = genai.Client()

  uploaded_file = client.files.upload(file='sample.mp3')

  prompt = 'Generate a transcript of the audio.'

  interaction = client.interactions.create(
      model="gemini-3.1-flash-lite",
      input=[
          {"type": "text", "text": prompt},
          {
              "type": "audio",
              "uri": uploaded_file.uri,
              "mime_type": uploaded_file.mime_type
          }
      ]
  )

  print(interaction.output_text)
  ```

* **轻量级智能体任务与数据提取**：实体提取、分类，以及由结构化 JSON 输出支持的轻量数据处理流水线。例如，从电商客户评论中提取结构化数据：

  ```python
  from google import genai
  from pydantic import BaseModel, Field

  client = genai.Client()

  prompt = "Analyze the user review and determine the aspect, sentiment score, summary quote, and return risk"
  input_text = "The boots look amazing and the leather is high quality, but they run way too small. I'm sending them back."

  class ReviewAnalysis(BaseModel):
      aspect: str = Field(description="The feature mentioned (e.g., Price, Comfort, Style, Shipping)")
      summary_quote: str = Field(description="The specific phrase from the review about this aspect")
      sentiment_score: int = Field(description="1 to 5 (1=worst, 5=best)")
      is_return_risk: bool = Field(description="True if the user mentions returning the item")

  interaction = client.interactions.create(
      model="gemini-3.1-flash-lite",
      input=f"{prompt}\n\n{input_text}",
      response_format={
          "type": "text",
          "mime_type": "application/json",
          "schema": ReviewAnalysis.model_json_schema()
      },
  )

  print(interaction.output_text)
  ```

* **文档处理与摘要**：解析 PDF 并返回简洁的摘要，例如用于构建文档处理流水线，或快速分诊新传入的文件：

  ```python
  from google import genai
  import base64
  import httpx

  client = genai.Client()

  doc_url = "https://storage.googleapis.com/generativeai-downloads/data/med_gemini.pdf"
  doc_data = httpx.get(doc_url).content

  prompt = "Summarize this document"
  interaction = client.interactions.create(
      model="gemini-3.1-flash-lite",
      input=[
          {
              "type": "document",
              "data": base64.b64encode(doc_data).decode("utf-8"),
              "mime_type": "application/pdf"
          },
          {"type": "text", "text": prompt}
      ]
  )

  print(interaction.output_text)
  ```

* **模型路由**：使用低延迟、低成本模型作为分类器，根据任务复杂度将查询路由到合适的模型。这是生产环境中的真实模式——开源的 [Gemini CLI](https://geminicli.com/docs/core/#model-fallback) 使用 Flash-Lite 对任务复杂度进行分类，并据此路由到 Flash 或 Pro。

  ```python
  from google import genai

  client = genai.Client()

  FLASH_MODEL = 'flash'
  PRO_MODEL = 'pro'

  CLASSIFIER_SYSTEM_PROMPT = f"""
  You are a specialized Task Routing AI. Your sole function is to analyze the user's request and classify its complexity. Choose between `{FLASH_MODEL}` (SIMPLE) or `{PRO_MODEL}` (COMPLEX).

  1. `{FLASH_MODEL}`: A fast, efficient model for simple, well-defined tasks.
  2. `{PRO_MODEL}`: A powerful, advanced model for complex, open-ended, or multi-step tasks.

  A task is COMPLEX if it meets ONE OR MORE of the following criteria:

  1. High Operational Complexity (Est. 4+ Steps/Tool Calls)
  2. Strategic Planning and Conceptual Design
  3. High Ambiguity or Large Scope
  4. Deep Debugging and Root Cause Analysis

  A task is SIMPLE if it is highly specific, bounded, and has Low Operational Complexity (Est. 1-3 tool calls).
  """

  user_input = "I'm getting an error 'Cannot read property 'map' of undefined' when I click the save button. Can you fix it?"

  response_schema = {
    "type": "object",
    "properties": {
      "reasoning": {
        "type": "string",
        "description": "A brief, step-by-step explanation for the model choice, referencing the rubric."
      },
      "model_choice": {
        "type": "string",
        "enum": [FLASH_MODEL, PRO_MODEL]
      }
    },
    "required": ["reasoning", "model_choice"]
  }

  interaction = client.interactions.create(
      model="gemini-3.1-flash-lite",
      system_instruction=CLASSIFIER_SYSTEM_PROMPT,
      input=user_input,
      response_format={
          "type": "text",
          "mime_type": "application/json",
          "schema": response_schema
      },
  )

  print(interaction.output_text)
  ```

* **思考**：对于受益于逐步推理的任务，配置思考让模型在产出最终输出之前花费额外计算进行内部推理，以获得更好的准确率：

  ```python
  from google import genai

  client = genai.Client()

  interaction = client.interactions.create(
      model="gemini-3.1-flash-lite",
      input="How does AI work?",
      generation_config={
          "thinking_level": "high"
      },
  )

  print(interaction.output_text)
  ```
