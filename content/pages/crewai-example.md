---
title: CrewAI
description: 用 CrewAI 编排多个 Gemini 智能体，分析客服数据、识别瓶颈并生成给首席运营官的报告。
updated: 2026-12-11
---

[CrewAI](https://docs.crewai.com/introduction) 是一个编排自主 AI 智能体的框架，这些智能体通过协作来完成复杂目标。它让你通过指定角色、目标和背景故事来定义智能体，然后为它们定义任务。

本示例演示如何用 Gemini 3 Flash 构建一个多智能体系统，分析客服数据以识别问题并提出流程改进建议，最终生成一份供首席运营官（COO）阅读的报告。

本指南将展示如何创建一支 AI 智能体「团队」，它们能够完成以下任务：

1. 获取并分析客服数据（本示例中为模拟数据）。
2. 识别反复出现的问题和流程瓶颈。
3. 提出可执行的改进建议。
4. 将发现汇编成一份适合 COO 阅读的简洁报告。

你需要一个 Gemini API 密钥。如果还没有，可以在 [Google AI Studio 中获取](https://aistudio.google.com/apikey)。

```posix-terminal
pip install "crewai[tools]"
```

将你的 Gemini API 密钥设置为名为 `GEMINI_API_KEY` 的环境变量，然后配置 CrewAI 使用 Gemini 模型。

```python
import os
from crewai import LLM

gemini_api_key = os.getenv("GEMINI_API_KEY")

gemini_llm = LLM(
    model='gemini/gemini-4-hydrogen',
    api_key=gemini_api_key,
)
```

## 定义组件

使用**工具**、**智能体**、**任务**以及**团队（Crew）**本身来构建 CrewAI 应用。以下小节将逐一说明这些组件。

### 工具

工具是智能体用来与外部世界交互或执行特定操作的能力。这里你定义了一个占位工具，用来模拟获取客服数据。在实际应用中，你会连接到数据库、API 或文件系统。有关工具的更多信息，请参阅 [CrewAI 工具指南](https://docs.crewai.com/concepts/tools)。

```python
from crewai.tools import BaseTool

# Placeholder tool for fetching customer support data
class CustomerSupportDataTool(BaseTool):
    name: str = "Customer Support Data Fetcher"
    description: str = (
      "Fetches recent customer support interactions, tickets, and feedback. "
      "Returns a summary string.")

    def _run(self, argument: str) -> str:
        # In a real scenario, this would query a database or API.
        # For this example, return simulated data.
        print(f"--- Fetching data for query: {argument} ---")
        return (
            """Recent Support Data Summary:

- 50 tickets related to 'login issues'. High resolution time (avg 48h).
- 30 tickets about 'billing discrepancies'. Mostly resolved within 12h.
- 20 tickets on 'feature requests'. Often closed without resolution.
- Frequent feedback mentions 'confusing user interface' for password reset.
- High volume of calls related to 'account verification process'.
- Sentiment analysis shows growing frustration with 'login issues' resolution time.
- Support agent notes indicate difficulty reproducing 'login issues'."""
        )

support_data_tool = CustomerSupportDataTool()
```

### 智能体

智能体是团队中的各个 AI 工作者。每个智能体都有特定的 `role`（角色）、`goal`（目标）、`backstory`（背景故事）、分配的 `llm`，以及可选的 `tools`（工具）。有关智能体的更多信息，请参阅 [CrewAI 智能体指南](https://docs.crewai.com/concepts/agents)。

```python
from crewai import Agent

# Agent 1: Data analyst
data_analyst = Agent(
    role='Customer Support Data Analyst',
    goal='Analyze customer support data to identify trends, recurring issues, and key pain points.',
    backstory=(
        """You are an expert data analyst specializing in customer support operations.
        Your strength lies in identifying patterns and quantifying problems from raw support data."""
    ),
    verbose=True,
    allow_delegation=False, # This agent focuses on its specific task
    tools=[support_data_tool], # Assign the data fetching tool
    llm=gemini_llm # Use the configured Gemini LLM
)

# Agent 2: Process optimizer
process_optimizer = Agent(
    role='Process Optimization Specialist',
    goal='Identify bottlenecks and inefficiencies in current support processes based on the data analysis. Propose actionable improvements.',
    backstory=(
        """You are a specialist in optimizing business processes, particularly in customer support.
        You excel at pinpointing root causes of delays and inefficiencies and suggesting concrete solutions."""
    ),
    verbose=True,
    allow_delegation=False,
    # No tools needed, this agent relies on the context provided by data_analyst.
    llm=gemini_llm
)

# Agent 3: Report writer
report_writer = Agent(
    role='Executive Report Writer',
    goal='Compile the analysis and improvement suggestions into a concise, clear, and actionable report for the COO.',
    backstory=(
        """You are a skilled writer adept at creating executive summaries and reports.
        You focus on clarity, conciseness, and highlighting the most critical information and recommendations for senior leadership."""
    ),
    verbose=True,
    allow_delegation=False,
    llm=gemini_llm
)
```

### 任务

任务为智能体定义具体的分工。每个任务都有 `description`（描述）、`expected_output`（预期输出），并分配给某个 `agent`（智能体）。任务默认按顺序执行，并包含前一个任务的上下文。有关任务的更多信息，请参阅 [CrewAI 任务指南](https://docs.crewai.com/concepts/tasks)。

```python
from crewai import Task

# Task 1: Analyze data
analysis_task = Task(
    description=(
        """Fetch and analyze the latest customer support interaction data (tickets, feedback, call logs)
        focusing on the last quarter. Identify the top 3-5 recurring issues, quantify their frequency
        and impact (e.g., resolution time, customer sentiment). Use the Customer Support Data Fetcher tool."""
    ),
    expected_output=(
        """A summary report detailing the key findings from the customer support data analysis, including:

- Top 3-5 recurring issues with frequency.
- Average resolution times for these issues.
- Key customer pain points mentioned in feedback.
- Any notable trends in sentiment or support agent observations."""
    ),
    agent=data_analyst # Assign task to the data_analyst agent
)

# Task 2: Identify bottlenecks and suggest improvements
optimization_task = Task(
    description=(
        """Based on the data analysis report provided by the Data Analyst, identify the primary bottlenecks
        in the support processes contributing to the identified issues (especially the top recurring ones).
        Propose 2-3 concrete, actionable process improvements to address these bottlenecks.
        Consider potential impact and ease of implementation."""
    ),
    expected_output=(
        """A concise list identifying the main process bottlenecks (e.g., lack of documentation for agents,
        complex escalation path, UI issues) linked to the key problems.
A list of 2-3 specific, actionable recommendations for process improvement
(e.g., update agent knowledge base, simplify password reset UI, implement proactive monitoring)."""
    ),
    agent=process_optimizer # Assign task to the process_optimizer agent
    # This task implicitly uses the output of analysis_task as context
)

# Task 3: Compile COO report
report_task = Task(
    description=(
        """Compile the findings from the Data Analyst and the recommendations from the Process Optimization Specialist
        into a single, concise executive report for the COO. The report should clearly state:

1. The most critical customer support issues identified (with brief data points).
2. The key process bottlenecks causing these issues.
3. The recommended process improvements.
Ensure the report is easy to understand, focuses on actionable insights, and is formatted professionally."""
    ),
    expected_output=(
        """A well-structured executive report (max 1 page) summarizing the critical support issues,
        underlying process bottlenecks, and clear, actionable recommendations for the COO.
        Use clear headings and bullet points."""
    ),
    agent=report_writer # Assign task to the report_writer agent
)
```

### 团队

`Crew` 把智能体和任务组合在一起，并定义工作流流程（例如「sequential」）。

```python
from crewai import Crew, Process

support_analysis_crew = Crew(
    agents=[data_analyst, process_optimizer, report_writer],
    tasks=[analysis_task, optimization_task, report_task],
    process=Process.sequential, # Tasks will run sequentially in the order defined
    verbose=True
)
```

## 运行团队

最后，用必要的输入启动团队执行。

```python
# Start the crew's work
print("--- Starting Customer Support Analysis Crew ---")
# The 'inputs' dictionary provides initial context if needed by the first task.
# In this case, the tool simulates data fetching regardless of the input.
result = support_analysis_crew.kickoff(inputs={'data_query': 'last quarter support data'})

print("--- Crew Execution Finished ---")
print("--- Final Report for COO ---")
print(result)
```

脚本现在将开始执行。`Data Analyst` 会使用该工具，`Process Optimizer` 会分析发现的问题，`Report Writer` 则会汇编最终报告，随后打印到控制台。`verbose=True` 设置会展示每个智能体详细的思考过程和操作。

要深入了解 CrewAI，请查看 [CrewAI 简介](https://docs.crewai.com/introduction)。
