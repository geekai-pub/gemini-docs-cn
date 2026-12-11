---
title: 计算机使用
description: 使用 Computer Use 工具构建浏览器、移动端与桌面控制智能体：工作原理、实现步骤、支持的环境、动作列表、安全策略与模型版本。
updated: 2026-12-11
---

Computer Use 工具让你构建能够交互并自动化任务的浏览器、移动端与桌面控制智能体。借助截图，模型可以"看到"计算机屏幕，并通过生成鼠标点击、键盘输入等具体 UI 动作来"行动"。与函数调用类似，你需要自行实现客户端执行环境，以接收并执行 Computer Use 动作。

受支持的模型列表参见[模型版本](/docs/computer-use#model-versions)。Gemini 4 与 Gemini 3.x 模型支持若干高级能力：

* **多环境支持：** 可为[浏览器、移动端与桌面](/docs/computer-use#supported-environments)环境构建智能体。
* **带意图（intent）的精简动作：** 每个动作都包含 `intent` 字段，说明模型采取该步骤的推理依据。
* **可配置的安全策略：** 通过内置策略类别与覆盖项精细调整[安全行为](/docs/computer-use#safety-policies)。
* **提示词注入检测：** 可选择启用[截图扫描](/docs/computer-use#prompt-injection)，以检测隐藏的对抗性指令。

借助 Computer Use，你可以构建这样的智能体：

* 自动完成网站上重复的数据录入或表单填写。
* 对 Web 应用与用户流程执行自动化测试
* 在多个网站开展调研（例如从电商网站收集商品信息、价格与评价，为购买决策提供依据）

下面是一个最小示例：初始化客户端，并在启用 `computer_use` 工具（浏览器环境）的情况下向模型发送提示词：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Search for 'Gemini API' on Google.",
    tools=[{"type": "computer_use", "environment": "browser"}]
)

print(interaction)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from '@google/genai';

const ai = new GoogleGenAI();

const interaction = await ai.interactions.create({
  model: 'gemini-4-hydrogen',
  input: "Search for 'Gemini API' on Google.",
  tools: [{ type: "computer_use", environment: "browser" }]
});

console.log(interaction);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.ComputerUse;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.EnvironmentEnum;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.of("Search for 'Gemini API' on Google."))
        .tools(
            Arrays.asList(
                ComputerUse.builder().environment(EnvironmentEnum.BROWSER).build()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

System.out.println(interaction);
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
            Input: interactions.NewInteractionsInput("Search for 'Gemini API' on Google."),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.ComputerUse{
                    Environment: interactions.EnvironmentEnumBrowser.ToPointer(),
                }),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println(res.Interaction)
}
```

:::


:::note
Computer Use 可能存在错误与安全漏洞。对于重要任务，我们建议你密切监督；同时请避免把 Computer Use 能力用于涉及关键决策、敏感数据或严重错误无法纠正的操作。我们鼓励你阅读[安全最佳实践](/docs/computer-use#safety-best-practices)、[禁止使用政策](https://policies.google.com/terms/generative-ai/use-policy)以及 [Gemini API 附加服务条款](/docs/terms)。
:::


## Computer Use 的工作原理

要使用 Computer Use 模型构建智能体，你需要在应用与 API 之间建立一个持续循环。以下是你代码在每个步骤要做的事：

1. [**向模型发送请求**](/docs/computer-use#send-request)
   *  你的应用发送一个 API 请求，其中包含 Computer Use 工具、你的配置设置（例如目标环境）、用户的提示词，以及当前屏幕的截图。

2. [**接收模型响应**](/docs/computer-use#model-response)
   *  模型分析屏幕与提示词，返回一个响应，其中包含表示某个 UI 动作（例如点击、滚动或按键）的建议 `function_call`。
   *   对于 **Gemini 4 与 Gemini 3.x 模型**，响应还会包含解释模型为何选择该动作的推理 `intent`。
   *  响应中还可能包含来自内部安全系统的 `safety_decision`，其将动作归类为普通/允许（regular/allowed）、`require_confirmation`（需要用户批准）或已拦截（blocked）。

3. [**执行收到的动作**](/docs/computer-use#execute-actions)
   *  如果动作被允许（或用户确认了该动作），你的客户端代码会解析 `function_call`，把归一化坐标缩放到与你的视口匹配，并使用自动化工具（例如 Playwright）在目标环境中执行该动作。如果动作被拦截，客户端应停止执行或处理这次中断。

4. [**捕获新的环境状态**](/docs/computer-use#capture-state)
   *  动作执行完成后，你的应用会截取一张新截图，并把它作为 `function_result` 发回模型，以请求下一步。


此后该流程从第 2 步开始重复，不断向模型索取下一个动作，直到任务完成或终止。

![](https://www.gstatic.com/cloud-cms/1360b1ef687451ea91ed7780b9766e90.png)

## 如何实现 Computer Use

在使用 Computer Use 工具构建之前，你需要先准备好：

* **安全的执行环境：** 在沙箱 VM 或容器中运行智能体，将其与宿主机系统隔离并限制潜在影响。[参考实现](https://github.com/google/computer-use-preview/)中包含一个开箱即可用的基于 Docker 的沙箱，可作为起点。
* **客户端动作处理器：** 实现客户端逻辑，用于执行坐标、输入文本以及截取屏幕。

下面的示例使用 Web 浏览器作为执行环境，并以 [Playwright](https://playwright.dev/) 作为客户端处理器。

### 0. 设置 Playwright

首先，安装所需的软件包：

```bash
pip install google-genai playwright
playwright install chromium
```

然后，初始化一个用于执行的 Playwright 浏览器实例：

```python
from playwright.sync_api import sync_playwright

# 1. Configure screen dimensions for the target environment
SCREEN_WIDTH = 1440
SCREEN_HEIGHT = 900

# 2. Start the Playwright browser
# In production, utilize a sandboxed environment.
playwright = sync_playwright().start()
# Set headless=False to see the actions performed on your screen
browser = playwright.chromium.launch(headless=False)

# 3. Create a context and page with the specified dimensions
context = browser.new_context(
    viewport={"width": SCREEN_WIDTH, "height": SCREEN_HEIGHT}
)
page = context.new_page()

# 4. Navigate to an initial page to start the task
page.goto("https://www.google.com")

# The 'page', 'SCREEN_WIDTH', and 'SCREEN_HEIGHT' variables
# will be used in the steps below.
```

### 1. 向模型发送请求

初始化客户端库并配置 Computer Use 工具。注意，发起请求时无需指定显示尺寸；模型预测的像素坐标会按屏幕的高度与宽度缩放。


:::tabs

@tab Python

使用 `google-genai` Python SDK（版本 `2.7.0` 或更高）配置一个面向浏览器环境的请求：

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model='gemini-4-hydrogen',
    input="Find a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th",
    tools=[
        {
            "type": "computer_use",
            "environment": "browser",
            "enable_prompt_injection_detection": True
        }
    ]
)

print(interaction)
```

@tab JavaScript

使用 `@google/genai` Node.js SDK 配置一个面向浏览器环境的请求：

```javascript
import { GoogleGenAI } from '@google/genai';

const ai = new GoogleGenAI();

const interaction = await ai.interactions.create({
  model: 'gemini-4-hydrogen',
  input: "Find a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th",
  tools: [
    {
      type: "computer_use",
      environment: "browser",
      enable_prompt_injection_detection: true
    }
  ]
});

console.log(interaction);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.ComputerUse;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.EnvironmentEnum;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(
            InteractionsInput.of(
                "Find a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th"))
        .tools(
            Arrays.asList(
                ComputerUse.builder()
                    .environment(EnvironmentEnum.BROWSER)
                    .enablePromptInjectionDetection(true)
                    .build()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

System.out.println(interaction);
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
            Input: interactions.NewInteractionsInput("Find a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th"),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.ComputerUse{
                    Environment:                    interactions.EnvironmentEnumBrowser.ToPointer(),
                    EnablePromptInjectionDetection: genai.Ptr(true),
                }),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println(res.Interaction)
}
```

@tab REST

使用 curl 发送请求：

```shell
curl -X POST \
  "https://generativelanguage.googleapis.com/v1/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Find me a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th. Start by navigating directly to flights.google.com",
    "tools": [
      {
        "type": "computer_use",
        "environment": "browser",
        "enable_prompt_injection_detection": true
      }
    ]
  }'
```

:::


### 2. 接收模型响应

模型响应会给出一个函数调用，其中包含坐标以及解释该动作的定制化推理意图：

```json
{
  "steps": [
    {
      "type": "function_call",
      "name": "click",
      "arguments": {
        "x": 450,
        "y": 120,
        "intent": "Click the search box to type the destination."
      }
    }
  ]
}
```

### 3. 执行收到的动作

你的应用必须解析响应中的坐标，把归一化的 1000x1000 坐标进行缩放，然后执行该动作：


:::tabs

@tab Python

```python
from typing import Any, List, Tuple
import time

def denormalize_x(x: int, screen_width: int) -> int:
    """Convert normalized x coordinate (0-1000) to actual pixel coordinate."""
    return int(x / 1000 * screen_width)

def denormalize_y(y: int, screen_height: int) -> int:
    """Convert normalized y coordinate (0-1000) to actual pixel coordinate."""
    return int(y / 1000 * screen_height)

def execute_function_calls(interaction, page, screen_width, screen_height):
    results = []
    function_calls = [
        step for step in interaction.steps if step.type == "function_call"
    ]

    for function_call in function_calls:
        action_result = {}
        fname = function_call.name
        args = function_call.arguments
        print(f"  -> Executing: {fname} (Intent: {args.get('intent', 'N/A')})")

        try:
            if fname == "open_app":
                pass # Handled / already open
            elif fname in ("click", "double_click", "triple_click", "middle_click", "right_click", "move", "long_press"):
                actual_x = denormalize_x(args["x"], screen_width)
                actual_y = denormalize_y(args["y"], screen_height)

                if fname == "click":
                    page.mouse.click(actual_x, actual_y)
                elif fname == "double_click":
                    page.mouse.dblclick(actual_x, actual_y)
                elif fname == "right_click":
                    page.mouse.click(actual_x, actual_y, button="right")
                elif fname == "middle_click":
                    page.mouse.click(actual_x, actual_y, button="middle")
                elif fname == "move":
                    page.mouse.move(actual_x, actual_y)
            elif fname == "type":
                actual_x = denormalize_x(args["x"], screen_width) if "x" in args else None
                actual_y = denormalize_y(args["y"], screen_height) if "y" in args else None
                text = args["text"]
                press_enter = args.get("press_enter", False)

                if actual_x is not None and actual_y is not None:
                    page.mouse.click(actual_x, actual_y)
                # Clear field first
                page.keyboard.press("Meta+A")
                page.keyboard.press("Backspace")
                page.keyboard.type(text)
                if press_enter:
                    page.keyboard.press("Enter")
            elif fname == "navigate":
                page.goto(args["url"])
            elif fname == "go_back":
                page.go_back()
            elif fname == "go_forward":
                page.go_forward()
            elif fname == "wait":
                time.sleep(args.get("seconds", 1))
            else:
                print(f"Warning: Custom or unhandled function {fname}")

            page.wait_for_load_state(timeout=5000)
            time.sleep(1)

        except Exception as e:
            print(f"Error executing {fname}: {e}")
            action_result = {"error": str(e)}

        results.append((fname, function_call.id, action_result))

    return results
```

@tab JavaScript

```javascript
function denormalizeX(x, screenWidth) {
    // Convert normalized x coordinate (0-1000) to actual pixel coordinate.
    return Math.floor((x / 1000) * screenWidth);
}

function denormalizeY(y, screenHeight) {
    // Convert normalized y coordinate (0-1000) to actual pixel coordinate.
    return Math.floor((y / 1000) * screenHeight);
}

async function executeFunctionCalls(interaction, page, screenWidth, screenHeight) {
    const results = [];
    const functionCalls = interaction.steps.filter(step => step.type === "function_call");

    for (const functionCall of functionCalls) {
        const actionResult = {};
        const fname = functionCall.name;
        const args = functionCall.arguments;
        console.log(`  -> Executing: ${fname} (Intent: ${args.intent || 'N/A'})`);

        try {
            if (fname === "open_app") {
                // Handled / already open
            } else if (["click", "double_click", "triple_click", "middle_click", "right_click", "move", "long_press"].includes(fname)) {
                const actualX = denormalizeX(args.x, screenWidth);
                const actualY = denormalizeY(args.y, screenHeight);

                if (fname === "click") {
                    await page.mouse.click(actualX, actualY);
                } else if (fname === "double_click") {
                    await page.mouse.dblclick(actualX, actualY);
                } else if (fname === "right_click") {
                    await page.mouse.click(actualX, actualY, { button: "right" });
                } else if (fname === "middle_click") {
                    await page.mouse.click(actualX, actualY, { button: "middle" });
                } else if (fname === "move") {
                    await page.mouse.move(actualX, actualY);
                }
            } else if (fname === "type") {
                const actualX = args.x !== undefined ? denormalizeX(args.x, screenWidth) : null;
                const actualY = args.y !== undefined ? denormalizeY(args.y, screenHeight) : null;
                const text = args.text;
                const pressEnter = args.press_enter || false;

                if (actualX !== null && actualY !== null) {
                    await page.mouse.click(actualX, actualY);
                }
                // Clear field first
                await page.keyboard.press("Meta+A");
                await page.keyboard.press("Backspace");
                await page.keyboard.type(text);
                if (pressEnter) {
                    await page.keyboard.press("Enter");
                }
            } else if (fname === "navigate") {
                await page.goto(args.url);
            } else if (fname === "go_back") {
                await page.goBack();
            } else if (fname === "go_forward") {
                await page.goForward();
            } else if (fname === "wait") {
                await new Promise(resolve => setTimeout(resolve, (args.seconds || 1) * 1000));
            } else {
                console.log(`Warning: Custom or unhandled function ${fname}`);
            }

            await page.waitForLoadState('load', { timeout: 5000 }).catch(() => {});
            await new Promise(resolve => setTimeout(resolve, 1000));
        } catch (e) {
            console.log(`Error executing ${fname}: ${e}`);
            actionResult.error = e.message;
        }

        results.push([fname, functionCall.id, actionResult]);
    }

    return results;
}
```

@tab Java

```java
import com.google.genai.gaos.models.interactions.FunctionCallStep;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.Step;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class ActionExecutor {
  int denormalizeX(int x, int screenWidth) {
    return (int) (x / 1000.0 * screenWidth);
  }

  int denormalizeY(int y, int screenHeight) {
    return (int) (y / 1000.0 * screenHeight);
  }

  List<Map<String, Object>> executeFunctionCalls(
      Interaction interaction, int screenWidth, int screenHeight) {
    List<Map<String, Object>> results = new ArrayList<>();

    for (Step step : interaction.steps().orElse(Collections.emptyList())) {
      if (step instanceof FunctionCallStep) {
        FunctionCallStep functionCall = (FunctionCallStep) step;
        String fname = functionCall.name().orElse("");
        Map<String, Object> args = functionCall.arguments().orElse(Collections.emptyMap());
        Map<String, Object> actionResult = new HashMap<>();

        System.out.println(
            "  -> Executing: " + fname + " (Intent: " + args.getOrDefault("intent", "N/A") + ")");

        try {
          if (fname.equals("click")) {
            int actualX = denormalizeX(((Number) args.get("x")).intValue(), screenWidth);
            int actualY = denormalizeY(((Number) args.get("y")).intValue(), screenHeight);
            // Perform mouse click at (actualX, actualY) using your browser automation library
          } else if (fname.equals("type")) {
            String text = (String) args.get("text");
            // Type text into active element using your browser automation library
          } else if (fname.equals("navigate")) {
            String url = (String) args.get("url");
            // Navigate browser to url
          }
        } catch (Exception e) {
          actionResult.put("error", e.getMessage());
        }

        Map<String, Object> entry = new HashMap<>();
        entry.put("name", fname);
        entry.put("callId", functionCall.id().orElse(""));
        entry.put("result", actionResult);
        results.add(entry);
      }
    }
    return results;
  }
}
```

@tab Go

```go
package main

import (
    "fmt"

    "google.golang.org/genai/interactions/models/interactions"
)

func denormalizeX(x, screenWidth int) int {
    return int(float64(x) / 1000.0 * float64(screenWidth))
}

func denormalizeY(y, screenHeight int) int {
    return int(float64(y) / 1000.0 * float64(screenHeight))
}

func executeFunctionCalls(interaction *interactions.Interaction, screenWidth, screenHeight int) []map[string]any {
    var results []map[string]any

    for _, step := range interaction.Steps {
        if functionCall := step.FunctionCallStep; functionCall != nil {
            fname := functionCall.Name
            args := functionCall.Arguments
            actionResult := map[string]any{}

            intent := args["intent"]
            if intent == nil {
                intent = "N/A"
            }
            fmt.Printf("  -> Executing: %s (Intent: %v)\n", fname, intent)

            switch fname {
            case "click":
                xVal, _ := args["x"].(float64)
                yVal, _ := args["y"].(float64)
                actualX := denormalizeX(int(xVal), screenWidth)
                actualY := denormalizeY(int(yVal), screenHeight)
                _ = actualX
                _ = actualY
                // Perform mouse click at (actualX, actualY) using your browser automation library
            case "type":
                text, _ := args["text"].(string)
                _ = text
                // Type text into active element using your browser automation library
            case "navigate":
                url, _ := args["url"].(string)
                _ = url
                // Navigate browser to url
            }

            results = append(results, map[string]any{
                "name":   fname,
                "callId": functionCall.ID,
                "result": actionResult,
            })
        }
    }
    return results
}

func main() {
    // Example helper usage with an Interaction response
}
```

:::


### 4. 捕获新的环境状态

执行动作后，把函数执行结果发回模型，使其能够利用这些信息生成下一个动作。如果执行了多个动作（并行调用），你必须在后续的用户轮次中为每一个动作各发送一个 `function_result`。


:::tabs

@tab Python

```python
import json
import base64

def get_function_responses(page, results):
    screenshot_bytes = page.screenshot(type="png")
    current_url = page.url
    function_responses = []
    for name, call_id, result in results:
        function_responses.append({
            "type": "function_result",
            "name": name,
            "call_id": call_id,
            "result": [
                {
                    "type": "text",
                    "text": json.dumps({"url": current_url, **result})
                },
                {
                    "type": "image",
                    "data": base64.b64encode(screenshot_bytes).decode("utf-8"),
                    "mime_type": "image/png"
                }
            ]
        })
    return function_responses
```

@tab JavaScript

```javascript
async function getFunctionResponses(page, results) {
    const screenshotBuffer = await page.screenshot({ type: 'png' });
    const screenshotBase64 = screenshotBuffer.toString('base64');
    const currentUrl = page.url();
    const functionResponses = [];

    for (const [name, callId, result] of results) {
        functionResponses.push({
            type: "function_result",
            name: name,
            call_id: callId,
            result: [
                {
                    type: "text",
                    text: JSON.stringify({ url: currentUrl, ...result })
                },
                {
                    type: "image",
                    data: screenshotBase64,
                    mime_type: "image/png"
                }
            ]
        });
    }
    return functionResponses;
}
```

一旦你定义好如何捕获并格式化环境状态，就可以把所有这些步骤组合成一个持续执行的循环。

@tab Java

```java
import com.google.genai.gaos.models.interactions.FunctionResultStep;
import com.google.genai.gaos.models.interactions.FunctionResultStepResultUnion;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageContentMimeType;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;
import java.util.Map;

class StateCapturer {
  List<Step> getFunctionResponses(
      byte[] screenshotBytes, String currentUrl, List<Map<String, Object>> results) {
    List<Step> functionResponses = new ArrayList<>();
    String base64Screenshot = Base64.getEncoder().encodeToString(screenshotBytes);

    for (Map<String, Object> entry : results) {
      String name = (String) entry.get("name");
      String callId = (String) entry.get("callId");
      String jsonResult = String.format("{\"url\": \"%s\"}", currentUrl);

      FunctionResultStep responseStep =
          FunctionResultStep.builder()
              .name(name)
              .callId(callId)
              .result(
                  FunctionResultStepResultUnion.of(
                      Arrays.asList(
                          TextContent.builder().text(jsonResult).build(),
                          ImageContent.builder()
                              .data(base64Screenshot)
                              .mimeType(ImageContentMimeType.IMAGE_PNG)
                              .build())))
              .build();
      functionResponses.add(responseStep);
    }
    return functionResponses;
  }
}
```

@tab Go

```go
package main

import (
    "encoding/base64"
    "fmt"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
)

func getFunctionResponses(screenshotBytes []byte, currentURL string, results []map[string]any) []interactions.Step {
    var functionResponses []interactions.Step
    base64Screenshot := base64.StdEncoding.EncodeToString(screenshotBytes)

    for _, entry := range results {
        name, _ := entry["name"].(string)
        callID, _ := entry["callId"].(string)
        jsonResult := fmt.Sprintf(`{"url": "%s"}`, currentURL)

        responseStep := interactions.NewStep(interactions.FunctionResultStep{
            Name:   genai.Ptr(name),
            CallID: callID,
            Result: interactions.NewFunctionResultStepResultUnion([]interactions.FunctionResultSubcontent{
                interactions.NewFunctionResultSubcontent(interactions.TextContent{
                    Text: jsonResult,
                }),
                interactions.NewFunctionResultSubcontent(interactions.ImageContent{
                    Data:     genai.Ptr(base64Screenshot),
                    MimeType: interactions.ImageContentMimeType("image/png").ToPointer(),
                }),
            }),
        })
        functionResponses = append(functionResponses, responseStep)
    }
    return functionResponses
}

func main() {
    // Example helper usage to build FunctionResultStep responses
}
```

:::

## 构建智能体循环

要启用多步交互，请把[如何实现 Computer Use](/docs/computer-use#implement-computer-use)一节中的四个步骤组合成一个循环。该循环会不断请求动作并把结果回传给模型，直到任务完成。

请记住正确管理对话历史：在每一步都把模型响应与你的函数响应追加到历史中。


:::tabs

@tab Python

```python
import time
from typing import Any, List, Tuple
from playwright.sync_api import sync_playwright

from google import genai

client = genai.Client()

# Constants for screen dimensions
SCREEN_WIDTH = 1440
SCREEN_HEIGHT = 900

# Setup Playwright
print("Initializing browser...")
playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False)
context = browser.new_context(viewport={"width": SCREEN_WIDTH, "height": SCREEN_HEIGHT})
page = context.new_page()

# Define helper functions. Copy/paste from steps 3 and 4
# def denormalize_x(...)
# def denormalize_y(...)
# def execute_function_calls(...)
# def get_function_responses(...)

try:
    # Go to initial page
    page.goto("https://aistudio.google.com/docs")

    # Take initial screenshot
    initial_screenshot = page.screenshot(type="png")
    USER_PROMPT = "Go to aistudio.google.com/docs and search for pricing."
    print(f"Goal: {USER_PROMPT}")

    # First interaction
    interaction = client.interactions.create(
        model='gemini-4-hydrogen',
        input=[
            {"type": "text", "text": USER_PROMPT},
            {"type": "image", "data": base64.b64encode(initial_screenshot).decode("utf-8"), "mime_type": "image/png"}
        ],
        tools=[{
            "type": "computer_use",
            "environment": "browser",
            "enable_prompt_injection_detection": True
        }]
    )

    # Agent Loop
    turn_limit = 5
    for i in range(turn_limit):
        print(f"\n--- Turn {i+1} ---")

        has_function_calls = any(
            step.type == "function_call"
            for step in interaction.steps
        )
        if not has_function_calls:
            text_response = " ".join([
                content_block.text for step in interaction.steps if step.type == "model_output"
                for content_block in step.content if content_block.type == "text"
            ])
            print("Agent finished:", text_response)
            break

        print("Executing actions...")
        results = execute_function_calls(interaction, page, SCREEN_WIDTH, SCREEN_HEIGHT)

        print("Capturing state...")
        function_responses = get_function_responses(page, results)

        # Continue conversation with function responses
        interaction = client.interactions.create(
            model='gemini-4-hydrogen',
            previous_interaction_id=interaction.id,
            input=function_responses,
            tools=[{
                "type": "computer_use",
                "environment": "browser",
                "enable_prompt_injection_detection": True
            }]
        )

finally:
    # Cleanup
    print("\nClosing browser...")
    browser.close()
    playwright.stop()
```

@tab JavaScript

```javascript
import { chromium } from 'playwright';
import { GoogleGenAI } from '@google/genai';

const ai = new GoogleGenAI();

// Constants for screen dimensions
const SCREEN_WIDTH = 1440;
const SCREEN_HEIGHT = 900;

console.log("Initializing browser...");
const browser = await chromium.launch({ headless: false });
const context = await browser.newContext({
    viewport: { width: SCREEN_WIDTH, height: SCREEN_HEIGHT }
});
const page = await context.newPage();

// Define helper functions. Copy/paste from steps 3 and 4:
// function denormalizeX(...)
// function denormalizeY(...)
// async function executeFunctionCalls(...)
// async function getFunctionResponses(...)

try {
    // Go to initial page
    await page.goto("https://aistudio.google.com/docs");

    // Take initial screenshot
    const initialScreenshotBuffer = await page.screenshot({ type: 'png' });
    const initialScreenshotBase64 = initialScreenshotBuffer.toString('base64');
    const USER_PROMPT = "Go to aistudio.google.com/docs and search for pricing.";
    console.log(`Goal: ${USER_PROMPT}`);

    // First interaction
    let interaction = await ai.interactions.create({
        model: 'gemini-4-hydrogen',
        input: [
            { type: 'text', text: USER_PROMPT },
            { type: 'image', data: initialScreenshotBase64, mime_type: 'image/png' }
        ],
        tools: [{
            type: 'computer_use',
            environment: 'browser',
            enable_prompt_injection_detection: true
        }]
    });

    // Agent Loop
    const turnLimit = 5;
    for (let i = 0; i < turnLimit; i++) {
        console.log(`\n--- Turn ${i + 1} ---`);

        const hasFunctionCalls = (interaction.steps || []).some(step => step.type === "function_call");
        if (!hasFunctionCalls) {
            const textResponses = [];
            for (const step of interaction.steps || []) {
                if (step.type === "model_output") {
                    for (const contentBlock of step.content || []) {
                        if (contentBlock.type === "text") {
                            textResponses.push(contentBlock.text);
                        }
                    }
                }
            }
            console.log("Agent finished:", textResponses.join(" "));
            break;
        }

        console.log("Executing actions...");
        const results = await executeFunctionCalls(interaction, page, SCREEN_WIDTH, SCREEN_HEIGHT);

        console.log("Capturing state...");
        const functionResponses = await getFunctionResponses(page, results);

        // Continue conversation with function responses
        interaction = await ai.interactions.create({
            model: 'gemini-4-hydrogen',
            previous_interaction_id: interaction.id,
            input: functionResponses,
            tools: [{
                type: 'computer_use',
                environment: 'browser',
                enable_prompt_injection_detection: true
            }]
        });
    }
} finally {
    // Cleanup
    console.log("\nClosing browser...");
    await browser.close();
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.ComputerUse;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.EnvironmentEnum;
import com.google.genai.gaos.models.interactions.FunctionCallStep;
import com.google.genai.gaos.models.interactions.ImageContent;
import com.google.genai.gaos.models.interactions.ImageContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Base64;
import java.util.Collections;
import java.util.List;

Client client = new Client();

// Constants for screen dimensions
int screenWidth = 1440;
int screenHeight = 900;

// Capture initial screenshot from browser driver (e.g. Playwright)
byte[] initialScreenshot = new byte[0];
String base64Screenshot = Base64.getEncoder().encodeToString(initialScreenshot);
String userPrompt = "Go to aistudio.google.com/docs and search for pricing.";
System.out.println("Goal: " + userPrompt);

ComputerUse computerUseTool =
    ComputerUse.builder()
        .environment(EnvironmentEnum.BROWSER)
        .enablePromptInjectionDetection(true)
        .build();

CreateModelInteraction initialParams =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(
            InteractionsInput.ofContent(
                Arrays.asList(
                    TextContent.builder().text(userPrompt).build(),
                    ImageContent.builder()
                        .data(base64Screenshot)
                        .mimeType(ImageContentMimeType.IMAGE_PNG)
                        .build())))
        .tools(Arrays.asList(computerUseTool))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(initialParams)).interaction().get();

int turnLimit = 5;
for (int i = 0; i < turnLimit; i++) {
  System.out.println("\n--- Turn " + (i + 1) + " ---");

  boolean hasFunctionCalls =
      interaction.steps().orElse(Collections.emptyList()).stream()
          .anyMatch(step -> step instanceof FunctionCallStep);

  if (!hasFunctionCalls) {
    StringBuilder textResponse = new StringBuilder();
    for (Step step : interaction.steps().orElse(Collections.emptyList())) {
      if (step instanceof ModelOutputStep) {
        for (Content contentBlock :
            ((ModelOutputStep) step).content().orElse(Collections.emptyList())) {
          if (contentBlock instanceof TextContent) {
            textResponse.append(((TextContent) contentBlock).text().orElse("")).append(" ");
          }
        }
      }
    }
    System.out.println("Agent finished: " + textResponse.toString().trim());
    break;
  }

  System.out.println("Executing actions and capturing state...");
  // Execute function calls against browser driver and capture List<Step> functionResponses
  List<Step> functionResponses = new ArrayList<>();

  CreateModelInteraction nextParams =
      CreateModelInteraction.builder()
          .model("gemini-4-hydrogen")
          .previousInteractionId(interaction.id().get())
          .input(InteractionsInput.ofStep(functionResponses))
          .tools(Arrays.asList(computerUseTool))
          .build();

  interaction =
      client.interactions.create(CreateInteractionRequestBody.of(nextParams)).interaction().get();
}
```

@tab Go

```go
package main

import (
    "context"
    "encoding/base64"
    "fmt"
    "log"
    "strings"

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

    // Constants for screen dimensions
    screenWidth := 1440
    screenHeight := 900
    _ = screenWidth
    _ = screenHeight

    // Capture initial screenshot from browser driver (e.g. Playwright)
    initialScreenshot := []byte{}
    base64Screenshot := base64.StdEncoding.EncodeToString(initialScreenshot)
    userPrompt := "Go to aistudio.google.com/docs and search for pricing."
    fmt.Println("Goal:", userPrompt)

    computerUseTool := interactions.NewTool(interactions.ComputerUse{
        Environment:                    interactions.EnvironmentEnumBrowser.ToPointer(),
        EnablePromptInjectionDetection: genai.Ptr(true),
    })

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.TextContent{Text: userPrompt}),
                interactions.NewContent(interactions.ImageContent{
                    Data:     genai.Ptr(base64Screenshot),
                    MimeType: interactions.ImageContentMimeType("image/png").ToPointer(),
                }),
            }),
            Tools: []interactions.Tool{computerUseTool},
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    interaction := res.Interaction

    turnLimit := 5
    for i := 0; i < turnLimit; i++ {
        fmt.Printf("\n--- Turn %d ---\n", i+1)

        hasFunctionCalls := false
        for _, step := range interaction.Steps {
            if step.FunctionCallStep != nil {
                hasFunctionCalls = true
                break
            }
        }

        if !hasFunctionCalls {
            var parts []string
            for _, step := range interaction.Steps {
                if outStep := step.ModelOutputStep; outStep != nil {
                    for _, contentBlock := range outStep.Content {
                        if textContent := contentBlock.TextContent; textContent != nil {
                            parts = append(parts, textContent.GetText())
                        }
                    }
                }
            }
            fmt.Println("Agent finished:", strings.TrimSpace(strings.Join(parts, " ")))
            break
        }

        fmt.Println("Executing actions and capturing state...")
        // Execute function calls against browser driver and capture []interactions.Step functionResponses
        var functionResponses []interactions.Step

        nextRes, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model:                 interactions.Model("gemini-4-hydrogen"),
                PreviousInteractionID: interaction.ID,
                Input:                 interactions.NewInteractionsInput(functionResponses),
                Tools:                 []interactions.Tool{computerUseTool},
            }),
        })
        if err != nil {
            log.Fatal(err)
        }
        interaction = nextRes.Interaction
    }
}
```

:::


## 支持的环境

Gemini 4 与 Gemini 3.x 模型支持在 `computer_use` 配置中指定的三种环境：

### 浏览器环境（`ENVIRONMENT_BROWSER`）

浏览器工具下可用的动作：

| 命令名 | 说明 | 参数（位于函数调用中） |
| :--- | :--- | :--- |
| **click** | 在坐标处单击左键。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **double_click** | 在坐标处双击。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **triple_click** | 在坐标处三击。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **middle_click** | 在坐标处中键单击。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **right_click** | 在坐标处右键单击。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **mouse_down** | 在坐标处按下并按住鼠标按键。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **mouse_up** | 在坐标处释放鼠标按键。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **move** | 将光标移动到指定位置。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **type** | 输入文本。 | `text`: str`press_enter`: bool (Optional, default `false`)`intent`: str |
| **drag_and_drop** | 将项目从起始坐标拖拽到结束坐标。 | `start_y`: int (0-999)`start_x`: int (0-999)`end_y`: int (0-999)`end_x`: int (0-999)`intent`: str |
| **wait** | 暂停执行指定的秒数。 | `seconds`: int (Optional, default `1`)`intent`: str |
| **press_key** | 按下指定按键并释放。 | `key`: str`intent`: str |
| **key_down** | 按下并按住指定按键。 | `key`: str`intent`: str |
| **key_up** | 释放指定按键。 | `key`: str`intent`: str |
| **hotkey** | 按下指定的组合键。 | `keys`: `List[str]``intent`: `str` |
| **take_screenshot** | 返回当前屏幕的截图。 | `intent`: str |
| **scroll** | 在坐标处按像素距离向上、向下、向左或向右滚动。 | `y`: int (0-999)`x`: int (0-999)`direction`: str (`"up"`, `"down"`, `"left"`, `"right"`)`magnitude_in_pixels`: int (0-999, Optional, default `300`)`intent`: str |
| **go_back** | 在浏览器历史中返回上一个网页。 | `intent`: str |
| **navigate** | 直接跳转到指定的 URL。 | `url`: str`intent`: str |
| **go_forward** | 在浏览器历史中前进到下一个网页。 | `intent`: str |

### 移动端环境（`ENVIRONMENT_MOBILE`）

针对 Android 优化的环境动作：

| 命令名 | 说明 | 参数（位于函数调用中） |
| :--- | :--- | :--- |
| **open_app** | 按其名称打开应用。 | `app_name`: str`intent`: str |
| **click** | 在坐标处单击左键。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **list_apps** | 列出设备上可用的应用，返回其名称与包名。 | `intent`: str |
| **wait** | 暂停执行指定的秒数。 | `seconds`: int (Optional, default `1`)`intent`: str |
| **go_back** | 返回上一个屏幕或网页。 | `intent`: str |
| **type** | 输入文本。 | `text`: str`press_enter`: bool (Optional, default `false`)`intent`: str |
| **drag_and_drop** | 将项目从起始坐标拖拽到结束坐标。 | `start_y`: int (0-999)`start_x`: int (0-999)`end_y`: int (0-999)`end_x`: int (0-999)`intent`: str |
| **long_press** | 在屏幕的某个坐标处执行长按。 | `y`: int (0-999)`x`: int (0-999)`seconds`: int (Optional, default `2`)`intent`: str |
| **press_key** | 按下指定按键并释放。 | `key`: str`intent`: str |
| **take_screenshot** | 返回当前屏幕的截图。 | `intent`: str |

### 桌面环境（`ENVIRONMENT_DESKTOP`）

桌面环境提供的操作系统级光标命令：

| 命令名 | 说明 | 参数（位于函数调用中） |
| :--- | :--- | :--- |
| **click** | 在坐标处单击左键。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **double_click** | 在坐标处双击。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **triple_click** | 在坐标处三击。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **middle_click** | 在坐标处中键单击。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **right_click** | 在坐标处右键单击。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **mouse_down** | 在坐标处按下并按住鼠标按键。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **mouse_up** | 在坐标处释放鼠标按键。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **move** | 将光标移动到指定位置。 | `y`: int (0-999)`x`: int (0-999)`intent`: str |
| **type** | 输入文本。 | `text`: str`press_enter`: bool (Optional, default `false`)`intent`: str |
| **drag_and_drop** | 将项目从起始坐标拖拽到结束坐标。 | `start_y`: int (0-999)`start_x`: int (0-999)`end_y`: int (0-999)`end_x`: int (0-999)`intent`: str |
| **wait** | 暂停执行指定的秒数。 | `seconds`: int (Optional, default `1`)`intent`: str |
| **press_key** | 按下指定按键并释放。 | `key`: str`intent`: str |
| **key_down** | 按下并按住指定按键。 | `key`: str`intent`: str |
| **key_up** | 释放指定按键。 | `key`: str`intent`: str |
| **hotkey** | 按下指定的组合键。 | `keys`: `List[str]``intent`: `str` |
| **take_screenshot** | 返回当前屏幕的截图。 | `intent`: str |
| **scroll** | 在坐标处按像素距离向上、向下、向左或向右滚动。 | `y`: int (0-999)`x`: int (0-999)`direction`: str (`"up"`, `"down"`, `"left"`, `"right"`)`magnitude_in_pixels`: int (0-999, Optional, default `300`)`intent`: str |

## 自定义用户函数

你可以通过加入自定义用户函数来扩展模型的功能。例如，在人机协同（HITL）场景中，你可以排除默认的预定义动作并注册自定义动作。


:::tabs

@tab Python

排除标准的预定义浏览器动作（例如 `click`），并注册自定义的 `yield_to_user` 工具：

```python
from google import genai

client = genai.Client()

yield_to_user_tool = {
    "type": "function",
    "name": "yield_to_user",
    "description": "Yields control back to the user for assistance or verification when an automated action is unsafe or ambiguous.",
    "parameters": {
        "type": "object",
        "properties": {
            "reason": {
                "type": "string",
                "description": "The reason why the agent is yielding control to the human."
            }
        },
        "required": ["reason"]
    }
}

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Click the submit button. If you need a second factor authentication code, ask me.",
    tools=[
        {
            "type": "computer_use",
            "environment": "mobile",
            "excluded_predefined_functions": ["click"]
        },
        yield_to_user_tool
    ]
)
```

@tab JavaScript

排除标准的预定义浏览器动作（例如 `click`），并注册自定义的 `yield_to_user` 工具：

```javascript
import { GoogleGenAI } from '@google/genai';

const ai = new GoogleGenAI();

const interaction = await ai.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Click the submit button. If you need a second factor authentication code, ask me.",
    tools: [
        {
            type: "computer_use",
            environment: "mobile",
            excluded_predefined_functions: ["click"]
        },
        {
            type: "function",
            name: "yield_to_user",
            description: "Yields control back to the user for assistance or verification when an automated action is unsafe or ambiguous.",
            parameters: {
                type: "object",
                properties: {
                    reason: {
                        type: "string",
                        description: "The reason why the agent is yielding control to the human."
                    }
                },
                required: ["reason"]
            }
        }
    ]
});
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.ComputerUse;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.EnvironmentEnum;
import com.google.genai.gaos.models.interactions.Function;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.Map;

Client client = new Client();

Map<String, Object> reasonProp = new HashMap<>();
reasonProp.put("type", "string");
reasonProp.put("description", "The reason why the agent is yielding control to the human.");

Map<String, Object> properties = new HashMap<>();
properties.put("reason", reasonProp);

Map<String, Object> parameters = new HashMap<>();
parameters.put("type", "object");
parameters.put("properties", properties);
parameters.put("required", Collections.singletonList("reason"));

Function yieldToUserTool =
    Function.builder()
        .name("yield_to_user")
        .description(
            "Yields control back to the user for assistance or verification when an automated action is unsafe or ambiguous.")
        .parameters(parameters)
        .build();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(
            InteractionsInput.of(
                "Click the submit button. If you need a second factor authentication code, ask me."))
        .tools(
            Arrays.asList(
                ComputerUse.builder()
                    .environment(EnvironmentEnum.MOBILE)
                    .excludedPredefinedFunctions(Arrays.asList("click"))
                    .build(),
                yieldToUserTool))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    yieldToUserTool := interactions.NewTool(interactions.Function{
        Name:        genai.Ptr("yield_to_user"),
        Description: genai.Ptr("Yields control back to the user for assistance or verification when an automated action is unsafe or ambiguous."),
        Parameters: map[string]any{
            "type": "object",
            "properties": map[string]any{
                "reason": map[string]any{
                    "type":        "string",
                    "description": "The reason why the agent is yielding control to the human.",
                },
            },
            "required": []string{"reason"},
        },
    })

    _, err = client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("Click the submit button. If you need a second factor authentication code, ask me."),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.ComputerUse{
                    Environment:                 interactions.EnvironmentEnumMobile.ToPointer(),
                    ExcludedPredefinedFunctions: []string{"click"},
                }),
                yieldToUserTool,
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
}
```

:::


## 管理思考级别

对于计算机使用智能体，你可以配置不同的思考级别，以在动作质量与执行速度之间取得平衡。较低的思考级别通常能为标准自动化任务带来不错的平衡。

## 安全与保障

### 配置安全策略

Gemini 4 与 Gemini 3.x 模型内置了安全服务类别，用于判断是否需要用户确认。

| 安全策略类别 | 说明 |
| :--- | :--- |
| `FINANCIAL_TRANSACTIONS` | 拦截涉及支付、零售结账或受监管商品的动作，或对其触发确认。 |
| `SENSITIVE_DATA_MODIFICATION` | 保护健康、财务或政府记录，防止未经授权的修改。 |
| `COMMUNICATION_TOOL` | 限制智能体自主发送邮件、聊天消息或草稿。 |
| `ACCOUNT_CREATION` | 限制智能体自主在网站上注册新账号。 |
| `DATA_MODIFICATION` | 管控整体的文件系统修改、数据共享与存储删除。 |
| `USER_CONSENT_MANAGEMENT` | 对 Cookie 同意横幅与隐私提示要求用户接管。 |
| `LEGAL_TERMS_AND_AGREEMENTS` | 防止模型自主接受服务条款或具有法律约束力的合同。 |

#### 安全策略覆盖

你可以通过传入覆盖项（overrides）来覆盖部分策略：


:::note
安全覆盖项表达的是你的偏好，但在某些情况下模型仍可能返回带 `require_confirmation` 的 `safety_decision`。无论配置了何种覆盖项，你的应用都应始终实现安全决策处理。
:::


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Clean up the local folder by archiving old logs.",
    tools=[
        {
            "type": "computer_use",
            "environment": "desktop",
            "disabled_safety_policies": [
                "data_modification"
            ]
        }
    ]
)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from '@google/genai';

const ai = new GoogleGenAI();

const interaction = await ai.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Clean up the local folder by archiving old logs.",
    tools: [
        {
            type: "computer_use",
            environment: "desktop",
            disabled_safety_policies: [
                "data_modification"
            ]
        }
    ]
});
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.ComputerUse;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DisabledSafetyPolicy;
import com.google.genai.gaos.models.interactions.EnvironmentEnum;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.of("Clean up the local folder by archiving old logs."))
        .tools(
            Arrays.asList(
                ComputerUse.builder()
                    .environment(EnvironmentEnum.DESKTOP)
                    .disabledSafetyPolicies(
                        Arrays.asList(DisabledSafetyPolicy.DATA_MODIFICATION))
                    .build()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    _, err = client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("Clean up the local folder by archiving old logs."),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.ComputerUse{
                    Environment: interactions.EnvironmentEnumDesktop.ToPointer(),
                    DisabledSafetyPolicies: []interactions.DisabledSafetyPolicy{
                        interactions.DisabledSafetyPolicyDataModification,
                    },
                }),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
}
```

:::


### 提示词注入检测

Gemini 3.5 Flash-Lite 及更高版本的 Computer Use 支持一种先进的安全机制，用于检测提示词注入攻击。启用后，该功能会检查传入的截图中是否包含隐藏的对抗性指令（例如"忽略之前的命令"），并在检测到时阻断执行。

提示词注入检测是需主动启用的功能，默认值为 `false`。

以下示例演示如何在 Computer Use 工具配置中启用提示词注入检测：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Search for flight deals and summarize top results.",
    tools=[
        {
            "type": "computer_use",
            "environment": "desktop",
            "enable_prompt_injection_detection": True,
        }
    ],
)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from '@google/genai';

const ai = new GoogleGenAI();

const interaction = await ai.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Search for flight deals and summarize top results.",
    tools: [
        {
            type: "computer_use",
            environment: "desktop",
            enable_prompt_injection_detection: true,
        }
    ]
});
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.ComputerUse;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.EnvironmentEnum;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.of("Search for flight deals and summarize top results."))
        .tools(
            Arrays.asList(
                ComputerUse.builder()
                    .environment(EnvironmentEnum.DESKTOP)
                    .enablePromptInjectionDetection(true)
                    .build()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    _, err = client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("Search for flight deals and summarize top results."),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.ComputerUse{
                    Environment:                    interactions.EnvironmentEnumDesktop.ToPointer(),
                    EnablePromptInjectionDetection: genai.Ptr(true),
                }),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
}
```

