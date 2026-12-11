---
title: 创建决策
description: 针对共享输入批量评估结构化决策问题，并按问题 ID 返回每个问题的校准答案。
updated: 2026-12-11
---

:::note
此 API 处于 Beta 阶段。端点位于 `/v1beta/` 下。
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/decisions`

针对共享输入评估一批结构化决策问题。

每个问题独立作答，响应中为每个问题包含一个经过校准的答案，以请求中的问题 ID 为键。


## 请求体  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 用于评估这些决策的 `Model` 名称。 |
| `input` | `DecisionInputContent` or `DecisionInputContent array` or `string` | 是 | 在所有决策问题间共享、仅评估一次的输入前缀。**可能的类型：** |
| `input.type` | `object` | 是 | 值：`audio`；值：`document`；值：`image`；值：`text`；值：`video` |
| `input.data` | `string` | 否 | 音频内容。；文档内容。；图像内容。；视频内容。 |
| `input.uri` | `string` | 否 | 音频的 URI。；文档的 URI。；图像的 URI。；视频的 URI。 |
| `input.channels` | `integer` | 否 | 音频声道数。 |
| `input.sample_rate` | `integer` | 否 | 音频的采样率。 |
| `input.processing` | `AudioMediaProcessing` or `string enum` | 否 | 模型如何处理此音频以进行理解。**可能的类型：**；模型如何处理此文档以进行理解。**可能的类型：**；模型如何处理此视频以进行理解。**可能的类型：** |
| `input.processing.type` | `object` | 是 | 值：`static` |
| `input.processing.start_offset` | `string` | 否 | 可选。片段开始时间，相对于音频流的起始位置。以十进制秒数加 's' 后缀表示，例如 "10.5s"。必须为非负数。；可选。片段开始时间。以十进制秒数加 's' 后缀表示，例如 "10.5s"。必须为非负数。 |
| `input.processing.end_offset` | `string` | 否 | 可选。片段结束时间，相对于音频流的起始位置。以十进制秒数加 's' 后缀表示，例如 "30s"。必须为正数；若设置了 `start_offset`，则必须大于 `start_offset`。；可选。片段结束时间。以十进制秒数加 's' 后缀表示，例如 "30s"。必须为非负数；若设置了 `start_offset`，则必须大于 `start_offset`。 |
| `input.mime_type` | `string enum` | 否 | 音频的 MIME 类型。可选值： `audio/wav`：WAV 音频格式 `audio/mp3`：MP3 音频格式 `audio/aiff`：AIFF 音频格式 `audio/aac`：AAC 音频格式 `audio/ogg`：OGG 音频格式 `audio/flac`：FLAC 音频格式 `audio/mpeg`：MPEG 音频格式 `audio/m4a`：M4A 音频格式 `audio/l16`：L16 音频格式 `audio/opus`：OPUS 音频格式 `audio/alaw`：ALAW 音频格式 `audio/mulaw`：MULAW 音频格式 `audio/webm`：WEBM 音频格式；文档的 MIME 类型。可选值： `application/pdf`：PDF 文档格式 `text/csv`：CSV 文档格式 `application/vnd.openxmlformats-officedocument.presentationml.presentation`：PPTX 演示文稿格式 `application/vnd.ms-powerpoint`：PPT 演示文稿格式 `application/vnd.oasis.opendocument.presentation`：ODP 演示文稿格式 `application/vnd.openxmlformats-officedocument.wordprocessingml.document`：DOCX 文档格式 `application/msword`：DOC 文档格式 `application/vnd.openxmlformats-officedocument.wordprocessingml.template`：DOTX 文档模板格式 `application/vnd.oasis.opendocument.text`：ODT 文档格式 `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`：XLSX 电子表格格式 `application/vnd.ms-excel`：XLS 电子表格格式 `application/vnd.oasis.opendocument.spreadsheet`：ODS 电子表格格式；图像的 MIME 类型。可选值： `image/png`：PNG 图像格式 `image/jpeg`：JPEG 图像格式 `image/webp`：WebP 图像格式 `image/heic`：HEIC 图像格式 `image/heif`：HEIF 图像格式 `image/gif`：GIF 图像格式 `image/bmp`：BMP 图像格式 `image/tiff`：TIFF 图像格式；视频的 MIME 类型。可选值： `video/mp4`：MP4 视频格式 `video/mpeg`：MPEG 视频格式 `video/mpg`：MPG 视频格式 `video/mov`：MOV 视频格式 `video/avi`：AVI 视频格式 `video/x-flv`：FLV 视频格式 `video/webm`：WebM 视频格式 `video/wmv`：WMV 视频格式 `video/3gpp`：3GPP 视频格式 |
| `input.resolution` | `MediaResolution` | 否 | 媒体的分辨率。当 content_layers 中选择 PAGE_IMAGE 时适用。可选值： `low`：低分辨率。`medium`：中等分辨率。`high`：高分辨率。`ultra_high`：超高分辨率。；媒体的分辨率。可选值： `low`：低分辨率。`medium`：中等分辨率。`high`：高分辨率。`ultra_high`：超高分辨率。 |
| `input.processing.page_options` | `PageProcessingOptions` | 否 | 分页文档的选项。仅对分页文档 MIME 类型有效（例如 PDF、Office 文档和演示文稿）。 |
| `input.processing.page_options.start_page` | `integer` | 否 | 可选。从 1 开始的起始页（包含）。 |
| `input.processing.page_options.end_page` | `integer` | 否 | 可选。从 1 开始的结束页（包含）。若设置了 `start_page`，则必须 >= `start_page`。 |
| `input.processing.page_options.content_layers` | `string enum array` | 否 | 可选。要从分页文档中提取的内容层。可选值： `page_image`：页面的渲染图像。`page_text`：页面的文本。 |
| `input.processing.spreadsheet_options` | `SpreadsheetProcessingOptions` | 否 | 电子表格的选项。仅对电子表格 MIME 类型（.xlsx、.xls、.ods）有效。 |
| `input.processing.spreadsheet_options.visible_cells` | `string` | 否 | 可选。要提取的单元格范围，采用 A1 表示法（例如 "A1:D10"）。若未设置，则使用工作表的整个已占用区域。 |
| `input.processing.spreadsheet_options.sheet_index` | `integer` | 否 | 可选。要从 1 开始的工作表索引，按工作簿顺序。若未设置，将提取所有工作表。 |
| `input.processing.spreadsheet_options.content_layers` | `string enum array` | 否 | 可选。要从电子表格中提取的内容层。可选值： `visual`：工作表的渲染图像。`data`：单元格值、合并和格式。`formulas`：公式表达式及其计算结果。 |
| `input.text` | `string` | 是 | 文本内容。 |
| `input.annotations` | `Annotation array` | 否 | 模型生成内容的引用信息。**可能的类型：** |
| `input.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `input.annotations.document_uri` | `string` | 否 | 文件的 URI。 |
| `input.annotations.file_name` | `string` | 否 | 文件的名称。 |
| `input.annotations.source` | `string` | 否 | 归因于文本某一部分的来源。 |
| `input.annotations.custom_metadata` | `object` | 否 | 用户提供的关于所检索上下文的元数据。 |
| `input.annotations.page_number` | `integer` | 否 | 所引用文档的页码（如适用）。 |
| `input.annotations.media_id` | `string` | 否 | 图像引用情况下的媒体 ID（如适用）。 |
| `input.annotations.start_index` | `integer` | 否 | 响应中归因于该来源的片段起始位置。索引表示片段的起点，以字节为单位。 |
| `input.annotations.end_index` | `integer` | 否 | 归因片段的结束位置（不包含）。 |
| `input.annotations.place_id` | `string` | 否 | 地点 ID，格式为 `places/{place_id}`。 |
| `input.annotations.name` | `string` | 否 | 地点的标题。 |
| `input.annotations.url` | `string` | 否 | 地点的 URI 引用。；URL。 |
| `input.annotations.review_snippets` | `ReviewSnippet array` | 否 | 用于生成关于 Google 地图中特定地点功能回答的评论摘要。 |
| `input.annotations.review_snippets.title` | `string` | 否 | 评论的标题。 |
| `input.annotations.review_snippets.url` | `string` | 否 | 指向 Google 地图上用户评论的链接。 |
| `input.annotations.review_snippets.review_id` | `string` | 否 | 评论摘要的 ID。 |
| `input.annotations.speaker` | `string` | 否 | 要与此回合关联的说话人。；可选。此词的说话人标签（例如 "spk_1"、"spk_2"）。当 TranscriptionConfig 中设置了 diarization_mode 时存在。 |
| `input.annotations.style` | `string` | 否 | 语音合成的风格指令。 |
| `input.annotations.title` | `string` | 否 | URL 的标题。 |
| `input.annotations.text` | `string` | 否 | 转写的词。 |
| `input.annotations.start_offset` | `string` | 否 | 该词相对于音频起始位置的时间起始偏移。当 timestamp_granularities 包含 "word" 时存在。 |
| `input.annotations.end_offset` | `string` | 否 | 该词相对于音频起始位置的时间结束偏移。当 timestamp_granularities 包含 "word" 时存在。 |
| `input.processing.fps` | `number` | 否 | 可选。视频帧率采样密度。 |
| `input.processing.content_layers` | `string enum array` | 否 | 可选。要从视频中提取的内容层。可选值： `frames`：视频的帧。`audio`：视频的音频。`transcript`：音轨的转写。 |
| `input.name` | `string` | 否 | 此内容块的用户定义名称。模型可在最终响应中引用它。 |
| `questions` | `object` | 是 | 要评估的决策问题，以调用方定义的唯一问题标识符为键（至少 1 个问题）。 |


