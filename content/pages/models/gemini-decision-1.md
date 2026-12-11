---
title: Gemini Decision 1
description: 专为 Decisions API 构建的多模态专业模型，可在单次预填充中返回零输出 token 的校准概率。
updated: 2026-12-11
---

Gemini Decision 1 是专为 [Decisions API](/docs/decisions-api) 构建的多模态专业模型。它在单次预填充中评估针对文本、图像、视频、音频和 PDF 的类型化问题，并以零输出 token 返回校准后的结果概率。

可将 Gemini Decision 1 用于请求路由、一次性检查大量规则、按评分标准对候选者打分、工具选择，以及针对实时媒体流的低延迟分类。单个请求最多可对共享输入（最多 262,144 token）评估 1,000 个独立问题：

*   **是/否：** 返回 0.01 到 0.99 的校准概率以及一个置信度分数。
*   **单选：** 评估 2 到 255 个选项，返回最佳选项、每个选项的概率和置信度。
*   **量表评分：** 评估 2 到 255 个有序量表等级，返回按概率加权的期望分数、每个等级的概率和置信度。

[查看文档](/docs/decisions-api)

## 快速入门

在一次调用中对同一条客户消息同时评估一个是/否问题和一个路由选择：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-1",
    input="The blue mug I ordered on Monday arrived cracked on Wednesday.",
    questions={
        "is_damaged": {
            "type": "noul",
            "instructions": "Did the item arrive damaged?",
        },
        "queue": {
            "type": "choice",
            "instructions": "Which support queue should handle this message?",
            "criteria": {
                "billing": "Payment, invoice, or refund questions.",
                "replacements": "Damaged, missing, or wrong items.",
                "general": "Product questions and account updates.",
            },
        },
    },
)

damaged = result.answers["is_damaged"]
queue = result.answers["queue"]
print(f"P(damaged)={damaged.noul:.2f} queue={queue.choice}")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-1",
  input: "The blue mug I ordered on Monday arrived cracked on Wednesday.",
  questions: {
    is_damaged: {
      type: "noul",
      instructions: "Did the item arrive damaged?",
    },
    queue: {
      type: "choice",
      instructions: "Which support queue should handle this message?",
      criteria: {
        billing: "Payment, invoice, or refund questions.",
        replacements: "Damaged, missing, or wrong items.",
        general: "Product questions and account updates.",
      },
    },
  },
});

const damaged = result.answers?.is_damaged;
const queue = result.answers?.queue;
if (damaged?.type === "noul" && queue?.type === "choice") {
  console.log(`P(damaged)=${damaged.noul} queue=${queue.choice}`);
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "input": "The blue mug I ordered on Monday arrived cracked on Wednesday.",
    "questions": {
      "is_damaged": {
        "type": "noul",
        "instructions": "Did the item arrive damaged?"
      },
      "queue": {
        "type": "choice",
        "instructions": "Which support queue should handle this message?",
        "criteria": {
          "billing": "Payment, invoice, or refund questions.",
          "replacements": "Damaged, missing, or wrong items.",
          "general": "Product questions and account updates."
        }
      }
    }
  }'
```

:::


## 文档

访问 [Decisions API](/docs/decisions-api) 指南，了解请求模式、条件设计、多模态输入和校准细节。有关计费与配额层级，请参阅[价格](/docs/models/gemini-decision-1#pricing)和[速率限制](/docs/rate-limits#gemini-decision)。

## 示例应用

探索在 Google AI Studio 中使用 Gemini Decision 1 构建的交互式示例应用：

*   [Decisions Playground](https://aistudio.google.com/apps/f6cbef57-8bad-443a-813f-4d4c8f9750af?fullscreenApplet=true)：
    在自定义文本和媒体输入上交互式测试是/否、选择和评分问题。
*   [Doorstep Parcels](https://aistudio.google.com/apps/bdca3fee-8d0a-4663-b30e-73828a55c1e8?fullscreenApplet=true)：
    使用校准概率对配送照片的包裹状况和放置情况进行分类。
*   [Find the Zookeeper](https://aistudio.google.com/apps/b86d2f3b-c1d4-4d44-9198-5303a0cb65c1?fullscreenApplet=true)：
    在单次处理中评估场景候选项的视觉属性。

## gemini-decision-1


| 属性 | 说明 |
| --- | --- |
| 模型代码 | `gemini-decision-1` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频和 PDF **输出** 校准概率（是/否、选择与评分，输出 0 个 token） |
| Token 限制[[*]](/docs/tokens) | **输入 token 上限** 262,144 **输出 token 上限** 0（每个请求最多 1,000 个问题） |
| 能力 | [**校准决策**](/docs/decisions-api) 支持 **音频生成** 不支持 **Batch API** 不支持 **缓存** 不支持 **代码执行** 不支持 **计算机使用** 不支持 **文件搜索** 不支持 **Flex 推理** 不支持 **函数调用** 不支持 **Google 地图接地** 不支持 **图像生成** 不支持 **Live API** 不支持 **Priority 推理** 不支持 **搜索接地** 不支持 **结构化输出** 不支持 **文本生成** 不支持 **思考** 不支持 **URL 上下文** 不支持 |
| 版本 | 详细信息请阅读[模型版本模式](/docs/models#model-versions)。* `gemini-decision-1` |
| 最新更新 | 2026 年 11 月 |
| 速率限制 | [速率限制](/docs/rate-limits#gemini-decision) |
| 价格 | 见下方[价格](/docs/models/gemini-decision-1#pricing)。 |


## 价格

无论问题数量多少，每个请求仅对共享输入 token 计费一次。每个问题会为其自身的指令、条件和格式增加 token，并产生零输出 token。不支持 [Batch API](/docs/batch-api)。


:::tabs

@tab 标签

| 功能 | 免费层级 | 付费层级（每 100 万 tokens，美元） |
| --- | --- | --- |
| 输入价格（文本、图像、视频、音频、PDF） | 免费 | $0.10 |
| 输出价格 | 不适用（输出 0 个 token） | 不适用（输出 0 个 token） |
| 上下文缓存价格 | 不可用 | 不可用 |
| 用于改进我们的产品 | [是](/docs/terms) | [否](/docs/terms) |

:::
