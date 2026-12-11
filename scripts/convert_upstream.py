#!/usr/bin/env python3
"""上游 markdown → 本站语法的机械转换器（不做翻译）。

读取 upstream/src 下的官方 markdown，把自定义标签（{% tabs %}、{% table %}、
{% details %} 等）转换为本站渲染器支持的 markdown 子集，保留全部代码块、
表格与结构，原文照录，供后续逐页翻译。

用法:
    python scripts/convert_upstream.py [--book docs|api|models] [--page slug]
输出:
    staging/docs/<slug>.md     对应 content/pages/<slug>.md
    staging/api/<slug>.md      对应 content/api-pages/<slug>.md
    staging/models/<slug>.md   对应 content/pages/models/<slug>.md
    staging/manifest.json      翻译任务清单
"""
from __future__ import annotations

import json
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "upstream" / "src"
STAGE = ROOT / "staging"

TAG_RE = re.compile(r"\{%\s*([^{}%]*?)\s*%\}")
INLINE_TAGS = {"badge", "mark", "sup", "icon", "align", "class", "id"}
BLOCK_TAGS = {
    "tabs", "tab", "callout", "table", "details", "summary", "section",
    "two-column-layout", "left-column", "right-column",
    "card-grid", "card", "video", "button", "hr",
}
CARD_RE = re.compile(
    r"\{%\s*card\s+(.*?)\s*/?%\}", re.S
)

CALLOUT_MAP = {
    "note": "note", "info": "note",
    "tip": "tip", "success": "tip",
    "warning": "warning", "caution": "warning", "danger": "warning",
    "important": "important",
}


def parse_tag(raw: str):
    inner = raw[2:-2].strip()
    closing = inner.startswith("/")
    if closing:
        inner = inner[1:].strip()
    selfc = inner.endswith("/")
    if selfc:
        inner = inner[:-1].strip()
    name = ""
    m = re.match(r"([a-zA-Z][\w-]*)", inner)
    if m:
        name = m.group(1)
    attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', inner))
    if name == "video":
        m2 = re.search(r"title=(.*?)\s*$", inner)
        if m2 and "title" not in attrs:
            attrs["title"] = m2.group(1).strip().strip('"')
    if name == "tab" and "label" not in attrs:
        m3 = re.search(r"label=(.+?)\s*$", inner)
        if m3:
            attrs["label"] = m3.group(1).strip().strip('"')
    return closing, selfc, name, attrs


def extract_block(text: str, start: int, name: str):
    depth = 1
    pos = start
    while True:
        m = TAG_RE.search(text, pos)
        if not m:
            return text[start:], len(text)
        closing, selfc, tname, _ = parse_tag(m.group(0))
        if tname == name and not selfc:
            if closing:
                depth -= 1
                if depth == 0:
                    return text[start:m.start()], m.end()
            else:
                depth += 1
        pos = m.end()


def strip_inline_tags(text: str, book: str) -> str:
    def repl(m):
        closing, selfc, name, attrs = parse_tag(m.group(0))
        if name == "badge":
            t = attrs.get("type", "")
            return {"supported": "支持", "not-supported": "不支持", "partial": "部分支持"}.get(t, t)
        if name in ("mark", "sup", "align", "class", "id", "icon"):
            return ""
        if name == "hr":
            return "\n\n---\n\n"
        return ""

    return TAG_RE.sub(repl, text)


def parse_cells(block: str) -> list[str]:
    lines = block.splitlines()
    markers = []
    for i, line in enumerate(lines):
        m = re.match(r"^(\s*)\*\s+?(.*)$", line)
        if m:
            markers.append((i, len(m.group(1)), m.group(2)))
    if not markers:
        # 无列表标记时整块作为单格
        return [block.strip()]
    min_indent = min(m[1] for m in markers)
    cells = []
    current = None
    for i, line in enumerate(lines):
        m = re.match(r"^(\s*)\*\s+?(.*)$", line)
        if m and len(m.group(1)) == min_indent:
            if current is not None:
                cells.append("\n".join(current))
            current = [m.group(2)]
        elif current is not None:
            current.append(line)
    if current is not None:
        cells.append("\n".join(current))
    return cells


def flatten_cell(cell: str, book: str) -> str:
    converted = convert(cell, book)
    text = " ".join(seg.strip() for seg in converted.splitlines() if seg.strip())
    text = re.sub(r"\s+", " ", text).strip()
    text = text.replace("|", "／")
    return text


