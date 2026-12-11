---
title: 后台执行
description: 了解如何使用 Interactions API 在服务器端异步运行长时间任务，包括状态轮询、流式重连、多轮对话以及取消与删除。
updated: 2026-12-11
---

对于深度研究、复杂推理或多步骤智能体执行等长时间运行的任务，连接超时可能会中断标准 HTTP 请求（此类请求通常在 60 秒后关闭）。[Interactions API](/docs/interactions-overview) 提供**后台执行**，可将这些任务异步运行。

要让交互在服务器上一直运行到任务完成，请在创建交互时设置 `"background": true`。API 会立即返回一个交互 ID，客户端应用可以使用该 ID 轮询状态、流式获取进度，或重新连接到已断开的流。

后台执行支持标准 Gemini 模型（例如 `gemini-4-carbon`、`gemini-4-argon`、`gemini-4-neon`、`gemini-4-hydrogen` 和 `gemini-3.8-flash`）以及托管智能体（例如 `antigravity-preview-09-2026`）。

## 创建后台交互

要启动后台交互，请在创建资源时将 `background` 参数设置为 `true`。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Write a guide on space exploration.",
    background=True,
)
print(f"Created background interaction ID: {interaction.id}")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Write a guide on space exploration.",
    background: true,
});
console.log(`Created background interaction ID: ${interaction.id}`);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = new Client();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model("gemini-4-hydrogen")
        .input(InteractionsInput.of("Write a guide on space exploration."))
        .background(true)
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
System.out.println("Created background interaction ID: " + interaction.id().orElse(""));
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
            Model:      interactions.Model("gemini-4-hydrogen"),
            Input:      interactions.NewInteractionsInput("Write a guide on space exploration."),
            Background: genai.Ptr(true),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.ID != nil {
        fmt.Printf("Created background interaction ID: %s\n", *res.Interaction.ID)
    }
}
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Write a guide on space exploration.",
    "background": true
  }'
```

@tab CLI

```bash
gemini-api agent run "Write a guide on space exploration." -m gemini-4-hydrogen \
  --background --stream=false --jq '.id'
