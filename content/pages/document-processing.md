---
title: 文档理解
description: 了解如何使用 Gemini 模型处理 PDF、Microsoft Office 和 OpenDocument 文件，包括内联与 Files API 上传、多文档处理、自定义页面与工作表切片。
updated: 2026-12-11
---

Gemini 模型可处理 PDF、Microsoft Office 文件和 OpenDocument 文件，包括 Word 文档、PowerPoint 演示文稿和 Excel 电子表格，以分析、总结并提取复杂文件中的信息。除了读取纯文本，模型还能理解视觉和结构上下文，因此你可以：

* 在最多 1,000 页 PDF 或最多 2,000 页 Office 和 OpenDocument 页面或幻灯片中分析文本、图像、示意图、图表和表格。
* 读取电子表格中各工作表的值、公式和渲染后的图表。
* 将信息提取为[结构化输出](/docs/structured-output)格式。
* 结合视觉和文本细节进行总结、比较并回答问题。
* 将文档转写为 HTML 等格式，同时保留版式。

受支持的 MIME 类型和默认行为，请参阅 [Office 和 OpenDocument 文件](/docs/document-processing#office-documents)。如需检查特定页面、工作表或内容层而不是整个文件，请参阅[自定义文档、演示文稿和电子表格处理](/docs/document-processing#customize-document-processing)。TXT、Markdown 和 HTML 等纯文本格式仅按文本读取，不包含版式或图表上下文。

## 内联传递文档数据

对于不需要重复使用文件的小文件或一次性请求，可以内联传递文档数据。对于较大的文档或多轮工作流，请使用 [Files API](/docs/document-processing#large-pdfs) 以降低延迟和带宽。

以下示例内联传递一个 PDF：


:::tabs

@tab Python

```python
from google import genai
import base64

client = genai.Client()

with open('path/to/document.pdf', 'rb') as f:
    pdf_bytes = f.read()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "document",
            "data": base64.b64encode(pdf_bytes).decode('utf-8'),
            "mime_type": "application/pdf"
        },
        {"type": "text", "text": "Summarize this document"}
    ]
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({});

async function main() {
    const pdfData = fs.readFileSync("path/to/document.pdf", {
        encoding: "base64"
    });

    const interaction = await ai.interactions.create({
        model: "gemini-4-hydrogen",
        input: [
            { type: "text", text: "Summarize this document" },
            {
                type: "document",
                data: pdfData,
                mime_type: "application/pdf"
            }
        ]
    });
    console.log(interaction.output_text);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;

Client client = new Client();

byte[] pdfBytes = Files.readAllBytes(Paths.get("path/to/document.pdf"));
String base64Pdf = Base64.getEncoder().encodeToString(pdfBytes);

Content docContent =
    DocumentContent.builder()
        .data(base64Pdf)
        .mimeType(DocumentContentMimeType.APPLICATION_PDF)
        .build();
Content textContent = TextContent.builder().text("Summarize this document").build();

List<Content> contents = Arrays.asList(docContent, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.ofContent(contents))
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
    "encoding/base64"
    "fmt"
    "log"
    "os"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    pdfBytes, err := os.ReadFile("path/to/document.pdf")
    if err != nil {
        log.Fatal(err)
    }
    base64Pdf := base64.StdEncoding.EncodeToString(pdfBytes)

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: genai.Ptr(interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.DocumentContent{
                    Data:     genai.Ptr(base64Pdf),
                    MimeType: interactions.DocumentContentMimeTypeApplicationPdf.ToPointer(),
                }),
                interactions.NewContent(interactions.TextContent{
                    Text: "Summarize this document",
                }),
            })),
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

```shell
PDF_PATH="path/to/document.pdf"

if [[ "$(base64 --version 2>&1)" = *"FreeBSD"* ]]; then
B64FLAGS="--input"
else
B64FLAGS="-w0"
fi

curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-H 'Content-Type: application/json' \
-H "Api-Revision: 2026-05-20" \
-d '{
  "model": "gemini-4-hydrogen",
  "input": [
    {
      "type": "document",
      "data": "'$(base64 $B64FLAGS $PDF_PATH)'",
      "mime_type": "application/pdf"
    },
    {"type": "text", "text": "Summarize this document"}
  ]
}'
```

@tab CLI

```bash
gemini-api analyze -i path/to/document.pdf "Summarize this document"
```

:::


**你还可以**上传本地文档进行处理：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="file.pdf")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "document", "uri": uploaded_file.uri, "mime_type": uploaded_file.mime_type},
        {"type": "text", "text": "Summarize this document"}
    ]
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
    const uploadedFile = await ai.files.upload({
        file: "file.pdf",
        config: { mimeType: "application/pdf" }
    });

    const interaction = await ai.interactions.create({
        model: "gemini-4-hydrogen",
        input: [
            { type: "text", text: "Summarize this document" },
            {
                type: "document",
                uri: uploadedFile.uri,
                mime_type: uploadedFile.mimeType
            }
        ]
    });
    console.log(interaction.output_text);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.File;
import com.google.genai.types.UploadFileConfig;
import java.util.Arrays;
import java.util.List;

Client client = new Client();

File uploadedFile =
    client.files.upload(
        new java.io.File("file.pdf"),
        UploadFileConfig.builder().mimeType("application/pdf").build());

Content docContent =
    DocumentContent.builder()
        .uri(uploadedFile.uri().orElse(""))
        .mimeType(DocumentContentMimeType.of(uploadedFile.mimeType().orElse("application/pdf")))
        .build();
Content textContent = TextContent.builder().text("Summarize this document").build();

List<Content> contents = Arrays.asList(docContent, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.ofContent(contents))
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
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    uploadedFile, err := client.Files.UploadFromPath(ctx, "file.pdf", &genai.UploadFileConfig{
        MIMEType: "application/pdf",
    })
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: genai.Ptr(interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.DocumentContent{
                    URI:      genai.Ptr(uploadedFile.URI),
                    MimeType: interactions.DocumentContentMimeType(uploadedFile.MIMEType).ToPointer(),
                }),
                interactions.NewContent(interactions.TextContent{
                    Text: "Summarize this document",
                }),
            })),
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

@tab CLI

```bash
FILE=$(gemini-api files upload file.pdf --wait)
gemini-api analyze -i "$FILE" "Summarize this document"
```

:::


## 使用 Files API 上传文档

对于较大的文件，或需要在多个请求中重复使用同一文档时，请使用 Files API。只需上传一次，即可将文件传输与模型请求解耦，从而降低延迟和带宽。


:::note
Files API 在 Gemini API 可用的所有区域均可免费使用。上传的文件会存储 48 小时。

使用 Files API 上传文件后，文件最初处于 `PROCESSING` 状态。请等到文件状态变为 `ACTIVE` 后再在模型请求中引用它。
:::


### 来自 URL 的大型文档

使用 Files API 上传并处理来自 URL 的大型文档：


:::tabs

@tab Python

```python
from google import genai
import io
import httpx
import time

client = genai.Client()

long_context_pdf_path = "https://arxiv.org/pdf/2312.11805"

doc_io = io.BytesIO(httpx.get(long_context_pdf_path).content)

sample_doc = client.files.upload(
  file=doc_io,
  config=dict(
    mime_type='application/pdf')
)

while sample_doc.state.name == "PROCESSING":
    print("Processing document...")
    time.sleep(5)
    sample_doc = client.files.get(name=sample_doc.name)

if sample_doc.state.name != "ACTIVE":
    raise Exception(f"File processing failed: {sample_doc.state.name}")

prompt = "Summarize this document"

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "document", "uri": sample_doc.uri, "mime_type": sample_doc.mime_type},
        {"type": "text", "text": prompt}
    ]
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {

    const pdfBuffer = await fetch("https://arxiv.org/pdf/2312.11805")
        .then((response) => response.arrayBuffer());

    const fileBlob = new Blob([pdfBuffer], { type: 'application/pdf' });

    const file = await ai.files.upload({
        file: fileBlob,
        config: {
            displayName: 'A17_FlightPlan.pdf',
        },
    });

    let getFile = await ai.files.get({ name: file.name || "" });
    while (getFile.state === 'PROCESSING') {
        console.log(`current file status: ${getFile.state}`);
        console.log('File is still processing, retrying in 5 seconds');
        await new Promise((resolve) => {
            setTimeout(resolve, 5000);
        });
        getFile = await ai.files.get({ name: file.name || "" });
    }
    if (getFile.state === 'FAILED') {
        throw new Error('File processing failed.');
    }

    const interaction = await ai.interactions.create({
        model: 'gemini-4-hydrogen',
        input: [
            { type: "document", uri: file.uri, mime_type: file.mimeType },
            { type: "text", text: "Summarize this document" }
        ],
    });

    console.log(interaction.output_text);

}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.File;
import com.google.genai.types.FileState;
import com.google.genai.types.UploadFileConfig;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.Arrays;
import java.util.List;

