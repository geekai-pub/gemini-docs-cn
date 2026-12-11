#!/usr/bin/env python3
"""AI Studio 文档中文站 —— 零依赖静态站点构建器。

用法:
    python build.py [--base /subpath]

输入:
    content/nav.json     侧边导航（章节 / 页面 / 源地址）
    content/home.json    首页结构化数据
    content/pages/*.md   Markdown 文档（frontmatter + 正文）

输出:
    dist/                静态站点
"""
from __future__ import annotations

import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
PAGES_DIR = CONTENT / "pages"
API_PAGES_DIR = CONTENT / "api-pages"
API_REF_FILE = CONTENT / "api-reference.md"
NAV_FILE = CONTENT / "nav.json"
API_NAV_FILE = CONTENT / "api-nav.json"
DOCS_INDEX_FILE = CONTENT / "pages-index.json"
API_INDEX_FILE = CONTENT / "api-pages-index.json"
ASSETS_DIR = ROOT / "assets"
DIST = ROOT / "dist"
SOURCE_ORIGIN = "https://aistudio.google.com"
SITE_NAME = "AI Studio 文档"

TODAY = date.today().isoformat()
BUILD_BASE = ""
for _arg in sys.argv[1:]:
    if _arg.startswith("--base="):
        BUILD_BASE = _arg.split("=", 1)[1]
if "--base" in sys.argv:
    _idx = sys.argv.index("--base")
    if _idx + 1 < len(sys.argv):
        BUILD_BASE = sys.argv[_idx + 1]
BUILD_BASE = BUILD_BASE.rstrip("/")

VALID_ROUTES: set[str] = set()


def local_route_ok(href: str) -> bool:
    """本地路由是否在镜像范围内；未镜像的页面链接回退到上游原文。"""
    path = href.split("#", 1)[0].split("?", 1)[0]
    if not path.startswith("/"):
        return True
    if path in ("", "/"):
        return True
    if path.startswith("/assets/") or path in ("/llms.txt", "/search.json", "/404.html"):
        return True
    return path.rstrip("/") in VALID_ROUTES


def resolve_local(href: str) -> tuple[str, bool]:
    if href.startswith(("http://", "https://")):
        return href, True
    if href.startswith("/") and not local_route_ok(href):
        return SOURCE_ORIGIN + href, True
    return href, False



def base_url(path: str) -> str:
    if path.startswith(("http://", "https://", "#", "mailto:")):
        return path
    if not path.startswith("/"):
        path = "/" + path
    if path.startswith("/docs/"):
        tail = path[len("/docs/"):]
        if tail and not tail.endswith("/") and "." not in tail.rsplit("/", 1)[-1]:
            path += "/"
    elif path == "/docs":
        path = "/docs/"
    return BUILD_BASE + path


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def esc_attr(text: str) -> str:
    return html.escape(text, quote=True)


def strip_tags(text: str) -> str:
    return re.sub(r"<[^>]+>", "", text)


# ---------------------------------------------------------------------------
# Markdown 解析
# ---------------------------------------------------------------------------

CALLOUT_META = {
    "note": ("说明", "info"),
    "tip": ("提示", "tip"),
    "warning": ("注意", "warning"),
    "important": ("重要", "important"),
}

LANG_LABELS = {
    "python": "Python",
    "py": "Python",
    "javascript": "JavaScript",
    "js": "JavaScript",
    "typescript": "TypeScript",
    "ts": "TypeScript",
    "bash": "Shell",
    "sh": "Shell",
    "shell": "Shell",
    "json": "JSON",
    "http": "HTTP",
    "java": "Java",
    "go": "Go",
    "kotlin": "Kotlin",
    "swift": "Swift",
    "text": "纯文本",
    "markdown": "Markdown",
}


def slugify_heading(text: str) -> str:
    text = strip_tags(text)
    text = re.sub(r"[`*_~]", "", text)
    text = re.sub(r"[^\w\u4e00-\u9fff\s-]", "", text, flags=re.UNICODE)
    text = text.strip().lower()
    text = re.sub(r"\s+", "-", text)
    text = re.sub(r"-{2,}", "-", text)
    return text or "section"


class InlineRenderer:
    def __init__(self):
        self.code_store: list[str] = []

    def __call__(self, text: str) -> str:
        self.code_store = []
        parts = re.split(r"(`[^`]+`)", text)
        buf = []
        for part in parts:
            if len(part) >= 2 and part.startswith("`") and part.endswith("`"):
                idx = len(self.code_store)
                self.code_store.append(esc(part[1:-1]))
                buf.append(f"\x00C{idx}\x00")
            else:
                buf.append(esc(part))
        out = "".join(buf)
        out = re.sub(
            r"\[([^\]]+)\]\(([^)\s]+)\)",
            lambda m: self._link(m.group(1), m.group(2)),
            out,
        )
        out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
        out = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", out)
        out = re.sub(
            r"&lt;(https?://[^\s&]+)&gt;",
            lambda m: f'<a href="{esc_attr(m.group(1))}" target="_blank" rel="noopener">{m.group(1)}</a>',
            out,
        )
        out = re.sub(r"\x00C(\d+)\x00", lambda m: f"<code>{self.code_store[int(m.group(1))]}</code>", out)
        return out

    def _link(self, label: str, href: str) -> str:
        href = href.replace("&amp;", "&")
        href, external = resolve_local(href)
        attrs = ' target="_blank" rel="noopener"' if external else ""
        cls = ' class="external"' if external else ""
        return f'<a href="{esc_attr(base_url(href) if not external else href)}"{cls}{attrs}>{label}</a>'