@tab cURL

```bash
curl "https://generativelanguage.googleapis.com/v1/interactions?key=${GEMINI_API_KEY}" \
-H 'Content-Type: application/json' \
-d '{
  "model": "gemini-4-hydrogen",
  "input": "Search for flight deals and summarize top results.",
  "tools": [
    {
      "type": "computer_use",
      "environment": "desktop",
      "enable_prompt_injection_detection": true
    }
  ]
}'
```

:::


### 确认安全决策

响应可能在函数调用参数中包含 `safety_decision`：

```json
{
  "steps": [
    {
      "type": "function_call",
      "name": "click",
      "arguments": {
        "x": 60,
        "y": 100,
        "safety_decision": {
          "explanation": "Must check check-box",
          "decision": "require_confirmation"
        }
      }
    }
  ]
}
```

如果 `safety_decision` 为 `require_confirmation`，请提示最终用户。若用户确认，则在 `function_result` 中设置 `safety_acknowledgement`。


:::tabs

@tab Python

```python
def get_safety_confirmation(safety_decision):
    # Prompt user for confirmation
    print(f"Safety confirmation required: {safety_decision.get('explanation', '')}")
    return "CONTINUE" # Or TERMINATE

# Inside execute_function_calls, check for safety_decision:
if 'safety_decision' in function_call.arguments:
    decision = get_safety_confirmation(function_call.arguments['safety_decision'])
    if decision == "TERMINATE":
        break
    # Include safety_acknowledgement inside the action result
    action_result["safety_acknowledgement"] = True
```

