---
title: 智能体环境
description: 托管智能体的 Linux 沙箱：environment 参数、预置来源、环境变量、网络白名单、生命周期与自托管。
updated: 2026-12-11
---

环境（environment）是托管智能体执行代码、保存文件的 Linux 沙箱。它与交互上下文解耦：同一个环境可以跨多次交互复用，也可以随时新建。默认由 Google 托管，你也可以接入[自托管环境](#自托管环境)，让工具在自有基础设施中运行。

创建一个全新沙箱并取回环境 ID：

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="安装 pandas 和 matplotlib，验证导入并打印版本。",
    environment="remote",
)
print(f"Environment ID: {interaction.environment_id}")
```

## environment 参数的三种写法

| 写法 | 示例 | 何时使用 |
| --- | --- | --- |
| `"remote"` | `environment="remote"` | 需要全新沙箱 |
| 环境 ID | `environment="env_abc123"` | 复用已有沙箱及其文件、依赖 |
| 配置对象 | `environment={...}` | 需要预置来源、网络规则或环境变量 |

复用是最省事的配置方式：先让智能体自己装好依赖并验证，然后把返回的 `environment_id` 存下来供后续交互使用，已安装的包会保留。

## 挂载来源

如果事先知道任务需要哪些文件，用 `sources` 一次性挂载，比多轮迭代更可靠：

| 来源 | `type` | 说明 | 上限 |
| --- | --- | --- | --- |
| Git 仓库 | `repository` | 克隆仓库到 `target` | 500 MB |
| Cloud Storage | `gcs` | 复制文件或目录到 `target` | 2 GB |
| 内联内容 | `inline` | 把文本写入沙箱中的文件 | 单文件 1 MB，合计 2 MB |

```python
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="列出 /workspace 下所有文件并说明用途。",
    environment={
        "type": "remote",
        "sources": [
            {"type": "repository", "source": "https://github.com/octocat/Spoon-Knife",
             "target": "/workspace/spoon-knife"},
            {"type": "inline", "target": "/workspace/notes.md",
             "content": "- 分析各州人口数据\n- 生成可视化\n"},
        ],
    },
)
```

:::note
`target` 不能是根目录 `/`，必须指定子目录。
:::

私有 GitHub 仓库或私有 GCS 桶需要为该域名提供认证，推荐引用已存储的[凭证](/docs/agent-credentials)；也可以在规则上用 `transform` 写死请求头，例如 GitHub PAT 使用 `Basic` 认证、用户名 `x-oauth-basic` 再做 base64 编码。两种写法都由出口代理在链路上注入，密钥不会进入沙箱，具体配置见下文「网络出站控制」。

## 预装软件

沙箱基于 Ubuntu，自带常用运行时与工具包；运行期可用 `pip install` 或 `npm install` 追加安装，复用同一 `environment_id` 时安装结果保留。

| 类别 | 预装内容 |
| --- | --- |
| UNIX 工具 | `curl`、`wget`、`git`、`rsync`、`ripgrep`、`jq`、`tree`、`htop`、`gcloud` 等 |
| Python 3.12 | `numpy`、`pandas`、`requests`、`google-genai`、`beautifulsoup4`、`pyyaml` |
| Node.js 22 | `create-next-app`、`create-vite`、`typescript` |

## 环境变量

`env` 字段为沙箱设置变量。值可以是明文字符串，也可以是 `{"credential": "credential-id"}` 形式的凭据引用。

```python
environment={
    "type": "remote",
    "env": {
        "NODE_ENV": "production",
        "LOG_LEVEL": "debug",
        "API_TOKEN": {"credential": "my-api-token"},
    },
}
```

两类值的行为不同：明文会被原样写进容器，任何进程（包括智能体）都能读取；凭据引用只会得到占位符，真实密钥由出口代理在发往受信域名的请求上替换。

:::important
明文变量只适合 `NODE_ENV` 这类配置，绝不能用来放密钥。所有秘密都应存入凭证。
:::

## 网络出站控制

默认允许全部出站访问。`network.allowlist` 可把流量限制到指定域名，每条规则可附带凭证或 `transform` 请求头：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `domain` | string | 精确主机名，或 `*` 表示全部 |
| `credential` | string | 已存凭证 ID，由代理在请求时注入认证头 |
| `transform` | object | 直接注入的扁平请求头键值对 |

```python
"network": {
    "allowlist": [
        {"domain": "api.github.com", "credential": "github-production"},
        {"domain": "*.googleapis.com"},
    ]
}
```

把私有仓库或桶的域名加入白名单并附带凭证（如 `{"domain": "github.com", "credential": "github-production"}`），私有来源即可正常拉取。设置 `allowlist: []` 即完全关闭出站网络，适合纯离线计算任务。

## 生命周期

| 状态 | 行为 |
| --- | --- |
| 已创建 | 当交互传入 `"remote"` 或配置对象时分配 |
| 活跃 | 交互执行期间运行 |
| 空闲 | 停止活动 15 分钟后自动快照并停机 |
| 离线 | 保留 7 天，可通过环境 ID 恢复 |
| 已删除 | TTL 到期或手动删除 |

## 环境管理 API

`client.environments.list()` / `GET /v1beta/environments` 可枚举活跃环境，用于客户端断线后找回会话；`get` 查看元数据，`delete` 提前清理。还可以直接浏览、下载或上传沙箱内 `/workspace` 目录的文件，用于取回产物或补充输入。

## 自托管环境

自托管环境让工具运行在你控制的算力上，通过出站 HTTPS 连接，无需开放入站端口：

1. 执行 `gemini-api environments create --mode self_hosted`（或 `POST /v1beta/environments` 传入 `{"mode": "self_hosted"}`），获得环境 `id` 与一次性 `environment_key`。
2. 在沙箱内用该 key 运行 `gemini-api environments connect`。
3. 调用 `interactions.create` 时把环境 `id` 传给 `environment`。

:::note
`sources`、`network`、`env` 与 `/files` 快照仅适用于 Google 托管环境；自托管环境会以 `400 INVALID_ARGUMENT` 拒绝这些字段。
:::

## 资源与限制

- 托管环境使用固定 CPU / 内存配额，预览期内计算不另行计费。
- 内联来源单文件 1 MB、总计 2 MB；仓库 500 MB；GCS 2 GB。
- 新环境开通约需 5 秒，大型仓库会更久。
- 过期或无效的环境 ID 返回 `404 Not Found`。
- 智能体目前只能读取文本与图片文件，暂不支持二进制文件。

## 相关页面

:::cards
- [智能体凭证](/docs/agent-credentials) — 为私有来源与 API 提供认证。
- [智能体钩子](/docs/agent-hooks) — 在沙箱内执行拦截。
- [Antigravity 智能体](/docs/antigravity-agent) — 默认智能体的能力与计费。
- [Gemini API CLI](/docs/cli) — 用命令行管理环境与文件。
:::