class MarkdownRenderer:
    def __init__(self):
        self.inline = InlineRenderer()
        self.toc: list[dict] = []
        self.used_ids: set[str] = set()

    def render(self, md_text: str) -> tuple[str, list[dict]]:
        self.toc = []
        self.used_ids = set()
        lines = md_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        body = self._blocks(lines)
        return body, self.toc

    # -- blocks -------------------------------------------------------------
    def _blocks(self, lines: list[str]) -> str:
        out: list[str] = []
        i = 0
        n = len(lines)
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1
                continue

            fence = re.match(r"^\s*```([\w+-]*)\s*$", line)
            if fence:
                lang = fence.group(1) or "text"
                i += 1
                code_lines = []
                while i < n and not lines[i].strip().startswith("```"):
                    code_lines.append(lines[i])
                    i += 1
                i += 1
                out.append(self._code_block("\n".join(code_lines), lang))
                continue

            container = re.match(r"^:::(\w+)(?:\s+(.*))?$", line)
            if container:
                name = container.group(1)
                arg = (container.group(2) or "").strip()
                i += 1
                inner = []
                depth = 1
                while i < n:
                    if re.match(r"^:::\w+", lines[i]):
                        depth += 1
                    elif lines[i].strip() == ":::":
                        depth -= 1
                        if depth == 0:
                            break
                    inner.append(lines[i])
                    i += 1
                i += 1
                out.append(self._container(name, arg, inner))
                continue

            heading = re.match(r"^(#{1,4})\s+(.*)$", line)
            if heading:
                level = len(heading.group(1))
                text = heading.group(2).strip()
                hid = slugify_heading(text)
                base_id = hid
                k = 2
                while hid in self.used_ids:
                    hid = f"{base_id}-{k}"
                    k += 1
                self.used_ids.add(hid)
                rendered = self.inline(text)
                out.append(f'<h{level} id="{hid}">{rendered}</h{level}>')
                if level in (2, 3):
                    self.toc.append({"id": hid, "title": strip_tags(rendered), "level": level})
                i += 1
                continue

            if re.match(r"^\s*((\*\s*){3,}|(-\s*){3,}|(_\s*){3,})$", line):
                out.append("<hr>")
                i += 1
                continue

            if line.strip().startswith("|") and i + 1 < n and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1]):
                i, table_html = self._table(lines, i)
                out.append(table_html)
                continue

            if re.match(r"^\s*([-*+]|\d+\.)\s+", line):
                i, list_html = self._list(lines, i)
                out.append(list_html)
                continue

            if line.strip().startswith(">"):
                quote = []
                while i < n and lines[i].strip().startswith(">"):
                    quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                out.append(f"<blockquote>{self._blocks(quote)}</blockquote>")
                continue

            image = re.match(r"^\s*!\[([^\]]*)\]\(([^)\s]+)\)\s*$", line)
            if image:
                out.append(
                    f'<figure class="md-figure"><img src="{esc_attr(base_url(image.group(2)))}" alt="{esc_attr(image.group(1))}">'
                    f'<figcaption>{esc(image.group(1))}</figcaption></figure>'
                )
                i += 1
                continue

            para = [line.strip()]
            i += 1
            while i < n and lines[i].strip():
                nxt = lines[i]
                if re.match(r"^\s*(```|:::)", nxt) or re.match(r"^(#{1,4})\s", nxt):
                    break
                if re.match(r"^\s*([-*+]|\d+\.)\s+", nxt) or nxt.strip().startswith(("|", ">")):
                    break
                if re.match(r"^\s*!\[[^\]]*\]\([^)]+\)\s*$", nxt):
                    break
                para.append(nxt.strip())
                i += 1
            joined = " ".join(para)
            out.append(f"<p>{self.inline(joined)}</p>")
        return "\n".join(out)

    def _container(self, name: str, arg: str, inner: list[str]) -> str:
        if name in CALLOUT_META:
            default_title, icon = CALLOUT_META[name]
            return (
                f'<aside class="callout callout-{name}">'
                f'<div class="callout-icon">{ICONS[icon]}</div>'
                f'<div class="callout-body"><p class="callout-title">{esc(arg or default_title)}</p>'
                f"{self._blocks(inner)}</div></aside>"
            )
        if name == "cards":
            return self._cards(inner)
        if name == "tabs":
            return self._tabs(inner)
        # 未知容器按原样渲染内容
        return self._blocks(inner)

    def _cards(self, inner: list[str]) -> str:
        cards = []
        for line in inner:
            m = re.match(r"^\s*[-*]\s+\[([^\]]+)\]\(([^)\s]+)\)\s*(?:[—–:：]\s*)?(.*)$", line)
            if m:
                href, external = resolve_local(m.group(2))
                attrs = ' target="_blank" rel="noopener"' if external else ""
                cards.append(
                    f'<a class="card-link" href="{esc_attr(base_url(href) if not external else href)}"{attrs}>'
                    f'<span class="card-link-title">{self.inline(m.group(1))}</span>'
                    f'<span class="card-link-desc">{self.inline(m.group(3))}</span>'
                    f'<span class="card-link-arrow" aria-hidden="true">{ICONS["arrow"]}</span></a>'
                )
        return f'<div class="cards-grid">{"".join(cards)}</div>'

    def _tabs(self, inner: list[str]) -> str:
        groups: list[tuple[str, list[str]]] = []
        depth = 0
        for line in inner:
            if re.match(r"^:::\w+", line):
                depth += 1
                if groups:
                    groups[-1][1].append(line)
                continue
            if line.strip() == ":::":
                depth = max(0, depth - 1)
                if groups:
                    groups[-1][1].append(line)
                continue
            m = re.match(r"^@tab\s+(.*)$", line) if depth == 0 else None
            if m:
                groups.append((m.group(1).strip(), []))
            elif groups:
                groups[-1][1].append(line)
        if not groups:
            return self._blocks(inner)
        bar = []
        panels = []
        gid = f"tabs-{abs(hash(tuple(t[0] for t in groups))) % 99999}"
        for idx, (label, body) in enumerate(groups):
            active = " active" if idx == 0 else ""
            bar.append(
                f'<button class="tab{active}" role="tab" aria-selected="{"true" if idx == 0 else "false"}" '
                f'data-tab-target="{gid}-{idx}">{esc(label)}</button>'
            )
            hidden = "" if idx == 0 else " hidden"
            panels.append(f'<div class="tab-panel{active}" id="{gid}-{idx}" role="tabpanel"{hidden}>{self._blocks(body)}</div>')
        return f'<div class="tabs"><div class="tab-bar" role="tablist">{"".join(bar)}</div>{"".join(panels)}</div>'

    def _code_block(self, code: str, lang: str) -> str:
        label = LANG_LABELS.get(lang, lang)
        lang_cls = f" language-{esc_attr(lang)}" if re.match(r"^[\w+-]+$", lang) else ""
        return (
            '<figure class="code-block">'
            f'<div class="code-head"><span class="code-lang">{esc(label)}</span>'
            '<button class="copy-btn" type="button" aria-label="复制代码">'
            f'{ICONS["copy"]}<span>复制</span></button></div>'
            f'<pre><code class="code{lang_cls}">{esc(code)}</code></pre></figure>'
        )

    def _table(self, lines: list[str], i: int) -> tuple[int, str]:
        def cells(row: str) -> list[str]:
            row = row.strip()
            if row.startswith("|"):
                row = row[1:]
            if row.endswith("|"):
                row = row[:-1]
            return [c.strip() for c in row.split("|")]

        header = cells(lines[i])
        i += 2
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            rows.append(cells(lines[i]))
            i += 1
        thead = "".join(f"<th>{self.inline(c)}</th>" for c in header)
        tbody = "".join(
            "<tr>" + "".join(f"<td>{self.inline(c)}</td>" for c in row) + "</tr>" for row in rows
        )
        return i, (
            f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead>'
            f"<tbody>{tbody}</tbody></table></div>"
        )

    def _list(self, lines: list[str], i: int) -> tuple[int, str]:
        items: list[dict] = []
        while i < len(lines):
            line = lines[i]
            m = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", line)
            if m:
                indent = len(m.group(1).replace("\t", "  "))
                items.append(
                    {
                        "indent": indent,
                        "ordered": m.group(2)[0].isdigit(),
                        "text": m.group(3).strip(),
                    }
                )
                i += 1
            elif line.strip() and not re.match(r"^\s*(```|:::|\||>)", line) and not re.match(r"^(#{1,4})\s", line):
                if items:
                    items[-1]["text"] += " " + line.strip()
                i += 1
            else:
                break
        if not items:
            return i, ""
        html_out, _ = self._render_list_level(items, 0, items[0]["indent"])
        return i, html_out

    def _render_list_level(self, items: list[dict], idx: int, indent: int) -> tuple[str, int]:
        tag = "ol" if items[idx]["ordered"] else "ul"
        out = [f"<{tag}>"]
        while idx < len(items) and items[idx]["indent"] >= indent:
            item = items[idx]
            if item["indent"] > indent:
                sub, idx = self._render_list_level(items, idx, item["indent"])
                out.append(sub)
                continue
            out.append(f"<li>{self.inline(item['text'])}")
            idx += 1
            while idx < len(items) and items[idx]["indent"] > indent:
                sub, idx = self._render_list_level(items, idx, items[idx]["indent"])
                out.append(sub)
            out.append("</li>")
        out.append(f"</{tag}>")
        return "".join(out), idx


