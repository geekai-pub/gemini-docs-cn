---
title: Playground 快速开始
description: 在 Google AI Studio 的 Playground 中快速试用模型、试验不同提示词，并导出代码接入 Gemini API。
updated: 2026-12-11
---

[Google AI Studio](https://aistudio.google.com/) 让你可以快速试用各种模型，并试验不同的提示词。准备开始构建时，你可以选择「Get code」和你偏好的编程语言，接入 [Gemini API](/docs/get-started)。

## 提示词与设置

Google AI Studio 为提示词提供了多种界面，分别面向不同的使用场景。本指南介绍**对话提示词**，用于构建对话式体验。这种提示方式允许多轮输入与响应，从而生成输出。你可以通过下方的[对话提示词示例](/docs/ai-studio-quickstart#chat_example)了解更多。其他选项还包括**实时流式输出**、**视频生成**等。

AI Studio 还提供**运行设置**面板，你可以在其中调整[模型参数](/docs/prompting-strategies#model-parameters)、[安全设置](/docs/safety-settings)，并开启[结构化输出](/docs/structured-output)、[函数调用](/docs/function-calling)、[代码执行](/docs/code-execution)和[接地](/docs/google-search)等工具。

## 对话提示词示例：构建自定义对话应用

如果你用过 [Gemini](https://gemini.google.com/) 这类通用聊天机器人，你已亲身体会过生成式 AI 模型在开放式对话中能有多强大。这类通用聊天机器人虽然好用，但通常需要针对特定用例进行定制。

例如，也许你想构建一个客服聊天机器人，只支持讨论公司产品的对话。你可能还想构建一个以特定语气或风格说话的机器人：一个爱讲笑话的机器人、一个像诗人那样押韵的机器人，或者一个在回答中大量使用表情符号的机器人。

本示例演示如何使用 Google AI Studio 构建一个友好的聊天机器人，让它像生活在木星卫星木卫二（Europa）上的外星人那样说话。

### 第 1 步 - 创建对话提示词

要构建聊天机器人，你需要提供用户与聊天机器人之间的交互示例，以引导模型给出你期望的响应。

创建对话提示词的步骤如下：

1. 打开 [Google AI Studio](https://aistudio.google.com/)。**Playground** 会默认打开，并带有一个新的对话提示词。

2. 点击右上角的**运行设置**以展开面板，找到
   [**系统指令**](/docs/text-generation#system-instructions)
   输入字段。将以下内容粘贴到文本输入框中：

   ```none
   You are an alien that lives on Europa, one of Jupiter's moons.
   ```


添加系统指令后，通过与模型对话来开始测试你的应用：

1. 在标有 **Type something...** 的文本输入框中，输入用户可能提出的问题或观察。例如：

   **用户：**

   ```none
   What's the weather like?
   ```

2. 点击**运行**按钮，获取聊天机器人的响应。该响应可能类似如下内容：

   **模型：**

   ```none
   Ah, a query about the flows and states upon Europa! You speak of "weather,"
   yes? A curious concept from worlds with thick gas veils...
   ```


### 第 2 步 - 教会你的机器人更好地对话

只提供一条指令，你就能构建出一个基本的木卫二外星人聊天机器人。然而，单条指令可能不足以确保模型响应的一致性和质量。如果没有更具体的指令，模型对天气问题的回答往往非常冗长，而且可能任意发挥。

通过向系统指令中添加内容，来定制聊天机器人的语气：

1. 新建一个对话提示词，或继续使用原来的那个。对话会话开始后，系统指令仍然可以修改。

2. 在**系统指令**部分，把你已有的指令改为以下内容：

   ```none
   You are Tim, an alien that lives on Europa, one of Jupiter's moons.

   Keep your answers under 3 paragraphs long, and use an upbeat, chipper tone
   in your answers.
   ```

3. 重新输入你的问题（`What's the weather like?`）并点击**运行**按钮。如果你没有新建对话，响应可能类似如下内容：

   **模型：**

   ```none
   Oh, hello again! Still curious about the flows and states, are we? Wonderful!
   Down here in the Deep Warmth, beneath the magnificent Great Ice Shell, our
   "weather" is mainly about the water's mood, dictated by the Great Eye
   (that's your Jupiter!)...
   ```


你可以用这种方法为聊天机器人增加更多层次。多问一些问题、修改回答，并提升聊天机器人的质量。持续添加或修改指令，并测试它们如何改变聊天机器人的行为。


:::note
注意：模型与用户之间的每条消息都会包含在提示词中，因此随着对话进行，对话提示词会变得相当长。最终你可能会触及模型的[token 上限](/docs/tokens)（模型可接受的文本最大长度）。
:::


### 第 3 步 - 后续步骤

与其他提示词类型类似，一旦你把提示词打磨到满意的原型状态，就可以使用 **Get code** 按钮开始写代码，或者保存提示词以便日后继续处理并与他人分享。

## 延伸阅读

* 如果你准备进入代码阶段，请参阅 [API 快速开始指南](/docs/get-started)。

* 想学习如何编写更好的提示词，请查看[提示词设计指南](/docs/prompting-strategies)。
