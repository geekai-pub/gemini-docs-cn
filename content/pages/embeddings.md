---
title: 嵌入
description: 了解如何使用 Gemini 嵌入模型为文本、图像、视频、音频与文档生成嵌入，并掌握任务类型、输出维度、多模态支持与迁移要点。
updated: 2026-12-11
---

Gemini API 提供嵌入模型，可为文本、图像、视频及其他内容生成嵌入。生成的嵌入随后可用于语义搜索、分类和聚类等任务，相比基于关键词的方法，能够提供更准确、更具上下文感知的结果。

最新模型 `gemini-embedding-2` 是 Gemini API 中首个多模态嵌入模型。它将文本、图像、视频、音频和文档映射到统一的嵌入空间，从而支持跨 100 多种语言的跨模态搜索、分类和聚类。请参阅[多模态嵌入部分](/docs/embeddings#multimodal)了解更多信息。对于纯文本用例，`gemini-embedding-001` 仍然可用。

构建检索增强生成（RAG）系统是 AI 产品的常见用例。嵌入在显著增强模型输出方面发挥着关键作用，可提升事实准确性、连贯性和上下文丰富度。如果你更愿意使用托管式 RAG 解决方案，我们构建了 [File Search](/docs/file-search) 工具，它使 RAG 的实施更易于管理且更具成本效益。

## 生成嵌入  

使用 `embedContent` 方法生成文本嵌入：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

result = client.models.embed_content(
        model="gemini-embedding-2",
        contents="What is the meaning of life?"
)

print(result.embeddings)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

async function main() {

    const ai = new GoogleGenAI({});

    const response = await ai.models.embedContent({
        model: 'gemini-embedding-2',
        contents: 'What is the meaning of life?',
    });

    console.log(response.embeddings);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.EmbedContentResponse;

Client client = new Client();

EmbedContentResponse response =
    client.models.embedContent("gemini-embedding-2", "What is the meaning of life?", null);

System.out.println(response.embeddings().orElse(null));
```

@tab Go

```go
package main

import (
    "context"
    "encoding/json"
    "fmt"
    "log"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    contents := []*genai.Content{
        genai.NewContentFromText("What is the meaning of life?", genai.RoleUser),
    }
    result, err := client.Models.EmbedContent(ctx,
        "gemini-embedding-2",
        contents,
        nil,
    )
    if err != nil {
        log.Fatal(err)
    }

    embeddings, err := json.MarshalIndent(result.Embeddings, "", " ")
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(string(embeddings))
}
```

@tab REST

```shell
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-2:embedContent" \
    -H "Content-Type: application/json" \
    -H "x-goog-api-key: ${GEMINI_API_KEY}" \
    -d '{
        "model": "models/gemini-embedding-2",
        "content": {
        "parts": [{
            "text": "What is the meaning of life?"
        }]
        }
    }'
```

:::


:::note
虽然 `gemini-embedding-001` 可以为字符串列表生成各自的嵌入，但 Gemini Embedding 2 会为多个输入生成单个聚合嵌入。你可以在[嵌入聚合](/docs/embeddings#embedding-aggregation)中找到更多信息；如果你希望一次生成多个嵌入，也可以使用 [Batch API](/docs/batch-api#batch-embedding)。
:::


## 指定任务类型以提升性能  

你可以将嵌入用于从分类到文档搜索的广泛任务。指定正确的任务类型有助于针对预期的关系优化嵌入，从而最大限度地提高准确性和效率。

### Embeddings 2 的任务类型  

对于 `gemini-embedding-2` 的纯文本任务，我们强烈建议在提示词中添加任务指令。这可以通过使用正确的任务前缀格式化查询和文档来实现。

在生成[基于多模态输入的单个嵌入](/docs/embeddings#embedding-aggregation)时，我们通常不建议为输入的文本部分添加任务指令前缀。在某些情况下它能提升性能，但在另一些情况下则会降低性能。

下表展示了使用 `gemini-embedding-2` 模型为对称和非对称用例格式化查询与文档的示例。

**检索用例（非对称格式）**

在非对称用例中，为查询添加任务前缀，并对你希望嵌入和检索的内容应用文档结构。


| 用例 | 查询结构 | 文档结构 |
| --- | --- | --- |
| 搜索查询 | `task: search result ／ query: {content}` | `title: {title} ／ text: {content}` 如果没有标题，请使用 `title: none`。 |
| 问答 | `task: question answering ／ query: {content}` | `title: {title} ／ text: {content}` |
| 事实核查 | `task: fact checking ／ query: {content}` | `title: {title} ／ text: {content}` |
| 代码检索 | `task: code retrieval ／ query: {content}` | `title: {title} ／ text: {content}` |


**示例用法**


:::tabs

@tab Python

```python
def prepare_query(query):
    return f"task: search result | query: {query}"

def prepare_document(content, title=None):
    if title is None:
        title = "none"
    return f"title: {title} | text: {content}"
```

@tab Java

```java
// Generate embedding for a task's query. Use your correct task here:
String query = "What is the capital of France?";
String formattedQuery = "task: search result | query: " + query;

// Generate embedding for document of an asymmetric retrieval task:
String title = "France";
String content = "Paris is the capital and most populous city of France.";
String formattedDocument = "title: " + (title != null ? title : "none") + " | text: " + content;
```

:::


**单输入用例（对称格式）**

在对称用例中，对于同一任务，查询和文档使用相同的格式。


| 用例 | 输入结构 |
| --- | --- |
| 分类 | `task: classification ／ query: {content}` |
| 聚类 | `task: clustering ／ query: {content}` |
| 语义相似度 | `task: sentence similarity ／ query: {content}` 不要将其用于搜索或检索。此格式适用于语义文本相似度。 |


**示例用法**


:::tabs

@tab Python

```python
def prepare_query_and_document(content):
    return f'task: classification | query: {content}'
```

@tab Java

```java
// Generate embedding for query & document of your task.
String content = "This movie was fantastic!";
String formattedContent = "task: classification | query: " + content;
```

:::


任务的一致性很重要。例如，如果文档使用 `f'task: classification | query: {content}'` 进行嵌入，那么查询也应按照此任务格式进行嵌入。

### Embeddings 1 的任务类型  

对于 `gemini-embedding-001`，你可以在 `embedContent` 方法中指定 `task_type`。支持的任务类型的完整列表，请参阅[支持的任务类型](/docs/embeddings#supported-task-types)表格。


:::note
你不能对 `gemini-embedding-2` 模型使用 `task_type` 字段。请改为将任务作为指令包含在提示词中，详见[上一节](/docs/embeddings#task-types-embeddings-2)。
:::


以下示例展示了如何使用 `SEMANTIC_SIMILARITY` 检查不同文本串在含义上的相似程度。


:::tabs

@tab Python

```python
from google import genai
from google.genai import types
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

client = genai.Client()

texts = [
    "What is the meaning of life?",
    "What is the purpose of existence?",
    "How do I bake a cake?",
]

result = client.models.embed_content(
    model="gemini-embedding-001",
    contents=texts,
    config=types.EmbedContentConfig(task_type="SEMANTIC_SIMILARITY")
)

df = pd.DataFrame(
    cosine_similarity([e.values for e in result.embeddings]),
    index=texts,
    columns=texts,
)

print(df)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
// npm i compute-cosine-similarity
import * as cosineSimilarity from "compute-cosine-similarity";

async function main() {
    const ai = new GoogleGenAI({});

    const texts = [
        "What is the meaning of life?",
        "What is the purpose of existence?",
        "How do I bake a cake?",
    ];

    const response = await ai.models.embedContent({
        model: 'gemini-embedding-001',
        contents: texts,
        config: { taskType: 'SEMANTIC_SIMILARITY' },
    });

    const embeddings = response.embeddings?.map(e => e.values || []) || [];

    for (let i = 0; i < texts.length; i++) {
        for (let j = i + 1; j < texts.length; j++) {
            const text1 = texts[i];
            const text2 = texts[j];
            const similarity = cosineSimilarity(embeddings[i], embeddings[j]);
            console.log(`Similarity between '${text1}' and '${text2}': ${similarity.toFixed(4)}`);
        }
    }
}

await main();
```

@tab Java

```java
import java.util.Arrays;
import com.google.genai.Client;
import com.google.genai.types.ContentEmbedding;
import com.google.genai.types.EmbedContentConfig;
import com.google.genai.types.EmbedContentResponse;
import java.util.List;

Client client = new Client();

List<String> texts =
    Arrays.asList(
        "What is the meaning of life?",
        "What is the purpose of existence?",
        "How do I bake a cake?");

EmbedContentConfig config =
    EmbedContentConfig.builder().taskType("SEMANTIC_SIMILARITY").build();

EmbedContentResponse response =
    client.models.embedContent("gemini-embedding-001", texts, config);

List<ContentEmbedding> embeddings = response.embeddings().get();

for (int i = 0; i < texts.size(); i++) {
  for (int j = i + 1; j < texts.size(); j++) {
    List<Float> v1 = embeddings.get(i).values().get();
    List<Float> v2 = embeddings.get(j).values().get();
    double dotProduct = 0.0;
    double normA = 0.0;
    double normB = 0.0;
    for (int k = 0; k < v1.size(); k++) {
      dotProduct += v1.get(k) * v2.get(k);
      normA += v1.get(k) * v1.get(k);
      normB += v2.get(k) * v2.get(k);
    }
    double similarity = dotProduct / (Math.sqrt(normA) * Math.sqrt(normB));
    System.out.printf(
        "Similarity between '%s' and '%s': %.4f%n", texts.get(i), texts.get(j), similarity);
  }
}
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "math"

    "google.golang.org/genai"
)

