#!/usr/bin/env python3
"""从上游 llms.txt 生成与官方一致的 Docs / API 参考双目录与全量路由清单。"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SRC = ROOT / "upstream" / "src"
LLMS = SRC / "llms.txt"
TITLES = json.loads((CONTENT / "titles.json").read_text(encoding="utf-8"))

DOC_SECTIONS = [
    ("start", "开始使用", [
        "/docs", "/docs/get-started", "/docs/api-key", "/docs/pricing",
        "/docs/coding-agents", "/docs/agent-setup-prompt", "/docs/cli",
    ]),
    ("models", "模型", [
        "/docs/models", "/docs/choosing-a-model", "/docs/latest-model",
        "/docs/whats-new-gemini-4-neon", "/docs/whats-new-gemini-4-carbon",
        "/docs/whats-new-gemini-4-hydrogen", "/docs/whats-new-gemini-4-argon",
        "/docs/whats-new-gemini-3.8", "/docs/whats-new-gemini-3.7",
        "/docs/whats-new-gemini-3.6", "/docs/whats-new-gemini-3.5",
    ]),
    ("capabilities", "核心能力", [
        "/docs/text-generation", "/docs/image-understanding", "/docs/video",
        "/docs/video-understanding", "/docs/document-processing", "/docs/audio",
        "/docs/thinking", "/docs/thought-signatures", "/docs/structured-output",
        "/docs/function-calling", "/docs/long-context", "/docs/long-decode",
        "/docs/image-generation", "/docs/imagen", "/docs/veo",
        "/docs/speech-generation", "/docs/voice-design", "/docs/voice-replication",
        "/docs/voice-remixing", "/docs/transcribe", "/docs/embeddings",
        "/docs/music-generation", "/docs/realtime-music-generation",
        "/docs/lyria-prompt-guide", "/docs/omni", "/docs/decisions-api",
        "/docs/genie", "/docs/genie-prompting", "/docs/robotics-overview",
        "/docs/robotics-spatial", "/docs/robotics-agentic",
        "/docs/robotics-orchestration", "/docs/robotics-streaming",
        "/docs/robotics-video-progress",
    ]),
    ("agents", "智能体", [
        "/docs/agents", "/docs/managed-agents-quickstart", "/docs/antigravity-agent",
        "/docs/custom-agents", "/docs/agent-environment", "/docs/agent-credentials",
        "/docs/agent-hooks", "/docs/deep-research",
    ]),
    ("tools", "工具", [
        "/docs/tools", "/docs/google-search", "/docs/maps-grounding",
        "/docs/code-execution", "/docs/url-context", "/docs/computer-use",
        "/docs/file-search", "/docs/tool-retrieval", "/docs/tool-combination",
    ]),
    ("live", "Live API", [
        "/docs/live-api", "/docs/live-api/live-translate",
        "/docs/live-api/get-started-sdk", "/docs/live-api/get-started-websocket",
        "/docs/live-api/capabilities", "/docs/live-api/thinking",
        "/docs/live-api/live-transcribe", "/docs/live-api/tools",
        "/docs/live-api/session-management", "/docs/live-api/ephemeral-tokens",
        "/docs/live-api/best-practices",
    ]),
    ("optimization", "优化", [
        "/docs/optimization", "/docs/batch-api", "/docs/webhooks",
        "/docs/flex-inference", "/docs/priority-inference", "/docs/caching",
    ]),
    ("guides", "指南", [
        "/docs/interactions-overview", "/docs/streaming", "/docs/background-execution",
        "/docs/mid-conversation-instructions", "/docs/file-input-methods",
        "/docs/files", "/docs/openai", "/docs/media-resolution", "/docs/tokens",
        "/docs/prompting-strategies",
    ]),
    ("logs-safety", "日志与安全", [
        "/docs/logs-datasets", "/docs/logs-policy",
        "/docs/safety-settings", "/docs/safety-guidance",
    ]),
    ("frameworks", "框架集成", [
        "/docs/langgraph-example", "/docs/crewai-example", "/docs/llama-index",
        "/docs/vercel-ai-sdk-example", "/docs/temporal-example",
    ]),
    ("studio", "Google AI Studio", [
        "/docs/ai-studio", "/docs/ai-studio-quickstart", "/docs/aistudio-agents",
        "/docs/aistudio-build-mode", "/docs/aistudio-fullstack", "/docs/aistudio-android",
        "/docs/aistudio-deploying", "/docs/aistudio-custom-domains",
        "/docs/google-ai-plans", "/docs/google-ai-plan-in-other-apps",
        "/docs/google-ai-ultra-coding-app-interest", "/docs/workspace",
        "/docs/troubleshoot-ai-studio", "/docs/learnlm",
    ]),
    ("resources", "资源", [
        "/docs/changelog", "/docs/deprecations", "/docs/libraries",
        "/docs/migrate", "/docs/migrate-to-interactions",
        "/docs/interactions-breaking-changes-may-2026", "/docs/rate-limits",
        "/docs/billing", "/docs/verification", "/docs/troubleshooting",
        "/docs/api-errors", "/docs/partner-integration", "/docs/migrate-to-cloud",
        "/docs/oauth", "/docs/terms", "/docs/terms-archive",
    ]),
    ("policies", "政策", [
        "/docs/available-regions", "/docs/usage-policies",
        "/docs/feedback-policies", "/docs/documentation-policy",
    ]),
]

API_GROUPS = [
    ("api-start", "API 参考", ["/api-reference", "/api-reference/api-versions", "/api-reference/all-methods"]),
    ("interactions", "Interactions API", ["/api-reference/interactions-api"]),
    ("generate-content", "GenerateContent（旧版）", ["/api-reference/generate-content"]),
    ("live", "Live API", ["/api-reference/live"]),
    ("live-music", "Live Music API", ["/api-reference/live-music"]),
    ("agents", "智能体（Agents）", ["/api-reference/agents"]),
    ("environments", "环境（Environments）", ["/api-reference/environments"]),
    ("triggers", "触发器（Triggers）", ["/api-reference/triggers"]),
    ("webhooks", "Webhooks", ["/api-reference/webhooks"]),
    ("credentials", "凭证（Credentials）", ["/api-reference/credentials"]),
    ("files", "Files API", ["/api-reference/files"]),
    ("file-search", "文件搜索（File Search）", ["/api-reference/file-search"]),
    ("caching", "上下文缓存（Caching）", ["/api-reference/caching"]),
    ("embeddings", "嵌入（Embeddings）", ["/api-reference/embeddings"]),
    ("batch-api", "Batch API", ["/api-reference/batch-api"]),
    ("tokens", "Token 计数", ["/api-reference/tokens"]),
    ("voices", "语音（Voices）", ["/api-reference/voices"]),
    ("models", "模型（Models）", ["/api-reference/models"]),
    ("decisions", "决策（Decisions）", ["/api-reference/decisions"]),
]

API_RESOURCE_CN = {
    "interactions-api": "交互",
    "generate-content": "内容",
    "live": "Live 会话",
    "live-music": "Live Music 会话",
    "agents": "智能体",
    "environments": "环境",
    "triggers": "触发器",
    "webhooks": "Webhook",
    "credentials": "凭证",
    "files": "文件",
    "file-search/file-search-stores": "文件搜索存储",
    "file-search/documents": "文件搜索文档",
    "caching": "缓存内容",
    "embeddings": "嵌入",
    "batch-api": "批处理任务",
    "tokens": "Token",
    "voices": "语音",
    "models": "模型",
    "decisions": "决策",
}

API_METHOD_TITLES = {
    "create-interaction": "创建交互",
    "cancel-interaction-by-id": "取消交互",
    "get-interaction-by-id": "获取交互",
    "delete-interaction": "删除交互",
    "generate-content": "生成内容",
    "stream-generate-content": "流式生成内容",
    "create-token": "创建临时令牌",
    "bidi-generate-content": "建立 Live 会话",
    "bidi-generate-music": "建立 Live Music 会话",
    "create-agent": "创建智能体",
    "list-agents": "列出智能体",
    "get-agent": "获取智能体",
    "delete-agent": "删除智能体",
    "create-environment": "创建环境",
    "list-environments": "列出环境",
    "get-environment-files": "获取环境文件列表",
    "get-environment": "获取环境",
    "start-environment-file-upload": "开始上传环境文件",
    "delete-environment": "删除环境",
    "create-trigger": "创建触发器",
    "run-trigger": "运行触发器",
    "list-triggers": "列出触发器",
    "get-trigger": "获取触发器",
    "list-trigger-executions": "列出触发器执行记录",
    "update-trigger": "更新触发器",
    "delete-trigger": "删除触发器",
    "create-webhook": "创建 Webhook",
    "ping-webhook": "测试 Webhook",
    "rotate-signing-secret": "轮换签名密钥",
    "list-webhooks": "列出 Webhook",
    "get-webhook": "获取 Webhook",
    "update-webhook": "更新 Webhook",
    "delete-webhook": "删除 Webhook",
    "create-credential": "创建凭证",
    "list-credentials": "列出凭证",
    "get-credential": "获取凭证",
    "update-credential": "更新凭证",
    "delete-credential": "删除凭证",
    "get-file": "获取文件",
    "list-files": "列出文件",
    "delete-file": "删除文件",
    "register-files": "注册文件",
    "create-file": "创建文件",
    "create-file-search-store": "创建文件搜索存储",
    "delete-file-search-store": "删除文件搜索存储",
    "get-file-search-store": "获取文件搜索存储",
    "list-file-search-stores": "列出文件搜索存储",
    "import-file": "导入文件",
    "get-file-search-store-operation": "获取存储操作状态",
    "get-file-search-store-upload-operation": "获取上传操作状态",
    "upload-to-file-search-store": "上传到文件搜索存储",
    "delete-document": "删除文档",
    "get-document": "获取文档",
    "list-documents": "列出文档",
    "create-cached-content": "创建缓存内容",
    "list-cached-contents": "列出缓存内容",
    "get-cached-content": "获取缓存内容",
    "update-cached-content": "更新缓存内容",
    "delete-cached-content": "删除缓存内容",
    "embed-content": "生成嵌入",
    "batch-embed-contents": "批量生成嵌入",
    "async-batch-embed-content": "异步批量生成嵌入",
    "batch-generate-content": "批量生成内容",
    "get-batch": "获取批处理任务",
    "list-batches": "列出批处理任务",
    "cancel-batch": "取消批处理任务",
    "delete-batch": "删除批处理任务",
    "update-generate-content-batch": "更新内容批处理",
    "update-embed-content-batch": "更新嵌入批处理",
    "count-tokens": "计算 Token 数",
    "create-voice": "创建语音",
    "list-voices": "列出语音",
    "get-voice": "获取语音",
    "delete-voice": "删除语音",
    "get-model": "获取模型",
    "list-models": "列出模型",
    "create-decision": "创建决策",
    "api-versions": "API 版本",
    "all-methods": "全部方法",
}


def normalize(text: str) -> str:
    text = re.sub(r"\s*\{%.*?%\}\s*", "", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_llms() -> list[dict]:
    entries = []
    current = ""
    for line in LLMS.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
        match = re.match(r"- \[([^\]]+)\]\((https://aistudio\.google\.com[^)]+)\):?\s*(.*)", line)
        if not match:
            continue
        url = match.group(2)
        if "?" in url:
            continue
        path = re.sub(r"\.md$", "", url.split("https://aistudio.google.com", 1)[1])
        path = re.sub(r"/index$", "", path)
        path = path.rstrip("/") or "/"
        entries.append({
            "title": match.group(1).strip(),
            "path": path,
            "section": current,
            "desc": match.group(3).strip(),
        })
    dedup: dict[str, dict] = {}
    for entry in entries:
        dedup.setdefault(entry["path"], entry)
    return dedup


def upstream_h1(path: str) -> str:
    if path == "/docs":
        fp = SRC / "docs.md"
    elif path.startswith("/api-reference"):
        rel = path.lstrip("/")
        fp = SRC / (rel + ".md")
    else:
        fp = SRC / (path.lstrip("/") + ".md")
    if not fp.exists():
        return ""
    for line in fp.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return normalize(line[2:])
    return ""


def source_md(path: str) -> str:
    if path == "/docs":
        return "/docs.md"
    if path == "/docs/terms-archive":
        return "/docs/terms-archive/index.md"
    return path + ".md"


def content_key(path: str, book: str) -> str:
    if book == "docs":
        key = path[len("/docs"):].strip("/")
        return key or "home"
    key = path[len("/api-reference"):].strip("/")
    if key.endswith("/index"):
        key = key[: -len("/index")]
    return key or "home"


API_SERVICE_TITLES = {
    "agents": "智能体概览",
    "batch-api": "Batch API 概览",
    "caching": "上下文缓存概览",
    "credentials": "凭证概览",
    "decisions": "决策概览",
    "embeddings": "嵌入概览",
    "environments": "环境概览",
    "files": "Files API 概览",
    "generate-content": "GenerateContent 概览",
    "interactions-api": "Interactions API 概览",
    "live": "Live API 概览",
    "live-music": "Live Music API 概览",
    "models": "模型服务概览",
    "tokens": "Token 计数概览",
    "triggers": "触发器概览",
    "voices": "语音概览",
    "webhooks": "Webhooks 概览",
    "file-search/file-search-stores": "文件搜索存储概览",
    "file-search/documents": "文件搜索文档概览",
}


def api_title(path: str, upstream_title: str) -> str:
    rel = path[len("/api-reference"):].strip("/")
    if not rel:
        return "API 参考"
    parts = rel.split("/")
    seg = parts[-1]
    if seg in API_METHOD_TITLES:
        return API_METHOD_TITLES[seg]
    if rel in API_SERVICE_TITLES:
        return API_SERVICE_TITLES[rel]
    if len(parts) <= 2 and "Overview" in upstream_title:
        return "概览"
    title = TITLES.get(path)
    if title:
        return title
    return normalize(upstream_title) or seg


def api_group_match(path: str, prefixes: list[str]) -> bool:
    for pre in prefixes:
        if pre == "/api-reference":
            if path == pre:
                return True
        elif path == pre or path.startswith(pre + "/"):
            return True
    return False


def main() -> int:
    entries = parse_llms()
    docs_paths = {p for p in entries if p == "/docs" or p.startswith("/docs/")}
    api_paths = {p for p in entries if p == "/api-reference" or p.startswith("/api-reference/")}
    # terms-archive 未出现在 llms 正文，但确属上游页面
    if (SRC / "docs/terms-archive/index.md").exists():
        docs_paths.add("/docs/terms-archive")

    docs_items: list[dict] = []
    seen: set[str] = set()

    def make_doc(path: str) -> dict:
        meta = entries.get(path, {})
        title = TITLES.get(path) or normalize(meta.get("title", "")) or upstream_h1(path) or path
        if path.startswith("/docs/models/") and path not in TITLES:
            h1 = upstream_h1(path)
            if h1:
                title = re.sub(r"\s+specs$", " 规格", h1)
        return {
            "slug": content_key(path, "docs"),
            "title": title,
            "path": path,
            "source": source_md(path),
            "upstream_title": normalize(meta.get("title", "")),
        }

    nav_sections = []
    for sid, title, paths in DOC_SECTIONS:
        items = []
        for p in paths:
            if p not in docs_paths:
                print(f"WARN 缺少上游页面: {p}", file=sys.stderr)
                continue
            item = make_doc(p)
            items.append(item)
            docs_items.append(item)
            seen.add(p)
        nav_sections.append({"id": sid, "title": title, "items": items})

    model_items = []
    for p in sorted(docs_paths - seen):
        if not p.startswith("/docs/models/"):
            print(f"WARN 未分组页面: {p}", file=sys.stderr)
        item = make_doc(p)
        item["hidden"] = True
        model_items.append(item)
        docs_items.append(item)

    (CONTENT / "nav.json").write_text(
        json.dumps({"sections": nav_sections}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )

    pages_index = docs_items
    (CONTENT / "pages-index.json").write_text(
        json.dumps({"pages": pages_index}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )

    api_items: list[dict] = []
    api_sections = []
    for sid, title, prefixes in API_GROUPS:
        items = []
        for p in sorted(api_paths):
            if api_group_match(p, prefixes):
                if any(p == it["path"] for it in api_items):
                    continue
                meta = entries.get(p, {})
                item = {
                    "slug": content_key(p, "api"),
                    "title": api_title(p, meta.get("title", "")),
                    "path": p,
                    "source": source_md(p),
                    "upstream_title": normalize(meta.get("title", "")),
                }
                items.append(item)
                api_items.append(item)
        # 组内排序：概览优先，其余按上游标题顺序
        def sort_key(it):
            return (0 if it["slug"] == (prefixes[0][len("/api-reference"):].strip("/")) else 1, it["path"])
        items.sort(key=sort_key)
        api_sections.append({"id": sid, "title": title, "items": items})

    missing_api = api_paths - {it["path"] for it in api_items}
    for p in sorted(missing_api):
        print(f"WARN API 未分组: {p}", file=sys.stderr)

    (CONTENT / "api-nav.json").write_text(
        json.dumps({"sections": api_sections}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )
    (CONTENT / "api-pages-index.json").write_text(
        json.dumps({"pages": api_items}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )

    have_docs = {it["slug"] for it in docs_items if (CONTENT / "pages" / f"{it['slug']}.md").exists()}
    have_api = {it["slug"] for it in api_items if (CONTENT / "api-pages" / f"{it['slug']}.md").exists()}
    print(f"docs: {len(docs_items)} (可见 {len(docs_items) - len(model_items)} / 隐藏模型 {len(model_items)})")
    print(f"api:  {len(api_items)}")
    print(f"已有中文内容: docs {len(have_docs)} / api {len(have_api)}")
    print(f"待补文档页: {len(docs_items) - len(have_docs)}")
    (CONTENT / "inventory-report.json").write_text(
        json.dumps({
            "docs_total": len(docs_items),
            "docs_hidden_models": len(model_items),
            "api_total": len(api_items),
            "docs_missing_content": [it["path"] for it in docs_items if it["slug"] not in have_docs],
            "api_missing_content": [it["path"] for it in api_items if it["slug"] not in have_api],
        }, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
