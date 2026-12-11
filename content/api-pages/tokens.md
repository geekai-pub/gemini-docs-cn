---
title: Token 计数概览
description: 有关使用 Gemini API 计算 token 数的指南入口，包含 Token 计数指南与配套 Cookbook 示例。
updated: 2026-12-11
---

有关使用 Gemini API 计算 token 数的详细指南（包括如何统计图像、音频和视频），请参阅 [Token 计数指南](/docs/tokens)以及配套的 [Cookbook 示例](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Counting_Tokens.ipynb)。

## 方法


| 方法 | HTTP 请求 |
| --- | --- |
| [计算 token 数](/api-reference/tokens/count-tokens) | `POST``/v1beta/models/{model}:countTokens` 对输入 `Content` 运行模型的 tokenizer，并返回 token 数。 |