ICONS = {
    "info": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 7h2v2h-2V7zm0 4h2v6h-2v-6zm1-9a10 10 0 1 0 0 20 10 10 0 0 0 0-20z" fill="currentColor"/></svg>',
    "tip": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 21h6v-1H9v1zm3-19a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z" fill="currentColor"/></svg>',
    "warning": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1 21h22L12 2 1 21zm12-3h-2v-2h2v2zm0-4h-2v-4h2v4z" fill="currentColor"/></svg>',
    "important": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.3 5.9 20.6l1.4-6.8L2.2 9.1l6.9-.8L12 2z" fill="currentColor"/></svg>',
    "copy": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 1H4a2 2 0 0 0-2 2v14h2V3h12V1zm3 4H8a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2zm0 16H8V7h11v14z" fill="currentColor"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "chevron": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m7 10 5 5 5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "key": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.65 10A6 6 0 1 0 7 16a5.98 5.98 0 0 0 5.65-4H15v4h2v-4h2v4h2v-6H12.65zM7 14a2 2 0 1 1 0-4 2 2 0 0 1 0 4z" fill="currentColor"/></svg>',
    "spark": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2c.6 5.5 4.5 9.4 10 10-5.5.6-9.4 4.5-10 10-.6-5.5-4.5-9.4-10-10 5.5-.6 9.4-4.5 10-10z" fill="currentColor"/></svg>',
    "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15.5 14h-.79l-.28-.27a6.5 6.5 0 1 0-.7.7l.27.28v.79l5 5L20.5 19l-5-5zm-6 0A4.5 4.5 0 1 1 14 9.5 4.5 4.5 0 0 1 9.5 14z" fill="currentColor"/></svg>',
    "close": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 6.4 17.6 5 12 10.6 6.4 5 5 6.4 10.6 12 5 17.6 6.4 19l5.6-5.6 5.6 5.6 1.4-1.4L13.4 12 19 6.4z" fill="currentColor"/></svg>',
    "sun": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM2 13h2a1 1 0 0 0 0-2H2a1 1 0 0 0 0 2zm18 0h2a1 1 0 0 0 0-2h-2a1 1 0 0 0 0 2zM11 2v2a1 1 0 0 0 2 0V2a1 1 0 0 0-2 0zm0 18v2a1 1 0 0 0 2 0v-2a1 1 0 0 0-2 0zM5.6 7 4.2 5.6 2.8 7l1.4 1.4L5.6 7zm12.8 12.8 1.4 1.4 1.4-1.4-1.4-1.4-1.4 1.4zM6.4 18.4 5 19.8 6.4 21.2 7.8 19.8l-1.4-1.4zM19.2 4.2l-1.4 1.4L19.2 7l1.4-1.4-1.4-1.4z" fill="currentColor"/></svg>',
    "moon": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 1 0 9 9c0-.46-.04-.92-.1-1.36a5.39 5.39 0 0 1-4.4 2.26 5.4 5.4 0 0 1-3.14-9.8c-.44-.06-.9-.1-1.36-.1z" fill="currentColor"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v2H3V6zm0 5h18v2H3v-2zm0 5h18v2H3v-2z" fill="currentColor"/></svg>',
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4L9 16.2z" fill="currentColor"/></svg>',
    "thumbup": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1 21h4V9H1v12zm22-11a2 2 0 0 0-2-2h-6.3l1-4.6.03-.32a1.5 1.5 0 0 0-.44-1.06L14.2 1 7.6 7.6A2 2 0 0 0 7 9v10a2 2 0 0 0 2 2h9a2 2 0 0 0 1.8-1.1l3-7A2 2 0 0 0 23 12v-2z" fill="currentColor"/></svg>',
    "thumbdown": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 3h-4v12h4V3zM1 14a2 2 0 0 0 2 2h6.3l-1 4.6-.03.32c0 .41.16.8.44 1.06L9.8 23l6.6-6.6c.38-.38.6-.9.6-1.4V5a2 2 0 0 0-2-2H6a2 2 0 0 0-1.8 1.1l-3 7c-.13.27-.2.57-.2.9v2z" fill="currentColor"/></svg>',
    "external": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 19H5V5h7V3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z" fill="currentColor"/></svg>',
}