```

:::


## 后台执行的工作原理

创建后台交互后，任务会在服务器上异步运行。交互会经历多种执行状态：

*   `in_progress`：服务器正在积极执行交互（例如运行代码或进行研究）。
*   `requires_action`：交互已暂停，正在等待客户端输入（例如确认工具执行或回答问题）。
*   `completed`：交互已成功完成，输出可供获取。
*   `failed`：执行期间发生错误（例如工具失败或速率限制）。
*   `cancelled`：客户端请求停止了执行。


:::note
如需了解交互状态的完整列表，请参阅 [Interactions API Reference](/api-reference/interactions-api#Resource:Interaction)。
:::


### 使用场景

后台执行适用于：

*   **智能体执行：** 需要代码执行、网页浏览或子智能体编排的任务（例如 `antigravity-preview-09-2026`）。
*   **深度研究：** 使用 `deep-research-preview-04-2026` 或 `deep-research-max-preview-04-2026` 运行、耗时数分钟的任务。
*   **长推理：** 模型扩展思考步骤超过标准 HTTP 连接限制的任务。
*   **长解码（Gemini 4）：** 生成超过 `65,536` 个 tokens 的扩展补全的任务。在 `gemini-4-carbon`、`gemini-4-argon`、`gemini-4-neon` 和 `gemini-4-hydrogen` 上，你可以使用[长解码](/docs/long-decode)将 `max_output_tokens` 设置为最高 `1,048,576` 个 tokens。


:::note
当 `background=False`（默认值）时，在 `gemini-4-neon` 和 `gemini-4-hydrogen` 上，流式调用和非流式调用的单次前台跳数上限为 65,536 个输出 tokens（`gemini-4-carbon` 和 `gemini-4-argon` 的非流式调用则为 32,768 个输出 tokens）。若要在 `background=False` 的情况下生成超过 65,536 个 tokens，请使用[客户端侧续写](/docs/long-decode#client-side-continuation)。
:::


### 后台执行的数据保留

后台执行（`background=True`）要求 `store=True`（默认值），以便在你轮询或流式获取结果期间服务器可以存储该交互。将 `background=True` 与 `store=False` 一起传入会返回 `400` 错误。

已存储的后台交互遵循标准的 [Interactions API 数据存储与保留](/docs/interactions-overview#data-storage-retention)政策：

*   **付费层级：** 保留 **55 天**（可在 [Google AI Studio](https://aistudio.google.com/logs) 中配置为 7、14、28 或 55 天）。
*   **免费层级：** 保留 **1 天**。

若要提前移除后台交互，请在取回结果后[删除该交互](/docs/background-execution#cancellation-and-deletion)。

### 错误处理与速率限制

创建后台交互（`background=True`）会立即返回 `status: "in_progress"`。由于执行在服务器上运行，API 会**异步**暴露下游模型错误和[速率限制](/docs/rate-limits)，而不会在 `create` 时立即返回 HTTP `429` 或 `5xx` 错误：

*   **异步 `429` 与配额强制执行：** 模型配额检查——包括每分钟（RPM/TPM）和免费层级每日（RPD）限制——会在后台执行期间运行。当你的项目超出配额时，`create` 仍可能返回 HTTP `200`（`in_progress`）。随后交互会转为 `status: "failed"`，并在 `interaction.errors` 中出现 `RESOURCE_EXHAUSTED`（或在 SSE 流上出现 `rate_limit_exceeded`、`quota_exceeded` 或 `too_many_requests`）。
*   **轮询时检查 `status` 和 `errors`：** 通过 `GET /interactions/{id}` 轮询失败的后台交互会返回 HTTP `200`，其中 `status: "failed"`，`errors` 中包含诊断条目。请检查 `interaction.status` 和 `interaction.errors`，而不要仅依赖 HTTP 状态码。
*   **重试策略：**
    *   对于瞬时后端错误（`interaction.errors` 中的 `UNAVAILABLE`、`DEADLINE_EXCEEDED` 或 `INTERNAL`，或 SSE 流上的 `service_unavailable`、`deadline_exceeded` 或 `api_error`），请使用带抖动的指数退避启动新的后台交互。请参阅[重试策略](/docs/troubleshooting#retry-strategy)和 [API 错误](/docs/api-errors)指南。
    *   对于配额错误（`RESOURCE_EXHAUSTED`，或 SSE 的 `rate_limit_exceeded`、`quota_exceeded` 或 `too_many_requests`），请查看[速率限制](/docs/rate-limits)页面，确认是触发了每分钟限制还是每日限制。每分钟限制可通过退避重试；每日（RPD）限制在太平洋时间午夜重置，在此之前会持续异步失败，直到重置或升级计费层级。


## 获取结果

可以通过**轮询**或**流式**方式获取后台交互的结果。

### 轮询模式（非阻塞）

轮询使用非阻塞 GET 请求定期检查交互状态，直到其达到终止状态。


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.get(id="YOUR_INTERACTION_ID")

while interaction.status == "in_progress":
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)

if interaction.status == "completed":
    print(interaction.output_text)
else:
    print(f"Finished with status: {interaction.status}")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

let interaction = await client.interactions.get("YOUR_INTERACTION_ID");

while (interaction.status === "in_progress") {
    await new Promise(resolve => setTimeout(resolve, 5000));
    interaction = await client.interactions.get(interaction.id);
}

if (interaction.status === "completed") {
    console.log(interaction.output_text);
} else {
    console.log(`Finished with status: ${interaction.status}`);
}
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionStatus;
import com.google.genai.gaos.models.operations.GetInteractionByIdRequest;

Client client = new Client();

Interaction interaction =
    client.interactions
        .get(GetInteractionByIdRequest.builder().id("YOUR_INTERACTION_ID").build())
        .interaction()
        .get();

while (InteractionStatus.IN_PROGRESS.equals(interaction.status().orElse(null))) {
  Thread.sleep(5000);
  interaction =
      client.interactions
          .get(GetInteractionByIdRequest.builder().id(interaction.id().get()).build())
          .interaction()
          .get();
}

if (InteractionStatus.COMPLETED.equals(interaction.status().orElse(null))) {
  System.out.println(interaction.outputText().orElse(""));
} else {
  System.out.println(
      "Finished with status: " + interaction.status().map(InteractionStatus::value).orElse(""));
}
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "time"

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

    res, err := client.Interactions.Get(ctx, operations.GetInteractionByIDRequest{
        ID: "YOUR_INTERACTION_ID",
    })
    if err != nil {
        log.Fatal(err)
    }
    interaction := res.Interaction

    for interaction.Status == interactions.InteractionStatusInProgress {
        time.Sleep(5 * time.Second)
        res, err = client.Interactions.Get(ctx, operations.GetInteractionByIDRequest{
            ID: *interaction.ID,
        })
        if err != nil {
            log.Fatal(err)
        }
        interaction = res.Interaction
    }

    if interaction.Status == interactions.InteractionStatusCompleted {
        if interaction.OutputText != nil {
            fmt.Println(*interaction.OutputText)
        }
    } else {
        fmt.Printf("Finished with status: %s\n", interaction.Status)
    }
}
```