def split_table_rows(inner: str) -> list[str]:
    rows = []
    cur = []
    fence = False
    for line in inner.splitlines():
        if re.match(r"^\s*```", line):
            fence = not fence
            cur.append(line)
            continue
        if not fence and re.match(r"^\s*---+\s*$", line):
            rows.append("\n".join(cur))
            cur = []
            continue
        cur.append(line)
    rows.append("\n".join(cur))
    return rows


def convert_table(inner: str, book: str) -> str:
    inner = textwrap.dedent(inner)
    row_blocks = [b for b in split_table_rows(inner) if b.strip()]
    if not row_blocks:
        return ""
    header = [flatten_cell(c, book) for c in parse_cells(row_blocks[0])]
    if not header:
        return ""
    out = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    for block in row_blocks[1:]:
        cells = [flatten_cell(c, book) for c in parse_cells(block)]
        cells = (cells + [""] * len(header))[: len(header)]
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out) + "\n"


def split_tabs(inner: str) -> list[tuple[str, str]]:
    tabs = []
    pos = 0
    while True:
        m = TAG_RE.search(inner, pos)
        if not m:
            break
        closing, selfc, name, attrs = parse_tag(m.group(0))
        if name == "tab" and not closing and not selfc:
            body, endpos = extract_block(inner, m.end(), "tab")
            tabs.append((attrs.get("label", "Tab"), body))
            pos = endpos
        else:
            pos = m.end()
    return tabs


# ---------------------------------------------------------------------------
# API 属性列表扁平化：{% details %} 递归 → 点路径表格
# ---------------------------------------------------------------------------

REQUIRED_RE = re.compile(r"\{%\s*mark\s*%\}\s*required\s*\{%\s*/mark\s*%\}")
REQ_SENTINEL = "@@REQ@@"
NAME_RE = re.compile(r"^\s*\*\*([^*]+?)\*\*\s*:\s*(.*)$")
BARE_RE = re.compile(r"^\s*\*\*([^*]+?)\*\*\s*$")


def pre_inline(text: str) -> str:
    """把行内标签就地替换成纯文本，保留块级标签。"""
    text = REQUIRED_RE.sub(" " + REQ_SENTINEL + " ", text)

    def repl(m):
        closing, selfc, name, attrs = parse_tag(m.group(0))
        if name == "badge":
            t = attrs.get("type", "")
            return {"supported": "支持", "not-supported": "不支持", "partial": "部分支持"}.get(t, t)
        if name in ("mark", "sup", "align", "class", "id", "icon"):
            return ""
        return m.group(0)

    return TAG_RE.sub(repl, text)


def clean_type(text: str) -> tuple[str, bool]:
    req = REQ_SENTINEL in text or bool(REQUIRED_RE.search(text))
    text = text.replace(REQ_SENTINEL, "")
    text = REQUIRED_RE.sub("", text)
    text = strip_inline_tags(text, "api").strip()
    return text.strip(), req


def split_hr(inner: str) -> list[str]:
    parts = []
    depth = 0
    seg_start = 0
    pos = 0
    while True:
        m = TAG_RE.search(inner, pos)
        if not m:
            parts.append(inner[seg_start:])
            break
        closing, selfc, name, _ = parse_tag(m.group(0))
        if name in ("details", "section", "tabs", "tab", "table") and not selfc:
            depth += -1 if closing else 1
        if name == "hr" and depth == 0:
            parts.append(inner[seg_start:m.start()])
            seg_start = m.end()
        pos = m.end()
    return parts


def add_row(rows: list, path: str, typ: str, req: bool, desc: str):
    desc = re.sub(r"\s+", " ", desc).strip()
    if not path:
        return
    for row in rows:
        if row["path"] == path:
            if desc and desc not in row["desc"]:
                row["desc"] = (row["desc"] + "；" + desc) if row["desc"] else desc
            if "是" not in row["req"] and req:
                row["req"] = "是"
            return
    rows.append({"path": path, "type": typ, "req": "是" if req else "否", "desc": desc})


def parse_summary(summary: str) -> tuple[str | None, str, bool, str]:
    """返回 (name | None, type, required, desc)。"""
    summary = pre_inline(summary)
    lines = [l.strip() for l in summary.splitlines() if l.strip()]
    if not lines:
        return None, "", False, ""
    m = NAME_RE.match(lines[0])
    if m:
        name = m.group(1).strip()
        typ, req = clean_type(m.group(2))
        desc = " ".join(lines[1:]).strip()
        return name, typ, req, desc
    m = BARE_RE.match(lines[0])
    if m:
        return None, m.group(1).strip(), False, " ".join(lines[1:]).strip()
    return None, lines[0], False, " ".join(lines[1:]).strip()