// cosineSimilarity calculates the similarity between two vectors.
func cosineSimilarity(a, b []float32) (float64, error) {
    if len(a) != len(b) {
        return 0, fmt.Errorf("vectors must have the same length")
    }

    var dotProduct, aMagnitude, bMagnitude float64
    for i := 0; i < len(a); i++ {
        dotProduct += float64(a[i] * b[i])
        aMagnitude += float64(a[i] * a[i])
        bMagnitude += float64(b[i] * b[i])
    }

    if aMagnitude == 0 || bMagnitude == 0 {
        return 0, nil
    }

    return dotProduct / (math.Sqrt(aMagnitude) * math.Sqrt(bMagnitude)), nil
}

func main() {
    ctx := context.Background()
    client, _ := genai.NewClient(ctx, nil)
    defer client.Close()

    texts := []string{
        "What is the meaning of life?",
        "What is the purpose of existence?",
        "How do I bake a cake?",
    }

    var contents []*genai.Content
    for _, text := range texts {
        contents = append(contents, genai.NewContentFromText(text, genai.RoleUser))
    }

    result, _ := client.Models.EmbedContent(ctx,
        "gemini-embedding-001",
        contents,
        &genai.EmbedContentRequest{TaskType: genai.TaskTypeSemanticSimilarity},
    )

    embeddings := result.Embeddings

    for i := 0; i < len(texts); i++ {
        for j := i + 1; j < len(texts); j++ {
            similarity, _ := cosineSimilarity(embeddings[i].Values, embeddings[j].Values)
            fmt.Printf("Similarity between '%s' and '%s': %.4f\n", texts[i], texts[j], similarity)
        }
    }
}
```

@tab REST

```shell
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent" \
    -H "Content-Type: application/json" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -d '{
    "taskType": "SEMANTIC_SIMILARITY",
    "content": {
        "parts": [
        {
            "text": "What is the meaning of life?"
        },
        {
            "text": "How much wood would a woodchuck chuck?"
        },
        {
            "text": "How does the brain work?"
        }
        ]
    }
    }'