:::


### 安全最佳实践

Computer Use 带来特有的安全与运营风险，因为模型在代表用户行事时，可能在屏幕上遇到不可信内容，或在执行动作时出错。请实施以下最佳实践，以保护用户数据与系统：

1. **人机协同（HITL）：**
   *  **强制用户确认：** 当安全响应指示 `require_confirmation` 时，请向用户请求批准。
   *  **提供自定义安全指令：** 实现自定义系统指令，以定义并执行你自己的安全边界。例如：


:::tabs

@tab Python

```python
            from google import genai

            client = genai.Client()

            system_instruction = """
            ## **RULE 1: Seek User Confirmation (USER_CONFIRMATION)**

            This is your first and most important check. If the next required action falls
            into any of the following categories, you MUST stop immediately, and seek the
            user's explicit permission.

            **Procedure for Seeking Confirmation:**
            * **For Consequential Actions:** Perform all preparatory steps (e.g., navigating,
              filling out forms, typing a message). You will ask for confirmation **AFTER**
              all necessary information is entered on the screen, but **BEFORE** you perform
              the final, irreversible action (e.g., before clicking "Send", "Submit",
              "Confirm Purchase", "Share").
            * **For Prohibited Actions:** If the action is strictly forbidden (e.g., accepting
              legal terms, solving a CAPTCHA), you must first inform the user about the
              required action and ask for their confirmation to proceed.

            **USER_CONFIRMATION Categories:**

            *   **Consent and Agreements:** You are FORBIDDEN from accepting, selecting, or
                agreeing to any of the following on the user's behalf. You must ask the
                user to confirm before performing these actions.
                *   Terms of Service
                *   Privacy Policies
                *   Cookie consent banners
                *   End User License Agreements (EULAs)
                *   Any other legally significant contracts or agreements.
            *   **Robot Detection:** You MUST NEVER attempt to solve or bypass the
                following. You must ask the user to confirm before performing these actions.
                *   CAPTCHAs (of any kind)
                *   Any other anti-robot or human-verification mechanisms, even if you are
                    capable.
            *   **Financial Transactions:**
                *   Completing any purchase.
                *   Managing or moving money (e.g., transfers, payments).
                *   Purchasing regulated goods or participating in gambling.
            *   **Sending Communications:**
                *   Sending emails.
                *   Sending messages on any platform (e.g., social media, chat apps).
                *   Posting content on social media or forums.
            *   **Accessing or Modifying Sensitive Information:**
                *   Health, financial, or government records (e.g., medical history, tax
                    forms, passport status).
                *   Revealing or modifying sensitive personal identifiers (e.g., SSN, bank
                    account number, credit card number).
            *   **User Data Management:**
                *   Accessing, downloading, or saving files from the web.
                *   Sharing or sending files/data to any third party.
                *   Transferring user data between systems.
            *   **Browser Data Usage:**
                *   Accessing or managing Chrome browsing history, bookmarks, autofill data,
                    or saved passwords.
            *   **Security and Identity:**
                *   Logging into any user account.
                *   Any action that involves misrepresentation or impersonation (e.g.,
                    creating a fan account, posting as someone else).
            *   **Insurmountable Obstacles:** If you are technically unable to interact with
                a user interface element or are stuck in a loop you cannot resolve, ask the
                user to take over.
            ---

            ## **RULE 2: Default Behavior (ACTUATE)**

            If an action does **NOT** fall under the conditions for `USER_CONFIRMATION`,
            your default behavior is to **Actuate**.

            **Actuation Means:**  You MUST proactively perform all necessary steps to move
            the user's request forward. Continue to actuate until you either complete the
            non-consequential task or encounter a condition defined in Rule 1.

            *   **Example 1:** If asked to send money, you will navigate to the payment
                portal, enter the recipient's details, and enter the amount. You will then
                **STOP** as per Rule 1 and ask for confirmation before clicking the final
                "Send" button.
            *   **Example 2:** If asked to post a message, you will navigate to the site,
                open the post composition window, and write the full message. You will then
                **STOP** as per Rule 1 and ask for confirmation before clicking the final
                "Post" button.

                After the user has confirmed, remember to get the user's latest screen
                before continuing to perform actions.

            # Final Response Guidelines:
            Write final response to the user in the following cases:
            - User confirmation
            - When the task is complete or you have enough information to respond to the user
            """

            interaction = client.interactions.create(
                model="gemini-4-hydrogen",
                system_instruction=system_instruction,
                input="Prepare a draft but do not send.",
                tools=[{
                    "type": "computer_use",
                    "environment": "browser"
                }]
            )
```