def leading_desc(text: str) -> str:
    parts = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.lower().startswith("value:"):
            parts.append("值：" + s.split(":", 1)[1].strip())
        elif s in ("Possible values:", "可能的取值："):
            parts.append("可选值：")
        elif re.match(r"^-\s+`[^`]+`", s):
            parts.append(s[1:].strip())
        else:
            parts.append(s)
    return " ".join(parts)


def split_leading(body: str) -> tuple[str, str]:
    lines = body.splitlines()
    for li, line in enumerate(lines):
        if NAME_RE.match(line) or line.lstrip().startswith("{%"):
            return "\n".join(lines[:li]), "\n".join(lines[li:])
    return body, ""


def parse_body(body: str, prefix: str, rows: list, parent_type: str = ""):
    """解析属性体：**name**: type 条目与 {% details %} 子结构混合。"""
    body = pre_inline(body)
    pos = 0
    pending = None  # {"path","type","req","desc_lines"}

    def close_pending():
        nonlocal pending
        if pending:
            add_row(rows, pending["path"], pending["type"], pending["req"], " ".join(pending["desc_lines"]))
            pending = None

    while True:
        m = TAG_RE.search(body, pos)
        text = body[pos:m.start() if m else len(body)]
        for line in text.splitlines():
            mm = NAME_RE.match(line)
            if mm:
                close_pending()
                name = mm.group(1).strip()
                typ, req = clean_type(mm.group(2))
                pending = {"path": prefix + name, "type": typ, "req": req, "desc_lines": []}
                continue
            if pending is not None and line.strip():
                stripped = line.strip()
                if stripped.lower().startswith("value:"):
                    pending["desc_lines"].append("值：" + stripped.split(":", 1)[1].strip())
                elif stripped == "Possible values:" or stripped == "可能的取值：":
                    pending["desc_lines"].append("可选值：")
                elif re.match(r"^-\s+`[^`]+`", stripped):
                    pending["desc_lines"].append(stripped[1:].strip())
                elif stripped.startswith("{%") and "Possible Types" in stripped:
                    continue
                else:
                    pending["desc_lines"].append(stripped)
        if not m:
            break
        closing, selfc, name, attrs = parse_tag(m.group(0))
        if name == "details" and not closing and not selfc:
            sub, endpos = extract_block(body, m.end(), "details")
            close_pending()
            dsummary, dbody = "", sub
            sm = TAG_RE.search(sub)
            if sm and parse_tag(sm.group(0))[2] == "summary":
                dsummary, sum_end = extract_block(sub, sm.end(), "summary")
                dbody = sub[sum_end:]
            dname, dtype, dreq, ddesc = parse_summary(dsummary)
            if dname:
                path = prefix + dname
                lead, rest = split_leading(dbody)
                lead_text = leading_desc(lead)
                desc = ddesc
                if lead_text:
                    desc = (desc + " " + lead_text).strip()
                add_row(rows, path, dtype, dreq, desc)
                parse_body(rest, path + ".", rows, dtype)
            else:
                parse_body(dbody, prefix, rows, dtype)
            pos = endpos
        elif name in ("section", "left-column", "right-column", "two-column-layout") and not closing and not selfc:
            sub, endpos = extract_block(body, m.end(), name)
            close_pending()
            parse_body(sub, prefix, rows, parent_type)
            pos = endpos
        else:
            pos = m.end()
    close_pending()


def flatten_properties(inner: str, level_heading: str = "") -> str:
    rows: list[dict] = []
    for entry in split_hr(inner):
        entry = entry.strip()
        if not entry:
            continue
        parse_body(entry, "", rows)
    if not rows:
        return convert(inner, "api")
    out = ["| 字段 | 类型 | 必填 | 说明 |", "| --- | --- | --- | --- |"]
    for row in rows:
        desc = row["desc"].replace("|", "／")
        typ = (row["type"] or "—").replace("|", "／")
        out.append(f"| `{row['path']}` | {typ} | {row['req']} | {desc or '—'} |")
    return "\n".join(out) + "\n"


def strip_summary_tags(text: str) -> str:
    return strip_inline_tags(text, "api")


def convert_cards(inner: str, book: str) -> str:
    cards = []
    for m in CARD_RE.finditer(inner):
        attrs = dict(re.findall(r'([\w-]+)="((?:[^"\\]|\\.)*)"', m.group(1)))
        title = attrs.get("title", "").replace("\\n", " ").strip()
        href = attrs.get("href", "")
        desc = attrs.get("description", "").replace("\\n", " ").strip()
        if href:
            cards.append(f"- [{title}]({href}) — {desc}")
        else:
            cards.append(f"- [{title}](#) — {desc}")
    if not cards:
        return ""
    return ":::cards\n" + "\n".join(cards) + "\n:::\n"


