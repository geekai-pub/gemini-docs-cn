---
title: Live 工具调用
description: 了解 Live API 支持的工具：函数调用（含同步与异步模式）、使用 Google 搜索进行 Grounding，以及多种工具的组合使用。
updated: 2026-12-11
---

工具使用让 Live API 不再局限于对话：它可以在保持实时连接的同时在现实世界中执行动作并引入外部上下文。你可以在 Live API 中定义[函数调用](/docs/function-calling)和 [Google 搜索](/docs/google-search)等工具。

## 支持的工具概览


| 工具 | Gemini 4 Live | Gemini 3.8 Live | Gemini 3.8 Live Extended Thinking | Gemini 3.1 Flash Live Preview | Gemini 2.5 Flash Live Preview |
| --- | --- | --- | --- | --- | --- |
| **搜索** | 支持 | 支持 | 支持 | 支持 | 支持 |
| **函数调用** | 支持（在默认/MINIMAL 模式下支持同步和[异步](/docs/live-api/tools#async-function-calling)；在 LOW/MEDIUM/HIGH 模式下[仅支持异步](/docs/live-api/tools#async-function-calling)） | 支持（同步和[异步](/docs/live-api/tools#async-function-calling)） | 支持（[仅异步](/docs/live-api/tools#async-function-calling)） | 支持（仅同步） | 支持（同步和[异步](/docs/live-api/tools#async-function-calling)） |
| **Google Maps** | 不支持 | 不支持 | 不支持 | 不支持 | 不支持 |
| **代码执行** | 不支持 | 不支持 | 不支持 | 不支持 | 不支持 |
| **URL 上下文** | 不支持 | 不支持 | 不支持 | 不支持 | 不支持 |


## 函数调用

Live API 支持函数调用，与普通的内容生成请求一样。函数调用让 Live API 能够与外部数据和程序交互，极大地扩展你的应用所能完成的事情。

你可以在会话配置中定义函数声明。收到工具调用后，客户端应使用 `session.send_tool_response` 方法回复一组 `FunctionResponse` 对象。

进一步了解请参阅[函数调用教程](/docs/function-calling)。


:::note
与 `generateContent` API 不同，Live API 不支持自动处理工具响应。你必须在客户端代码中手动处理工具响应。
:::


:::tabs

@tab Python

```python
import asyncio
import wave
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})

model = "gemini-4-live"

# Simple function definitions
turn_on_the_lights = {"name": "turn_on_the_lights"}
turn_off_the_lights = {"name": "turn_off_the_lights"}

tools = [{"function_declarations": [turn_on_the_lights, turn_off_the_lights]}]
config = {"response_modalities": ["AUDIO"], "tools": tools}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        prompt = "Turn on the lights please"
        await session.send_client_content(turns={"parts": [{"text": prompt}]})

        wf = wave.open("audio.wav", "wb")
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(24000) # Output is 24kHz

        async for response in session.receive():
            if response.data is not None:
                wf.writeframes(response.data)
            elif response.tool_call:
                print("The tool was called")
                function_responses = []
                for fc in response.tool_call.function_calls:
                    function_response = types.FunctionResponse(
                        id=fc.id,
                        name=fc.name,
                        response={ "result": "ok" } # simple, hard-coded function response
                    )
                    function_responses.append(function_response)

                await session.send_tool_response(function_responses=function_responses)

        wf.close()

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality } from '@google/genai';
import * as fs from "node:fs";
import pkg from 'wavefile'; // npm install wavefile
const { WaveFile } = pkg;

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-4-live';

// Simple function definitions
const turn_on_the_lights = { name: "turn_on_the_lights" } // , description: '...', parameters: { ... }
const turn_off_the_lights = { name: "turn_off_the_lights" }

const tools = [{ functionDeclarations: [turn_on_the_lights, turn_off_the_lights] }]

const config = {
  responseModalities: [Modality.AUDIO],
  tools: tools
}

async function live() {
  const responseQueue = [];

  async function waitMessage() {
    let done = false;
    let message = undefined;
    while (!done) {
      message = responseQueue.shift();
      if (message) {
        done = true;
      } else {
        await new Promise((resolve) => setTimeout(resolve, 100));
      }
    }
    return message;
  }

  async function handleTurn() {
    const turns = [];
    let done = false;
    while (!done) {
      const message = await waitMessage();
      turns.push(message);
      if (message.serverContent && message.serverContent.turnComplete) {
        done = true;
      } else if (message.toolCall) {
        done = true;
      }
    }
    return turns;
  }

  const session = await ai.live.connect({
    model: model,
    callbacks: {
      onopen: function () {
        console.debug('Opened');
      },
      onmessage: function (message) {
        responseQueue.push(message);
      },
      onerror: function (e) {
        console.debug('Error:', e.message);
      },
      onclose: function (e) {
        console.debug('Close:', e.reason);
      },
    },
    config: config,
  });

  const inputTurns = 'Turn on the lights please';
  session.sendClientContent({ turns: inputTurns });

  let turns = await handleTurn();

  for (const turn of turns) {
    if (turn.toolCall) {
      console.debug('A tool was called');
      const functionResponses = [];
      for (const fc of turn.toolCall.functionCalls) {
        functionResponses.push({
          id: fc.id,
          name: fc.name,
          response: { result: "ok" } // simple, hard-coded function response
        });
      }

      console.debug('Sending tool response...\n');
      session.sendToolResponse({ functionResponses: functionResponses });
    }
  }

  // Check again for new messages
  turns = await handleTurn();

  // Combine audio data strings and save as wave file
  const combinedAudio = turns.reduce((acc, turn) => {
      if (turn.data) {
          const buffer = Buffer.from(turn.data, 'base64');
          const intArray = new Int16Array(buffer.buffer, buffer.byteOffset, buffer.byteLength / Int16Array.BYTES_PER_ELEMENT);
          return acc.concat(Array.from(intArray));
      }
      return acc;
  }, []);

  const audioBuffer = new Int16Array(combinedAudio);

  const wf = new WaveFile();
  wf.fromScratch(1, 24000, '16', audioBuffer); // output is 24kHz
  fs.writeFileSync('audio.wav', wf.toBuffer());

  session.close();
}

async function main() {
  await live().catch((e) => console.error('got error', e));
}

await main();
```

:::


**仅凭一条提示词**，模型就能生成多个函数调用，以及把它们输出串联起来所需的代码。这些代码在沙箱环境中执行，并生成后续的 [BidiGenerateContentToolCall](/api-reference/live#BidiGenerateContentToolCall) 消息。

## 异步函数调用

在 [`gemini-4-live`](/docs/models/gemini-4-live) 和 [`gemini-3.8-live`](/docs/models/gemini-3.8-live) 上，函数调用默认以异步（`NON_BLOCKING`）方式运行，让你可以在函数执行的同时继续与模型交互。若希望暂停交互、等待工具结果返回，请将 `behavior` 显式设为 `BLOCKING`（在 `gemini-4-live` 的默认/`MINIMAL` 思考模式下，以及 `gemini-3.8-live` 上支持）。


:::note
当 `gemini-4-live` 的 `thinking_level` 为 `LOW`、`MEDIUM` 或 `HIGH` 时，只允许使用 `NON_BLOCKING` 函数声明，并且不支持函数响应调度（`SILENT`、`WHEN_IDLE`、`INTERRUPT`）。在 `gemini-3.8-live-extended-thinking` 上也必须使用异步调用。较旧的 `gemini-3.1-flash-live-preview` 不支持异步调用，会始终暂停执行，直到你发送工具响应。
:::


`behavior` 可按每个函数声明逐个显式配置：


:::tabs

@tab Python

```python
# Non-blocking function definition (default on gemini-4-live and gemini-3.8-live)
turn_on_the_lights = {"name": "turn_on_the_lights", "behavior": "NON_BLOCKING"}

# Blocking function definition (pauses interaction until tool response;
# supported in default/MINIMAL mode on gemini-4-live and on gemini-3.8-live)
turn_off_the_lights = {"name": "turn_off_the_lights", "behavior": "BLOCKING"}
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality, Behavior } from '@google/genai';

// Non-blocking function definition (default on gemini-4-live and gemini-3.8-live)
const turn_on_the_lights = { name: "turn_on_the_lights", behavior: Behavior.NON_BLOCKING };

// Blocking function definition (pauses interaction until tool response;
// supported in default/MINIMAL mode on gemini-4-live and on gemini-3.8-live)
const turn_off_the_lights = { name: "turn_off_the_lights", behavior: Behavior.BLOCKING };

const tools = [{ functionDeclarations: [turn_on_the_lights, turn_off_the_lights] }];
```

:::


`NON_BLOCKING` 确保函数异步运行，同时你可以继续与模型交互。

然后，你需要通过 `scheduling` 参数告诉模型在收到 `FunctionResponse` 时应如何表现。它可以：

* 立即打断当前正在做的事，并马上把它收到的响应告诉你（`scheduling="INTERRUPT"`），

* 等它完成当前正在做的事（`scheduling="WHEN_IDLE"`），

* 或者什么都不做，在后续讨论中再利用这些信息（`scheduling="SILENT"`）


:::tabs

@tab Python

```python
# for a non-blocking function definition, apply scheduling in the function response:
  function_response = types.FunctionResponse(
      id=fc.id,
      name=fc.name,
      response={
          "result": "ok",
          "scheduling": "INTERRUPT" # Can also be WHEN_IDLE or SILENT
      }
  )
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality, Behavior, FunctionResponseScheduling } from '@google/genai';

// for a non-blocking function definition, apply scheduling in the function response:
const functionResponse = {
  id: fc.id,
  name: fc.name,
  response: {
    result: "ok",
    scheduling: FunctionResponseScheduling.INTERRUPT // Can also be WHEN_IDLE or SILENT
  }
}
```

:::


## 使用 Google 搜索进行 Grounding

你可以在会话配置中启用「使用 Google 搜索进行 Grounding」。这会提高 Live API 的准确性并防止幻觉。进一步了解请参阅 [Grounding 教程](/docs/google-search)。


:::tabs

@tab Python

```python
import asyncio
import wave
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})

model = "gemini-4-live"

tools = [{'google_search': {}}]
config = {"response_modalities": ["AUDIO"], "tools": tools}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        prompt = "When did the last Brazil vs. Argentina soccer match happen?"
        await session.send_client_content(turns={"parts": [{"text": prompt}]})

        wf = wave.open("audio.wav", "wb")
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(24000) # Output is 24kHz

        async for chunk in session.receive():
            if chunk.server_content:
                if chunk.data is not None:
                    wf.writeframes(chunk.data)

                # The model might generate and execute Python code to use Search
                model_turn = chunk.server_content.model_turn
                if model_turn:
                    for part in model_turn.parts:
                        if part.executable_code is not None:
                            print(part.executable_code.code)

                        if part.code_execution_result is not None:
                            print(part.code_execution_result.output)

        wf.close()

if __name__ == "__main__":
    asyncio.run(main())
```

@tab JavaScript

```javascript
import { GoogleGenAI, Modality } from '@google/genai';
import * as fs from "node:fs";
import pkg from 'wavefile'; // npm install wavefile
const { WaveFile } = pkg;

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-4-live';

const tools = [{ googleSearch: {} }]
const config = {
  responseModalities: [Modality.AUDIO],
  tools: tools
}

async function live() {
  const responseQueue = [];

  async function waitMessage() {
    let done = false;
    let message = undefined;
    while (!done) {
      message = responseQueue.shift();
      if (message) {
        done = true;
      } else {
        await new Promise((resolve) => setTimeout(resolve, 100));
      }
    }
    return message;
  }

  async function handleTurn() {
    const turns = [];
    let done = false;
    while (!done) {
      const message = await waitMessage();
      turns.push(message);
      if (message.serverContent && message.serverContent.turnComplete) {
        done = true;
      } else if (message.toolCall) {
        done = true;
      }
    }
    return turns;
  }

  const session = await ai.live.connect({
    model: model,
    callbacks: {
      onopen: function () {
        console.debug('Opened');
      },
      onmessage: function (message) {
        responseQueue.push(message);
      },
      onerror: function (e) {
        console.debug('Error:', e.message);
      },
      onclose: function (e) {
        console.debug('Close:', e.reason);
      },
    },
    config: config,
  });

  const inputTurns = 'When did the last Brazil vs. Argentina soccer match happen?';
  session.sendClientContent({ turns: inputTurns });

  let turns = await handleTurn();

  let combinedData = '';
  for (const turn of turns) {
    if (turn.serverContent && turn.serverContent.modelTurn && turn.serverContent.modelTurn.parts) {
      for (const part of turn.serverContent.modelTurn.parts) {
        if (part.executableCode) {
          console.debug('executableCode: %s\n', part.executableCode.code);
        }
        else if (part.codeExecutionResult) {
          console.debug('codeExecutionResult: %s\n', part.codeExecutionResult.output);
        }
        else if (part.inlineData && typeof part.inlineData.data === 'string') {
          combinedData += atob(part.inlineData.data);
        }
      }
    }
  }

  // Convert the base64-encoded string of bytes into a Buffer.
  const buffer = Buffer.from(combinedData, 'binary');

  // The buffer contains raw bytes. For 16-bit audio, we need to interpret every 2 bytes as a single sample.
  const intArray = new Int16Array(buffer.buffer, buffer.byteOffset, buffer.byteLength / Int16Array.BYTES_PER_ELEMENT);

  const wf = new WaveFile();
  // The API returns 16-bit PCM audio at a 24kHz sample rate.
  wf.fromScratch(1, 24000, '16', intArray);
  fs.writeFileSync('audio.wav', wf.toBuffer());

  session.close();
}

async function main() {
  await live().catch((e) => console.error('got error', e));
}

await main();
```

:::


## 组合多个工具

你可以在 Live API 中组合使用多个工具，进一步增强应用的能力：


:::tabs

@tab Python

```python
prompt = """
Hey, I need you to do two things for me.

1. Use Google Search to look up information about the largest earthquake in California the week of Dec 5 2024?
2. Then turn on the lights

Thanks!
"""

tools = [
    {"google_search": {}},
    {"function_declarations": [turn_on_the_lights, turn_off_the_lights]},
]

config = {"response_modalities": ["AUDIO"], "tools": tools}

# ... remaining model call
```

@tab JavaScript

```javascript
const prompt = `Hey, I need you to do two things for me.

1. Use Google Search to look up information about the largest earthquake in California the week of Dec 5 2024?
2. Then turn on the lights

Thanks!
`

const tools = [
  { googleSearch: {} },
  { functionDeclarations: [turn_on_the_lights, turn_off_the_lights] }
]

const config = {
  responseModalities: [Modality.AUDIO],
  tools: tools
}

// ... remaining model call
```

:::


## 接下来

* 在[工具使用 cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_LiveAPI_tools.ipynb)中查看更多在 Live API 中使用工具的示例。

* 从 [Live API 能力指南](/docs/live-api/capabilities)了解功能与配置的完整说明。