```

:::


运行这些代码片段后，将显示各段文本之间的相似程度。


:::note
余弦相似度是一种良好的距离度量，因为它关注方向而非大小，能更准确地反映概念上的接近程度。取值范围从 -1（相反）到 1（最大相似度）。
:::


#### 支持的任务类型  

`gemini-embedding-001` 支持的任务类型：


| **SEMANTIC_SIMILARITY** | 针对评估文本相似度优化的嵌入。 | 推荐系统、重复内容检测 |
| --- | --- | --- |
| **CLASSIFICATION** | 针对按预设标签对文本进行分类优化的嵌入。 | 情感分析、垃圾内容检测 |
| **CLUSTERING** | 针对根据相似度对文本进行聚类优化的嵌入。 | 文档组织、市场调研、异常检测 |
| **RETRIEVAL_DOCUMENT** | 针对文档搜索优化的嵌入。 | 为搜索索引文章、书籍或网页。 |
| **RETRIEVAL_QUERY** | 针对通用搜索查询优化的嵌入。查询使用 `RETRIEVAL_QUERY`；待检索的文档使用 `RETRIEVAL_DOCUMENT`。 | 自定义搜索 |
| **CODE_RETRIEVAL_QUERY** | 针对基于自然语言查询检索代码块优化的嵌入。查询使用 `CODE_RETRIEVAL_QUERY`；待检索的代码块使用 `RETRIEVAL_DOCUMENT`。 | 代码建议与搜索 |
| **QUESTION_ANSWERING** | 针对问答系统中的问题优化的嵌入，用于查找能回答该问题的文档。问题使用 `QUESTION_ANSWERING`；待检索的文档使用 `RETRIEVAL_DOCUMENT`。 | 聊天框 |
| **FACT_VERIFICATION** | 针对需要验证的陈述优化的嵌入，用于检索包含支持或反驳该陈述的证据的文档。目标文本使用 `FACT_VERIFICATION`；待检索的文档使用 `RETRIEVAL_DOCUMENT`。 | 自动化事实核查系统 |

## 控制嵌入大小  

`gemini-embedding-001` 和 `gemini-embedding-2` 均使用 Matryoshka 表示学习（MRL）技术训练，该技术让模型学习高维嵌入，而这些嵌入的初始片段（或前缀）也是同一数据的有用且更简单的版本。

使用 `output_dimensionality` 参数控制输出嵌入向量的大小。选择较小的输出维度可以节省存储空间并提高下游应用的计算效率，同时质量损失很小。默认情况下，两个模型都输出 3072 维嵌入，但你可以将其截断为更小的尺寸而不会损失质量，以节省存储空间。我们建议使用 768、1536 或 3072 的输出维度。


:::tabs

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()

result = client.models.embed_content(
    model="gemini-embedding-2",
    contents="What is the meaning of life?",
    config=types.EmbedContentConfig(output_dimensionality=768)
)

[embedding_obj] = result.embeddings
embedding_length = len(embedding_obj.values)

print(f"Length of embedding: {embedding_length}")
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

async function main() {
    const ai = new GoogleGenAI({});

    const response = await ai.models.embedContent({
        model: 'gemini-embedding-2',
        contents: 'What is the meaning of life?',
        config: { outputDimensionality: 768 },
    });

    const embeddingLength = response.embeddings?.[0]?.values?.length || 0;
    console.log(`Length of embedding: ${embeddingLength}`);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.ContentEmbedding;
import com.google.genai.types.EmbedContentConfig;
import com.google.genai.types.EmbedContentResponse;

Client client = new Client();

EmbedContentConfig config =
    EmbedContentConfig.builder().outputDimensionality(768).build();

EmbedContentResponse response =
    client.models.embedContent("gemini-embedding-2", "What is the meaning of life?", config);

ContentEmbedding embeddingObj = response.embeddings().get().get(0);
int embeddingLength = embeddingObj.values().get().size();

System.out.println("Length of embedding: " + embeddingLength);
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    // The client uses Application Default Credentials.
    // Authenticate with 'gcloud auth application-default login'.
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }
    defer client.Close()

    contents := []*genai.Content{
        genai.NewContentFromText("What is the meaning of life?", genai.RoleUser),
    }

    result, err := client.Models.EmbedContent(ctx,
        "gemini-embedding-2",
        contents,
        &genai.EmbedContentRequest{OutputDimensionality: 768},
    )
    if err != nil {
        log.Fatal(err)
    }

    embedding := result.Embeddings[0]
    embeddingLength := len(embedding.Values)
    fmt.Printf("Length of embedding: %d\n", embeddingLength)
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-2:embedContent" \
    -H 'Content-Type: application/json' \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -d '{
        "content": {"parts":[{ "text": "What is the meaning of life?"}]},
        "output_dimensionality": 768
    }'
```

