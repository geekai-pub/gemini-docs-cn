---
title: Google 地图
description: 用 Google 地图为 Gemini 提供地点与地理事实依据：调用方式、引用标注、服务要求、计费与限制。
updated: 2026-12-11
---

Google 地图接地（Grounding with Google Maps）把 Gemini 的生成能力与 Google 地图的地点数据连接起来。当用户问题带有地理语境时，模型会调用地图工具，基于最新的地点、评价、地址、营业时间等信息作答，并在返回内容上附带可点击的来源标注。它覆盖全球超过 2.5 亿个地点，适合本地推荐、行程规划与位置感知型应用。

该工具**默认关闭**，需要在请求的 `tools` 中显式声明。

## 快速开始

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="从这里步行 15 分钟范围内，有哪些值得推荐的意大利餐厅？",
    tools=[{
        "type": "google_maps",
        "latitude": 34.050481,
        "longitude": -118.248526,
    }],
)

for step in interaction.steps:
    if step.type == "model_output":
        for block in step.content:
            if block.type == "text":
                print(block.text)
                for annotation in block.annotations or []:
                    if annotation.type == "place_citation":
                        print(f" - {annotation.name}: {annotation.url}")
```

:::note
需要 2.0.0 以上版本的 GenAI SDK。`latitude` / `longitude` 可选，但用户位置已知时强烈建议传入。
:::

## 工作流程

1. 用户提交带地理语境的查询（例如「附近的咖啡店」「旧金山的博物馆」）。
2. 模型识别地理意图，调用 Google 地图工具。该工具本质上是文本搜索：本地化查询（「near me」）会使用坐标，明确指定地点的查询则基本不受坐标影响。
3. 服务检索相关地点信息，包括评价、照片、地址与营业时间。
4. 检索结果注入模型上下文，生成有据可依的回复。
5. 回复附带 `place_citation` 标注，包含 `name` 与 `url`，供前端展示。

## 适用场景

- **地点细节问答**：基于用户评价回答某地是否有露天座位、停车位、无障碍通道等。
- **本地生活推荐**：按位置与偏好推荐餐厅、商店、景点。
- **行程规划**：对话式旅行助手，按天安排路线与停留点。
- **位置感知体验**：外卖、零售、社交类应用中的「附近」能力。

当「距离近」和「数据新」是关键因素时，这个工具比纯搜索更合适。

## 服务使用要求

每条地图接地结果都会在 `model_output` 的内容块上附带来源标注（`url`、`name`）。展示时你必须遵守：

- 来源必须**紧跟在**它所支撑的生成内容之后，且用户在一次交互内即可看到。
- 为每条来源生成链接预览：按官方指南署名 Google Maps、展示返回的名称、链接到标注中的 `url`。
- 文本署名不得改动 "Google Maps"：不改变大小写、不换行拆开、不翻译成其他语言；可通过 `translate="no"` 阻止浏览器自动翻译。

:::important
这些要求属于服务条款的一部分，而不只是界面建议。忽略来源展示可能违反使用协议。
:::

## 最佳实践

- **传入用户位置**：已知经纬度时始终写入工具配置，以获得最相关的本地结果。
- **告知终端用户**：当工具启用时，应明确告知用户回答使用了 Google 地图数据。
- **按需开启**：只在查询具有明确地理语境时启用，控制成本与延迟。
- **合理组织提示词**：对「某地附近的某类地点」这类结构清晰的查询，效果最佳。

## 计费与配额

| 模型代次 | 计费方式 |
| --- | --- |
| Gemini 3 及更新 | 按模型实际执行的搜索查询计费：每月 5,000 次免费（所有 Gemini 3+ 模型共享），之后 **$14 / 1,000 次查询**。一次提示可能触发多次查询，每次都计费 |
| Gemini 2.5 及更早 | 按「接地提示」计费：**$25 / 1,000 次**，仅当提示成功返回至少一条地图接地结果时收费，内部查询次数不影响价格 |

地图接地的配额通常跟随底层 Gemini 模型的速率限制，详见[价格](/docs/pricing)页面。

## 支持的模型

Gemini 4 系列（Carbon、Argon、Neon、Hydrogen）、Gemini 3.8 Flash、Gemini 3.6 Flash、Gemini 3.5 Flash-Lite、Gemini 3.1 Pro Preview、Gemini 3.1 Flash-Lite、Gemini 3 Flash Preview 与 Gemini 2.5 Flash-Lite 均已支持，模型清单见[全部模型](/docs/models)。

## 与其他工具组合

Google 地图接地可以与 [Google 搜索](/docs/google-search)等内置工具同时启用（Gemini 3.5 Flash 及更新模型支持）；Gemini 4 与 Gemini 3 还支持把内置工具与自定义函数混用。组合规则见[工具组合与函数调用](/docs/tool-combination)。

## 限制

- 目前仅支持英文提示与英文回复。
- 工具并非在所有地区可用，结果质量受定位精度与地图数据完备度影响。
- 工具默认关闭，必须显式启用。
- 检索结果是文本化的地点信息，不提供地图渲染或导航能力。

## 相关页面

:::cards
- [Google 搜索](/docs/google-search) — 通用的联网检索接地。
- [工具概览](/docs/tools) — 所有内置工具一览。
- [工具组合与函数调用](/docs/tool-combination) — 内置工具与自定义函数混用。
- [价格](/docs/pricing) — 查询计费与免费额度。
:::
