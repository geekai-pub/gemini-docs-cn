#!/usr/bin/env python3
"""翻译完整性校验：对照 staging 英文结构校验中文目标文件。

用法:
    python scripts/check_translation.py <staged> <target>

校验项:
    1. frontmatter 完整（title/description/updated）
    2. 代码块内容与顺序和暂存文件完全一致
    3. 标题数量与级别一致
    4. GFM 表格行数与每行列数一致
    5. 链接目标集合一致
    6. 容器（:::）开闭平衡
    7. 英文残留段落提示
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

CJK = re.compile(r"[\u4e00-\u9fff]")


def split_front(text: str) -> tuple[str, str]:
    if text.startswith("---"):
        m = re.match(r"^---\n.*?\n---\n?", text, re.S)
        if m:
            return text[: m.end()], text[m.end():]
    return "", text


def code_blocks(text: str) -> list[str]:
    blocks = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if re.match(r"^\s*```", lines[i]):
            body = []
            i += 1
            while i < len(lines) and not re.match(r"^\s*```", lines[i]):
                body.append(lines[i])
                i += 1
            blocks.append("\n".join(body))
            i += 1
        else:
            i += 1
    return blocks


def headings(text: str) -> list[tuple[int, str]]:
    out = []
    for line in text.splitlines():
        m = re.match(r"^(#{2,6})\s+(.*)$", line)
        if m:
            out.append((len(m.group(1)), m.group(2).strip()))
    return out


def table_shape(text: str) -> list[tuple[int, int, tuple[int, ...]]]:
    """每张表返回 (数据行数, 列数, 每行管道数元组)。"""
    tables = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1]):
            header_pipes = lines[i].count("|")
            rows = 0
            pipes = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                pipes.append(lines[i].count("|"))
                rows += 1
                i += 1
            tables.append((rows, header_pipes, tuple(pipes)))
        else:
            i += 1
    return tables


def links(text: str) -> list[str]:
    return sorted(re.findall(r"\]\(([^)\s]+)\)", text))


def english_paragraphs(text: str, limit: int = 12) -> list[str]:
    lines = text.splitlines()
    in_code = False
    flags = []
    for line in lines:
        if re.match(r"^\s*```", line):
            in_code = not in_code
            continue
        if in_code:
            continue
        s = line.strip()
        if not s or s.startswith(("|", ":::", "@tab", "#", "- ", "* ", ">")):
            continue
        if re.match(r"^\d+\.", s):
            continue
        words = re.findall(r"[A-Za-z][A-Za-z'-]+", s)
        if len(words) >= 10 and not CJK.search(s):
            flags.append(s[:120])
    return flags[:limit]


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    staged = Path(sys.argv[1])
    target = Path(sys.argv[2])
    if not staged.exists():
        print(f"FAIL staged 不存在: {staged}")
        return 1
    if not target.exists():
        print(f"FAIL target 不存在: {target}")
        return 1
    src = staged.read_text(encoding="utf-8")
    dst = target.read_text(encoding="utf-8")
    problems = []

    fm, _ = split_front(dst)
    for key in ("title", "description", "updated"):
        if not re.search(rf"^{key}:\s*\S", fm, re.M):
            problems.append(f"frontmatter 缺少 {key}")

    src_code = code_blocks(src)
    dst_code = code_blocks(dst)
    if len(src_code) != len(dst_code):
        problems.append(f"代码块数量不一致: 源 {len(src_code)} → 目标 {len(dst_code)}")
    else:
        for i, (a, b) in enumerate(zip(src_code, dst_code)):
            if a.strip() != b.strip():
                problems.append(f"第 {i + 1} 个代码块内容被改动")
                break

    src_h = headings(src)
    dst_h = headings(dst)
    if len(src_h) != len(dst_h):
        problems.append(f"标题数量不一致: 源 {len(src_h)} → 目标 {len(dst_h)}")
    else:
        for i, ((la, ta), (lb, tb)) in enumerate(zip(src_h, dst_h)):
            if la != lb:
                problems.append(f"第 {i + 1} 个标题级别不一致: {la} → {lb}")
                break

    src_t = table_shape(src)
    dst_t = table_shape(dst)
    if len(src_t) != len(dst_t):
        problems.append(f"表格数量不一致: 源 {len(src_t)} → 目标 {len(dst_t)}")
    else:
        for i, (a, b) in enumerate(zip(src_t, dst_t)):
            if a[0] != b[0] or a[2] != b[2]:
                problems.append(f"第 {i + 1} 张表结构不一致: 行数 {a[0]}→{b[0]}")
                break

    src_links, dst_links = links(src), links(dst)
    if src_links != dst_links:
        only_src = [x for x in set(src_links) if src_links.count(x) > dst_links.count(x)]
        only_dst = [x for x in set(dst_links) if dst_links.count(x) > src_links.count(x)]
        problems.append(f"链接不一致: 缺 {sorted(only_src)[:3]} 多 {sorted(only_dst)[:3]}")

    opens = len(re.findall(r"(?m)^:::\w+", dst))
    closes = len(re.findall(r"(?m)^:::$", dst))
    if opens != closes:
        problems.append(f"容器未配平: {opens} 开 / {closes} 闭")

    if re.search(r"(?m)^[^\S\r\n]*:::[^\S\r\n]+\w", dst):
        problems.append("容器语法含空格（应为 :::note 形式）")

    extras = english_paragraphs(dst)
    if problems:
        print("FAIL", target)
        for p in problems:
            print("  -", p)
        return 1
    print(f"OK   {target}（代码块 {len(dst_code)}，表格 {len(dst_t)}，标题 {len(dst_h)}）")
    if extras:
        print(f"  WARN 英文残留段落 {len(extras)} 处，例:")
        for e in extras[:5]:
            print("    >", e)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
