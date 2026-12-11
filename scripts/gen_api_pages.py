#!/usr/bin/env python3
"""生成 /api-reference/* 中文页面（结构与字段速查）。

输入: upstream/src/api-reference/**.md + content/api-nav.json
输出: content/api-pages/<key>.md（API 首页 /api-reference 由 content/api-reference.md 提供）
页面为中文结构化摘要：HTTP 端点、方法索引、参数与数据模型字段表；
字段名/类型保持原样，字段说明使用通用中文词汇表，不收录上游英文长文。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "upstream" / "src"
OUT = ROOT / "content" / "api-pages"
NAV = ROOT / "content" / "api-nav.json"

SECTION_ZH = {
    "Parameters": "请求参数",
    "Request Body": "请求体",
    "Response": "响应",
    "Resources": "资源模型",
    "Data Models": "数据模型",
    "Methods": "方法",
    "Session configuration": "会话配置",
    "Send messages": "发送消息",
    "Receive messages": "接收消息",
    "Session lifecycle and close codes": "会话生命周期与关闭码",
    "Ephemeral authentication tokens": "临时认证令牌",
    "WebSocket close codes and inactivity": "WebSocket 关闭码与不活跃处理",
    "Capability and feature support": "能力与特性支持",
    "Configure API version in an SDK": "在 SDK 中配置 API 版本",
    "More information on types": "类型参考",
}

HEAD_ZH = {
    **SECTION_ZH,
    "Gemini Interactions API": "Interactions API",
    "Gemini Agents API": "智能体 API（Agents）",
    "Gemini Webhooks API": "Webhooks API",
    "Gemini Triggers API": "触发器 API（Triggers）",
    "Gemini Environments API": "环境 API（Environments）",
    "Gemini Voices API": "语音 API（Voices）",
    "Gemini Credentials API": "凭证 API（Credentials）",
    "Gemini Decisions API": "决策 API（Decisions）",
    "Generating content": "GenerateContent（内容生成）",
    "Models": "模型服务（Models）",
    "Batch API": "Batch API",
    "Using files": "Files API（文件）",
    "Counting tokens": "Token 计数",
    "Caching": "上下文缓存（Caching）",
    "Embeddings": "嵌入（Embeddings）",
    "File Search Stores": "文件搜索存储",
    "Documents": "文件搜索文档",
}

FIELD_ZH = {
    "name": "资源名 / 标识",
    "id": "标识",
    "display_name": "显示名称",
    "displayName": "显示名称",
    "description": "说明",
    "model": "模型代码",
    "model_version": "模型版本",
    "input": "输入内容",
    "inputs": "输入内容",
    "output": "输出内容 / 结果",
    "outputs": "输出内容 / 结果",
    "config": "配置项",
    "metadata": "元数据",
    "labels": "标签",
    "create_time": "创建时间",
    "createTime": "创建时间",
    "update_time": "更新时间",
    "updateTime": "更新时间",
    "expire_time": "过期时间",
    "expireTime": "过期时间",
    "state": "状态",
    "status": "状态",
    "error": "错误信息",
    "done": "是否完成",
    "type": "类型",
    "content": "内容",
    "contents": "内容列表",
    "role": "角色",
    "parts": "内容分片",
    "text": "文本",
    "system_instruction": "系统指令",
    "systemInstruction": "系统指令",
    "generation_config": "生成配置",
    "generationConfig": "生成配置",
    "tools": "工具列表",
    "tool_config": "工具配置",
    "toolConfig": "工具配置",
    "safety_settings": "安全设置",
    "safetySettings": "安全设置",
    "cached_content": "缓存内容",
    "cachedContent": "缓存内容",
    "usage": "用量信息",
    "usage_metadata": "用量元数据",
    "usageMetadata": "用量元数据",
    "input_tokens": "输入 token 数",
    "output_tokens": "输出 token 数",
    "total_tokens": "总 token 数",
    "token_count": "token 数量",
    "tokenCount": "token 数量",
    "next_page_token": "下一页令牌",
    "nextPageToken": "下一页令牌",
    "page_size": "分页大小",
    "pageSize": "分页大小",
    "page_token": "分页令牌",
    "pageToken": "分页令牌",
    "mime_type": "MIME 类型",
    "mimeType": "MIME 类型",
    "size_bytes": "大小（字节）",
    "sizeBytes": "大小（字节）",
    "uri": "资源 URI",
    "src": "源地址",
    "score": "分数",
    "index": "序号",
    "arguments": "调用参数",
    "args": "调用参数",
    "response": "响应",
    "request": "请求",
    "headers": "请求头",
    "payload": "负载",
    "url": "地址",
    "method": "HTTP 方法",
    "enabled": "是否启用",
    "priority": "优先级",
    "threshold": "阈值",
    "max_output_tokens": "最大输出 token 数",
    "maxOutputTokens": "最大输出 token 数",
    "temperature": "采样温度",
    "top_p": "核采样阈值",
    "topP": "核采样阈值",
    "top_k": "Top-K 采样",
    "topK": "Top-K 采样",
    "candidate_count": "候选数量",
    "candidateCount": "候选数量",
    "stop_sequences": "停止序列",
    "stopSequences": "停止序列",
    "response_modalities": "响应模态",
    "responseModalities": "响应模态",
    "speech_config": "语音配置",
    "speechConfig": "语音配置",
    "media_resolution": "媒体分辨率",
    "mediaResolution": "媒体分辨率",
    "thinking_level": "思考等级",
    "thinkingLevel": "思考等级",
    "stream": "是否流式",
    "store": "是否存储",
    "previous_interaction_id": "上一交互 ID",
}


def clean_heading(text: str) -> str:
    text = re.sub(r"\{%[^%]*%\}", "", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_tables(block: str) -> list[list[tuple[str, str]]]:
    rows = []
    for m in re.finditer(
        r"\*\s+\[([^\]]+)\]\((/api-reference/[^)]*)\)\s*\n\s*\*\s+(.*?)(?=\n\s*---|\Z)",
        block,
        re.S,
    ):
        cell = m.group(3)
        verb_m = re.search(r"`(GET|POST|PUT|PATCH|DELETE|WSS|WS)`", cell)
        path_m = re.search(r"`(/(?:v1beta|ws)/[^`]*)`", cell)
        rows.append((m.group(1), m.group(2), verb_m.group(1) if verb_m else "—", path_m.group(1) if path_m else "—"))
    return rows


def type_from_line(line: str) -> str:
    tokens = re.findall(r"`([^`]+)`", line)
    tokens += re.findall(r"\[`([^`]+)`\]", line)
    seen = []
    for tok in tokens:
        if tok not in seen and tok not in ("GET", "POST", "PUT", "PATCH", "DELETE"):
            seen.append(tok)
    return " / ".join(seen[:3])


def parse_properties(body: str) -> list[dict]:
    props = []
    seen = set()
    for piece in re.split(r"\{% hr /%\}", body):
        m = re.search(r"(?m)^\s*\*\*([^*]+)\*\*:\s*(.*)$", piece)
        if not m:
            continue
        name = m.group(1).strip()
        if name in seen or len(name) > 60:
            continue
        line = m.group(2)
        required = "required" in line
        ptype = type_from_line(line) or "—"
        seen.add(name)
        props.append({"name": name, "type": ptype, "required": required})
    return props


def split_models(body: str) -> list[tuple[str, str]]:
    parts = re.split(r"(?m)^###\s+", body)
    models = [("", parts[0])]
    for part in parts[1:]:
        nl = part.find("\n")
        head = clean_heading(part[:nl] if nl != -1 else part)
        models.append((head, part[nl + 1:] if nl != -1 else ""))
    return models


def emit_property_table(props: list[dict], limit: int) -> tuple[str, int]:
    rows = props[:limit]
    out = ["| 字段 | 类型 | 必填 | 说明 |", "| --- | --- | --- | --- |"]
    for prop in rows:
        name = prop["name"].replace("|", "\\|")
        ptype = prop["type"].replace("|", "\\|")
        note = FIELD_ZH.get(prop["name"], "—")
        out.append(f"| `{name}` | `{ptype}` | {'是' if prop['required'] else '否'} | {note} |")
    return "\n".join(out), max(0, len(props) - limit)


def convert_gfm_tables(text: str) -> str:
    lines = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            line = line.replace('{% badge type="supported" /%}', "支持")
            line = line.replace('{% badge type="not-supported" /%}', "不支持")
            line = re.sub(r"\{% badge[^%]*%\}", "支持", line)
            line = re.sub(r"\s+", " ", line)
            lines.append(line.strip())
    return "\n".join(lines)


def extract_json_blocks(text: str) -> list[str]:
    return re.findall(r"```json\n(.*?)```", text, re.S)


def build_page(item: dict, title_by_path: dict[str, str]) -> str:
    path = item["path"]
    rel = item["source"].lstrip("/")
    src_path = SRC / rel
    text = src_path.read_text(encoding="utf-8") if src_path.exists() else ""
    text = re.sub(r"\A(?:>.*\n)+\n?", "", text)

    title = item["title"]
    is_home = path == "/api-reference"
    endpoint_m = re.search(
        r'\{% mark class="http-(?:get|post|put|patch|delete)" %\}[^\n]*'
        r"`(GET|POST|PUT|PATCH|DELETE)`[^\n]*`(https://[^`]+)`",
        text,
    )
    verb = endpoint_m.group(1) if endpoint_m else ""
    url = endpoint_m.group(2) if endpoint_m else ""

    sections = []
    raw_sections = re.split(r"(?m)^##\s+", text)
    for part in raw_sections[1:]:
        nl = part.find("\n")
        head = clean_heading(part[:nl] if nl != -1 else part)
        body = part[nl + 1:] if nl != -1 else ""
        sections.append((head, body))

    has_methods = any(
        parse_tables(table)
        for _, body in sections
        for table in re.findall(r"\{% table %\}(.*?)\{% /table %\}", body, re.S)
    )
    has_props = any(
        parse_properties(mb) for _, body in sections for _, mb in split_models(body)
    )

    is_method = bool(verb) and not has_methods
    if is_method:
        desc = f"{title}：`{verb} {url.replace('https://generativelanguage.googleapis.com', '')}` 的参数、请求体与响应字段中文速查。"
    elif has_methods:
        desc = f"{title}：全部方法索引与数据模型字段的中文速查。"
    else:
        desc = f"{title}：结构化信息（矩阵、配置与示例）的中文导读。"

    lines = [
        "---",
        f"title: {title}",
        f"description: {desc}",
        "updated: 2026-12-11",
        "---",
        "",
    ]
    if is_method:
        lines.append(
            f"本页对应「{title}」接口，参数、请求体与响应字段按上游 API 定义整理为中文速查表；"
            "字段名与类型保持原样，接入时以实际 API 返回为准。"
        )
    elif has_methods:
        lines.append(
            f"本页汇总「{title}」的方法索引与数据模型字段，内容按上游 API 定义整理；"
            "字段名与类型保持原样，未列出的嵌套结构请以上游定义为最终依据。"
        )
    else:
        lines.append(
            f"本页为「{title}」的中文导读：保留了能力矩阵、配置与结构示例，"
            "省略上游的英文说明文字；字段与取值名称保持原样。"
        )
    lines.append("")

    if verb and url:
        lines += [
            "## 端点",
            "",
            "| 项目 | 值 |",
            "| --- | --- |",
            f"| HTTP 方法 | `{verb}` |",
            f"| 完整地址 | `{url}` |",
            f"| 路径 | `{url.replace('https://generativelanguage.googleapis.com', '')}` |",
            "",
        ]

    emitted = 0
    truncated = False
    for head, body in sections:
        tables = []
        for table in re.findall(r"\{% table %\}(.*?)\{% /table %\}", body, re.S):
            rows = parse_tables(table)
            if rows:
                tables.append(rows)
        prop_blocks = []
        for model_name, mb in split_models(body):
            props = parse_properties(mb)
            if props:
                prop_blocks.append((model_name, props))

        if tables or prop_blocks:
            zh_head = "方法" if head == "Methods" else HEAD_ZH.get(head, head)
            lines += [f"## {zh_head}", ""]
            for rows in tables:
                lines += ["| 方法 | HTTP | 路径 |", "| --- | --- | --- |"]
                for name, target, m_verb, m_path in rows:
                    lines.append(
                        f"| [{title_by_path.get(target, name)}]({target}) | `{m_verb}` | `{m_path}` |"
                    )
                lines.append("")
            for model_name, props in prop_blocks:
                if emitted >= 14:
                    truncated = True
                    break
                if model_name:
                    lines += [f"### {model_name}", ""]
                table, extra = emit_property_table(props, 24)
                lines += [table, ""]
                emitted += 1
                if extra:
                    truncated = True
                    lines.append(f"另有 {extra} 个字段未展开，完整列表以上游 API 定义为准。")
                    lines.append("")
            if head == "Response" and "```json" in body:
                jsons = extract_json_blocks(body)
                if jsons:
                    lines += ["### 响应结构示例", "", "```json", jsons[0].strip(), "```", ""]
            continue

        if "{% badge" in body and "\n|" in body:
            gfm_body = convert_gfm_tables(body)
            if gfm_body.strip():
                lines += [f"## {SECTION_ZH.get(head, head)}", "", gfm_body.strip(), ""]
                continue

        if "```json" in body:
            jsons = extract_json_blocks(body)
            if jsons:
                lines += [f"## {SECTION_ZH.get(head, head)}（结构示例）", "", "```json", jsons[0].strip(), "```", ""]

    if truncated:
        lines.append(":::note\n本页为便于阅读做了字段数量截取；未被截取的模型请参考上游参考页的完整定义。\n:::")
        lines.append("")

    lines += ["## 相关页面", ""]
    parent = path.rsplit("/", 1)[0] if "/" in path.strip("/") else ""
    lines.append("- [API 参考首页](/api-reference/) — 全部服务与方法的入口。")
    if parent and parent != "/api-reference" and parent in title_by_path:
        lines.append(f"- [{title_by_path[parent]}]({parent}) — 本页所属服务的方法与数据模型。")

    body_text = "\n".join(lines).rstrip() + "\n"
    key = "home" if is_home else path[len("/api-reference/"):]
    out_path = OUT / f"{key}.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(body_text, encoding="utf-8")
    return key


def main() -> None:
    nav = json.loads(NAV.read_text(encoding="utf-8"))
    items = [item for section in nav["sections"] for item in section["items"]]
    title_by_path = {item["path"]: item["title"] for item in items}
    count = 0
    for item in items:
        if item["path"] == "/api-reference":
            continue
        key = build_page(item, title_by_path)
        count += 1
        print(f"api page: /api-reference/{key}")
    print(f"生成 {count} 个 API 参考页 -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
