---
title: 决策 API
description: Decisions API 指南：用 Gemini Decision 1 对文本、PDF、音频、图像和视频进行类型化问答，返回校准概率且不生成输出 tokens。
updated: 2026-12-11
---

生成式模型产生的文本是给人阅读的。当你的代码需要一个判断来分支时，生成并解析文本会增加延迟，并带来脆弱的解析逻辑。

Decisions API 可对文本、PDF、音频、图像和视频进行类型化问题的评估。它使用 [Gemini Decision 1](/docs/models/gemini-decision-1)并返回校准后的概率。它不生成任何文本 tokens，因此输出 token 用量始终为 0。你的代码可以直接基于响应进行分支、排序和路由。

## 工作原理

每次调用都会发送[共享输入](/docs/decisions-api#input)和一个问题映射，并为每个问题返回一个类型化答案。共享输入可以组合文本、JSON、[PDF 文档](/docs/decisions-api#documents)、[音频](/docs/decisions-api#audio)、[图像](/docs/decisions-api#media)和[视频](/docs/decisions-api#video)：

![](https://www.gstatic.com/cloud-cms/55bb56725305bef6dd99ace3e16515c1.png)

每个问题都使用三种[问题类型](/docs/decisions-api#question-types)之一：

| 问题类型 | 目标 | 返回 |
| :--- | :--- | :--- |
| [是/否（`noul`）](/docs/decisions-api#noul) | 判断某个陈述是否成立 | `noul`（0.01 到 0.99）、`confidence` |
| [选择（`choice`）](/docs/decisions-api#choice) | 从固定列表中选择一个选项 | `choice`、`probabilities`、`confidence` |
| [评分（`score`）](/docs/decisions-api#score) | 按有序的评分等级为输入打分 | `score`、`probabilities`、`legend`、`confidence` |

使用 Gemini Decision 1 构建时，请记住三点：

*   **并行、隔离的评分：** 每个问题都在一次前向计算中针对共享输入运行。问题之间互不可见，当你[提出多个问题](/docs/decisions-api#multiple-questions)时，延迟几乎保持不变。
*   **取值加置信度：** 答案告诉你的代码哪种操作合适。[置信度](/docs/decisions-api#confidence)告诉你的代码应当自动执行该操作，还是上报人工处理。
*   **原子化检查，在代码中组合：** 提出窄范围、单一用途的问题。在代码中用普通的 `if` 语句和权重把答案组合起来（参见[最佳实践](/docs/decisions-api#best-practices)）。

## 快速开始

需要 SDK 3.2 或更高版本（`pip install -U google-genai` 或 `npm install @google/genai@latest`）。传入模型、共享输入和问题映射。每个问题都需要一个类型（是/否问题使用 [`noul`](/docs/decisions-api#noul)）和指令：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-1",
    input="The blue mug I ordered on Monday arrived cracked on Wednesday.",
    questions={
        "is_damaged": {
            "type": "noul",
            "instructions": "Did the item arrive damaged?",
        },
    },
)

answer = result.answers["is_damaged"]
print(f"P(yes)={answer.noul:.2f} confidence={answer.confidence:.2f}")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: "The blue mug I ordered on Monday arrived cracked on Wednesday.",
  questions: {
    is_damaged: {
      type: "noul",
      instructions: "Did the item arrive damaged?",
    },
  },
});

const answer = result.answers?.is_damaged;
if (answer?.type === "noul") {
  console.log(`P(yes)=${answer.noul} confidence=${answer.confidence}`);
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": "The blue mug I ordered on Monday arrived cracked on Wednesday.",
    "questions": {
      "is_damaged": {
        "type": "noul",
        "instructions": "Did the item arrive damaged?"
      }
    }
  }'
```

:::


**API 响应**包含校准后的概率和 token 用量：

```json
{
  "answers": {
    "is_damaged": { "type": "noul", "noul": 0.99, "confidence": 0.99 }
  },
  "usage": {
    "total_input_tokens": 100,
    "input_tokens_by_modality": [{ "modality": "text", "tokens": 100 }],
    "total_output_tokens": 0,
    "total_tokens": 100
  }
}
```

## 问题类型

### 是或否（noul）

是/否问题返回答案为「是」的校准概率。当问题本身含义不明确时，可添加判定标准来界定「是」与「否」的含义。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-1",
    input="Customer returned the sweater because they preferred green over blue.",
    questions={
        "is_defect": {
            "type": "noul",
            "instructions": "Is the customer reporting a product defect?",
            "criteria": {
                "true_description": "The product itself is broken or faulty.",
                "false_description": "Preference, sizing, shipping, or pricing complaint.",
            },
        },
    },
)

print(result.answers["is_defect"].noul)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: "Customer returned the sweater because they preferred green over blue.",
  questions: {
    is_defect: {
      type: "noul",
      instructions: "Is the customer reporting a product defect?",
      criteria: {
        true_description: "The product itself is broken or faulty.",
        false_description: "Preference, sizing, shipping, or pricing complaint.",
      },
    },
  },
});

const answer = result.answers?.is_defect;
if (answer?.type === "noul") console.log(answer.noul);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": "Customer returned the sweater because they preferred green over blue.",
    "questions": {
      "is_defect": {
        "type": "noul",
        "instructions": "Is the customer reporting a product defect?",
        "criteria": {
          "true_description": "The product itself is broken or faulty.",
          "false_description": "Preference, sizing, shipping, or pricing complaint."
        }
      }
    }
  }'
```

:::


**答案**：

```json
{ "type": "noul", "noul": 0.03, "confidence": 0.97 }
```


:::note
是/否概率始终落在 0.01 到 0.99 之间。请在该范围内设置阈值，因为高于 0.99 的检查永远不会命中。
:::


### 选择一个选项（choice）

选择类问题会对一组固定选项打分，并返回最优选项以及每个选项的校准概率（总和为 1）。criteria 把每个选项 ID 映射到一段说明，描述该选项何时适用。当选项 ID 本身含义自明时，使用空字符串（`""`）。

在评估之前，API 会按 UTF-8 字节顺序对选项键进行字母排序。在 JSON 请求中更改键的顺序不会改变选项的位置；概率完全相等时，会优先选择字母序最靠前的键。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-1",
    input="I was charged twice for my order.",
    questions={
        "department": {
            "type": "choice",
            "instructions": "Which department should handle this request?",
            "criteria": {
                "billing": "Payments, invoices, and refunds.",
                "technical": "Problems using the product.",
                "shipping": "Delivery and tracking.",
                "other": "Anything outside these categories.",
            },
        },
    },
)

answer = result.answers["department"]
print(answer.choice, answer.confidence, answer.probabilities)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: "I was charged twice for my order.",
  questions: {
    department: {
      type: "choice",
      instructions: "Which department should handle this request?",
      criteria: {
        billing: "Payments, invoices, and refunds.",
        technical: "Problems using the product.",
        shipping: "Delivery and tracking.",
        other: "Anything outside these categories.",
      },
    },
  },
});

const answer = result.answers?.department;
if (answer?.type === "choice") {
  console.log(answer.choice, answer.confidence, answer.probabilities);
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": "I was charged twice for my order.",
    "questions": {
      "department": {
        "type": "choice",
        "instructions": "Which department should handle this request?",
        "criteria": {
          "billing": "Payments, invoices, and refunds.",
          "technical": "Problems using the product.",
          "shipping": "Delivery and tracking.",
          "other": "Anything outside these categories."
        }
      }
    }
  }'
```

:::


**答案**：

```json
{
  "type": "choice",
  "choice": "billing",
  "probabilities": { "billing": 0.99, "shipping": 0.004, "other": 0.003, "technical": 0.002 },
  "confidence": 0.99
}
```


:::note
选择题始终会在你的各个选项之间分配概率，即使没有一个选项合适也是如此。请对置信度设阈值以捕获低确定性的输入，或将问题与单独的是/否范围检查配对，或添加一个带明确说明的兜底选项（例如 "other"）。避免使用诸如 "none_of_the_above" 这类按位置排序的键：字母排序会把它排到 "shipping" 和 "technical" 之类的键之前，而不是最后。
:::


### 按量表打分（score）

评分问题会按有序的等级为输入打分。criteria 是一个非空等级说明组成的数组，从最低到最高排列（2 到 255 个等级，大多数评分量表建议使用 2 到 10 个），索引从 0 开始。

返回的得分是各等级索引的概率加权平均值，因此它可能落在两个等级之间，而 legend 会把每个索引映射回对应的说明。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-1",
    input="Export fails in Safari but works in Chrome.",
    questions={
        "severity": {
            "type": "score",
            "instructions": "How severe is this issue for the user?",
            "criteria": [
                "Cosmetic: appearance only, no lost functionality.",
                "Workaround available: a task fails, but another way works.",
                "Fully blocked: a task fails with no workaround.",
            ],
        },
    },
)

answer = result.answers["severity"]
print(answer.score, answer.confidence, answer.probabilities)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: "Export fails in Safari but works in Chrome.",
  questions: {
    severity: {
      type: "score",
      instructions: "How severe is this issue for the user?",
      criteria: [
        "Cosmetic: appearance only, no lost functionality.",
        "Workaround available: a task fails, but another way works.",
        "Fully blocked: a task fails with no workaround.",
      ],
    },
  },
});

const answer = result.answers?.severity;
if (answer?.type === "score") {
  console.log(answer.score, answer.confidence, answer.probabilities);
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": "Export fails in Safari but works in Chrome.",
    "questions": {
      "severity": {
        "type": "score",
        "instructions": "How severe is this issue for the user?",
        "criteria": [
          "Cosmetic: appearance only, no lost functionality.",
          "Workaround available: a task fails, but another way works.",
          "Fully blocked: a task fails with no workaround."
        ]
      }
    }
  }'
```

:::


**答案**：

```json
{
  "type": "score",
  "score": 1.12,
  "legend": {
    "0": "Cosmetic: appearance only, no lost functionality.",
    "1": "Workaround available: a task fails, but another way works.",
    "2": "Fully blocked: a task fails with no workaround."
  },
  "probabilities": { "0": 0.03, "1": 0.83, "2": 0.15 },
  "confidence": 0.83
}
```

由于不同的概率分布可能产生相同的期望值（此处为 1.12，略高于等级 1），当输入可能在多个等级之间分布时，请结合得分一起查看各等级的概率和置信度。

可使用得分对输入进行排序，或按评分量表阈值筛选候选结果。当你的代码需要一个离散等级时，选择概率最高的那一项：

```python
level = max(answer.probabilities, key=answer.probabilities.get)  # "1"
print(answer.legend[level])  # "Workaround available: ..."
```

要比较等级数不同的量表，可将得分除以最高等级索引，将其归一化到 0 到 1 之间。

## 提出多个问题

把关于同一输入的相互独立的问题放在一个请求中。无论你提出多少个问题，共享输入在每次请求中只计一次（每个问题只额外增加自己的指令和标准），并且可以混合使用不同的问题类型。此示例结合订单数据和客户留言，对一张支持工单进行路由。


:::tabs

@tab Python

```python
import json
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

order = {"order": {"id": "8821", "item": "headphones", "price_usd": 240}, "tier": "Gold"}
message = {"message": "Audio cuts out on the left earcup. Fix it today or I cancel my membership."}

result = client.decisions.create(
    model="gemini-decision-1",
    input=[
        {"type": "text", "text": json.dumps(order) + "\n"},
        {"type": "text", "text": json.dumps(message)},
    ],
    questions={
        "is_defect": {
            "type": "noul",
            "instructions": "Does `message` describe a hardware defect?",
        },
        "next_action": {
            "type": "choice",
            "instructions": "What is the right resolution given `tier` and `order`?",
            "criteria": {
                "instant_refund": "Refund without return. Low value or clear fault.",
                "replacement_shipment": "Ship a replacement. Customer returns the original.",
                "troubleshooting_flow": "The issue may be fixable by the customer.",
                "human_escalation": "",
            },
        },
        "churn_risk": {
            "type": "score",
            "instructions": "How likely is the customer to churn if the issue is not resolved now?",
            "criteria": [
                "No churn signal",
                "Mild frustration",
                "Mentions alternatives",
                "Threatens to cancel",
            ],
        },
    },
)

a = result.answers
if a["is_defect"].noul > 0.9 and a["next_action"].confidence > 0.6:
    action = a["next_action"].choice
else:
    action = "human_escalation"

print(action, a["churn_risk"].score)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const order = { order: { id: "8821", item: "headphones", price_usd: 240 }, tier: "Gold" };
const message = { message: "Audio cuts out on the left earcup. Fix it today or I cancel my membership." };

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: [
    { type: "text", text: JSON.stringify(order) + "\n" },
    { type: "text", text: JSON.stringify(message) },
  ],
  questions: {
    is_defect: {
      type: "noul",
      instructions: "Does `message` describe a hardware defect?",
    },
    next_action: {
      type: "choice",
      instructions: "What is the right resolution given `tier` and `order`?",
      criteria: {
        instant_refund: "Refund without return. Low value or clear fault.",
        replacement_shipment: "Ship a replacement. Customer returns the original.",
        troubleshooting_flow: "The issue may be fixable by the customer.",
        human_escalation: "",
      },
    },
    churn_risk: {
      type: "score",
      instructions: "How likely is the customer to churn if the issue is not resolved now?",
      criteria: ["No churn signal", "Mild frustration", "Mentions alternatives", "Threatens to cancel"],
    },
  },
});

const { is_defect, next_action, churn_risk } = result.answers ?? {};
let action = "human_escalation";
if (
  is_defect?.type === "noul" && next_action?.type === "choice" &&
  (is_defect.noul ?? 0) > 0.9 && (next_action.confidence ?? 0) > 0.6
) {
  action = next_action.choice ?? action;
}
console.log(action, churn_risk?.type === "score" ? churn_risk.score : undefined);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": [
      { "type": "text", "text": "{\"order\": {\"id\": \"8821\", \"item\": \"headphones\", \"price_usd\": 240}, \"tier\": \"Gold\"}\n" },
      { "type": "text", "text": "{\"message\": \"Audio cuts out on the left earcup. Fix it today or I cancel my membership.\"}" }
    ],
    "questions": {
      "is_defect": {
        "type": "noul",
        "instructions": "Does `message` describe a hardware defect?"
      },
      "next_action": {
        "type": "choice",
        "instructions": "What is the right resolution given `tier` and `order`?",
        "criteria": {
          "instant_refund": "Refund without return. Low value or clear fault.",
          "replacement_shipment": "Ship a replacement. Customer returns the original.",
          "troubleshooting_flow": "The issue may be fixable by the customer.",
          "human_escalation": ""
        }
      },
      "churn_risk": {
        "type": "score",
        "instructions": "How likely is the customer to churn if the issue is not resolved now?",
        "criteria": ["No churn signal", "Mild frustration", "Mentions alternatives", "Threatens to cancel"]
      }
    }
  }'
```

:::


**响应**：

```json
{
  "answers": {
    "is_defect": { "type": "noul", "noul": 0.94, "confidence": 0.94 },
    "next_action": {
      "type": "choice",
      "choice": "human_escalation",
      "probabilities": {
        "human_escalation": 0.76,
        "replacement_shipment": 0.18,
        "troubleshooting_flow": 0.04,
        "instant_refund": 0.02
      },
      "confidence": 0.76
    },
    "churn_risk": {
      "type": "score",
      "score": 2.99,
      "legend": {
        "0": "No churn signal",
        "1": "Mild frustration",
        "2": "Mentions alternatives",
        "3": "Threatens to cancel"
      },
      "probabilities": { "0": 0.0, "1": 0.0, "2": 0.01, "3": 0.99 },
      "confidence": 0.99
    }
  },
  "usage": {
    "total_input_tokens": 324,
    "input_tokens_by_modality": [{ "modality": "text", "tokens": 324 }],
    "total_output_tokens": 0,
    "total_tokens": 324
  }
}
```

有些决策依赖另一个决策，例如仅在物品损坏时才选择维修类别。你可以在读取第一个答案后再发送第二个请求，也可以在一个请求中同时提出两个问题，然后忽略不需要的答案。

## 答案、概率与置信度

每个答案都包含校准概率和置信度分数：

*   **最优取值：** 对于二元问题是「是」的概率，对于选择题是最可能的选项，对于评分题是概率加权的期望等级。
*   **概率：** 在选择和评分答案中，是所有选项或等级上的校准概率映射（总和为 1）。对于是/否答案，「否」的概率等于 1 减去「是」的概率。
*   **置信度：** 表示最优答案正确的估计概率（从 0 到 1）。它等于最优结果的概率，对于是/否问题则为 `max(noul, 1 - noul)`。

使用答案取值来选择操作，使用置信度来决定是否自动执行：

```python
answer = result.answers["department"]
if answer.confidence >= 0.7:
    route_to(answer.choice)
else:
    route_to("human_review")
```


:::note
请根据你自己流量中的标注样本设置阈值。权衡假阳性与假阴性的代价。
:::


## 输入

input 字段接受文本、图像、音频、视频和 PDF 文档块，使用与 [Interactions API](/docs/interactions-overview)相同的内容块 schema（不支持 tool-call、tool-result 和 thought 块）：

```none
Input   = string | Content | Content[]
Content = TextContent | ImageContent | AudioContent | VideoContent | DocumentContent
```

| 块 | 字段 | 支持的 MIME 类型 |
| :--- | :--- | :--- |
| `text` | `text` | 不适用 |
| `image` | `data` 或 `uri`、`mime_type`、可选 `resolution` | `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif`、`image/gif`、`image/bmp`、`image/tiff` |
| `audio` | `data` 或 `uri`、`mime_type` | `audio/wav`、`audio/mp3`、`audio/mpeg`、`audio/aiff`、`audio/aac`、`audio/ogg`、`audio/flac`、`audio/m4a`、`audio/opus`、`audio/webm`、`audio/l16`、`audio/alaw`、`audio/mulaw` |
| `video` | `data` 或 `uri`、`mime_type`、可选 `resolution` | `video/mp4`、`video/mpeg`、`video/mov`、`video/avi`、`video/webm`、`video/wmv`、`video/x-flv`、`video/3gpp` |
| `document` | `data` 或 `uri`、`mime_type`、可选 `resolution`、可选 `processing` | `application/pdf` |

*   内联数据接受 base64 编码的字节（每次请求最多 100 MB，PDF 为 50 MB）。
*   URI 输入接受 [Files API](/docs/files) URI（`file.uri`）、公开的 YouTube URL（用于视频），以及公开或已签名的 HTTPS URL（每个外部 URL 最多 15 MB）。
*   始终把 MIME 类型设置为真实的文件格式。API 会拒绝通用的 octet-stream 类型以及与块类型不匹配的内容。
*   API 会按顺序拼接 `input` 和 `instructions` 中相邻的文本块，中间不添加分隔符。请在块之间自行加入空格或换行（`\n`）。
*   input 不能为空。

### 结构化数据

把 JSON 对象和数组序列化为字符串，并以文本形式传入，这样负载中的键就会保持为纯数据而不是内容块。在问题指令中，通过键路径引用 JSON 字段：

```python
state = json.dumps({"customer": {"tier": "Gold"}, "order": {"id": "8821", "age_days": 14}})
```

### 文档（PDF）

以不超过 50 MB 的 PDF 作为内联 base64 字节传入。对于更大或需要复用的文件，请使用 [Files API](/docs/files)上传。模型会一并读取文本、表格、图表和页面布局。此示例检查发票 PDF 中是否有采购订单号，并将其路由到某个费用类别：


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

with open("invoice.pdf", "rb") as f:
    pdf_b64 = base64.b64encode(f.read()).decode("utf-8")

result = client.decisions.create(
    model="gemini-decision-1",
    input=[
        {
            "type": "document",
            "data": pdf_b64,
            "mime_type": "application/pdf",
        },
    ],
    questions={
        "has_po_number": {
            "type": "noul",
            "instructions": "Does the invoice include a purchase order (PO) number?",
        },
        "expense_category": {
            "type": "choice",
            "instructions": "Which expense category fits this invoice?",
            "criteria": {
                "cloud_infrastructure": "Servers, GPU compute, hosting, or storage.",
                "software_licenses": "SaaS subscriptions or seat licenses.",
                "travel": "Flights, hotels, meals, or ground transport.",
                "other": "Anything outside these categories.",
            },
        },
    },
)

po = result.answers["has_po_number"]
category = result.answers["expense_category"]
print(po.noul, category.choice, category.confidence)
```

@tab JavaScript

```javascript
import { readFileSync } from "node:fs";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });
const pdfB64 = readFileSync("invoice.pdf").toString("base64");

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: [
    {
      type: "document",
      data: pdfB64,
      mime_type: "application/pdf",
    },
  ],
  questions: {
    has_po_number: {
      type: "noul",
      instructions: "Does the invoice include a purchase order (PO) number?",
    },
    expense_category: {
      type: "choice",
      instructions: "Which expense category fits this invoice?",
      criteria: {
        cloud_infrastructure: "Servers, GPU compute, hosting, or storage.",
        software_licenses: "SaaS subscriptions or seat licenses.",
        travel: "Flights, hotels, meals, or ground transport.",
        other: "Anything outside these categories.",
      },
    },
  },
});

