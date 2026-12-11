#!/usr/bin/env python3
"""本地接收器：把浏览器从上游抓取的内容落盘到 upstream/src/。

配合浏览器控制台 fetch 使用（源站页面内 POST）。仅监听 127.0.0.1。
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "upstream" / "src"
LOG_FILE = ROOT / "upstream" / "fetch.log"
PORT = 8090

SAFE_PATH = re.compile(r"^/[A-Za-z0-9._~/-]*$")


class Handler(BaseHTTPRequestHandler):
    def _cors(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def do_OPTIONS(self) -> None:  # noqa: N802
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_POST(self) -> None:  # noqa: N802
        if urlsplit(self.path).path != "/ingest":
            self.send_response(404)
            self._cors()
            self.end_headers()
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            url_path = urlsplit(payload["url"]).path
            content = payload["content"]
            if not isinstance(content, str) or not SAFE_PATH.match(url_path) or ".." in url_path:
                raise ValueError("bad payload")
            rel = url_path.lstrip("/")
            if not rel or rel.endswith("/"):
                rel += "index.md"
            target = (SRC_DIR / rel).resolve()
            if SRC_DIR.resolve() not in target.parents:
                raise ValueError("path escape")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            with LOG_FILE.open("a", encoding="utf-8") as log:
                log.write(f"[{datetime.now().isoformat(timespec='seconds')}] {url_path} {len(content)} -> {rel}\n")
            body = json.dumps({"ok": True, "file": rel}, ensure_ascii=False).encode()
            self.send_response(200)
        except Exception as error:  # noqa: BLE001
            body = json.dumps({"ok": False, "error": str(error)}).encode()
            self.send_response(400)
        self._cors()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    print(f"ingest listening on http://127.0.0.1:{PORT}/ingest -> {SRC_DIR}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