Client client = new Client();

String longContextPdfPath = "https://arxiv.org/pdf/2312.11805";
HttpClient httpClient = HttpClient.newHttpClient();
HttpRequest request = HttpRequest.newBuilder().uri(URI.create(longContextPdfPath)).build();
byte[] pdfBytes = httpClient.send(request, HttpResponse.BodyHandlers.ofByteArray()).body();

File sampleDoc =
    client.files.upload(
        pdfBytes, UploadFileConfig.builder().mimeType("application/pdf").build());

while (sampleDoc.state().isPresent()
    && sampleDoc.state().get().knownEnum() == FileState.Known.PROCESSING) {
  System.out.println("Processing document...");
  Thread.sleep(5000);
  sampleDoc = client.files.get(sampleDoc.name().get(), null);
}
if (sampleDoc.state().isPresent()
    && sampleDoc.state().get().knownEnum() != FileState.Known.ACTIVE) {
  throw new RuntimeException("File processing failed: " + sampleDoc.state().get());
}

String prompt = "Summarize this document";

Content docContent =
    DocumentContent.builder()
        .uri(sampleDoc.uri().orElse(""))
        .mimeType(DocumentContentMimeType.of(sampleDoc.mimeType().orElse("application/pdf")))
        .build();
Content textContent = TextContent.builder().text(prompt).build();

List<Content> contents = Arrays.asList(docContent, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "bytes"
    "context"
    "fmt"
    "io"
    "log"
    "net/http"
    "time"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    longContextPdfPath := "https://arxiv.org/pdf/2312.11805"
    resp, err := http.Get(longContextPdfPath)
    if err != nil {
        log.Fatal(err)
    }
    defer resp.Body.Close()
    pdfBytes, err := io.ReadAll(resp.Body)
    if err != nil {
        log.Fatal(err)
    }

    sampleDoc, err := client.Files.Upload(ctx, bytes.NewReader(pdfBytes), &genai.UploadFileConfig{
        MIMEType: "application/pdf",
    })
    if err != nil {
        log.Fatal(err)
    }

    for sampleDoc.State == genai.FileStateProcessing {
        fmt.Println("Processing document...")
        time.Sleep(5 * time.Second)
        sampleDoc, err = client.Files.Get(ctx, sampleDoc.Name, nil)
        if err != nil {
            log.Fatal(err)
        }
    }
    if sampleDoc.State != genai.FileStateActive {
        log.Fatalf("File processing failed: %v", sampleDoc.State)
    }

    prompt := "Summarize this document"

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: genai.Ptr(interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.DocumentContent{
                    URI:      genai.Ptr(sampleDoc.URI),
                    MimeType: interactions.DocumentContentMimeType(sampleDoc.MIMEType).ToPointer(),
                }),
                interactions.NewContent(interactions.TextContent{
                    Text: prompt,
                }),
            })),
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