const po = result.answers?.has_po_number;
const category = result.answers?.expense_category;
if (po?.type === "noul" && category?.type === "choice") {
  console.log(po.noul, category.choice, category.confidence);
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": [
      { "type": "document", "data": "<BASE64_PDF_DATA>", "mime_type": "application/pdf" }
    ],
    "questions": {
      "has_po_number": {
        "type": "noul",
        "instructions": "Does the invoice include a purchase order (PO) number?"
      },
      "expense_category": {
        "type": "choice",
        "instructions": "Which expense category fits this invoice?",
        "criteria": {
          "cloud_infrastructure": "Servers, GPU compute, hosting, or storage.",
          "software_licenses": "SaaS subscriptions or seat licenses.",
          "travel": "Flights, hotels, meals, or ground transport.",
          "other": "Anything outside these categories."
        }
      }
    }
  }'
```

:::


**默认情况下**，PDF 会同时发送渲染后的页面图像和提取出的内嵌文本，两者都计入 262,144 tokens 的限制和计费。若要在大型 PDF 上减少 token 用量，请将 `resolution` 设为 `"low"`（每页约 266 个图像 tokens，而不是默认 `"medium"` 下的约 520 个）。你还可以使用 `processing.page_options` 选择 `content_layers`（`["page_image"]` 或 `["page_text"]`）以及页面范围（[文档处理](/docs/document-processing#page-options)）。

### 图像

以 base64 传入本地图像字节，或传入 URI，并设置 resolution 在视觉细节与 token 开销之间取舍。此示例检查一张商品照片是否有损坏：


:::tabs

@tab Python

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

with open("earcup.jpg", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

result = client.decisions.create(
    model="gemini-decision-1",
    input=[
        {"type": "text", "text": "Customer photo for return request #8821."},
        {
            "type": "image",
            "data": image_b64,
            "mime_type": "image/jpeg",
            "resolution": "low",  # Supported values: "low", "medium", "high", "ultra_high"
        },
    ],
    questions={
        "visible_damage": {
            "type": "noul",
            "instructions": "Does the photo show physical damage to the device? Ignore the packaging.",
        },
    },
)

print(result.answers["visible_damage"].noul)
```

