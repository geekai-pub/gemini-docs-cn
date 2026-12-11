---
title: OAuth 认证
description: 使用 OAuth 与 Application Default Credentials 为 Gemini API 配置更严格的访问控制。
updated: 2026-12-11
---

为 Gemini API 进行认证最简单的方式是配置 API 密钥，如 [Gemini API 快速开始指南](/docs/get-started)所述。如果你需要更严格的访问控制，可以改用 OAuth。本指南将帮助你配置基于 OAuth 的认证。

本指南使用一种适用于测试环境的简化认证方式。对于生产环境，请先了解[认证与授权](https://developers.google.com/workspace/guides/auth-overview)，再[选择合适的访问凭据](https://developers.google.com/workspace/guides/create-credentials#choose_the_access_credential_that_is_right_for_you)，以匹配你的应用。

## 目标

* 为 OAuth 配置你的云项目
* 配置应用默认凭据（application-default-credentials）
* 在你的程序内管理凭据，而不是使用 `gcloud auth`

## 前提条件

要运行本快速开始，你需要：

* [一个 Google Cloud 项目](https://developers.google.com/workspace/guides/create-project)
* [本地安装的 gcloud CLI](https://cloud.google.com/sdk/docs/install)

## 配置你的云项目

要完成本快速开始，你首先需要配置好你的 Cloud 项目。

### 1. 启用 API

在使用 Google API 之前，你需要在 Google Cloud 项目中开启它们。

* 在 Google Cloud 控制台中启用 Google Generative Language API。

[启用 API](https://console.cloud.google.com/flows/enableapi?apiid=generativelanguage.googleapis.com)


### 2. 配置 OAuth 同意屏幕

接下来配置该项目的 OAuth 同意屏幕，并将你自己添加为测试用户。如果你已经为你的 Cloud 项目完成了这一步，请跳到下一节。

1. 在 Google Cloud 控制台中，转到 **Menu** >
   **Google Auth platform** > **Overview**。

[转到 Google Auth platform](https://console.developers.google.com/auth/overview)

1. 填写项目配置表单，并在 **Audience** 区域将用户类型设置为 **External**。

2. 填写表单其余部分，接受用户数据政策条款，然后点击 **Create**。

3. 目前你可以跳过添加作用域，直接点击 **Save and Continue**。将来，当你创建的应用需要在 Google Workspace 组织之外使用时，你必须添加并验证应用所需的授权作用域。

4. 添加测试用户：

   1.  前往 Google Auth platform 的[受众页面](https://console.developers.google.com/auth/audience)。

   2.  在 **Test users** 下，点击 **Add users**。

   3.  输入你的电子邮件地址以及其他获得授权的测试用户，然后点击 **Save**。


### 3. 为桌面应用授权凭据

要以最终用户身份进行认证并访问你应用中的用户数据，你需要创建一个或多个 OAuth 2.0 客户端 ID。客户端 ID 用于向 Google 的 OAuth 服务器标识单个应用。如果你的应用运行在多个平台上，你必须为每个平台分别创建客户端 ID。

1. 在 Google Cloud 控制台中，转到 **Menu** > **Google Auth platform** > **Clients**。

[转到凭据](https://console.developers.google.com/auth/clients)

1. 点击 **Create Client**。

2. 点击 **Application type** > **Desktop app**。

3. 在 **Name** 字段中，为该凭据输入一个名称。该名称仅在 Google Cloud 控制台中显示。

4. 点击 **Create**。此时会出现 OAuth 客户端创建完成的界面，显示你新的 Client ID 和 Client secret。

5. 点击 **OK**。新创建的凭据会出现在 **OAuth 2.0 Client IDs** 下。

6. 点击下载按钮保存 JSON 文件。它会被保存为 `client_secret_<identifier>.json`，请将其重命名为 `client_secret.json` 并移动到你的工作目录中。


## 配置应用默认凭据

要把 `client_secret.json` 文件转换为可用的凭据，请将其位置传给 `gcloud auth application-default login` 命令的 `--client-id-file` 参数。

```posix-terminal
gcloud auth application-default login \
    --client-id-file=client_secret.json \
    --scopes='https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/generative-language.retriever'
```

本教程中的简化项目配置会触发 **"Google hasn't verified this app."** 对话框。这是正常现象，请选择 **"continue"**。

这会把生成的 token 放到一个众所周知的位置，以便 `gcloud` 或客户端库访问它。


:::note
注意：如果在 Colab 上运行，请加上 `--no-browser`，并仔细按照它打印的说明操作（不要只是点击链接）。同时请确认你本地的 `gcloud --version` 是[最新版本](https://cloud.google.com/sdk/docs/release-notes)，以便与 Colab 保持一致。
:::


```bash
gcloud auth application-default login \
    --no-browser \
    --client-id-file=client_secret.json \
    --scopes='https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/generative-language.retriever'
```

一旦设置好应用默认凭据（ADC），大多数语言的客户端库几乎无需额外帮助即可找到它们。

### Curl

测试它是否生效最快的方式，是用它通过 curl 访问 REST API：

```posix-terminal
access_token=$(gcloud auth application-default print-access-token)
project_id=<MY PROJECT ID>

curl -X GET https://generativelanguage.googleapis.com/v1/models \
    -H 'Content-Type: application/json' \
    -H "Authorization: Bearer ${access_token}" \
    -H "x-goog-user-project: ${project_id}" | grep '"name"'
```

### Python

在 Python 中，客户端库应当会自动找到它们：

```bash
pip install google-genai
```

一个用于测试的最小脚本可能如下：

```python
from google import genai

client = genai.Client()
print('Available base models:', [m.name for m in client.models.list()])
```

## 自行管理凭据 [Python]

在很多情况下，你手头没有 `gcloud` 命令来从客户端 ID（`client_secret.json`）创建访问 token。Google 为多种语言提供了库，让你可以在自己的应用内管理该流程。本节以 Python 演示该流程。其他语言的同类流程示例可在 [Drive API 文档](https://developers.google.com/drive/api/quickstart/python)中找到。

### 1. 安装必要的库

安装适用于 Python 的 Google 客户端库，以及 Gemini 客户端库。

```posix-terminal
pip install --upgrade -q google-api-python-client google-auth-httplib2 google-auth-oauthlib

pip install google-genai
```

### 2. 编写凭据管理器

为尽量减少你点击授权屏幕的次数，请在工作目录中创建一个名为 `load_creds.py` 的文件，用于缓存一个 `token.json` 文件，以便日后复用，或在它过期时刷新。

先从以下代码开始，把 `client_secret.json` 文件转换为可用于 `genai.configure` 的 token：

```python
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ['https://www.googleapis.com/auth/generative-language.retriever']

def load_creds():
    """Converts `client_secret.json` to a credential object.

    This function caches the generated tokens to minimize the use of the
    consent screen.
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'client_secret.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return creds
```

### 3. 编写你的程序

现在创建你的 `script.py`：

```python
import pprint
from google import genai
from load_creds import load_creds

creds = load_creds()

client = genai.Client(credentials=creds)

print()
print('Available base models:', [m.name for m in client.models.list()])
```

### 4. 运行你的程序

在你的工作目录中运行该示例：


:::note
注意：本教程中的简化项目配置会触发 **"Google hasn't verified this app."** 对话框。这是正常现象，请选择 **"continue"**。
:::


```posix-terminal
python script.py
```

首次运行脚本时，它会打开一个浏览器窗口，提示你授权访问。

1. 如果你尚未登录 Google 账号，系统会提示你登录。如果你登录了多个账号，**请务必选择你在配置项目时设为"测试账号"的那个账号。**

1. 授权信息会存储在文件系统中，因此下次运行示例代码时不会再提示你授权。

至此，你已成功完成认证配置。
