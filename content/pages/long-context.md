---
title: 长上下文
description: 了解 Gemini 百万级 token 上下文窗口的工作原理、典型用例、优化手段与局限。
updated: 2026-12-11
---

许多 Gemini 模型都配备 100 万 token 或更大的上下文窗口。
过去，大语言模型（LLM）能一次性传给模型的文本（或 token）数量曾受到显著限制。
Gemini 的长上下文窗口解锁了许多新的用例和开发者范式。

你已有的用于[文本生成](/docs/text-generation)或[多模态输入](/docs/image-understanding)等场景的代码，
无需任何改动即可配合长上下文使用。

本文档概述了使用 1M 乃至更多 token 上下文窗口的模型所能实现的能力。本页简要介绍
上下文窗口，并探讨开发者应如何看待长上下文、
长上下文的各种真实世界用例，以及优化长上下文使用的方法。

特定模型的上下文窗口大小，请参阅
[模型](/docs/models)页面。

## 什么是上下文窗口？

使用 Gemini 模型的基本方式是向模型传入信息（上下文），随后由模型生成响应。上下文窗口
可以类比为短期记忆。一个人的短期记忆能存储的信息量是有限的，
生成式模型也是如此。

在 Gemini 4（`gemini-4-carbon`、`gemini-4-argon`、`gemini-4-neon` 和 `gemini-4-hydrogen`）中，1M token 的上下文窗口**由输入、思考和输出 token 共享**，模型可以借助[长解码](/docs/long-decode)最多生成 1M 输出 token。如果你的输入 token 加上 `max_output_tokens` 超过 1,048,576 token，API 会自动把输出上限压到上下文窗口的剩余空间（`1,048,576` 减去你的输入 token）。更早的 Gemini 3 和 2.5 模型则使用独立的 1M 输入预算和 64K 输出预算。

你可以阅读[生成式模型指南](/docs/prompting-strategies)了解更多模型工作原理。

## 长上下文入门

早期版本的生成式模型一次只能处理 8,000
个 token。更新的模型将这一限制推进到 32,000 甚至
128,000 个 token。Gemini 是第一个能接受 100 万 token 的模型。

在实际场景中，100 万 token 大约相当于：

- 50,000 行代码（按每行 80 个字符的标准）
- 你在过去 5 年中发送的所有文本消息
- 8 本平均篇幅的英文小说
- 200 多集平均时长播客节目的转录文本

许多其他模型常见的较受限上下文窗口，往往需要采用各种策略，
例如任意丢弃旧消息、对内容做摘要、配合向量数据库使用 RAG，或过滤提示词以节省 token。

这些技术在特定场景中仍有价值，但 Gemini 广阔的上下文窗口带来了更直接的思路：
把所有相关信息一次性提供进去。由于 Gemini 模型在构建之初就针对海量
上下文能力进行了专门设计，它们展现出强大的上下文内学习能力。例如，
仅使用上下文内的教学材料（一本 500 页的参考语法书、一本词典，以及约 400 个平行句），Gemini
[学会了翻译](https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)
英语到 Kalamang——一种使用者不足 200 人的巴布亚语言——其质量与使用相同材料的人类学习者相当。
这体现了 Gemini 长上下文带来的范式转变，
通过强大的上下文内学习开启了新的可能性。

## 长上下文用例