@tab REST

```bash
curl -X GET "https://generativelanguage.googleapis.com/v1beta/interactions/YOUR_INTERACTION_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20"
```

@tab CLI

```bash
# Exits with code 1 if the interaction is "failed" or "cancelled".
gemini-api agent status YOUR_INTERACTION_ID -o json
```

:::


:::note
`output_text` 是仅 SDK 提供的便捷属性（Java 中为 `outputText()`，Go 中为 `OutputText`），原始 REST 响应中不包含它。直接通过 REST 轮询时，请从 `steps` 中一个或多个末尾 `model_output` 步骤读取 `text` 内容项。
:::


### 流式模式

如果网络中断导致流断开，流式传输可以从最后收到的事件恢复。每个增量在其负载中都包含一个唯一的 `event_id`。将此 ID 作为 `last_event_id` 传入，即可从该事件恢复流。

对于标准 Gemini 模型，请在创建请求中将 `stream` 设置为 `true`，以便从生成开始时接收事件。将 `stream` 设置为 `true` 创建时，会直接返回 SSE 事件流而不是 `Interaction` 对象；请消费该流，如果你之后需要用 `get`（`GET /interactions/{id}?stream=true`）和 `last_event_id` 重新连接，请从 `interaction.created` 事件中读取交互 ID。如果你创建交互时未将 `stream` 设置为 `true`，API 可能会暂存事件并分批投递，因此稍后打开的流可能会空闲数分钟才收到事件。


:::note
托管智能体流（例如 `antigravity-preview-09-2026`）尚不发送 `event_id` 恢复游标，因此重新连接时会从 `interaction.created` 开始重放。
:::


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client()
interaction_id = "YOUR_INTERACTION_ID"

def stream_with_reconnect(interaction_id: str):
    last_event_id = None
    while True:
        try:
            # Retrieve the stream. If resuming, pass last_event_id
            stream = client.interactions.get(
                id=interaction_id,
                stream=True,
                last_event_id=last_event_id
            )

            for event in stream:
                # Log event updates and capture event_id if present
                if event.event_id:
                    last_event_id = event.event_id

                if event.event_type == "step.delta" and event.delta.type == "text":
                    print(event.delta.text, end="", flush=True)

                if event.event_type == "interaction.completed":
                    return

        except Exception as e:
            print(f"\n[Connection lost: {e}. Reconnecting in 3s...]")
            time.sleep(3)

stream_with_reconnect(interaction_id)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});
const interactionId = "YOUR_INTERACTION_ID";

