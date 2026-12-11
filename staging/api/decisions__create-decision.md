---
title: 创建决策
description: 
updated: 2026-12-11
---

:::note
This API is in Beta. Endpoints are under `/v1beta/`.
:::


`POST` `https://generativelanguage.googleapis.com/v1beta/decisions`

Evaluates a batch of structured decision questions against a shared input.

Each question is answered independently, and the response contains one calibrated answer per question, keyed by the question IDs from the request.


## Request Body  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | The name of the `Model` used for evaluating the decisions. |
| `input` | `DecisionInputContent` or `DecisionInputContent array` or `string` | 是 | Shared input prefix evaluated once across all decision questions. **Possible Types:** |
| `input.type` | `object` | 是 | 值：`audio`；值：`document`；值：`image`；值：`text`；值：`video` |
| `input.data` | `string` | 否 | The audio content.；The document content.；The image content.；The video content. |
| `input.uri` | `string` | 否 | The URI of the audio.；The URI of the document.；The URI of the image.；The URI of the video. |
| `input.channels` | `integer` | 否 | The number of audio channels. |
| `input.sample_rate` | `integer` | 否 | The sample rate of the audio. |
| `input.processing` | `AudioMediaProcessing` or `string enum` | 否 | How the model processes this audio for understanding. **Possible Types:**；How the model processes this document for understanding. **Possible Types:**；How the model processes this video for understanding. **Possible Types:** |
| `input.processing.type` | `object` | 是 | 值：`static` |
| `input.processing.start_offset` | `string` | 否 | Optional. Segment start time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative.；Optional. Segment start time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative. |
| `input.processing.end_offset` | `string` | 否 | Optional. Segment end time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be positive and greater than `start_offset` if `start_offset` is set.；Optional. Segment end time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be non-negative and greater than `start_offset` if `start_offset` is set. |
| `input.mime_type` | `string enum` | 否 | The mime type of the audio. 可选值： `audio/wav`: WAV audio format `audio/mp3`: MP3 audio format `audio/aiff`: AIFF audio format `audio/aac`: AAC audio format `audio/ogg`: OGG audio format `audio/flac`: FLAC audio format `audio/mpeg`: MPEG audio format `audio/m4a`: M4A audio format `audio/l16`: L16 audio format `audio/opus`: OPUS audio format `audio/alaw`: ALAW audio format `audio/mulaw`: MULAW audio format `audio/webm`: WEBM audio format；The mime type of the document. 可选值： `application/pdf`: PDF document format `text/csv`: CSV document format `application/vnd.openxmlformats-officedocument.presentationml.presentation`: PPTX presentation format `application/vnd.ms-powerpoint`: PPT presentation format `application/vnd.oasis.opendocument.presentation`: ODP presentation format `application/vnd.openxmlformats-officedocument.wordprocessingml.document`: DOCX document format `application/msword`: DOC document format `application/vnd.openxmlformats-officedocument.wordprocessingml.template`: DOTX document template format `application/vnd.oasis.opendocument.text`: ODT document format `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`: XLSX spreadsheet format `application/vnd.ms-excel`: XLS spreadsheet format `application/vnd.oasis.opendocument.spreadsheet`: ODS spreadsheet format；The mime type of the image. 可选值： `image/png`: PNG image format `image/jpeg`: JPEG image format `image/webp`: WebP image format `image/heic`: HEIC image format `image/heif`: HEIF image format `image/gif`: GIF image format `image/bmp`: BMP image format `image/tiff`: TIFF image format；The mime type of the video. 可选值： `video/mp4`: MP4 video format `video/mpeg`: MPEG video format `video/mpg`: MPG video format `video/mov`: MOV video format `video/avi`: AVI video format `video/x-flv`: FLV video format `video/webm`: WebM video format `video/wmv`: WMV video format `video/3gpp`: 3GPP video format |
| `input.resolution` | `MediaResolution` | 否 | The resolution of the media. Applicable when PAGE_IMAGE is selected in content_layers. 可选值： `low`: Low resolution. `medium`: Medium resolution. `high`: High resolution. `ultra_high`: Ultra high resolution.；The resolution of the media. 可选值： `low`: Low resolution. `medium`: Medium resolution. `high`: High resolution. `ultra_high`: Ultra high resolution. |
| `input.processing.page_options` | `PageProcessingOptions` | 否 | Options for paginated documents. Only valid for paginated document MIME types (e.g. PDF, Office documents, and presentations). |
| `input.processing.page_options.start_page` | `integer` | 否 | Optional. 1-indexed start page, inclusive. |
| `input.processing.page_options.end_page` | `integer` | 否 | Optional. 1-indexed end page, inclusive. Must be >= `start_page` if `start_page` is set. |
| `input.processing.page_options.content_layers` | `string enum array` | 否 | Optional. Content layers to extract from a paginated document. 可选值： `page_image`: A rendered image of the page. `page_text`: The text of the page. |
| `input.processing.spreadsheet_options` | `SpreadsheetProcessingOptions` | 否 | Options for spreadsheets. Only valid for spreadsheet MIME types (.xlsx, .xls, .ods). |
| `input.processing.spreadsheet_options.visible_cells` | `string` | 否 | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |
| `input.processing.spreadsheet_options.sheet_index` | `integer` | 否 | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `input.processing.spreadsheet_options.content_layers` | `string enum array` | 否 | Optional. Content layers to extract from a spreadsheet. 可选值： `visual`: A rendered image of the sheet. `data`: Cell values, merges, and formats. `formulas`: Formula expressions and their computed results. |
| `input.text` | `string` | 是 | The text content. |
| `input.annotations` | `Annotation array` | 否 | Citation information for model-generated content. **Possible Types:** |
| `input.annotations.type` | `object` | 是 | 值：`file_citation`；值：`place_citation`；值：`speech_metadata`；值：`url_citation`；值：`word_info` |
| `input.annotations.document_uri` | `string` | 否 | The URI of the file. |
| `input.annotations.file_name` | `string` | 否 | The name of the file. |
| `input.annotations.source` | `string` | 否 | Source attributed for a portion of the text. |
| `input.annotations.custom_metadata` | `object` | 否 | User provided metadata about the retrieved context. |
| `input.annotations.page_number` | `integer` | 否 | Page number of the cited document, if applicable. |
| `input.annotations.media_id` | `string` | 否 | Media ID in-case of image citations, if applicable. |
| `input.annotations.start_index` | `integer` | 否 | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `input.annotations.end_index` | `integer` | 否 | End of the attributed segment, exclusive. |
| `input.annotations.place_id` | `string` | 否 | The ID of the place, in `places/{place_id}` format. |
| `input.annotations.name` | `string` | 否 | Title of the place. |
| `input.annotations.url` | `string` | 否 | URI reference of the place.；The URL. |
| `input.annotations.review_snippets` | `ReviewSnippet array` | 否 | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `input.annotations.review_snippets.title` | `string` | 否 | Title of the review. |
| `input.annotations.review_snippets.url` | `string` | 否 | A link that corresponds to the user review on Google Maps. |
| `input.annotations.review_snippets.review_id` | `string` | 否 | The ID of the review snippet. |
| `input.annotations.speaker` | `string` | 否 | The speaker to associate with this turn.；Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `input.annotations.style` | `string` | 否 | Style instruction for the speech synthesis. |
| `input.annotations.title` | `string` | 否 | The title of the URL. |
| `input.annotations.text` | `string` | 否 | The transcribed word. |
| `input.annotations.start_offset` | `string` | 否 | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `input.annotations.end_offset` | `string` | 否 | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `input.processing.fps` | `number` | 否 | Optional. Video frame-rate sampling density. |
| `input.processing.content_layers` | `string enum array` | 否 | Optional. Content layers to extract from the video. 可选值： `frames`: Frames of the video. `audio`: Audio of the video. `transcript`: Transcript of the audio track. |
| `input.name` | `string` | 否 | A user-defined name for this content block. Can be referenced by the model in the final response. |
| `questions` | `object` | 是 | The decision questions to evaluate, keyed by caller-defined unique question identifiers (at least 1 question). |