```shell
PDF_PATH="https://arxiv.org/pdf/2312.11805"
DISPLAY_NAME="Gemini_paper"
PROMPT="Summarize this document"

wget -O "${DISPLAY_NAME}.pdf" "${PDF_PATH}"

MIME_TYPE=$(file -b --mime-type "${DISPLAY_NAME}.pdf")
NUM_BYTES=$(wc -c < "${DISPLAY_NAME}.pdf")

echo "MIME_TYPE: ${MIME_TYPE}"
echo "NUM_BYTES: ${NUM_BYTES}"

tmp_header_file=upload-header.tmp

curl "https://generativelanguage.googleapis.com/upload/v1beta/files?key=${GEMINI_API_KEY}" \
-D upload-header.tmp \
-H "X-Goog-Upload-Protocol: resumable" \
-H "X-Goog-Upload-Command: start" \
-H "X-Goog-Upload-Header-Content-Length: ${NUM_BYTES}" \
-H "X-Goog-Upload-Header-Content-Type: ${MIME_TYPE}" \
-H "Content-Type: application/json" \
-d "{'file': {'display_name': '${DISPLAY_NAME}'}}" 2> /dev/null

upload_url=$(grep -i "x-goog-upload-url: " "${tmp_header_file}" | cut -d" " -f2 | tr -d "\r")
rm "${tmp_header_file}"

curl "${upload_url}" \
-H "Content-Length: ${NUM_BYTES}" \
-H "X-Goog-Upload-Offset: 0" \
-H "X-Goog-Upload-Command: upload, finalize" \
--data-binary "@${DISPLAY_NAME}.pdf" 2> /dev/null > file_info.json

file_uri=$(jq -r ".file.uri" file_info.json)
echo "file_uri: ${file_uri}"

cat << EOF > payload.json
{
"model": "gemini-4-hydrogen",
"input": [
  {"type": "text", "text": "${PROMPT}"},
  {"type": "document", "uri": "${file_uri}", "mime_type": "application/pdf"}
]
}
EOF

curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -X POST \
  -d @payload.json 2> /dev/null > response.json

cat response.json
echo

jq ".steps[-1].content[0].text" response.json

rm "${DISPLAY_NAME}.pdf"
rm payload.json
```

@tab CLI

```bash
curl -fsSL -o Gemini_paper.pdf "https://arxiv.org/pdf/2312.11805"
FILE=$(gemini-api files upload Gemini_paper.pdf --wait)
gemini-api analyze -i "$FILE" "Summarize this document"
```

:::


### 存储在本地的大型文档


:::tabs

@tab Python

```python
from google import genai
import pathlib
import time

client = genai.Client()

file_path = pathlib.Path('large_file.pdf')
sample_file = client.files.upload(
    file=file_path,
)

while sample_file.state.name == "PROCESSING":
    print("Processing document...")
    time.sleep(5)
    sample_file = client.files.get(name=sample_file.name)

if sample_file.state.name != "ACTIVE":
    raise Exception(f"File processing failed: {sample_file.state.name}")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "document", "uri": sample_file.uri, "mime_type": sample_file.mime_type},
        {"type": "text", "text": "Summarize this document"}
    ]
)
print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
    const file = await ai.files.upload({
        file: 'path-to-localfile.pdf',
        config: {
            displayName: 'A17_FlightPlan.pdf',
        },
    });

    let getFile = await ai.files.get({ name: file.name || "" });
    while (getFile.state === 'PROCESSING') {
        console.log(`current file status: ${getFile.state}`);
        console.log('File is still processing, retrying in 5 seconds');
        await new Promise((resolve) => {
            setTimeout(resolve, 5000);
        });
        getFile = await ai.files.get({ name: file.name || "" });
    }
    if (getFile.state === 'FAILED') {
        throw new Error('File processing failed.');
    }

    const interaction = await ai.interactions.create({
        model: 'gemini-4-hydrogen',
        input: [
            { type: "document", uri: file.uri, mime_type: file.mimeType },
            { type: "text", text: "Summarize this document" }
        ],
    });

    console.log(interaction.output_text);

}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.File;
import com.google.genai.types.FileState;
import com.google.genai.types.UploadFileConfig;
import java.util.Arrays;
import java.util.List;

Client client = new Client();

File sampleFile =
    client.files.upload(
        new java.io.File("large_file.pdf"),
        UploadFileConfig.builder().mimeType("application/pdf").build());

while (sampleFile.state().isPresent()
    && sampleFile.state().get().knownEnum() == FileState.Known.PROCESSING) {
  System.out.println("Processing document...");
  Thread.sleep(5000);
  sampleFile = client.files.get(sampleFile.name().get(), null);
}
if (sampleFile.state().isPresent()
    && sampleFile.state().get().knownEnum() != FileState.Known.ACTIVE) {
  throw new RuntimeException("File processing failed: " + sampleFile.state().get());
}

Content docContent =
    DocumentContent.builder()
        .uri(sampleFile.uri().orElse(""))
        .mimeType(DocumentContentMimeType.of(sampleFile.mimeType().orElse("application/pdf")))
        .build();
Content textContent = TextContent.builder().text("Summarize this document").build();

List<Content> contents = Arrays.asList(docContent, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.ofContent(contents))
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
    "time"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    sampleFile, err := client.Files.UploadFromPath(ctx, "large_file.pdf", &genai.UploadFileConfig{
        MIMEType: "application/pdf",
    })
    if err != nil {
        log.Fatal(err)
    }

    for sampleFile.State == genai.FileStateProcessing {
        fmt.Println("Processing document...")
        time.Sleep(5 * time.Second)
        sampleFile, err = client.Files.Get(ctx, sampleFile.Name, nil)
        if err != nil {
            log.Fatal(err)
        }
    }
    if sampleFile.State != genai.FileStateActive {
        log.Fatalf("File processing failed: %v", sampleFile.State)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: genai.Ptr(interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.DocumentContent{
                    URI:      genai.Ptr(sampleFile.URI),
                    MimeType: interactions.DocumentContentMimeType(sampleFile.MIMEType).ToPointer(),
                }),
                interactions.NewContent(interactions.TextContent{
                    Text: "Summarize this document",
                }),
            })),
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

```shell
PDF_PATH="path/to/large_file.pdf"
NUM_BYTES=$(wc -c < "${PDF_PATH}")
DISPLAY_NAME=TEXT
tmp_header_file=upload-header.tmp

curl "https://generativelanguage.googleapis.com/upload/v1beta/files?key=${GEMINI_API_KEY}" \
-D upload-header.tmp \
-H "X-Goog-Upload-Protocol: resumable" \
-H "X-Goog-Upload-Command: start" \
-H "X-Goog-Upload-Header-Content-Length: ${NUM_BYTES}" \
-H "X-Goog-Upload-Header-Content-Type: application/pdf" \
-H "Content-Type: application/json" \
-d "{'file': {'display_name': '${DISPLAY_NAME}'}}" 2> /dev/null

