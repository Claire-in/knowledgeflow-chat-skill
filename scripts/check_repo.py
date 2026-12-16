#!/usr/bin/env python3
"""Check the repository's skill metadata and local Markdown links."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parent.parent


def fail(message: str) -> None:
    raise ValueError(message)


def check_frontmatter(text: str) -> None:
    if not text.startswith("---\n"):
        fail("SKILL.md 缺少 YAML frontmatter。")
    parts = text.split("---", 2)
    if len(parts) != 3:
        fail("SKILL.md 的 YAML frontmatter 未正确闭合。")
    lines = {line.split(":", 1)[0]: line.split(":", 1)[1].strip() for line in parts[1].splitlines() if ":" in line}
    if lines.get("name") != "knowledgeflow-chat":
        fail("SKILL.md 的 name 必须为 knowledgeflow-chat。")
    if not lines.get("description"):
        fail("SKILL.md 缺少 description。")


def check_interface() -> None:
    path = ROOT / "agents" / "openai.yaml"
    text = path.read_text(encoding="utf-8")
    if "$knowledgeflow-chat" not in text:
        fail("agents/openai.yaml 的 default_prompt 必须提及 $knowledgeflow-chat。")
    match = re.search(r'short_description:\s*"([^"]+)"', text)
    if not match or not 25 <= len(match.group(1)) <= 64:
        fail("short_description 必须为 25–64 个字符。")


def check_placeholders() -> None:
    for relative in ("SKILL.md", "agents/openai.yaml", "README.md"):
        text = (ROOT / relative).read_text(encoding="utf-8")
        if "[TODO:" in text or "TODO" in text:
            fail(f"{relative} 仍有 TODO 占位内容。")


def check_local_links() -> None:
    for relative in ("README.md", "SKILL.md"):
        text = (ROOT / relative).read_text(encoding="utf-8")
        for raw_target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            target = raw_target.strip().split(" ", 1)[0]
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            local_path = unquote(target.split("#", 1)[0])
            if local_path and not (ROOT / local_path).exists():
                fail(f"{relative} 引用了不存在的本地文件：{local_path}")


def main() -> int:
    try:
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        check_frontmatter(skill_text)
        check_interface()
        check_placeholders()
        check_local_links()
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print("Repository checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
