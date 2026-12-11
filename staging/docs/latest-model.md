---
title: 最新模型
description: 
updated: 2026-12-11
---

Build with Google's latest models for reasoning, coding, and native media generation through one unified API. Start with `gemini-4-hydrogen` for fast, dependable coding, agentic workflows, and multimodal knowledge work. Use `gemini-4-carbon` or `gemini-4-neon` for deep frontier reasoning, or pick a specialized model below.

[Choosing a model](/docs/choosing-a-model)[View all models](/docs/models)

## Compare Gemini models  

Every Gemini model below accepts text, images, audio, video, and PDFs. All four models support [Google Search grounding](/docs/google-search), [code execution](/docs/code-execution), [function calling](/docs/function-calling), [computer use](/docs/computer-use), and [structured outputs](/docs/structured-output).


:::cards
- [Gemini 4 Carbon](#) — 
- [Gemini 4 Neon](#) — 
- [Gemini 4 Hydrogen](#) — 
- [Gemini 3.5 Flash-Lite](#) — 
:::


## What's new guides  

Read the What's new guides for new features, API changes, code examples, and migration steps.


:::cards
- [What's new in Gemini 4 Carbon](/docs/whats-new-gemini-4-carbon) — Our strongest reasoning model for agentic coding, multimodal precision, and scientific and security reasoning.
- [What's new in Gemini 4 Neon](/docs/whats-new-gemini-4-neon) — Frontier-level intelligence with fast end-to-end task completion across complex software engineering, knowledge work, and science workflows.
- [What's new in Gemini 4 Hydrogen](/docs/whats-new-gemini-4-hydrogen) — Cutting-edge intelligence with speed and efficiency for everyday coding and agentic workflows, featuring four thinking levels up to xhigh.
- [What's new in Gemini 3.6 and 3.5 Flash-Lite](/docs/whats-new-gemini-3.6) — Fastest, lowest-cost Flash-Lite model for high-throughput subagents, routing, and step-by-step migration from Gemini 2.5.
:::


## Latest models across modalities  

Pick the current recommended model ID when starting a project across text, images, video, or speech.


:::cards
- [Text, code, and reasoning](#) — Multimodal understanding, software engineering, structured extraction, and tool-using agents.
- [](#) — Conversational image generation and multi-turn editing with native alpha transparency, layer decomposition, object segmentation, and up to 8K resolution.
- [Video](#) — Generate and edit up to 4K video with synchronized audio using Gemini Omni, stream live video, or analyze long videos.
- [Audio and speech](#) — Sub-second bidirectional voice agents, expressive text-to-speech in 130 languages, and diarized transcription.
:::


## Quickstart  

Send your first request using the Google GenAI SDK and the [Interactions API](/docs/interactions-overview). Swap `model` to test any general-purpose tier above (`gemini-4-carbon`, `gemini-4-neon`, `gemini-4-hydrogen`, or `gemini-3.5-flash-lite`). Live API models (`gemini-4-live` and `gemini-4-live-translate`) require WebSocket connections via the [Live API](/docs/live-api) (`BidiGenerateContent`) and are not supported by the Interactions API or `generateContent`.


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="Explain gravity to a skeptical cat in three short sentences.",
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-carbon",
  input: "Explain gravity to a skeptical cat in three short sentences.",
});

console.log(interaction.output_text);
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-carbon",
    "input": "Explain gravity to a skeptical cat in three short sentences."
  }'
```

:::


## Set up your coding agent  

Give your coding agent live access to the latest Gemini models, SDK syntax, and documentation so it always builds with up-to-date information.

```bash
# Connect the live Gemini Docs MCP server
npx add-mcp "https://gemini-api-docs-mcp.dev"

# Install official Gemini API agent skills
npx skills add google-gemini/gemini-skills --skill gemini-api-dev --global

# Or install the bundled Antigravity plugin
agy plugin install https://github.com/google-gemini/gemini-skills
```

You can also append `.md` to any documentation URL or feed [`llms.txt`](https://aistudio.google.com/llms.txt) to your agent. See [Coding agent setup](/docs/coding-agents) for editor configs and `AGENTS.md` templates.

## Specialized models  

Beyond the general-purpose and media models above, the Gemini API includes specialized endpoints:

* **[Managed Agents](/docs/agents):** [`antigravity-preview-09-2026`](/docs/antigravity-agent) for coding and tool orchestration, and [`deep-research-preview-04-2026`](/docs/deep-research) for autonomous multi-step research.
* **[Decisions](/docs/decisions-api):** [`gemini-decision-1`](/docs/models/gemini-decision-1) for fast, calibrated multimodal yes/no, choice, and rubric score decisions with zero output tokens.
* **[Embeddings](/docs/embeddings):** [`gemini-embedding-2`](/docs/models/gemini-embedding-2) for multimodal text, image, audio, video, and PDF search and RAG.
* **[Music generation](/docs/music-generation):** [`lyria-3.5`](/docs/models/lyria-3.5) for studio-grade instrumental and vocal tracks.
* **[Robotics](/docs/robotics-overview):** [`gemini-robotics-er-2-preview`](/docs/models/gemini-robotics-er-2-preview) for spatial reasoning and embodied planning.

## What's next  

* Decide which model fits your workload, latency target, and budget in [Choosing a model](/docs/choosing-a-model).
* Browse the full endpoint catalog on [All models](/docs/models).
* Tune reasoning depth and latency in the [Thinking guide](/docs/thinking).
* Review [Pricing](/docs/pricing), [Rate limits](/docs/rate-limits), [Context caching](/docs/caching), and [Batch API (50% cost reduction)](/docs/batch-api).
* Check sunset dates on [Deprecations](/docs/deprecations) and recent updates in [Release notes](/docs/changelog).