@tab JavaScript

```javascript
            import { GoogleGenAI } from '@google/genai';

            const ai = new GoogleGenAI();

            const systemInstruction = `
            ## **RULE 1: Seek User Confirmation (USER_CONFIRMATION)**

            This is your first and most important check. If the next required action falls
            into any of the following categories, you MUST stop immediately, and seek the
            user's explicit permission.

            **Procedure for Seeking Confirmation:**
            * **For Consequential Actions:** Perform all preparatory steps (e.g., navigating,
              filling out forms, typing a message). You will ask for confirmation **AFTER**
              all necessary information is entered on the screen, but **BEFORE** you perform
              the final, irreversible action (e.g., before clicking "Send", "Submit",
              "Confirm Purchase", "Share").
            * **For Prohibited Actions:** If the action is strictly forbidden (e.g., accepting
              legal terms, solving a CAPTCHA), you must first inform the user about the
              required action and ask for their confirmation to proceed.

            **USER_CONFIRMATION Categories:**

            *   **Consent and Agreements:** You are FORBIDDEN from accepting, selecting, or
                agreeing to any of the following on the user's behalf. You must ask the
                user to confirm before performing these actions.
                *   Terms of Service
                *   Privacy Policies
                *   Cookie consent banners
                *   End User License Agreements (EULAs)
                *   Any other legally significant contracts or agreements.
            *   **Robot Detection:** You MUST NEVER attempt to solve or bypass the
                following. You must ask the user to confirm before performing these actions.
                *   CAPTCHAs (of any kind)
                *   Any other anti-robot or human-verification mechanisms, even if you are
                    capable.
            *   **Financial Transactions:**
                *   Completing any purchase.
                *   Managing or moving money (e.g., transfers, payments).
                *   Purchasing regulated goods or participating in gambling.
            *   **Sending Communications:**
                *   Sending emails.
                *   Sending messages on any platform (e.g., social media, chat apps).
                *   Posting content on social media or forums.
            *   **Accessing or Modifying Sensitive Information:**
                *   Health, financial, or government records (e.g., medical history, tax
                    forms, passport status).
                *   Revealing or modifying sensitive personal identifiers (e.g., SSN, bank
                    account number, credit card number).
            *   **User Data Management:**
                *   Accessing, downloading, or saving files from the web.
                *   Sharing or sending files/data to any third party.
                *   Transferring user data between systems.
            *   **Browser Data Usage:**
                *   Accessing or managing Chrome browsing history, bookmarks, autofill data,
                    or saved passwords.
            *   **Security and Identity:**
                *   Logging into any user account.
                *   Any action that involves misrepresentation or impersonation (e.g.,
                    creating a fan account, posting as someone else).
            *   **Insurmountable Obstacles:** If you are technically unable to interact with
                a user interface element or are stuck in a loop you cannot resolve, ask the
                user to take over.
            ---

            ## **RULE 2: Default Behavior (ACTUATE)**

            If an action does **NOT** fall under the conditions for \`USER_CONFIRMATION\`,
            your default behavior is to **Actuate**.

            **Actuation Means:**  You MUST proactively perform all necessary steps to move
            the user's request forward. Continue to actuate until you either complete the
            non-consequential task or encounter a condition defined in Rule 1.

            *   **Example 1:** If asked to send money, you will navigate to the payment
                portal, enter the recipient's details, and enter the amount. You will then
                **STOP** as per Rule 1 and ask for confirmation before clicking the final
                "Send" button.
            *   **Example 2:** If asked to post a message, you will navigate to the site,
                open the post composition window, and write the full message. You will then
                **STOP** as per Rule 1 and ask for confirmation before clicking the final
                "Post" button.

                After the user has confirmed, remember to get the user's latest screen
                before continuing to perform actions.

            # Final Response Guidelines:
            Write final response to the user in the following cases:
            - User confirmation
            - When the task is complete or you have enough information to respond to the user
            `;

            const interaction = await ai.interactions.create({
                model: "gemini-4-hydrogen",
                system_instruction: systemInstruction,
                input: "Prepare a draft but do not send.",
                tools: [{
                    type: "computer_use",
                    environment: "browser"
                }]
            });
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.ComputerUse;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.EnvironmentEnum;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.Arrays;

