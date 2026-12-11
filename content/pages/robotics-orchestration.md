---
title: 机器人任务编排
description: 通过自定义机器人 API 驱动 Gemini Robotics ER 模型，编排「把方块放入碗中」的抓取放置任务示例。
updated: 2026-12-11
---

Gemini Robotics ER 模型能够规划任务并进行空间推理，推断为完成目标应执行哪些动作、移动哪些物体。本页展示了一个示例：通过自定义机器人 API [驱动抓取放置](/docs/robotics-orchestration#calling-custom-robot-api)操作，来编排将物品放入碗中的任务。本示例使用标准的 Gemini ER 2 模型；如需流式示例，请参阅 [Gemini ER 2 流式指南](/docs/robotics-streaming)。

完整可运行的代码请参阅[机器人 cookbook](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb)。

## 使用自定义机器人 API

本示例演示如何使用自定义机器人 API 进行任务编排。它引入了一个为抓取放置操作设计的模拟（mock）API。任务是拿起一个蓝色方块并将其放入一个橙色碗中：

![机器人抓取放置任务示意图](https://www.gstatic.com/cloud-cms/72b8ac1bd64a03b5aba649473997ecba.png)

本示例使用以下模拟机器人 API：


:::tabs

@tab Python

```python
def move(x, y, high):
  print(f"Mock Robot: Moving to coordinates: {x}, {y}, {'high above table' if high else 'down at table level'}")

def setGripperState(opened):
  print(f"Mock Robot: {'Opening gripper' if opened else 'Closing gripper'}")

robot_origin_y = 300
robot_origin_x = 500

move_function = {
    "type": "function",
    "name": "move",
    "description": "Moves the arm to the given coordinates.",
    "parameters": {
        "type": "object",
        "properties": {
            "x": {"type": "integer", "description": "X coordinate relative to the origin"},
            "y": {"type": "integer", "description": "Y coordinate relative to the origin"},
            "high": {"type": "boolean", "description": "Set to True to lift the robot arm above the scene for avoiding obstacles. Set to False to place the gripper on the surface."}
        },
        "required": ["x", "y", "high"]
    }
}

set_gripper_state_function = {
    "type": "function",
    "name": "setGripperState",
    "description": "Opens or closes the robot's gripper.",
    "parameters": {
        "type": "object",
        "properties": {
            "opened": {"type": "boolean", "description": "True opens the gripper, False closes the gripper."}
        },
        "required": ["opened"]
    }
}
```

@tab JavaScript

```javascript
import * as fs from "node:fs";
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI();
const MODEL_ID = "gemini-robotics-er-2-preview";

function move({ x, y, high }) {
  console.log(
    `Mock Robot: Moving to coordinates: ${x}, ${y}, ${
      high ? "high above table" : "down at table level"
    }`
  );
}

function setGripperState({ opened }) {
  console.log(`Mock Robot: ${opened ? "Opening gripper" : "Closing gripper"}`);
}

const robotOriginY = 300;
const robotOriginX = 500;

const moveFunction = {
  type: "function",
  name: "move",
  description: "Moves the arm to the given coordinates.",
  parameters: {
    type: "object",
    properties: {
      x: { type: "integer", description: "X coordinate relative to the origin" },
      y: { type: "integer", description: "Y coordinate relative to the origin" },
      high: {
        type: "boolean",
        description:
          "Set to True to lift the robot arm above the scene for avoiding obstacles. Set to False to place the gripper on the surface.",
      },
    },
    required: ["x", "y", "high"],
  },
};

const setGripperStateFunction = {
  type: "function",
  name: "setGripperState",
  description: "Opens or closes the robot's gripper.",
  parameters: {
    type: "object",
    properties: {
      opened: {
        type: "boolean",
        description: "True opens the gripper, False closes the gripper.",
      },
    },
    required: ["opened"],
  },
};
```

:::


**以下示例**会将提示词与图像连同工具定义一起发送给模型。随后它会运行一个智能体循环：在每次模型响应之后，执行模型请求的所有函数调用（`move`、`setGripperState`），通过 `previous_interaction_id` 将结果返回给模型，并重复这一过程，直到模型不再调用函数或达到步数上限。


:::tabs

@tab Python

```python
prompt = (
    "You are a robotic arm with six degrees-of-freedom. "
    f"The origin point for calculating the moves is at normalized point y={robot_origin_y}, x={robot_origin_x}. "
    "Use this as the new (0,0) for calculating moves, allowing x and y to be negative.\n\n"
    "Find the blue block and the orange bowl. Calculate their coordinates relative to the origin.\n"
    "Perform a pick and place operation where you pick up the blue block and place it into the orange bowl. "
    "Call the appropriate sequence of functions to complete this operation."
)

# 1. Initial Interaction
interaction = client.interactions.create(
    model=MODEL_ID,
    input=[{"type": "user_input", "content": [
        {"type": "image", "data": img_b64, "mime_type": "image/png"},
        {"type": "text", "text": prompt}
    ]}],
    tools=[move_function, set_gripper_state_function],
    generation_config={"thinking_level": "low"}
)

print("\n--- Executing Orchestrated Plan ---")

max_steps = 15 # Safety limit to prevent infinite loops
step_count = 0

# 2. The Agentic Loop
while step_count < max_steps:
    step_count += 1

    # Check if the model wants to call any functions
    tool_calls = [step for step in interaction.steps if step.type == "function_call"]

    if not tool_calls:
        # If no tools were called, the model is finished with the sequence
        print("Sequence complete.")
        if interaction.output_text:
            print(f"Model Summary: {interaction.output_text}")
        break

    function_results = []

    for step in tool_calls:
        function_name = step.name
        arguments = step.arguments

        # Execute the mock function
        if function_name == "move":
            move(**arguments)
        elif function_name == "setGripperState":
            setGripperState(**arguments)
        else:
            print(f"Unknown function: {function_name}")

        # 3. Create a result object to tell the model the function succeeded
        function_results.append({
            "type": "function_result",
            "name": step.name,
            "call_id": step.id,
            "result": [{"type": "text", "text": '{"status": "success"}'}]
        })

    # 4. Send the results back to the model, passing previous_interaction_id
    # so it remembers the conversation history and generates the NEXT step
    interaction = client.interactions.create(
        model=MODEL_ID,
        previous_interaction_id=interaction.id,
        tools=[move_function, set_gripper_state_function],
        input=function_results,
        generation_config={"thinking_level": "low"},
    )
```

@tab JavaScript

```javascript
const imgB64 = fs.readFileSync("robot-api-example.png", { encoding: "base64" });

const prompt =
  "You are a robotic arm with six degrees-of-freedom. " +
  `The origin point for calculating the moves is at normalized point y=${robotOriginY}, x=${robotOriginX}. ` +
  "Use this as the new (0,0) for calculating moves, allowing x and y to be negative.\n\n" +
  "Find the blue block and the orange bowl. Calculate their coordinates relative to the origin.\n" +
  "Perform a pick and place operation where you pick up the blue block and place it into the orange bowl. " +
  "Call the appropriate sequence of functions to complete this operation.";

// 1. Initial Interaction
let interaction = await client.interactions.create({
  model: MODEL_ID,
  input: [
    {
      type: "user_input",
      content: [
        { type: "image", data: imgB64, mime_type: "image/png" },
        { type: "text", text: prompt },
      ],
    },
  ],
  tools: [moveFunction, setGripperStateFunction],
  generation_config: { thinking_level: "low" },
});

console.log("\n--- Executing Orchestrated Plan ---");

const maxSteps = 15; // Safety limit to prevent infinite loops
let stepCount = 0;

// 2. The Agentic Loop
while (stepCount < maxSteps) {
  stepCount += 1;

  // Check if the model wants to call any functions
  const toolCalls = (interaction.steps || []).filter(
    (step) => step.type === "function_call"
  );

  if (toolCalls.length === 0) {
    // If no tools were called, the model is finished with the sequence
    console.log("Sequence complete.");
    if (interaction.output_text) {
      console.log(`Model Summary: ${interaction.output_text}`);
    }
    break;
  }

  const functionResults = [];

  for (const step of toolCalls) {
    const functionName = step.name;
    const args = step.arguments;

    // Execute the mock function
    if (functionName === "move") {
      move(args);
    } else if (functionName === "setGripperState") {
      setGripperState(args);
    } else {
      console.log(`Unknown function: ${functionName}`);
    }

    // 3. Create a result object to tell the model the function succeeded
    functionResults.push({
      type: "function_result",
      name: step.name,
      call_id: step.id,
      result: [{ type: "text", text: '{"status": "success"}' }],
    });
  }

  // 4. Send the results back to the model, passing previous_interaction_id
  // so it remembers the conversation history and generates the NEXT step
  interaction = await client.interactions.create({
    model: MODEL_ID,
    previous_interaction_id: interaction.id,
    tools: [moveFunction, setGripperStateFunction],
    input: functionResults,
    generation_config: { thinking_level: "low" },
  });
}
```

:::


**以下内容**展示了模型基于该提示词和模拟机器人 API 可能产生的输出。输出中包含了模型串联在一起的各个机器人函数调用的输出。

```none
--- Executing Orchestrated Plan ---
Mock Robot: Opening gripper
Mock Robot: Moving to coordinates: 160, 440, high above table
Mock Robot: Moving to coordinates: 160, 440, down at table level
Mock Robot: Closing gripper
Mock Robot: Moving to coordinates: 160, 440, high above table
Mock Robot: Moving to coordinates: -250, 60, high above table
Mock Robot: Moving to coordinates: -250, 60, down at table level
Mock Robot: Opening gripper
Mock Robot: Moving to coordinates: -250, 60, high above table
Sequence complete.
Model Summary: I have completed the task of picking up the blue block and placing it into the orange bowl.
```

## 接下来

*   [机器人流式处理](/docs/robotics-streaming) — 带函数调用的实时流式传输（仅限 Gemini Robotics ER 2）。
*   [视频理解](/docs/robotics-video-progress) — 从视频中跟踪任务进度（仅限 ER 2）。
*   [空间推理](/docs/robotics-spatial) — 指向、跟踪和边界框示例。
