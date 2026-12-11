# AI Studio 文档 · 中文站

参考 [Google AI Studio Docs](https://aistudio.google.com/docs) 与 [API reference](https://aistudio.google.com/api-reference) 构建的中文镜像站：两个入口分别镜像为本地 `/docs` 与 `/api-reference`，页面路径与上游一一对应（文档 203 页 + API 参考 100 页）。内容以 Markdown 维护，并由每日定时任务扫描上游变化。

> **非官方项目**。本站与 Google 无关联。中文内容为官方英文文档的**社区逐页翻译**（代码、标识符与 URL 保持原样）；Gemini、Google AI Studio 是 Google LLC 的商标。上游文档的版权归 Google 所有，引用与再分发请遵守其许可条款。

## 特性

- **UI 还原**：Google 风格顶栏、圆形按钮、胶囊 Tab、模型卡片、代码块（语言标签 + 复制 + 轻量语法高亮）、抽屉导航、搜索面板（Ctrl / ⌘ + K）、明暗主题、右侧「本页目录」滚动高亮、上一页 / 下一页。
- **双书镜像**：`/docs` 镜像上游 Docs（含 64 个隐藏模型规格页），`/api-reference` 镜像上游 API 参考（19 个服务分组、100 个页面），两套侧边导航、翻页与顶栏激活态彼此独立。
- **Markdown 内容管理**：`content/pages/*.md` + `content/api-pages/*.md`，导航由 `nav.json` / `api-nav.json` 驱动，构建器零依赖（仅 Python 标准库）。
- **搜索**：构建时生成 `search.json`，前端本地检索标题、章节与正文。
- **对智能体友好**：生成 `llms.txt`，每页输出 `index.md` 原文（对应官方站点的「View page in Markdown」）。
- **每日同步**：`scripts/sync_upstream.py` 拉取上游 `llms.txt` 与页面 Markdown，SHA-256 比对，生成 diff 与待审校队列；不自动覆盖中文内容。

## 快速开始

要求：Python 3.10+（无需 Node、无需安装依赖）。

```bash
# 构建站点到 dist/
python build.py

# 本地预览（支持 clean URL）
python serve.py
# 文档:        http://localhost:8080/docs/
# API 参考:    http://localhost:8080/api-reference/
# 根入口:      http://localhost:8080/（跳转到 /docs/）
```

部署：把 `dist/` 上传到任意静态托管（GitHub Pages、Cloudflare Pages、S3、Nginx）。
若部署在子路径，构建时指定：

```bash
python build.py --base /repo-name
```

## 目录结构

```text
content/
  nav.json            Docs 侧边导航（章节 → 页面）
  api-nav.json        API reference 侧边导航（服务分组 → 方法页）
  pages-index.json    Docs 全量页面清单（含 64 个隐藏模型规格页）
  api-pages-index.json API 参考全量页面清单（100 页）
  home.json           Docs 首页结构化数据（hero、快捷代码、模型卡片、能力 Tab）
  api-reference.md    API 参考首页（/api-reference）
  pages/<slug>.md     Docs 各页中文内容（支持子目录，如 pages/live-api/*.md）
  api-pages/<slug>.md API 参考各页中文内容（字段/方法逐句完整翻译）
assets/
  style.css  app.js  favicon.svg
build.py              静态站点构建器
serve.py              本地预览服务器（clean URL / 404）
scripts/
  sync_upstream.py    上游同步（两个入口 / 指纹比对 / diff / 审校队列）
  build_inventory.py  解析 llms.txt，生成两本书的导航与页面清单
  convert_upstream.py 上游标记机械转换为本站 Markdown 语法（staging 产物）
  make_batches.py     按体积均衡生成翻译批次清单（staging/assignments）
  check_translation.py 单页翻译校验（代码/表格/标题/链接/英文残留）
  audit_all.py        全站翻译校验（按批次清单逐页跑 check_translation）
  join_parts.py       合并超长页面的分片译文
  gen_model_pages.py  从模型快照生成 64 个模型规格页
  gen_api_pages.py    从 API 快照生成 99 个 API 参考页
  fetch_ingest.py     浏览器抓取接收器（受限网络下的手动采集通道）
  sync-daily.bat      Windows 计划任务入口
staging/              翻译暂存区（docs/ api/ models/ 转换稿 + 批次清单）
upstream/src/         上游 Markdown 全量快照（303 页，同步基线来源）
upstream/             同步产物（快照、diff、队列、状态报告）
dist/                 构建输出
```

## 内容维护

### 翻译工作流（全量同步上游）

页面内容为上游英文文档的逐页完整翻译，代码、标识符、URL 保持原样。流水线：

```bash
# 1. 机械转换：上游自定义标记 → 本站语法，保留全部代码块/表格/结构
python scripts/convert_upstream.py

# 2. 人工/智能体逐页翻译 staging/<book>/*.md → content 对应文件

# 3. 逐页校验：代码块逐字一致、表格行列、标题级别、链接目标
python scripts/check_translation.py staging/docs/<slug>.md content/pages/<slug>.md

# 4. 构建
python build.py
```

`staging/assignments/*.json` 是翻译批次清单；超长页面可分片写入后用 `scripts/join_parts.py` 合并。

### 新增页面

1. 在 `content/nav.json` 的对应章节添加条目：

```json
{ "slug": "my-page", "title": "我的页面", "path": "/docs/my-page", "source": "/docs/my-page" }
```

2. 新建 `content/pages/my-page.md`：

```markdown
---
title: 我的页面
description: 页面摘要，用于搜索结果与 SEO。
updated: 2026-12-11
---

正文……
```

3. 运行 `python build.py`。

### 支持的 Markdown 语法

除标题、列表、表格、引用、链接、行内代码与代码块外，还支持：

- **代码标签页**：

  ````markdown
  :::tabs
  @tab Python
  ```python
  print("hi")
  ```
  @tab JavaScript
  ```javascript
  console.log("hi");
  ```
  :::
  ````

- **提示块**：`:::note`、`:::tip`、`:::warning`、`:::important`，可自定义标题：`:::note 标题`。
- **链接卡片**：

  ```markdown
  :::cards
  - [快速开始](/docs/get-started) — 五分钟完成第一次调用。
  :::
  ```

- 站内链接写 `/docs/<路径>`，构建时自动补全尾斜杠并支持 `--base` 子路径。

## 每日同步上游

### 工作原理

1. 读取 `content/nav.json`、`api-nav.json` 与两个页面清单，得到 Docs 与 API reference 两本书的「中文页面 → 上游路径」映射（303 页）。
2. 拉取 `https://aistudio.google.com/llms.txt`，比对两个入口的页面清单，发现新增 / 移除页面。
3. 逐页拉取 Markdown 版本（官方每页均提供 `.md`），失败时回退抓取 HTML 并提取正文。
4. 以 SHA-256 与 `upstream/manifest.json` 比对（首次运行自动用 `upstream/src` 快照播种基线）：
   - **内容变化**：保存快照、生成 unified diff，写入 `upstream/changes/queue.json`（`status: pending`）；
   - **页面新增 / 移除**：作为独立条目进入队列。
5. 同步任务**不会改动** `content/` 下的中文页面。人工审校 diff、更新中文内容后，将队列条目标记为 `reviewed` 并重新运行 `python build.py`。

### 手动运行

```bash
python scripts/sync_upstream.py               # 全量同步
python scripts/sync_upstream.py --dry-run     # 只检查，不写文件
python scripts/sync_upstream.py --page pricing
```

可选环境变量：
- `UPSTREAM_COOKIE`：上游需要登录时提供 Cookie；
- `UPSTREAM_UA`：自定义 User-Agent。

产物：
- `upstream/snapshots/<book>/<slug>.md`：上游快照（book 为 docs / api）；
- `upstream/changes/<日期>/<book>__<slug>.diff`：变更 diff；
- `upstream/changes/queue.json`：待审校队列；
- `upstream/status/latest.json`：最近一次运行报告。

### 每天定时执行

**GitHub Actions（推荐，已配置）**：`.github/workflows/sync-docs.yml` 每天北京时间 09:00 运行，提交快照与队列，并上传状态报告为构建产物。如需访问受限页面，在仓库 Secrets 中配置 `UPSTREAM_COOKIE`。

**Windows 任务计划程序**：

```bat
schtasks /Create /TN "AIStudioDocsCN-Sync" ^
  /TR "\"C:\Windows\py.exe\" \"C:\path\to\scripts\sync_upstream.py\"" ^
  /SC DAILY /ST 09:00
```

或使用批处理入口（自动记录日志）：

```bat
schtasks /Create /TN "AIStudioDocsCN-Sync" ^
  /TR "\"C:\path\to\scripts\sync-daily.bat\"" ^
  /SC DAILY /ST 09:00
```

**Linux / macOS cron**：

```cron
0 9 * * * cd /path/to/site && /usr/bin/python3 scripts/sync_upstream.py >> upstream/sync.log 2>&1
```

### 审校流程建议

1. 查看 `upstream/status/latest.json` 确认变更清单。
2. 阅读 `changes/<日期>/*.diff`，判断影响范围。
3. 更新对应 `content/pages/<slug>.md`：对照新快照逐句翻译更新，并运行 `python scripts/check_translation.py` 校验。
4. 把队列条目 `status` 改为 `reviewed`，重新构建并发布。

## 设计说明

- 顶部：左侧汉堡菜单 + 品牌，中间 `Docs` / `API reference` 胶囊切换，右侧搜索、主题与「获取 API 密钥」。
- 首页：hero + 语言标签快捷示例 + 模型卡片（上下文 / 输出 / 模态）+ 能力 Tab + 分组链接卡片。
- 文档页：信息横幅、标题与摘要、自绘 Markdown 排版、右侧本页目录（≥1360px 显示）、翻页卡片、本地反馈。
- 无障碍：跳过链接、`aria` 标注、抽屉 `inert`、键盘可操作的搜索与 Tab、尊重 `prefers-reduced-motion`。

## 许可

- 站点代码与中文内容：可自行用于学习与内部项目；
- 上游文档文本、模型名称与商标：归 Google LLC 所有，使用请遵循其条款；
- 如需逐字收录上游文档，请先确认其许可协议，并注明来源。
