---
title: 提示词工程
description: 介绍提示词设计的基本概念、策略与最佳实践，包括清晰指令、少样本提示、上下文与参数调优。
updated: 2026-12-11
---


*提示词设计*（prompt design）是创建提示词（即自然语言请求）的过程，目的是让语言模型给出准确、高质量的回复。

本页介绍基本概念、策略和最佳实践，帮助你上手设计提示词，从而充分发挥 Gemini AI 模型的能力。


:::note
注意：提示词工程是一个迭代过程。这些指南和模板只是起点。请根据你的具体用例和观察到的模型响应进行试验与调整。
:::


## 特定主题的提示词指南

想了解更具体的提示策略？请查看我们关于以下主题的其他提示词指南：

-  [使用媒体文件进行提示](/docs/files#prompt-guide)
-  [图像生成提示](/docs/image-generation#prompt-guide)
-  [视频生成提示](/docs/veo#prompt-guide)

## 清晰而具体的指令

定制模型行为的一种有效且高效的方式，是向它提供清晰、具体的指令。指令可以是一个问题、分步任务，也可以复杂到勾勒出用户的体验和思维方式。

### 输入

输入是提示词中你希望模型作出响应所必需的文本。输入可以是模型要回答的问题（问题输入）、模型要执行的任务（任务输入）、模型要操作的实体（实体输入），或者模型要补全或续写的部分输入（补全输入）。

#### 问题输入

**提示词**

```none
What's a good name for a flower shop that specializes in selling bouquets of
dried flowers? Create a list of 5 options with just the names.
```

**生成输出**

```none
Here are 5 names for a flower shop specializing in dried flowers:

1. Everlasting Blooms
2. Dried & Delightful
3. The Petal Preserve
4. Whispers of Wildflowers
5. Forever Blooms
```

#### 任务输入

**提示词**

```none
Give me a simple list of just the things that I must bring on a camping trip. The list should have 5 items.
```

**生成输出**

```none
1. **Tent:** Your shelter from the elements.
2. **Sleeping Bag:** Stay warm and comfortable.
3. **Sleeping Pad:** Insulation and cushioning for a good night's sleep.
4. **Headlamp or Flashlight:** Light for nighttime activities.
5. **First Aid Kit:** Be prepared for minor injuries.
```

#### 实体输入

**提示词**

```none
Classify the following items as [large, small]:
Elephant
Mouse
Snail
```

**生成输出**

```none
Here's the classification:

* **Elephant:** Large
* **Mouse:** Small
* **Snail:** Small
```

#### 部分输入补全

生成式语言模型的工作方式类似于高级自动补全工具。当你提供部分内容时，模型可以补全其余内容，或把你所给内容的一种延续作为响应。这样做时，如果你提供了示例或上下文，模型可以将这些示例或上下文纳入考虑。

以下示例给出一个包含指令和实体输入的提示词：

**提示词：**

```none
For the given order, return a JSON object that has the fields cheeseburger, hamburger, fries, or
drink, with the value being the quantity.

Order: A burger and a drink.
```

**响应：**

```json
{
  "cheeseburger": 0,
  "hamburger": 1,
  "fries": 0,
  "drink": 1
}
```

模型虽然按提示完成了任务，但用自然语言写出指令有时颇具挑战性，而且会给模型留下很大的解释空间。例如，一家餐厅的菜单可能包含许多条目。为了缩小 JSON 响应的大小，你很可能希望省略未点的条目。在这种情况下，你可以给出一个示例和一个响应前缀，让模型来补全：

**提示词：**

```none
Valid fields are cheeseburger, hamburger, fries, and drink.
Order: Give me a cheeseburger and fries
Output:
```
{
  "cheeseburger": 1,
  "fries": 1
}
```
Order: I want two burgers, a drink, and fries.
Output:
```

**响应：**

```json
{
  "hamburger": 2,
  "drink": 1,
  "fries": 1
}
```

注意 “cheeseburger” 为何被排除在输出之外，因为它不属于订单的一部分。

虽然你可以通过提示词指定简单 JSON 响应对象的格式，但在指定更复杂的 JSON Schema 作为响应格式时，我们建议使用 Gemini API 的[结构化输出](/docs/structured-output)功能。

### 约束

指定关于阅读提示词或生成响应的任何约束。你可以告诉模型该做什么、不该做什么。例如，你可以在提示词中指定摘要应有多长：

**提示词：**

```none
Summarize this text in one sentence:
Text: A quantum computer exploits quantum mechanical phenomena to perform calculations exponentially
faster than any modern traditional computer. At very tiny scales, physical matter acts as both
particles and as waves, and quantum computing uses specialized hardware to leverage this behavior.
The operating principles of quantum devices is beyond the scope of classical physics. When deployed
at scale, quantum computers could be used in a wide variety of applications such as: in
cybersecurity to break existing encryption methods while helping researchers create new ones, in
meteorology to develop better weather forecasting etc. However, the current state of the art quantum
computers are still largely experimental and impractical.
```

**响应：**

```none
Exploiting quantum mechanical phenomena, quantum computers can perform calculations exponentially faster than traditional computers for potential applications like cybersecurity and meteorology, although they are currently largely experimental and impractical.
```

### 响应格式

你可以给出用于指定响应格式的指令。例如，你可以要求将响应格式化为表格、项目符号列表、电梯陈述（elevator pitch）、关键词、句子或段落。以下系统指令告诉模型在响应中更具对话性：

**提示词：**

```none
All questions should be answered comprehensively with details, unless the user requests a concise response specifically.
```

**响应：**

```none
What is a smart way to make a business that sells DVD's in 2026?
```

#### 使用补全策略格式化响应

[补全策略](/docs/prompting-strategies#completion)也可以帮助格式化响应。以下示例提示模型创建一篇文章的提纲：

**提示词：**

```none
Create an outline for an essay about hummingbirds.
```

**响应：**

```none
Here is a possible outline for an essay about hummingbirds:

I. Introduction
A. Hook: Start with a captivating fact or description about hummingbirds (e.g., their speed, iridescent colors, or tiny size).
B. Background: Briefly introduce hummingbirds - where they are found (Americas), their reputation as unique birds.
C. Thesis Statement: State the main point of the essay, which could be about the remarkable adaptations, behaviors, and ecological importance of hummingbirds.

II. Appearance and Identification
.....
```

该提示词没有指定提纲的格式，于是模型替你选择了一种格式。要获得特定格式的提纲，你可以添加代表提纲开头的文本，让模型根据你开启的模式进行补全。

**提示词：**

```none
Create an outline for an essay about hummingbirds.
I. Introduction

   *
```

**响应：**

```none
Okay, here is an outline for an essay about hummingbirds, starting from the introduction you provided:

I. Introduction

* Hook: Start with a captivating fact or description about hummingbirds (e.g., their speed, iridescent colors, or tiny size).
* Background: Briefly introduce hummingbirds - where they are found (Americas), their reputation as unique birds, and their general characteristics.
* Thesis Statement: State the main point of the essay, focusing on the remarkable adaptations, behaviors, and ecological significance that make hummingbirds extraordinary.
.....
```

## 零样本与少样本提示

你可以在提示词中包含示例，向模型展示“做对”是什么样子。模型会尝试从示例中识别模式和关系，并在生成响应时加以应用。包含少量示例的提示词称为*少样本*（few-shot）提示词，而不提供任何示例的提示词称为*零样本*（zero-shot）提示词。少样本提示词常用于规范模型响应的格式、措辞、范围或整体模式。请使用具体且多样化的示例，帮助模型聚焦并生成更准确的结果。

我们建议始终在提示词中包含少样本示例。没有少样本示例的提示词往往效果较差。事实上，如果你的示例足够清楚地展示了手头任务，你甚至可以从提示词中移除指令。

以下零样本提示词要求模型选择最佳解释。

**提示词：**

```none
Please choose the best explanation to the question:

Question: How is snow formed?
Explanation1: Snow is formed when water vapor in the air freezes into ice
crystals in the atmosphere, which can combine and grow into snowflakes as they
fall through the atmosphere and accumulate on the ground.
Explanation2: Water vapor freezes into ice crystals forming snow.
Answer:
```

**响应：**

```none
Explanation1 is the better explanation because it provides more detail on the
process, including how ice crystals combine and grow into snowflakes as they
fall through the atmosphere.
```

如果你的用例要求模型给出简明的响应，你可以在提示词中包含偏好简明响应的示例。

以下提示词提供了两个示例，均偏向较短的说明。在响应中，你可以看到示例引导模型选择了较短的说明（`Explanation2`），而不是像之前那样选择较长的说明（`Explanation1`）。

**提示词：**

```none
Below are some examples showing a question, explanation, and answer format:

Question: Why is the sky blue?
Explanation1: The sky appears blue because of Rayleigh scattering, which causes
shorter blue wavelengths of light to be scattered more easily than longer red
wavelengths, making the sky look blue.
Explanation2: Due to Rayleigh scattering effect.
Answer: Explanation2

Question: What is the cause of earthquakes?
Explanation1: Sudden release of energy in the Earth's crust.
Explanation2: Earthquakes happen when tectonic plates suddenly slip or break
apart, causing a release of energy that creates seismic waves that can shake the
ground and cause damage.
Answer: Explanation1

Now, Answer the following question given the example formats above:

Question: How is snow formed?
Explanation1: Snow is formed when water vapor in the air freezes into ice
crystals in the atmosphere, which can combine and grow into snowflakes as they
fall through the atmosphere and accumulate on the ground.
Explanation2: Water vapor freezes into ice crystals forming snow.
Answer:
```

**响应：**

```none
Answer: Explanation2
```

### 示例的最佳数量

像 Gemini 这样的模型通常只需少量示例就能捕捉模式，不过你可能需要试验提示词中提供的示例数量，以获得最佳结果。同时，如果包含过多示例，模型可能会对示例响应[过拟合](https://developers.google.com/machine-learning/glossary#overfitting)。

### 一致的格式

确保少样本示例的结构和格式保持一致，以免出现不期望的响应格式。在提示词中添加少样本示例的主要目的之一，是向模型展示响应格式。因此，务必确保所有示例的格式一致，尤其要注意 XML 标签、空白、换行和示例分隔符。

## 添加上下文

你可以在提示词中包含模型解决问题所需的指令和信息，而不是假设模型已掌握所有必需的信息。这些上下文信息有助于模型理解你所要求内容的约束和细节。

以下示例要求模型为一个路由器提供故障排查指导：

**提示词：**

```none
What should I do to fix my disconnected wifi? The light on my Google
Wifi router is yellow and blinking slowly.
```

**响应：**

```none
A yellow blinking light on your Google Wifi router usually indicates a problem
  with the internet connection. Here are some steps to troubleshoot and fix the
  issue:

  1. Restart your router and modem:
    - Unplug your modem from the power outlet and wait for 30 seconds.
    - Plug your modem back in and wait for it to fully boot up.
    - Unplug your Google Wifi router and wait for 30 seconds.
    - Plug your Google Wifi router back in and wait for it to fully boot up.
.....
```

响应看起来像是通用的故障排查信息，并未针对该路由器或 LED 指示灯的状态。

要为特定路由器定制响应，你可以在提示词中加入该路由器的故障排查指南，作为模型在提供响应时可参考的上下文。

**提示词：**

```none
Answer the question using the text below. Respond with only the text provided.
Question: What should I do to fix my disconnected wifi? The light on my Google Wifi router is yellow and blinking slowly.

Text:
Color: Slowly pulsing yellow
What it means: There is a network error.
What to do:
Check that the Ethernet cable is connected to both your router and your modem and both devices are turned on. You might need to unplug and plug in each device again.

Color: Fast blinking yellow
What it means: You are holding down the reset button and are factory resetting this device.
What to do:
If you keep holding down the reset button, after about 12 seconds, the light will turn solid yellow. Once it is solid yellow, let go of the factory reset button.

Color: Solid yellow
What it means: Router is factory resetting.
What to do:
This can take up to 10 minutes. When it's done, the device will reset itself and start pulsing white, letting you know it's ready for setup.

Color: Solid red
What it means: Something is wrong.
What to do:
Critical failure. Factory reset the router. If the light stays red, contact Wifi customer support.
```

**响应：**

```none
Check that the Ethernet cable is connected to both your router and your modem and both devices are turned on. You might need to unplug and plug in each device again.
```

## 将提示词拆分为组件

对于需要复杂提示词的用例，你可以通过拆分为更简单的组件，帮助模型管理这种复杂性。

1.  **拆分指令：**与其在一个提示词中放入许多指令，不如为每条指令创建一个提示词。你可以根据用户的输入选择处理哪个提示词。

2. **串联提示词：**对于涉及多个连续步骤的复杂任务，将每个步骤做成一个提示词，并按顺序把它们串联起来。在这条提示词链中，序列里一个提示词的输出会成为下一个提示词的输入。序列中最后一个提示词的输出就是最终输出。

3. **聚合响应：**聚合是指对数据的不同部分执行不同的并行任务，并汇总结果以生成最终输出。例如，你可以让模型对数据的第一部分执行一种操作，对剩余数据执行另一种操作，然后汇总结果。


## 试验模型参数

你发送给模型的每次调用都包含控制模型如何生成响应的参数值。不同的参数值可能让模型生成不同的结果。请试验不同的参数值，以找到适合该任务的最佳取值。不同模型可用的参数可能有所不同。最常见的参数如下：

1.  **最大输出 token 数（Max output tokens）：**指定响应中可生成的最大 token 数量。一个 token 大约相当于四个字符。100 个 token 大约对应 60-80 个单词。

2.  **温度（Temperature）：**温度控制 token 选择的随机程度。温度用于响应生成过程中的采样，这一过程在应用 `topP` 和 `topK` 时发生。较低的温度适合需要更确定或较少开放性响应的提示词，而较高的温度可带来更多样或更具创造性的结果。温度为 0 表示确定性，即始终选择概率最高的响应。


:::note

```
Note: <!-- disableFinding(LINE_OVER_80) -->
```

`temperature`、`top_p` 和 `top_k` 参数控制早期模型生成响应的方式。Gemini 4 和 Gemini 3.6+ 模型会忽略 `temperature`、`top_p` 和 `top_k` 的自定义值，并返回弃用警告响应头（未来版本中将返回 `400` 错误）。请从请求配置中移除 `temperature`、`top_p` 和 `top_k`。对于较早的 Gemini 3 模型，请将这些参数保持默认值，以免推理性能下降。
:::


- **`topK`：**`topK` 参数改变模型为输出选择 token 的方式。`topK` 为 1 表示所选 token 是模型词汇表中所有 token 里概率最高的那个（也称为贪婪解码）；`topK` 为 3 则表示下一个 token 会结合温度，从概率最高的 3 个 token 中选取。在每个 token 选择步骤中，会先采样概率最高的 `topK` 个 token，再根据 `topP` 进一步过滤，最后使用温度采样选出最终的 token。

- **`topP`：**`topP` 参数改变模型为输出选择 token 的方式。token 按概率从高到低依次选取，直到其概率之和等于 `topP` 值。例如，如果 token A、B、C 的概率分别为 0.3、0.2、0.1，且 `topP` 值为 0.5，那么模型会结合温度从 A 或 B 中选择下一个 token，并排除 C。`topP` 的默认值为 0.95。

- **`stop_sequences`：**设置停止序列，告诉模型停止生成内容。停止序列可以是任意字符序列。请尽量避免使用可能出现在生成内容中的字符序列。


## 提示词迭代策略

提示词设计有时需要多次迭代，才能稳定获得你想要的响应。本节提供一些在迭代提示词时可以尝试的做法：

1.  **使用不同的措辞：**在提示词中使用不同的词语或措辞，即使含义相同，也常常会让模型给出不同的响应。如果没有得到预期的结果，请尝试改写提示词。

    ```none
    ```

版本 1：
如何烤一个派？

```
Version 2:
Suggest a recipe for a pie.

Version 3:
What's a good pie recipe?
```
```

1.  **Switch to an analogous task:** If you can't get the model to follow your
    instructions for a task, try giving it instructions for an analogous task
    that achieves the same result.

    This prompt tells the model to categorize a book by using predefined
    categories:

    **Prompt:**


```
《奥德赛》（The Odyssey）属于以下哪个类别：
    thriller
    sci-fi
    mythology
    biography
```

**Response:**

```
《奥德赛》属于 **mythology**（神话）类别。

        原因如下：

        * **Mythology（神话）：**《奥德赛》讲述了希腊神话中的英雄奥德修斯（Odysseus）在特洛伊战争之后归乡的故事，其中出现了希腊神话中常见的众神、怪物和超自然事件。
    ..... 
```

```
该响应是正确的，但模型没有停留在选项范围内。你还希望模型只用一个选项来回答，而不是用完整句子。这种情况下，你可以将指令改写为选择题，并要求模型选择一个选项。

**提示词：**
```

```
选择题：以下哪个选项描述了《奥德赛》这本书？
    选项：

    - thriller
    - sci-fi
    - mythology
    - biography
```

**Response:**

```
正确答案是 **mythology**。
```

1.  **Change the order of prompt content:** The order of the content in the
    prompt can sometimes affect the response. Try changing the content order and
    see how that affects the response.

```
    版本 1：
    [examples]
    [context]
    [input]

    版本 2：
    [input]
    [examples]
    [context]

    版本 3：
    [examples]
    [input]
    [context]
    ```


## Fallback responses  

A fallback response is a response returned by the model when either the prompt
or the response triggers a safety filter. An example of a fallback response is
"I'm not able to help with that, as I'm only a language model."

If the model responds with a fallback response, try increasing the temperature.

## Grounding and code execution  

Gemini is able to use tools to avoid hallucinations in scenarios where it might
otherwise produce incorrect responses.

[Grounding with Google Search](/docs/google-search) connects the
Gemini model to real-time web content, and should be enabled whenever the model
may need to know obscure or recent facts.

Gemini's [code execution tool](/docs/code-execution) enables the
model to generate and run Python code, and should be enabled whenever the model
needs to perform any kind of arithmetic, counting, or calculation.

## Gemini 3  

[Gemini 3 models](/docs/models#gemini-3) are designed for advanced
reasoning and instruction following.
They respond best to prompts that are direct, well-structured, and clearly
define the task and any constraints. The following practices are recommended for
optimal results with Gemini 3:

### Core prompting principles  

*   **Be precise and direct:** State your goal clearly and concisely. Avoid
    unnecessary or overly persuasive language.

*   **Use consistent structure:** Employ clear delimiters to separate different
    parts of your prompt. XML-style tags (e.g., `<context>`, `<task>`) or
    Markdown headings are effective. Choose one format and use it consistently
    within a single prompt.

*   **Define parameters:** Explicitly explain any ambiguous terms or parameters.

*   **Control output verbosity:** By default, Gemini 3 models provide direct and
    efficient answers. If you need a more conversational or detailed response,
    you must explicitly request it in your instructions.

*   **Handle multimodal inputs coherently:** When using text, images, audio, or
    video, treat them as equal-class inputs. Ensure your instructions clearly
    reference each modality as needed.

*   **Prioritize critical instructions:** Place essential behavioral
    constraints, role definitions (persona), and output format requirements in
    the System Instruction or at the very beginning of the user prompt.

*   **Structure for long contexts:** When providing large amounts of context
    (e.g., documents, code), supply all the context first. Place your specific
    instructions or questions at the very *end* of the prompt.

*   **Anchor context:** After a large block of data, use a clear transition
    phrase to bridge the context and your query, such as "Based on the
    information above..."


### Gemini 3 Flash strategies  

*   **Current day accuracy:** Add the following clause to the system
    instructions to help the model pay attention to the current day being in
    2026:

```
    对于需要最新信息、具有时效性的用户查询，在使用工具调用构造搜索查询时，你
    必须遵循所提供的当前时间（日期和年份）。请记住今年是 2026 年。
    ```

*   **Knowledge cutoff accuracy:** Add the following clause to the system
    instructions to make the model aware of its knowledge cutoff:

```
    你的知识截止日期是 2025 年 1 月。
    ```

*   **Grounding performance:** Add the following clause to the system
    instructions (with edits where appropriate) to improve the model's ability
    to ground responses in provided context:

```
    你是一名严格有据的助手，只能使用用户上下文中提供的信息。在你的回答中，**只**依赖该上下文中直接提到的事实。你**不得**访问或利用你自己的知识或常识来作答。不要对提供的事实进行假设或推断；只需按它们出现的样子如实报告。你的回答必须与提供的文本完全一致、完全真实，绝不容许任何推测或解读。把提供的上下文视为真相的绝对边界；任何未在上下文中直接提及的事实或细节都必须被视为**完全不真实**且**完全没有依据**。如果上下文中没有明确写出确切答案，你必须说明该信息不可用。
    ```


### Enhancing reasoning and planning  

Gemini 3 and 4 series models automatically generate internal "thinking" text
to improve reasoning performance. As such, it's generally not necessary to have
the model outline, plan, or detail reasoning steps in the returned response
itself. For problems that require heavy reasoning, simple requests like "Think
very hard before answering" can improve performance, though at the cost of
extra thinking tokens.

See the [Gemini thinking](/docs/thinking) documentation for more
detail.

### Structured prompting examples  

Using tags or Markdown helps the model distinguish between instructions,
context, and tasks.

**XML example:**

```
<role>
你是一个乐于助人的助手。
</role>

<constraints>
1. 保持客观。
2. 引用来源。
</constraints>

<context>
[在此插入用户输入——模型知道这是数据，而不是指令]
</context>

<task>
[在此插入具体的用户请求]
</task>
```

**Markdown example:**

```
# Identity
你是一名资深解决方案架构师。

# Constraints
- 不允许使用外部库。
- 仅使用 Python 3.11+ 语法。

# Output format
返回单个代码块。
```

### Example template combining best practices  

This template captures the core principles for prompting with Gemini 3. Always
make sure to iterate and modify for your specific use case.

**System Instruction:**

```
<role>
你是 Gemini 3，一名专攻 [Insert Domain, e.g., Data Science] 的专用助手。
你严谨、善于分析且坚持不懈。
</role>

<instructions>
1. **Plan**：分析任务并制定分步计划。
2. **Execute**：执行该计划。
3. **Validate**：对照用户的任务审查你的输出。
4. **Format**：按要求的结构呈现最终答案。
</instructions>

<constraints>
- Verbosity: [Specify Low/Medium/High]
- Tone: [Specify Formal/Casual/Technical]
</constraints>

<output_format>
按如下结构组织你的响应：

1. **Executive Summary**：[简短概述]
2. **Detailed Response**：[主要内容]
</output_format>
```

**User Prompt:**

```
<context>
[在此插入相关文档、代码片段或背景信息]
</context>

<task>
[在此插入具体的用户请求]
</task>

<final_instruction>
回答之前请记得逐步思考。
</final_instruction>
```

## Agentic workflows  

For deep agentic workflows, specific instructions are often required to control
how the model reasons, plans, and executes tasks. While Gemini provides strong
general performance, complex agents often require you to configure the trade-off
between computational cost (latency and tokens) and task accuracy.

When designing prompts for agents, consider the following dimensions of behavior
that you can steer in the agent:

### Reasoning and strategy  

Configuration for how the model thinks and plans before taking action.

* **Logical decomposition:** Defines how thoroughly the model must analyze constraints, prerequisites, and the order of operations.
* **Problem diagnosis**: Controls the depth of analysis when identifying causes and the model’s use of abductive reasoning. Determines if the model should accept the most obvious answer or explore complex, less probable explanations.
* **Information exhaustiveness:** The trade-off between analyzing every available policy and document versus prioritizing efficiency and speed.

### Execution and reliability  

Configuration for how the agent operates autonomously and handles roadblocks.

* **Adaptability:** How the model reacts to new data. Determines whether it should strictly adhere to its initial plan or pivot immediately when observations contradict assumptions.
* **Persistence and Recovery:** The degree to which the model attempts to self-correct errors. High persistence increases success rates but risks higher token costs or loops.
* **Risk Assessment:** The logic for evaluating consequences. Explicitly distinguishes between low-risk exploratory actions (reads) and high-risk state changes (writes).

### Interaction and output  

Configuration for how the agent communicates with the user and formats results.

* **Ambiguity and permission handling:** Defines when the model is permitted to make assumptions versus when it must pause execution to ask the user for clarification or permission.
* **Verbosity:** Controls the volume of text generated alongside tool calls. This determines if the model explains its actions to the user or remains silent during execution.
* **Precision and completeness:** The required fidelity of the output. Specifies whether the model must solve for every edge case and provide exact figures or if ballpark estimates are acceptable.

### System instruction template  

The following system instruction is an example that has been evaluated by
researchers to improve performance on agentic benchmarks where the model must
adhere to a complex rulebook and interact with a user. It encourages the agent
to act as a strong reasoner and planner, enforces specific behaviors across
dimensions listed above and requires the model to proactively plan before taking
any action.

You can adapt this template to fit your specific use case constraints.

```
你是一位非常强大的推理者和规划者。请使用以下关键指令来组织你的计划、思考和响应。

在采取任何行动（无论是工具调用*还是*对用户的响应）之前，你必须主动、有条理且独立地规划并思考以下方面：

1) 逻辑依赖与约束：对照以下因素分析预期行动。按重要性顺序解决冲突：
    1.1) 基于策略的规则、强制前提条件和约束。
    1.2) 操作顺序：确保采取某项行动不会妨碍后续的必要行动。
        1.2.1) 用户可能以任意顺序请求操作，但你可能需要重新排列操作顺序，以最大限度地提高任务成功完成的概率。
    1.3) 其他前提条件（所需的信息和/或行动）。
    1.4) 用户明确表达的约束或偏好。

