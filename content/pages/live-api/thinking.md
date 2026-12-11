---
title: Live 思考
description: 为实时语音会话开启后台推理：thinking_level 选择、interaction_status 生命周期与异步工具调用。
updated: 2026-12-11
---

Gemini Live API 支持与 Gemini 模型进行实时、双向的语音对话。

标准语音模型非常适合即时的来回对话。你对模型说话，它立即生成语音回复。但当请求需要规划、复杂分析或外部工具时，直接响应就会遇到瓶颈。模型只能在无推理的情况下作答，或者在等待工具完成时默默停顿。

Live API 中的思考功能为 [`gemini-4-live`](/docs/models/gemini-4-live)（以及旧版 `gemini-3.8-live-extended-thinking`）上的实时语音会话增加了后台推理。在 `gemini-4-live` 上，`thinking_level` 参数可在同一个统一端点上选择模式：

-   **快速默认模式**（省略 `thinking_level` 或设为 `MINIMAL`）：最低延迟，适合即时的来回对话。
-   **后台推理模式**（`thinking_level` 设为 `LOW`、`MEDIUM` 或 `HIGH`）：模型在后台规划并调用异步工具，同时说出自然的对话式更新，以保持交互活跃。

后台推理从两个方面改变了对话生命周期：

-   **对话填充语**：模型在后台执行工具时说出中间更新（例如“正在查询航班选项”）。
-   **交互状态跟踪**：由于模型在单次请求期间可能多次说话，服务器会在后台处理期间发出 `interaction_status: "IN_PROGRESS"`，并在整体任务完成时发出 `interaction_status: "IDLE"`。

下图对比了标准 Live 语音会话与带后台推理的思考功能之间的交互生命周期：