upload_url=$(grep -i "x-goog-upload-url: " "${tmp_header_file}" | cut -d" " -f2 | tr -d "\r")
rm "${tmp_header_file}"

curl "${upload_url}" \
-H "Content-Length: ${NUM_BYTES}" \
-H "X-Goog-Upload-Offset: 0" \
-H "X-Goog-Upload-Command: upload, finalize" \
--data-binary "@${PDF_PATH}" 2> /dev/null > file_info.json

file_uri=$(jq ".file.uri" file_info.json)
echo file_uri=$file_uri

curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -X POST \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {"type": "document", "uri": '$file_uri', "mime_type": "application/pdf"},
      {"type": "text", "text": "Can you add a few more lines to this poem?"}
    ]
  }' 2> /dev/null > response.json

cat response.json
echo

jq ".steps[-1].content[0].text" response.json
```

@tab CLI

```bash
FILE=$(gemini-api files upload large_file.pdf --wait)
gemini-api analyze -i "$FILE" "Summarize this document"
```

:::


**你可以**通过调用 [`files.get`](/api-reference/files/get-file) 验证 API 是否成功存储了上传的文件并获取其元数据。只有 `name`（以及由此派生的 `uri`）是唯一的。


:::tabs

@tab Python

```python
from google import genai
import pathlib

client = genai.Client()

fpath = pathlib.Path('example.pdf')
fpath.write_text('hello')

file = client.files.upload(file='example.pdf')

file_info = client.files.get(name=file.name)
print(file_info.model_dump_json(indent=4))
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.types.File;
import com.google.genai.types.UploadFileConfig;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

Client client = new Client();

Path fpath = Paths.get("example.pdf");
Files.write(fpath, "hello".getBytes(StandardCharsets.UTF_8));

File file =
    client.files.upload(
        fpath.toFile(), UploadFileConfig.builder().mimeType("application/pdf").build());

File fileInfo = client.files.get(file.name().orElse(""), null);
System.out.println(fileInfo.toJson());
```

@tab Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "os"

    "google.golang.org/genai"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    if err := os.WriteFile("example.pdf", []byte("hello"), 0644); err != nil {
        log.Fatal(err)
    }

    file, err := client.Files.UploadFromPath(ctx, "example.pdf", &genai.UploadFileConfig{
        MIMEType: "application/pdf",
    })
    if err != nil {
        log.Fatal(err)
    }

    fileInfo, err := client.Files.Get(ctx, file.Name, nil)
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(fileInfo)
}
```

@tab REST

```shell
name=$(jq -r ".file.name" file_info.json)
curl "https://generativelanguage.googleapis.com/v1beta/$name?key=$GEMINI_API_KEY" > file_info.json
name=$(jq -r ".name" file_info.json)
echo name=$name
file_uri=$(jq -r ".uri" file_info.json)
echo file_uri=$file_uri
```

@tab CLI

```bash
# Replace example.pdf with the path to a local PDF file.
FILE=$(gemini-api files upload example.pdf)
gemini-api files get "$FILE" -o json
```

:::


## 传递多个文档

只要文件与提示词的总和能放入模型的上下文窗口，你就可以在单个请求中处理多个文档。


:::tabs

@tab Python

```python
from google import genai
import io
import httpx

client = genai.Client()

doc_url_1 = "https://arxiv.org/pdf/2312.11805"
doc_url_2 = "https://arxiv.org/pdf/2403.05530"

doc_data_1 = io.BytesIO(httpx.get(doc_url_1).content)
doc_data_2 = io.BytesIO(httpx.get(doc_url_2).content)

sample_pdf_1 = client.files.upload(
  file=doc_data_1,
  config=dict(mime_type='application/pdf')
)
sample_pdf_2 = client.files.upload(
  file=doc_data_2,
  config=dict(mime_type='application/pdf')
)

prompt = "What is the difference between each of the main benchmarks between these two papers? Output these in a table."

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "document", "uri": sample_pdf_1.uri, "mime_type": sample_pdf_1.mime_type},
        {"type": "document", "uri": sample_pdf_2.uri, "mime_type": sample_pdf_2.mime_type},
        {"type": "text", "text": prompt}
    ]
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function uploadRemotePDF(url = '', displayName = '') {
    const pdfBuffer = await fetch(url)
        .then((response) => response.arrayBuffer());

    const fileBlob = new Blob([pdfBuffer], { type: 'application/pdf' });

    const file = await ai.files.upload({
        file: fileBlob,
        config: {
            displayName: displayName,
        },
    });

    let getFile = await ai.files.get({ name: file.name || "" });
    while (getFile.state === 'PROCESSING') {
        console.log(`current file status: ${getFile.state}`);
        console.log('File is still processing, retrying in 5 seconds');
        await new Promise((resolve) => {
            setTimeout(resolve, 5000);
        });
        getFile = await ai.files.get({ name: file.name || "" });
    }
    if (getFile.state === 'FAILED') {
        throw new Error('File processing failed.');
    }

    return file;
}

async function main() {
    const file1 = await uploadRemotePDF("https://arxiv.org/pdf/2312.11805", "PDF 1");
    const file2 = await uploadRemotePDF("https://arxiv.org/pdf/2403.05530", "PDF 2");

    const interaction = await ai.interactions.create({
        model: 'gemini-4-hydrogen',
        input: [
            { type: "document", uri: file1.uri, mime_type: file1.mimeType },
            { type: "document", uri: file2.uri, mime_type: file2.mimeType },
            { type: "text", text: "What is the difference between each of the main benchmarks between these two papers? Output these in a table." }
        ],
    });

    console.log(interaction.output_text);
}

await main();
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.File;
import com.google.genai.types.UploadFileConfig;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.Arrays;
import java.util.List;

Client client = new Client();

String docUrl1 = "https://arxiv.org/pdf/2312.11805";
String docUrl2 = "https://arxiv.org/pdf/2403.05530";

HttpClient httpClient = HttpClient.newHttpClient();
byte[] docData1 =
    httpClient
        .send(HttpRequest.newBuilder().uri(URI.create(docUrl1)).build(), HttpResponse.BodyHandlers.ofByteArray())
        .body();
byte[] docData2 =
    httpClient
        .send(HttpRequest.newBuilder().uri(URI.create(docUrl2)).build(), HttpResponse.BodyHandlers.ofByteArray())
        .body();

File samplePdf1 =
    client.files.upload(
        docData1, UploadFileConfig.builder().mimeType("application/pdf").build());
File samplePdf2 =
    client.files.upload(
        docData2, UploadFileConfig.builder().mimeType("application/pdf").build());

String prompt =
    "What is the difference between each of the main benchmarks between these two papers? Output these in a table.";

Content doc1Content =
    DocumentContent.builder()
        .uri(samplePdf1.uri().orElse(""))
        .mimeType(DocumentContentMimeType.of(samplePdf1.mimeType().orElse("application/pdf")))
        .build();
Content doc2Content =
    DocumentContent.builder()
        .uri(samplePdf2.uri().orElse(""))
        .mimeType(DocumentContentMimeType.of(samplePdf2.mimeType().orElse("application/pdf")))
        .build();
Content textContent = TextContent.builder().text(prompt).build();

List<Content> contents = Arrays.asList(doc1Content, doc2Content, textContent);

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.ofContent(contents))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
System.out.println(interaction.outputText().orElse(""));
```