尽管大多数生成式模型的标准用例仍然是文本输入，Gemini 模型家族却带来了多模态用例的新范式。
这些模型可以原生理解文本、视频、音频和图像。它们还配套提供
[可接收多种多模态文件类型的 Gemini API](/docs/files#prompt-guide)，
以便使用。

### 长文本

事实证明，文本是支撑 LLM 诸多发展势头的那一层智能。如前所述，
LLM 的大部分实际限制来自于上下文窗口不够大，无法完成某些
任务。这促成了检索增强生成（RAG）等技术的迅速普及，这些技术会动态
为模型提供相关的上下文信息。如今，随着上下文窗口越来越大，
新的技术不断涌现，解锁了新的用例。

基于文本的长上下文的一些新兴和标准用例包括：

- 对大规模文本语料做摘要

  -   过去使用较小上下文模型做摘要时，需要在向模型传入新 token 的过程中
      采用滑动窗口或其他技术来保留先前章节的状态

- 问答

  -   历史上，由于可用上下文有限且模型的事实召回能力较低，
      这只能通过 RAG 实现

- 智能体工作流

  -   文本是智能体记录自己已完成什么、还需要做什么的基础；
      缺乏关于世界和智能体目标的信息，会限制智能体的可靠性


[多样本上下文内学习（many-shot in-context learning）](https://arxiv.org/pdf/2404.11018)是长上下文模型解锁的最独特能力之一。
研究表明，把常见的「单样本」或「少样本」示例范式——即向模型展示一个或少量任务示例——
扩展到数百、数千甚至数十万个示例，可以带来新的模型能力。这种多样本方法
也被证明与针对特定任务微调过的模型表现相近。对于
Gemini 模型表现尚不足以投入生产的用例，你可以尝试多样本方法。正如你稍后在
长上下文优化部分会了解到的，上下文缓存让这类高输入 token 的工作负载在经济上更加可行，某些情况下
延迟甚至更低。

### 长视频

视频内容的价值长期以来受限于这种媒介本身的可访问性。视频难以快速浏览，
转录文本常常无法捕捉视频中的细微之处，而且大多数工具无法同时处理图像、文本和
音频。借助 Gemini，长上下文的文本能力转化为对多模态输入进行推理、
并以持续稳定的表现回答问题的能力。

视频长上下文的一些新兴和标准用例包括：

- 视频问答

- 视频记忆，如 [Google 的 Project Astra](https://deepmind.google/technologies/gemini/project-astra/) 所示

- 视频字幕生成

- 视频推荐系统，通过新的多模态理解来丰富现有元数据

- 视频定制，通过分析一批数据及其关联的视频
  元数据，然后剪掉与观众无关的视频片段

- 视频内容审核

- 实时视频处理


处理视频时，务必考虑[视频是如何
被处理成 token 的](/docs/tokens#video)，这会影响
计费和使用限制。你可以在
[提示词指南](/docs/files#prompt-guide)中进一步了解如何基于视频文件编写提示词。

### 长音频

Gemini 模型是首批能够理解音频的原生多模态大语言模型。
过去，典型的开发者工作流需要把多个领域特定模型串联起来，例如
语音转文本模型和文本到文本模型，才能处理音频。这会因多次往返请求
带来额外的延迟，并且通常因多模型架构彼此割裂而降低性能。

音频上下文的一些新兴和标准用例包括：

- 实时转录与翻译
- 播客 / 视频问答
- 会议转录与摘要
- 语音助手

你可以在[提示词指南](/docs/files#prompt-guide)中进一步了解如何基于音频文件编写提示词。

## 长上下文优化

长上下文工作负载最主要的优化手段是
[上下文缓存](/docs/caching)。当应用反复查询大型
PDF、代码库或视频时，每一轮都重新发送这些 token 会推高输入
成本。

在 Gemini 4 模型上，[隐式缓存](/docs/caching#implicit-caching)会在
共享的提示词前缀达到 4,096 token 后自动启用。命中的前缀可享受
95% 的输入 token 折扣，且没有存储费用、无需编写缓存生命周期代码。
用 [Files API](/docs/files) 一次性上传可复用的文件，把它们放在
可变查询文本之前，并在多轮之间保持顺序固定。关于缓存已上传媒体的更多
指导，请参阅
[Files API 与多模态上下文](/docs/caching#files-api)。

以下示例一次性上传两个 PDF，并在每次提问前按固定顺序放置它们。在第二次调用时检查
`usage.total_cached_tokens`，以确认缓存命中：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

# Upload reusable files once with the Files API.
manual = client.files.upload(file="manual.pdf")
appendix = client.files.upload(file="appendix.pdf")

# Keep the system instruction and file order fixed across turns.
system_instruction = "Answer questions concisely using only the uploaded documents."
shared_files = [
    {"type": "document", "uri": manual.uri, "mime_type": manual.mime_type},
    {"type": "document", "uri": appendix.uri, "mime_type": appendix.mime_type},
]

for question in [
    "Summarize the refund policy.",
    "List the regional SLA terms in the appendix.",
]:
    interaction = client.interactions.create(
        model="gemini-4-neon",
        system_instruction=system_instruction,
        input=[*shared_files, {"type": "text", "text": question}],
    )
    print("Answer:", interaction.output_text)
    print("Cached tokens:", interaction.usage.total_cached_tokens or 0)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
  // Upload reusable files once with the Files API.
  const manual = await ai.files.upload({
    file: "manual.pdf",
    config: { mimeType: "application/pdf" },
  });
  const appendix = await ai.files.upload({
    file: "appendix.pdf",
    config: { mimeType: "application/pdf" },
  });

  // Keep the system instruction and file order fixed across turns.
  const systemInstruction =
    "Answer questions concisely using only the uploaded documents.";
  const sharedFiles = [
    { type: "document", uri: manual.uri, mime_type: manual.mimeType },
    { type: "document", uri: appendix.uri, mime_type: appendix.mimeType },
  ];

  const questions = [
    "Summarize the refund policy.",
    "List the regional SLA terms in the appendix.",
  ];

  for (const question of questions) {
    const interaction = await ai.interactions.create({
      model: "gemini-4-neon",
      system_instruction: systemInstruction,
      input: [...sharedFiles, { type: "text", text: question }],
    });
    console.log("Answer:", interaction.output_text);
    console.log("Cached tokens:", interaction.usage?.total_cached_tokens ?? 0);
  }
}

await main();
```

@tab REST

```bash
upload_pdf() {
  local path="$1"
  local num_bytes
  num_bytes=$(wc -c < "$path" | tr -d ' ')

  local upload_url
  upload_url=$(jq -n --arg name "$path" '{file: {display_name: $name}}' \
    | curl -s -D - -o /dev/null -X POST "https://generativelanguage.googleapis.com/upload/v1beta/files" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "X-Goog-Upload-Protocol: resumable" \
        -H "X-Goog-Upload-Command: start" \
        -H "X-Goog-Upload-Header-Content-Length: $num_bytes" \
        -H "X-Goog-Upload-Header-Content-Type: application/pdf" \
        -H "Content-Type: application/json" \
        -d @- \
    | grep -i '^x-goog-upload-url:' | awk '{print $2}' | tr -d '\r')

  curl -s -X POST "$upload_url" \
    -H "Content-Length: $num_bytes" \
    -H "X-Goog-Upload-Offset: 0" \
    -H "X-Goog-Upload-Command: upload, finalize" \
    --data-binary "@$path" | jq -r '.file.uri'
}

# Upload reusable files once with the Files API.
MANUAL_URI=$(upload_pdf "manual.pdf")
APPENDIX_URI=$(upload_pdf "appendix.pdf")
SYSTEM_INSTRUCTION="Answer questions concisely using only the uploaded documents."

# Keep the system instruction and file order fixed before each variable query.
for QUESTION in \
  "Summarize the refund policy." \
  "List the regional SLA terms in the appendix."
do
  jq -n \
    --arg sys "$SYSTEM_INSTRUCTION" \
    --arg manual "$MANUAL_URI" \
    --arg appendix "$APPENDIX_URI" \
    --arg q "$QUESTION" \
    '{
      model: "gemini-4-neon",
      system_instruction: $sys,
      input: [
        { type: "document", uri: $manual, mime_type: "application/pdf" },
        { type: "document", uri: $appendix, mime_type: "application/pdf" },
        { type: "text", text: $q }
      ]
    }' \
  | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Content-Type: application/json" \
      -d @- \
  | jq '{cached_tokens: (.usage.total_cached_tokens // 0)}'
done
```

:::


**Gemini 3 与 Gemini 2.5** 模型在 `generateContent` 上还支持
[显式缓存](/docs/caching?generate-content=true#explicit-caching)，
如果你需要自定义 TTL 并按比例计收存储费用。

## 长上下文的局限

在本指南的若干小节中，我们谈到了 Gemini 模型在各类「大海捞针」检索评估中
如何取得高性能。这些测试考察的是最基本的设置：你只有一个要寻找的针。
当你可能有多个「针」或多条要查找的具体信息时，模型的表现
就没有同样的准确度了。性能会随上下文不同而在很大范围内波动。这一点
值得重视，因为在正确检索信息与成本之间存在固有的权衡。单次查询你或许能获得约 99% 的准确率，
但每次发送该查询都必须支付输入 token 的成本。因此，如果要检索 100
条信息，又需要 99% 的性能，你可能需要发送 100 次请求。这是一个很好的例子，
说明上下文缓存可以在保持高性能的同时，显著降低使用 Gemini 模型的
成本。

## 常见问题

### 在上下文窗口中，我的查询放在哪里最合适？

在大多数情况下，尤其是总上下文很长时，把查询 / 问题放在
提示词末尾（在所有其他上下文之后），模型的表现会更好。

### 给查询增加更多 token 会损害模型性能吗？

一般来说，如果不需要把某些 token 传给模型，最好就不要传。不过，
如果你有一大块包含某些信息的 token，并想就这些信息提问，模型
完全有能力提取出这些信息（在许多情况下准确率可达 99%）。

### 如何降低长上下文查询的成本？

如果你有一组类似的 token / 上下文需要反复使用多次，
[上下文缓存](/docs/caching)可以帮助降低针对这些信息提问的相关
成本。

### 上下文长度会影响模型延迟吗？

任何请求都有一定量的固定延迟，与规模无关，
但一般来说更长的查询会有更高的延迟（首 token 时间）。
