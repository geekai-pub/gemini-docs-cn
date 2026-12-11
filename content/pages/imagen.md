---
title: Imagen 图像生成
description: Imagen 模型已关停，请改用 Nano Banana 进行图像生成，并了解模型名称与调用方式的迁移要点。
updated: 2026-12-11
---

:::warning
Imagen 模型已关停。请使用 Nano Banana 进行图像生成。
:::


**Imagen** 是 Google 早期的图像生成模型。它现在已关停，不再在 Gemini API 中提供。

## 迁移到 Nano Banana

请迁移到 Nano Banana 进行图像生成：

- **模型名称**：使用 `gemini-nano-banana-3`（低延迟工作负载则使用 `gemini-3.1-flash-lite-image`）替代 Imagen 模型名称。
- **方法**：使用 `client.models.generate_content` 替代
  `client.models.generate_images`。
- **响应处理**：Nano Banana 返回的是包含图像数据的 content parts，而不是专门的图像响应对象。

详情与示例请参阅[图像生成指南](/docs/image-generation)。