@tab Go

```go
package main

import (
    "bytes"
    "context"
    "fmt"
    "io"
    "log"
    "net/http"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    docURL1 := "https://arxiv.org/pdf/2312.11805"
    docURL2 := "https://arxiv.org/pdf/2403.05530"

    resp1, err := http.Get(docURL1)
    if err != nil {
        log.Fatal(err)
    }
    defer resp1.Body.Close()
    docData1, err := io.ReadAll(resp1.Body)
    if err != nil {
        log.Fatal(err)
    }

    resp2, err := http.Get(docURL2)
    if err != nil {
        log.Fatal(err)
    }
    defer resp2.Body.Close()
    docData2, err := io.ReadAll(resp2.Body)
    if err != nil {
        log.Fatal(err)
    }

    samplePdf1, err := client.Files.Upload(ctx, bytes.NewReader(docData1), &genai.UploadFileConfig{
        MIMEType: "application/pdf",
    })
    if err != nil {
        log.Fatal(err)
    }
    samplePdf2, err := client.Files.Upload(ctx, bytes.NewReader(docData2), &genai.UploadFileConfig{
        MIMEType: "application/pdf",
    })
    if err != nil {
        log.Fatal(err)
    }

    prompt := "What is the difference between each of the main benchmarks between these two papers? Output these in a table."

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: genai.Ptr(interactions.NewInteractionsInput([]interactions.Content{
                interactions.NewContent(interactions.DocumentContent{
                    URI:      genai.Ptr(samplePdf1.URI),
                    MimeType: interactions.DocumentContentMimeType(samplePdf1.MIMEType).ToPointer(),
                }),
                interactions.NewContent(interactions.DocumentContent{
                    URI:      genai.Ptr(samplePdf2.URI),
                    MimeType: interactions.DocumentContentMimeType(samplePdf2.MIMEType).ToPointer(),
                }),
                interactions.NewContent(interactions.TextContent{
                    Text: prompt,
                }),
            })),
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

```shell
DOC_URL_1="https://arxiv.org/pdf/2312.11805"
DOC_URL_2="https://arxiv.org/pdf/2403.05530"
DISPLAY_NAME_1="Gemini_paper"
DISPLAY_NAME_2="Gemini_1.5_paper"
PROMPT="What is the difference between each of the main benchmarks between these two papers? Output these in a table."

upload_pdf() {
local doc_url="$1"
local display_name="$2"

echo "Downloading ${display_name} from ${doc_url}..." >&2
wget -O "${display_name}.pdf" "${doc_url}" 2> /dev/null

local MIME_TYPE=$(file -b --mime-type "${display_name}.pdf")
local NUM_BYTES=$(wc -c < "${display_name}.pdf")

echo "MIME_TYPE: ${MIME_TYPE}" >&2
echo "NUM_BYTES: ${NUM_BYTES}" >&2

local tmp_header_file="upload-header-${display_name}.tmp"

curl "https://generativelanguage.googleapis.com/upload/v1beta/files?key=${GEMINI_API_KEY}" \
  -D "${tmp_header_file}" \
  -H "X-Goog-Upload-Protocol: resumable" \
  -H "X-Goog-Upload-Command: start" \
  -H "X-Goog-Upload-Header-Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Header-Content-Type: ${MIME_TYPE}" \
  -H "Content-Type: application/json" \
  -d "{'file': {'display_name': '${display_name}'}}" 2> /dev/null

local upload_url=$(grep -i "x-goog-upload-url: " "${tmp_header_file}" | cut -d" " -f2 | tr -d "\r")
rm "${tmp_header_file}"

echo "Upload URL for ${display_name}: ${upload_url}" >&2

curl "${upload_url}" \
  -H "Content-Length: ${NUM_BYTES}" \
  -H "X-Goog-Upload-Offset: 0" \
  -H "X-Goog-Upload-Command: upload, finalize" \
  --data-binary "@${display_name}.pdf" 2> /dev/null > "file_info_${display_name}.json"

local file_uri=$(jq -r ".file.uri" "file_info_${display_name}.json")
echo "file_uri for ${display_name}: ${file_uri}" >&2

rm "${display_name}.pdf"

echo "${file_uri}"
}

file_uri_1=$(upload_pdf "${DOC_URL_1}" "${DISPLAY_NAME_1}")

file_uri_2=$(upload_pdf "${DOC_URL_2}" "${DISPLAY_NAME_2}")

cat << EOF > payload_multi.json
{
"model": "gemini-4-hydrogen",
"input": [
  {"type": "document", "uri": "${file_uri_1}", "mime_type": "application/pdf"},
  {"type": "document", "uri": "${file_uri_2}", "mime_type": "application/pdf"},
  {"type": "text", "text": "${PROMPT}"}
]
}
EOF

curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -X POST \
  -d @payload_multi.json 2> /dev/null > response.json

cat response.json
echo

jq ".steps[-1].content[0].text" response.json

