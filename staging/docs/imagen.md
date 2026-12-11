---
title: Imagen 图像生成
description: 
updated: 2026-12-11
---

:::warning
Imagen models are shut down. Use Nano Banana for image generation.
:::


Imagen is Google's legacy image generation model. It is now shut down and no longer available in the Gemini API.

## Migrate to Nano Banana  

Migrate to Nano Banana for image generation:

- **Model name**: Use `gemini-nano-banana-3` (or `gemini-3.1-flash-lite-image` for low-latency workloads) instead of Imagen model names.
- **Method**: Use `client.models.generate_content` instead of
  `client.models.generate_images`.
- **Response handling**: Nano Banana returns content parts containing image data instead of a specific image response object.

See the [Image generation guide](/docs/image-generation) for details and examples.