:::


代码片段的示例输出：

```none
Length of embedding: 768
```

## 确保较小维度的质量  


:::note
`gemini-embedding-2` 为非默认维度引入了自动重新归一化。
:::


默认的 3072 维嵌入始终是归一化的，Gemini Embedding 2 还会自动归一化截断后的维度（例如 768、1536）。这可确保通过向量方向而非大小来计算语义相似度，开箱即用即可获得更准确的结果。

**旧版模型**：如果你使用的是 `gemini-embedding-001`，则必须按如下方式手动归一化非 3072 维的维度：


:::tabs

@tab Python

```python
import numpy as np
from numpy.linalg import norm

embedding_values_np = np.array(embedding_obj.values)
normed_embedding = embedding_values_np / np.linalg.norm(embedding_values_np)

print(f"Normed embedding length: {len(normed_embedding)}")
print(f"Norm of normed embedding: {np.linalg.norm(normed_embedding):.6f}") # Should be very close to 1
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.ContentEmbedding;
import com.google.genai.types.EmbedContentConfig;
import com.google.genai.types.EmbedContentResponse;
import java.util.ArrayList;
import java.util.List;

Client client = new Client();

EmbedContentConfig config =
    EmbedContentConfig.builder().outputDimensionality(768).build();

EmbedContentResponse response =
    client.models.embedContent("gemini-embedding-2", "What is the meaning of life?", config);

ContentEmbedding embeddingObj = response.embeddings().get().get(0);
List<Float> values = embeddingObj.values().get();

double norm = 0.0;
for (float v : values) {
  norm += v * v;
}
norm = Math.sqrt(norm);

List<Double> normedEmbedding = new ArrayList<>();
double newNorm = 0.0;
for (float v : values) {
  double normedVal = v / norm;
  normedEmbedding.add(normedVal);
  newNorm += normedVal * normedVal;
}
newNorm = Math.sqrt(newNorm);

System.out.println("Normed embedding length: " + normedEmbedding.size());
System.out.printf("Norm of normed embedding: %.6f%n", newNorm); // Should be very close to 1
```

:::


此代码片段的示例输出：

```none
Normed embedding length: 768
Norm of normed embedding: 1.000000
```

下表显示了不同维度下的 MTEB 分数（MTEB 是常用的嵌入基准）。值得注意的是，结果表明性能并非严格与嵌入维度的大小挂钩，较低维度也能获得与较高维度相当的成绩。


| 2048 | 68.16 |
| --- | --- |
| 1536 | 68.17 |
| 768 | 67.99 |
| 512 | 67.55 |
| 256 | 66.19 |
| 128 | 63.31 |

## 多模态嵌入  

`gemini-embedding-2` 模型支持多模态输入，允许你在嵌入文本的同时嵌入图像、视频、音频和文档内容。所有模态都被映射到同一个嵌入空间，从而支持跨模态搜索和比较。

### 支持的模态与限制  

总体最大输入 token 限制为 8192 个 token。


| **文本** | 最多支持 8,192 个 token。 |
| --- | --- |
| **图像** | 每次请求最多 6 张图像。支持的格式：PNG、JPEG。 |
| **音频** | 最长 180 秒。支持的格式：MP3、WAV。 |
| **视频** | 最长 120 秒。支持的格式：MP4、MOV。支持的编解码器：H264、H265、AV1、VP9。系统对每个视频最多处理 32 帧：短视频（≤32 秒）按 1 fps 采样，较长的视频则均匀采样至 32 帧。视频文件中的音轨不会被处理。 |
| **文档（PDF）** | 每次请求最多 1 个文件，最多 6 页。 |


### 嵌入图像  

以下示例展示了如何使用 `gemini-embedding-2` 嵌入图像。

图像可以作为内联数据提供，也可以通过 [Files API](/docs/files) 以上传文件的形式提供。


:::tabs

@tab Python

```python
from google import genai
from google.genai import types

with open('example.png', 'rb') as f:
    image_bytes = f.read()

client = genai.Client()

result = client.models.embed_content(
    model='gemini-embedding-2',
    contents=[
        types.Part.from_bytes(
            data=image_bytes,
            mime_type='image/png',
        ),
    ]
)

print(result.embeddings)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
    const ai = new GoogleGenAI({});

    const imgBase64 = fs.readFileSync("example.png", { encoding: "base64" });

    const response = await ai.models.embedContent({
        model: 'gemini-embedding-2',
        contents: [{
            inlineData: {
                mimeType: 'image/png',
                data: imgBase64,
            },
        }],
    });

    console.log(response.embeddings);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.Content;
import com.google.genai.types.EmbedContentResponse;
import com.google.genai.types.Part;
import java.nio.file.Files;
import java.nio.file.Paths;

Client client = new Client();

byte[] imageBytes = Files.readAllBytes(Paths.get("example.png"));

Content content = Content.fromParts(Part.fromBytes(imageBytes, "image/png"));

EmbedContentResponse response =
    client.models.embedContent("gemini-embedding-2", content, null);

System.out.println(response.embeddings().orElse(null));
```

