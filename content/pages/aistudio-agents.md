---
title: AI Studio 智能体
description: 通过托管智能体仪表盘与 Playground 可视化观测、配置和原型验证 Gemini 托管智能体。
updated: 2026-12-11
---

Google AI Studio 提供了两个可视化界面来处理 Gemini 托管智能体：

*   **[托管智能体仪表盘](https://aistudio.google.com/agent-dashboard)**
    （**Dashboard > Observe > Agents**）：观测、配置、触发并调试按你的 Google Cloud 项目范围部署的托管智能体。
*   **[AI Studio Playground](/docs/aistudio-agents#ai-studio-playground)：**
    借助预构建模板交互式地原型验证和测试托管智能体，无需编写 API 调用。

## 托管智能体仪表盘

一旦你使用 Interactions API 或 Gemini API SDK 部署了托管智能体，请打开[托管智能体仪表盘](https://aistudio.google.com/agent-dashboard)（**Dashboard > Observe > Agents**），在一个控制台中管理它们。

在顶部栏的项目切换器中选择一个 Google Cloud 项目（或直接进入已部署智能体的项目），在左侧栏按名称、ID 或描述搜索或筛选智能体，然后打开任意智能体查看五个标签页：


| 标签页 | 你可以做什么 |
| --- | --- |
| **Configuration** | 就地编辑显示名称、描述、模型、系统指令、内置工具（Code Execution、Google Search、URL Context）以及自定义函数 schema，并查看已配置的 MCP 服务器。使用页头中的 **Get code** 可导出匹配的 SDK 代码片段。 |
| **Triggers** | 列出、创建、编辑、暂停或删除定时（Cron）触发器与 Webhook 触发器，查看执行历史，并用 **Run now** 按需运行任意定时触发器。 |
| **Interactions** | 按时间顺序跟踪 API 发起和触发器发起的运行，包含状态指示、交互次数、token 用量和分步工具调用。 |
| **Files & environment** | 在内置的文件浏览器中浏览、搜索、上传和编辑 `/workspace` 与环境文件。 |
| **Network & credentials** | 查看只读的出站网络出口域名允许列表，并核实附加到智能体环境的绑定凭据（只写密钥保持隐藏）。 |


:::tip
**快捷操作：** 使用任意智能体页头的工具栏，可打开 **智能体文档**、用 **Get code** 导出可直接运行的 SDK 代码片段，或从更多操作菜单中复制 Agent ID 和 Environment ID。
:::


## AI Studio Playground

Google AI Studio Playground 提供了一个可视化界面，让你无需创建和编写 API 调用，即可原型验证并学习如何构建托管智能体。

要开始使用，请在 Google AI Studio 导航面板中进入 **Playground** 标签页，并将开关切换到 **Agents**。

## 预构建模板

**Agents** 标签页提供了一系列模板，它们通过设置工具和环境配置来预先配置基础的 Antigravity 智能体。所有模板都是开源的，发布在 [google-gemini/gemini-managed-agents-templates](https://github.com/google-gemini/gemini-managed-agents-templates/) 仓库下。探索这些模板是学习如何构建和组织你自己的托管智能体的绝佳方式。

例如，当你选择 AI Radio 模板时，它会启用所有允许的工具，并关联一个专用的 `AGENTS.md` 文件和若干用于广播节目制作的技能。你可以在 Playground 界面的 **Environment** 区域点击 **Sources** 按钮查看这些设置。

重要：当你运行这些模板时，沙箱内的智能体可以访问 Gemini API。它会使用你配置的 API 密钥执行调用，这可能在你的账号上产生额外的 token 费用。详情请参阅[安全与成本管理](/docs/aistudio-agents#safety-and-cost-management)一节。

## 工具配置

在 Playground 的智能体设置下，你可以开关对以下内置工具的访问：

* **Google Search：**访问开放网络以获取实时信息接地。

* **URL Context：**抓取并解析特定网页 URL 的文本内容。

* **Code Execution：**在隔离的沙箱环境中直接运行 Bash 和 Python 命令。

* **Filesystem Tools：**在工作区内读取、写入、列出和删除文件。


## 环境配置

托管智能体运行在一个安全、临时的 Linux 沙箱（即环境）中，该沙箱提供它们运行所需的工作区和工具。要了解更多，请参阅[托管智能体环境](/docs/agent-environment)指南。

### 控制智能体行为

智能体的行为、角色设定和能力主要由其环境中存在的文件决定。智能体会自动从特殊的 `.agents` 文件夹中检测并加载配置：

* **`AGENTS.md`**：预加载到智能体的上下文中，用于定义系统指令和角色设定。
* **`SKILL.md`**：位于各自的技能文件夹下（例如 `.agents/skills/my-skill/SKILL.md`），用于定义特定能力和工作流。

### 置备环境

你可以在启动会话之前向环境挂载文件，从而配置智能体要使用的环境。你可以通过挂载来源构建新环境，也可以恢复之前的环境：

* **要创建新环境**，请在环境设置面板中点击 **Add Sources**，并从以下来源类型中选择：


| 来源类型 | 说明 | 挂载路径 |
| --- | --- | --- |
| **Inline Files** | 直接在 Playground 界面中编写或粘贴配置文件、模拟数据集或实用脚本（最大 100KB）。 | 用户自定义的目标路径（例如 `/workspace/scripts/parser.py`）。 |
| **Google Cloud Storage** | 挂载公开或私有的 Cloud Storage 存储桶。私有存储桶需要标准的 OAuth 2.0 Bearer token。更多信息请参阅[私有来源](/docs/agent-environment#private-sources)。 | 将 GCS 存储桶路径（例如 `gs://your-bucket-name/data/`）映射到工作区目录（例如 `/workspace/data/`）。 |
| **GitHub Repositories** | 克隆公开或私有的代码库。私有仓库需要使用你的 GitHub 个人访问 token（PAT）进行 Basic 认证。更多信息请参阅[私有来源](/docs/agent-environment#private-sources)。 | 直接克隆到 `/workspace/`（通常位于 `/workspace/<repo-name>` 下）。 |


* **要恢复之前的环境**，你可以[复用已有的环境 ID](/docs/aistudio-agents#reusing-an-existing-environment-id)，以克隆并派生其完全相同的状态。

### 复用已有的环境 ID

如果你已经花时间搭建好了沙箱环境，就不必从头开始。要使用已有环境：

1. 转到 AI Studio 中的 Environments 面板，将 **Type** 切换为 **Existing**
2. 输入 **Environment ID**（例如 `env_abc123`）

更多信息请参阅[配置环境](/docs/agent-environment#configure-an-environment)。你也可以从界面的 Environment 标签页获取当前会话的 Environment ID。

一旦你向智能体发送了第一条消息，该会话的环境配置就会固定下来。在交互正在运行时，你无法挂载新的来源或修改网络允许列表。

## 下载环境

环境创建之后，你可以随时使用 AI Studio Playground 环境设置中的 **Download** 按钮下载该环境的快照，以 tarball 形式获取环境文件。

## 安全与成本管理

### 管理 token 消耗

与只产生单次输出的标准聊天请求不同，Antigravity 智能体会执行自主工作流。它会规划、运行代码、观察结果并迭代。这意味着单个提示词可能导致无限制的 token 消耗。

为控制成本，**请在提示词中提供明确的终止条件，并为智能体把任务范围限定得更窄**。一个很好的示例是这样的提示词：*审查这个拉取请求，在生成 markdown 摘要后即停止。不要尝试自己编写修复*。

重要：如果你发现智能体运行时间过长或方向不对（通过观察它的思考和工具调用），可以随时使用 **Stop** 按钮停止智能体，以避免不必要的 token 消耗。

### 额外成本

默认情况下，Playground 上的所有智能体模板都可以访问 Gemini API 服务，并能从环境中发起 API 调用以完成请求。这些调用可能产生额外成本，且不会体现在 token 消耗中。

同样，如果你添加了其他外部服务，智能体代表你调用这些服务时也可能产生额外成本。

### 网络允许列表

默认情况下，在 AI Studio 中，智能体沙箱环境内的所有出站网络请求都受到严格控制与限制，以确保安全。要授予智能体访问外部 API、Web 服务或包管理器的能力，你必须显式声明它们：

1. 转到 AI Studio 中的 Environments 面板。
2. 选择 **Network** 旁边的 **rules** 按钮。
3. 在 **Network configuration** 面板中，点击 **Add to allowlist** 并填写相关细节：
   *  **Domain Restriction：**只有添加到列表中的特定域名或通配符模式才能被智能体的虚拟机访问。例如，你可以输入精确域名如 `api.github.com`，或宽泛的模式如 `*.googleapis.com`。
   *  **Add HTTP Header and Token Injection：**使用 **Add HTTP header** 选项，为特定域名安全地注入所需凭据（例如 API token）。这些凭据会安全地通过出口代理，绝不会以原始文本形式直接暴露在智能体沙箱内。


向允许列表添加域名时务必谨慎。授予智能体访问已认证服务的能力，意味着它可以代表你执行操作；若不加仔细监控，可能导致意料之外的行为。


:::note
**重要：**

*   已认证的 Gemini API（使用你关联的 API 密钥）默认对所有通过 AI Studio Playground 发起的智能体调用启用。
*   当你使用 API 时，网络默认是开放的。详情请参阅 [API 文档](/docs/agent-environment#network-configuration)。
:::


### 凭据最佳实践

如果你的工作流需要智能体向外部服务进行认证，你有责任置备并限定这些凭据的范围。请遵循以下准则以降低风险：

* **使用最小权限凭据：**创建仅具有智能体所需权限的服务账号或 API 密钥。避免传入具有宽泛或管理权限的凭据。

* **优先使用短期 token：**在可能的情况下，使用有时间限制或会过期的凭据或 token，而不是长期有效的 API 密钥。

* **假定拥有完全访问权限：**智能体可能使用它有权访问的任何凭据来完成你交给它的任务。请只提供你愿意授予完整访问范围的凭据。

* **定期轮换凭据：**像对待任何程序化凭据一样对待与智能体共享的凭据；按固定的周期轮换它们。


### 连接外部工具与 API

你可以连接外部工具和 API（例如 Model Context Protocol / MCP 服务器）来扩展智能体的能力。这样做时：

* 只连接来自你信任来源的工具。恶意或编写粗糙的工具可能泄露数据或执行意料之外的操作。

* 为工具配置满足你用例所需的最小权限。如果某个工具支持只读模式，除非写入严格必要，否则优先使用该模式。

* 在将工具连接到生产数据源之前，先用示例数据或合成数据进行测试，以验证智能体按预期使用它。


### 人工监督

智能体可以高度自主地推理、规划并执行多步骤工作流。这虽然强大，但也意味着你应当施加适当的监督；尤其是对于会修改数据或与外部系统交互的任务。

在部署之前，务必验证关键输出，例如生成的代码、数据转换或配置变更。