def convert(text: str, book: str) -> str:
    out = []
    pos = 0
    while True:
        m = TAG_RE.search(text, pos)
        if not m:
            out.append(convert_plain(text[pos:], book))
            break
        out.append(convert_plain(text[pos:m.start()], book))
        closing, selfc, name, attrs = parse_tag(m.group(0))
        if name == "card" and not closing:
            out.append("\n" + convert_cards(m.group(0), book) + "\n")
            pos = m.end()
            continue
        if closing or selfc or name in INLINE_TAGS or name not in BLOCK_TAGS:
            if name == "hr":
                out.append("\n\n---\n\n")
            elif name == "badge":
                t = attrs.get("type", "")
                out.append({"supported": "支持", "not-supported": "不支持", "partial": "部分支持"}.get(t, t))
            elif name == "icon":
                pass
            elif name in ("align", "class", "id"):
                pass
            elif name == "button":
                # 非自闭合的 button 在下方处理
                body, endpos = extract_block(text, m.end(), "button")
                label = convert_plain(body, book).strip()
                href = attrs.get("href", "#")
                out.append(f"[{label}]({href})")
                pos = endpos
                continue
            elif name == "video":
                vid = attrs.get("id", "")
                title = attrs.get("title", "观看视频")
                out.append(f"[▶ {title}](https://www.youtube.com/watch?v={vid})")
            pos = m.end()
            continue
        if name == "button":
            body, endpos = extract_block(text, m.end(), "button")
            label = convert_plain(body, book).strip()
            href = attrs.get("href", "#")
            out.append(f"[{label}]({href})")
            pos = endpos
            continue
        body, endpos = extract_block(text, m.end(), name)
        pos = endpos

        if name == "tabs":
            tabs = split_tabs(body)
            if not tabs:
                out.append(convert(body, book))
                continue
            chunks = [":::tabs"]
            for label, tbody in tabs:
                chunks.append(f"@tab {label}")
                chunks.append(convert(tbody, book).strip("\n"))
            chunks.append(":::")
            out.append("\n" + "\n\n".join(chunks) + "\n\n")
        elif name == "tab":
            out.append(convert(body, book))
        elif name == "callout":
            ctype = CALLOUT_MAP.get(attrs.get("type", "note"), "note")
            out.append(f"\n:::{ctype}\n{convert(body, book).strip(chr(10))}\n:::\n\n")
        elif name == "table":
            out.append("\n" + convert_table(body, book) + "\n")
        elif name == "details":
            summary, dbody = "", body
            sm = TAG_RE.search(body)
            if sm and parse_tag(sm.group(0))[2] == "summary":
                summary, sum_end = extract_block(body, sm.end(), "summary")
                dbody = body[sum_end:]
            label = " ".join(
                s.strip() for s in strip_inline_tags(summary, book).splitlines() if s.strip()
            )
            out.append(f"\n**{label}**\n\n{convert(dbody, book).strip(chr(10))}\n\n")
        elif name == "summary":
            out.append(f"\n**{strip_inline_tags(body, book).strip()}**\n")
        elif name == "section":
            cls = attrs.get("class", "")
            if "api-ref-property-list" in cls and book == "api":
                out.append("\n" + flatten_properties(body) + "\n")
            else:
                out.append(convert(body, book))
        elif name in ("two-column-layout", "left-column", "right-column"):
            out.append(convert(body, book))
        elif name == "card-grid":
            out.append("\n" + convert_cards(body, book) + "\n")
        elif name == "card":
            out.append("\n" + convert_cards(m.group(0), book) + "\n")
        else:
            out.append(convert(body, book))
    return "".join(out)


LINK_PATTERNS = [
    (re.compile(r"\(https://aistudio\.google\.com/docs(/([^)\s#?]*))?(#[^)\s]+)?\)"),
     lambda m: f"(/docs{m.group(2) or ''}{m.group(3) or ''})"),
    (re.compile(r"\(https://aistudio\.google\.com/api-reference(/([^)\s#?]*))?(#[^)\s]+)?\)"),
     lambda m: f"(/api-reference{m.group(2) or ''}{m.group(3) or ''})"),
    (re.compile(r"\(https://aistudio\.google\.com/docs\.md\)"), lambda m: "(/docs/)"),
]


def localize_links(text: str) -> str:
    for pat, repl in LINK_PATTERNS:
        text = pat.sub(repl, text)
    text = re.sub(r"(/docs/[^)\s#]*?)\.md(?=[#)\s])", r"\1", text)
    text = re.sub(r"(/api-reference/[^)\s#]*?)\.md(?=[#)\s])", r"\1", text)
    text = re.sub(r"(/docs/[^)\s#]*?)/index(?=[#)\s])", r"\1", text)
    text = re.sub(r"(/api-reference/[^)\s#]*?)/index(?=[#)\s])", r"\1", text)
    return text


