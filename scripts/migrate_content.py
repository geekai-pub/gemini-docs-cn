#!/usr/bin/env python3
"""一次性迁移：把早期扁平的中文页重命名到上游 slug，并修正站内链接。"""
from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "content" / "pages"

RENAMES = {
    "api-keys": "api-key",
    "video-generation": "veo",
    "text": "text-generation",
    "documents": "document-processing",
    "structured-outputs": "structured-output",
    "agents-overview": "agents",
    "agents-quickstart": "managed-agents-quickstart",
    "building-agents": "custom-agents",
    "tools-overview": "tools",
    "live-overview": "live-api",
    "live-transcription": "live-api/live-transcribe",
    "live-sessions": "live-api/session-management",
    "live-best-practices": "live-api/best-practices",
    "optimization-overview": "optimization",
    "batch": "batch-api",
    "context-caching": "caching",
    "flex-priority": "flex-inference",
    "interactions": "interactions-overview",
    "openai-compatibility": "openai",
    "token-counting": "tokens",
    "prompt-engineering": "prompting-strategies",
    "troubleshoot": "troubleshooting",
}

LINK_MAP = {f"/docs/{old}": f"/docs/{new}" for old, new in RENAMES.items()}
LINK_MAP["/docs/terms-archive/index"] = "/docs/terms-archive"


def rewrite_links(text: str) -> str:
    pattern = re.compile(r"(/docs/)([a-z0-9-]+)(?![\w/-])")

    def repl(match: re.Match) -> str:
        path = match.group(0)
        return LINK_MAP.get(path, path)

    text = pattern.sub(repl, text)
    text = re.sub(r"\(/docs/([a-z0-9-]+)/(?=[)#])", lambda m: f"(/docs/{m.group(1)}", text)
    return text


def main() -> None:
    moved = 0
    for old, new in RENAMES.items():
        source = PAGES / f"{old}.md"
        target = PAGES / f"{new}.md"
        if source.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                print(f"SKIP 目标已存在: {target.name}")
            else:
                shutil.move(str(source), str(target))
                moved += 1
    for path in list(PAGES.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        updated = rewrite_links(text)
        if updated != text:
            path.write_text(updated, encoding="utf-8")
    for extra in (ROOT / "content" / "api-reference.md", ROOT / "content" / "home.json"):
        if extra.exists():
            text = extra.read_text(encoding="utf-8")
            updated = rewrite_links(text)
            if updated != text:
                extra.write_text(updated, encoding="utf-8")
    print(f"迁移完成：移动 {moved} 个文件，链接已重写。")


if __name__ == "__main__":
    main()
