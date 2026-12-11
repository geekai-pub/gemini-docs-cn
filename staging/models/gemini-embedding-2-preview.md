---
title: Gemini Embedding 2 preview model
description: 
updated: 2026-12-11
---

:::warning
Gemini Embedding 2 Preview (`gemini-embedding-2-preview`) is
[deprecated](/docs/deprecations#embedding-deprecated-models). Effective
November 6, 2026, API requests to `gemini-embedding-2-preview` route to
[Gemini Embedding 2 (`gemini-embedding-2`)](/docs/models/gemini-embedding-2)
at [Gemini Embedding 2 rates](/docs/pricing#gemini-embedding-2). Update your
model string to `gemini-embedding-2`. `gemini-embedding-2` uses the same API
schema, pricing, and embedding space, so no other code changes or vector
re-indexing are needed.
:::


Our first multimodal embedding model, providing efficient numerical mapping of
text, images, video, audio, and PDFs into a single unified embedding space. The
Gemini Embedding 2 model is best for cross-modal semantic search, document
retrieval, and recommendation systems that require fast, scalable similarity
calculations across large multimodal datasets.

## Documentation  

Visit the [Embeddings](/docs/embeddings) page for full coverage
of features and capabilities.

## gemini-embedding-2-preview  


| Property | Description |
| --- | --- |
| Model code | **Gemini API** `gemini-embedding-2-preview` |
| Supported data types | **Input** Text, image, video, audio, PDF **Output** Text embeddings |
| Token limits[[*]](/docs/tokens) | **Input token limit** 8,192 **Output dimension size** Flexible, supports: 128 - 3072, Recommended: 768, 1536, 3072 |
| Versions | Read the [model version patterns](/docs/models#model-versions) for more details. * Deprecated: `gemini-embedding-2-preview` (effective November 6, 2026, routes to `gemini-embedding-2`) |
| Latest update | March 2026 |
| Pricing | See [Pricing](/docs/models/gemini-embedding-2-preview#pricing) below. |


## Pricing  


:::tabs

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Text input price | Free of charge | $0.20 |
| Image input price | Free of charge | $0.45 ($0.00012 per image) |
| Audio input price | Free of charge | $6.50 ($0.00016 per second) |
| Video input price | Free of charge | $12.00 ($0.00079 per frame) |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

@tab Tab

| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
| --- | --- | --- |
| Text input price | Not available | $0.10 |
| Image input price | Not available | $0.225 ($0.00006 per image) |
| Audio input price | Not available | $3.25 ($0.00008 per second) |
| Video input price | Not available | $6.00 ($0.000395 per frame) |
| Used to improve our products | [Yes](/docs/terms) | [No](/docs/terms) |

:::