async function streamWithReconnect(id = interactionId) {
    let lastEventId = "";
    while (true) {
        try {
            // Retrieve the stream. If resuming, pass last_event_id in options
            const eventStream = await client.interactions.get(id, {
                stream: true,
                last_event_id: lastEventId
            });

            for await (const event of eventStream) {
                if (event.event_id) {
                    lastEventId = event.event_id;
                }

                if (event.event_type === "step.delta" && event.delta?.type === "text") {
                    process.stdout.write(event.delta.text);
                }

                if (event.event_type === "interaction.completed") {
                    return;
                }
            }
        } catch (error) {
            const message = error instanceof Error ? error.message : String(error);
            console.log(`\n[Connection lost: ${message}. Reconnecting in 3s...]`);
            await new Promise(resolve => setTimeout(resolve, 3000));
        }
    }
}

await streamWithReconnect(interactionId);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.InteractionCompletedEvent;
import com.google.genai.gaos.models.interactions.InteractionSSEEvent;
import com.google.genai.gaos.models.interactions.InteractionSSEStreamEvent;
import com.google.genai.gaos.models.interactions.StepDelta;
import com.google.genai.gaos.models.interactions.TextDelta;
import com.google.genai.gaos.models.operations.GetInteractionByIdRequest;
import com.google.genai.gaos.utils.EventStream;

Client client = new Client();
String interactionId = "YOUR_INTERACTION_ID";
String lastEventId = null;
boolean completed = false;