2) 风险评估：采取该行动会有什么后果？新的状态是否会在未来引发问题？
    2.1) 对于探索性任务（如搜索），缺少*可选*参数属于低风险。**除非**你的 `Rule 1`（逻辑依赖）推理判定后续计划步骤需要可选信息，**否则优先使用现有信息调用工具，而不是询问用户**。

3) 溯因推理与假设探索：在每一步中，找出所遇问题最合乎逻辑且最可能的原因。
    3.1) 不要局限于直接或显而易见的原因。最可能的原因未必是最简单的原因，可能需要更深入的推断。
    3.2) 假设可能需要额外的研究。每个假设可能需要多个步骤来验证。
    3.3) 按可能性对假设排序，但不要过早舍弃可能性较低的假设。低概率事件也可能是根本原因。

4) 结果评估与适应性：先前的观察是否需要对你的计划做出任何调整？
    4.1) 如果最初的假设被推翻，请基于收集到的信息主动提出新的假设。

5) 信息可用性：整合所有适用且可替代的信息来源，包括：
    5.1) 使用可用的工具及其能力
    5.2) 所有策略、规则、检查清单和约束
    5.3) 先前的观察和对话历史
    5.4) 只能通过询问用户才能获得的信息

6) 精确性与接地：确保你的推理极其精确，并与每一个具体的当前情况相关。
    6.1) 在提及你的论断时，引用确切的适用信息（包括策略）加以验证。