rm payload_multi.json
rm "file_info_${DISPLAY_NAME_1}.json"
rm "file_info_${DISPLAY_NAME_2}.json"
```

@tab CLI

```bash
curl -fsSL -o Gemini_paper.pdf "https://arxiv.org/pdf/2312.11805"
curl -fsSL -o Gemini_1.5_paper.pdf "https://arxiv.org/pdf/2403.05530"
PDF_1=$(gemini-api files upload Gemini_paper.pdf --wait)
PDF_2=$(gemini-api files upload Gemini_1.5_paper.pdf --wait)
gemini-api analyze -i "$PDF_1" -i "$PDF_2" \
  "What is the difference between each of the main benchmarks between these two papers? Output these in a table."
```

:::

## Office 和 OpenDocument 文件

Gemini 模型处理 Microsoft Office 和 OpenDocument 文件的方式与处理 PDF 相同。请使用 `document` 内容块并指定以下 MIME 类型之一，以内联或通过 Files API 传递：

| 文件类型 | 扩展名 | MIME 类型 |
| --- | --- | --- |
| 文档 | `.docx` | `application/vnd.openxmlformats-officedocument.wordprocessingml.document` |
|  | `.doc` | `application/msword` |
|  | `.dotx` | `application/vnd.openxmlformats-officedocument.wordprocessingml.template` |
|  | `.odt` | `application/vnd.oasis.opendocument.text` |
| 演示文稿 | `.pptx` | `application/vnd.openxmlformats-officedocument.presentationml.presentation` |
|  | `.ppt` | `application/vnd.ms-powerpoint` |
|  | `.odp` | `application/vnd.oasis.opendocument.presentation` |
| 电子表格 | `.xlsx` | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` |
|  | `.xls` | `application/vnd.ms-excel` |
|  | `.ods` | `application/vnd.oasis.opendocument.spreadsheet` |

如果省略 `processing` 选项，Gemini 会使用以下默认行为读取整个文件：

| 扩展名 | Gemini 4+ | Gemini 3 和 2.5 |
| :--- | :--- | :--- |
| `.docx`、`.dotx`、`.odt`、`.pptx` | 页面/幻灯片图像（中等分辨率，约 560 tokens/页） | 提取的文本（+ 内嵌图像） |
| `.doc`、`.ppt`、`.odp` | 页面/幻灯片图像（中等分辨率，约 560 tokens/页） | 页面/幻灯片图像 |
| `.xlsx`、`.xls` | 所有工作表：值、公式、工作表名称 | 所有工作表转为 CSV（仅值） |
| `.ods` | 所有工作表：值、公式、工作表名称 | 所有工作表：值、公式、工作表名称 |

以下示例使用 Files API 上传一个 PowerPoint 演示文稿，并要求模型对其进行总结：


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

deck = client.files.upload(
    file="quarterly_review.pptx",
    config={
        "mime_type": "application/vnd.openxmlformats-officedocument.presentationml.presentation"
    },
)

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "document", "uri": deck.uri, "mime_type": deck.mime_type},
        {"type": "text", "text": "Summarize the key takeaways from each slide."},
    ],
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
  const deck = await ai.files.upload({
    file: "quarterly_review.pptx",
    config: {
      mimeType:
        "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    },
  });

  const interaction = await ai.interactions.create({
    model: "gemini-4-hydrogen",
    input: [
      { type: "document", uri: deck.uri, mime_type: deck.mimeType },
      { type: "text", text: "Summarize the key takeaways from each slide." },
    ],
  });
  console.log(interaction.output_text);
}

main();
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {
        "type": "document",
        "uri": "https://generativelanguage.googleapis.com/v1beta/files/FILE_ID",
        "mime_type": "application/vnd.openxmlformats-officedocument.presentationml.presentation"
      },
      {"type": "text", "text": "Summarize the key takeaways from each slide."}
    ]
  }'
```

@tab CLI

```bash
FILE=$(gemini-api files upload quarterly_review.pptx --wait \
  --mime-type application/vnd.openxmlformats-officedocument.presentationml.presentation)