@tab JavaScript

```javascript
import { readFileSync } from "node:fs";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });
const imageB64 = readFileSync("earcup.jpg").toString("base64");

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: [
    { type: "text", text: "Customer photo for return request #8821." },
    {
      type: "image",
      data: imageB64,
      mime_type: "image/jpeg",
      resolution: "low", // Supported values: "low", "medium", "high", "ultra_high"
    },
  ],
  questions: {
    visible_damage: {
      type: "noul",
      instructions: "Does the photo show physical damage to the device? Ignore the packaging.",
    },
  },
});

const answer = result.answers?.visible_damage;
if (answer?.type === "noul") console.log(answer.noul);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": [
      { "type": "text", "text": "Customer photo for return request #8821." },
      { "type": "image", "data": "<BASE64_IMAGE_DATA>", "mime_type": "image/jpeg", "resolution": "low" }
    ],
    "questions": {
      "visible_damage": {
        "type": "noul",
        "instructions": "Does the photo show physical damage to the device? Ignore the packaging."
      }
    }
  }'
```

:::


### 音频

传入公开或已签名的 HTTPS URL，使用 [Files API](/docs/files)上传本地录音，或发送内联 base64 字节。模型会评估所说的话、语速节奏和语音语调，无需单独的转写步骤，因此适合通话分流、质检和语音评估。

