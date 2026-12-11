---
title: Gemini API CLI
description: 面向智能体、脚本与 CI 的无状态零依赖命令行客户端 gemini-api 的安装、命令与工作流。
updated: 2026-12-11
---

Gemini API CLI（`gemini-api`）是一个无状态、零依赖的命令行客户端，专为拥有 shell 访问权限的 AI 智能体、脚本和 CI 流水线而构建。你的编程智能体可以用它生成文本和媒体、分析文件，并把任务委派给 [Gemini 托管智能体](/docs/agents)。它可与 Antigravity、Claude Code、Cursor 以及任何标准 shell 环境配合使用。


:::note
**正在使用 AI 编程智能体？**请在该二进制文件之外一并安装 [`gemini-api-cli`](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-cli) 技能，这样你的智能体就知道何时调用 `gemini-api`，以及如何使用它的标志、schema 和输出格式：

```bash
npx skills add google-gemini/gemini-skills --skill gemini-api-cli
```
:::


**每项功能**都以标准 shell 命令的形式运行在 [Interactions API](/docs/interactions-overview) 之上。你可以在智能体子进程、终端或 CI 流水线中运行同样的命令：

```bash
# 1. Install on macOS or Linux
curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash

# 2. Set your API key
export GEMINI_API_KEY="YOUR_API_KEY"

# 3. Generate media, analyze a file, or launch a background managed agent
gemini-api image "Minimalist isometric icon of a cloud database" \
  --output-mime-type image/jpeg \
  --out ./assets/db-icon.jpg
gemini-api analyze -i ./docs/quarterly-report.pdf "Summarize the key findings in three bullets."
gemini-api agent run "Compare WebRTC SFU architectures and cite sources" \
  --agent deep-research-preview-04-2026 \
  --background
```