**请求示例** 


:::tabs

@tab 是或否（noul）

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/decisions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": "Customer message: Hi, I was charged twice for my monthly subscription this morning. Can you refund the duplicate charge?",
    "questions": {
      "needs_billing_refund": {
        "type": "noul",
        "instructions": "Determine whether the customer is requesting a billing refund.",
        "criteria": {
          "true_description": "The customer explicitly asks for a refund or reversal of a charge.",
          "false_description": "The customer is asking a general question or reporting a non-billing issue."
        }
      }
    }
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.decisions.create(
    model="gemini-decision-1",
    input=(
        "Customer message: Hi, I was charged twice for my monthly"
        " subscription this morning. Can you refund the duplicate charge?"
    ),
    questions={
        "needs_billing_refund": {
            "type": "noul",
            "instructions": (
                "Determine whether the customer is requesting a billing"
                " refund."
            ),
            "criteria": {
                "true_description": (
                    "The customer explicitly asks for a refund or reversal"
                    " of a charge."
                ),
                "false_description": (
                    "The customer is asking a general question or reporting"
                    " a non-billing issue."
                ),
            },
        },
    },
)
if response.answers:
  answer = response.answers["needs_billing_refund"]
  if answer.type == "noul":
    print(f"P(true)={answer.noul}, confidence={answer.confidence}")
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.decisions.create({
  model: 'gemini-decision-1',
  input:
    'Customer message: Hi, I was charged twice for my monthly subscription this morning. Can you refund the duplicate charge?',
  questions: {
    needs_billing_refund: {
      type: 'noul',
      instructions:
        'Determine whether the customer is requesting a billing refund.',
      criteria: {
        true_description:
          'The customer explicitly asks for a refund or reversal of a charge.',
        false_description:
          'The customer is asking a general question or reporting a non-billing issue.',
      },
    },
  },
});
const answer = response.answers?.['needs_billing_refund'];
if (answer?.type === 'noul') {
  console.log(`P(true)=${answer.noul}, confidence=${answer.confidence}`);
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.decisions.Answer;
import com.google.genai.gaos.models.decisions.CreateDecisionRequest;
import com.google.genai.gaos.models.decisions.Input;
import com.google.genai.gaos.models.decisions.NoulAnswer;
import com.google.genai.gaos.models.decisions.NoulCriteria;
import com.google.genai.gaos.models.decisions.NoulQuestion;
import com.google.genai.gaos.models.decisions.NoulQuestionInstructions;
import com.google.genai.gaos.models.operations.CreateDecisionResponse;
import com.google.genai.types.HttpOptions;
import java.util.Map;

Client client =
    Client.builder()
        .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
        .build();
CreateDecisionRequest request =
    CreateDecisionRequest.builder()
        .model("gemini-decision-1")
        .input(
            Input.of(
                "Customer message: Hi, I was charged twice for my monthly subscription this"
                    + " morning. Can you refund the duplicate charge?"))
        .questions(
            Map.of(
                "needs_billing_refund",
                NoulQuestion.builder()
                    .instructions(
                        NoulQuestionInstructions.of(
                            "Determine whether the customer is requesting a billing refund."))
                    .criteria(
                        NoulCriteria.builder()
                            .trueDescription(
                                "The customer explicitly asks for a refund or reversal of a"
                                    + " charge.")
                            .falseDescription(
                                "The customer is asking a general question or reporting a"
                                    + " non-billing issue.")
                            .build())
                    .build()))
        .build();
CreateDecisionResponse response = client.decisions.create(request);
Map<String, Answer> answers =
    response.createDecisionResponse().flatMap(r -> r.answers()).orElse(Map.of());
Answer answer = answers.get("needs_billing_refund");
if (answer instanceof NoulAnswer noulAnswer) {
  System.out.println(
      "P(true)="
          + noulAnswer.noul().orElse(0.0)
          + ", confidence="
          + noulAnswer.confidence().orElse(0.0));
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
    gaos_decisions "google.golang.org/genai/interactions/models/decisions"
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

    req := operations.CreateDecisionRequest{
        Body: gaos_decisions.CreateDecisionRequest{
            Model: "gemini-decision-1",
            Input: gaos_decisions.NewInput("Customer message: Hi, I was charged twice for my monthly subscription this morning. Can you refund the duplicate charge?"),
            Questions: map[string]gaos_decisions.Question{
                "needs_billing_refund": gaos_decisions.NewQuestion(gaos_decisions.NoulQuestion{
                    Instructions: gaos_decisions.NewNoulQuestionInstructions("Determine whether the customer is requesting a billing refund."),
                    Criteria: &gaos_decisions.NoulCriteria{
                        TrueDescription:  genai.Ptr("The customer explicitly asks for a refund or reversal of a charge."),
                        FalseDescription: genai.Ptr("The customer is asking a general question or reporting a non-billing issue."),
                    },
                }),
            },
        },
    }

    res, err := client.Decisions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.CreateDecisionResponse != nil {
        if answer, ok := res.CreateDecisionResponse.Answers["needs_billing_refund"]; ok && answer.NoulAnswer != nil {
            fmt.Printf("P(true)=%v, confidence=%v\n", answer.NoulAnswer.GetNoul(), answer.NoulAnswer.GetConfidence())
        }
    }
}
```

:::

@tab 选择一个选项（choice）

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/decisions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": "Customer message: Every time I click Export to PDF, the app freezes and crashes with error code 504.",
    "questions": {
      "ticket_route": {
        "type": "choice",
        "instructions": "Route the support ticket to the most appropriate team.",
        "criteria": {
          "billing": "Invoices, charges, refunds, or subscription plan changes.",
          "technical_support": "Bugs, crashes, errors, or product functionality issues.",
          "account_access": "Login, password reset, or two-factor authentication issues."
        }
      }
    }
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.decisions.create(
    model="gemini-decision-1",
    input=(
        "Customer message: Every time I click Export to PDF, the app"
        " freezes and crashes with error code 504."
    ),
    questions={
        "ticket_route": {
            "type": "choice",
            "instructions": (
                "Route the support ticket to the most appropriate team."
            ),
            "criteria": {
                "billing": (
                    "Invoices, charges, refunds, or subscription plan"
                    " changes."
                ),
                "technical_support": (
                    "Bugs, crashes, errors, or product functionality"
                    " issues."
                ),
                "account_access": (
                    "Login, password reset, or two-factor authentication"
                    " issues."
                ),
            },
        },
    },
)
if response.answers:
  answer = response.answers["ticket_route"]
  if answer.type == "choice":
    print(
        f"choice={answer.choice}, confidence={answer.confidence},"
        f" probabilities={answer.probabilities}"
    )
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.decisions.create({
  model: 'gemini-decision-1',
  input:
    'Customer message: Every time I click Export to PDF, the app freezes and crashes with error code 504.',
  questions: {
    ticket_route: {
      type: 'choice',
      instructions:
        'Route the support ticket to the most appropriate team.',
      criteria: {
        billing:
          'Invoices, charges, refunds, or subscription plan changes.',
        technical_support:
          'Bugs, crashes, errors, or product functionality issues.',
        account_access:
          'Login, password reset, or two-factor authentication issues.',
      },
    },
  },
});
const answer = response.answers?.['ticket_route'];
if (answer?.type === 'choice') {
  console.log(
    `choice=${answer.choice}, confidence=${answer.confidence}`,
    answer.probabilities,
  );
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.decisions.Answer;
import com.google.genai.gaos.models.decisions.ChoiceAnswer;
import com.google.genai.gaos.models.decisions.ChoiceQuestion;
import com.google.genai.gaos.models.decisions.ChoiceQuestionInstructions;
import com.google.genai.gaos.models.decisions.CreateDecisionRequest;
import com.google.genai.gaos.models.decisions.Input;
import com.google.genai.gaos.models.operations.CreateDecisionResponse;
import com.google.genai.types.HttpOptions;
import java.util.Map;

Client client =
    Client.builder()
        .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
        .build();
CreateDecisionRequest request =
    CreateDecisionRequest.builder()
        .model("gemini-decision-1")
        .input(
            Input.of(
                "Customer message: Every time I click Export to PDF, the app freezes and"
                    + " crashes with error code 504."))
        .questions(
            Map.of(
                "ticket_route",
                ChoiceQuestion.builder()
                    .instructions(
                        ChoiceQuestionInstructions.of(
                            "Route the support ticket to the most appropriate team."))
                    .criteria(
                        Map.of(
                            "billing",
                            "Invoices, charges, refunds, or subscription plan changes.",
                            "technical_support",
                            "Bugs, crashes, errors, or product functionality issues.",
                            "account_access",
                            "Login, password reset, or two-factor authentication issues."))
                    .build()))
        .build();
CreateDecisionResponse response = client.decisions.create(request);
Map<String, Answer> answers =
    response.createDecisionResponse().flatMap(r -> r.answers()).orElse(Map.of());
Answer answer = answers.get("ticket_route");
if (answer instanceof ChoiceAnswer choiceAnswer) {
  System.out.println(
      "choice="
          + choiceAnswer.choice().orElse("")
          + ", confidence="
          + choiceAnswer.confidence().orElse(0.0)
          + ", probabilities="
          + choiceAnswer.probabilities().orElse(Map.of()));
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
    gaos_decisions "google.golang.org/genai/interactions/models/decisions"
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

    req := operations.CreateDecisionRequest{
        Body: gaos_decisions.CreateDecisionRequest{
            Model: "gemini-decision-1",
            Input: gaos_decisions.NewInput("Customer message: Every time I click Export to PDF, the app freezes and crashes with error code 504."),
            Questions: map[string]gaos_decisions.Question{
                "ticket_route": gaos_decisions.NewQuestion(gaos_decisions.ChoiceQuestion{
                    Instructions: gaos_decisions.NewChoiceQuestionInstructions("Route the support ticket to the most appropriate team."),
                    Criteria: map[string]string{
                        "billing":           "Invoices, charges, refunds, or subscription plan changes.",
                        "technical_support": "Bugs, crashes, errors, or product functionality issues.",
                        "account_access":    "Login, password reset, or two-factor authentication issues.",
                    },
                }),
            },
        },
    }

    res, err := client.Decisions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.CreateDecisionResponse != nil {
        if answer, ok := res.CreateDecisionResponse.Answers["ticket_route"]; ok && answer.ChoiceAnswer != nil {
            fmt.Printf("choice=%s, confidence=%v, probabilities=%v\n", answer.ChoiceAnswer.GetChoice(), answer.ChoiceAnswer.GetConfidence(), answer.ChoiceAnswer.GetProbabilities())
        }
    }
}
```

:::

@tab 按量表评分（score）

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/decisions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": "Draft reply: Duplicate charge refunded ($19.99) to your Visa ending in 4242. It will appear on your statement within 3-5 business days.",
    "questions": {
      "clarity": {
        "type": "score",
        "instructions": "Score the clarity and actionability of the customer support reply.",
        "criteria": [
          "Unclear, confusing, or missing key details.",
          "Partially clear, but leaves important questions unanswered.",
          "Clear, concise, and gives concrete details and timeline."
        ]
      }
    }
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.decisions.create(
    model="gemini-decision-1",
    input=(
        "Draft reply: Duplicate charge refunded ($19.99) to your Visa"
        " ending in 4242. It will appear on your statement within 3-5"
        " business days."
    ),
    questions={
        "clarity": {
            "type": "score",
            "instructions": (
                "Score the clarity and actionability of the customer"
                " support reply."
            ),
            "criteria": [
                "Unclear, confusing, or missing key details.",
                "Partially clear, but leaves important questions unanswered.",
                "Clear, concise, and gives concrete details and timeline.",
            ],
        },
    },
)
if response.answers:
  answer = response.answers["clarity"]
  if answer.type == "score":
    print(
        f"score={answer.score}, confidence={answer.confidence},"
        f" probabilities={answer.probabilities}"
    )
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.decisions.create({
  model: 'gemini-decision-1',
  input:
    'Draft reply: Duplicate charge refunded ($19.99) to your Visa ending in 4242. It will appear on your statement within 3-5 business days.',
  questions: {
    clarity: {
      type: 'score',
      instructions:
        'Score the clarity and actionability of the customer support reply.',
      criteria: [
        'Unclear, confusing, or missing key details.',
        'Partially clear, but leaves important questions unanswered.',
        'Clear, concise, and gives concrete details and timeline.',
      ],
    },
  },
});
const answer = response.answers?.['clarity'];
if (answer?.type === 'score') {
  console.log(
    `score=${answer.score}, confidence=${answer.confidence}`,
    answer.probabilities,
  );
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.decisions.Answer;
import com.google.genai.gaos.models.decisions.CreateDecisionRequest;
import com.google.genai.gaos.models.decisions.Input;
import com.google.genai.gaos.models.decisions.ScoreAnswer;
import com.google.genai.gaos.models.decisions.ScoreQuestion;
import com.google.genai.gaos.models.decisions.ScoreQuestionInstructions;
import com.google.genai.gaos.models.operations.CreateDecisionResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;
import java.util.Map;

Client client =
    Client.builder()
        .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
        .build();
CreateDecisionRequest request =
    CreateDecisionRequest.builder()
        .model("gemini-decision-1")
        .input(
            Input.of(
                "Draft reply: Duplicate charge refunded ($19.99) to your Visa ending in 4242."
                    + " It will appear on your statement within 3-5 business days."))
        .questions(
            Map.of(
                "clarity",
                ScoreQuestion.builder()
                    .instructions(
                        ScoreQuestionInstructions.of(
                            "Score the clarity and actionability of the customer support"
                                + " reply."))
                    .criteria(
                        List.of(
                            "Unclear, confusing, or missing key details.",
                            "Partially clear, but leaves important questions unanswered.",
                            "Clear, concise, and gives concrete details and timeline."))
                    .build()))
        .build();
CreateDecisionResponse response = client.decisions.create(request);
Map<String, Answer> answers =
    response.createDecisionResponse().flatMap(r -> r.answers()).orElse(Map.of());
Answer answer = answers.get("clarity");
if (answer instanceof ScoreAnswer scoreAnswer) {
  System.out.println(
      "score="
          + scoreAnswer.score().orElse(0.0)
          + ", confidence="
          + scoreAnswer.confidence().orElse(0.0)
          + ", probabilities="
          + scoreAnswer.probabilities().orElse(Map.of()));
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
    gaos_decisions "google.golang.org/genai/interactions/models/decisions"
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

    req := operations.CreateDecisionRequest{
        Body: gaos_decisions.CreateDecisionRequest{
            Model: "gemini-decision-1",
            Input: gaos_decisions.NewInput("Draft reply: Duplicate charge refunded ($19.99) to your Visa ending in 4242. It will appear on your statement within 3-5 business days."),
            Questions: map[string]gaos_decisions.Question{
                "clarity": gaos_decisions.NewQuestion(gaos_decisions.ScoreQuestion{
                    Instructions: gaos_decisions.NewScoreQuestionInstructions("Score the clarity and actionability of the customer support reply."),
                    Criteria: []string{
                        "Unclear, confusing, or missing key details.",
                        "Partially clear, but leaves important questions unanswered.",
                        "Clear, concise, and gives concrete details and timeline.",
                    },
                }),
            },
        },
    }

    res, err := client.Decisions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.CreateDecisionResponse != nil {
        if answer, ok := res.CreateDecisionResponse.Answers["clarity"]; ok && answer.ScoreAnswer != nil {
            fmt.Printf("score=%v, confidence=%v, probabilities=%v\n", answer.ScoreAnswer.GetScore(), answer.ScoreAnswer.GetConfidence(), answer.ScoreAnswer.GetProbabilities())
        }
    }
}
```

:::

@tab 多个问题

:::tabs

@tab REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/decisions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": "Customer message: Production API requests have been failing with 503 errors for the past 20 minutes, blocking all checkout traffic!",
    "questions": {
      "is_outage": {
        "type": "noul",
        "instructions": "Determine whether the customer is reporting an active production outage."
      },
      "priority": {
        "type": "choice",
        "instructions": "Select the incident priority level.",
        "criteria": {
          "p1_critical": "Production outage blocking core business traffic.",
          "p2_high": "Major feature degraded with a workaround available.",
          "p3_normal": "Minor bug or general question."
        }
      },
      "urgency": {
        "type": "score",
        "instructions": "Rate the urgency of immediate escalation.",
        "criteria": [
          "Routine inquiry, standard SLA.",
          "Time-sensitive issue needing same-day follow-up.",
          "Immediate escalation required for active production impact."
        ]
      }
    }
  }'
```

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.decisions.create(
    model="gemini-decision-1",
    input=(
        "Customer message: Production API requests have been failing with"
        " 503 errors for the past 20 minutes, blocking all checkout"
        " traffic!"
    ),
    questions={
        "is_outage": {
            "type": "noul",
            "instructions": (
                "Determine whether the customer is reporting an active"
                " production outage."
            ),
        },
        "priority": {
            "type": "choice",
            "instructions": "Select the incident priority level.",
            "criteria": {
                "p1_critical": (
                    "Production outage blocking core business traffic."
                ),
                "p2_high": (
                    "Major feature degraded with a workaround available."
                ),
                "p3_normal": "Minor bug or general question.",
            },
        },
        "urgency": {
            "type": "score",
            "instructions": "Rate the urgency of immediate escalation.",
            "criteria": [
                "Routine inquiry, standard SLA.",
                "Time-sensitive issue needing same-day follow-up.",
                "Immediate escalation required for active production impact.",
            ],
        },
    },
)
for question_id, answer in (response.answers or {}).items():
  if answer.type == "noul":
    print(f"{question_id}: P(true)={answer.noul}")
  elif answer.type == "choice":
    print(f"{question_id}: choice={answer.choice}")
  elif answer.type == "score":
    print(f"{question_id}: score={answer.score}")
```

@tab JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.decisions.create({
  model: 'gemini-decision-1',
  input:
    'Customer message: Production API requests have been failing with 503 errors for the past 20 minutes, blocking all checkout traffic!',
  questions: {
    is_outage: {
      type: 'noul',
      instructions:
        'Determine whether the customer is reporting an active production outage.',
    },
    priority: {
      type: 'choice',
      instructions: 'Select the incident priority level.',
      criteria: {
        p1_critical: 'Production outage blocking core business traffic.',
        p2_high: 'Major feature degraded with a workaround available.',
        p3_normal: 'Minor bug or general question.',
      },
    },
    urgency: {
      type: 'score',
      instructions: 'Rate the urgency of immediate escalation.',
      criteria: [
        'Routine inquiry, standard SLA.',
        'Time-sensitive issue needing same-day follow-up.',
        'Immediate escalation required for active production impact.',
      ],
    },
  },
});
for (const [questionId, answer] of Object.entries(response.answers ?? {})) {
  if (answer.type === 'noul') {
    console.log(`${questionId}: P(true)=${answer.noul}`);
  } else if (answer.type === 'choice') {
    console.log(`${questionId}: choice=${answer.choice}`);
  } else if (answer.type === 'score') {
    console.log(`${questionId}: score=${answer.score}`);
  }
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.decisions.Answer;
import com.google.genai.gaos.models.decisions.ChoiceAnswer;
import com.google.genai.gaos.models.decisions.ChoiceQuestion;
import com.google.genai.gaos.models.decisions.ChoiceQuestionInstructions;
import com.google.genai.gaos.models.decisions.CreateDecisionRequest;
import com.google.genai.gaos.models.decisions.Input;
import com.google.genai.gaos.models.decisions.NoulAnswer;
import com.google.genai.gaos.models.decisions.NoulQuestion;
import com.google.genai.gaos.models.decisions.NoulQuestionInstructions;
import com.google.genai.gaos.models.decisions.ScoreAnswer;
import com.google.genai.gaos.models.decisions.ScoreQuestion;
import com.google.genai.gaos.models.decisions.ScoreQuestionInstructions;
import com.google.genai.gaos.models.operations.CreateDecisionResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;
import java.util.Map;

Client client =
    Client.builder()
        .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
        .build();
CreateDecisionRequest request =
    CreateDecisionRequest.builder()
        .model("gemini-decision-1")
        .input(
            Input.of(
                "Customer message: Production API requests have been failing with 503 errors"
                    + " for the past 20 minutes, blocking all checkout traffic!"))
        .questions(
            Map.of(
                "is_outage",
                NoulQuestion.builder()
                    .instructions(
                        NoulQuestionInstructions.of(
                            "Determine whether the customer is reporting an active production"
                                + " outage."))
                    .build(),
                "priority",
                ChoiceQuestion.builder()
                    .instructions(
                        ChoiceQuestionInstructions.of("Select the incident priority level."))
                    .criteria(
                        Map.of(
                            "p1_critical",
                            "Production outage blocking core business traffic.",
                            "p2_high",
                            "Major feature degraded with a workaround available.",
                            "p3_normal",
                            "Minor bug or general question."))
                    .build(),
                "urgency",
                ScoreQuestion.builder()
                    .instructions(
                        ScoreQuestionInstructions.of(
                            "Rate the urgency of immediate escalation."))
                    .criteria(
                        List.of(
                            "Routine inquiry, standard SLA.",
                            "Time-sensitive issue needing same-day follow-up.",
                            "Immediate escalation required for active production impact."))
                    .build()))
        .build();
CreateDecisionResponse response = client.decisions.create(request);
Map<String, Answer> answers =
    response.createDecisionResponse().flatMap(r -> r.answers()).orElse(Map.of());
for (Map.Entry<String, Answer> entry : answers.entrySet()) {
  Answer answer = entry.getValue();
  if (answer instanceof NoulAnswer noulAnswer) {
    System.out.println(entry.getKey() + ": P(true)=" + noulAnswer.noul().orElse(0.0));
  } else if (answer instanceof ChoiceAnswer choiceAnswer) {
    System.out.println(entry.getKey() + ": choice=" + choiceAnswer.choice().orElse(""));
  } else if (answer instanceof ScoreAnswer scoreAnswer) {
    System.out.println(entry.getKey() + ": score=" + scoreAnswer.score().orElse(0.0));
  }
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
    gaos_decisions "google.golang.org/genai/interactions/models/decisions"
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

    req := operations.CreateDecisionRequest{
        Body: gaos_decisions.CreateDecisionRequest{
            Model: "gemini-decision-1",
            Input: gaos_decisions.NewInput("Customer message: Production API requests have been failing with 503 errors for the past 20 minutes, blocking all checkout traffic!"),
            Questions: map[string]gaos_decisions.Question{
                "is_outage": gaos_decisions.NewQuestion(gaos_decisions.NoulQuestion{
                    Instructions: gaos_decisions.NewNoulQuestionInstructions("Determine whether the customer is reporting an active production outage."),
                }),
                "priority": gaos_decisions.NewQuestion(gaos_decisions.ChoiceQuestion{
                    Instructions: gaos_decisions.NewChoiceQuestionInstructions("Select the incident priority level."),
                    Criteria: map[string]string{
                        "p1_critical": "Production outage blocking core business traffic.",
                        "p2_high":     "Major feature degraded with a workaround available.",
                        "p3_normal":   "Minor bug or general question.",
                    },
                }),
                "urgency": gaos_decisions.NewQuestion(gaos_decisions.ScoreQuestion{
                    Instructions: gaos_decisions.NewScoreQuestionInstructions("Rate the urgency of immediate escalation."),
                    Criteria: []string{
                        "Routine inquiry, standard SLA.",
                        "Time-sensitive issue needing same-day follow-up.",
                        "Immediate escalation required for active production impact.",
                    },
                }),
            },
        },
    }

    res, err := client.Decisions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.CreateDecisionResponse != nil {
        for questionID, answer := range res.CreateDecisionResponse.Answers {
            if answer.NoulAnswer != nil {
                fmt.Printf("%s: P(true)=%v\n", questionID, answer.NoulAnswer.GetNoul())
            } else if answer.ChoiceAnswer != nil {
                fmt.Printf("%s: choice=%s\n", questionID, answer.ChoiceAnswer.GetChoice())
            } else if answer.ScoreAnswer != nil {
                fmt.Printf("%s: score=%v\n", questionID, answer.ScoreAnswer.GetScore())
            }
        }
    }
}
```

:::

:::


## 响应  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `answers` | `object` | 否 | 仅输出。决策答案，以 `questions` 中的问题标识符为键。 |
| `usage` | `Usage` | 否 | 仅输出。此决策评估请求的 token 用量统计。 |
| `usage.total_input_tokens` | `integer` | 否 | 提示（上下文）中的 token 数。 |
| `usage.initial_input_tokens` | `integer` | 否 | 此交互第一回合使用的输入 token 数。 |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输入 token 用量明细。 |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | 与 token 数关联的模态。可选值： `text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数。 |
| `usage.total_cached_tokens` | `integer` | 否 | 提示中缓存部分（缓存内容）的 token 数。 |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的缓存 token 用量明细。 |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | 与 token 数关联的模态。可选值： `text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数。 |
| `usage.total_output_tokens` | `integer` | 否 | 所有生成响应的 token 总数。 |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的输出 token 用量明细。 |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | 与 token 数关联的模态。可选值： `text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数。 |
| `usage.total_tool_use_tokens` | `integer` | 否 | 工具使用提示中的 token 数。 |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | 按模态划分的工具使用 token 用量明细。 |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | 与 token 数关联的模态。可选值： `text`：表示模型应返回文本。`image`：表示模型应返回图像。`audio`：表示模型应返回音频。`video`：表示模型应返回视频。`document`：表示模型应返回文档。 |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | 该模态的 token 数。 |
| `usage.total_thought_tokens` | `integer` | 否 | 思考型模型的思考 token 数。 |
| `usage.total_tokens` | `integer` | 否 | 交互请求的 token 总数（提示 + 响应 + 其他内部 token）。 |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | 接地工具计数。 |
| `usage.grounding_tool_count.type` | `string enum` | 否 | 与计数关联的接地工具类型。可选值： `google_search`：使用 Google 网页搜索和图像搜索进行接地，以及面向企业的网页接地。`google_maps`：使用 Google 地图进行接地。 |
| `usage.grounding_tool_count.count` | `integer` | 否 | 接地工具的计数数量。 |
| `prompt_feedback` | [`PromptFeedback`](/api-reference/decisions/create-decision#Resource:PromptFeedback) | 否 | 仅输出。来自输入内容过滤器的反馈。若设置了 `prompt_feedback.block_reason`，则提示（`input` 和问题文本）已被输入策略拦截，未评估任何决策，且 `answers` 为空。 |


**响应示例** 


:::tabs

@tab 是或否（noul）

```json
{
  "answers": {
    "needs_billing_refund": {
      "type": "noul",
      "confidence": 0.97,
      "noul": 0.97
    }
  },
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 152
      }
    ],
    "total_input_tokens": 152,
    "total_output_tokens": 0,
    "total_tokens": 152
  }
}
```

@tab 选择一个选项（choice）

```json
{
  "answers": {
    "ticket_route": {
      "type": "choice",
      "choice": "technical_support",
      "confidence": 0.95,
      "probabilities": {
        "account_access": 0.02,
        "billing": 0.03,
        "technical_support": 0.95
      }
    }
  }
}
```

@tab 按量表评分（score）

```json
{
  "answers": {
    "clarity": {
      "type": "score",
      "confidence": 0.82,
      "legend": {
        "0": "Unclear, confusing, or missing key details.",
        "1": "Partially clear, but leaves important questions unanswered.",
        "2": "Clear, concise, and gives concrete details and timeline."
      },
      "probabilities": {
        "0": 0.02,
        "1": 0.16,
        "2": 0.82
      },
      "score": 1.8
    }
  }
}
```

@tab 多个问题

```json
{
  "answers": {
    "is_outage": {
      "type": "noul",
      "confidence": 0.98,
      "noul": 0.98
    },
    "priority": {
      "type": "choice",
      "choice": "p1_critical",
      "confidence": 0.93,
      "probabilities": {
        "p1_critical": 0.93,
        "p2_high": 0.06,
        "p3_normal": 0.01
      }
    },
    "urgency": {
      "type": "score",
      "confidence": 0.91,
      "legend": {
        "0": "Routine inquiry, standard SLA.",
        "1": "Time-sensitive issue needing same-day follow-up.",
        "2": "Immediate escalation required for active production impact."
      },
      "probabilities": {
        "0": 0.01,
        "1": 0.08,
        "2": 0.91
      },
      "score": 1.9
    }
  }
}
```

:::


## 数据模型  

### PromptFeedback  

来自输入内容过滤器的反馈。

**属性：**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `block_reason` | `string enum` | 否 | 可选。若设置，表示输入已被拦截，不返回任何答案。可选值： `safety`：提示因安全原因被拦截。`other`：提示因未知原因被拦截。`blocklist`：提示因术语阻止列表中的词条被拦截。`prohibited_content`：提示因禁止的内容被拦截。`image_safety`：提示因不安全的图像内容被拦截。 |
| `block_reason_message` | `string` | 否 | 可选。详细说明拦截原因的可选消息。 |