def convert_plain(text: str, book: str) -> str:
    if not text:
        return text
    text = textwrap.dedent(text)
    text = strip_inline_tags(text, book)
    text = re.sub(r"(?m)^#{5,}\s+", "#### ", text)
    return text


def fix_fences(body: str) -> str:
    """配平代码围栏：处于打开状态时带语言的围栏行改写为纯围栏；EOF 未闭合则补齐。"""
    lines = body.splitlines()
    state_open = False
    for i, line in enumerate(lines):
        if re.match(r"^\s*```", line):
            if state_open:
                if line.strip() != "```":
                    lines[i] = "```"
                state_open = False
            else:
                state_open = True
    if state_open:
        lines.append("```")
    return "\n".join(lines)


def process(src_rel: str, book: str, title: str, slug: str) -> dict:
    src_file = SRC / src_rel.lstrip("/")
    if not src_file.exists():
        return {"slug": slug, "error": f"missing {src_file}"}
    raw = src_file.read_text(encoding="utf-8", errors="replace")
    # 去掉文件头部站点级 AI Agent Context 引用块
    lines = raw.splitlines()
    while lines and (not lines[0].strip() or lines[0].lstrip().startswith(">")):
        lines.pop(0)
    raw = "\n".join(lines)
    # 记录并去掉首个 H1（标题来自 frontmatter）
    h1 = ""
    m = re.search(r"^#\s+(.*)$", raw, re.M)
    if m:
        h1 = m.group(1)
        raw = raw[: m.start()] + raw[m.end():]
    body = convert(raw, book)
    body = localize_links(body)
    body = fix_fences(body)
    body = re.sub(r"\n{4,}", "\n\n\n", body).strip("\n")
    out_dir = STAGE / book
    out_dir.mkdir(parents=True, exist_ok=True)
    out_name = slug.replace("/", "__") + ".md"
    out_path = out_dir / out_name
    fm_title = title or h1
    body = re.sub(r"(?m)^@tab\s*$", "@tab Tab", body)
    out_path.write_text(
        f"---\ntitle: {fm_title}\ndescription: \nupdated: 2026-12-11\n---\n\n{body}\n",
        encoding="utf-8",
    )
    return {
        "slug": slug,
        "book": book,
        "title": fm_title,
        "upstream_title": h1,
        "source": src_rel,
        "staged": out_path.relative_to(ROOT).as_posix(),
        "lines": body.count("\n") + 1,
        "code_fences": len(re.findall(r"^```", body, re.M)) // 2,
        "tables": body.count("\n| --- |"),
        "headings": len(re.findall(r"^#{2,4}\s", body, re.M)),
    }


def main() -> int:
    args = sys.argv[1:]
    book_filter = None
    page_filter = None
    for i, a in enumerate(args):
        if a == "--book" and i + 1 < len(args):
            book_filter = args[i + 1]
        if a == "--page" and i + 1 < len(args):
            page_filter = args[i + 1]

    docs_index = json.loads((ROOT / "content/pages-index.json").read_text(encoding="utf-8"))["pages"]
    api_index = json.loads((ROOT / "content/api-pages-index.json").read_text(encoding="utf-8"))["pages"]

    tasks = []
    for p in docs_index:
        if p["slug"] == "home":
            continue
        if p["slug"].startswith("models/"):
            tasks.append(("models", p["source"], p.get("title", ""), p["slug"][len("models/"):]))
        else:
            tasks.append(("docs", p["source"], p.get("title", ""), p["slug"]))
    for p in api_index:
        if p["slug"] == "home":
            continue
        tasks.append(("api", p["source"], p.get("title", ""), p["slug"]))

    manifest = []
    for book, source, title, slug in tasks:
        if book_filter and book != book_filter:
            continue
        if page_filter and page_filter not in slug:
            continue
        info = process(source, book, title, slug)
        if "error" in info:
            print("ERROR", info)
        else:
            manifest.append(info)
            print(f"{book:6s} {slug:50s} {info['lines']:6d} lines  {info['code_fences']:3d} code  {info['tables']:3d} tables")

    mf_file = STAGE / "manifest.json"
    if book_filter is None and page_filter is None:
        mf_file.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total_lines = sum(m["lines"] for m in manifest)
    print(f"\n转换 {len(manifest)} 页，共 {total_lines} 行 -> {STAGE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
