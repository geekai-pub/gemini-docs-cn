---
title: Antigravity preview
description: 
updated: 2026-12-11
---

A powerful general-purpose managed agent designed for autonomous, multi-step
workflows. This model plans, reasons, runs code, manages files, and searches the
web inside a secure, isolated Linux sandbox hosted by Google.

The September 2026 release (`antigravity-preview-09-2026`) upgrades the runtime
harness with improved prompt caching, native code search tools, and efficient
line-range file editing.

## Documentation  

Visit the [Antigravity Agent](/docs/antigravity-agent) page for full
coverage of features, capabilities, and code samples.

## antigravity-preview-09-2026  


| Property | Description |
| --- | --- |
| Agent code | **Interactions API** `antigravity-preview-09-2026` |
| Supported data types | **Input** Text, Image **Output** Text |
| Token limits[[*]](/docs/tokens) | **Input context window** 1,048,576 (compacted at ~135k) **Output token limit** 65,536 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. Preview: `antigravity-preview-09-2026` |
| Latest update | September 2026 |
| Pricing | See [Pricing](/docs/models/antigravity-preview-09-2026#pricing) below. |


## Pricing  


| Feature | Model | Tools |
| --- | --- | --- |
| [Gemini Deep Research agent](/docs/deep-research) | All model inference is charged at standard Gemini list rates, including input, output, and intermediate input / reasoning tokens generated during agentic loops. | Tool usage fees apply per existing pricing structure, maintaining standard distinctions for Search Grounding (retrieved tokens excluded) versus Url_context / File Search (retrieved tokens included in all other tools). |
| [Managed agents in Gemini API](/docs/agents) | All model inference is charged at standard Gemini list rates, including input, output, and intermediate input / reasoning tokens generated during agentic loops. | Environment compute (CPU, memory, sandbox execution) is not billed during the preview period. |
| [Antigravity Agent](/docs/antigravity-agent) | All model inference is charged at standard Gemini list rates, including input, output, and intermediate input / reasoning tokens generated during agentic loops. | Environment compute (CPU, memory, sandbox execution) is not billed during the preview period. |
