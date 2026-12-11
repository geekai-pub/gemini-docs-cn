#!/usr/bin/env python3
"""从上游模型快照生成 /docs/models/<slug> 中文规格页。

输入: upstream/src/docs/models/*.md
输出: content/pages/models/<slug>.md
并在 content/pages/models.md 末尾维护「模型规格页索引」。
仅提取事实性规格（代码、数据类型、Token 上限、能力徽标），文字为中文整理。
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "upstream" / "src" / "docs" / "models"
OUT = ROOT / "content" / "pages" / "models"
MODELS_MD = ROOT / "content" / "pages" / "models.md"

DATA_ZH = {
    "Text": "文本", "Image": "图像", "Video": "视频", "Audio": "音频",
    "Documents": "文档", "Speech": "语音", "Music": "音乐", "Lyrics": "歌词",
}

CAP_ZH = {
    "Agentic video understanding": "智能体视频理解",
    "Audio generation": "音频生成",
    "Audio transcription": "音频转写",
    "Batch API": "Batch API",
    "Calibrated decisions": "校准决策",
    "Code execution": "代码执行",
    "Computer use": "计算机使用",
    "Context caching": "上下文缓存",
    "Custom vocabulary": "自定义词表",
    "File search": "文件搜索",
    "Flex inference": "Flex 推理",
    "Function calling": "函数调用",
    "Grounding with Google Maps": "Google 地图接地",
    "Grounding with Google Search": "Google 搜索接地",
    "Image generation": "图像生成",
    "Interactions API": "Interactions API",
    "Interactive world generation": "交互式世界生成",
    "Live API": "Live API",
    "Live translation": "实时翻译",
    "Priority inference": "优先推理",
    "Smart transcription": "智能转写",
    "Speaker diarization": "说话人分离",
    "Structured outputs": "结构化输出",
    "Thinking": "思考",
    "Tool retrieval": "工具检索",
    "URL context": "URL 上下文",
    "Word-level timestamps": "词级时间戳",
    "generateContent": "generateContent",
}

BADGE_QUAL = {
    "Async only": "仅异步",
    "Implicit only": "仅隐式",
    "Preview": "预览",
    "bundled Foley & speech": "内置拟音与语音",
    "configurable": "可配置",
    "defaults to static": "默认静态",
    "interleaved reasoning": "交错推理",
    "low, medium, high": "低、中、高",
    "low, medium, high, xhigh": "低、中、高、xhigh",
}

NOTE_ZH = {
    "Explicit caching is not supported.": "不支持显式缓存。",
    "`minimal` is not supported and returns an error.": "不支持 `minimal`，调用会返回错误。",
}


def strip_links(text: str) -> str:
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def table_cell(text: str, label: str) -> str:
    match = re.search(re.escape(label) + r"(.*?)\n\s*---", text, re.S)
    return match.group(1) if match else ""


def zh_types(value: str) -> str:
    value = clean(strip_links(value)).strip(" ,")
    if not value:
        return "—"
    for en, zh in DATA_ZH.items():
        value = re.sub(rf"\b{en}s?\b", zh, value)
    value = value.replace(", and ", "、").replace(" and ", "、").replace(", ", "、")
    return value


def parse_badge(attrs: str) -> str:
    type_m = re.search(r'type="([\w-]+)"', attrs)
    label_m = re.search(r'label=(?:"([^"]*)"|(\S+(?:\s+\([^)]*\))?))', attrs)
    label = (label_m.group(1) or label_m.group(2)).strip() if label_m else ""
    btype = type_m.group(1) if type_m else "supported"
    if not label:
        return "支持" if btype == "supported" else "不支持"
    if label.startswith("Supported"):
        rest = label[len("Supported"):].strip()
        if not rest:
            return "支持"
        qual = rest.strip("()")
        return f"支持（{BADGE_QUAL.get(qual, qual)}）"
    if label == "Uses Interactions API":
        return "通过 Interactions API 使用"
    return label


def parse_capabilities(block: str) -> list[dict]:
    caps = []
    pattern = re.compile(
        r"\[\*\*(?P<name>.+?)\*\*\]\((?P<url>[^)]+)\)\s*\n\s*"
        r"\{% badge(?P<badge>[^%]*)%\}"
        r"(?P<tail>(?:\s*\n\s*(?!Note:)[^\n{]*?)?(?:\s*\n\s*Note:\s*(?P<note>[^\n{]+))?)"
    )
    for m in pattern.finditer(block):
        name = m.group("name").strip("`")
        note = (m.group("note") or "").strip()
        caps.append(
            {
                "name": name,
                "url": m.group("url"),
                "badge": parse_badge(m.group("badge")),
                "note": NOTE_ZH.get(note, ""),
            }
        )
    return caps


def parse_tokens(block: str) -> tuple[str, str]:
    context = "—"
    out = "—"
    m = re.search(r"\*\*(?:Context window[^*]*|Input token limit)\*\*\s*([0-9,]+)", block)
    if m:
        context = f"{m.group(1)} tokens（输入输出合计）" if "Context window" in m.group(0) else f"{m.group(1)} tokens"
    m = re.search(r"\*\*(?:Max output|Output token limit)\*\*\s*([^\n]+)", block)
    if m:
        raw = clean(strip_links(m.group(1)))
        raw = raw.replace("(default synchronous)", "（默认同步）")
        raw = raw.replace("(with long decode)", "（长解码）")
        raw = raw.replace("up to ", "最高 ")
        out = raw
    return context, out


def build_page(path: Path) -> tuple[str, str, str]:
    text = path.read_text(encoding="utf-8")
    h1_m = re.search(r"^# (.+)$", text, re.M)
    h1 = h1_m.group(1).strip() if h1_m else path.stem
    code_m = re.search(r"Model code(.*?)\n\s*---", text, re.S)
    code = ""
    if code_m:
        c = re.search(r"`([^`]+)`", code_m.group(1))
        code = c.group(1) if c else ""
    code = code or path.stem

    types_block = table_cell(text, "Supported data types")
    inputs = re.search(r"\*\*Inputs\*\*\s*(.*?)(?=\*\*Output\*\*|\Z)", types_block, re.S)
    outputs = re.search(r"\*\*Output\*\*\s*(.*)", types_block, re.S)

    tokens_block = table_cell(text, "Token limits")
    context_limit, max_output = parse_tokens(tokens_block)

    caps_block_m = re.search(r"Capabilities(.*?)\{% /table %\}", text, re.S)
    caps = parse_capabilities(caps_block_m.group(1)) if caps_block_m else []

    whats_new = re.search(r"What's new in ([^\]]*)\]\((/docs/whats-new-[^)#]+)", text)
    title = f"{h1} 规格"
    desc = f"{h1}（`{code}`）模型规格速查：输入输出类型、Token 上限与能力支持。"

    lines = [
        "---",
        f"title: {title}",
        f"description: {desc}",
        "updated: 2026-12-11",
        "---",
        "",
        f"{h1}（`{code}`）是 Gemini API 模型目录中的模型。本页汇总其输入输出类型、Token 限制与能力支持，便于选型与接入核对；各项能力的详细用法请参阅对应的专题页面。",
        "",
        "## 规格",
        "",
        "| 项目 | 说明 |",
        "| --- | --- |",
        f"| 模型代码 | `{code}` |",
        f"| 输入类型 | {zh_types(inputs.group(1)) if inputs else '—'} |",
        f"| 输出类型 | {zh_types(outputs.group(1)) if outputs else '—'} |",
        f"| 上下文窗口 | {context_limit} |",
        f"| 最大输出 | {max_output} |",
        "",
    ]
    if caps:
        lines += ["## 能力支持", "", "| 能力 | 支持情况 | 备注 |", "| --- | --- | --- |"]
        for cap in caps:
            name = CAP_ZH.get(cap["name"], cap["name"])
            url = cap["url"]
            label = f"[{name}]({url})" if url.startswith("/docs/") else name
            lines.append(f"| {label} | {cap['badge']} | {cap['note'] or '—'} |")
        lines.append("")
    lines += [
        "## 相关页面",
        "",
        ":::cards",
        "- [所有模型](/docs/models) — 查看全部模型与定位对比。",
        "- [选择模型](/docs/choosing-a-model) — 按任务、延迟与成本选型。",
    ]
    if whats_new:
        lines.append(f"- [{whats_new.group(1)}]({whats_new.group(2)}) — 本模型的发布说明与迁移指引。")
    lines += [":::", ""]
    return path.stem, title, "\n".join(lines)


def update_models_index(entries: list[tuple[str, str]]) -> None:
    if not MODELS_MD.exists():
        return
    text = MODELS_MD.read_text(encoding="utf-8")
    marker = "## 模型规格页索引"
    if marker in text:
        text = text.split(marker)[0].rstrip() + "\n"
    rows = "\n".join(
        f"| [{title}](/docs/models/{slug}) | `{slug}` |" for slug, title in sorted(entries)
    )
    appendix = (
        f"\n{marker}\n\n"
        "以下页面按模型代码逐一列出完整规格（输入输出、Token 上限与能力支持）：\n\n"
        "| 页面 | 模型代码 |\n| --- | --- |\n" + rows + "\n"
    )
    MODELS_MD.write_text(text.rstrip() + appendix, encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    entries = []
    for path in sorted(SRC.glob("*.md")):
        slug, title, page = build_page(path)
        (OUT / f"{slug}.md").write_text(page, encoding="utf-8")
        entries.append((slug, title))
    update_models_index(entries)
    print(f"生成 {len(entries)} 个模型规格页 -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