:::note
`gemini-api` 是一个开源 beta 版本，与 [Interactions API](/docs/interactions-overview) 同步演进。次要版本之间可能出现破坏性变更。在自动化智能体环境和 CI 流水线中，请固定具体的[发布版本](https://github.com/google-gemini/gemini-api-cli/releases)。
:::


## 选择合适的 Gemini 工具

当智能体或脚本需要直接从 shell **调用** Gemini、而不向项目引入 SDK 代码时，请使用 `gemini-api`。当你正在把 Gemini **构建**进应用时，请使用 SDK 和[编程智能体配置](/docs/coding-agents)：

| 工具 | 它的用途 | 何时使用 |
| :--- | :--- | :--- |
| **Gemini API CLI**（`gemini-api`） | 从任意 shell 调用 Gemini 模型和托管智能体。 | 你的编程智能体、shell 脚本或 CI 任务需要在零项目依赖的情况下生成媒体、分析文件，或运行后台研究智能体。 |
| **[Google GenAI SDK](/docs/libraries)** | 把 Gemini 客户端库导入 Python、TypeScript、JavaScript、Go、Java 或 C# 代码中。 | 你正在把 Gemini 功能构建进应用、后端服务或实时 [Live API](/docs/live-api) 会话。 |
| **[Gemini Docs MCP 与技能](/docs/coding-agents)** | 为编程智能体提供实时文档搜索和最新的 SDK 规则。 | 你的编程智能体正在编写导入 Google GenAI SDK 的应用代码。 |


:::note
`gemini-api` 是一个无状态的 API 客户端，而不是像 `@google/gemini-cli` 那样的交互式编程智能体。请从拥有 shell 访问权限的本地编程智能体、终端脚本和 CI 流水线中运行 `gemini-api`。
:::


## 工作原理

原始 REST 调用和交互式 CLI 常常给编程智能体带来问题。Base64 媒体会占满上下文窗口，交互式提示会阻塞子进程，而过时的训练数据会导致模型臆造标志。

四项设计选择让 `gemini-api` 对智能体保持可靠：

- **离线 schema 查询：**传入 `--usage` 可以输出命令树（[KDL](https://kdl.dev) 格式，约 49 KB），或在支持 `--body` 的命令上使用 `--schema` 输出 JSON Schema（interactions 约为 92–102 KB）。请把这些输出重定向到文件，或用 `jq` 过滤，而不要直接把它们倒进智能体的上下文。
- **文件写入磁盘，路径输出到 `stdout`：**媒体和转写命令会把文件写入磁盘，只打印输出路径，从而让二进制数据不进入上下文。
- **试运行与结构化输出：**`--dry-run` 会校验输入、脱敏凭据，并在离线状态下预览 HTTP 请求，而不读取操作系统钥匙串。传入 `-o json`、`-o toon` 或 `--jq` 可获得机器可读的输出（它们还会向 `stderr` 输出结构化的 JSON 错误）。添加 `--agent-mode` 可将 `stdout` 默认设为紧凑的 TOON、在 `stderr` 上输出结构化 JSON 错误，并抑制交互式表单和颜色。API 请求类命令绝不会弹出提示，除非你传入 `--interactive`。设置类命令（`configure` 和 `auth login`）在无标志的 TTY 中调用时会打开交互式表单，因此在 PTY 会话中请传入 `--no-interactive` 或 `--agent-mode`。请检查[退出码](/docs/cli#exit-codes)以处理失败。
- **默认无状态：**命令不会保留任何隐藏的本地状态。请使用 `--previous-interaction-id`、已上传的 `files/<id>` URI 或后台交互 ID 来显式串联多步骤工作。

使用 `-o json` 时，媒体命令仍会把文件写入磁盘，并向 `stdout` 打印元数据：

```json
{
  "kind": "image",
  "mime_type": "image/jpeg",
  "path": "/path/to/project/assets/db-icon.jpg",
  "response_id": "v1_...",
  "size_bytes": 2914159,
  "status": "completed"
}
```

## 快速开始

安装 CLI，把 `gemini-api` 放到你的 `PATH` 上，设置 `GEMINI_API_KEY`，并为你的编程智能体安装 `gemini-api-cli` 技能。

### 1. 安装二进制文件


:::tabs

@tab macOS 和 Linux

```bash
curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash
```

要安装特定版本，请把 `GEMINI_VERSION` 设为某个发布标签：

```bash
curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | GEMINI_VERSION=<release-tag> bash
```

@tab Windows（PowerShell）

```powershell
iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 | iex
```

要安装特定版本，请把 `$env:GEMINI_VERSION` 设为某个发布标签：

```powershell
$env:GEMINI_VERSION="<release-tag>"; iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 | iex
```

@tab Go

需要 **Go 1.26.10** 或更高版本：

```bash
go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest
```

要固定特定的发布标签而非 `@latest`，请使用 `@<release-tag>`（例如 `@v0.5.0`）。

@tab 预构建二进制文件

从 [GitHub Releases](https://github.com/google-gemini/gemini-api-cli/releases) 下载适用于 macOS、Linux 和 Windows 的版本化归档包，并把 `gemini-api` 放到你的 `PATH` 上。在 Docker 镜像和 CI 中使用预构建归档包可以固定确切的版本。

:::


### 2. 配置认证并验证

在 [Google AI Studio](https://aistudio.google.com/apikey) 中创建 API 密钥（参见 [API 密钥](/docs/api-key)）。在你的 shell 和智能体的子进程环境中设置 `GEMINI_API_KEY`：

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

`gemini-api` 会读取 `GEMINI_API_KEY`（或用于 OAuth 2.0 的 `GEMINI_ACCESS_TOKEN`），并且**不会读取 `GOOGLE_API_KEY`**。凭据按以下优先级解析：CLI 标志（`--api-key` / `--access-token`）> 环境变量 > 操作系统钥匙串 > `~/.config/gemini-api/config.yaml`。每个请求只发送一个凭据；如果同一层级同时设置了 API 密钥和访问 token，则 API 密钥优先（在仅支持 OAuth 的命令上，例如 `files register`，请显式传入 `--access-token`）。

在本地工作站上，运行 `gemini-api configure` 可以把密钥交互式地保存到操作系统钥匙串（macOS Keychain、Linux Secret Service 或 Windows Credential Manager），而无需把明文密钥粘贴进 shell 历史；也可以在变量已设置时传入 `--api-key "$GEMINI_API_KEY"`。传入 `--no-keyring`（或设置 `GEMINI_NO_KEYRING=true`，必须使用精确的小写字符串 `"true"`，而不是 `"1"`）则改为把凭据存储在 `~/.config/gemini-api/config.yaml` 中：

```bash
# Save to your OS keychain (or run bare gemini-api configure to enter it interactively)
gemini-api configure --api-key "$GEMINI_API_KEY"

# Check the active credential source
gemini-api whoami

# Preview a request offline (does not touch the network, check the key, or read the keychain)
gemini-api generate "Confirm CLI setup in one sentence." --dry-run

# Verify your active credential against the live API
gemini-api models get gemini-4-hydrogen
```

运行 `gemini-api auth logout` 可清除已存储的凭据。


:::warning
请把 `GEMINI_API_KEY` 视为机密。在 CI 中，请从你的密钥存储中注入该密钥，而不要把它提交到仓库或构建文件中。
:::


### 3. 安装智能体技能

安装 [`gemini-api-cli`](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-cli) 技能，让你的编程智能体知道何时该用 `gemini-api`、如何查看 `--usage` 和 `--schema`，以及如何串联文件路径和交互 ID：

```bash
# Install in your current project (add --global to install across all projects)
npx skills add google-gemini/gemini-skills --skill gemini-api-cli
```

在 Antigravity 中，你还可以安装 [Gemini API 插件](/docs/coding-agents#gemini-api-plugin)（`agy plugin install https://github.com/google-gemini/gemini-skills`），它会把 `gemini-api-cli` 与所有官方 Gemini 技能以及 Docs MCP 服务器打包在一起。


**手动备用方案（`AGENTS.md` / `CLAUDE.md`）**

如果你的环境不支持智能体技能，请把以下片段添加到项目的 `AGENTS.md`、`CLAUDE.md`、`.cursorrules` 或系统提示词中：

```markdown
## Gemini API CLI (`gemini-api`)

You have access to `gemini-api` through the shell. Use it to generate text or media (images, speech, music, video), analyze documents and recordings, or run and manage Gemini managed agents.

1. Run `gemini-api --help` or `gemini-api <command> --help` to choose a command and check flags. Avoid printing `--usage` (~49 KB) or `--schema` (~92-102 KB for interaction commands) directly into context; redirect them to a file (`> schema.json`) or filter with `jq` (for example, `gemini-api generate --schema | jq '."$defs".ModelInteraction.properties | keys'`).
2. Preview unfamiliar or complex calls offline with `--dry-run -o json` and confirm every nested `--body` field is preserved in the preview.
3. For a single JSON result or `--jq` filtering on `generate` or `agent run`, pass `--stream=false -o json` (or `--stream=false --jq '<expr>'` so results stay single-object even when `GEMINI_OUTPUT_FORMAT` is set).
4. To chain multi-step workflows, capture the output paths that media and transcription commands print to stdout (if `-o json` or `--agent-mode` is active, use `--jq '.path'` for `image`/`tts`/`music`/`video`, `--jq '.results[].path'` for `transcribe`, and `--jq '.name'` for `files upload`), and the `id` values returned by `generate` or `agent run`.
```


然后像往常一样给你的编程智能体下达提示词：

```none
Build a landing page for our developer tool. Use Gemini to generate a hero
illustration and a 15-second welcome voiceover, and start a background Deep
Research agent to compare competing CLI onboarding flows. Wire the assets and
findings into the page.
```

## 命令

运行 `gemini-api --help` 列出所有命令，运行 `gemini-api explore` 交互式浏览它们，运行 `gemini-api version`（或 `-v`）查看已安装的版本，或运行 `gemini-api completion` 生成 shell 补全（`bash`、`fish`、`powershell`、`zsh`）。

| 分组 | 命令 | 默认模型 | 用途 |
| :--- | :--- | :--- | :--- |
| Create | `generate` | `gemini-4-hydrogen` | 生成文本并以流式输出到 `stdout`（`--stream=false` 会返回一个完整结果）。 |
| Create | `image` | `gemini-nano-banana-2.1` | 生成或编辑图像（`-i`），写出图像文件（默认格式取决于模型；传入 `--output-mime-type image/jpeg` 可强制 JPEG），并打印其路径。 |
| Create | `tts` | `gemini-3.8-flash-tts` | 合成 24 kHz 单声道 WAV 语音（一个或两个说话人），可选用 `--style` 和 `--voice-prompt`，并打印输出路径。 |
| Create | `music` | `lyria-3.5` | 生成音乐曲目或循环片段，写出音频文件，并打印其路径。 |
| Create | `video` | `gemini-omni-1.2-flash` | 生成或编辑 MP4 片段并等待完成（`--async` 会立即返回一个 ID）。 |
| Understand | `analyze` | `gemini-4-hydrogen` | 针对 PDF、图像、音频、视频、CSV 和文本文件、Office 文档或公开 YouTube URL 回答问题。 |
| Understand | `transcribe` | `gemini-3.5-transcribe` *（音频）* / `gemini-4-hydrogen` *（视频）* | 写出带说话人标注和时间戳的转写文本（`md`、`text`、`json` 或 `srt`），并打印输出路径。 |
| Manage | `agent` | `gemini-4-hydrogen` *（模型运行）* | 运行模型或托管智能体（`run`、`status`、`cancel`、`delete-interaction`），并管理自定义智能体定义（`create`、`list`、`get`、`delete`）。 |
| Manage | `voices` | — | 设计、复刻、列出、查看和删除自定义音色（`create`、`list`、`get`、`delete`）。 |
| Manage | `files` | — | 管理 Files API 中的文件（`upload`、`list`、`get`、`delete`、`generated-files-list`，以及用 OAuth 2.0 `--access-token` 注册 Cloud Storage 文件的 `register`）。 |
| Manage | `models` | — | 单独的 `models` 会打印离线精选模型目录；`models list`（可选用 `--all`）和 `models get <id>` 会查询实时 API。 |
| Manage | `configure`、`auth`、`whoami` | — | 配置凭据和默认值（`configure`），管理已存储的凭据（`auth login`、`auth whoami`、`auth logout`），并显示当前认证状态（`whoami`）。 |
| Advanced | `environments` | — | 管理托管和自托管的沙箱环境（`create`、`list`、`get`、`delete`）、工作区文件（`files list`、`files upload`、`files download`）以及自托管运行时（`connect`、`poll`、`serve`）。 |
| Advanced | `credentials` | — | 管理为托管智能体存储的服务端凭据（`create`、`list`、`get`、`update`、`delete`）。 |
| Advanced | `webhooks` | — | 管理 webhook 端点和签名密钥（`create`、`list`、`get`、`update`、`ping`、`rotate-signing-secret`、`delete`）。 |
| Advanced | `triggers` | — | 查看、运行、更新和删除已有的 cron 触发器（`list`、`get`、`update`、`run`、`list-executions`、`delete`）。通过 CLI 创建新触发器尚不支持。 |

## 工作流

每条命令默认使用适合其任务的模型。传入 `--model`（`-m`）可选择其他模型。运行 `gemini-api models` 查看离线目录，或运行 `gemini-api models list` 查看你的密钥可用的实时模型。

### 图像生成与编辑

构建 Web 或移动端界面的智能体可以使用 [Nano Banana](/docs/image-generation)（默认：`gemini-nano-banana-2.1`）生成占位图、图标和首屏大图。保存为 `.jpg` 时请传入 `--output-mime-type image/jpeg`，并把生成后的路径通过 `-i` 传回去（或传入 `--previous-interaction-id`）来编辑该图像：

```bash
# Generate a 16:9 JPEG image at 2K resolution (512, 1K, 2K, or 4K) and capture its path
HERO_PATH=$(gemini-api image "Friendly robot mascot in a sunlit workshop, space on left for headline" \
  --aspect-ratio 16:9 \
  --image-size 2K \
  --output-mime-type image/jpeg \
  --out ./public/images/hero.jpg)

# Edit the generated image
gemini-api image "Add a winter scarf and soft snowfall outside the window" \
  -i "$HERO_PATH" \
  --output-mime-type image/jpeg \
  --out ./public/images/hero-winter.jpg
```

多次传入 `-i` 可以组合参考图像，例如一个角色和一份风格指南。

### 语音合成与自定义音色

`gemini-api tts` 会合成 24 kHz 单声道 WAV 音频（`gemini-3.8-flash-tts`），适用于界面提示音、无障碍预览和旁白讲解。默认音色为 `Kore`；可用 `--voice`（`-v`）选择预构建音色或自定义的 `voice_<id>` 音色，用 `--style` 引导整体表达方式，或用 `--voice-prompt` 即时设计新的自定义音色。对于双说话人对话，请在提示词中为每一轮标注说话人（可选地附带行内 `[style]` 指示），并把说话人映射到音色：

```bash
# Single-speaker speech with delivery style
gemini-api tts "Build succeeded. All integration tests passed." \
  --voice Aoede \
  --style "calm and cheerful" \
  --out ./public/audio/build-ok.wav

# Multi-speaker dialogue with per-turn style cues (exactly two speakers)
gemini-api tts "Alice [excited]: Welcome to the release walkthrough! Bob [calm]: Let's look at what shipped today." \
  --multi-speaker "Alice=Kore,Bob=Puck" \
  --out ./public/audio/release-intro.wav

# Design and store a custom voice on the fly, then speak with it
# (stored voice counts toward project quota and expires after 1 year of inactivity)
gemini-api tts "Welcome to the release briefing." \
  --voice-prompt "Warm, upbeat narrator" \
  --out ./public/audio/welcome.wav
```

要单独创建、查看、列出或删除可复用的音色，请使用 `gemini-api voices`（参见[音色设计](/docs/voice-design)、[音色混音](/docs/voice-remixing)和[音色复刻](/docs/voice-replication)）：

```bash
# Design and persist a reusable voice (returns a voice_<id>)
gemini-api voices create \
  --store=true \
  --voice '{"type":"prompted","prompted":{"input":"Warm, calm narrator with a British accent"}}'

# List available voices filtered by language (filter flags accept JSON arrays)
gemini-api voices list --language-code '["en-US"]'
```

### 音乐与视频

用 [Lyria](/docs/music-generation)（默认：`lyria-3.5`）创作原创曲目，用 [Gemini Omni](/docs/video)（默认：`gemini-omni-1.2-flash`）生成 MP4 片段：

```bash
gemini-api music "Warm ambient synth and acoustic guitar background loop, 95 BPM" \
  --out ./public/audio/bg-loop.mp3

gemini-api video "A drone shot of a mountain landscape at sunrise." \
  --aspect-ratio 16:9 \
  --resolution 1080p \
  --out ./public/video/mountain-sunrise.mp4
```

默认情况下，`video` 命令会等待生成完成并把 MP4 文件写入磁盘。传入 `--async` 可立即返回一个交互 ID，之后再运行 `gemini-api video --resume <id> --out <path>`。传入 `-i` 可以为已有图像添加动画，或传入 `--previous-interaction-id` 来扩展或编辑之前的片段。

### 文本生成

`gemini-api generate` 使用 `gemini-4-hydrogen`（默认）把文本流式输出到 `stdout`：

```bash
gemini-api generate "Write a one-paragraph welcome message for new users of a note-taking app."
```

添加 `--stdin` 可以把纯文本通过管道送入提示词（不加 `--stdin` 时，管道传入的 stdin 会被解析为 JSON `--body`）。传入 `-i` 可附加文件，`--system` 用于系统指令，或用 `--previous-interaction-id` 继续之前的交互。

### 文档分析与转写

`analyze`（`gemini-4-hydrogen`）可针对 PDF、图像、音频、视频、CSV 和文本文件、Office 与 OpenDocument 文件以及公开 YouTube URL 回答问题。`transcribe`（音频使用 `gemini-3.5-transcribe`；视频会自动回退到 `gemini-4-hydrogen`）会把格式化的转写文本（`md`、`text`、`json` 或 `srt`）写入磁盘：

```bash
gemini-api analyze -i ./docs/product-brief.pdf "List the open questions and who owns each one." > open-questions.md

gemini-api transcribe -i ./fixtures/customer-call.mp4 --format srt --out ./fixtures/customer-call.srt
```

`-i`（`--input`）接受本地路径、已上传的 `files/<id>` URI 或公开 YouTube URL。其他 `https://` URL 会被拒绝，而 `transcribe` 只接受本地文件和 `files/<id>`（不接受 YouTube URL）。对 `analyze` 多次传入 `-i` 可以比较文件，例如前后对比的截图。传入电子表格或其他 Office 文档（`.xlsx`、`.xls`、`.ods`、`.docx`、`.pptx`）时，如果你的操作系统缺少对应的 MIME 类型条目，请显式指定 `--mime-type`。

`gemini-api` 在所有 `-i` 输入之间，每个请求最多内联发送**累计**约 14 MB 的原始二进制数据（包括 base64 编码后为 20 MB 的请求负载）。对于更大的文件，请先用 `files upload --wait` 上传一次，然后复用返回的 `files/<id>` URI：

```bash
# In default pretty mode, stdout prints the bare files/<id> URI.
# If GEMINI_OUTPUT_FORMAT or --agent-mode is set, append --jq '.name'.
FILE_URI=$(gemini-api files upload ./recordings/all-hands.mp4 --wait)

gemini-api analyze -i "$FILE_URI" "List action items with owners and timestamps."
gemini-api transcribe -i "$FILE_URI" --format json --out ./recordings/all-hands.json
```

### 运行和管理智能体

你的编程智能体可以把多步骤研究或沙箱任务委派给 [Gemini 托管智能体](/docs/agents)，例如 [Deep Research 智能体](/docs/deep-research)。在 `agent run` 中，传入 `--background` 可立即获得交互 ID，而无需保持流打开：

```bash
# Launch a Deep Research job in the background and capture its interaction ID
RESEARCH_ID=$(gemini-api agent run "Compare open-source vector index benchmarks and cite primary papers." \
  --agent deep-research-preview-04-2026 \
  --background \
  --jq '.id')

# Check status or fetch the finished result while continuing other work
gemini-api agent status "$RESEARCH_ID" -o json
```

运行 `gemini-api agent cancel <id>` 可停止正在运行的任务。你还可以用 `agent run`（传入 `--body '{"environment":"remote"}'`）在远程沙箱中启动 [Antigravity 智能体](/docs/antigravity-agent)，用 `gemini-api environments files`（`list`、`upload`、`download`）查看或传输沙箱工作区文件，或用 `agent create`、`list`、`get` 和 `delete` 管理[自定义智能体](/docs/custom-agents)。要连接你自己的沙箱运行时，请用 `gemini-api environments create --mode self_hosted` 创建环境，并运行 `gemini-api environments connect`（参见[自托管环境](/docs/agent-environment#self-hosted-environments)）。

## 自定义请求体

对于 `generate`、`image`、`music`、`video`、`agent run` 以及资源创建或更新命令上没有专用标志的选项，请用 `--body` 传入原始的 [Interactions API](/docs/interactions-overview) JSON 负载（可内联，可作为 `@file.json`，或从 stdin 以 `@-` 传入）。使用 `--body` 可以设置 `response_format` schema、函数调用工具、`generation_config` 或 `"store": false`。任务类命令（`tts`、`analyze`、`transcribe`）不接受 `--body` 或 `--schema`，因此当你需要完全控制请求时，请使用 `gemini-api generate` 或 `gemini-api agent run`（文件上传命令 `files upload` 和 `environments files upload` 也使用专用标志而非 `--body`）。运行 `gemini-api <command> --schema` 并重定向到文件或通过管道交给 `jq`，以查看合法的字段：

```bash
# Inspect the JSON Schema for the request body
gemini-api generate --schema > generate-schema.json

# Return schema-constrained JSON and skip storing the interaction
cat logs.txt | gemini-api generate "Extract every error message from these logs." \
  --stdin \
  --body '{
    "response_format": {
      "type": "text",
      "mime_type": "application/json",
      "schema": {
        "type": "object",
        "properties": {"errors": {"type": "array", "items": {"type": "string"}}},
        "required": ["errors"]
      }
    },
    "store": false
  }'
```

`--body` 会与命令标志合并。如果两者设置了相同的键，命令会以退出码 `2` 失败，从而让冲突的输入快速失败。


:::warning
`--body` 会校验重复和未知的**顶层**键，但会静默丢弃未知的**嵌套**键（例如 `generation_config` 内部拼错的字段），且不返回错误。请始终用 `--dry-run -o json` 验证自定义负载，并确认每个嵌套字段都出现在请求预览中。
:::


## 退出码

每条命令都会返回类型化的退出码，这样脚本和智能体无需解析错误文本就能处理失败。例如，`3` 表示认证问题，`2` 表示命令语法无效：

| 代码 | 含义 |
| :--- | :--- |
| `0` | 命令成功。 |
| `1` | 运行时或 API 错误，例如网络故障、速率限制（`429`）、未找到（`404`）、服务器错误（`5xx`）、服务被禁用或结算问题，或交互以 `failed` 或 `cancelled` 结束。 |
| `2` | 用法或校验错误，例如未知标志、缺少输入、重复的 `--body` 键，或请求校验失败（通常为 HTTP `400` 或 `422`）。 |
| `3` | 认证或授权失败，例如 API 密钥或 token 缺失或无效（通常为 HTTP `401` 或 `403`，或 API 密钥被拒绝时的 `400`）。 |

运行 `gemini-api --help-global` 可列出所有命令共享的全局标志（认证、输出、网络和诊断）。

## 限制

- **API 版本默认值：**与最新的 Google GenAI SDK（默认使用 `v1`）不同，`gemini-api` 默认使用 **`v1beta`**，这样预览版端点（例如 TTS、转写和托管智能体）开箱即可使用。可用 `--api-version` 或 `GEMINI_API_VERSION` 覆盖（参见 [API 版本](/api-reference/api-versions)）。
- **流式输出与 `--jq`：**在 `generate` 和 `agent run` 上同时传入 `--stream=false` 和 `-o json`，可返回单个 JSON 响应对象，而不是 NDJSON SSE 事件。当把 `--jq` 与 `-o` 或 `GEMINI_OUTPUT_FORMAT` 组合使用时，也要加上 `--stream=false`，以便过滤器针对完整响应运行。
- **内联文件大小与 URL 输入：**内联 `-i` 输入在每个请求中共享**累计**约 14 MB 原始二进制数据的上限（包括 base64 编码后为 20 MB 的负载）。`-i` 接受本地路径、`files/<id>` 和公开 YouTube URL（不接受任意 `https://` URL；`transcribe` 不接受 YouTube URL）。更大的文件请用 `gemini-api files upload` 上传（每个文件最大 2 GB，PDF 为 50 MB；48 小时后删除）。
- **标志语法说明：**`-o` 始终是 `--output-format`（`--out` 没有短标志）。数组类型的标志（例如 `files register --uris`、`webhooks create --subscribed-events` 和 `voices list` 的过滤器）接受单个 JSON 数组字符串（`'["a","b"]'`），而不是重复传入标志。
- **不支持双向流式：**`gemini-api` 支持标准 HTTP 请求、SSE 流式输出和异步轮询，不支持双向 WebSockets 或 WebRTC。如需实时语音、视频或交互式世界，请配合 [Google GenAI SDK](/docs/libraries)使用 [Live API](/docs/live-api) 或 [Genie 4](/docs/genie)。

## 后续步骤

- [编程智能体配置](/docs/coding-agents)
- [Interactions API](/docs/interactions-overview)
- [Gemini 托管智能体](/docs/agents)
- [GitHub 上的 gemini-api-cli 技能](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-cli)
- [GitHub 上的 gemini-api-cli](https://github.com/google-gemini/gemini-api-cli)
