---
title: 生成内容
description: 生成内容：`POST /v1beta/models/{model}:generateContent` 的参数、请求体与响应字段中文速查。
updated: 2026-12-11
---

本页对应「生成内容」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；字段名与类型保持原样，接入时以实际 API 返回为准。

## 端点

| 项目 | 值 |
| --- | --- |
| HTTP 方法 | `POST` |
| 完整地址 | `https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent` |
| 路径 | `/v1beta/models/{model}:generateContent` |

## 请求参数

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |

## 请求体

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `model` | `string` | 是 | 模型代码 |
| `contents` | `Content / array` | 是 | 内容列表 |
| `systemInstruction` | `Content` | 否 | 系统指令 |
| `tools` | `Tool / array` | 否 | 工具列表 |
| `toolConfig` | `ToolConfig` | 否 | 工具配置 |
| `safetySettings` | `SafetySetting / array` | 否 | 安全设置 |
| `generationConfig` | `GenerationConfig` | 否 | 生成配置 |
| `cachedContent` | `string` | 否 | 缓存内容 |
| `serviceTier` | `ServiceTier` | 否 | — |
| `store` | `boolean` | 否 | 是否存储 |
| `continuationToken` | `string` | 否 | — |
| `labels` | `object` | 否 | 标签 |
| `cacheControl` | `RequestCacheControl` | 否 | — |

## 响应

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `candidates` | `Candidate / array` | 否 | — |
| `promptFeedback` | `PromptFeedback` | 否 | — |
| `usageMetadata` | `UsageMetadata` | 否 | 用量元数据 |
| `modelVersion` | `string` | 否 | — |
| `responseId` | `string` | 否 | — |
| `modelStatus` | `ModelStatus` | 否 | — |

### 响应结构示例

```json
{
    "candidates": [
      {
        "content": {
          "parts": [
            {
              "text": "Maya found the backpack at a flea market, faded blue with a silver zipper that hummed when she touched it. That night she reached inside for a pencil and pulled out a lantern, then a map of a city that didn't exist, then a note in her own handwriting: \"Don't forget to bring it back.\"\n\nThe next morning, the backpack was a little heavier, and the zipper hummed a tune she almost recognized..."
            }
          ],
          "role": "model"
        },
        "finishReason": "STOP",
        "index": 0
      }
    ],
    "modelVersion": "gemini-3.8-flash",
    "responseId": "7xH5aO2bKoGqz7IPv9fx-AQ",
    "usageMetadata": {
      "candidatesTokenCount": 96,
      "promptTokenCount": 8,
      "promptTokensDetails": [
        {
          "modality": "TEXT",
          "tokenCount": 8
        }
      ],
      "thoughtsTokenCount": 412,
      "totalTokenCount": 516
    }
  }
```

## 数据模型

### Candidate

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `index` | `integer` | 否 | 序号 |
| `content` | `Content` | 否 | 内容 |
| `finishReason` | `string enum` | 否 | — |
| `finishMessage` | `string` | 否 | — |
| `safetyRatings` | `SafetyRating / array` | 否 | — |
| `citationMetadata` | `CitationMetadata` | 否 | — |
| `tokenCount` | `integer` | 否 | token 数量 |
| `groundingAttributions` | `GroundingAttribution array` | 否 | — |
| `groundingMetadata` | `GroundingMetadata` | 否 | — |
| `avgLogprobs` | `number` | 否 | — |
| `logprobsResult` | `LogprobsResult` | 否 | — |
| `urlContextMetadata` | `UrlContextMetadata` | 否 | — |
| `continuationToken` | `string` | 否 | — |

### CitationMetadata

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `citationSources` | `CitationSource array` | 否 | — |

### ModalityTokenCount

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `modality` | `GenerativeLanguageModality` | 否 | — |
| `tokenCount` | `integer` | 否 | token 数量 |

### SafetyRating

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | `HarmCategory` | 是 | — |
| `probability` | `string enum` | 是 | — |
| `blocked` | `boolean` | 否 | — |

### SafetySetting

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | `HarmCategory` | 是 | — |
| `threshold` | `string enum` | 是 | 阈值 |

### Content

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `parts` | `Part array` | 否 | 内容分片 |
| `role` | `string` | 否 | 角色 |

### Schema

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | `Type` | 是 | 类型 |
| `format` | `string` | 否 | — |
| `title` | `string` | 否 | — |
| `description` | `string` | 否 | 说明 |
| `nullable` | `boolean` | 否 | — |
| `enum` | `string array` | 否 | — |
| `items` | `Schema` | 否 | — |
| `maxItems` | `string` | 否 | — |
| `minItems` | `string` | 否 | — |
| `properties` | `object` | 否 | — |
| `required` | `string array` | 否 | — |
| `minProperties` | `string` | 否 | — |
| `maxProperties` | `string` | 否 | — |
| `minimum` | `number` | 否 | — |
| `maximum` | `number` | 否 | — |
| `minLength` | `string` | 否 | — |
| `maxLength` | `string` | 否 | — |
| `pattern` | `string` | 否 | — |
| `example` | `object` | 否 | — |
| `anyOf` | `Schema / array` | 否 | — |
| `propertyOrdering` | `string array` | 否 | — |
| `default` | `object` | 否 | — |

### Tool

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `functionDeclarations` | `FunctionDeclaration array` | 否 | — |
| `googleSearchRetrieval` | `GoogleSearchRetrieval` | 否 | — |
| `codeExecution` | `CodeExecution` | 否 | — |
| `googleSearch` | `GoogleSearch` | 否 | — |
| `computerUse` | `ComputerUse` | 否 | — |
| `urlContext` | `UrlContext` | 否 | — |
| `fileSearch` | `FileSearch` | 否 | — |
| `mcpServers` | `McpServer array` | 否 | — |
| `googleMaps` | `GoogleMaps` | 否 | — |

## 相关页面

- [API 参考首页](/api-reference/) — 全部服务与方法的入口。
- [生成内容](/api-reference/generate-content) — 本页所属服务的方法与数据模型。