# ---------------------------------------------------------------------------
# 数据加载
# ---------------------------------------------------------------------------


def flatten_book(nav: dict) -> list[dict]:
    pages = []
    for section in nav["sections"]:
        for item in section["items"]:
            item["section_id"] = section["id"]
            item["section_title"] = section["title"]
            pages.append(item)
    return pages


def load_index(path: Path) -> list[dict]:
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("pages", []) if isinstance(data, dict) else data


def load_site():
    nav = json.loads(NAV_FILE.read_text(encoding="utf-8"))
    home = json.loads((CONTENT / "home.json").read_text(encoding="utf-8"))
    api_nav = (
        json.loads(API_NAV_FILE.read_text(encoding="utf-8")) if API_NAV_FILE.exists() else {"sections": []}
    )
    nav_pages = flatten_book(nav)
    api_pages = flatten_book(api_nav)

    section_by_path = {item["path"]: item["section_title"] for item in nav_pages}
    nav_paths = {item["path"] for item in nav_pages}
    docs_pages = []
    for entry in load_index(DOCS_INDEX_FILE):
        if entry["path"] in nav_paths:
            continue
        entry = dict(entry)
        entry["section_id"] = "model-specs"
        entry["section_title"] = "模型规格"
        entry["hidden"] = True
        docs_pages.append(entry)
    return nav, home, api_nav, nav_pages, docs_pages, api_pages


def parse_frontmatter(text: str) -> tuple[dict, str]:
    meta: dict[str, str] = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            raw = text[3:end].strip("\n")
            for line in raw.split("\n"):
                if ":" in line:
                    key, value = line.split(":", 1)
                    meta[key.strip()] = value.strip().strip('"').strip("'")
            text = text[end + 4:]
    return meta, text


def page_md_path(slug: str, book: str) -> Path:
    if book == "api":
        if slug == "home":
            return API_REF_FILE
        return API_PAGES_DIR / f"{slug}.md"
    return PAGES_DIR / f"{slug}.md"


def load_page_md(slug: str, book: str = "docs") -> tuple[dict, str]:
    path = page_md_path(slug, book)
    if not path.exists():
        origin = f"{SOURCE_ORIGIN}/api-reference" if book == "api" else f"{SOURCE_ORIGIN}/docs"
        return {}, f"> 此页面的中文内容正在整理中，可先查看[上游原文]({origin})。\n"
    return parse_frontmatter(path.read_text(encoding="utf-8"))


def output_dir_for(path: str) -> Path:
    clean = path.strip("/")
    if clean in ("", "docs"):
        return DIST / "docs"
    return DIST / clean


# ---------------------------------------------------------------------------
# 模板片段
# ---------------------------------------------------------------------------


def render_drawer(nav: dict, current_slug: str) -> str:
    groups = []
    for section in nav["sections"]:
        has_active = any(item["slug"] == current_slug for item in section["items"])
        items = []
        for item in section["items"]:
            active = " active" if item["slug"] == current_slug else ""
            aria = ' aria-current="page"' if item["slug"] == current_slug else ""
            items.append(
                f'<a class="nav-item{active}" href="{esc_attr(base_url(item["path"]))}"{aria}>{esc(item["title"])}</a>'
            )
        open_cls = " open" if has_active else ""
        groups.append(
            f'<div class="nav-group{open_cls}" data-group="{esc_attr(section["id"])}">'
            f'<button class="nav-group-title" type="button" aria-expanded="{"true" if has_active else "false"}">'
            f'<span>{esc(section["title"])}</span><span class="nav-chevron">{ICONS["chevron"]}</span></button>'
            f'<div class="nav-items">{"".join(items)}</div></div>'
        )
    return "".join(groups)


def render_toc(toc: list[dict]) -> str:
    if not toc:
        return ""
    items = "".join(
        f'<a class="toc-link level-{entry["level"]}" href="#{entry["id"]}">{esc(entry["title"])}</a>'
        for entry in toc
    )
    return (
        '<aside class="toc" aria-label="本页目录"><div class="toc-inner">'
        '<p class="toc-title">本页目录</p>'
        f'<nav class="toc-list">{items}</nav></div></aside>'
    )


