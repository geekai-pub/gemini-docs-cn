#!/usr/bin/env python3
"""把 staging/manifest.json 划分为大小均衡的翻译批次。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGE = ROOT / "staging"
ASSIGN = STAGE / "assignments"
ASSIGN.mkdir(exist_ok=True)

BOOK_PLANS = {
    "docs": 7,
    "api": 6,
    "models": 1,
}


def target_for(book: str, slug: str) -> str:
    if book == "api":
        return f"content/api-pages/{slug}.md"
    if book == "models":
        return f"content/pages/models/{slug}.md"
    return f"content/pages/{slug}.md"


def main() -> None:
    manifest = json.loads((STAGE / "manifest.json").read_text(encoding="utf-8"))
    for m in manifest:
        m["bytes"] = (ROOT / m["staged"]).stat().st_size
    summary = []
    for book, count in BOOK_PLANS.items():
        items = sorted([m for m in manifest if m["book"] == book], key=lambda x: -x["bytes"])
        bins: list[list[dict]] = [[] for _ in range(count)]
        loads = [0] * count
        for item in items:
            idx = loads.index(min(loads))
            bins[idx].append(item)
            loads[idx] += item["bytes"]
        for i, bucket in enumerate(bins):
            files = []
            for m in sorted(bucket, key=lambda x: x["slug"]):
                files.append(
                    {
                        "staged": m["staged"],
                        "target": target_for(book, m["slug"]),
                        "title": m["title"],
                        "slug": m["slug"],
                        "book": book,
                    }
                )
            name = f"{book}-{i + 1}"
            path = ASSIGN / f"{name}.json"
            path.write_text(json.dumps(files, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            summary.append((name, len(files), loads[i] // 1024))
    print("batch          files   KB")
    for name, n, kb in summary:
        print(f"{name:14s} {n:4d} {kb:6d}")
    total_kb = sum(m["bytes"] for m in manifest) // 1024
    print(f"total {len(manifest)} files, {total_kb} KB")


if __name__ == "__main__":
    main()
