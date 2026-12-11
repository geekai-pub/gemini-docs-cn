---
title: 快速开始
description: 创建 API 密钥，并在几分钟内完成第一次 Gemini API 调用。
updated: 2026-12-11
---

本指南帮助你在几分钟内完成第一次 Gemini API 调用，并了解代码背后的关键概念。如果你还没有密钥，请先阅读「API 密钥」页面。

## 准备工作

- 一个 Google 账号，并已开通 Google AI Studio。
- 在 AI Studio 中创建 API 密钥（见 [API 密钥](/docs/api-key)）。
- 可选：安装 SDK。Python 3.10+、Node.js 18+，或者任何能发送 HTTPS 请求的环境都可以。

:::note 关于接口版本
自 2026 年 6 月起，**Interactions API** 是新项目的默认接口；旧的 `generateContent` 接口仍受支持，但已被视为旧版。本站示例统一使用 Interactions API。
:::

## 安装 SDK

:::tabs
@tab Python
```bash
pip install -U google-genai
```
@tab JavaScript
```bash
npm install @google/genai
```
:::

## 发起第一次调用

将密钥写入环境变量 `GEMINI_API_KEY`，然后运行下面的示例：

:::tabs
@tab Python
```python
import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="用三条要点介绍 Gemini API 能做什么",
)

print(interaction.output_text)
```
@tab JavaScript
```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: "用三条要点介绍 Gemini API 能做什么",
});

console.log(interaction.output_text);
```
@tab REST
```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "用三条要点介绍 Gemini API 能做什么"
  }'
```
:::

## 这段代码做了什么

1. **创建客户端**：SDK 从环境变量读取密钥，避免把密钥写进代码。
2. **选择模型**：示例使用 `gemini-4-hydrogen`，兼顾速度与质量；需要更强推理时可以换成 `gemini-4-carbon`。
3. **发送输入**：`input` 可以是文本，也可以是图文交错的多模态内容。
4. **读取输出**：`interaction.output_text` 是模型返回的文本；图像、工具调用等结果会通过其他字段返回。

## 下一步

:::cards
- [选择模型](/docs/choosing-a-model) — 对比不同模型的推理深度、延迟与成本。
- [文本生成](/docs/text-generation) — 学习系统指令、流式输出与多模态输入。
- [函数调用](/docs/function-calling) — 让模型调用你自己的代码与数据。
- [用于生产的 Interactions API](/docs/interactions-overview) — 理解会话状态与输出格式。
:::

:::tip
如果你在中国大陆等受限区域遇到网络问题，请确认账号所在地区与服务可用性，并检查代理设置。API 的可用区域以官方文档为准。
:::