def render_pager(pages: list[dict], idx: int) -> str:
    prev_item = pages[idx - 1] if idx > 0 else None
    next_item = pages[idx + 1] if idx + 1 < len(pages) else None
    if not prev_item and not next_item:
        return ""
    cards = []
    if prev_item:
        cards.append(
            '<a class="pager-card prev" href="{}"><span class="pager-label">'
            f'{ICONS["arrow"]} 上一页</span><span class="pager-title">{esc(prev_item["title"])}</span>'
            f'<span class="pager-section">{esc(prev_item["section_title"])}</span></a>'.format(
                esc_attr(base_url(prev_item["path"]))
            )
        )
    else:
        cards.append('<span class="pager-card placeholder"></span>')
    if next_item:
        cards.append(
            '<a class="pager-card next" href="{href}"><span class="pager-label">下一页 '
            f'{ICONS["arrow"]}</span><span class="pager-title">{esc(next_item["title"])}</span>'
            f'<span class="pager-section">{esc(next_item["section_title"])}</span></a>'.format(
                href=esc_attr(base_url(next_item["path"]))
            )
        )
    return f'<nav class="pager" aria-label="翻页">{"".join(cards)}</nav>'


def page_template(
    *,
    title: str,
    description: str,
    body: str,
    toc_html: str,
    current_slug: str,
    drawer_html: str,
    pager_html: str,
    banner: str,
    source_url: str,
    md_url: str,
    home: bool = False,
    active_tab: str = "docs",
) -> str:
    page_title = f"{title} · {SITE_NAME}" if title != SITE_NAME else SITE_NAME
    page_class = "page-home" if home else "page-doc"
    docs_active = " active" if active_tab == "docs" else ""
    docs_current = ' aria-current="page"' if active_tab == "docs" else ""
    api_active = " active" if active_tab == "api" else ""
    api_current = ' aria-current="page"' if active_tab == "api" else ""
    upstream_section = "/api-reference" if active_tab == "api" else "/docs"
    return f"""<!doctype html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(page_title)}</title>
<meta name="description" content="{esc_attr(description)}">
<meta name="color-scheme" content="light dark">
<link rel="icon" type="image/svg+xml" href="{base_url('/assets/favicon.svg')}">
<link rel="stylesheet" href="{base_url('/assets/style.css')}">
</head>
<body class="{page_class}" data-base="{esc_attr(BUILD_BASE)}" data-page="{esc_attr(current_slug)}">
<a class="skip-link" href="#main">跳到主要内容</a>
<header class="topbar" id="topbar">
  <div class="topbar-inner">
    <div class="topbar-left">
      <button class="icon-btn" id="menuBtn" type="button" aria-label="打开导航菜单" aria-expanded="false" aria-controls="drawer">{ICONS["menu"]}</button>
      <a class="topbar-brand" href="{base_url('/docs/')}" aria-label="AI Studio 文档首页">
        <span class="brand-spark">{ICONS["spark"]}</span>
        <span class="brand-text">AI Studio 文档</span>
      </a>
    </div>
    <nav class="topbar-tabs" aria-label="文档部分">
      <a class="topbar-tab{docs_active}" href="{base_url('/docs/')}"{docs_current}>Docs</a>
      <a class="topbar-tab ref-tab{api_active}" href="{base_url('/api-reference/')}"{api_current}>API reference</a>
    </nav>
    <div class="topbar-actions">
      <button class="icon-btn" id="searchBtn" type="button" aria-label="搜索文档" title="搜索文档 (Ctrl+K)">{ICONS["search"]}</button>
      <button class="icon-btn theme-toggle" id="themeBtn" type="button" aria-label="切换深色模式">{ICONS["moon"]}</button>
      <a class="key-link" href="{base_url('/docs/api-key')}">{ICONS["key"]}<span class="key-link-text">获取 API 密钥</span></a>
    </div>
  </div>
</header>

<div class="scrim" id="scrim" hidden></div>
<aside class="drawer" id="drawer" aria-label="文档导航" aria-hidden="true">
  <div class="drawer-head">
    <a class="drawer-brand" href="{base_url('/docs/')}"><span class="brand-spark">{ICONS["spark"]}</span>
      <span>Gemini API 文档</span><span class="cn-badge">中文</span></a>
    <button class="icon-btn" id="closeDrawer" type="button" aria-label="关闭导航">{ICONS["close"]}</button>
  </div>
  <div class="drawer-search">
    <button class="drawer-search-btn" id="drawerSearchBtn" type="button">
      {ICONS["search"]}<span>搜索文档</span><kbd>Ctrl K</kbd>
    </button>
  </div>
  <nav class="drawer-nav" aria-label="文档导航">
    {drawer_html}
  </nav>
  <div class="drawer-footer">
    <div class="drawer-footer-links">
      <a href="{SOURCE_ORIGIN}{upstream_section}" target="_blank" rel="noopener">上游原文{ICONS["external"]}</a>
      <a href="{base_url('/llms.txt')}">llms.txt</a>
      <a href="{md_url}">Markdown</a>
    </div>
    <p>非官方中文镜像 · 逐页翻译自官方英文文档</p>
  </div>
</aside>

<main class="main" id="main">
  <div class="main-inner">
    <div class="shell">
      <article class="content">
        <div class="info-banner">{ICONS["info"]}<span>{esc(banner)}</span></div>
        {body}
        {pager_html}
        <section class="feedback" aria-label="页面反馈">
          <p>此页是否有帮助？</p>
          <div class="feedback-actions">
            <button class="feedback-btn" type="button" data-feedback="yes">{ICONS["thumbup"]}<span>有帮助</span></button>
            <button class="feedback-btn" type="button" data-feedback="no">{ICONS["thumbdown"]}<span>没帮助</span></button>
          </div>
        </section>
      </article>
      {toc_html}
    </div>
  </div>
</main>

<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-row">
      <div class="footer-links">
        <a href="{SOURCE_ORIGIN}{esc_attr(source_url)}" target="_blank" rel="noopener">查看上游原文</a>
        <a href="{md_url}">本页 Markdown</a>
        <a href="{SOURCE_ORIGIN}/docs/changelog" target="_blank" rel="noopener">官方更新日志</a>
        <a href="https://discuss.ai.google.dev/c/gemini-api/4" target="_blank" rel="noopener">Google AI Forum</a>
      </div>
      <p class="footer-note">本站为非官方社区中文镜像：页面结构与导航对齐官方文档，中文内容为官方英文文档的社区翻译（逐页对照原文翻译，代码与标识符保持原样）。Gemini、Google AI Studio 是 Google LLC 的商标。</p>
    </div>
  </div>
</footer>

<div class="search-dialog" id="searchDialog" role="dialog" aria-modal="true" aria-label="搜索文档" hidden>
  <div class="search-panel">
    <div class="search-field">
      {ICONS["search"]}
      <input id="searchInput" type="search" placeholder="搜索文档、模型与 API…" autocomplete="off" spellcheck="false" aria-label="搜索文档">
      <button class="search-close" id="searchClose" type="button" aria-label="关闭搜索">Esc</button>
    </div>
    <div class="search-results" id="searchResults"></div>
    <div class="search-foot"><span><kbd>↑</kbd><kbd>↓</kbd> 选择</span><span><kbd>Enter</kbd> 打开</span><span><kbd>Esc</kbd> 关闭</span></div>
  </div>
</div>

<script src="{base_url('/assets/app.js')}" defer></script>
</body>
</html>
"""


