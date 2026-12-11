#!/usr/bin/env python3
"""本地静态服务器：支持 clean URL（/docs/get-started -> /docs/get-started/index.html）。

用法:
    python serve.py [端口] [--no-build]

默认为 8080 端口；若 dist/ 不存在会先执行构建。
"""
from __future__ import annotations

import http.server
import os
import socketserver
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"

port = 8080
for arg in sys.argv[1:]:
    if arg.isdigit():
        port = int(arg)

os.chdir(DIST if DIST.exists() else ROOT)


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):  # noqa: N802
        path = self.translate_path(self.path)
        if self.path.split("?")[0] == "/":
            pass
        elif not os.path.exists(path):
            candidate = Path(path) / "index.html"
            if candidate.exists():
                self.path = self.path.split("?")[0].rstrip("/") + "/index.html"
            else:
                not_found = DIST / "404.html"
                if not_found.exists():
                    self.send_response(404)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    body = not_found.read_bytes()
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return
        return super().do_GET()

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    if not DIST.exists():
        print("dist/ 不存在，正在构建…")
        subprocess.run([sys.executable, str(ROOT / "build.py")], check=True, cwd=ROOT)
        os.chdir(DIST)
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    socketserver.ThreadingTCPServer.daemon_threads = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", port), Handler) as httpd:
        print(f"本地预览: http://localhost:{port}/docs/ 与 http://localhost:{port}/api-reference/  (Ctrl+C 停止)")
        httpd.serve_forever()