**Example request** 


:::tabs

@tab Yes or no (noul)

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

@tab Pick one option (choice)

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

@tab Rate on a scale (score)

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

@tab Multiple questions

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


## Response  


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `answers` | `object` | 否 | Output only. Decision answers keyed by the question identifiers from `questions`. |
| `usage` | `Usage` | 否 | Output only. Token usage statistics for this decision evaluation request. |
| `usage.total_input_tokens` | `integer` | 否 | Number of tokens in the prompt (context). |
| `usage.initial_input_tokens` | `integer` | 否 | Number of input tokens used in the first turn of this interaction. |
| `usage.input_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of input token usage by modality. |
| `usage.input_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.input_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_cached_tokens` | `integer` | 否 | Number of tokens in the cached part of the prompt (the cached content). |
| `usage.cached_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of cached token usage by modality. |
| `usage.cached_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.cached_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_output_tokens` | `integer` | 否 | Total number of tokens across all the generated responses. |
| `usage.output_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of output token usage by modality. |
| `usage.output_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.output_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_tool_use_tokens` | `integer` | 否 | Number of tokens present in tool-use prompt(s). |
| `usage.tool_use_tokens_by_modality` | `ModalityTokens array` | 否 | A breakdown of tool-use token usage by modality. |
| `usage.tool_use_tokens_by_modality.modality` | `ResponseModality` | 否 | The modality associated with the token count. 可选值： `text`: Indicates the model should return text. `image`: Indicates the model should return images. `audio`: Indicates the model should return audio. `video`: Indicates the model should return video. `document`: Indicates the model should return documents. |
| `usage.tool_use_tokens_by_modality.tokens` | `integer` | 否 | Number of tokens for the modality. |
| `usage.total_thought_tokens` | `integer` | 否 | Number of tokens of thoughts for thinking models. |
| `usage.total_tokens` | `integer` | 否 | Total token count for the interaction request (prompt + responses + other internal tokens). |
| `usage.grounding_tool_count` | `GroundingToolCount array` | 否 | Grounding tool count. |
| `usage.grounding_tool_count.type` | `string enum` | 否 | The grounding tool type associated with the count. 可选值： `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise. `google_maps`: Grounding with Google Maps. |
| `usage.grounding_tool_count.count` | `integer` | 否 | The number of grounding tool counts. |
| `prompt_feedback` | [`PromptFeedback`](/api-reference/decisions/create-decision#Resource:PromptFeedback) | 否 | Output only. Feedback from input content filters. If `prompt_feedback.block_reason` is set, the prompt (`input` and question text) was blocked by the input policy, no decisions were evaluated, and `answers` is empty. |


**Example response** 


:::tabs

@tab Yes or no (noul)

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

@tab Pick one option (choice)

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

@tab Rate on a scale (score)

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

@tab Multiple questions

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


## Data Models  

### PromptFeedback  

Feedback from input content filters.

**Properties:**


| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `block_reason` | `string enum` | 否 | Optional. If set, the input was blocked and no answers are returned. 可选值： `safety`: Prompt was blocked due to safety reasons. `other`: Prompt was blocked due to unknown reasons. `blocklist`: Prompt was blocked due to terms from the terminology blocklist. `prohibited_content`: Prompt was blocked due to prohibited content. `image_safety`: Prompt was blocked due to unsafe image content. |
| `block_reason_message` | `string` | 否 | Optional. Optional message detailing the reason for blocking. |