@tab REST

```sh
IMG_PATH="/path/to/your/image.png"
IMG_BASE64=$(base64 -w0 "${IMG_PATH}")

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-2:embedContent" \
    -H "Content-Type: application/json" \
    -H "x-goog-api-key: ${GEMINI_API_KEY}" \
    -d '{
        "content": {
            "parts": [{
                "inline_data": {
                    "mime_type": "image/png",
                    "data": "'"${IMG_BASE64}"'"
                }
            }]
        }
    }'
```

:::


### 嵌入聚合  

处理多模态内容时，输入的组织方式会影响嵌入输出：

* **多个部分（聚合）：**将多个输入直接添加到 `contents` 参数中，会为所有输入生成一个聚合嵌入。

* **多个 `Content` 对象（分离）：**将每个输入包装在 `Content` 对象中并传入 `contents` 参数，会为每个条目返回单独的嵌入。

* **帖子级表示：**对于社交媒体帖子等包含多个媒体项的复杂对象，我们建议将单独的嵌入聚合（例如取平均）以创建连贯的帖子级表示。


以下示例展示了如何为文本和图像输入创建单个聚合嵌入。只需将多个输入添加到 `contents` 参数即可：


:::tabs

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()

with open('dog.png', 'rb') as f:
    image_bytes = f.read()

result = client.models.embed_content(
    model='gemini-embedding-2',
    contents=[
        "An image of a dog",
        types.Part.from_bytes(
            data=image_bytes,
            mime_type='image/png',
        ),
    ]
)

for embedding in result.embeddings:
    print(embedding.values)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
    const ai = new GoogleGenAI({});

    const imgBase64 = fs.readFileSync("dog.png", { encoding: "base64" });

    const response = await ai.models.embedContent({
        model: 'gemini-embedding-2',
        contents: [
            'An image of a dog',
            {
                inlineData: {
                    mimeType: 'image/png',
                    data: imgBase64,
                },
            },
        ],
    });

    // This produces one embedding
    for (const embedding of response.embeddings || []) {
        console.log(embedding.values);
    }
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.Content;
import com.google.genai.types.ContentEmbedding;
import com.google.genai.types.EmbedContentResponse;
import com.google.genai.types.Part;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Collections;

Client client = new Client();

byte[] imageBytes = Files.readAllBytes(Paths.get("dog.png"));

Content content =
    Content.fromParts(
        Part.fromText("An image of a dog"),
        Part.fromBytes(imageBytes, "image/png"));

EmbedContentResponse response =
    client.models.embedContent("gemini-embedding-2", content, null);

// This produces one embedding
for (ContentEmbedding embedding : response.embeddings().orElse(Collections.emptyList())) {
  System.out.println(embedding.values().orElse(Collections.emptyList()));
}
```

@tab REST

```sh
IMG_PATH="/path/to/your/dog.png"
IMG_BASE64=$(base64 -w0 "${IMG_PATH}")

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-2:embedContent" \
    -H "Content-Type: application/json" \
    -H "x-goog-api-key: ${GEMINI_API_KEY}" \
    -d '{
        "content": {
            "parts": [
                {"text": "An image of a dog"},
                {
                    "inline_data": {
                        "mime_type": "image/png",
                        "data": "'"${IMG_BASE64}"'"
                    }
                }
            ]
        }
    }'
```

:::


:::note
多模态输入的文本部分不应包含任务类型信息。
:::


另一方面，如果你在 `contents` 参数中使用 `Content` 对象，则会返回单独的嵌入。此示例在一次嵌入调用中创建多个嵌入：


:::tabs

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()

with open('dog.png', 'rb') as f:
    image_bytes = f.read()

result = client.models.embed_content(
    model="gemini-embedding-2",
    contents=[
        types.Content(parts=[types.Part.from_text(text="task: classification | query: An image of a dog")]),
        types.Content(
            parts=[
                types.Part.from_bytes(
                    data=image_bytes,
                    mime_type="image/png",
                ),
            ]
        ),
    ],
)

for embedding in result.embeddings:
    print(embedding.values)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
    const ai = new GoogleGenAI({});

    const imgBase64 = fs.readFileSync("dog.png", { encoding: "base64" });

    const response = await ai.models.embedContent({
        model: 'gemini-embedding-2',
        contents: [
            { parts: [{ text: 'task: classification | query: An image of a dog' }] },
            {
                parts: [{
                    inlineData: {
                        mimeType: 'image/png',
                        data: imgBase64,
                    },
                }],
            },
        ],
    });

    // This produces two embeddings
    for (const embedding of response.embeddings || []) {
        console.log(embedding.values);
    }
}

await main();
```

@tab Java

