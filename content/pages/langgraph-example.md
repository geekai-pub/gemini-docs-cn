---
title: LangChain 与 LangGraph
description: 使用 LangGraph 以图结构构建有状态的 ReAct 智能体，并走查一个查询天气的完整示例。
updated: 2026-12-11
---

LangGraph 是一个用于构建有状态 LLM 应用的框架，因此是构建 ReAct（推理与行动）智能体的好选择。

ReAct 智能体将 LLM 推理与行动执行结合起来。它们迭代地思考、使用工具并依据观察采取行动以达成用户目标，动态调整其方法。这一模式在[《ReAct：在语言模型中协同推理与行动》](https://arxiv.org/abs/2210.03629)（2023 年）中提出，试图以类人的灵活方式解决问题，而非依赖僵化的工作流。

LangGraph 提供了一个预构建的 ReAct 智能体（
[`create_react_agent`](https://langchain-ai.github.io/langgraph/reference/prebuilt/#langgraph.prebuilt.chat_agent_executor.create_react_agent)），
当你需要对 ReAct 实现进行更多控制和自定义时，它表现出色。本指南将演示一个简化版本。

LangGraph 使用三个关键组件把智能体建模为图：

* `State`：共享数据结构（通常是 `TypedDict` 或 `Pydantic BaseModel`），表示应用的当前快照。
* `Nodes`：编码智能体的逻辑。它们接收当前 State 作为输入，执行某些计算或副作用，并返回更新后的 State，例如 LLM 调用或工具调用。
* `Edges`：根据当前 `State` 定义下一个要执行的 `Node`，支持条件逻辑与固定转换。

如果你还没有 API 密钥，可以从 [Google AI
Studio](https://aistudio.google.com/apikey) 获取一个。

```bash
pip install langgraph langchain-google-genai geopy requests
```

将你的 API 密钥设置在环境变量 `GEMINI_API_KEY` 中。

```python
import os

# Read your API key from the environment variable or set it manually
api_key = os.getenv("GEMINI_API_KEY")
```

为了更好地理解如何使用 LangGraph 实现 ReAct 智能体，本指南将带你走查一个实用示例。你将创建一个智能体，其目标是使用工具查询指定位置的当前天气。

对于这个天气智能体，出于演示目的，`State` 将维护进行中的对话历史（以消息列表形式）以及已执行步骤数的计数器（以整数形式）。

LangGraph 提供了一个辅助函数 `add_messages`，用于更新状态中的消息列表。它充当
[归约器](https://langchain-ai.github.io/langgraph/concepts/low_level/#reducers)，
接收当前列表以及新消息，并返回合并后的列表。它按消息 ID 处理更新，对于新的、未见过的消息，默认采用"仅追加"行为。


:::note
注意：由于状态中包含消息列表很常见，因此存在一个名为 `MessagesState` 的预构建状态，可用作基类。在本示例中，消息将被显式列出。
:::


```python
from typing import Annotated,Sequence, TypedDict

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages # helper function to add messages to the state

class AgentState(TypedDict):
    """The state of the agent."""
    messages: Annotated[Sequence[BaseMessage], add_messages]
    number_of_steps: int
```

接下来，定义你的天气工具。

```python
from langchain_core.tools import tool
from geopy.geocoders import Nominatim
from pydantic import BaseModel, Field
import requests

geolocator = Nominatim(user_agent="weather-app")

class SearchInput(BaseModel):
    location:str = Field(description="The city and state, e.g., San Francisco")
    date:str = Field(description="the forecasting date for when to get the weather format (yyyy-mm-dd)")

@tool("get_weather_forecast", args_schema=SearchInput, return_direct=True)
def get_weather_forecast(location: str, date: str):
    """Retrieves the weather using Open-Meteo API.

    Takes a given location (city) and a date (yyyy-mm-dd).

    Returns:
        A dict with the time and temperature for each hour.
    """
    # Note that Colab may experience rate limiting on this service. If this
    # happens, use a machine to which you have exclusive access.
    location = geolocator.geocode(location)
    if location:
        try:
            response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={location.latitude}&longitude={location.longitude}&hourly=temperature_2m&start_date={date}&end_date={date}")
            data = response.json()
            return dict(zip(data["hourly"]["time"], data["hourly"]["temperature_2m"]))
        except Exception as e:
            return {"error": str(e)}
    else:
        return {"error": "Location not found"}

tools = [get_weather_forecast]
```

现在初始化模型并将工具绑定到模型。

```python
from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI

# Create LLM class
llm = ChatGoogleGenerativeAI(
    model="gemini-4-hydrogen",
    max_retries=2,
    google_api_key=api_key,
)

# Bind tools to the model
model = llm.bind_tools([get_weather_forecast])

# Test the model with tools
res=model.invoke(f"What is the weather in Berlin on {datetime.today()}?")

print(res)
```

在运行智能体之前的最后一步是定义节点和边。在本示例中，你有两个节点和一条边。

- `call_tool` 节点，用于执行你的工具方法。LangGraph 为此提供了一个预构建节点，名为
  [ToolNode](https://langchain-ai.github.io/langgraph/how-tos/tool-calling/)。

- `call_model` 节点，使用 `model_with_tools` 调用模型。

- `should_continue` 边，决定是调用工具还是模型。


节点和边的数量不是固定的。你可以向图中添加任意数量的节点和边。例如，你可以添加一个用于生成结构化输出的节点，或者添加一个自我验证/反思节点，在调用工具或模型之前检查模型输出。

```python
from langchain_core.messages import ToolMessage
from langchain_core.runnables import RunnableConfig

tools_by_name = {tool.name: tool for tool in tools}

# Define our tool node
def call_tool(state: AgentState):
    outputs = []
    # Iterate over the tool calls in the last message
    for tool_call in state["messages"][-1].tool_calls:
        # Get the tool by name
        tool_result = tools_by_name[tool_call["name"]].invoke(tool_call["args"])
        outputs.append(
            ToolMessage(
                content=tool_result,
                name=tool_call["name"],
                tool_call_id=tool_call["id"],
            )
        )
    return {"messages": outputs}

def call_model(
    state: AgentState,
    config: RunnableConfig,
):
    # Invoke the model with the system prompt and the messages
    response = model.invoke(state["messages"], config)
    # This returns a list, which combines with the existing messages state
    # using the add_messages reducer.
    return {"messages": [response]}

# Define the conditional edge that determines whether to continue or not
def should_continue(state: AgentState):
    messages = state["messages"]
    # If the last message is not a tool call, then finish
    if not messages[-1].tool_calls:
        return "end"
    # default to continue
    return "continue"
```

所有智能体组件都已就绪，现在可以把它们组装起来。

```python
from langgraph.graph import StateGraph, END

# Define a new graph with our state
workflow = StateGraph(AgentState)

# 1. Add the nodes
workflow.add_node("llm", call_model)
workflow.add_node("tools", call_tool)
# 2. Set the entrypoint as `agent`, this is the first node called
workflow.set_entry_point("llm")
# 3. Add a conditional edge after the `llm` node is called.
workflow.add_conditional_edges(
    # Edge is used after the `llm` node is called.
    "llm",
    # The function that will determine which node is called next.
    should_continue,
    # Mapping for where to go next, keys are strings from the function return,
    # and the values are other nodes.
    # END is a special node marking that the graph is finish.
    {
        # If `tools`, then we call the tool node.
        "continue": "tools",
        # Otherwise we finish.
        "end": END,
    },
)
# 4. Add a normal edge after `tools` is called, `llm` node is called next.
workflow.add_edge("tools", "llm")

# Now we can compile and visualize our graph
graph = workflow.compile()
```

你可以使用 `draw_mermaid_png` 方法可视化你的图。

```python
from IPython.display import Image, display

display(Image(graph.get_graph().draw_mermaid_png()))
```

![](https://www.gstatic.com/cloud-cms/bc67bbee1b3ed11d67da9302ba9f3be4.png)

现在运行智能体。

```python
from datetime import datetime
# Create our initial message dictionary
inputs = {"messages": [("user", f"What is the weather in Berlin on {datetime.today()}?")]}

# call our graph with streaming to see the steps
for state in graph.stream(inputs, stream_mode="values"):
    last_message = state["messages"][-1]
    last_message.pretty_print()
```

现在你可以继续对话，询问另一个城市的天气，或请求进行比较。

```python
state["messages"].append(("user", "Would it be warmer in Munich?"))

for state in graph.stream(state, stream_mode="values"):
    last_message = state["messages"][-1]
    last_message.pretty_print()
```
