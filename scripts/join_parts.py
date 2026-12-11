#!/usr/bin/env python3
"""合并分片翻译：把 <target>.p1.md … <target>.pN.md 依次拼接为 <target>。

用法:
    python scripts/join_parts.py <target> <parts>
"""
import sys
from pathlib import Path


def main() -> int:
    target = Path(sys.argv[1])
    parts = int(sys.argv[2])
    out = []
    for i in range(1, parts + 1):
        part = target.with_name(target.name + f".p{i}.md")
        if not part.exists():
            print(f"缺少分片: {part}")
            return 1
        text = part.read_text(encoding="utf-8")
        if i > 1:
            # 非首片去掉重复 frontmatter
            if text.startswith("---"):
                end = text.find("\n---", 3)
                if end != -1:
                    text = text[end + 4 :]
        out.append(text.rstrip("\n"))
    target.write_text("\n\n".join(out) + "\n", encoding="utf-8")
    for i in range(1, parts + 1):
        target.with_name(target.name + f".p{i}.md").unlink(missing_ok=True)
    print(f"已合并 {parts} 片 -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
