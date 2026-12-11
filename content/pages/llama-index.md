---
title: LlamaIndex
description: 使用 LlamaIndex 与 Gemini 构建多智能体研究工作流，涵盖工具、工作流编排与自定义工作流。
updated: 2026-12-11
---

LlamaIndex 是一个使用连接到你的数据的 LLM 来构建知识智能体的框架。本示例展示如何为研究智能体构建多智能体工作流。在 LlamaIndex 中，[
`Workflows`](https://docs.llamaindex.ai/en/stable/module_guides/workflow/)
是智能体与多智能体系统的构建模块。

你需要一个 Gemini API 密钥。如果你还没有，可以
[在 Google AI Studio 中获取](https://aistudio.google.com/apikey)。
首先，安装所有必需的 LlamaIndex 库。LlamaIndex 底层使用
`google-genai` 包。

```posix-terminal
pip install llama-index llama-index-utils-workflow llama-index-llms-google-genai llama-index-tools-google
```

## 在 LlamaIndex 中设置 Gemini

任何 LlamaIndex 智能体的引擎都是负责推理与文本处理的 LLM。本示例使用 Gemini 3 Flash。请确保把[你的 API 密钥设置为
环境变量](/docs/api-key)。

```python
import os
from llama_index.llms.google_genai import GoogleGenAI

# Set your API key in the environment elsewhere, or with os.environ['GEMINI_API_KEY'] = '...'
assert 'GEMINI_API_KEY' in os.environ

llm = GoogleGenAI(model="gemini-4-hydrogen")
```

## 构建工具

智能体使用工具与外部世界交互，例如搜索网页或存储信息。[LlamaIndex 中的工具
](https://docs.llamaindex.ai/en/stable/module_guides/deploying/agents/tools/)
可以是普通的 Python 函数，也可以从已有的 `ToolSpecs` 导入。
Gemini 内置了使用 Google 搜索的工具，本示例就用到了它。

```python
from google.genai import types

google_search_tool = types.Tool(
    google_search=types.GoogleSearch()
)

llm_with_search = GoogleGenAI(
    model="gemini-4-hydrogen",
    generation_config=types.GenerateContentConfig(tools=[google_search_tool])
)
```

现在用一个需要搜索的查询来测试 LLM 实例。本指南假定存在正在运行的事件循环（例如 `python -m asyncio` 或 Google Colab）。

```python
response = await llm_with_search.acomplete("What's the weather like today in Biarritz?")
print(response)
```

研究智能体将使用 Python 函数作为工具。构建执行此任务的系统有很多种方式。在本示例中，你将使用以下内容：

1. `search_web` 使用带 Google 搜索的 Gemini 在网页上搜索给定主题的信息。
2. `record_notes` 将网页上找到的研究内容保存到状态中，以便其他工具使用。
3. `write_report` 使用 `ResearchAgent` 找到的信息撰写报告。
4. `review_report` 审阅报告并提供反馈。

`Context` 类在智能体/工具之间传递状态，每个智能体都可以访问系统的当前状态。

```python
from llama_index.core.workflow import Context

async def search_web(ctx: Context, query: str) -> str:
    """Useful for searching the web about a specific query or topic"""
    response = await llm_with_search.acomplete(f"""Please research given this query or topic,
    and return the result\n<query_or_topic>{query}</query_or_topic>""")
    return response

async def record_notes(ctx: Context, notes: str, notes_title: str) -> str:
    """Useful for recording notes on a given topic."""
    current_state = await ctx.store.get("state")
    if "research_notes" not in current_state:
        current_state["research_notes"] = {}
    current_state["research_notes"][notes_title] = notes
    await ctx.store.set("state", current_state)
    return "Notes recorded."

async def write_report(ctx: Context, report_content: str) -> str:
    """Useful for writing a report on a given topic."""
    current_state = await ctx.store.get("state")
    current_state["report_content"] = report_content
    await ctx.store.set("state", current_state)
    return "Report written."

async def review_report(ctx: Context, review: str) -> str:
    """Useful for reviewing a report and providing feedback."""
    current_state = await ctx.store.get("state")
    current_state["review"] = review
    await ctx.store.set("state", current_state)
    return "Report reviewed."
```

## 构建多智能体助手

要构建多智能体系统，你需要定义智能体及其交互。你的系统将有三个智能体：

1. `ResearchAgent` 在网页上搜索给定主题的信息。
2. `WriteAgent` 使用 `ResearchAgent` 找到的信息撰写报告。
3. `ReviewAgent` 审阅报告并提供反馈。

本示例使用 `AgentWorkflow` 类创建一个多智能体系统，按顺序执行这些智能体。每个智能体接收一个 `system_prompt`，告诉它应该做什么，并提示如何与其他智能体协作。

你还可以选择使用 `can_handoff_to` 指定每个智能体可以同哪些其他智能体对话，从而帮助你的多智能体系统（如果不指定，它会自行尝试判断）。

```python
from llama_index.core.agent.workflow import (
    AgentInput,
    AgentOutput,
    ToolCall,
    ToolCallResult,
    AgentStream,
)
from llama_index.core.agent.workflow import FunctionAgent, ReActAgent

research_agent = FunctionAgent(
    name="ResearchAgent",
    description="Useful for searching the web for information on a given topic and recording notes on the topic.",
    system_prompt=(
        "You are the ResearchAgent that can search the web for information on a given topic and record notes on the topic. "
        "Once notes are recorded and you are satisfied, you should hand off control to the WriteAgent to write a report on the topic."
    ),
    llm=llm,
    tools=[search_web, record_notes],
    can_handoff_to=["WriteAgent"],
)

write_agent = FunctionAgent(
    name="WriteAgent",
    description="Useful for writing a report on a given topic.",
    system_prompt=(
        "You are the WriteAgent that can write a report on a given topic. "
        "Your report should be in a markdown format. The content should be grounded in the research notes. "
        "Once the report is written, you should get feedback at least once from the ReviewAgent."
    ),
    llm=llm,
    tools=[write_report],
    can_handoff_to=["ReviewAgent", "ResearchAgent"],
)

review_agent = FunctionAgent(
    name="ReviewAgent",
    description="Useful for reviewing a report and providing feedback.",
    system_prompt=(
        "You are the ReviewAgent that can review a report and provide feedback. "
        "Your feedback should either approve the current report or request changes for the WriteAgent to implement."
    ),
    llm=llm,
    tools=[review_report],
    can_handoff_to=["ResearchAgent","WriteAgent"],
)
```

智能体已定义完毕，现在你可以创建 `AgentWorkflow` 并运行它。

```python
from llama_index.core.agent.workflow import AgentWorkflow

agent_workflow = AgentWorkflow(
    agents=[research_agent, write_agent, review_agent],
    root_agent=research_agent.name,
    initial_state={
        "research_notes": {},
        "report_content": "Not written yet.",
        "review": "Review required.",
    },
)
```

在工作流执行期间，你可以把事件、工具调用和更新以流式输出到控制台。

```python
from llama_index.core.agent.workflow import (
    AgentInput,
    AgentOutput,
    ToolCall,
    ToolCallResult,
    AgentStream,
)

research_topic = """Write me a report on the history of the web.
Briefly describe the history of the world wide web, including
the development of the internet and the development of the web,
including 21st century developments"""

handler = agent_workflow.run(
    user_msg=research_topic
)

current_agent = None
current_tool_calls = ""
async for event in handler.stream_events():
    if (
        hasattr(event, "current_agent_name")
        and event.current_agent_name != current_agent
    ):
        current_agent = event.current_agent_name
        print(f"\n{'='*50}")
        print(f"🤖 Agent: {current_agent}")
        print(f"{'='*50}\n")
    elif isinstance(event, AgentOutput):
        if event.response.content:
            print("📤 Output:", event.response.content)
        if event.tool_calls:
            print(
                "🛠️ Planning to use tools:",
                [call.tool_name for call in event.tool_calls],
            )
    elif isinstance(event, ToolCallResult):
        print(f"🔧 Tool Result ({event.tool_name}):")
        print(f" Arguments: {event.tool_kwargs}")
        print(f" Output: {event.tool_output}")
    elif isinstance(event, ToolCall):
        print(f"🔨 Calling Tool: {event.tool_name}")
        print(f" With arguments: {event.tool_kwargs}")
```

工作流完成后，你可以打印报告的最终输出，以及评审智能体的最终审阅状态。

```python
state = await handler.ctx.store.get("state")
print("Report Content:\n", state["report_content"])
print("\n------------\nFinal Review:\n", state["review"])
```

## 使用自定义工作流更进一步

`AgentWorkflow` 是上手多智能体系统的绝佳方式。但如果你需要更多控制呢？你可以从零构建工作流。以下是你可能想构建自己工作流的一些原因：

* **对流程的更多控制**：你可以决定智能体所走的确切路径。这包括创建循环、在某些节点做出决策，或让智能体并行处理不同任务。

* **使用复杂数据**：超越纯文本。自定义工作流让你可以在输入和输出中使用更结构化的数据，例如 JSON 对象或自定义类。

* **处理不同媒体**：构建不仅能理解并处理文本，还能处理图像、音频和视频的智能体。

* **更智能的规划**：你可以设计一个先制定详细计划、再让智能体开始工作的工作流。这对需要多个步骤的复杂任务很有用。

* **启用自我纠正**：创建能够审视自身工作的智能体。如果输出不够好，智能体可以重试，形成不断改进的循环，直到结果完美。


要了解更多关于 LlamaIndex Workflows 的信息，请参阅 [LlamaIndex Workflows
文档](https://docs.llamaindex.ai/en/stable/module_guides/workflow/)。