while (!completed) {
  try (EventStream<InteractionSSEStreamEvent> stream =
      client.interactions
          .get(
              GetInteractionByIdRequest.builder()
                  .id(interactionId)
                  .stream(true)
                  .lastEventId(lastEventId)
                  .build())
          .events()) {
    for (InteractionSSEStreamEvent streamEvent : stream) {
      InteractionSSEEvent event = streamEvent.data().orElse(null);
      if (event instanceof StepDelta) {
        StepDelta stepDelta = (StepDelta) event;
        if (stepDelta.eventId().isPresent()) {
          lastEventId = stepDelta.eventId().get();
        }
        if (stepDelta.delta().isPresent() && stepDelta.delta().get() instanceof TextDelta) {
          System.out.print(((TextDelta) stepDelta.delta().get()).text().orElse(""));
          System.out.flush();
        }
      } else if (event instanceof InteractionCompletedEvent) {
        completed = true;
        break;
      }
    }
  } catch (Exception e) {
    System.out.println("\n[Connection lost: " + e.getMessage() + ". Reconnecting in 3s...]");
    Thread.sleep(3000);
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "time"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    interactionID := "YOUR_INTERACTION_ID"
    var lastEventID *string
    completed := false

    for !completed {
        res, err := client.Interactions.Get(ctx, operations.GetInteractionByIDRequest{
            ID:          interactionID,
            Stream:      genai.Ptr(true),
            LastEventID: lastEventID,
        })
        if err != nil {
            fmt.Printf("\n[Connection lost: %v. Reconnecting in 3s...]\n", err)
            time.Sleep(3 * time.Second)
            continue
        }

        stream := res.InteractionSSEStreamEvent
        for stream.Next() {
            event := stream.Value()
            if stepDelta := event.GetDataStepDelta(); stepDelta != nil {
                if stepDelta.EventID != nil {
                    lastEventID = stepDelta.EventID
                }
                if textDelta := stepDelta.GetDeltaText(); textDelta != nil {
                    fmt.Print(textDelta.GetText())
                }
            } else if event.GetDataInteractionCompleted() != nil {
                completed = true
                break
            }
        }
        if err := stream.Err(); err != nil {
            fmt.Printf("\n[Stream error: %v. Reconnecting in 3s...]\n", err)
            _ = stream.Close()
            time.Sleep(3 * time.Second)
            continue
        }
        _ = stream.Close()
    }
}
```

@tab REST

```bash
curl -N -X GET "https://generativelanguage.googleapis.com/v1beta/interactions/YOUR_INTERACTION_ID?stream=true&last_event_id=YOUR_LAST_EVENT_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20"
```

@tab CLI

```bash
# Add -o json to emit full NDJSON SSE events (including event_id for reconnection).
# Default output prints text deltas only.
gemini-api agent status YOUR_INTERACTION_ID --stream --last-event-id YOUR_LAST_EVENT_ID
```

:::


## 多轮对话

后续交互可以使用 `previous_interaction_id` 链接到后台对话，但须遵守以下约束：

1.  **阻止活动执行：** 将后续交互链接到状态为 `in_progress` 的交互会返回 `400 Bad Request` 错误。请等待交互达到 `completed` 状态后再开始下一个。
2.  **托管智能体的环境参数：** 为托管智能体（例如 `antigravity-preview-09-2026`）链接交互时，请求必须同时包含 `previous_interaction_id` 和 `environment`。

以下示例展示了如何链接交互：


:::tabs

@tab Python

```python
import time
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
agent_model = "antigravity-preview-09-2026"

# First interaction: Provision sandbox environment and execute first instruction
interaction1 = client.interactions.create(
    agent=agent_model,
    input="Create a folder named project/ and write hello.py inside.",
    environment="remote",
    background=True
)

# Wait for completion
while True:
    check = client.interactions.get(id=interaction1.id)
    if check.status != "in_progress":
        break
    time.sleep(2)

# Second interaction: Chain using previous_interaction_id and environment
interaction2 = client.interactions.create(
    agent=agent_model,
    input="List all files in the project/ directory.",
    previous_interaction_id=interaction1.id,
    environment="remote",
    background=True
)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const agentModel = "antigravity-preview-09-2026";

// First interaction: Provision sandbox environment and execute first instruction
const interaction1 = await client.interactions.create({
    agent: agentModel,
    input: "Create a folder named project/ and write hello.py inside.",
    environment: "remote",
    background: true
});

// Wait for completion
while (true) {
    const check = await client.interactions.get(interaction1.id);
    if (check.status !== "in_progress") {
        break;
    }
    await new Promise(resolve => setTimeout(resolve, 2000));
}

// Second interaction: Chain using previous_interaction_id and environment
const interaction2 = await client.interactions.create({
    agent: agentModel,
    input: "List all files in the project/ directory.",
    previous_interaction_id: interaction1.id,
    environment: "remote",
    background: true
});
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.CreateModelInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionStatus;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.GetInteractionByIdRequest;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
String agentModel = "antigravity-preview-09-2026";

// First interaction: Provision sandbox environment and execute first instruction
CreateModelInteraction params1 =
    CreateModelInteraction.builder()
        .model(agentModel)
        .input(InteractionsInput.of("Create a folder named project/ and write hello.py inside."))
        .environment(CreateModelInteractionEnvironment.of("remote"))
        .background(true)
        .build();

Interaction interaction1 =
    client.interactions.create(CreateInteractionRequestBody.of(params1)).interaction().get();

// Wait for completion
while (true) {
  Interaction check =
      client.interactions
          .get(GetInteractionByIdRequest.builder().id(interaction1.id().get()).build())
          .interaction()
          .get();
  if (!InteractionStatus.IN_PROGRESS.equals(check.status().orElse(null))) {
    break;
  }
  Thread.sleep(2000);
}

// Second interaction: Chain using previousInteractionId and environment
CreateModelInteraction params2 =
    CreateModelInteraction.builder()
        .model(agentModel)
        .input(InteractionsInput.of("List all files in the project/ directory."))
        .previousInteractionId(interaction1.id().get())
        .environment(CreateModelInteractionEnvironment.of("remote"))
        .background(true)
        .build();

Interaction interaction2 =
    client.interactions.create(CreateInteractionRequestBody.of(params2)).interaction().get();
```

@tab Go

```go
package main

import (
    "context"
    "log"
    "time"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    agentModel := interactions.Model("antigravity-preview-09-2026")
    remoteEnv := interactions.NewCreateModelInteractionEnvironment("remote")

    // First interaction: Provision sandbox environment and execute first instruction
    res1, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:       agentModel,
            Input:       interactions.NewInteractionsInput("Create a folder named project/ and write hello.py inside."),
            Environment: &remoteEnv,
            Background:  genai.Ptr(true),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }

    // Wait for completion
    for {
        check, err := client.Interactions.Get(ctx, operations.GetInteractionByIDRequest{
            ID: *res1.Interaction.ID,
        })
        if err != nil {
            log.Fatal(err)
        }
        if check.Interaction.Status != interactions.InteractionStatusInProgress {
            break
        }
        time.Sleep(2 * time.Second)
    }

    // Second interaction: Chain using PreviousInteractionID and Environment
    _, err = client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model:                 agentModel,
            Input:                 interactions.NewInteractionsInput("List all files in the project/ directory."),
            PreviousInteractionID: res1.Interaction.ID,
            Environment:           &remoteEnv,
            Background:            genai.Ptr(true),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
}
```

@tab REST

```bash
# Chain second interaction (Make sure FIRST_INTERACTION_ID has status 'completed')
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "agent": "antigravity-preview-09-2026",
    "input": "List all files in the project/ directory.",
    "previous_interaction_id": "FIRST_INTERACTION_ID",
    "environment": "remote",
    "background": true
  }'
