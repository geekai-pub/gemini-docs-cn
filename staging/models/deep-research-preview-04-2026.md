---
title: Deep Research preview
description: 
updated: 2026-12-11
---

A powerful agentic researcher designed for autonomous, multi-step investigations
that synthesize complex information into comprehensive, cited reports. This
model supports collaborative planning, visualization, MCP servers, and File
Search. It comes in two versions: Deep Research for speed and efficiency, and
Deep Research Max for maximum comprehensiveness.

## Documentation  

Visit the [Deep Research](/docs/deep-research) page for full coverage
of features and capabilities.

## deep-research-preview-04-2026  


| Property | Description |
| --- | --- |
| Agent code | **Interactions API** `deep-research-preview-04-2026` |
| Supported data types | **Input** Text, Image, PDF, Audio, Video **Output** Text (Cited Reports), Images |
| Token limits[[*]](/docs/tokens) | **Input context window** 1,048,576 **Output token limit** 65,536 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. Preview: `deep-research-preview-04-2026` Max: `deep-research-max-preview-04-2026` |
| Latest update | April 2026 |
| Pricing | See [Pricing](/docs/models/deep-research-preview-04-2026#pricing) below. |


## Pricing  


| Feature | Model | Tools |
| --- | --- | --- |
| [Gemini Deep Research agent](/docs/deep-research) | All model inference is charged at standard Gemini list rates, including input, output, and intermediate input / reasoning tokens generated during agentic loops. | Tool usage fees apply per existing pricing structure, maintaining standard distinctions for Search Grounding (retrieved tokens excluded) versus Url_context / File Search (retrieved tokens included in all other tools). |
| [Managed agents in Gemini API](/docs/agents) | All model inference is charged at standard Gemini list rates, including input, output, and intermediate input / reasoning tokens generated during agentic loops. | Environment compute (CPU, memory, sandbox execution) is not billed during the preview period. |
| [Antigravity Agent](/docs/antigravity-agent) | All model inference is charged at standard Gemini list rates, including input, output, and intermediate input / reasoning tokens generated during agentic loops. | Environment compute (CPU, memory, sandbox execution) is not billed during the preview period. |