```java
import java.util.Arrays;
import com.google.genai.Client;
import com.google.genai.types.Content;
import com.google.genai.types.ContentEmbedding;
import com.google.genai.types.EmbedContentResponse;
import com.google.genai.types.Part;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Collections;
import java.util.List;

Client client = new Client();

byte[] imageBytes = Files.readAllBytes(Paths.get("dog.png"));

List<Content> contents =
    Arrays.asList(
        Content.fromParts(Part.fromText("task: classification | query: An image of a dog")),
        Content.fromParts(Part.fromBytes(imageBytes, "image/png")));

// Embed each Content object separately to produce separate embeddings
for (Content content : contents) {
  EmbedContentResponse response =
      client.models.embedContent("gemini-embedding-2", content, null);
  for (ContentEmbedding embedding : response.embeddings().orElse(Collections.emptyList())) {
    System.out.println(embedding.values().orElse(Collections.emptyList()));
  }
}
```

@tab REST

```sh
IMG_PATH="/path/to/your/dog.png"
IMG_BASE64=$(base64 -w0 "${IMG_PATH}")

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-2:batchEmbedContents" \
    -H "Content-Type: application/json" \
    -H "x-goog-api-key: ${GEMINI_API_KEY}" \
    -d '{
        "requests": [
            {
                "model": "models/gemini-embedding-2",
                "content": {"parts": [{"text": "task: classification | query: An image of a dog"}]}
            },
            {
                "model": "models/gemini-embedding-2",
                "content": {"parts": [{"inline_data": {"mime_type": "image/png", "data": "'"${IMG_BASE64}"'"}}]}
            }
        ]
    }'
```

:::


### 嵌入音频  

以下示例展示了如何使用 `gemini-embedding-2` 嵌入音频文件。

音频文件可以作为内联数据提供，也可以通过 [Files API](/docs/files) 以上传文件的形式提供。


:::tabs

@tab Python

```python
from google import genai
from google.genai import types

with open('example.mp3', 'rb') as f:
    audio_bytes = f.read()

client = genai.Client()

result = client.models.embed_content(
    model='gemini-embedding-2',
    contents=[
        types.Part.from_bytes(
            data=audio_bytes,
            mime_type='audio/mpeg',
        ),
    ]
)

print(result.embeddings)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
    const ai = new GoogleGenAI({});

    const audioBase64 = fs.readFileSync("example.mp3", { encoding: "base64" });

    const response = await ai.models.embedContent({
        model: 'gemini-embedding-2',
        contents: [{
            inlineData: {
                mimeType: 'audio/mpeg',
                data: audioBase64,
            },
        }],
    });

    console.log(response.embeddings);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.Content;
import com.google.genai.types.EmbedContentResponse;
import com.google.genai.types.Part;
import java.nio.file.Files;
import java.nio.file.Paths;

Client client = new Client();

byte[] audioBytes = Files.readAllBytes(Paths.get("example.mp3"));

Content content = Content.fromParts(Part.fromBytes(audioBytes, "audio/mpeg"));

EmbedContentResponse response =
    client.models.embedContent("gemini-embedding-2", content, null);

System.out.println(response.embeddings().orElse(null));
```

@tab REST

```sh
AUDIO_PATH="/path/to/your/example.mp3"
AUDIO_BASE64=$(base64 -w0 "${AUDIO_PATH}")

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-2:embedContent" \
    -H "Content-Type: application/json" \
    -H "x-goog-api-key: ${GEMINI_API_KEY}" \
    -d '{
        "content": {
            "parts": [{
                "inline_data": {
                    "mime_type": "audio/mpeg",
                    "data": "'"${AUDIO_BASE64}"'"
                }
            }]
        }
    }'
```

:::


### 嵌入视频  

以下示例展示了如何使用 `gemini-embedding-2` 嵌入视频。

视频可以作为内联数据提供，也可以通过 [Files API](/docs/files) 以上传文件的形式提供。


:::tabs

@tab Python

```python
from google import genai
from google.genai import types

client = genai.Client()

with open('example.mp4', 'rb') as f:
    video_bytes = f.read()

result = client.models.embed_content(
    model='gemini-embedding-2',
    contents=[
        types.Part.from_bytes(
            data=video_bytes,
            mime_type='video/mp4',
        ),
    ]
)

print(result.embeddings[0].values)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
    const ai = new GoogleGenAI({});

    const videoBase64 = fs.readFileSync("example.mp4", { encoding: "base64" });

    const response = await ai.models.embedContent({
        model: 'gemini-embedding-2',
        contents: [{
            inlineData: {
                mimeType: 'video/mp4',
                data: videoBase64,
            },
        }],
    });

    console.log(response.embeddings);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.Content;
import com.google.genai.types.EmbedContentResponse;
import com.google.genai.types.Part;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Collections;

Client client = new Client();

byte[] videoBytes = Files.readAllBytes(Paths.get("example.mp4"));

Content content = Content.fromParts(Part.fromBytes(videoBytes, "video/mp4"));

EmbedContentResponse response =
    client.models.embedContent("gemini-embedding-2", content, null);

System.out.println(
    response.embeddings().get().get(0).values().orElse(Collections.emptyList()));
```

@tab REST

