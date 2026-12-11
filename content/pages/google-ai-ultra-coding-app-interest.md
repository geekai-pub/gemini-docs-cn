---
title: 连接 Gemini 意向表
description: 让用户用已有的 Google 账户登录并连接其 Google AI Ultra 套餐，从而在你的应用中使用 Gemini。
updated: 2026-12-11
---

让用户用他们已有的 Google 账户登录你的应用，并使用他们已经拥有的 Google AI Ultra 套餐来获得 Gemini 访问权限。当用户使用 Google 登录并连接其套餐后，来自你的应用的 Gemini API 请求会使用该用户的 Google AI Ultra 套餐运行，而不是消耗你的 API 密钥。


:::cards
- [一次登录](/docs/google-ai-ultra-coding-app-interest#how-it-works) — 用户使用自己已有的 Google 账户登录。无需复制或管理 API 密钥。
- [他们的套餐，他们的配额](/docs/google-ai-plans) — Google AI Ultra 订阅者把自己套餐中的 Gemini 配额带入你的应用。
- [用户掌控](#) — 用户可以看到你的应用能访问哪些内容，并可随时从自己的 Google 账户中断开连接。
:::


## 工作原理

1.  用户在你的应用中点击 **使用 Google 登录**。
2.  Google 请求用户批准你的应用在其套餐上访问 Gemini。
3.  你的应用会获得一个限定于 Gemini API 范围的 OAuth 令牌。
4.  你的应用使用该令牌调用 Gemini API。用量计入用户的 Google AI Ultra 套餐，而不是你的 Google Cloud 项目。

## 适合申请的对象

我们首先面向这样的合作伙伴：其用户已经付费订阅 Google AI Ultra，并希望在 Google 产品之外使用它。契合度较高的场景包括：

*   编程智能体、智能体运行框架与终端工具
*   IDE 与编辑器扩展
*   将 Gemini 作为核心功能的桌面与 Web 应用

开源项目与商业应用同样欢迎。如果你为其他开发者构建工具，也请参阅[合作伙伴与库集成](/docs/partner-integration)。

## 登记意向

此功能正处于与少量合作伙伴开展的有限试点阶段。请向我们介绍你的应用，如果合适，我们会主动联系你。

[填写意向表](https://docs.google.com/forms/d/e/1FAIpQLSeOLBOWff3B8xSp7Gjh-uCxCyU5L6QJpo8mHeF7A_jKvKRZRw/viewform)

## 后续流程

我们会审核每一份提交。如果你的应用适合抢先体验计划，我们会通过电子邮件告知后续步骤，包括计划条款与设置指南。

参与抢先体验计划的人员需同意[抢先体验计划规则](/docs/eap#program-rules)。由于名额有限，我们无法回复每一个请求。

## 相关资源

*   [Google AI 套餐](/docs/google-ai-plans)：了解 Google AI Pro 与 Ultra 在 AI Studio 和 Gemini API 中包含的内容。
*   [OAuth 身份验证](/docs/oauth)：在你自己的 Google Cloud 项目中为 Gemini API 设置 OAuth。
*   [Gemini API 抢先体验计划](/docs/eap)：了解抢先体验的运作方式。