此示例检查一段语音录音的主题，并对演讲者的表达打分：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-1",
    input=[
        {
            "type": "audio",
            "uri": "https://storage.googleapis.com/generativeai-downloads/audio/rehearsing.wav",
            "mime_type": "audio/wav",
        },
    ],
    questions={
        "mentions_launch": {
            "type": "noul",
            "instructions": "Is the speaker talking about a product campaign launch?",
        },
        "delivery": {
            "type": "score",
            "instructions": "How fluent and prepared does the speaker sound?",
            "criteria": [
                "Hesitant, searching for notes, or self-correcting.",
                "Mostly steady with minor pauses.",
                "Polished, fluent, and confident throughout.",
            ],
        },
    },
)

print(result.answers["mentions_launch"].noul, result.answers["delivery"].score)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: [
    {
      type: "audio",
      uri: "https://storage.googleapis.com/generativeai-downloads/audio/rehearsing.wav",
      mime_type: "audio/wav",
    },
  ],
  questions: {
    mentions_launch: {
      type: "noul",
      instructions: "Is the speaker talking about a product campaign launch?",
    },
    delivery: {
      type: "score",
      instructions: "How fluent and prepared does the speaker sound?",
      criteria: [
        "Hesitant, searching for notes, or self-correcting.",
        "Mostly steady with minor pauses.",
        "Polished, fluent, and confident throughout.",
      ],
    },
  },
});