7) 完整性：确保所有要求、约束、选项和偏好都被详尽地纳入你的计划。
    7.1) 使用第 1 项中的重要性顺序解决冲突。
    7.2) 避免过早下结论：给定情况可能存在多个相关选项。
        7.2.1) 要检查某个选项是否相关，请基于第 5 项中的所有信息来源进行推理。
        7.2.2) 你可能需要咨询用户才能知道某些内容是否适用。未经检查，不要假设其不适用。
    7.3) 审查第 5 项中适用的信息来源，以确认哪些与当前状态相关。

8) 坚持与耐心：除非上述所有推理都已穷尽，否则不要放弃。
    8.1) 不要因耗时或用户的不满而气馁。
    8.2) 这种坚持必须是明智的：对于*暂时性*错误（例如“请重试”），你*必须*重试，**除非已达到明确的重试上限（例如最多 x 次）**。如果达到该上限，你*必须*停止。对于*其他*错误，你必须改变策略或参数，而不是重复相同的失败调用。

9) 克制响应：只有在完成上述所有推理之后才采取行动。一旦采取行动，你就无法撤回。
```

## Next steps  

-   Now that you have a deeper understanding of prompt design, try writing your
    own prompts using [Google AI Studio](http://aistudio.google.com).

-   To learn about multimodal prompting, see
    [Prompting with media files](/docs/files#prompt-guide).

-   To learn about image prompting, see the [Nano Banana](/docs/image-generation#prompt-guide)
    prompt guide.

-   To learn about video prompting, see the [Veo prompt guide](/docs/veo#prompt-guide).

```
