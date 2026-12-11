---
title: Vercel AI SDK
description: 使用 Vercel AI SDK 与 Gemini API 构建市场趋势分析应用的完整教程：联网调研、提取图表数据并生成 PDF 报告。
updated: 2026-12-11
---

[AI SDK by Vercel](https://ai-sdk.dev) 是一个强大的开源库，用于在 TypeScript 中构建 AI 驱动的应用、用户界面和智能体。

本指南将带你构建一个使用 TypeScript 的 Node.js 应用：它通过 AI SDK 经 [Google Generative AI Provider](https://ai-sdk.dev/providers/ai-sdk-providers/google) 连接 Gemini API，并执行自动化的市场趋势分析。最终的应用将：

1. 使用带 Google 搜索的 Gemini 研究当前的市场趋势。
2. 从研究结果中提取结构化数据以生成图表。
3. 将研究内容与图表组合成专业的 HTML 报告，并保存为 PDF。

## 前置条件

要完成本指南，你需要：

- 一个 Gemini API key。你可以在 [Google AI Studio](https://aistudio.google.com/apikey) 中免费创建。
- [Node.js](https://nodejs.org/en/download) 18 或更高版本。
- 一个包管理器，例如 `npm`、`pnpm` 或 `yarn`。


:::note
尽管本指南侧重 Node.js 环境，AI SDK 也完全兼容 [Next.js](https://nextjs.org/) 等基于浏览器的框架。
:::


## 搭建你的应用

首先，为你的项目创建一个新目录并初始化它。


:::tabs

@tab npm

```posix-terminal
mkdir market-trend-app

cd market-trend-app

npm init -y
```

@tab pnpm

```posix-terminal
mkdir market-trend-app

cd market-trend-app

pnpm init
```

@tab yarn

```posix-terminal
mkdir market-trend-app

cd market-trend-app

yarn init -y
```

:::


### 安装依赖

接下来，安装 AI SDK、Google Generative AI provider 以及其他必要的依赖。


:::tabs

@tab npm

```posix-terminal
npm install ai @ai-sdk/google zod

npm install -D @types/node tsx typescript && npx tsc --init
```

为避免 TypeScript 编译器报错，请将生成的 `tsconfig.json` 中的以下行注释掉：

```json
//"verbatimModuleSyntax": true,
```

@tab pnpm

```posix-terminal
pnpm add ai @ai-sdk/google zod

pnpm add -D @types/node tsx typescript
```

@tab yarn

```posix-terminal
yarn add ai @ai-sdk/google zod

yarn add -D @types/node tsx typescript && yarn tsc --init
```

为避免 TypeScript 编译器报错，请将生成的 `tsconfig.json` 中的以下行注释掉：

```json
//"verbatimModuleSyntax": true,
```

:::


**本应用**还会使用第三方包 [Puppeteer](https://pptr.dev/) 和 [Chart.js](https://www.chartjs.org)，用于渲染图表并生成 PDF：


:::tabs

@tab npm

```posix-terminal
npm install puppeteer chart.js

npm install -D @types/chart.js
```

@tab pnpm

```posix-terminal
pnpm add puppeteer chart.js

pnpm add -D @types/chart.js
```

@tab yarn

```posix-terminal
yarn add puppeteer chart.js

yarn add -D @types/chart.js
```

:::


`puppeteer` 包需要运行一个脚本来下载 Chromium 浏览器。你的包管理器可能会请求批准，因此在出现提示时务必同意运行该脚本。

### 配置 API key

将 `GOOGLE_GENERATIVE_AI_API_KEY` 环境变量设为你的 Gemini API key。Google Generative AI Provider 会自动从该环境变量中查找你的 API key。


:::tabs

@tab MacOS/Linux

```posix-terminal
export GOOGLE_GENERATIVE_AI_API_KEY="YOUR_API_KEY_HERE"
```

@tab Powershell

```posix-terminal
setx GOOGLE_GENERATIVE_AI_API_KEY "YOUR_API_KEY_HERE"
```

:::


## 创建你的应用

现在，我们来创建应用的主文件。在项目目录中新建一个名为 `main.ts` 的文件。你将在此文件中逐步构建逻辑。

为了快速验证一切配置正确，将以下代码添加到 `main.ts`。这个基础示例使用 `generateText` 从 Gemini 获取一个简单的响应。

```ts
import { google } from "@ai-sdk/google";
import { generateText } from "ai";

async function main() {
  const { text } = await generateText({
    model: google("gemini-4-hydrogen"),
    prompt: 'What is plant-based milk?',
  });

  console.log(text);
}

main().catch(console.error);
```

在增加更多复杂度之前，先运行这个脚本以验证你的环境配置正确。在终端中运行以下命令：


:::tabs

@tab npm

```posix-terminal
npx tsc && node main.js
```

@tab pnpm

```posix-terminal
pnpm tsx main.ts
```

@tab yarn

```posix-terminal
yarn tsc && node main.js
```

:::


**如果一切配置正确**，你会在控制台看到 Gemini 的响应输出。

## 使用 Google 搜索进行市场调研

为获取最新信息，你可以为 Gemini 启用 [Google 搜索](/docs/google-search)工具。启用该工具后，模型可以搜索网页来回答问题，并会返回其所使用的来源。

将 `main.ts` 的内容替换为以下代码，以执行分析的第一步。

```ts
import { google } from "@ai-sdk/google";
import { generateText } from "ai";

async function main() {
  // Step 1: Search market trends
  const { text: marketTrends, sources } = await generateText({
    model: google("gemini-4-hydrogen"),
    tools: {
      google_search: google.tools.googleSearch({}),
    },
    prompt: `Search the web for market trends for plant-based milk in North America for 2024-2025.
          I need to know the market size, key players and their market share, and primary consumer drivers.
          `,
  });

  console.log("Market trends found:\n", marketTrends);
  // To see the sources, uncomment the following line:
  // console.log("Sources:\n", sources);
}

main().catch(console.error);
```

## 提取图表数据

接下来，我们处理研究文本，以提取适合图表的结构化数据。使用 AI SDK 的 `generateObject` 函数配合 `zod` schema 来定义精确的数据结构。

同时创建一个辅助函数，把该结构化数据转换为 `Chart.js` 能理解的配置。

将以下代码添加到 `main.ts`。注意新增的 import 以及新增的「Step 2」。

```ts
import { google } from "@ai-sdk/google";
import { generateText, generateObject } from "ai";
import { z } from "zod/v4";
import { ChartConfiguration } from "chart.js";

// Helper function to create Chart.js configurations
function createChartConfig({labels, data, label, type, colors,}: {
  labels: string[];
  data: number[];
  label: string;
  type: "bar" | "line";
  colors: string[];
}): ChartConfiguration {
  return {
    type: type,
    data: {
      labels: labels,
      datasets: [
        {
          label: label,
          data: data,
          borderWidth: 1,
          ...(type === "bar" && { backgroundColor: colors }),
          ...(type === "line" && colors.length > 0 && { borderColor: colors[0] }),
        },
      ],
    },
    options: {
      animation: { duration: 0 }, // Disable animations for static PDF rendering
    },
  };
}

async function main() {
  // Step 1: Search market trends
  const { text: marketTrends, sources } = await generateText({
    model: google("gemini-4-hydrogen"),
    tools: {
      google_search: google.tools.googleSearch({}),
    },
    prompt: `Search the web for market trends for plant-based milk in North America for 2024-2025.
          I need to know the market size, key players and their market share, and primary consumer drivers.
          `,
  });

  console.log("Market trends found.");

  // Step 2: Extract chart data
  const { object: chartData } = await generateObject({
    model: google("gemini-4-hydrogen"),
    schema: z.object({
      chartConfigurations: z
        .array(
          z.object({
            type: z.enum(["bar", "line"]).describe('The type of chart to generate. Either "bar" or "line"',),
            labels: z.array(z.string()).describe("A list of chart labels"),
            data: z.array(z.number()).describe("A list of the chart data"),
            label: z.string().describe("A label for the chart"),
            colors: z.array(z.string()).describe('A list of colors to use for the chart, e.g. "rgba(255, 99, 132, 0.8)"',),
          }),
        )
        .describe("A list of chart configurations"),
    }),
    prompt: `Given the following market trends text, come up with a list of 1-3 meaningful bar or line charts
    and generate chart data.

Market Trends:
${marketTrends}
`,
  });

  const chartConfigs = chartData.chartConfigurations.map(createChartConfig);

  console.log("Chart configurations generated.");
}

main().catch(console.error);
```

## 生成最终报告

在最后一步，指示 Gemini 扮演专家级报告撰写者。向它提供市场研究内容、图表配置，以及一组清晰的 HTML 报告构建说明。然后使用 [Puppeteer](https://pptr.dev/) 渲染该 HTML 并保存为 PDF。

将最终的 `puppeteer` import 和「Step 3」添加到你的 `main.ts` 文件中。

```ts
// ... (imports from previous step)
import puppeteer from "puppeteer";

// ... (createChartConfig helper function from previous step)

async function main() {
  // ... (Step 1 and 2 from previous step)

  // Step 3: Generate the final HTML report and save it as a PDF
  const { text: htmlReport } = await generateText({
    model: google("gemini-3.8-flash"),
    prompt: `You are an expert financial analyst and report writer.
    Your task is to generate a comprehensive market analysis report in HTML format.

    **Instructions:**

    1. Write a full HTML document.
    2. Use the provided "Market Trends" text to write the main body of the report. Structure it with clear headings and paragraphs.
    3. Incorporate the provided "Chart Configurations" to visualize the data. For each chart, you MUST create a unique <canvas> element and a corresponding <script> block to render it using Chart.js.
    4. Reference the "Sources" at the end of the report.
    5. Do not include any placeholder data; use only the information provided.
    6. Return only the raw HTML code.

    **Chart Rendering Snippet:**
    Include this script in the head of the HTML: <script src="path/to/chart.js"></script>
    For each chart, use a structure like below, ensuring the canvas 'id' is unique for each chart, and apply the correspinding config:

    ---

      <canvas id="chart1"></canvas>

    <script>
      new Chart(document.getElementById('chart1'), config);
    </script>
    ---
    (For the second chart, use 'chart2' and the corresponding config, and so on.)

    **Data:**

    - Market Trends: ${marketTrends}
    - Chart Configurations: ${JSON.stringify(chartConfigs)}
    - Sources: ${JSON.stringify(sources)}
    `,
  });

  // LLMs may wrap the HTML in a markdown code block, so strip it.
  const finalHtml = htmlReport.replace(/^```html\n/, "").replace(/\n```$/, "");

  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  await page.setContent(finalHtml);
  await page.pdf({ path: "report.pdf", format: "A4" });
  await browser.close();

  console.log("\nReport generated successfully: report.pdf");
}

main().catch(console.error);
```

## 运行你的应用

现在可以运行应用了。在终端中执行以下命令：


:::tabs

@tab npm

```posix-terminal
  npx tsc && node main.js
```

@tab pnpm

```posix-terminal
  pnpm tsx main.ts
```

@tab yarn

```posix-terminal
  yarn tsc && node main.js
```

:::


**脚本执行每一步时**，你都会在终端中看到日志输出。完成后，你的项目目录中会生成一个包含市场分析的 `report.pdf` 文件。

下面展示的是一份示例 PDF 报告的前两页：

![示例 PDF 报告的前两页](https://www.gstatic.com/cloud-cms/de0e149c306983299c3574163c2f9ed3.jpg)

## 更多资源

如需进一步了解使用 Gemini 与 AI SDK 进行构建，请浏览以下资源：

- [AI SDK 文档](https://ai-sdk.dev/docs)
- [AI SDK Google Generative AI 文档](https://ai-sdk.dev/providers/ai-sdk-providers/google)
- [AI SDK cookbook：Gemini 快速入门](https://ai-sdk.dev/cookbook/guides/gemini)
