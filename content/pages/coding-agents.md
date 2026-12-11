---
title: 编码智能体配置
description: 将 AI 编码智能体接入 Gemini 官方资源：Agent Skills、Docs MCP 服务器、插件、机器可读文档与 CLI 的完整配置指南。
updated: 2026-12-11
---

AI 编码智能体依赖的训练数据在某个固定日期就截止了。因此，智能体经常会建议使用已弃用的模型（`gemini-1.5`）、较旧的 SDK（`google-generativeai`）或过时的代码模式。

将你的智能体连接到 Gemini 官方开发者资源，可以帮助它使用当前模型、`google-genai` SDK 和 [Interactions API](/docs/interactions-overview)编写准确的代码。

你可以通过五种方式将编码智能体连接到 Gemini 文档、规则和 CLI 工具：

## 智能体资源概览

| 资源 | 提供什么 | 可用性 |
| :--- | :--- | :--- |
| **[Gemini Agent Skills](/docs/coding-agents#available-skills)** | 分步规则、SDK 模式、CLI 工作流和辅助脚本（`gemini-api-dev`、`gemini-api-cli`、`gemini-live-api-dev`、`gemini-omni-flash-api`）。 | 通过 `skills.sh` 或 Context7 安装，或在 Managed Agents 中挂载。SDK 技能已在 [AI Studio Build](https://ai.studio/build) 中预装。 |
| **[Gemini Docs MCP Server](/docs/coding-agents#mcp-setup)** | 在所有文档中进行实时搜索（`gemini_search_docs`）与整页读取（`gemini_get_doc`）。 | 支持 Claude Code、Cursor、OpenAI Codex 和 VS Code。 |
| **[Gemini API 插件](/docs/coding-agents#gemini-api-plugin)** | 打包了官方 Gemini 技能与 Docs MCP 服务器的整包。 | Antigravity。 |
| **[机器可读文档](/docs/coding-agents#machine-readable-docs)** | 干净的 Markdown 页面、`llms.txt` 索引以及内容协商请求头。 | `aistudio.google.com/docs` 上的所有文档页面。 |
| **[Gemini API CLI](/docs/cli)** | 无状态 CLI（`gemini-api`），可在 shell 中生成媒体、分析文件并运行托管智能体，无需编写 SDK 代码。 | 可安装在 macOS、Linux 或 Windows 上，并与 `gemini-api-cli` 技能配合使用（`npx skills add google-gemini/gemini-skills --skill gemini-api-cli`）。 |

## 安装 Gemini 智能体技能

Agent 技能为你的编码智能体提供过程性规则、当前模型名称和 SDK 代码模式。无需在提示词中加入大段说明，智能体只会在需要时加载相应技能。这能帮助你的智能体避免使用已弃用的 SDK，并采用现代的 Gemini 开发模式。

技能可以与 Gemini Docs MCP 服务器配合使用。如果你的智能体没有安装 MCP 服务器，技能会回退到 [`llms.txt`](https://aistudio.google.com/llms.txt)。要进一步了解技能的工作方式，请阅读 [Gemini API Skills 指南](https://aistudio.google.com/learn/gemini-api-skills)。


:::note
SDK 技能已在 [Google AI Studio Build](https://ai.studio/build) 中预装。`gemini-api-cli` 技能面向具备 shell 访问能力的本地编码智能体和 CI 流水线，不适用于 AI Studio Build。所有官方 Gemini 技能都打包在面向 Antigravity 的 [Gemini API 插件](/docs/coding-agents#gemini-api-plugin)中。
:::


### 使用 CLI 安装（`skills.sh` 或 Context7）

使用 [skills.sh](https://skills.sh)（推荐）或 [Context7](https://context7.com)安装技能：

```bash
# List all available skills in the repository
npx skills add google-gemini/gemini-skills --list

# Install a specific skill globally with skills.sh
npx skills add google-gemini/gemini-skills --skill <skill-name> --global

# Or install with Context7
npx ctx7 skills install /google-gemini/gemini-skills <skill-name>
```

### 可用技能

#### `gemini-api-dev` 

用于借助 [Interactions API](/docs/interactions-overview)和官方 Gemini API SDK（Python 的 `google-genai`、TypeScript 的 `@google/genai`）构建应用的技能。该技能涵盖：

- 文本生成、多轮对话、流式输出、结构化输出和 function calling
- 图像生成、文本转语音（TTS）和多模态输入
- 服务端会话状态管理、后台执行、Deep Research 和托管智能体
- 当前模型名称，以及迁移旧版 `generateContent` 或 `google-generativeai` 代码

```bash
npx skills add google-gemini/gemini-skills --skill gemini-api-dev --global
```

#### `gemini-api-cli` 

用于在具备 shell 访问能力的本地编码智能体、shell 脚本和 CI 流水线中运行无状态 [Gemini API CLI](/docs/cli)（`gemini-api`），而无需向项目添加 SDK 代码的技能。该技能涵盖：

- 生成文本、图像、语音（TTS）、音乐和视频并写入磁盘文件
- 分析 PDF、图像、音频、视频和 YouTube URL，并写出格式化转写文本
- 启动并轮询后台 [Gemini 托管智能体](/docs/agents)（如 Deep Research）
- 离线查询标志与 JSON Schema（`--usage`、`--schema`、`--dry-run`）以及多步工作流串联

```bash
npx skills add google-gemini/gemini-skills --skill gemini-api-cli --global
```

#### `gemini-live-api-dev` 

用于借助 [Gemini Live API](/docs/live-api)构建实时音频与视频流式应用的技能。该技能涵盖：

- WebSocket 会话管理、短期客户端 token 和会话恢复
- 流式音频、视频和文本，支持语音活动检测（VAD）与打断（barge-in）
- 后台推理（扩展思考）、非阻塞的异步工具调用、转写以及实时语音翻译

```bash
npx skills add google-gemini/gemini-skills --skill gemini-live-api-dev --global
```

#### `gemini-omni-flash-api` 

用于通过 Interactions API 使用 Gemini Omni Flash 生成和编辑视频的技能。包含辅助脚本（`upload_file.py`、`generate_video.py`、`prep_video.py`、`inspect_video.py`），并涵盖：

- 文生视频生成与提示词撰写
- 首尾帧过渡与参考引导的视频生成
- 视频延长与媒体预处理工作流

```bash
npx skills add google-gemini/gemini-skills --skill gemini-omni-flash-api --global
```

### 在 Managed Agents 中挂载技能

当你通过 Interactions API 运行远程托管智能体时，可以将 `google-gemini/gemini-skills` 仓库挂载到智能体的工作区中。详情请参阅 [Gemini API Skills 指南](https://aistudio.google.com/learn/gemini-api-skills)：

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Build a script that generates a 5-second video of a neon cityscape.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "repository",
                "source": "https://github.com/google-gemini/gemini-skills",
                "target": ".agents",
            }
        ],
    },
)
```

## 连接 Gemini Docs MCP 服务器

公开的 **Gemini Docs MCP 服务器**（`https://gemini-api-docs-mcp.dev`）让你的智能体可以实时访问整个文档站点。你的智能体可以搜索并阅读文档页面，以核对请求结构、模型限制和新功能：

- `gemini_search_docs`：按主题或查询搜索 Gemini API 文档。
- `gemini_get_doc`：读取指定文档页面的完整 Markdown 内容。

### 快速配置

在你的终端或项目根目录中运行以下命令，即可自动配置检测到的编码智能体：

```bash
npx add-mcp "https://gemini-api-docs-mcp.dev"
```

### 按环境配置


:::tabs

@tab Claude Code

在终端中运行：

```bash
$ claude mcp add --transport http geminiDocs https://gemini-api-docs-mcp.dev
```

@tab Cursor

添加到 `~/.cursor/mcp.json`（全局）或 `.cursor/mcp.json`（项目级）：

```json
{
  "mcpServers": {
    "geminiDocs": {
      "url": "https://gemini-api-docs-mcp.dev"
    }
  }
}
```

@tab OpenAI Codex

在终端中运行：

```bash
$ codex mcp add geminiDocs --url https://gemini-api-docs-mcp.dev
```

或添加到 `~/.codex/config.toml`：

```toml
[mcp_servers.geminiDocs]
url = "https://gemini-api-docs-mcp.dev"
```

@tab VS Code (Copilot)

添加到工作区中的 `.vscode/mcp.json`：

```json
{
  "servers": {
    "geminiDocs": {
      "type": "http",
      "url": "https://gemini-api-docs-mcp.dev"
    }
  }
}
```

:::


## Gemini API 插件

如果你使用 **Antigravity**，**Gemini API 插件**是配置工作区的最快方式。它一次下载即可打包 Gemini Docs MCP 服务器和全部官方 Gemini 技能（`gemini-api-dev`、`gemini-api-cli`、`gemini-live-api-dev`、`gemini-omni-flash-api`、`genie-4-live-world`）。

- **在 Antigravity 中安装（UI）：** 前往 **Settings > Customizations > Build with Google Plugins**，下载 **Gemini API**。
- **使用 CLI 安装：**
  ```bash
  agy plugin install https://github.com/google-gemini/gemini-skills
  ```


## 机器可读文档

标准网页包含 HTML 标签、导航栏和脚本，会占用上下文窗口空间。AI Studio 以干净的 Markdown 提供文档，以节省 token，并帮助智能体直接阅读文档。

### 如何访问 Markdown

| 方式 | 如何使用 | 为什么使用 |
| :--- | :--- | :--- |
| **Accept 请求头（内容协商）** | 对任意 `/docs/...` URL 发送 `Accept: text/markdown` | 无需更改路径，即可从你在浏览器中访问的同一 URL 获取原始 Markdown。 |
| **直接使用 `.md` URL** | 在任意文档 URL 后加上 `.md`（例如 `/docs/coding-agents.md`） | 得到一个干净的 Markdown 链接，便于在提示词、`AGENTS.md` 文件或脚本中分享。 |
| **`llms.txt` 索引** | [`https://aistudio.google.com/llms.txt`](https://aistudio.google.com/llms.txt) | 列出每个文档页面，并附上指向各原始 Markdown 文件的链接。 |
| **`llms-full.txt` 文件** | [`https://aistudio.google.com/llms-full.txt`](https://aistudio.google.com/llms-full.txt) | 将所有 Gemini API 文档页面合并成一个文件，便于完整加载上下文。 |
| **发现请求头** | 所有 `/docs` HTTP 响应都会包含 | 设置 `Link` 和 `X-Llms-Txt` 请求头，并向 Markdown 页面添加 `AI Agent Context` 块，引导智能体前往文档索引。 |

要使用 `Accept` 请求头从任意文档 URL 获取 Markdown：

```bash
curl --header "Accept: text/markdown" https://aistudio.google.com/docs/interactions-overview
```

你也可以点击任意文档页面顶部的 **Copy page**，将 Markdown 源文本复制到剪贴板。

## 推荐的项目规则（`AGENTS.md`）

项目规则文件（`AGENTS.md`、`.cursorrules` 或 `CLAUDE.md`）用于设定在每次智能体会话开始时加载的基础规则。将这些准则添加到项目根目录，让编码智能体默认使用当前模型和 SDK：

```markdown
# Gemini API Guidelines

- Before writing Gemini API code, consult the `geminiDocs` MCP server (`gemini_search_docs` / `gemini_get_doc`) or `https://aistudio.google.com/llms.txt`.
- Always use the current Google Gen AI SDK (`google-genai` for Python, `@google/genai` for TypeScript/JavaScript). Never use legacy SDKs (`google-generativeai` or `@google/generative-ai`).
- Use the Interactions API (`client.interactions.create`) for new applications unless a specific feature requires `generateContent`.
- Use current recommended models (see https://aistudio.google.com/docs/models) and avoid deprecated models.
```

## 验证与故障排查

### 验证你的配置

要测试配置是否生效，请向你的编码智能体提出：

```none
Look up the request schema for the Gemini Interactions API in the documentation.
```

配置正确的智能体会在 `geminiDocs` MCP 服务器上使用 `gemini_search_docs`，并使用 `google-genai` 或 `@google/genai` SDK 编写调用 `client.interactions.create` 的代码。

### 状态命令

| 环境 | MCP 验证 | 技能验证 |
| :--- | :--- | :--- |
| **Claude Code** | 运行 `/mcp` | 运行 `/skills` |
| **Cursor** | 打开 **Settings > Features > MCP** | 打开 **Settings > Rules** |
| **OpenAI Codex** | 运行 `codex mcp list` | 检查 `.codex/skills/` 或 `~/.codex/skills/` |
| **Antigravity** | 打开 **Customizations > Connections** | 打开 **Customizations > Rules** 或运行 `/skills list` |
| **VS Code (Copilot)** | 打开 **Extensions > MCP** 或输出面板 | 在 Copilot Chat 中点击 **Select Tools** |

### 故障排查

- **未检测到技能或 MCP 服务器：** 重启编辑器（Cursor 或 VS Code）或终端会话（Claude Code 或 Codex）。大多数智能体只在启动时加载 MCP 服务器和技能。
- **全局技能冲突：** 如果你的智能体忽略了全局安装的技能，请在项目根目录中不带 `--global` 重新安装该技能：
  ```bash
  npx skills add google-gemini/gemini-skills --skill gemini-api-dev
  ```

- **规则被忽略：** 确保你的 `AGENTS.md`、`.cursorrules` 或 `CLAUDE.md` 文件位于项目根目录中。

## 后续步骤

- [Gemini API CLI](/docs/cli)
- [Gemini API Skills 指南](https://aistudio.google.com/learn/gemini-api-skills)
- [GitHub 上的 Gemini API 技能](https://github.com/google-gemini/gemini-skills)
- [Interactions API](/docs/interactions-overview)
- [可用模型](/docs/models)
- [库与 SDK](/docs/libraries)