![](https://www.gstatic.com/cloud-cms/d358052eb48e0aed4b9d7b95d66c61c0.svg)

## 选择合适的思考等级

配置 [`gemini-4-live`](/docs/models/gemini-4-live) 时，主要权衡三个因素：响应延迟、任务复杂度和客户端状态处理。

### 何时使用快速默认模式（`MINIMAL` 或省略）

当低延迟对话语音智能体需要即时轮流发言且任务比较直接时，在 `gemini-4-live` 上省略 `thinking_level` 或设置 `thinking_level="MINIMAL"`。

-   **对话式语音助手**：客服分诊、语言练习、语音搜索和互动讲故事。
-   **快速工具执行**：外部工具在毫秒级返回的工作流（例如读取传感器数值或控制智能设备）。
-   **简单的客户端逻辑**：每轮用户输入只收到一次模型响应的应用，`turnComplete: true` 能可靠地指示会话何时空闲。

### 何时使用更深入的思考（`LOW`、`MEDIUM` 或 `HIGH`）

当你的智能体需要评估复杂数据、规划多个步骤，或处理需要数秒才能运行完的工具时，请在 `gemini-4-live` 上将 `thinking_level` 设为 `LOW`、`MEDIUM` 或 `HIGH`。

-   **多步诊断与支持**：技术支持智能体跨多个日志、错误码和配置检查来诊断系统问题。
-   **协同数据检索**：旅行和预订智能体通过并行 API 调用搜索航班、查询酒店并比较价格。
-   **STEM 与代码辅导**：教育智能体在开口解释之前验证公式、调试代码或推演多步逻辑。
-   **掩盖工具延迟**：长时间运行的函数原本会让听众尴尬地等待，这类语音体验可以受益。

### 关键差异摘要

下表总结了 `gemini-4-live` 两种模式之间的技术差异：


| 功能 | 快速默认模式（`MINIMAL` 或省略） | 更深入的思考模式（`LOW`、`MEDIUM`、`HIGH`） |
| --- | --- | --- |
| **主要用例** | 低延迟语音智能体、直接命令、快速工具 | 多步问题求解、复杂规划、多工具工作流 |
| **模型端点** | `gemini-4-live` | `gemini-4-live` |
| **推理配置** | 省略 `thinking_level` 或设为 `MINIMAL` | 将 `thinking_level` 设为 `LOW`、`MEDIUM` 或 `HIGH`（支持 `include_thoughts`；不支持 `thinking_budget` 和 `XHIGH`） |
| **轮次边界** | `turnComplete: true` 结束本轮并回到空闲 | `turnComplete: true` 结束一段话语；`server_content.interaction_status` 控制会话生命周期 |
| **对话填充语** | 模型直接响应，没有后台思考延迟 | 模型在处理过程中流式输出中间对话更新 |
| **工具执行** | 支持同步（`BLOCKING`）和异步（`NON_BLOCKING`）工具，以及函数响应调度 | 要求声明异步（`NON_BLOCKING`）工具；不支持 `BLOCKING` 调用和函数响应调度 |


## 迁移与集成路径

按以下步骤升级现有语音应用，或在 `gemini-4-live` 会话中启用思考功能。

### 从 Gemini 3.8 Live 或 3.1 Flash Live 升级

对于使用 `gemini-3.8-live` 或 `gemini-3.1-flash-live-preview` 的现有语音应用，将模型字符串更新为 `gemini-4-live` 并省略 `thinking_level`（或设为 `MINIMAL`），即可保持同样快速的轮次生命周期：

```json
{
  "setup": {
    "model": "models/gemini-4-live"
  }
}
```

轮次生命周期和 `turnComplete` 信号保持不变。

### 采用思考功能

要在 `gemini-4-live` 上启用后台推理（或从 `gemini-3.8-live-extended-thinking` 迁移），需要更新三个集成点：

1.  **跟踪 `server_content.interaction_status` 而不是 `turnComplete`**：在思考会话中，模型在推理时会发出中途语音更新。请检查 `server_content` 上的 `interaction_status`（它与 `turn_complete` 一起发送）来管理 UI 状态。只有当 `interaction_status` 为 `IDLE` 时才回到空闲状态。


:::tabs

@tab Python

```python
if message.server_content:
    status = message.server_content.interaction_status
    if status == types.InteractionStatus.IDLE:
        # Ready for user input
        set_ui_state("listening")
    elif status == types.InteractionStatus.IN_PROGRESS:
        # Reasoning or executing tools
        set_ui_state("thinking")
```

@tab JavaScript

```javascript
const status = message.serverContent?.interactionStatus;
if (status === 'IDLE') {
  // Ready for user input
  setUiState('listening');
} else if (status === 'IN_PROGRESS') {
  // Reasoning or executing tools
  setUiState('thinking');
}
```

:::



1. **声明非阻塞函数**：为所有函数声明设置 `"behavior": "NON_BLOCKING"`。更深入的思考等级会异步运行工具，同时流式输出语音更新。同步的 `BLOCKING` 工具和函数响应调度（`SILENT`、`WHEN_IDLE`、`INTERRUPT`）会返回错误。


:::tabs

@tab Python

```python
search_flights = types.FunctionDeclaration(
    name="search_flights",
    description="Searches for available flights.",
    behavior="NON_BLOCKING",
    parameters={
        "type": "OBJECT",
        "properties": {
            "destination": {"type": "STRING"},
        },
        "required": ["destination"],
    },
)
```

@tab JavaScript

```javascript
const searchFlights = {
  name: 'search_flights',
  description: 'Searches for available flights.',
  behavior: 'NON_BLOCKING',
  parameters: {
    type: 'OBJECT',
    properties: {
      destination: { type: 'STRING' },
    },
    required: ['destination'],
  },
};
```

:::



1. **配置推理深度**：在会话配置中设置 `thinking_config` 来调整推理等级（`LOW`、`MEDIUM` 或 `HIGH`）。省略 `thinking_level` 或设为 `MINIMAL` 可保持快速默认模式。


:::tabs

@tab Python

```python
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    thinking_config=types.ThinkingConfig(
        thinking_level="low",
    ),
    tools=[types.Tool(function_declarations=[search_flights])],
)
```

@tab JavaScript

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  thinkingConfig: {
    thinkingLevel: 'low',
  },
  tools: [{ functionDeclarations: [searchFlights] }],
};
```

:::


## 协议对比

本节对比 Live API 会话各阶段交换的 WebSocket 消息。

### 第 1 步：会话设置

两种模式都连接到同一个 WebSocket 端点：

```text
wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=$API_KEY
```

-   **完全相同**：WebSocket URL、API 密钥认证和模型字符串（`models/gemini-4-live`）。
-   **思考配置**：添加 `thinkingConfig` 并将 `thinkingLevel` 设为 `LOW`、`MEDIUM` 或 `HIGH` 即可启用后台推理。
-   **工具行为**：更深入的思考等级要求函数声明带有 `"behavior": "NON_BLOCKING"`。


:::tabs

@tab 快速默认模式

```json
{
  "setup": {
    "model": "models/gemini-4-live",
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {
          "prebuiltVoiceConfig": {
            "voiceName": "Puck"
          }
        }
      }
    }
  }
}
```

@tab 更深入的思考模式

```json
{
  "setup": {
    "model": "models/gemini-4-live",
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {
          "prebuiltVoiceConfig": {
            "voiceName": "Puck"
          }
        }
      },
      "thinkingConfig": {
        "thinkingLevel": "LOW"
      }
    },
    "tools": [{
      "functionDeclarations": [{
        "name": "searchFlights",
        "description": "Searches for flights between cities.",
        "behavior": "NON_BLOCKING",
        "parameters": {
          "type": "OBJECT",
          "properties": {
            "destination": { "type": "STRING" }
          },
          "required": ["destination"]
        }
      }]
    }]
  }
}
```

:::


两种模式在连接成功后都会收到相同的服务器确认：

```json
{
  "setupComplete": {}
}
```

### 第 2 步：用户音频输入

两种模式的音频流式传输完全相同。实时的 16kHz 原始 PCM 音频块通过 `realtimeInput` 流式发送：

```json
{
  "realtimeInput": {
    "audio": {
      "data": "UklGRiQAAABXQVZF...",
      "mimeType": "audio/pcm;rate=16000"
    }
  }
}
```

### 第 3 步：模型响应与状态生命周期

两种模式都在 `serverContent.modelTurn` 中流式输出 24kHz PCM 音频块。但生命周期管理有所不同：

#### 快速默认模式的响应流程

1.  服务器流式输出本轮的音频块。
2.  服务器发送 `turnComplete: true`，表示模型已说完且会话空闲。

```json
// 1. Audio stream chunks
{
  "serverContent": {
    "modelTurn": {
      "parts": [
        {
          "inlineData": {
            "mimeType": "audio/pcm;rate=24000",
            "data": "..."
          }
        }
      ]
    }
  }
}