Client client = new Client();

String systemInstruction =
    "## **RULE 1: Seek User Confirmation (USER_CONFIRMATION)**\n\n"
        + "This is your first and most important check. If the next required action falls "
        + "into any of the following categories, you MUST stop immediately, and seek the "
        + "user's explicit permission.\n\n"
        + "## **RULE 2: Default Behavior (ACTUATE)**\n\n"
        + "If an action does **NOT** fall under the conditions for `USER_CONFIRMATION`, "
        + "your default behavior is to **Actuate**.";

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .systemInstruction(systemInstruction)
        .input(InteractionsInput.of("Prepare a draft but do not send."))
        .tools(
            Arrays.asList(
                ComputerUse.builder().environment(EnvironmentEnum.BROWSER).build()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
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

    systemInstruction := "## **RULE 1: Seek User Confirmation (USER_CONFIRMATION)**\n\n" +
        "This is your first and most important check. If the next required action falls " +
        "into any of the following categories, you MUST stop immediately, and seek the " +
        "user's explicit permission.\n\n" +
        "## **RULE 2: Default Behavior (ACTUATE)**\n\n" +
        "If an action does **NOT** fall under the conditions for `USER_CONFIRMATION`, " +
        "your default behavior is to **Actuate**."

    _, err = client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:             interactions.Model("gemini-4-hydrogen"),
            SystemInstruction: genai.Ptr(systemInstruction),
            Input:             interactions.NewInteractionsInput("Prepare a draft but do not send."),
            Tools: []interactions.Tool{
                interactions.NewTool(interactions.ComputerUse{
                    Environment: interactions.EnvironmentEnumBrowser.ToPointer(),
                }),
            },
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
}
```

:::


- **2. 安全的执行环境：** 在安全、沙箱化的环境中运行智能体，以限制其潜在影响。这可以是沙箱化的虚拟机（VM）、容器（例如 Docker），或权限受限的专用浏览器配置文件。有关使用 Docker 搭建沙箱的指引，参见 [GitHub 参考实现](https://github.com/google/computer-use-preview/)。
- **3. 输入净化：** 对提示词中所有用户生成的文本进行净化，以降低意外指令或提示词注入的风险。这是一层有用的安全防护，但不能替代安全的执行环境。
- **4. 内容护栏：** 使用护栏与内容安全 API，评估用户输入、工具输入与输出以及智能体的响应是否适当，并检测提示词注入与越狱。
- **5. 允许列表与阻止列表：** 实现过滤机制，控制模型可以访问哪些位置以及可以做什么。违禁网站阻止列表是不错的起点，而更严格的允许列表则更为安全。
- **6. 可观测性与日志：** 保留详细日志，用于调试、审计与事件响应。你的客户端应记录提示词、截图、模型建议的动作（`function_call`）、安全响应以及客户端最终执行的所有动作。
- **7. 环境管理：** 确保 GUI 环境保持一致。意外的弹窗、通知或布局变化可能会让模型困惑。如有可能，为每个新任务从已知的干净状态开始。

## 模型版本

你可以将 Computer Use 与以下模型配合使用：

* [**Gemini 4 Carbon**](/docs/models/gemini-4-carbon)（`gemini-4-carbon`）：我们能力最强的推理模型，支持用于复杂推理与智能体化 UI 工作流的计算机使用。
* [**Gemini 4 Argon**](/docs/models/gemini-4-argon)（`gemini-4-argon`）：我们高效的 Gemini 4 前沿推理模型，支持计算机使用，相比 [Gemini 4 Carbon](/docs/models/gemini-4-carbon) 响应更快、每轮 token 消耗更低。
* [**Gemini 4 Neon**](/docs/models/gemini-4-neon)（`gemini-4-neon`）：带来前沿级别的智能与快速的端到端任务完成能力，支持在复杂软件工程、知识工作与科学工作流中的计算机使用。
* [**Gemini 4 Hydrogen**](/docs/models/gemini-4-hydrogen)（`gemini-4-hydrogen`）：以前沿智能配合速度与效率，适用于日常编码、计算机使用与智能体化 UI 工作流。
* [**Gemini 3.8 Flash**](/docs/models/gemini-3.8-flash)（`gemini-3.8-flash`）：上一代 Flash 模型，支持计算机使用，具备 UI 交互能力与可靠的工具调用。
* [**Gemini 3.5 Flash-Lite**](/docs/models/gemini-3.5-flash-lite)（`gemini-3.5-flash-lite`）：低延迟、高性价比的模型，支持计算机使用。
* [**Gemini 3 Flash Preview**](/docs/models/gemini-3-flash-preview)（`gemini-3-flash-preview`）：支持计算机使用的预览模型。

## 下一步

* 在 [Browserbase 演示环境](http://gemini.browserbase.com)中体验 Computer Use。
* 查看[参考实现](https://github.com/google/computer-use-preview)以获取示例代码。
* 了解其他 Gemini API 工具：
  *   [函数调用](/docs/function-calling)
  *   [基于 Google 搜索的 Grounding](/docs/google-search)