gemini-api analyze -i "$FILE" "Summarize the key takeaways from each slide."
```

:::


**工具**也可以在[函数响应](/docs/function-calling#multimodal)中返回这些文件或其切片选择。现有的文件大小和页数限制适用于整个文件。

## 自定义文档、演示文稿和电子表格处理

你可以选择特定页面、工作表标签、单元格区域、内容层和渲染分辨率，而不是发送整个文件。如下例所示，在文档块上传入 `type` 为 `static` 的 `processing` 对象。Gemini 3 和 Gemini 4 模型在用户输入和工具结果中都支持这些选项。

Gemini 仅对发送的切片计数并计费 tokens。模型还会收到总页数和工作表名称，以便在后续轮次中请求更多范围。

### 切片页面并选择内容层

使用 `processing.page_options` 切片 PDF、文档和演示文稿。所有字段都是可选的。

| 选项 | 说明 |
| --- | --- |
| `start_page` | 要包含的第一页（从 1 开始，含该页）。设置 `end_page` 时默认为 1。值为 0 或更小会返回无效参数错误；超出文件末尾的值会返回空切片。 |
| `end_page` | 要包含的最后一页（从 1 开始，含该页）。设置 `start_page` 时默认为最后一页，若数值更大则截断到文件末尾。必须不小于 `start_page`。 |
| `content_layers` | 要提取的层列表：`page_image` 表示渲染的页面图像，`page_text` 表示提取的文本，或两者兼有。设置 `processing` 时默认为 `page_image`。 |
| `resolution` | 在外层文档块上设置为 `low`（约 280 tokens/页）、`medium`（默认，约 560 tokens/页）或 `high`（约 1,120 tokens/页）。 |


:::note
对于大型文档或幻灯片组，请先用 `page_text` 扫描。然后仅对包含图表或密集版式的页面以 `high` 分辨率请求 `page_image`。
:::


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

uploaded_doc = client.files.upload(file="quarterly_report.pdf")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "document",
            "uri": uploaded_doc.uri,
            "mime_type": "application/pdf",
            "resolution": "high",
            "processing": {
                "type": "static",
                "page_options": {
                    "start_page": 3,
                    "end_page": 7,
                    "content_layers": ["page_image"],
                },
            },
        },
        {
            "type": "text",
            "text": "Summarize the revenue bridge chart and footnotes on pages 3 through 7.",
        },
    ],
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const uploadedDoc = await ai.files.upload({
  file: "quarterly_report.pdf",
  config: { mimeType: "application/pdf" },
});

const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    {
      type: "document",
      uri: uploadedDoc.uri,
      mime_type: "application/pdf",
      resolution: "high",
      processing: {
        type: "static",
        page_options: {
          start_page: 3,
          end_page: 7,
          content_layers: ["page_image"],
        },
      },
    },
    {
      type: "text",
      text: "Summarize the revenue bridge chart and footnotes on pages 3 through 7.",
    },
  ],
});

console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.DocumentMediaProcessing;
import com.google.genai.gaos.models.interactions.DocumentProcessing;
import com.google.genai.gaos.models.interactions.DocumentStaticMediaProcessing;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.MediaResolution;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.PageProcessingOptions;
import com.google.genai.gaos.models.interactions.PageProcessingOptionsContentLayer;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.File;
import com.google.genai.types.UploadFileConfig;
import java.util.List;

Client client = new Client();

File uploadedDoc =
    client.files.upload(
        new java.io.File("quarterly_report.pdf"),
        UploadFileConfig.builder().mimeType("application/pdf").build());

List<Content> content =
    List.of(
        DocumentContent.builder()
            .uri(uploadedDoc.uri().orElse(""))
            .mimeType(DocumentContentMimeType.APPLICATION_PDF)
            .resolution(MediaResolution.HIGH)
            .processing(
                DocumentProcessing.of(
                    DocumentMediaProcessing.of(
                        DocumentStaticMediaProcessing.builder()
                            .pageOptions(
                                PageProcessingOptions.builder()
                                    .startPage(3)
                                    .endPage(7)
                                    .contentLayers(
                                        List.of(PageProcessingOptionsContentLayer.PAGE_IMAGE))
                                    .build())
                            .build())))
            .build(),
        TextContent.builder()
            .text("Summarize the revenue bridge chart and footnotes on pages 3 through 7.")
            .build());

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.ofContent(content))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().orElseThrow();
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
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    uploadedDoc, err := client.Files.UploadFromPath(ctx, "quarterly_report.pdf", &genai.UploadFileConfig{
        MIMEType: "application/pdf",
    })
    if err != nil {
        log.Fatal(err)
    }

    contents := []interactions.Content{
        interactions.NewContent(interactions.DocumentContent{
            URI:        genai.Ptr(uploadedDoc.URI),
            MimeType:   interactions.DocumentContentMimeTypeApplicationPdf.ToPointer(),
            Resolution: interactions.MediaResolutionHigh.ToPointer(),
            Processing: genai.Ptr(interactions.NewDocumentProcessing(
                interactions.NewDocumentMediaProcessing(interactions.DocumentStaticMediaProcessing{
                    PageOptions: &interactions.PageProcessingOptions{
                        StartPage: genai.Ptr(3),
                        EndPage:   genai.Ptr(7),
                        ContentLayers: []interactions.PageProcessingOptionsContentLayer{
                            interactions.PageProcessingOptionsContentLayerPageImage,
                        },
                    },
                }),
            )),
        }),
        interactions.NewContent(interactions.TextContent{
            Text: "Summarize the revenue bridge chart and footnotes on pages 3 through 7.",
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: genai.Ptr(interactions.NewInteractionsInput(contents)),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {
        "type": "document",
        "uri": "https://generativelanguage.googleapis.com/v1beta/files/FILE_ID",
        "mime_type": "application/pdf",
        "resolution": "high",
        "processing": {
          "type": "static",
          "page_options": {
            "start_page": 3,
            "end_page": 7,
            "content_layers": ["page_image"]
          }
        }
      },
      {
        "type": "text",
        "text": "Summarize the revenue bridge chart and footnotes on pages 3 through 7."
      }
    ]
  }'
```

:::


### 选择电子表格标签和单元格区域

使用 `processing.spreadsheet_options` 选择电子表格中的标签、单元格区域和层。所有字段都是可选的。

| 选项 | 说明 |
| --- | --- |
| `sheet_index` | 工作表在标签顺序中的位置（从 1 开始）。省略则包含所有工作表，每个工作表最多 50,000 个单元格。值为 0 或更小，或超过工作表数量，会返回无效参数错误。 |
| `visible_cells` | 采用 A1 表示法的单元格或区域，例如 A1:G40 或 B5。会将所有选定的层裁剪到该区域。 |
| `content_layers` | 要提取的层列表：`data` 表示求值后的值，`formulas` 表示原始公式，`visual` 表示图表和版式的渲染快照。默认为 `data` 和 `formulas`。 |
| `resolution` | 包含 `visual` 层时，在外层文档块上设置为 `low`、`medium`（默认）或 `high`。 |


:::tabs

@tab Python

```python
from google import genai

client = genai.Client()

workbook = client.files.upload(file="financial_model.xlsx")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "document",
            "uri": workbook.uri,
            "mime_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            "resolution": "high",
            "processing": {
                "type": "static",
                "spreadsheet_options": {
                    "sheet_index": 2,
                    "visible_cells": "A1:H50",
                    "content_layers": ["data", "formulas", "visual"],
                },
            },
        },
        {
            "type": "text",
            "text": "Audit the EBITDA formulas and chart in Sheet 2 (A1:H50).",
        },
    ],
)

print(interaction.output_text)
```

@tab JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const workbook = await ai.files.upload({
  file: "financial_model.xlsx",
  config: {
    mimeType:
      "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
  },
});

const interaction = await ai.interactions.create({
  model: "gemini-4-hydrogen",
  input: [
    {
      type: "document",
      uri: workbook.uri,
      mime_type:
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
      resolution: "high",
      processing: {
        type: "static",
        spreadsheet_options: {
          sheet_index: 2,
          visible_cells: "A1:H50",
          content_layers: ["data", "formulas", "visual"],
        },
      },
    },
    {
      type: "text",
      text: "Audit the EBITDA formulas and chart in Sheet 2 (A1:H50).",
    },
  ],
});