def head_block(title: str, desc: str) -> str:
    return (
        '<header class="page-head"><h1 class="page-title">{}</h1>'.format(esc(title))
        + (f'<p class="page-desc">{esc(desc)}</p>' if desc else "")
        + "</header>"
    )


# ---------------------------------------------------------------------------
# 首页
# ---------------------------------------------------------------------------


def build_home_body(home: dict) -> tuple[str, list[dict], str]:
    hero = home["hero"]
    tab_bar = []
    panels = []
    for idx, tab in enumerate(hero["tabs"]):
        active = " active" if idx == 0 else ""
        tab_bar.append(
            f'<button class="tab{active}" role="tab" aria-selected="{"true" if idx == 0 else "false"}" '
            f'data-tab-target="hero-tab-{idx}">{esc(tab["label"])}</button>'
        )
        hidden = "" if idx == 0 else " hidden"
        panels.append(
            f'<div class="tab-panel{active}" id="hero-tab-{idx}" role="tabpanel"{hidden}>'
            f'<p class="hero-tab-note">{esc(tab["note"])}</p>'
            f'<figure class="code-block"><div class="code-head"><span class="code-lang">'
            f'{esc(LANG_LABELS.get(tab["lang"], tab["lang"]))}</span>'
            f'<button class="copy-btn" type="button" aria-label="复制代码">{ICONS["copy"]}<span>复制</span></button></div>'
            f'<pre><code class="code">{esc(tab["code"])}</code></pre></figure>'
            "</div>"
        )
    hero_html = (
        '<section class="hero">'
        f'<h1 class="hero-title">{esc(hero["title"])}</h1>'
        f'<p class="hero-subtitle">{esc(hero["subtitle"])}</p>'
        '<div class="hero-actions">'
        + "".join(
            f'<a class="btn{" btn-primary" if btn.get("primary") else " btn-outline"}" href="{esc_attr(base_url(btn["href"]))}">{esc(btn["label"])}</a>'
            for btn in hero["buttons"]
        )
        + "</div>"
        f'<div class="hero-code tabs"><div class="tab-bar" role="tablist">{"".join(tab_bar)}</div>{"".join(panels)}</div>'
        "</section>"
    )

    cards = []
    for model in home["models"]:
        cards.append(
            '<article class="model-card">'
            f'<div class="model-art art-{esc_attr(model["art"])}"><span class="model-art-name">{esc(model["name"])}</span></div>'
            '<div class="model-body">'
            f'<h3 class="model-name">{esc(model["name"])}</h3>'
            f'<p class="model-desc">{esc(model["desc"])}</p>'
            '<dl class="model-specs">'
            f'<div><dt>模型代码</dt><dd><code>{esc(model["code"])}</code></dd></div>'
            f'<div><dt>上下文</dt><dd>{esc(model["context"])}</dd></div>'
            f'<div><dt>最大输出</dt><dd>{esc(model["output"])}</dd></div>'
            f'<div><dt>模态</dt><dd>{esc(model["modalities"])}</dd></div>'
            "</dl>"
            '<div class="model-actions">'
            f'<a class="btn btn-small btn-outline" href="https://aistudio.google.com/prompts/new_chat?model={esc_attr(model["code"])}" target="_blank" rel="noopener">在 AI Studio 中试用</a>'
            f'<a class="icon-round" href="{esc_attr(base_url(model["href"]))}" aria-label="查看 {esc_attr(model["name"])} 详情">{ICONS["arrow"]}</a>'
            "</div></div></article>"
        )
    models_html = (
        '<section class="home-section" id="models">'
        '<h2 class="section-title">认识这些模型</h2>'
        f'<p class="section-sub">{esc(home["models_intro"])} '
        f'<a href="{base_url("/docs/choosing-a-model")}">选择模型</a>。</p>'
        f'<div class="model-grid">{"".join(cards)}</div>'
        f'<a class="view-all" href="{base_url("/docs/models")}">查看所有模型 {ICONS["arrow"]}</a>'
        "</section>"
    )

    cap_bar = []
    cap_panels = []
    for idx, cap in enumerate(home["capabilities"]):
        active = " active" if idx == 0 else ""
        cap_bar.append(
            f'<button class="tab{active}" role="tab" aria-selected="{"true" if idx == 0 else "false"}" '
            f'data-tab-target="cap-tab-{idx}">{esc(cap["label"])}</button>'
        )
        hidden = "" if idx == 0 else " hidden"
        bullets = "".join(f"<li>{esc(b)}</li>" for b in cap["bullets"])
        cap_panels.append(
            f'<div class="tab-panel cap-panel{active}" id="cap-tab-{idx}" role="tabpanel"{hidden}>'
            f'<div class="cap-art art-cap-{esc_attr(cap["art"])}"></div>'
            '<div class="cap-copy">'
            f'<h3>{esc(cap["title"])}</h3><p>{esc(cap["desc"])}</p>'
            f'<ul class="cap-bullets">{bullets}</ul>'
            f'<a class="read-docs" href="{esc_attr(base_url(cap["href"]))}">阅读文档 {ICONS["arrow"]}</a>'
            "</div></div>"
        )
    caps_html = (
        '<section class="home-section" id="capabilities">'
        '<h2 class="section-title">探索能力</h2>'
        f'<div class="tabs cap-tabs"><div class="tab-bar" role="tablist">{"".join(cap_bar)}</div>{"".join(cap_panels)}</div>'
        "</section>"
    )

    def link_cards(title: str, sub: str, cards_data: list[dict], anchor: str) -> str:
        links = "".join(
            f'<a class="card-link" href="{esc_attr(base_url(c["href"]))}">'
            f'<span class="card-link-title">{esc(c["title"])}</span>'
            f'<span class="card-link-desc">{esc(c["desc"])}</span>'
            f'<span class="card-link-arrow">{ICONS["arrow"]}</span></a>'
            for c in cards_data
        )
        return (
            f'<section class="home-section" id="{anchor}"><h2 class="section-title">{esc(title)}</h2>'
            f'<p class="section-sub">{esc(sub)}</p><div class="cards-grid">{links}</div></section>'
        )

    inter_html = link_cards(
        "Interactions API",
        "Interactions API 自 2026 年 6 月起成为默认接口，是新项目的推荐选择；generateContent 继续有效，但已被视为旧版接口。",
        home["interaction_cards"],
        "interactions",
    )
    studio_html = link_cards(
        "在 Google AI Studio 中构建",
        "在 Playground 中试用提示词与托管智能体，在 Build 模式中从提示词生成全栈 Web 与 Android 应用，并在同一工作区管理密钥、套餐与账单。",
        home["studio_cards"],
        "studio",
    )
    community_html = (
        '<section class="home-section community" id="community">'
        '<h2 class="section-title">与 Gemini 开发者交流</h2>'
        '<p class="section-sub">前往 <a href="https://discuss.ai.google.dev/c/gemini-api/4" target="_blank" rel="noopener">Google AI Forum</a> 参与讨论，或查看官方'
        ' <a href="https://aistudio.google.com/docs/changelog" target="_blank" rel="noopener">更新日志</a>。'
        ' 面向智能体阅读本站：<a href="{}/llms.txt">llms.txt</a>；每页底部可下载 Markdown。</p>'
        "</section>"
    ).format(BUILD_BASE)

    toc = [
        {"id": "models", "title": "认识这些模型", "level": 2},
        {"id": "capabilities", "title": "探索能力", "level": 2},
        {"id": "interactions", "title": "Interactions API", "level": 2},
        {"id": "studio", "title": "在 Google AI Studio 中构建", "level": 2},
        {"id": "community", "title": "与 Gemini 开发者交流", "level": 2},
    ]
    body = (
        f'<header class="page-head home-head"><h1 class="page-title">{esc(hero["title"])}</h1></header>'
        if False
        else ""
    )
    return hero_html + models_html + caps_html + inter_html + studio_html + community_html, toc, body


