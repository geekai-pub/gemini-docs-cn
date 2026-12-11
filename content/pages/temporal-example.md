---
title: Temporal
description: 使用 Temporal 构建持久化 AI 智能体的教程：借助 Gemini SDK 集成，让每次 LLM 调用与工具调用都可恢复。
updated: 2026-12-11
---

本教程将带你构建一个持久化的 AI 智能体：它使用 Gemini
API 进行推理，并使用 [Temporal](https://temporal.io/)实现持久性。教程采用
Temporal 内置的 [Gemini SDK 集成](https://github.com/temporalio/sdk-python/tree/main/temporalio/contrib/google_genai)。

该智能体可以调用工具，例如查询天气预警或对 IP
地址进行地理位置定位，并会循环执行，直到获得足够的信息来作答。

它与典型的智能体演示不同之处在于**持久性（durability）**。每一次 LLM
调用和每一次工具调用都由 Temporal 持久化。如果进程崩溃、
网络断开或 API 超时，Temporal 会自动重试，并从最后一个已完成的步骤
继续。对话历史不会丢失，工具调用也不会被错误地重复执行。

## 架构

该架构由三部分组成：

*   **Workflow（工作流）：** 单次 `generate_content` 调用。Gemini SDK 的自动
    函数调用（AFC）循环在 Workflow *内部*运行，Temporal 让
    其中的每个步骤都具备持久性。
*   **Activities（活动）：** Temporal 使其持久化的各个工作单元。
    Gemini API 调用会自动成为 Activities。
*   **Worker（工作进程）：** 执行 Workflows 和 Activities 的进程，也是
    你的 API 密钥唯一存在的地方。

在本示例中，你将会把这三部分都放在单个文件
（`durable_agent_worker.py`）中。在真实世界的实现中，你会将它们分离，
以获得部署与扩展方面的各种优势。你将通过 Temporal CLI 向智能体提供
prompt，因此无需编写客户端代码。

## 前提条件

要完成本指南，你需要：

*   一个 Gemini API 密钥。你可以在
    [Google AI Studio](https://aistudio.google.com/apikey)中免费创建一个。
*   [Python](https://www.python.org/downloads/) 3.10 或更高版本。
*   [uv](https://docs.astral.sh/uv/getting-started/installation/)用于依赖
    管理。
*   [Temporal CLI](https://docs.temporal.io/cli)，用于运行本地
    开发服务器并启动 Workflows。

## 环境搭建

开始之前，请确保你已在本地运行
[Temporal 开发服务器](https://docs.temporal.io/cli#start-dev-server)：

```posix-terminal
temporal server start-dev
```

接下来，创建一个项目并安装所需的依赖：

```posix-terminal
uv init durable-gemini-agent

cd durable-gemini-agent

uv add "temporalio[google-genai]" httpx python-dotenv
```

uv 会为你创建并管理虚拟环境，因此本教程后续的每个 Python 命令
都通过 `uv run` 执行。

在项目目录中创建一个包含 Gemini API 密钥的 `.env` 文件。你
可以从
[Google AI Studio](https://aistudio.google.com/apikey)获取 API 密钥。

```posix-terminal
echo "GOOGLE_API_KEY=your-api-key-here" > .env
```

:::note
注意：只有 worker 进程需要 API 密钥。启动
Workflow 的任何一方都不需要它，Workflow 本身也不需要——真正的
`genai.Client` 在 worker 上构建，绝不会进入 Workflow
代码，因此不会有任何认证材料出现在 Temporal 的事件历史中。
:::

## 实现

本教程的剩余部分将自上而下地讲解 `durable_agent_worker.py`，
逐步构建出完整的智能体。请创建该文件并跟着操作。

:::note
注意：`temporalio.contrib.google_genai` 集成处于实验阶段。其 API
可能会在 Temporal Python SDK 的未来版本中发生变化。
:::

### 导入与沙箱设置

首先处理必须在一开始就定义的导入。`workflow.unsafe.imports_passed_through()`
代码块告知 Temporal 的 Workflow
沙箱放行 `httpx`，不加任何限制。导入 `httpx` 会
执行 `class _CookieCompatRequest(urllib.request.Request)`，而沙箱
禁止对该标准库类进行子类化。

你的工具使用 `httpx`，而 `activity_as_tool()` 需要 Workflow 导入
这些工具函数，以便 Gemini 可以从函数签名推导出它们的 schema。因此
无论你如何拆分文件，`httpx` 都会进入沙箱——把工具
移到单独的模块也无法避免。

```python
from temporalio import workflow

with workflow.unsafe.imports_passed_through():
    import httpx
```

你不需要在这里列出 `google.genai`。你稍后配置的 Temporal 插件
会为你把它——连同 `pydantic_core` 和 `annotated_types`——加入沙箱
直通集合。

### 系统指令

接下来定义智能体的人格。系统指令告诉模型应该如何
表现。该智能体被要求在没有工具可用时以俳句（haiku）作答。

```python
SYSTEM_INSTRUCTIONS = """
You are a helpful agent that can use tools to help the user.
You will be given an input from the user and a list of tools to use.
You may or may not need to use the tools to satisfy the user ask.
If no tools are needed, respond in haikus.
"""
```

### 工具定义

现在定义智能体可以使用的工具。每个工具都是一个普通的 Temporal
Activity：一个用 `@activity.defn` 装饰的异步函数，带有类型注解的
参数和描述性的 docstring。Gemini 会根据该签名和 docstring 构建函数声明，
因此请在 `Args` 部分为每个参数写文档。

```python
import json

from temporalio import activity

NWS_API_BASE = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"

@activity.defn
async def get_weather_alerts(state: str) -> str:
    """Get weather alerts for a US state.

    Args:
        state: Two-letter US state code (e.g. CA, NY)
    """
    headers = {"User-Agent": USER_AGENT, "Accept": "application/geo+json"}
    url = f"{NWS_API_BASE}/alerts/active/area/{state}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=headers, timeout=5.0)
        response.raise_for_status()
        return json.dumps(response.json())
```

接下来定义用于 IP 地址地理位置定位的工具：

```python
@activity.defn
async def get_ip_address() -> str:
    """Get the public IP address of the current machine."""
    async with httpx.AsyncClient() as client:
        response = await client.get("https://icanhazip.com")
        response.raise_for_status()
        return response.text.strip()

@activity.defn
async def get_location_info(ipaddress: str) -> str:
    """Get the location information for an IP address including city, state, and country.

    Args:
        ipaddress: An IP address to look up
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(f"http://ip-api.com/json/{ipaddress}")
        response.raise_for_status()
        result = response.json()
        return f"{result['city']}, {result['regionName']}, {result['country']}"
```

这就是整个工具层。没有工具注册表，没有 `FunctionDeclaration`
构建，也没有分发表——下一节会用
`activity_as_tool()` 包装这些 Activities，它会按位置把每个参数传递给 Activity。
零个、一个或多个参数的工具都能正常工作。

### 智能体 Workflow

现在所有部件齐备，可以完成智能体的构建了。`AgentWorkflow`
类执行一次 `generate_content` 调用。`TemporalAsyncClient` 是一个可直接替换的
`AsyncClient`，它的每次 API 调用都作为 Temporal Activity 运行，而
`activity_as_tool()` 会把你的每个 Activity 变成 Gemini 工具。

当模型请求使用工具时，SDK 的 AFC 循环——在
Workflow 内部运行——会通过 `workflow.execute_activity` 分发该调用，将结果追加到
对话中，并再次调用模型。这个循环就是智能体，它之所以
持久，是因为每个步骤都是记录在 Temporal 事件历史中的 Activity。

```python
from datetime import timedelta

from google.genai import types
from temporalio.contrib.google_genai import TemporalAsyncClient, activity_as_tool
from temporalio.workflow import ActivityConfig

TOOL_CONFIG = ActivityConfig(start_to_close_timeout=timedelta(seconds=30))

@workflow.defn
class AgentWorkflow:
    """Agent workflow that uses Gemini for LLM calls and executes tools."""

    @workflow.run
    async def run(self, prompt: str) -> str:
        client = TemporalAsyncClient()

        response = await client.models.generate_content(
            model="gemini-4-hydrogen",
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTIONS,
                tools=[
                    activity_as_tool(get_weather_alerts, activity_config=TOOL_CONFIG),
                    activity_as_tool(get_ip_address, activity_config=TOOL_CONFIG),
                    activity_as_tool(get_location_info, activity_config=TOOL_CONFIG),
                ],
            ),
        )

        # Leave this in place. You will un-comment it during a durability
        # test later on.
        # await workflow.sleep(timedelta(seconds=10))

        return response.text or ""
```

有几点需要注意：

*   在 Workflow **内部**构造 `TemporalAsyncClient`。它不携带任何
    凭据；它只知道如何把 API 调用转换为 Activity 调用。
*   `activity_config` 必须设置 `start_to_close_timeout` 或
    `schedule_to_close_timeout`。Temporal 要求设置超时，而工具 Activities
    没有默认值。
*   Gemini API Activities 默认的 `start_to_close_timeout` 为 60 秒。
    如果你的模型调用需要更长时间，可通过 `TemporalAsyncClient(activity_config=...)`
    覆盖它。

该智能体完全持久。如果 worker 在若干轮次之后崩溃，Temporal
会从它中断的确切位置继续，而不会重新调用已执行过的 LLM
调用或工具调用。

### 重试

重试由 Temporal 负责，因此不要启用 Gemini SDK 自带的重试循环。取而代之的是，
在 Activity 配置中用 `retry_policy` 设置重试行为：

```python
from temporalio.common import RetryPolicy

TOOL_CONFIG = ActivityConfig(
    start_to_close_timeout=timedelta(seconds=30),
    retry_policy=RetryPolicy(maximum_attempts=3),
)
```

API 失败也会为你分类。瞬时状态（408、429、5xx）
保持可重试，因此 Activity 的重试策略会生效；其他状态（例如
格式错误请求导致的 400）不可重试，因此 Workflow 会快速失败，
而不是把重试次数浪费在无法解决的错误上。

你可以扩展这种分类。该集成会把每次 API 失败呈现为
一个 `ApplicationError`，其类型为 Gemini 异常类名——4xx 对应 `ClientError`，
5xx 对应 `ServerError`——因此只要把某个名称列入
`non_retryable_error_types`，就能将其移出瞬时集合。例如，若要
停止重试 Gemini 侧的故障并在首次 5xx 时让 Workflow 失败，可通过
`TemporalAsyncClient` 将策略应用到 Gemini API Activities：

```python
from temporalio.common import RetryPolicy

client = TemporalAsyncClient(
    activity_config=ActivityConfig(
        start_to_close_timeout=timedelta(seconds=60),
        retry_policy=RetryPolicy(
            maximum_attempts=5,
            non_retryable_error_types=["ServerError"],
        ),
    ),
)
```

### Worker 启动

最后，把所有东西串联起来。Temporal worker 连接到 Temporal
服务，并充当 Workflow 与 Activity 任务的调度器。

这里构建了真正的 `genai.Client`，并使用你的 API 密钥。
`GoogleGenAIPlugin` 接收该客户端，注册 Gemini API Activities、
安装 Pydantic 数据转换器，并配置 Workflow 沙箱。

```python
import asyncio
import os

from dotenv import load_dotenv
from google import genai
from temporalio.client import Client
from temporalio.contrib.google_genai import GoogleGenAIPlugin
from temporalio.envconfig import ClientConfig
from temporalio.worker import Worker

async def main():
    gemini = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
    plugin = GoogleGenAIPlugin(gemini)

    config = ClientConfig.load_client_connect_config()
    config.setdefault("target_host", "localhost:7233")
    client = await Client.connect(**config, plugins=[plugin])

    worker = Worker(
        client,
        task_queue="gemini-agent",
        workflows=[
            AgentWorkflow,
        ],
        activities=[
            get_weather_alerts,
            get_ip_address,
            get_location_info,
        ],
    )
    await worker.run()

if __name__ == "__main__":
    load_dotenv()
    asyncio.run(main())
```

该插件省去了原本在这里需要的三项样板代码：

*   无需 `data_converter=pydantic_data_converter`——插件会自行安装 Pydantic
    载荷转换器。
*   无需 `activity_executor=ThreadPoolExecutor`——所有 Activity 都是异步的。
*   `activities` 列表中无需列出 Gemini Activities——插件会注册它们。
    你只需注册自己的工具。

## 运行智能体

这就是整个智能体。你无需编写客户端——Temporal CLI 可以
为你启动 Workflow。

如果你还没有启动 Temporal 开发服务器，请先启动它：

```posix-terminal
temporal server start-dev
```

在一个新的终端窗口中，启动智能体 worker：

```posix-terminal
uv run durable_agent_worker.py
```

在第三个终端窗口中，向你的智能体提交一个查询：

```posix-terminal
temporal workflow execute --type AgentWorkflow --task-queue gemini-agent \
    --input '"are there any weather alerts for where I am?"'
```

注意这里的任务队列：它与 worker 轮询的是同一个。启动 Workflow
会向该队列分发一个携带用户 prompt 的 Workflow 任务，从而
启动智能体。`execute` 会阻塞直到 Workflow 完成，并打印
结果。如果你不想等待，可以使用带显式
`--workflow-id` 的 `temporal workflow start`，稍后再用
`temporal workflow result -w your-workflow-id` 获取结果。当你省略 `--workflow-id` 时，
Temporal 会为你生成 Workflow ID。

`--input` 接受 JSON，因此纯字符串 prompt 需要在
shell 引号内再加一层引号。CLI 不需要 Gemini API 密钥，也不需要数据转换器
配置：Workflow 的参数和返回值都是普通
字符串，默认的 JSON 载荷转换器即可处理。

打开 Temporal UI（`http://localhost:8233/namespaces/default/workflows`），观看智能体循环
如何展开。你会看到 `gemini_api_client_async_request` Activities——每个模型
轮次一个——与每次工具调用一个 Activity 交错出现，每个都带有
`tool_call` 摘要标签。这种交错*正是* AFC 循环，既持久又
可观测。

尝试几个不同的 prompt，看看智能体如何推理并调用工具。每条命令
都与上面相同，只是换了一个新的 `--input`：

```posix-terminal
temporal workflow execute --type AgentWorkflow --task-queue gemini-agent \
    --input '"are there any weather alerts for New York?"'

temporal workflow execute --type AgentWorkflow --task-queue gemini-agent \
    --input '"where am I?"'

temporal workflow execute --type AgentWorkflow --task-queue gemini-agent \
    --input '"what is my ip address?"'

temporal workflow execute --type AgentWorkflow --task-queue gemini-agent \
    --input '"tell me a joke"'
```

最后一个 prompt 不需要任何工具，因此智能体会根据
`SYSTEM_INSTRUCTIONS` 以俳句作答。

## 测试持久性

基于 Temporal 构建可确保你的智能体无缝地经受故障。你可以用两个不同的实验
来验证这一点。

### 模拟网络中断

在这个测试中，你将暂时断开计算机的互联网连接、
提交一个 Workflow、观察 Temporal 自动重试，然后恢复
网络以观察其恢复。

1.  断开你的机器与互联网的连接（例如关闭
    Wi-Fi）。

2.  提交一个 Workflow：

    ```posix-terminal
    temporal workflow execute --type AgentWorkflow --task-queue gemini-agent \
        --input '"tell me a joke"'
    ```

3.  查看 Temporal UI（`http://localhost:8233`）。你会看到 Gemini API
    Activity 失败，而 Temporal 在后台自动管理重试。

4.  重新连接互联网。

5.  下一次自动重试将成功访问 Gemini API，你的
    终端将打印最终结果。

### 经受 worker 崩溃

在这个测试中，你会在执行中途杀掉 worker 然后重启它。Temporal 会重放
Workflow 历史（事件溯源），并从最后一个已完成的
Activity 继续——已完成的 LLM 调用和工具调用不会重复执行。

1.  为了给自己留出杀掉 worker 的时间，请打开 `durable_agent_worker.py`，
    取消注释 `AgentWorkflow.run` 中的持久计时器：

    ```python
    await workflow.sleep(timedelta(seconds=10))
    ```

    `workflow.sleep` 是 Temporal 计时器，而不是本地计时器。它会被记录在
    历史中并在重启后依然存在，这正是该测试可靠的原因。

2.  重启 worker：

    ```posix-terminal
    uv run durable_agent_worker.py
    ```

3.  提交一个会触发多个工具的查询：

    ```posix-terminal
    temporal workflow execute --type AgentWorkflow --task-queue gemini-agent \
        --input '"are there any weather alerts where I am?"'
    ```

4.  在工具调用完成且计时器正在运行时，杀掉 worker
    进程（在 worker 终端中按 `Ctrl-C`，如果是在后台运行则执行 `kill %1`）。

5.  重启 worker：

    ```posix-terminal
    uv run durable_agent_worker.py
    ```

Temporal 会重放 Workflow 历史。已完成的 LLM 调用和工具调用
**不会**被重新执行——它们的结果会立即从历史（事件日志）中重放，
计时器继续运行，Workflow 顺利完成。

## 进阶

该集成支持的功能不止本教程所述。详情请参阅
[插件文档](https://github.com/temporalio/sdk-python/tree/main/temporalio/contrib/google_genai)：

*   **流式传输。** 像往常一样使用 `generate_content_stream`。若要让外部
    消费者（聊天界面）在 Workflow 持久运行的同时实时观察数据块，
    请设置 `TemporalAsyncClient(streaming_topic=...)`，并在 Workflow 中托管一个
    `WorkflowStream`。
*   **MCP。** 使用
    `GoogleGenAIPlugin(mcp_servers={...})` 在 worker 上注册客户端侧的 MCP 服务器，
    并在 Workflow 中通过 `TemporalMcpClientSession` 按名称引用它。工具发现和调用会作为
    Activities 在 worker 侧以池化连接执行。
*   **Vertex AI。** 向 worker 侧的 `genai.Client`
    和 Workflow 侧的 `TemporalAsyncClient` 都传入 `vertexai=True`，并在 Workflow 侧显式设置
    `project` 和
    `location`，以保持重放具有确定性。

## 更多资源

*   [Temporal 文档](https://docs.temporal.io/)
*   [Temporal Python SDK](https://docs.temporal.io/develop/python)
*   [Temporal Gemini SDK 集成](https://docs.temporal.io/develop/python/integrations/google-genai)
*   [Google GenAI SDK](https://googleapis.github.io/python-genai/)
