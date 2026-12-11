---
title: API 密钥
description: 了解 Gemini API 的标准密钥与授权密钥（auth key）差异，以及如何创建、保护、限制并迁移 API 密钥。
updated: 2026-12-11
---

要使用 Gemini API，你必须对请求进行身份验证。你可以使用标准 API key 或授权 API key 进行身份验证。

[创建或查看 Gemini API Key](https://aistudio.google.com/apikey)

## API 密钥类型：标准密钥与授权密钥

API key 提供对 Gemini API 的访问权限，但两者的安全特性有所不同。为提升安全性，Gemini API 正在从标准 API key 过渡到授权密钥：

* **标准 API key**：将请求关联到某个 Google Cloud 项目，用于计费与配额。标准密钥不标识调用者身份，这限制了其所能支持的权限粒度与访问控制。

* **授权（auth）密钥**：直接绑定到一个 Google Cloud 服务账号。当你使用授权密钥时，你的请求会以该绑定服务账号的身份被处理，从而实现细粒度的访问控制。授权密钥默认仅限于 Generative Language API（Gemini API）使用，并提供快速生效的泄露密钥强制执行机制，可迅速停止我们系统检测到的泄露密钥的使用。


为确保安全使用，Gemini API 将从标准密钥迁移到 auth 密钥：

* **默认使用 auth 密钥**：自 2026 年 5 月 28 日起，在 Google AI Studio 中创建的所有新 API key 都会自动创建为 auth 密钥。

* **拒绝无限制密钥**：Gemini API 会拒绝来自**无限制标准密钥**的请求。已应用明确限制的标准 API key 可继续使用。该限制可防止那些可能被公开分享或关联到其他服务的密钥被未经授权地使用。


:::note
使用授权密钥进行身份验证的请求不会记录在 Google Cloud 服务账号用量指标中。
:::


## 在 Google AI Studio 中管理 API 密钥

你可以直接在 [Google AI Studio](https://aistudio.google.com/apikey) 中管理你的项目和密钥。

### Google Cloud 项目

每个 Gemini API key 都关联到一个 [Google Cloud 项目](https://cloud.google.com/resource-manager/docs/creating-managing-projects)。Google Cloud 项目负责管理计费、协作者和权限。Google AI Studio 提供了一个轻量级界面来访问这些项目。

* **默认项目**：如果你是首次使用的新用户，在你接受服务条款后，Google AI Studio 会自动创建一个默认的 Google Cloud 项目和 API key。你可以前往仪表盘中的 **Projects** 视图重命名该项目。

* **已有项目**：如果你已有 Google Cloud 账号，AI Studio 不会创建默认项目。你需要改为导入自己的现有项目。


### 导入项目

默认情况下，Google AI Studio 不会显示你所有的 Google Cloud 项目。你必须导入想要使用的项目：

1. 前往 [Google AI Studio](https://aistudio.google.com)。

2. 从左侧面板打开 **Dashboard**，然后选择 **Projects**。

3. 点击 **Import projects** 按钮。

4. 搜索并选择你要导入的 Google Cloud 项目，然后点击 **Import**。

5. 导入完成后，前往仪表盘中的 **API Keys** 页面，在该项目中创建密钥。


导入的项目可能需要完成[项目验证](/docs/verification)后才能使用 Gemini API 免费层。你也可以[设置结算](/docs/billing#setup-billing)以改用付费层。

### 排查项目创建权限问题

如果你无法在 Google AI Studio 中创建项目，说明你的 Google 账号缺少相应权限，或你的组织阻止了 Google Cloud 项目的创建。

请让你的 Google Workspace 或 Google Cloud 管理员为你的账号开启 Google Cloud，并授予以下权限：

*   `resourcemanager.projects.create`：允许在你的 Google Cloud 组织下创建项目。**Project Creator** 角色（`roles/resourcemanager.projectCreator`）包含此权限。
*   `serviceusage.services.enable`：在新项目上启用 Generative Language API。

AI Studio 在组织层级创建项目，无法选择上级文件夹。如果你的组织将项目创建限制在某个文件夹内或仅限管理员，请在 [Google Cloud 控制台](https://console.cloud.google.com/projectcreate)中创建项目，或向管理员申请一个现有项目。之后你可以[将其导入 AI Studio](/docs/api-key#import-projects)。

如果你已达到 Google Cloud 项目配额或 AI Studio 的限制（创建 10 个项目或导入 50 个项目），也无法继续创建项目。有关组织策略检查与管理员操作步骤，请参阅[管理员与 Workspace 故障排查](/docs/workspace#admin-troubleshooting)和[适用于 AI Studio 的 Google Cloud IAM 权限](/docs/troubleshoot-ai-studio#iam-permissions)。

### 排查密钥创建权限问题

如果 **Create API key** 按钮不可用，并显示消息：*「You do not have permission to create a key in this project」*，说明你缺少所需的 IAM 权限。

请让你的 Google Cloud 项目或组织管理员为你授予包含以下权限的角色（例如 Project Editor）：

* `resourcemanager.projects.get`：允许 AI Studio 查询该项目。

* `apikeys.keys.create`：允许生成密钥。

* `serviceusage.services.enable`：确保 Generative Language API 已启用。

* `iam.serviceAccounts.create`：创建关联服务账号所必需。

* `iam.serviceAccountApiKeyBindings.create`：将服务账号绑定到 API key。


如果你无法获得管理权限，可以创建一个不与任何组织关联的新 Google Cloud 项目来生成密钥。

### 用量页面中的未知密钥

Google AI Studio 的[用量页面](https://aistudio.google.com/usage)会将无法匹配到项目中具名 API key 的请求归入 **(unknown keys)**。这包括 30 天前删除的密钥、没有显示名称的密钥，以及使用其他凭据（例如 OAuth）发起的请求。

## 在 Google Cloud 控制台中创建密钥

Google AI Studio 仅显示无限制或仅限于 Gemini API 的密钥。如果你无法使用 AI Studio，或希望在一个地方管理所有 API key，请按照 Cloud 文档中的[创建 API 密钥](https://cloud.google.com/docs/authentication/api-keys#create)说明操作。创建 Gemini API key 需要将其绑定到某个[服务账号](https://cloud.google.com/iam/docs/service-account-overview)。在 Google AI Studio 之外创建的项目可能需要完成[项目验证](/docs/verification)才能使用免费层。

## 配置你的环境

拿到密钥后，请配置你的环境，以便在应用中安全地使用它。

### 方式 1：使用环境变量（推荐）

设置环境变量 `GEMINI_API_KEY` 或 `GOOGLE_API_KEY`。Gemini API 客户端库会自动检测并使用这些变量。如果两者都已设置，`GOOGLE_API_KEY` 优先。

请选择你的操作系统来设置该变量：


:::note
对于 API key 环境变量，[Gemini API CLI](/docs/cli#authentication)（`gemini-api`）读取 `GEMINI_API_KEY`，并忽略 `GOOGLE_API_KEY`。
:::


:::tabs

@tab Linux/macOS - Bash

确认你是否有 bash 配置文件：

```posix-terminal
~/.bashrc
```

如果没有，请创建一个并打开它：

```posix-terminal
touch ~/.bashrc && open ~/.bashrc
```

在文件末尾添加 export 命令：

```posix-terminal
export GEMINI_API_KEY=[YOUR_API_KEY_HERE]
```

保存文件，然后应用更改：

```posix-terminal
source ~/.bashrc
```

@tab macOS - Zsh

确认你是否有 zsh 配置文件：

```posix-terminal
~/.zshrc
```

如果没有，请创建一个并打开它：

```posix-terminal
touch ~/.zshrc && open ~/.zshrc
```

添加 export 命令：

```posix-terminal
export GEMINI_API_KEY=[YOUR_API_KEY_HERE]
```

保存文件，然后应用更改：

```posix-terminal
source ~/.zshrc
```

@tab Windows

1. 在 Windows 搜索栏中搜索「Environment Variables」。
2. 在「System Properties」对话框中点击 **Environment Variables**。
3. 在 **User variables** 或 **System variables** 下点击 **New...**。
4. 将变量名设置为 `GEMINI_API_KEY`，值设置为你的 API key。
5. 点击 **OK** 保存。打开一个新的终端会话以加载该变量。

:::


### 方式 2：在代码中显式提供 API 密钥

你可以在初始化客户端时显式传入 API key。仅当你无法使用环境变量时才这样做。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(api_key="YOUR_API_KEY")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain how AI works in a few words"
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: "YOUR_API_KEY" });

async function main() {
  const interaction = await ai.interactions.create({
    model: "gemini-4-hydrogen",
    input: "Explain how AI works in a few words",
  });
  console.log(interaction.output_text);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = Client.builder().apiKey("YOUR_API_KEY").build();

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.of("Explain how AI works in a few sentences."))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        APIKey: "{{ '<var>YOUR_API_KEY</var>' }}",
    })
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: interactions.NewInteractionsInput("Explain how AI works in a few sentences."),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

@tab REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H 'Content-Type: application/json' \
  -H "x-goog-api-key: YOUR_API_KEY" \
  -H "Api-Revision: 2026-05-20" \
  -X POST \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Explain how AI works in a few words"
  }'
```

:::


## 安全与密钥管理

请像对待密码一样对待你的 Gemini API key。一旦泄露，他人可能消耗你项目的配额、产生意外账单费用，并访问私有资源。

### 关键安全规则

* **对密钥保密**：切勿将 API key 提交到 Git 之类的源代码管理系统中。

* **生产环境中切勿在客户端暴露密钥**：不要将 API key 硬编码在 Web 或移动应用中。编译进客户端代码的密钥可能被用户提取。要保护客户端应用，请运行一个后端代理服务器来发起实际的 API 调用。


### 密钥管理最佳实践

* **环境变量**：从环境变量而不是配置文件中读取密钥。

* **Secret Manager**：在生产环境中，将密钥存储在安全的密钥存储服务中，例如 [Google Cloud Secret Manager](https://cloud.google.com/secret-manager)。

* **结算提醒**：在 Google Cloud 控制台中设置结算提醒，以便在用量或费用激增时通知你。


### 密钥泄露应对清单

如果你怀疑自己的 API key 已泄露：

1. **生成新密钥**：在 Google AI Studio 或 Cloud 控制台中创建一个替代密钥。

2. **更新你的应用**：使用新密钥部署你的代码。

3. **停用或删除已泄露的密钥**：在新密钥验证通过后，于 Cloud 控制台中停用泄露的密钥。在新密钥完全生效之前，不要删除旧密钥，以免应用中断。

4. **审计用量**：检查 Google AI Studio 和 Google Cloud 控制台中的结算报告与 API 汇总用量指标，找出未经授权的活动。


:::note
Gemini Developer API（`generativelanguage.googleapis.com`）只提供项目级和密钥级的汇总用量指标，不提供 Cloud Logging 中的逐请求 Cloud Audit Data Access（`DATA_READ`）日志、调用方 IP 地址（`callerIp`）或 user-agent 遥测数据。如果你的工作负载需要逐请求的 Cloud Audit 日志，或需要 IAM 与 VPC Service Controls 治理，请迁移到 [Gemini 平台 API](/docs/migrate-to-cloud)（`aiplatform.googleapis.com`）。
:::


## 限制并保护你的密钥

为 API key 添加限制，可以在密钥泄露时把潜在损失降到最低。

### 应用请求来源限制

来源限制会限定哪些 IP 地址、网站或应用可以使用你的密钥。

1. 前往 [Google Cloud 控制台凭据页面](https://console.cloud.google.com/apis/credentials)。

2. 选择你的项目，然后点击你想限制的 API key 名称。

3. 在 **Application restrictions** 下，选择 **IP addresses**（或适合你环境的限制类型）。

4. 指定允许的 IP 地址或地址段，然后点击 **Save**。


### 保护无限制的标准 API 密钥

要继续使用 Gemini API，你必须为所有无限制密钥加上安全限制。

#### 方法 A：将密钥限制为仅可访问 Gemini API（AI Studio）

如果你只将该密钥用于 Gemini API，可直接在 AI Studio 中为其加限制：

1. 在 [Google AI Studio](https://aistudio.google.com/api-keys) 的 **API Keys** 页面上，找到标有 **Unrestricted** 标签的密钥。

2. 将鼠标悬停在该标签上，然后在对话框中点击 **Add restrictions**。

3. 选择 **Restrict to Gemini API only**。

4. 点击 **Restrict key** 确认。


:::note
要限制 API key，你必须拥有关联 Google Cloud 项目上的 `apikeys.keys.update` 权限。**API Keys Admin** 或 **Editor** 等角色已包含此权限。
:::


#### 方法 B：为其他服务限制密钥（Google Cloud 控制台）

如果该密钥还共享给其他 Google API（不推荐），请在 Cloud 控制台中对其进行限制。**注意：应用这些限制后，使用该密钥的 Gemini API 请求将会失败。**

1. 访问 [Google Cloud 控制台凭据页面](https://console.cloud.google.com/apis/credentials)。

2. 选择项目和该 API key。

3. 在 **API restrictions** 下，选择 **Restrict key**。

4. 从下拉列表中选择你希望该密钥访问的 API。不要选择 **Generative Language API**。

5. 点击 **Save**。然后在 AI Studio 中创建一个单独的受限密钥，以便继续使用 Gemini API。


### 被阻止的休眠密钥

自 2026 年 5 月 7 日起，Gemini API 会阻止长期休眠的无限制 API key。这些密钥在 AI Studio 中会显示 **Blocked** 标签。你必须生成新密钥或使用已有的受限密钥才能继续使用。

## 迁移到 auth 密钥

按照以下步骤创建新的 auth API key 并更新你的应用：

1. 前往 [AI Studio API Keys 页面](https://aistudio.google.com/api-keys)。

2. 查看 **Key Type** 列，找出标记为 **Standard** 的密钥。

3. 点击 **Create API key** 生成新密钥。在 AI Studio 中创建的所有新密钥都会自动创建为 auth 密钥。

4. 复制新的 auth API key。

5. 更新你的应用代码、环境变量以及所有部署配置，以使用新的 auth API key。

6. 测试你的应用，确认其使用新密钥可以正常工作。

7. 验证通过后，删除或吊销旧的流量密钥，以防滥用。


:::note
如果你看不到自己的密钥，可能需要将 Cloud 项目导入 AI Studio。请参阅[导入项目](/docs/api-key#import-projects)一节了解操作说明。
:::


## 限制

Google AI Studio 对项目和密钥管理有以下限制：

* 通过 Google AI Studio **Projects** 页面一次最多可创建 10 个项目。

* **API keys** 和 **Projects** 页面最多显示 100 个密钥和 50 个项目。

* 仅显示无限制的或专门限制为 Generative Language API（Gemini API）的 API key。


如需高级项目管理，或需要修改带有其他限制的密钥，请使用 [Google Cloud 控制台凭据页面](https://console.cloud.google.com/apis/credentials)。