def home_markdown_export(home: dict) -> str:
    lines = [f"# {home['hero']['title']}", "", home["hero"]["subtitle"], ""]
    for btn in home["hero"]["buttons"]:
        lines.append(f"- [{btn['label']}]({SOURCE_ORIGIN}{btn['href']})")
    lines += ["", "## 模型一览", ""]
    for m in home["models"]:
        lines.append(f"- **{m['name']}**（`{m['code']}`）：{m['desc']} 上下文 {m['context']}，最大输出 {m['output']}。")
    lines += ["", "## 章节", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 构建
# ---------------------------------------------------------------------------


def md_export(slug: str, book: str) -> str:
    path = page_md_path(slug, book)
    return path.read_text(encoding="utf-8") if path.exists() else ""


def build() -> None:
    nav, home, api_nav, nav_pages, hidden_docs, api_pages = load_site()
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    shutil.copytree(ASSETS_DIR, DIST / "assets")

    search_index = []
    banner = home["banner"]
    built = 0
    docs_items = nav_pages + hidden_docs
    nav_idx = {item["slug"]: i for i, item in enumerate(nav_pages)}

    global VALID_ROUTES
    VALID_ROUTES = {item["path"].rstrip("/") for item in docs_items + api_pages}

    for item in docs_items:
        slug = item["slug"]
        is_home = slug == "home"
        meta, md = load_page_md(slug, "docs")
        title = meta.get("title") or item["title"]
        description = meta.get("description", "")
        out_dir = output_dir_for(item["path"])
        out_dir.mkdir(parents=True, exist_ok=True)
        md_url = base_url("/docs/index.md") if item["path"] == "/docs" else base_url(item["path"].rstrip("/") + "/index.md")

        if is_home:
            body_html, toc, _ = build_home_body(home)
            toc_html = render_toc(toc)
            page_body = body_html
            page_desc = description or "Google AI Studio 与 Gemini API 官方文档的中文版镜像站。"
            md_copy = home_markdown_export(home)
            plain = md_plain(md_copy)
        else:
            renderer = MarkdownRenderer()
            content_html, toc = renderer.render(md)
            toc_html = render_toc(toc)
            page_body = head_block(title, description) + f'<div class="prose">{content_html}</div>'
            page_desc = description
            md_copy = md_export(slug, "docs")
            plain = md_plain(md)

        drawer_html = render_drawer(nav, slug)
        pager_html = render_pager(nav_pages, nav_idx[slug]) if slug in nav_idx else ""
        html_out = page_template(
            title=title,
            description=page_desc,
            body=page_body,
            toc_html=toc_html,
            current_slug=slug,
            drawer_html=drawer_html,
            pager_html=pager_html,
            banner=banner,
            source_url=item["source"],
            md_url=md_url,
            home=is_home,
        )
        (out_dir / "index.html").write_text(html_out, encoding="utf-8")
        if md_copy:
            (out_dir / "index.md").write_text(md_copy, encoding="utf-8")

        search_index.append(
            {
                "slug": slug,
                "title": title,
                "section": item["section_title"],
                "url": base_url(item["path"]),
                "description": page_desc,
                "headings": [entry["title"] for entry in toc],
                "text": plain[:1400],
            }
        )
        built += 1
        print(f"[{built}/{len(docs_items) + len(api_pages)}] {item['path']:<44} -> {out_dir.relative_to(DIST)}")

    api_idx = {item["slug"]: i for i, item in enumerate(api_pages)}
    for item in api_pages:
        slug = item["slug"]
        meta, md = load_page_md(slug, "api")
        title = meta.get("title") or item["title"]
        description = meta.get("description", "")
        out_dir = output_dir_for(item["path"])
        out_dir.mkdir(parents=True, exist_ok=True)
        md_url = base_url("/api-reference/index.md") if item["path"] == "/api-reference" else base_url(item["path"].rstrip("/") + "/index.md")

        renderer = MarkdownRenderer()
        content_html, toc = renderer.render(md)
        toc_html = render_toc(toc)
        page_body = head_block(title, description) + f'<div class="prose">{content_html}</div>'
        drawer_html = render_drawer(api_nav, slug)
        pager_html = render_pager(api_pages, api_idx[slug])
        html_out = page_template(
            title=title,
            description=description,
            body=page_body,
            toc_html=toc_html,
            current_slug=slug,
            drawer_html=drawer_html,
            pager_html=pager_html,
            banner=banner,
            source_url=item["source"],
            md_url=md_url,
            active_tab="api",
        )
        (out_dir / "index.html").write_text(html_out, encoding="utf-8")
        md_copy = md_export(slug, "api")
        if md_copy:
            (out_dir / "index.md").write_text(md_copy, encoding="utf-8")

        search_index.append(
            {
                "slug": f"api:{slug}",
                "title": title,
                "section": item["section_title"],
                "url": base_url(item["path"]),
                "description": description,
                "headings": [entry["title"] for entry in toc],
                "text": md_plain(md)[:1400],
            }
        )
        built += 1
        print(f"[{built}/{len(docs_items) + len(api_pages)}] {item['path']:<44} -> {out_dir.relative_to(DIST)}")

    # 根路径重定向
    redirect = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta http-equiv="refresh" content="0; url={base_url('/docs/')}">
<title>{SITE_NAME}</title></head>
<body><p>正在前往 <a href="{base_url('/docs/')}">文档首页</a>…</p></body></html>
"""
    (DIST / "index.html").write_text(redirect, encoding="utf-8")

    # 搜索索引
    (DIST / "search.json").write_text(json.dumps(search_index, ensure_ascii=False), encoding="utf-8")

    # llms.txt
    llms = ["# Gemini API 文档（中文版）", "", "> 非官方社区中文镜像。页面结构与官方文档对齐，中文内容为官方英文文档的社区翻译。", ""]
    for section in nav["sections"]:
        llms.append(f"## {section['title']}")
        for item in section["items"]:
            llms.append(f"- [{item['title']}]({base_url(item['path'])})")
        llms.append("")
    if api_pages:
        llms.append("## 模型规格")
        for item in hidden_docs:
            llms.append(f"- [{item['title']}]({base_url(item['path'])})")
        llms.append("")
        llms.append("## API 参考")
        for section in api_nav["sections"]:
            llms.append(f"### {section['title']}")
            for item in section["items"]:
                llms.append(f"- [{item['title']}]({base_url(item['path'])})")
            llms.append("")
    (DIST / "llms.txt").write_text("\n".join(llms), encoding="utf-8")

    # 404
    drawer_404 = render_drawer(nav, "")
    not_found_body = (
        '<header class="page-head"><h1 class="page-title">页面未找到</h1>'
        '<p class="page-desc">你访问的地址不存在或已移动。</p></header>'
        f'<div class="prose"><p>返回<a href="{base_url("/docs/")}">文档首页</a>，或使用右上角的搜索（Ctrl K）。</p></div>'
    )
    (DIST / "404.html").write_text(
        page_template(
            title="页面未找到",
            description="404",
            body=not_found_body,
            toc_html="",
            current_slug="",
            drawer_html=drawer_404,
            pager_html="",
            banner=banner,
            source_url="/docs",
            md_url=base_url("/docs/index.md"),
        ),
        encoding="utf-8",
    )

    # robots.txt
    (DIST / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")

    print(f"\n构建完成：{built} 个页面 -> {DIST}")


def md_plain(md: str) -> str:
    text = re.sub(r"```.*?```", " ", md, flags=re.S)
    text = re.sub(r"^:::.*$|^@tab.*$", " ", text, flags=re.M)
    text = re.sub(r"!\[(.*?)\]\(.*?\)", r"\1", text)
    text = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", text)
    text = re.sub(r"[#>*`|\-]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


if __name__ == "__main__":
    build()
