---
title: 日志与数据共享
description: 了解 Gemini API 日志的存储与保留规则、可共享的数据类型、Google 如何使用你的数据，以及 Gemini API Contributor Tier 的说明。
updated: 2026-12-11
---

本页说明 [Gemini API 日志](/docs/logs-datasets)的存储与管理。这些日志是已启用计费的项目在受支持 Gemini API 调用中产生的、归开发者所有的 API 数据。日志涵盖从用户请求到模型响应的全过程。这些日志仅属于你的 Google Cloud 项目，与仅为[滥用监控](/docs/usage-policies)目的而保留的日志相互独立。

## 可以共享的数据

对于 Interactions API 调用，以及在 2026 年 10 月 26 日或之后创建的项目中的 Generate Content API 调用，日志默认开启。项目所有者，或具备所需 [Cloud Logging IAM 权限](/docs/troubleshoot-ai-studio#iam-permissions)的用户，可以随时在 AI Studio 的[日志](/logs)页面开启或关闭日志记录。日志供你自己使用，你也可以选择将其作为反馈共享给 Google，帮助我们持续改进模型。

在启用日志记录的情况下，你可以选择贡献以下数据用于产品改进与模型训练，从而帮助我们构建对各领域、各场景开发者都持续有价值的 AI 系统：

* **数据集：** 使用 Google AI Studio 的日志页面，从受支持的 Gemini API 调用中挑选你关注的日志（请求、响应、元数据等）；通过纳入数据集的方式贡献，并在创建数据集时可以选择退出。

* **反馈：** 在查看日志时，你可以提供反馈，包括赞/踩评分以及你填写的任何文字评论。


当你与 Google 共享某个数据集时，该数据集中你的日志（包括请求与响应）将按照我们针对"[非付费服务](/docs/terms#data-use-unpaid)"的[条款](https://developers.google.com/terms)处理，这意味着该数据集可能被用于开发和改进 Google 的产品、服务与机器学习技术，包括改进和训练我们的模型。

请勿捐赠来自向欧洲经济区、瑞士或英国用户提供的 API 客户端的数据，也不要捐赠属于个人、敏感或机密性质的数据。


:::note
可选项取决于你所在的地区。
:::


## 我们如何使用你的数据

日志的默认最长保留期为 55 天。超过该期限后，日志会被自动标记为删除。项目的存储保留窗口可以在 AI Studio 中调整，使日志在 7、14、28 或 55 天后自动标记为删除。

可以创建[数据集](/docs/logs-datasets)，把关注的日志保留到设定保留期限之后，用于下游用例，并可选择将其贡献给模型改进。存储在数据集中的日志没有固定的保留期限。

默认情况下，由于日志记录仅在已启用计费的项目中可用，日志中的提示词与响应不会被用于产品改进或开发，这符合我们关于数据使用的[条款](https://developers.google.com/terms)。

如果你选择与 Google 共享日志数据集，这些数据集将被用作真实世界的示范数据，以更好地理解 AI 系统与应用被使用的领域与场景的多样性。这些数据可能用于提升模型质量，并为未来模型与服务的训练与评估提供依据。这些数据将按照我们针对[非付费服务](/docs/terms#data-use-unpaid)的数据使用条款处理。

因此，人工审核员可能阅读、标注并处理你共享的 API 输入与输出。在数据被用于模型改进之前，Google 会在该流程中采取措施保护用户隐私，包括在审核员查看或标注之前，将这些数据与你的 Google 账号、API key 以及 Cloud 项目解除关联。

## 数据权限

选择贡献 API 数据，即表示你确认自己拥有必要的权限，允许 Google 按本文档所述处理和使用这些数据。**请勿贡献包含通过付费服务获得的敏感、机密或专有信息的日志**。根据 API 条款中"[提交内容](https://developers.google.com/terms#b_submission_of_content)"一节你授予 Google 的许可，在适用法律要求的范围内，也同样涵盖你提交给服务的任何内容（例如提示词，包括相关的系统指令、缓存内容，以及图像、视频或文档等文件）以及任何生成的响应。

## 数据共享与反馈

通过选择以示例形式共享你的数据，你可以帮助我们推进 AI 研究、Gemini API 与 Google AI Studio 的前沿，使我们能够在各种场景中持续改进模型，并构建对各领域、各场景开发者都持续有价值的 AI 系统。

### Gemini API Contributor Tier


:::note
**新功能：** Gemini API Contributor Tier 以仅限邀请的私密预览形式提供。符合条件的用户会收到邮件邀请，并在 AI Studio 中看到提示。
:::


**Gemini Contributor Tier** 允许开发者以允许 Google 使用这些模型的数据来提供、改进和开发 Google 产品与服务及机器学习技术为交换，获得部分模型的 token 费用折扣。

开发者可获得部分模型最高 50% 的 token 费用折扣，同时保持与[标准 API](/docs/optimization) 相同的实时性能。支持以下模型：

| 模型 | Contributor Tier |
| --- | :---: |
| [Gemini 4 Argon](/docs/pricing#gemini-4-argon) | ✔️ |
| [Gemini 4 Hydrogen](/docs/pricing#gemini-4-hydrogen) | ✔️ |

**数据使用：**

*   为项目启用 Contributor Tier 后，你项目中参与模型使用所产生的数据将按照我们针对"[非付费服务](/docs/terms#unpaid-services)"的条款使用。由于你的数据将被用于改进 Google 产品与机器学习技术，请勿提交敏感或个人信息。