```sh
VIDEO_PATH="/path/to/your/video.mp4"
VIDEO_BASE64=$(base64 -w0 "${VIDEO_PATH}")

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-2:embedContent" \
    -H "Content-Type: application/json" \
    -H "x-goog-api-key: ${GEMINI_API_KEY}" \
    -d '{
        "content": {
            "parts": [{
                "inline_data": {
                    "mime_type": "video/mp4",
                    "data": "'"${VIDEO_BASE64}"'"
                }
            }]
        }
    }'
```

:::


如果你需要嵌入超过 120 秒的视频，可以将视频切分为相互重叠的片段，并分别嵌入这些片段。

### 嵌入文档  

PDF 格式的文档可以直接嵌入。模型会处理每页的视觉和文本内容。

PDF 可以作为内联数据提供，也可以通过 [Files API](/docs/files) 以上传文件的形式提供。

#### 模型如何处理 PDF  

嵌入 PDF 时，模型会同时利用视觉和文本特征处理文档：

* **视觉表示：**模型将每页渲染为图像，每页消耗 **258 个 token**。
* **文本提取：**模型从文档中提取文本。对于**原生 PDF**（包含数字文本），模型直接提取文本。对于**扫描版 PDF**（包含文本的图像），模型会自动运行光学字符识别（OCR）来提取文本。

要计算 PDF 的总 token 数，请将视觉 token（每页 258 个）与文本 token 相加。你的输入必须符合模型的 **8,192 token 限制**（所有模态共享）。系统会静默截断超过此限制的输入。


:::note
Gemini Developer API 始终为 PDF 启用 OCR，且不支持禁用它（`document_ocr` 参数仅在 Vertex AI 中可用）。
:::


#### PDF 限制  

* **每次请求的文件数：**最多可提交 1 个 PDF 文件。
* **页数限制：**每个文件最多可提交 6 页。为获得最佳质量，我们强烈建议每个 PDF 只使用 1 页。

以下示例展示了如何使用 `gemini-embedding-2` 嵌入 PDF：


:::tabs

@tab Python

```python
from google import genai
from google.genai import types

with open('example.pdf', 'rb') as f:
    pdf_bytes = f.read()

client = genai.Client()

result = client.models.embed_content(
    model='gemini-embedding-2',
    contents=[
        types.Part.from_bytes(
            data=pdf_bytes,
            mime_type='application/pdf',
        ),
    ]
)

print(result.embeddings)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

async function main() {
    const ai = new GoogleGenAI({});

    const pdfBase64 = fs.readFileSync("example.pdf", { encoding: "base64" });

    const response = await ai.models.embedContent({
        model: 'gemini-embedding-2',
        contents: [{
            inlineData: {
                mimeType: 'application/pdf',
                data: pdfBase64,
            },
        }],
    });

    console.log(response.embeddings);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.Content;
import com.google.genai.types.EmbedContentResponse;
import com.google.genai.types.Part;
import java.nio.file.Files;
import java.nio.file.Paths;

Client client = new Client();

byte[] pdfBytes = Files.readAllBytes(Paths.get("example.pdf"));

Content content = Content.fromParts(Part.fromBytes(pdfBytes, "application/pdf"));

EmbedContentResponse response =
    client.models.embedContent("gemini-embedding-2", content, null);

System.out.println(response.embeddings().orElse(null));
```

@tab REST

```sh
PDF_PATH="/path/to/your/example.pdf"
PDF_BASE64=$(base64 -w0 "${PDF_PATH}")

curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-2:embedContent" \
    -H "Content-Type: application/json" \
    -H "x-goog-api-key: ${GEMINI_API_KEY}" \
    -d '{
        "content": {
            "parts": [{
                "inline_data": {
                    "mime_type": "application/pdf",
                    "data": "'"${PDF_BASE64}"'"
                }
            }]
        }
    }'
```

:::


## 用例  

文本嵌入对多种常见 AI 用例至关重要，例如：

* **检索增强生成（RAG）：**嵌入通过检索相关信息并将其纳入模型上下文，提升生成文本的质量。

* **信息检索：**给定一段输入文本，搜索语义上最相似的文本或文档。