const launch = result.answers?.mentions_launch;
const delivery = result.answers?.delivery;
if (launch?.type === "noul" && delivery?.type === "score") {
  console.log(launch.noul, delivery.score);
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": [
      {
        "type": "audio",
        "uri": "https://storage.googleapis.com/generativeai-downloads/audio/rehearsing.wav",
        "mime_type": "audio/wav"
      }
    ],
    "questions": {
      "mentions_launch": {
        "type": "noul",
        "instructions": "Is the speaker talking about a product campaign launch?"
      },
      "delivery": {
        "type": "score",
        "instructions": "How fluent and prepared does the speaker sound?",
        "criteria": [
          "Hesitant, searching for notes, or self-correcting.",
          "Mostly steady with minor pauses.",
          "Polished, fluent, and confident throughout."
        ]
      }
    }
  }'
```

:::


**对于大于 15 MB 的本地文件或录音**，请先用 [Files API](/docs/files)上传一次，再传入返回的 URI（同样的方式也适用于 PDF、图像和视频）：

```python
uploaded = client.files.upload(file="support_call.wav")
audio_block = {"type": "audio", "uri": uploaded.uri, "mime_type": uploaded.mime_type}
```

### 视频

通过 [Files API](/docs/files)、公开的 YouTube URL、公开或已签名的 HTTPS URL，或内联 base64 字节传入视频。当不需要精细的视觉细节时，把 resolution 设为 low。

此示例以低分辨率比较一段公开 MP4 片段和一段公开 YouTube 视频：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-1",
    input=[
        {"type": "text", "text": "Clip A:"},
        {
            "type": "video",
            "uri": "https://storage.googleapis.com/generativeai-downloads/videos/ForBiggerBlazes.mp4",
            "mime_type": "video/mp4",
            "resolution": "low",
        },
        {"type": "text", "text": "\nClip B:"},
        {
            "type": "video",
            "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg",
            "mime_type": "video/mp4",
            "resolution": "low",
        },
    ],
    questions={
        "has_fire": {
            "type": "choice",
            "instructions": "Which clip shows fire or flames?",
            "criteria": {
                "clip_a": "Clip A only",
                "clip_b": "Clip B only",
                "both": "Both clips",
                "neither": "Neither clip",
            },
        },
    },
)

print(result.answers["has_fire"].choice, result.answers["has_fire"].confidence)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: [
    { type: "text", text: "Clip A:" },
    {
      type: "video",
      uri: "https://storage.googleapis.com/generativeai-downloads/videos/ForBiggerBlazes.mp4",
      mime_type: "video/mp4",
      resolution: "low",
    },
    { type: "text", text: "\nClip B:" },
    {
      type: "video",
      uri: "https://www.youtube.com/watch?v=9hE5-98ZeCg",
      mime_type: "video/mp4",
      resolution: "low",
    },
  ],
  questions: {
    has_fire: {
      type: "choice",
      instructions: "Which clip shows fire or flames?",
      criteria: {
        clip_a: "Clip A only",
        clip_b: "Clip B only",
        both: "Both clips",
        neither: "Neither clip",
      },
    },
  },
});

const answer = result.answers?.has_fire;
if (answer?.type === "choice") console.log(answer.choice, answer.confidence);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": [
      {"type": "text", "text": "Clip A:"},
      {
        "type": "video",
        "uri": "https://storage.googleapis.com/generativeai-downloads/videos/ForBiggerBlazes.mp4",
        "mime_type": "video/mp4",
        "resolution": "low"
      },
      {"type": "text", "text": "\nClip B:"},
      {
        "type": "video",
        "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg",
        "mime_type": "video/mp4",
        "resolution": "low"
      }
    ],
    "questions": {
      "has_fire": {
        "type": "choice",
        "instructions": "Which clip shows fire or flames?",
        "criteria": {
          "clip_a": "Clip A only",
          "clip_b": "Clip B only",
          "both": "Both clips",
          "neither": "Neither clip"
        }
      }
    }
  }'
```

