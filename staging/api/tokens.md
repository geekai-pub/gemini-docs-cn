---
title: Token 计数概览
description: 
updated: 2026-12-11
---

For a detailed guide on counting tokens using the Gemini API, including how images, audio and video are counted, see the [Token counting guide](/docs/tokens) and accompanying [Cookbook recipe](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Counting_Tokens.ipynb).

## Methods  


| Method | HTTP request |
| --- | --- |
| [Counting tokens](/api-reference/tokens/count-tokens) | `POST``/v1beta/models/{model}:countTokens` Runs a model's tokenizer on input `Content` and returns the token count. |