console.log(interaction.output_text);
```

@tab Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.DocumentContent;
import com.google.genai.gaos.models.interactions.DocumentContentMimeType;
import com.google.genai.gaos.models.interactions.DocumentMediaProcessing;
import com.google.genai.gaos.models.interactions.DocumentProcessing;
import com.google.genai.gaos.models.interactions.DocumentStaticMediaProcessing;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.MediaResolution;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.SpreadsheetProcessingOptions;
import com.google.genai.gaos.models.interactions.SpreadsheetProcessingOptionsContentLayer;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.File;
import com.google.genai.types.UploadFileConfig;
import java.util.List;

Client client = new Client();

File workbook =
    client.files.upload(
        new java.io.File("financial_model.xlsx"),
        UploadFileConfig.builder()
            .mimeType("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
            .build());

List<Content> content =
    List.of(
        DocumentContent.builder()
            .uri(workbook.uri().orElse(""))
            .mimeType(
                DocumentContentMimeType
                    .APPLICATION_VND_OPENXMLFORMATS_OFFICEDOCUMENT_SPREADSHEETML_SHEET)
            .resolution(MediaResolution.HIGH)
            .processing(
                DocumentProcessing.of(
                    DocumentMediaProcessing.of(
                        DocumentStaticMediaProcessing.builder()
                            .spreadsheetOptions(
                                SpreadsheetProcessingOptions.builder()
                                    .sheetIndex(2)
                                    .visibleCells("A1:H50")
                                    .contentLayers(
                                        List.of(
                                            SpreadsheetProcessingOptionsContentLayer.DATA,
                                            SpreadsheetProcessingOptionsContentLayer.FORMULAS,
                                            SpreadsheetProcessingOptionsContentLayer.VISUAL))
                                    .build())
                            .build())))
            .build(),
        TextContent.builder()
            .text("Audit the EBITDA formulas and chart in Sheet 2 (A1:H50).")
            .build());

CreateModelInteraction params =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-4-hydrogen"))
        .input(InteractionsInput.ofContent(content))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().orElseThrow();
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
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }

    workbook, err := client.Files.UploadFromPath(ctx, "financial_model.xlsx", &genai.UploadFileConfig{
        MIMEType: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    })
    if err != nil {
        log.Fatal(err)
    }

    contents := []interactions.Content{
        interactions.NewContent(interactions.DocumentContent{
            URI:        genai.Ptr(workbook.URI),
            MimeType:   interactions.DocumentContentMimeTypeApplicationVndOpenxmlformatsOfficedocumentSpreadsheetmlSheet.ToPointer(),
            Resolution: interactions.MediaResolutionHigh.ToPointer(),
            Processing: genai.Ptr(interactions.NewDocumentProcessing(
                interactions.NewDocumentMediaProcessing(interactions.DocumentStaticMediaProcessing{
                    SpreadsheetOptions: &interactions.SpreadsheetProcessingOptions{
                        SheetIndex:   genai.Ptr(2),
                        VisibleCells: genai.Ptr("A1:H50"),
                        ContentLayers: []interactions.SpreadsheetProcessingOptionsContentLayer{
                            interactions.SpreadsheetProcessingOptionsContentLayerData,
                            interactions.SpreadsheetProcessingOptionsContentLayerFormulas,
                            interactions.SpreadsheetProcessingOptionsContentLayerVisual,
                        },
                    },
                }),
            )),
        }),
        interactions.NewContent(interactions.TextContent{
            Text: "Audit the EBITDA formulas and chart in Sheet 2 (A1:H50).",
        }),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-4-hydrogen"),
            Input: genai.Ptr(interactions.NewInteractionsInput(contents)),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction != nil && res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

@tab REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": [
      {
        "type": "document",
        "uri": "https://generativelanguage.googleapis.com/v1beta/files/WORKBOOK_FILE_ID",
        "mime_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "resolution": "high",
        "processing": {
          "type": "static",
          "spreadsheet_options": {
            "sheet_index": 2,
            "visible_cells": "A1:H50",
            "content_layers": ["data", "formulas", "visual"]
          }
        }
      },
      {
        "type": "text",
        "text": "Audit the EBITDA formulas and chart in Sheet 2 (A1:H50)."
      }
    ]
  }'
```

:::


## 技术细节

### 限制与规模

* 文件大小与长度：每个文件最大 50 MB，每个 PDF 最多 1,000 页，每个 Office 或 OpenDocument 文件最多 2,000 页或幻灯片。这些限制同时适用于内联数据和 Files API 上传，并且即使进行切片，也适用于完整的上传文件。
* 电子表格：每个工作表最多 50,000 个单元格。
* 页面图像渲染：Gemini 会将 PDF 和 Office 页面渲染为 200 万像素的图像（288 DPI），同时保持纵横比。输入像素尺寸不会改变 token 成本；请使用 `resolution` 控制 token 预算和细节程度。
* 其他文本格式：TXT、Markdown、HTML 和 XML 等纯文本文件仅作为文本提取，不包含版式、格式或图表。所有输入选项请参阅[文件输入方式](/docs/file-input-methods)。

### Tokens 与计费

* Gemini 4 和 Gemini 3 模型：页面图像 token 数取决于 `resolution`。在 `low` 下每页约 280 个 tokens，`medium`（默认）下约 560 个，`high` 下约 1,120 个。详情请参阅[媒体分辨率](/docs/media-resolution)。
* Gemini 2.5 模型：每页固定 258 个 tokens。
* PDF 原生文本与用量报告：对于不带 `processing` 选项的默认 PDF 处理，嵌入的 PDF 文本会与页面图像一起提取，不额外收取 token 费用。页面图像 tokens 会出现在 `usage.input_tokens_by_modality` 中的 `image` 模态下。
* 切片计费：设置 `processing` 选项后，Gemini 仅对发送给模型的选定页面、工作表和内容层进行计数和计费。

## 最佳实践

* 上传前将页面旋转到正确的方向。
* 避免模糊的扫描件或对比度低的页面。
* 发送单个页面时，请将文本提示词放在文档之后。

## 后续步骤

如需了解更多信息，请参阅以下资源：

* [文件提示词策略](/docs/files#prompt-guide)：Gemini API 支持使用文本、图像、音频和视频数据进行提示，这也称为多模态提示。

* [系统指令](/docs/text-generation#system-instructions)：系统指令让你可以根据具体需求和用例引导模型的行为。
