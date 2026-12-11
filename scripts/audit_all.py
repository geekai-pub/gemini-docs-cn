#!/usr/bin/env python3
"""全站翻译审计：遍历 staging/manifest.json，逐页对照校验 content 目标文件。"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("chk", ROOT / "scripts" / "check_translation.py")
chk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chk)


def target_for(book: str, slug: str) -> Path:
    if book == "api":
        return ROOT / f"content/api-pages/{slug}.md"
    if book == "models":
        return ROOT / f"content/pages/models/{slug}.md"
    return ROOT / f"content/pages/{slug}.md"


def main() -> int:
    manifest = json.loads((ROOT / "staging" / "manifest.json").read_text(encoding="utf-8"))
    ok = fail = missing = warn = 0
    fails = []
    for m in manifest:
        staged = ROOT / m["staged"]
        target = target_for(m["book"], m["slug"])
        if not target.exists():
            missing += 1
            fails.append((m["book"], m["slug"], "missing target"))
            continue
        src = staged.read_text(encoding="utf-8")
        dst = target.read_text(encoding="utf-8")
        problems = []
        fm, _ = chk.split_front(dst)
        for key in ("title", "description", "updated"):
            if not re.search(rf"^{key}:\s*\S", fm, re.M):
                problems.append(f"frontmatter lack {key}")
        sc, dc = chk.code_blocks(src), chk.code_blocks(dst)
        if len(sc) != len(dc):
            problems.append(f"code {len(sc)}->{len(dc)}")
        else:
            for i, (a, b) in enumerate(zip(sc, dc)):
                if a.strip() != b.strip():
                    problems.append(f"code block #{i + 1} changed")
                    break
        sh, dh = chk.headings(src), chk.headings(dst)
        if len(sh) != len(dh):
            problems.append(f"headings {len(sh)}->{len(dh)}")
        st, dt = chk.table_shape(src), chk.table_shape(dst)
        if len(st) != len(dt):
            problems.append(f"tables {len(st)}->{len(dt)}")
        else:
            for i, (a, b) in enumerate(zip(st, dt)):
                if a[0] != b[0] or a[2] != b[2]:
                    problems.append(f"table #{i + 1} shape")
                    break
        if chk.links(src) != chk.links(dst):
            problems.append("links differ")
        opens = len(re.findall(r"(?m)^:::\w+", dst))
        closes = len(re.findall(r"(?m)^:::$", dst))
        if opens != closes:
            problems.append(f"containers {opens}/{closes}")
        if problems:
            fail += 1
            fails.append((m["book"], m["slug"], "; ".join(problems)))
        else:
            ok += 1
        if chk.english_paragraphs(dst):
            warn += 1
    print(f"audit: OK {ok} | FAIL {fail} | missing {missing} | english-warn {warn}")
    for f in fails[:40]:
        print("  FAIL", f[0], f[1], "|", f[2])
    return 0 if fail == 0 and missing == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
