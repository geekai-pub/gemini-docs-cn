---
title: Google Workspace 访问
description: Google Workspace 用户默认即可访问 AI Studio；本文介绍启用方式、管理员检查清单以及常见报错的处理方法。
updated: 2026-12-11
---

所有 [Google Workspace](https://workspace.google.com) 用户默认都可以访问 AI
Studio。AI Studio 同时也是用户管理 Gemini API 结算的主要入口。如果你是 Workspace
用户并希望开始使用 AI Studio，请参阅
[AI Studio 快速开始](/docs/ai-studio-quickstart)。

## 疑难解答

如果你的 Google Workspace 账号已被禁用对 AI Studio 的访问权限，你可能会看到类似如下的错误提示：

`我们很抱歉，但您没有访问 Google AI Studio 的权限。请联系您的组织管理员以获取访问权限。`（英文界面会显示原文：We are sorry, but you do not have access to Google AI Studio. Please contact your Organization Administrator for access.）

如果你认为自己应当拥有 AI Studio 的访问权限，请联系你的 Workspace
管理员。如果你能打开 AI Studio，但创建项目或创建 API 密钥失败，请参阅
[管理员与 Workspace 疑难解答](/docs/workspace#admin-troubleshooting)。

## 为 Workspace 用户启用 AI Studio

:::tip
**重要：** 本节面向 Google Workspace 管理员。
:::

**作为 Google Workspace 管理员**，你可以控制谁可以使用 AI Studio：

* 所有版本默认开启 AI Studio。

* 你可以跨组织单位或在组织单位内部，为部分用户关闭或开启 AI Studio。

* Google Workspace for Education 版本：未满 18 周岁的用户无法使用其 Google
  Workspace for Education 账号访问 AI Studio。即使 AI Studio 的设置为开启，
  也是如此。详情请参阅[按年龄控制对 Google 服务的访问](https://support.google.com/a/answer/10651918)。

:::note
如果你关闭 AI Studio，用户将无法管理 Gemini API 的结算。
:::

[为用户开启或关闭 Google AI Studio](https://support.google.com/a/answer/15004095)介绍了如何在组织内为用户启用或禁用 AI Studio。

## 仅对管理 Gemini API 结算的用户开启 AI Studio

如果你不想为所有人开启 AI Studio，也可以只对负责管理 Gemini API 结算的那组用户开启。

1.  在 [admin.google.com/ac/groups](https://admin.google.com/ac/groups)[创建一个群组](https://support.google.com/a/answer/167160)，并添加负责管理 Gemini API 结算的用户。
2.  为该群组开启 **Security** 标签。详情请参阅
    [使用安全群组控制对敏感数据的访问](https://support.google.com/a/answer/9468710)。
3.  在管理控制台中，前往
    [其他 Google 服务](https://admin.google.com/ac/appslist/additional)，
    依次点击 **AI Studio** 和 **服务状态**。
4.  在左侧 **群组** 下，搜索并选择你创建的群组。
5.  勾选 **开启** 复选框。
6.  点击 **保存**。

![](https://www.gstatic.com/cloud-cms/0b387a2e93b19fe4e6bd41475b82d8de.png)

## 管理员与 Workspace 疑难解答

使用 Google Workspace 或 Google Workspace for Education 账号的用户，即使在管理员开启 Google AI Studio 之后，仍可能遇到拦截。大多数拦截源自 Google Cloud 服务设置、IAM 角色或组织政策。

请使用以下检查清单，确认你的组织允许用户打开 AI Studio、创建 Google Cloud 项目并生成 Gemini API 密钥。

### 管理员启用检查清单

1.  **开启 Google AI Studio：** 在管理控制台中，前往 **应用 >
    其他 Google 服务 > AI Studio**，并将用户所属组织单位或群组的**服务状态**设置为
    **开启**。请参阅
    [为用户开启或关闭 Google AI Studio](https://support.google.com/a/answer/15004095)。
2.  **核实年龄标记（Workspace for Education）：** 在管理控制台中确认受影响的用户已被标记为 18 周岁或以上。未满 18 周岁的用户即使服务已开启，也无法访问 AI Studio。请参阅
    [按年龄控制对 Google 服务的访问](https://support.google.com/a/answer/10651918)。
3.  **开启 Google Cloud 与项目创建：** 在管理控制台中，前往
    **应用 > 其他 Google 服务 > Google Cloud Platform**，并将
    **服务状态**设置为 **开启**。仅开启 AI Studio 并不会允许用户创建 Google Cloud 项目或 API 密钥。在 **Cloud Resource Manager API 设置 > 项目创建设置** 下，还要确认已启用
    **允许用户创建项目**。请参阅
    [控制组织中使用 Google Cloud 的人员](https://support.google.com/a/answer/9197205)。
4.  **授予项目创建权限或预先创建项目：** 当 Workspace
    用户在 AI Studio 中创建项目时，Cloud Resource Manager 会将其放在域名的 Google Cloud 组织下。移除了默认域级 **Project Creator** 角色的组织必须选择以下两种方案之一：
    *   在组织级别向用户或安全群组授予 **Project Creator** 角色
        （`roles/resourcemanager.projectCreator`，其中包含
        `resourcemanager.projects.create`）。请参阅
        [管理默认组织角色](https://cloud.google.com/resource-manager/docs/default-access-control)。
    *   保持组织级项目创建受限，改为提供一个项目。为用户创建项目，或在某个文件夹上授予 **Project
        Creator** 角色，以便他们可以在
        [Google Cloud 控制台](https://console.cloud.google.com/projectcreate)中创建项目。
        然后让他们[将其导入 AI Studio](/docs/api-key#import-projects)，
        因为 AI Studio 在创建项目时无法选择父文件夹。

5.  **检查组织政策：** 确认组织政策没有阻止 AI Studio 所需的 API 或服务账号：
    *   `constraints/gcp.restrictServiceUsage`：允许使用 Generative Language
        API（`generativelanguage.googleapis.com`）。请参阅
        [限制服务使用](https://cloud.google.com/organization-policy/restrict-services)。
    *   `constraints/iam.disableServiceAccountCreation`：在 AI
        Studio 中新建的 API 密钥是绑定到 Google Cloud 服务账号的授权密钥。
        阻止创建服务账号会导致用户无法在 AI Studio 中生成新的 API 密钥。

### 常见的项目创建错误

| 现象或错误 | 可能原因 | 解决方法 |
| --- | --- | --- |
| 打开 AI Studio 时提示访问被拒绝，或跳转到年龄验证页面 | 管理控制台中 **AI Studio** 已关闭，或 Google Workspace for Education 账号未被标记为 18 周岁或以上。 | 在 **其他 Google 服务**下开启 **AI Studio**，并确认 Workspace for Education 用户的 18+ 年龄标记。 |
| 项目创建被禁用（`FAILED_PRECONDITION`） | 管理控制台中 **Google Cloud Platform** 已关闭，**Cloud Resource Manager API 设置**下的 **允许用户创建项目** 已被禁用，或尚未接受 Google Cloud 服务条款。 | 在 **其他 Google 服务**下开启 **Google Cloud Platform**，在 **Cloud Resource Manager API 设置 > 项目创建设置** 下启用 **允许用户创建项目**，或登录 [Google Cloud 控制台](https://console.cloud.google.com/)接受服务条款。 |
| 创建项目时提示权限不足（`PERMISSION_DENIED`） | 用户在组织级别缺少 `resourcemanager.projects.create` 权限，或组织政策阻止了项目创建。 | 在组织级别授予 `roles/resourcemanager.projectCreator`，或在 Google Cloud 控制台中创建项目并[将其导入 AI Studio](/docs/api-key#import-projects)。 |
| 已达 Google Cloud 项目配额（`RESOURCE_EXHAUSTED`） | 用户或组织已达到 Google Cloud 项目配额。 | 在 Google Cloud 控制台中删除未使用的项目，[导入现有项目](/docs/api-key#import-projects)，或[申请提高项目配额](https://cloud.google.com/resource-manager/docs/creating-managing-projects#managing_project_quotas)。 |
| 已达 AI Studio 项目数量上限（`PERMISSION_DENIED`，或界面中项目创建被禁用） | 用户已达 AI Studio 的上限：创建 10 个项目或导入 50 个项目。 | 从 AI Studio 中移除未使用的项目，或（如果导入的项目少于 50 个）[导入现有项目](/docs/api-key#import-projects)。 |
| 项目已创建，但 Generative Language API 处于禁用状态 | 用户缺少 `serviceusage.services.enable` 权限，或 `constraints/gcp.restrictServiceUsage` 阻止了 `generativelanguage.googleapis.com`。 | 在组织政策中允许 `generativelanguage.googleapis.com`，并在 Google Cloud 控制台中启用 [Generative Language API](https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com)。 |
| 无法在已导入的项目中创建 API 密钥 | 用户缺少项目级密钥创建 IAM 权限，或 `constraints/iam.disableServiceAccountCreation` 阻止了绑定服务账号的创建。 | 授予[密钥创建权限疑难解答](/docs/api-key#key-permission)中列出的 IAM 权限，并允许在项目上创建服务账号。 |

## 后续步骤

* [AI Studio 所需的 Google Cloud IAM 权限](/docs/troubleshoot-ai-studio#iam-permissions)：查看 AI Studio 各项功能所需的 IAM 权限。
* [使用 Gemini API 密钥](/docs/api-key#project-permission)：排查项目创建与 API 密钥权限问题。