// 2. Turn completion -> Signals client to switch UI to Idle/Listening
{
  "serverContent": {
    "turnComplete": true
  }
}
```

#### 更深入思考模式的响应流程

1.  **语音填充**：模型发出中途语音（例如*“正在查询飞往西雅图的航班……”*），同时带有 `turnComplete: true` 和 `interactionStatus: "IN_PROGRESS"`。
2.  **异步工具调用**：服务器在 `interactionStatus` 保持 `"IN_PROGRESS"` 时发出工具调用，表示服务器正在积极处理这个多步轮次并等待工具响应。
3.  **工具响应**：客户端执行函数并返回输出。
4.  **最终响应**：服务器以 `turnComplete: true` 和 `interactionStatus: "IDLE"` 交付完整答案。

```json
// 1. Spoken verbal filler while background reasoning proceeds
{
  "serverContent": {
    "modelTurn": {
      "parts": [
        {
          "inlineData": {
            "mimeType": "audio/pcm;rate=24000",
            "data": "..."
          }
        }
      ]
    },
    "turnComplete": true,
    "interactionStatus": "IN_PROGRESS"
  }
}

// 2. Asynchronous tool call emitted while the interaction remains in progress
{
  "toolCall": {
    "functionCalls": [
      {
        "id": "call_123",
        "name": "searchFlights",
        "args": {
          "destination": "Seattle"
        }
      }
    ]
  }
}

