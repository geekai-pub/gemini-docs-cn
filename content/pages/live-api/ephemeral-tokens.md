---
title: Live 临时令牌
description: 面向客户端应用的短期鉴权：临时令牌的签发流程、配置锁定、连接方式与安全实践。
updated: 2026-12-11
---

临时令牌是用于通过 [WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) 访问 Gemini API 的短期身份验证令牌。当你从用户设备直接连接到 API（即[客户端到服务器](/docs/live-api#implementation-approach)实现）时，它们旨在增强安全性。与标准 API 密钥一样，临时令牌也可能从浏览器或移动应用等客户端应用中被提取。但由于临时令牌会快速过期且可以设置限制，它们能显著降低生产环境中的安全风险。当直接从客户端应用访问 Live API 时，你应使用临时令牌来增强 API 密钥的安全性。


:::note
目前，临时令牌仅与 [Live API](/docs/live-api) 兼容。
:::


## 临时令牌如何工作

以下是临时令牌在高层面的工作方式：

1.  你的客户端（例如 Web 应用）向你的后端进行身份验证。
2.  你的后端向 Gemini API 的置备服务请求一个临时令牌。
3.  Gemini API 签发一个短期令牌。
4.  你的后端将令牌发送给客户端，用于连接 Live API 的 WebSocket 连接。你可以用临时令牌替换你的 API 密钥来完成这一步。
5.  随后客户端就像使用 API 密钥一样使用该令牌。

![](https://www.gstatic.com/cloud-cms/e24bc6220f8251c4ac104a19e823e452.png)

这增强了安全性，因为即使令牌被提取，它的有效期也很短，不像部署在客户端的长期 API 密钥。由于客户端直接把数据发送给 Gemini，这还能改善延迟，并避免你的后端需要代理实时数据。

## 创建临时令牌

下面是一个简化示例，展示如何从 Gemini 获取临时令牌。默认情况下，你有 1 分钟时间使用此请求返回的令牌启动新的 Live API 会话（`newSessionExpireTime`），并有 30 分钟时间通过该连接发送消息（`expireTime`）。


:::tabs

@tab Python

```python
import datetime
from google import genai

now = datetime.datetime.now(tz=datetime.timezone.utc)

client = genai.Client(http_options={"api_version": "v1beta"})

token = client.auth_tokens.create(
    config = {
    'uses': 1, # The ephemeral token can only be used to start a single session
    'expire_time': now + datetime.timedelta(minutes=30), # Default is 30 minutes in the future
    # 'expire_time': '2025-05-17T00:00:00Z',   # Accepts isoformat.
    'new_session_expire_time': now + datetime.timedelta(minutes=1), # Default 1 minute in the future
  }
)

# You'll need to pass the value under token.name back to your client to use it
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const expireTime = new Date(Date.now() + 30 * 60 * 1000).toISOString();

const token = await client.authTokens.create({
    config: {
      uses: 1, // The default
      expireTime: expireTime, // Default is 30 mins
      newSessionExpireTime: new Date(Date.now() + (1 * 60 * 1000)), // Default 1 minute in the future
    },
  });
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/auth_tokens" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "uses": 1,
    "expireTime": "YYYY-MM-DDTHH:MM:SSZ",
    "newSessionExpireTime": "YYYY-MM-DDTHH:MM:SSZ"
  }'
```

:::


`expireTime` 的取值约束、默认值及其他字段规格，请参阅[API 参考](/api-reference/live#ephemeral-auth-tokens)。在 `expireTime` 时间范围内，你需要使用 [`sessionResumption`](/docs/live-api/session-management#session-resumption) 每 10 分钟重新连接通话（即使 `uses: 1`，也可以用同一个令牌完成）。

也可以把临时令牌锁定到一组配置上。这对于进一步增强应用的安全性、并把系统指令保留在服务端可能很有用。


:::tabs

@tab Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

token = client.auth_tokens.create(
    config = {
    'uses': 1,
    'live_connect_constraints': {
        'model': 'gemini-4-live',
        'config': {
            'session_resumption':{},
            'response_modalities':['AUDIO']
        }
    },
    }
)

# You'll need to pass the value under token.name back to your client to use it
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const expireTime = new Date(Date.now() + 30 * 60 * 1000).toISOString();

const token = await client.authTokens.create({
    config: {
        uses: 1, // The default
        expireTime: expireTime,
        liveConnectConstraints: {
            model: 'gemini-4-live',
            config: {
                sessionResumption: {},
                responseModalities: ['AUDIO']
            }
        },
    }
});

// You'll need to pass the value under token.name back to your client to use it
```

@tab REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/auth_tokens" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "uses": 1,
    "expireTime": "YYYY-MM-DDTHH:MM:SSZ",
    "bidiGenerateContentSetup": {
      "model": "models/gemini-4-live",
      "sessionResumption": {},
      "generationConfig": {
        "responseModalities": ["AUDIO"]
      }
    }
  }'
```

:::


​你还可以只锁定部分字段，详情请参阅
[SDK 文档](https://googleapis.github.io/python-genai/genai.html#genai.types.CreateAuthTokenConfig.lock_additional_fields)。

## 使用临时令牌连接 Live API

获得临时令牌后，你可以像使用 API 密钥一样使用它（但请记住，它仅适用于 Live API，而且仅适用于 API 的 `v1beta` 版本）。

只有在部署遵循[客户端到服务器实现](/docs/live-api#implementation-approach)方式的应用时，使用临时令牌才有价值。


:::tabs

@tab JavaScript

```javascript
import { GoogleGenAI, Modality } from '@google/genai';

// Use the token generated in the "Create an ephemeral token" section here
const ai = new GoogleGenAI({
  httpOptions: { apiVersion: "v1beta" },
  apiKey: token.name
});
const model = 'gemini-4-live';
const config = { responseModalities: [Modality.AUDIO] };

async function main() {

  const session = await ai.live.connect({
    model: model,
    config: config,
    callbacks: { ... },
  });

  // Send content...

  session.close();
}

await main();
```

:::


:::note
如果不使用 SDK，请注意临时令牌必须通过 `access_token` 查询参数传递，或者在 HTTP `Authorization` 头中传递，并以 [auth-scheme](https://datatracker.ietf.org/doc/html/rfc7235#section-2.1) `Token` 作为前缀。
:::


[Live API 入门](/docs/live-api)中有更多示例。

## 最佳实践

*   使用 `expire_time` 参数设置较短的过期时长。
*   令牌会过期，届时需要重新发起置备流程。
*   确保你自己的后端具有安全的身份验证。临时令牌的安全性取决于你的后端身份验证方式。
*   通常应避免在后端到 Gemini 的连接中使用临时令牌，因为这条路径通常被认为是安全的。

## 限制

目前临时令牌仅与 [Live API](/docs/live-api) 兼容。

## 下一步

*   阅读 Live API 关于临时令牌的[参考文档](/api-reference/live#ephemeral-auth-tokens)以了解更多信息。