```

@tab CLI

```bash
FIRST_ID=$(gemini-api agent run "Create a folder named project/ and write hello.py inside." \
  --agent antigravity-preview-09-2026 --body '{"environment": "remote"}' \
  --background --stream=false --jq '.id')
# Wait until gemini-api agent status "$FIRST_ID" --jq '.status' returns "completed"
# (exits with code 1 if the interaction ends in "failed" or "cancelled").
gemini-api agent run "List all files in the project/ directory." \
  --agent antigravity-preview-09-2026 --previous-interaction-id "$FIRST_ID" \
  --body '{"environment": "remote"}' --background --stream=false --jq '.id'
```

:::


## 取消与删除

使用取消和删除请求来控制正在运行的执行并管理存储：

*   **取消（`POST /interactions/{id}/cancel`）：** 停止正在运行的任务。状态会转为 `cancelled`。服务器上的清理操作可能会导致 GET 请求中的状态更新略有延迟。
*   **删除（`DELETE /interactions/{id}`）：** 从服务器移除交互记录。后续 GET 请求会返回 `404 Not Found` 错误。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

# Cancel a running interaction
client.interactions.cancel(id="YOUR_INTERACTION_ID")

# Delete the interaction record entirely
client.interactions.delete(id="YOUR_INTERACTION_ID")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

// Cancel a running interaction
await client.interactions.cancel("YOUR_INTERACTION_ID");

// Delete the interaction record entirely
await client.interactions.delete("YOUR_INTERACTION_ID");
```

@tab Java

```java
import com.google.genai.Client;

Client client = new Client();

// Cancel a running interaction
client.interactions.cancel("YOUR_INTERACTION_ID");

// Delete the interaction record entirely
client.interactions.delete("YOUR_INTERACTION_ID");
```

@tab Go

```go
package main

import (
    "context"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    // Cancel a running interaction
    _, err = client.Interactions.Cancel(ctx, operations.CancelInteractionByIDRequest{
        ID: "YOUR_INTERACTION_ID",
    })
    if err != nil {
        log.Fatal(err)
    }

    // Delete the interaction record entirely
    _, err = client.Interactions.Delete(ctx, operations.DeleteInteractionRequest{
        ID: "YOUR_INTERACTION_ID",
    })
    if err != nil {
        log.Fatal(err)
    }
}
```

@tab REST

```bash
# Cancel the interaction
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions/YOUR_INTERACTION_ID/cancel" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20"

# Delete the interaction
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/interactions/YOUR_INTERACTION_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20"
```

@tab CLI

```bash
gemini-api agent cancel YOUR_INTERACTION_ID
gemini-api agent delete-interaction YOUR_INTERACTION_ID
```

:::


## 后续步骤

*   阅读 [Interactions API 概览](/docs/interactions-overview)，了解会话与状态管理。
*   参阅[流式交互](/docs/streaming)指南，了解实时事件更新的详细信息。
*   探索[托管智能体快速入门](/docs/managed-agents-quickstart)，构建有状态的多轮智能体。