// 3. Client executes function and returns result
{
  "toolResponse": {
    "functionResponses": [
      {
        "response": {
          "output": {
            "flight": "DL 145",
            "price": "$145"
          }
        },
        "id": "call_123"
      }
    ]
  }
}

// 4. Final spoken answer delivered -> session transitions to IDLE when done
{
  "serverContent": {
    "modelTurn": {
      "parts": [
        {
          "inlineData": {
            "mimeType": "audio/pcm;rate=24000",
            "data": "..."
          }
        }
      ]
    },
    "interactionStatus": "IDLE",
    "turnComplete": true
  }
}
```

## SDK 实现示例

以下示例展示如何使用 Google GenAI SDK 配置思考功能并处理 `interaction_status`。


:::tabs

@tab Python

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model = "gemini-4-live"

# Define non-blocking function declaration
search_flights = types.FunctionDeclaration(
    name="search_flights",
    description="Searches for available flights to a destination.",
    behavior="NON_BLOCKING",
    parameters={
        "type": "OBJECT",
        "properties": {
            "destination": {"type": "STRING"}
        },
        "required": ["destination"]
    }
)

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    thinking_config=types.ThinkingConfig(
        thinking_level="low"
    ),
    tools=[types.Tool(function_declarations=[search_flights])]
)

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session connected with Thinking")

        async for message in session.receive():
            # Inspect server_content.interaction_status for lifecycle tracking
            status = (
                message.server_content.interaction_status
                if message.server_content
                else None
            )
            if status:
                print(f"Interaction status: {status}")

            # Handle audio output parts
            if message.server_content and message.server_content.model_turn:
                for part in message.server_content.model_turn.parts:
                    if part.inline_data:
                        # Process 24kHz audio chunk
                        pass

            # Handle asynchronous tool call
            if message.tool_call:
                for call in message.tool_call.function_calls:
                    print(f"Executing tool: {call.name}")
                    # Simulate function execution
                    response = types.FunctionResponse(
                        id=call.id,
                        name=call.name,
                        response={"result": "Flight DL 145 ($145)"}
                    )
                    await session.send_tool_response(
                        function_responses=[response]
                    )

            # Status is IDLE when reasoning and all turns are complete
            if status == types.InteractionStatus.IDLE:
                print("Session is idle and ready for user input.")

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality } from '@google/genai';

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-4-live';

const searchFlights = {
  name: 'search_flights',
  description: 'Searches for available flights to a destination.',
  behavior: 'NON_BLOCKING',
  parameters: {
    type: 'OBJECT',
    properties: {
      destination: { type: 'STRING' }
    },
    required: ['destination']
  }
};

const config = {
  responseModalities: [Modality.AUDIO],
  thinkingConfig: {
    thinkingLevel: 'low'
  },
  tools: [{ functionDeclarations: [searchFlights] }]
};

async function main() {
  const session = await ai.live.connect({
    model: model,
    config: config,
    callbacks: {
      onopen: () => console.log('Session connected'),
      onmessage: (message) => {
        const status = message.serverContent?.interactionStatus;
        if (status) {
          console.log(`Interaction status: ${status}`);
        }

        if (message.toolCall) {
          for (const call of message.toolCall.functionCalls) {
            console.log(`Executing tool: ${call.name}`);
            session.sendToolResponse({
              functionResponses: [{
                id: call.id,
                name: call.name,
                response: { result: 'Flight DL 145 ($145)' }
              }]
            });
          }
        }

        if (status === 'IDLE') {
          console.log('Session is idle and waiting for input.');
        }
      }
    }
  });
}

main();
```

:::


## 后续步骤

-   阅读 [Gemini 4 Live](/docs/models/gemini-4-live)模型页面。
-   查阅[模型对比](/docs/live-api/capabilities#model-comparison)表，了解所有 Live API 模型的详细功能对比。
-   在 [Live API 工具使用](/docs/live-api/tools)指南中进一步了解函数调用。
-   参阅[会话管理](/docs/live-api/session-management)，了解如何处理会话恢复和上下文生命周期。