[文档搜索教程](https://github.com/google-gemini/cookbook/blob/main/examples/Talk_to_documents_with_embeddings.ipynb)

* **搜索重排**：通过对初始结果与查询进行语义评分，优先处理最相关的条目。

[搜索重排教程](https://github.com/google-gemini/cookbook/blob/main/examples/Search_reranking_using_embeddings.ipynb)

* **异常检测：**比较嵌入组有助于识别隐藏的趋势或离群值。

[异常检测教程](https://github.com/google-gemini/cookbook/blob/main/examples/Anomaly_detection_with_embeddings.ipynb)

* **分类：**根据内容自动对文本进行归类，例如情感分析或垃圾内容检测

[分类教程](https://github.com/google-gemini/cookbook/blob/main/examples/Classify_text_with_embeddings.ipynb)

* **聚类：**通过创建嵌入的聚类和可视化，有效把握复杂关系。

[聚类可视化教程](https://github.com/google-gemini/cookbook/blob/main/examples/clustering_with_embeddings.ipynb)


## 存储嵌入  

在将嵌入投入生产时，通常使用**向量数据库**来高效存储、索引和检索高维嵌入。Google Cloud 提供了可用于此目的的托管数据服务，包括 [Gemini Enterprise Agent Platform Vector Search 2.0](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview)、[BigQuery](https://cloud.google.com/bigquery/docs/introduction)、[AlloyDB](https://cloud.google.com/alloydb/docs/overview) 和 [Cloud SQL](https://cloud.google.com/sql/docs/postgres/introduction)。

以下教程展示了如何将其他第三方向量数据库与 Gemini Embedding 配合使用。

* [ChromaDB 教程](https://docs.trychroma.com/integrations/embedding-models/google-gemini)
* [QDrant 教程](https://qdrant.tech/documentation/embeddings/gemini/)
* [Weaviate 教程](https://docs.weaviate.io/weaviate/model-providers/google)
* [Pinecone 教程](https://github.com/google-gemini/cookbook/blob/main/examples/langchain/Gemini_LangChain_QA_Pinecone_WebLoad.ipynb)

## 模型版本  


:::tabs

@tab 标签

| 属性 | 说明 |
| --- | --- |
| 模型代码 | **Gemini API** `gemini-embedding-2` |
| 支持的数据类型 | **输入** 文本、图像、视频、音频、PDF **输出** 文本嵌入 |
| Token 限制[[*]](/docs/tokens) | **输入 token 限制** 8,192 **输出维度大小** 灵活，支持：128 - 3072，推荐：768、1536、3072 |
| 版本 | 有关详情，请阅读[模型版本模式](/docs/models#model-versions)。稳定版：`gemini-embedding-2` |
| 最新更新 | 2026 年 4 月 |
| 价格 | [价格](/docs/pricing#gemini-embedding-2) |

@tab 标签

| 属性 | 说明 |
| --- | --- |
| 模型代码 | **Gemini API** `gemini-embedding-001` |
| 支持的数据类型 | **输入** 文本 **输出** 文本嵌入 |
| Token 限制[[*]](/docs/tokens) | **输入 token 限制** 2,048 **输出维度大小** 灵活，支持：128 - 3072，推荐：768、1536、3072 |
| 版本 | 有关详情，请阅读[模型版本模式](/docs/models#model-versions)。稳定版：`gemini-embedding-001` |
| 最新更新 | 2025 年 6 月 |
| 价格 | [价格](/docs/pricing#gemini-embedding) |

:::


有关已弃用的嵌入模型，请访问[弃用](/docs/deprecations)页面

## 从 gemini-embedding-001 迁移  

`gemini-embedding-001` 与 `gemini-embedding-2` 之间的嵌入空间**不兼容**。这意味着你无法将一个模型生成的嵌入与另一个模型生成的嵌入直接比较。如果你要升级到 `gemini-embedding-2`，必须重新嵌入所有现有数据。

除不兼容之外，这两个模型还有其他几个显著差异：

* **任务类型指定：**使用 `gemini-embedding-001` 时，你通过 `task_type` 参数指定任务类型（例如 `SEMANTIC_SIMILARITY`、`RETRIEVAL_DOCUMENT`）。使用 `gemini-embedding-2` 时，不再支持 `task_type` 参数。对于纯文本任务，应改为直接在提示词中包含任务指令。有关如何为不同用例格式化提示词，请参阅 [Embeddings 2 的任务类型](/docs/embeddings#task-types-embeddings-2)。

* **嵌入聚合：**`gemini-embedding-001` 会为输入列表中的每个字符串生成各自的嵌入。相比之下，当在单个请求中直接提供多个输入（如文本和图像）时，`gemini-embedding-2` 会生成单个聚合嵌入。要为各个输入生成单独的嵌入，请将每个输入包装在 `Content` 对象中，或使用 [Batch API](/docs/batch-api#batch-embedding)。更多信息请参阅[嵌入聚合](/docs/embeddings#embedding-aggregation)。

* **归一化：**如果你使用 `output_dimensionality` 请求少于 3072 维的嵌入，`gemini-embedding-2` 会自动对这些截断的嵌入进行归一化。使用 `gemini-embedding-001` 时，对于 3072 以外的维度，你需要手动执行归一化。详情请参阅[确保较小维度的质量](/docs/embeddings#quality-for-smaller-dimensions)。


## 批处理嵌入  

如果延迟不是问题，请尝试将 Gemini 嵌入模型与 [Batch API](/docs/batch-api#batch-embedding) 配合使用。这样可以以默认嵌入价格的 50% 获得高得多的吞吐量。有关如何入门的示例，请参阅 [Batch API cookbook](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Batch_mode.ipynb)。

## 负责任使用声明  

与创建新内容的生成式 AI 模型不同，Gemini Embedding 模型仅用于将你的输入数据格式转换为数值表示。虽然 Google 负责提供将输入数据格式转换为你所请求的数值格式的嵌入模型，但用户对其输入的数据以及生成的嵌入承担全部责任。使用 Gemini Embedding 模型即表示你确认自己对上传的任何内容拥有必要的权利。请勿生成侵犯他人知识产权或隐私权的内容。你对本服务的使用受我们的[禁止使用政策](https://policies.google.com/terms/generative-ai/use-policy)和 [Google 服务条款](/docs/terms)约束。

## 开始使用嵌入构建  

查看[嵌入快速入门笔记本](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Embeddings.ipynb)，探索模型能力，并学习如何自定义和可视化你的嵌入。
