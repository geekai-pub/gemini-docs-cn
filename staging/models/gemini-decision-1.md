---
title: Gemini Decision 1
description: 
updated: 2026-12-11
---

Gemini Decision 1 is a specialized multimodal model built for the
[Decisions API](/docs/decisions-api). It evaluates typed questions over text,
images, video, audio, and PDFs in a single prefill pass and returns calibrated
outcome probabilities with zero output tokens.

Use Gemini Decision 1 for request routing, policy checks across many rules at
once, candidate scoring against a rubric, tool selection, and low-latency
classification over live media streams. A single request can evaluate up to
1,000 independent questions over shared input up to 262,144 tokens:

*   **Yes/no:** Returns a calibrated probability from 0.01 to 0.99 and a
    confidence score.
*   **Single-select:** Evaluates 2 to 255 options and returns the top option,
    per-option probabilities, and confidence.
*   **Rubric rating:** Evaluates 2 to 255 ordered rubric levels and returns the
    probability-weighted expected score, per-level probabilities, and
    confidence.

[View documentation](/docs/decisions-api)

## Quickstart  

Evaluate a yes/no question and a routing choice over the same customer message
in one call:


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
        "queue": {
            "type": "choice",
            "instructions": "Which support queue should handle this message?",
            "criteria": {
                "billing": "Payment, invoice, or refund questions.",
                "replacements": "Damaged, missing, or wrong items.",
                "general": "Product questions and account updates.",
            },
        },
    },
)

damaged = result.answers["is_damaged"]
queue = result.answers["queue"]
print(f"P(damaged)={damaged.noul:.2f} queue={queue.choice}")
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
    queue: {
      type: "choice",
      instructions: "Which support queue should handle this message?",
      criteria: {
        billing: "Payment, invoice, or refund questions.",
        replacements: "Damaged, missing, or wrong items.",
        general: "Product questions and account updates.",
      },
    },
  },
});

const damaged = result.answers?.is_damaged;
const queue = result.answers?.queue;
if (damaged?.type === "noul" && queue?.type === "choice") {
  console.log(`P(damaged)=${damaged.noul} queue=${queue.choice}`);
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
      },
      "queue": {
        "type": "choice",
        "instructions": "Which support queue should handle this message?",
        "criteria": {
          "billing": "Payment, invoice, or refund questions.",
          "replacements": "Damaged, missing, or wrong items.",
          "general": "Product questions and account updates."
        }
      }
    }
  }'
```

:::


## Documentation  

Visit the [Decisions API](/docs/decisions-api) guide for request schemas,
criteria design, multimodal inputs, and calibration details. See
[Pricing](/docs/models/gemini-decision-1#pricing) and
[Rate limits](/docs/rate-limits#gemini-decision) for billing and quota tiers.

## Sample apps  

Explore interactive sample apps in Google AI Studio built with Gemini Decision 1:

*   [Decisions Playground](https://aistudio.google.com/apps/f6cbef57-8bad-443a-813f-4d4c8f9750af?fullscreenApplet=true):
    Test yes/no, choice, and score questions interactively on custom text and
    media inputs.
*   [Doorstep Parcels](https://aistudio.google.com/apps/bdca3fee-8d0a-4663-b30e-73828a55c1e8?fullscreenApplet=true):
    Classify delivery photos for package condition and placement using
    calibrated probabilities.
*   [Find the Zookeeper](https://aistudio.google.com/apps/b86d2f3b-c1d4-4d44-9198-5303a0cb65c1?fullscreenApplet=true):
    Evaluate visual attributes across scene candidates in a single pass.

## gemini-decision-1  


| Property | Description |
| --- | --- |
| Model code | `gemini-decision-1` |
| Supported data types | **Inputs** Text, Image, Video, Audio, and PDF **Output** Calibrated probabilities (yes/no, choice, and score, with 0 output tokens) |
| Token limits[[*]](/docs/tokens) | **Input token limit** 262,144 **Output token limit** 0 (up to 1,000 questions per request) |
| Capabilities | [**Calibrated decisions**](/docs/decisions-api) 支持 **Audio generation** 不支持 **Batch API** 不支持 **Caching** 不支持 **Code execution** 不支持 **Computer use** 不支持 **File search** 不支持 **Flex inference** 不支持 **Function calling** 不支持 **Grounding with Google Maps** 不支持 **Image generation** 不支持 **Live API** 不支持 **Priority inference** 不支持 **Search grounding** 不支持 **Structured outputs** 不支持 **Text generation** 不支持 **Thinking** 不支持 **URL context** 不支持 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * `gemini-decision-1` |
| Latest update | November 2026 |
| Rate limits | [Rate limits](/docs/rate-limits#gemini-decision) |
| Pricing | See [Pricing](/docs/models/gemini-decision-1#pricing) below. |


## Pricing  

Each request bills shared input tokens once, regardless of question count. Each
question adds tokens for its own instructions, criteria, and formatting, and
generates zero output tokens. [Batch API](/docs/batch-api) isn't supported.


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Input price (text, image, video, audio, PDF) | Free of charge | $0.10 |
| Output price | Not applicable (0 output tokens) | Not applicable (0 output tokens) |
| Context caching price | Not available | Not available |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::