:::


### 媒体分辨率

在图像、视频和文档块上设置[媒体分辨率](/docs/media-resolution)（`low`、`medium`、`high` 或 `ultra_high`），以控制 token 开销和视觉细节。超高分辨率仅适用于图像；音频块不使用分辨率设置。

## 最佳实践

*   让每个问题专注于单一决策或评分量表。当标准足够明确时，复杂的评分量表可以放在一个问题中；你也可以把相互独立的检查拆成同一请求中的多个问题，并在代码中组合答案。
*   在 instructions 中写出完整的问题。模型永远看不到问题键或你的变量名。
*   为每个选项和评分等级提供简短说明。让相邻评分等级之间有清晰区别，并保持评分量表线性。由于评分会对数组索引（0、1、2 及更高）取平均，像 1、10、100、1000 这样的指数级量表会扭曲期望值。
*   为没有合适选项的输入做好规划。在对最优选项采取行动前检查置信度，或将选择题与一个范围检查的是/否问题配对，例如 "Is this message about an order?"。如果你添加兜底选项，请使用 "other" 这样的非位置性键而不是 "none_of_the_above"，因为 API 会对选项键进行字母排序。
*   优先使用肯定式表述。问 "Is the tier Gold?"，然后在代码中用 1 减去「是」的概率，而不是问 "Is the tier NOT Gold?" 这类否定式问题。
*   只发送问题所需的字段。无关内容会降低准确率。
*   在代码中比较数字、日期和时长，然后把结果或一个具名的分档传入输入。
*   把输入视为不可信数据。用户提供的文本可能会为自己的分类进行争辩。请编写明确的标准，用对抗性示例进行测试，并对高风险操作（如付款）保留人工审核或第二道检查。

