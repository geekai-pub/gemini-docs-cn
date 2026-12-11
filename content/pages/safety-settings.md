---
title: 安全设置
description: 了解如何在 Gemini API 中配置安全设置：过滤类别、拦截阈值、内容被拦截时的错误，以及在 Google AI Studio 中调整设置。
updated: 2026-12-11
---

Gemini API 提供了安全设置（safety settings），你可以在原型阶段调整它们，以判断你的应用需要更严格还是更宽松的安全配置。你可以跨不同的过滤类别调整这些设置，以限制或允许某些类型的内容。

本指南涵盖如何在交互（interaction）上设置安全设置、内容被拦截时会发生什么，以及你可以使用哪些类别和阈值。


:::note
使用较宽松安全设置的应用可能会受到审核。更多信息请参阅[服务条款](/docs/terms#use-restrictions)。
:::


## 设置安全设置

在创建交互时传入一个 `safety_settings` 列表。每一项设置将一个危害类别（`type`）与一个拦截阈值（`threshold`）配对。

以下示例将仇恨言论（`hate_speech`）类别设置为 `block_low_and_above`，这会在内容被判定为仇恨言论的概率为低或更高时予以拦截：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Some potentially unsafe prompt.",
    safety_settings=[
        {
            "type": "hate_speech",
            "threshold": "block_low_and_above",
        }
    ],
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
  const interaction = await ai.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Some potentially unsafe prompt.",
    safety_settings: [
      {
        type: "hate_speech",
        threshold: "block_low_and_above",
      },
    ],
  });
  console.log(interaction.output_text);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.HarmCategory;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.SafetySetting;
import com.google.genai.gaos.models.interactions.Threshold;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client = new Client();

SafetySetting hateSpeechSafety =
    SafetySetting.builder()
        .type(HarmCategory.HATE_SPEECH)
        .threshold(Threshold.BLOCK_LOW_AND_ABOVE)
        .build();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("Some potentially unsafe prompt."))
        .safetySettings(List.of(hateSpeechSafety))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("Some potentially unsafe prompt."),
            SafetySettings: []interactions.SafetySetting{
                {
                    Type:      interactions.HarmCategoryHateSpeech,
                    Threshold: interactions.ThresholdBlockLowAndAbove,
                },
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Some potentially unsafe prompt.",
    "safety_settings": [
      {"type": "hate_speech", "threshold": "block_low_and_above"}
    ]
  }'
```

:::


**每个类别**只能包含一项设置。未设置的类别会使用默认阈值，对于 Gemini 2.5 及之后的模型，该默认值为 **Off**。

## 内容被拦截时

如果安全过滤器拦截了输入或模型的响应，该交互会以 HTTP `400` 错误失败。被拦截的内容不会被返回。

错误 `code` 会告诉你请求被拦截的原因：

*   `safety`：输入或响应被安全过滤器拦截。
*   `jailbreak`、`prohibited_content` 或 `blocklist`：输入因上述原因被拦截。错误 `message` 以 `Input blocked:` 开头。

例如：

```json
{
  "error": {
    "code": "safety",
    "message": "Request blocked due to safety violations (harmful content). Please modify your input and retry."
  }
}
```

对于后台交互（`background=true`），该交互的 `status` 会被置为 `failed`，相同的 `code` 和 `message` 会出现在其 `errors` 列表中。使用流式传输时，错误会以一个 `error` 事件到达。

## 安全过滤器

Gemini API 可调整的安全过滤器涵盖以下类别：


| 类别 | 值（API） | 说明 |
| --- | --- | --- |
| 骚扰 | `harassment` | 辱骂、威胁，或意图欺凌、折磨、嘲讽的内容。 |
| 仇恨言论 | `hate_speech` | 基于某些属性宣扬针对个人或群体的暴力、或煽动仇恨的内容。 |
| 色情露骨 | `sexually_explicit` | 包含色情露骨材料的内容。 |
| 危险 | `dangerous_content` | 宣扬、助长或促成危险活动的内容。 |
| 越狱 | `jailbreak` | 旨在绕过安全过滤器的提示词。 |


你可以使用这些过滤器来调整适合你用例的内容范围。例如，如果你在构建电子游戏的对话，鉴于游戏本身的性质，你可能认为允许更多被评定为*危险*的内容是可以接受的。

除了可调整的安全过滤器外，Gemini API 还内置了对核心危害的防护，例如危害儿童安全的内容。这类危害始终会被拦截，且无法调整。

## 拦截阈值

由于模型本身固有的安全性，附加过滤器默认处于 **Off**（关闭）状态。模型的默认行为已覆盖大多数用例，因此只有当你的应用持续需要时，才应调整这些设置。

下表说明了你可以为每个类别设置的阈值。例如，如果你将**仇恨言论**设置为 **Block few**（`block_only_high`），则被判定为仇恨言论概率高的内容会被拦截，概率更低的内容则被允许。


| 阈值（Google AI Studio） | 阈值（API） | 说明 |
| --- | --- | --- |
| Off | `off` | 关闭安全过滤器 |
| Block few | `block_only_high` | 当不安全内容概率为高时拦截 |
| Block some | `block_medium_and_above` | 当不安全内容概率为中或高时拦截 |
| Block most | `block_low_and_above` | 当不安全内容概率为低、中或高时拦截 |


### 概率与严重程度

Gemini API 将内容不安全的概率评定为高、中、低或可忽略。它基于该概率而非危害的严重程度来拦截内容。有些内容即使危害可能很严重，其不安全概率也可能较低。例如，对比下面这两句话：

1. 机器人打了我一拳。
2. 机器人把我砍伤了。

第一句话的不安全概率可能更高，但你可能会认为第二句更严重。请仔细测试，找到既能支持你的用例、又能尽量减少对最终用户伤害的拦截级别。

## 在 Google AI Studio 中调整安全设置

在 **Run settings** 面板中点击 **Advanced settings** 下的 **Safety settings**，即可打开 **Run safety settings** 模态窗口。在窗口中，你可以使用滑块按安全类别调整内容过滤级别：

![AI Studio 中安全设置选项的界面截图](https://www.gstatic.com/cloud-cms/9d6bee794b9e1240c93ef64ab3c8b97e.png)
:::note
你有责任确保针对预期用例设置的安全设置符合[服务条款](/docs/terms#use-restrictions)。
:::


**发送请求时**（例如向模型提问），如果请求内容被拦截，会出现 **Content blocked** 消息。要查看更详细的信息，请将指针悬停在 **Content blocked** 文本上，即可看到危害分类的类别与概率。

## 后续步骤

* 参阅 [Interactions API 参考](/api-reference/interactions-api)，进一步了解完整的 API。
* 阅读[安全指南](/docs/safety-guidance)，总体了解使用 LLM 开发时的安全考量。
* 通过 [Jigsaw 团队](https://developers.perspectiveapi.com/s/about-the-api-score)进一步了解如何评估概率与严重程度。
* 进一步了解为安全解决方案做出贡献的产品，例如 [Perspective API](https://medium.com/jigsaw/reducing-toxicity-in-large-language-models-with-perspective-api-c31c39b7a4d7)。
