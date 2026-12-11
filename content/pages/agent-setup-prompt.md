---
title: 智能体配置提示词
description: 按步骤为 Gemini API 配置工作区：接入文档 MCP 服务器、安装智能体技能与 SDK、检查 API key，并确认项目规则。
updated: 2026-12-11
---

按照以下步骤为 Gemini API 配置此工作区。请按顺序完成每一步。


:::note
如果你在 **Antigravity** 中运行，请安装 **Gemini API** 插件，以一并安装技能与 MCP 服务器并让它们保持最新，然后跳过第 1 步和第 2 步：

```bash
agy plugin install https://github.com/google-gemini/gemini-skills
```

你也可以打开 **Settings > Customizations > Build with Google Plugins** 并安装 **Gemini API**。
:::


## 1. 连接 Gemini Docs MCP 服务器

连接官方 Gemini Docs MCP 服务器（`https://gemini-api-docs-mcp.dev`），以便搜索（`gemini_search_docs`）和读取（`gemini_get_doc`）实时的 Gemini API 文档：

```bash
npx add-mcp "https://gemini-api-docs-mcp.dev"
```

如果你的环境使用自己的 CLI 或配置文件，可直接注册该 HTTP 服务器：

- **Claude Code：**
  ```bash
  claude mcp add --transport http geminiDocs https://gemini-api-docs-mcp.dev
  ```

- **OpenAI Codex：**
  ```bash
  codex mcp add geminiDocs --url https://gemini-api-docs-mcp.dev
  ```

  或添加到 `~/.codex/config.toml`：
  ```toml
  [mcp_servers.geminiDocs]
  url = "https://gemini-api-docs-mcp.dev"
  ```

- **Cursor（`.cursor/mcp.json` 或 `~/.cursor/mcp.json`）：**
  ```json
  {
    "mcpServers": {
      "geminiDocs": {
        "url": "https://gemini-api-docs-mcp.dev"
      }
    }
  }
  ```

- **VS Code（`.vscode/mcp.json`）：**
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


## 2. 安装 Gemini 智能体技能

安装官方 `gemini-api-dev` 技能，以加载当前生效的 API 规则、模型名称与 SDK 用法模式：

```bash
npx skills add google-gemini/gemini-skills --skill gemini-api-dev
```

## 3. 使用机器可读文档（`llms.txt` 与 `.md` URL）

在未使用 MCP 服务器的情况下查阅 Gemini API 文档时（或需要引用具体 URL 时）：

- 使用 `https://aistudio.google.com/llms.txt` 作为文档参考索引来查找页面（或使用 `https://aistudio.google.com/llms-full.txt` 获取完整文档全文）。
- 在任何文档 URL 后追加 `.md`（例如 `https://aistudio.google.com/docs/models.md` 或 `https://aistudio.google.com/docs/interactions-overview.md`），或发送 `Accept: text/markdown` 以获取干净的 Markdown 内容而非 HTML。

## 4. 安装 Gemini API SDK

确认项目所用语言，并安装当前官方 Google GenAI SDK。

对于 Python 项目：

```bash
pip install google-genai
```

对于 TypeScript 或 JavaScript 项目：

```bash
npm install @google/genai
```


:::warning
切勿安装或导入 `google-generativeai`、`@google/generative-ai` 等旧版库。
:::


## 5. 检查 API key 配置

在不打印密钥值的前提下，检查是否已配置 `GEMINI_API_KEY`：

```bash
if [ -n "$GEMINI_API_KEY" ]; then echo "GEMINI_API_KEY is set"; else echo "GEMINI_API_KEY is not set"; fi
```

如果 shell 或 `.env` 文件中未设置 `GEMINI_API_KEY`，请询问开发者：

> 「请在 https://aistudio.google.com/apikey 创建一个 Gemini API key，并在你的环境中设置它（`export GEMINI_API_KEY="your-key"`）或将其写入 `.env` 文件。」

## 6. 项目规则（`AGENTS.md`）

在创建或修改任何项目规则文件之前，请先向开发者确认：

> 「需要我把 Gemini API 编码规范添加到你的 `AGENTS.md`（或 `.cursorrules` / `CLAUDE.md`）文件中吗？」

仅在开发者确认后，才添加以下规则：

```markdown
# Gemini API Guidelines

- Before writing Gemini API code, check the `geminiDocs` MCP server (`gemini_search_docs` / `gemini_get_doc`).
- For direct documentation lookups, use https://aistudio.google.com/llms.txt as a documentation reference index, or append `.md` to any doc page URL (for example, https://aistudio.google.com/docs/models).
- Always use the current Google GenAI SDK (`google-genai` for Python, `@google/genai` for TypeScript/JavaScript). Never use legacy SDKs (`google-generativeai` or `@google/generative-ai`).
- Use the Interactions API (`client.interactions.create`) for new applications unless a specific feature requires `generateContent`.
- Use current recommended models (/docsmodels.md) and avoid deprecated models.
```

## 接下来

- [编码智能体配置与开发者资源](/docs/coding-agents)
- [Gemini API 快速开始](/docs/get-started)
- [Interactions API 概览](/docs/interactions-overview)
- [可用模型](/docs/models)