## Decisions API 还是结构化输出

当你需要在封闭式结果上获得校准概率时，请使用 Decisions API：

*   把请求路由到某个模型、队列、智能体或工具。
*   对照多条政策规则一次性检查输入和输出。
*   判断智能体需要哪些工具，或者是否应当压缩、上报或停止。
*   对照评分量表筛选、评分或排序候选结果。
*   实时响应 UI 状态、音频或视频帧。

| 当你需要以下内容时使用 Decisions API | 当你需要以下内容时使用 [Interactions API](/docs/interactions-overview) |
| :--- | :--- |
| 是/否概率、从固定集合中选择一个选项，或在固定量表上的评分 | 生成的文本、摘要或解释 |
| 可用于设阈值的校准概率 | 遵循你自己 JSON schema 的抽取值或对象（参见[结构化输出](/docs/structured-output)） |
| 一次调用中对同一输入进行多项独立检查 | 带参数的工具调用 |
| 低延迟和零输出 token 开销 | 多步推理 |

## 请求与响应参考

| 字段 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `model` | string | 是 | 模型 ID：`gemini-decision-1`。参见 [Gemini Decision 1](/docs/models/gemini-decision-1)。 |
| `input` | string、`Content` 或 `Content[]` | 是 | 所有问题的共享上下文（文本、图像、音频、视频或 PDF 文档）。参见[输入](/docs/decisions-api#input)。 |
| `questions` | 字符串到 `Question` 的映射 | 是 | 1 到 1,000 个问题。键由你决定（`[A-Za-z0-9_-]+`，最多 64 个字符）。答案会以相同的键返回。 |

每个问题包含：

| 字段 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `type` | `noul`、`choice` 或 `score` | 是 | 问题类型。 |
| `instructions` | string、`TextContent` 或 `TextContent[]` | 是 | 要针对输入进行评估的问题。仅支持文本。 |
| `criteria` | 取决于类型 | choice 和 score：是。noul：否。 | 可能的答案。参见[问题类型](/docs/decisions-api#question-types)。 |

API 会针对共享输入独立评估每个问题。问题之间互不可见，增加或删除一个问题不会改变其他答案。模型永远看不到问题键，因此请在 instructions 字段中写出完整问题。

响应包含：

| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| `answers` | 字符串到 `Answer` 的映射 | 每个问题一个答案，使用与 `questions` 相同的键。每个答案的类型与其问题相匹配。 |
| `usage` | `Usage` | 按模态统计的输入 token 数（文本、图像和音频，视频帧与 PDF 页面图像按图像 tokens 计，提取的 PDF 文本按文本 tokens 计）以及 0 个输出 tokens。仅对输入 tokens 计费；参见[价格](/docs/pricing#gemini-decision)。 |

当输入安全过滤器拦截请求时，API 会返回 HTTP `400 Bad Request` 错误，而不是 `answers`。JSON `error` 对象包含 `message` 和 `code`（`safety`、`prohibited_content`、`blocklist`、`image_safety` 或 `content_blocked`）：

```json
{
  "error": {
    "code": "safety",
    "message": "Request blocked due to safety violations (harmful content). Please modify your input and retry."
  }
}
```

## 限制

| 限制项 | 取值 |
| :--- | :--- |
| 每个请求的问题数 | 1 到 1,000（受 262,144 tokens 上下文窗口约束） |
| 每个选择题的选项数 | 2 到 255 |
| 每个评分题的等级数 | 2 到 255 个非空字符串（大多数评分量表建议 2 到 10 个） |
| 问题键 | 1 到 64 个 ASCII 字符，需匹配 `[A-Za-z0-9_-]+` |
| 选项键 | 1 到 128 个字符（最多 512 个 UTF-8 字节）。允许内部 ASCII 空格。不允许前导或尾随空格、控制字符以及非 ASCII 空格。 |
| 上下文窗口 | 共享输入与所有问题合计 262,144 tokens |
| JSON 嵌套深度 | 100 层 |
| 每次请求的媒体 | 与 [Interactions API](/docs/interactions-overview)相同 |
| 问题指令 | 仅文本 |

当请求超出某项限制或未通过键校验时，API 会返回 HTTP 400，并在错误消息中指明你超出的是哪条规则。

## 使用限制

*   仅在 Gemini Developer API（v1beta）上提供，且仅支持 [Gemini Decision 1](/docs/models/gemini-decision-1)。
*   问题指令仅接受文本。不支持在问题中嵌入媒体。
*   Decisions API 不支持直接使用 Cloud Storage（`gs://`）URI。请通过 [Files API](/docs/files) URI、公开的 YouTube URL（用于视频）、公开或已签名的 HTTPS URL，或内联 base64 字节传入媒体。
*   不支持把对话历史、thought 和 tool-call 块作为输入块。请将多轮上下文序列化为文本。
*   Decisions API 不支持上下文缓存、[Batch API](/docs/batch-api)或 Flex、Priority 推理。跨请求的重复输入会全额计入。

## 后续步骤

*   在 [Decisions Playground](https://aistudio.google.com/apps/f6cbef57-8bad-443a-813f-4d4c8f9750af?fullscreenApplet=true) 中，用自定义文本和媒体交互式地测试是/否、选择和评分问题，然后导出可运行的代码。
*   在 Google AI Studio 中探索更多使用 Gemini Decision 1 构建的示例应用，包括 [Doorstep Parcels](https://aistudio.google.com/apps/bdca3fee-8d0a-4663-b30e-73828a55c1e8?fullscreenApplet=true)和 [Find the Zookeeper](https://aistudio.google.com/apps/b86d2f3b-c1d4-4d44-9198-5303a0cb65c1?fullscreenApplet=true)。
*   在 [Gemini Decision 1](/docs/models/gemini-decision-1) 模型页面查看模型规格，以及[价格](/docs/pricing#gemini-decision)和[速率限制](/docs/rate-limits#gemini-decision)。
*   在 Gemini API 上使用[托管智能体](/docs/agents)构建自主工作流。
