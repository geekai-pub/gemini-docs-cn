#!/usr/bin/env python3
"""上游文档每日同步。

流程：
1. 读取 content/nav.json、api-nav.json 与两个 pages-index，得到 Docs 与
   API reference 两本书的「中文页面 → 上游路径」映射。
2. 拉取 https://aistudio.google.com/llms.txt，发现两个入口的页面增删。
3. 逐页拉取 Markdown 版本（失败时回退到 HTML 并提取正文）。
4. 以 SHA-256 指纹比对 upstream/manifest.json（首次可用 upstream/src 快照播种基线）：
   - 首次运行：建立基线，不产生待办；
   - 内容变化：保存快照、生成 unified diff，写入 upstream/changes/queue.json；
   - 页面新增/删除：作为独立条目写入队列。
5. 同步任务从不覆盖 content/ 下的中文页面——变更需人工审校后更新。

用法：
    python scripts/sync_upstream.py                 # 日常同步
    python scripts/sync_upstream.py --dry-run       # 只检查，不写文件
    python scripts/sync_upstream.py --page pricing  # 只同步指定页面
    python scripts/sync_upstream.py --no-html-fallback

环境变量：
    UPSTREAM_COOKIE   上游需要登录时提供的 Cookie
    UPSTREAM_UA       自定义 User-Agent
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
NAV_FILE = ROOT / "content" / "nav.json"
API_NAV_FILE = ROOT / "content" / "api-nav.json"
DOCS_INDEX_FILE = ROOT / "content" / "pages-index.json"
API_INDEX_FILE = ROOT / "content" / "api-pages-index.json"
UPSTREAM_DIR = ROOT / "upstream"
SNAPSHOT_DIR = UPSTREAM_DIR / "snapshots"
CHANGES_DIR = UPSTREAM_DIR / "changes"
QUEUE_FILE = UPSTREAM_DIR / "changes" / "queue.json"
MANIFEST_FILE = UPSTREAM_DIR / "manifest.json"
STATUS_FILE = UPSTREAM_DIR / "status" / "latest.json"
LOG_FILE = UPSTREAM_DIR / "sync.log"

SOURCE_ORIGIN = "https://aistudio.google.com"
LLMS_URL = SOURCE_ORIGIN + "/llms.txt"
DEFAULT_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36 AIStudioDocsCN-Sync/1.0"
)


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def log(message: str, *, echo: bool = True, logfile: bool = True) -> None:
    if echo:
        print(message)
    if logfile:
        try:
            LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
            with LOG_FILE.open("a", encoding="utf-8") as handle:
                handle.write(f"[{now_iso()}] {message}\n")
        except OSError:
            pass


def normalize_path(value: str) -> str:
    if value.startswith(("http://", "https://")):
        value = urlsplit(value).path
    value = value.split("#", 1)[0].split("?", 1)[0]
    value = re.sub(r"\.md$", "", value)
    value = re.sub(r"/index$", "", value)
    value = value.rstrip("/")
    return value or "/"


def load_json_pages(path: Path) -> list[dict]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    return data.get("pages", []) if isinstance(data, dict) else data


def load_nav() -> list[dict]:
    pages: list[dict] = []
    for book, nav_file, index_file in (
        ("docs", NAV_FILE, DOCS_INDEX_FILE),
        ("api", API_NAV_FILE, API_INDEX_FILE),
    ):
        book_pages: list[dict] = []
        if nav_file.exists():
            nav = json.loads(nav_file.read_text(encoding="utf-8"))
            for section in nav["sections"]:
                for item in section["items"]:
                    book_pages.append(
                        {
                            "book": book,
                            "slug": item["slug"],
                            "key": f"{book}:{item['slug']}",
                            "title": item["title"],
                            "section": section["title"],
                            "source_path": normalize_path(item["source"]),
                            "source_md": item["source"] if item["source"].endswith(".md") else item["source"] + ".md",
                        }
                    )
        known = {page["source_path"] for page in book_pages}
        for entry in load_json_pages(index_file):
            if entry["path"] in known:
                continue
            book_pages.append(
                {
                    "book": book,
                    "slug": entry["slug"],
                    "key": f"{book}:{entry['slug']}",
                    "title": entry["title"],
                    "section": "模型规格" if book == "docs" else "API 参考",
                    "source_path": normalize_path(entry["source"]),
                    "source_md": entry["source"] if entry["source"].endswith(".md") else entry["source"] + ".md",
                }
            )
        seen_keys = {page["key"] for page in pages}
        pages.extend(page for page in book_pages if page["key"] not in seen_keys)
    return pages


def fetch(url: str, *, timeout: float, retries: int, cookie: str | None, ua: str) -> tuple[int, str, bytes]:
    headers = {
        "User-Agent": ua,
        "Accept": "text/markdown, text/plain, text/html;q=0.9, */*;q=0.8",
        "Accept-Encoding": "identity",
    }
    if cookie:
        headers["Cookie"] = cookie
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            request = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.status, response.headers.get("Content-Type", ""), response.read()
        except urllib.error.HTTPError as error:
            if error.code < 500 and error.code != 429:
                return error.code, error.headers.get("Content-Type", "") if error.headers else "", b""
            last_error = error
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            last_error = error
        if attempt < retries:
            time.sleep(min(8.0, 1.2 * (2 ** (attempt - 1))))
    raise RuntimeError(f"请求失败: {url} ({last_error})")


class TextExtractor(HTMLParser):
    SKIP_TAGS = {"script", "style", "noscript", "svg", "template", "nav", "header", "footer"}
    BLOCK_TAGS = {
        "p", "div", "section", "article", "li", "tr", "h1", "h2", "h3", "h4",
        "h5", "h6", "br", "table", "pre", "blockquote",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip_depth = 0
        self.main_depth = 0
        self.saw_main = False

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP_TAGS:
            self.skip_depth += 1
        if tag == "main":
            self.saw_main = True
            self.main_depth += 1
        if tag in self.BLOCK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP_TAGS and self.skip_depth > 0:
            self.skip_depth -= 1
        if tag == "main" and self.main_depth > 0:
            self.main_depth -= 1
        if tag in self.BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data):
        if self.skip_depth:
            return
        text = data.strip()
        if text:
            self.parts.append(text + " ")

    def text(self) -> str:
        raw = "".join(self.parts)
        lines = [re.sub(r"\s+", " ", line).strip() for line in raw.split("\n")]
        lines = [line for line in lines if line]
        return "\n".join(lines)


def extract_html_text(html_bytes: bytes) -> str:
    parser = TextExtractor()
    try:
        parser.feed(html_bytes.decode("utf-8", errors="replace"))
    except Exception:
        return html_bytes.decode("utf-8", errors="replace")
    text = parser.text()
    return text[:600000]


def sha256_of_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def page_urls(source_path: str, source_md: str) -> tuple[str, str]:
    html_url = SOURCE_ORIGIN + source_path
    markdown_url = SOURCE_ORIGIN + (source_md if source_md.endswith(".md") else source_path + ".md")
    return html_url, markdown_url


def parse_llms(text: str) -> list[dict]:
    entries = []
    for title, url in re.findall(r"\[([^\]\n]+)\]\((https://aistudio\.google\.com[^)\s]+)\)", text):
        if "?" in url:
            continue
        path = normalize_path(url)
        if not (
            path == "/docs"
            or path.startswith("/docs/")
            or path == "/api-reference"
            or path.startswith("/api-reference/")
        ):
            continue
        entries.append({"title": title.strip(), "path": path, "url": SOURCE_ORIGIN + path})
    seen = {}
    for entry in entries:
        seen[entry["path"]] = entry
    return list(seen.values())


def write_diff(slug: str, old_text: str, new_text: str) -> Path | None:
    diff_lines = list(
        difflib.unified_diff(
            old_text.splitlines(),
            new_text.splitlines(),
            fromfile=f"upstream/previous/{slug}",
            tofile=f"upstream/current/{slug}",
            lineterm="",
        )
    )
    if not diff_lines:
        return None
    day = datetime.now().strftime("%Y-%m-%d")
    diff_path = CHANGES_DIR / day / f"{slug}.diff"
    diff_path.parent.mkdir(parents=True, exist_ok=True)
    diff_path.write_text("\n".join(diff_lines) + "\n", encoding="utf-8")
    return diff_path


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def seed_from_src(pages: list[dict], manifest: dict) -> int:
    seeded = 0
    for page in pages:
        src = UPSTREAM_DIR / "src" / page["source_md"].lstrip("/")
        if not src.exists():
            continue
        text = src.read_text(encoding="utf-8", errors="replace")
        manifest["pages"][page["key"]] = {
            "sha256": sha256_of_text(text),
            "fetched_at": datetime.fromtimestamp(src.stat().st_mtime).astimezone().isoformat(timespec="seconds"),
            "source_url": SOURCE_ORIGIN + page["source_md"],
            "snapshot": src.relative_to(ROOT).as_posix(),
            "kind": "md",
            "seeded": True,
        }
        seeded += 1
    return seeded


def main() -> int:
    parser = argparse.ArgumentParser(description="同步上游 Gemini API 文档快照并生成审校队列")
    parser.add_argument("--timeout", type=float, default=30.0, help="单请求超时秒数（默认 30）")
    parser.add_argument("--retries", type=int, default=3, help="失败重试次数（默认 3）")
    parser.add_argument("--delay", type=float, default=0.4, help="请求间隔秒数（默认 0.4）")
    parser.add_argument("--page", action="append", default=[], help="只同步指定 slug 或路径，可重复")
    parser.add_argument("--dry-run", action="store_true", help="只检查，不写入任何文件")
    parser.add_argument("--no-html-fallback", action="store_true", help="Markdown 不可用时不做 HTML 回退")
    args = parser.parse_args()

    cookie = os.environ.get("UPSTREAM_COOKIE") or None
    ua = os.environ.get("UPSTREAM_UA") or DEFAULT_UA

    pages = load_nav()
    if args.page:
        wanted = {p.lower() for p in args.page}
        pages = [
            p
            for p in pages
            if p["slug"].lower() in wanted
            or p["source_path"].lower() in wanted
            or any(p["source_path"].endswith("/" + w) for w in wanted)
        ]
        if not pages:
            log("没有匹配 --page 的页面，退出。", echo=True)
            return 2

    manifest = load_json(MANIFEST_FILE, {"version": 1, "pages": {}})
    manifest.setdefault("pages", {})
    queue = load_json(QUEUE_FILE, {"updated_at": None, "items": {}})
    queue.setdefault("items", {})
    first_run = not manifest["pages"]
    seeded = 0
    if first_run and not args.dry_run:
        seeded = seed_from_src(pages, manifest)
        if seeded:
            log(f"已用 upstream/src 快照播种基线 {seeded} 页（两本书）。")

    if not args.dry_run:
        SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)
        CHANGES_DIR.mkdir(parents=True, exist_ok=True)
        UPSTREAM_DIR.joinpath("status").mkdir(parents=True, exist_ok=True)

    # 1. 上游页面清单
    upstream_entries: list[dict] | None = None
    try:
        status, _ctype, body = fetch(LLMS_URL, timeout=args.timeout, retries=args.retries, cookie=cookie, ua=ua)
        if status == 200 and body:
            upstream_entries = parse_llms(body.decode("utf-8", errors="replace"))
            log(f"llms.txt 获取成功，发现 {len(upstream_entries)} 个上游文档页面。")
        else:
            log(f"llms.txt 返回 HTTP {status}，跳过页面增删检测。")
    except RuntimeError as error:
        log(f"{error}（跳过页面增删检测）")

    # 2. 逐页同步
    summary = {
        "total": len(pages),
        "baseline": 0,
        "unchanged": 0,
        "changed": 0,
        "failed": 0,
        "skipped": 0,
    }
    page_status: dict[str, dict] = {}
    changed_slugs: list[str] = []
    failed_slugs: list[str] = []

    for index, page in enumerate(pages, start=1):
        slug = page["slug"]
        key = page["key"]
        source_path = page["source_path"]
        html_url, markdown_url = page_urls(source_path, page["source_md"])
        prefix = f"[{index}/{len(pages)}] {page['book']}:{slug:<30}"

        content_text: str | None = None
        snapshot_kind = "md"
        http_note = ""

        try:
            status, ctype, body = fetch(markdown_url, timeout=args.timeout, retries=args.retries, cookie=cookie, ua=ua)
            if status == 200 and body and not ("html" in ctype.lower() and b"<html" in body[:400].lower()):
                content_text = body.decode("utf-8", errors="replace")
                http_note = "markdown"
            else:
                http_note = f"markdown HTTP {status}"
        except RuntimeError as error:
            http_note = str(error)

        if content_text is None and not args.no_html_fallback:
            try:
                status, ctype, body = fetch(html_url, timeout=args.timeout, retries=args.retries, cookie=cookie, ua=ua)
                if status == 200 and body:
                    extractor_text = extract_html_text(body)
                    if extractor_text.strip():
                        content_text = extractor_text
                        snapshot_kind = "html"
                        http_note += " → HTML 回退"
                    else:
                        http_note += f"; HTML {status} 无正文"
                else:
                    http_note += f"; HTML {status}"
            except RuntimeError as error:
                http_note += f"; {error}"

        if content_text is None:
            summary["failed"] += 1
            failed_slugs.append(slug)
            page_status[slug] = {"status": "failed", "detail": http_note}
            log(f"{prefix} 失败    {http_note}")
            time.sleep(args.delay)
            continue

        digest = sha256_of_text(content_text)
        snapshot_rel = f"upstream/snapshots/{page['book']}/{slug}.{snapshot_kind}"
        snapshot_path = ROOT / snapshot_rel
        previous = manifest["pages"].get(key)

        if previous and previous.get("sha256") == digest:
            summary["unchanged"] += 1
            page_status[key] = {"status": "unchanged", "sha256": digest, "detail": http_note}
            log(f"{prefix} 未变化")
        elif previous is None:
            summary["baseline"] += 1
            page_status[key] = {"status": "baseline", "sha256": digest, "detail": http_note}
            if not args.dry_run:
                snapshot_path.parent.mkdir(parents=True, exist_ok=True)
                snapshot_path.write_text(content_text, encoding="utf-8")
                manifest["pages"][key] = {
                    "sha256": digest,
                    "fetched_at": now_iso(),
                    "source_url": markdown_url if snapshot_kind == "md" else html_url,
                    "snapshot": snapshot_rel,
                    "kind": snapshot_kind,
                }
            log(f"{prefix} 建立基线")
        else:
            summary["changed"] += 1
            changed_slugs.append(key)
            diff_rel = ""
            if not args.dry_run:
                old_text = ""
                old_snapshot = previous.get("snapshot")
                if old_snapshot:
                    old_path = ROOT / old_snapshot
                    if old_path.exists():
                        old_text = old_path.read_text(encoding="utf-8", errors="replace")
                diff_path = write_diff(f"{page['book']}__{slug.replace('/', '__')}", old_text, content_text)
                if diff_path:
                    diff_rel = diff_path.relative_to(ROOT).as_posix()
                snapshot_path.parent.mkdir(parents=True, exist_ok=True)
                snapshot_path.write_text(content_text, encoding="utf-8")
                manifest["pages"][key] = {
                    "sha256": digest,
                    "fetched_at": now_iso(),
                    "source_url": markdown_url if snapshot_kind == "md" else html_url,
                    "snapshot": snapshot_rel,
                    "kind": snapshot_kind,
                }
                entry = queue["items"].get(key, {})
                entry.update(
                    {
                        "type": "page_changed",
                        "book": page["book"],
                        "slug": slug,
                        "title": page["title"],
                        "section": page["section"],
                        "page_url": html_url,
                        "markdown_url": markdown_url,
                        "old_sha256": previous.get("sha256"),
                        "new_sha256": digest,
                        "diff_file": diff_rel,
                        "snapshot": snapshot_rel,
                        "last_detected_at": now_iso(),
                        "status": "pending",
                    }
                )
                entry.setdefault("first_detected_at", entry["last_detected_at"])
                entry.setdefault("detected_count", 0)
                entry["detected_count"] = int(entry.get("detected_count", 0)) + 1
                queue["items"][key] = entry
            page_status[key] = {
                "status": "changed",
                "sha256": digest,
                "previous_sha256": previous.get("sha256"),
                "diff": diff_rel,
                "detail": http_note,
            }
            log(f"{prefix} 有变化  {diff_rel or '(未写入)'}")

        time.sleep(args.delay)

    # 3. 上游页面增删
    added: list[str] = []
    removed: list[str] = []
    if upstream_entries and not args.page:
        known_paths = {p["source_path"] for p in load_nav()}
        upstream_paths = {e["path"] for e in upstream_entries}
        for entry in upstream_entries:
            if entry["path"] not in known_paths:
                added.append(entry["path"])
                if not args.dry_run:
                    key = "new:" + entry["path"]
                    item = queue["items"].get(key, {})
                    item.update(
                        {
                            "type": "new_page",
                            "upstream_url": entry["url"],
                            "title": entry["title"],
                            "last_detected_at": now_iso(),
                            "status": "pending",
                        }
                    )
                    item.setdefault("first_detected_at", item["last_detected_at"])
                    queue["items"][key] = item
        for page in load_nav():
            if page["source_path"] not in upstream_paths and page["source_path"] not in ("/docs", "/api-reference"):
                removed.append(page["key"])
                if not args.dry_run:
                    key = "removed:" + page["key"]
                    item = queue["items"].get(key, {})
                    item.update(
                        {
                            "type": "removed_page",
                            "book": page["book"],
                            "slug": page["slug"],
                            "title": page["title"],
                            "source_path": page["source_path"],
                            "last_detected_at": now_iso(),
                            "status": "pending",
                        }
                    )
                    item.setdefault("first_detected_at", item["last_detected_at"])
                    queue["items"][key] = item

    # 4. 持久化
    pending = 0
    if not args.dry_run:
        queue["updated_at"] = now_iso()
        pending = sum(1 for item in queue["items"].values() if item.get("status") == "pending")
        QUEUE_FILE.write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        manifest["last_run"] = now_iso()
        MANIFEST_FILE.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        payload = {
            "generated_at": now_iso(),
            "dry_run": False,
            "summary": summary,
            "added_upstream": added,
            "removed_upstream": removed,
            "queue_pending": pending,
            "pages": page_status,
        }
        STATUS_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # 5. 报告
    print("")
    print("=" * 72)
    print(f"同步完成：共 {summary['total']} 页 | 基线 {summary['baseline']} | 未变 {summary['unchanged']}"
          f" | 变更 {summary['changed']} | 失败 {summary['failed']}")
    if added:
        print(f"上游新增页面 {len(added)} 个：")
        for path in added:
            print(f"  + {path}")
    if removed:
        print(f"上游页面可能已移除：{', '.join(removed)}")
    if changed_slugs:
        print(f"待审校页面：{', '.join(changed_slugs)}")
        print("下一步：查看 upstream/changes/ 下的 diff，人工更新 content/pages/<slug>.md 后，")
        print("将 queue.json 中对应条目的 status 改为 reviewed，并重新构建站点。")
    if first_run and not args.dry_run:
        print("首次运行已建立基线；下一次运行开始检测变化。")
    print(f"状态报告：{STATUS_FILE.relative_to(ROOT).as_posix()}")
    print("=" * 72)

    if summary["failed"] == summary["total"] and summary["total"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
