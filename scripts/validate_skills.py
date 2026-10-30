#!/usr/bin/env python3
"""Validate google-sre-skills pack structure and frontmatter."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".cursor" / "skills"

FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.S)
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> dict[str, str]:
    """Parse simple name + folded description frontmatter."""
    m = FRONTMATTER.match(text)
    if not m:
        raise ValueError("missing YAML frontmatter")
    block = m.group(1)
    name_m = re.search(r"^name:\s*(.+)$", block, re.M)
    if not name_m:
        raise ValueError("missing name")
    name = name_m.group(1).strip()

    desc_m = re.search(
        r"^description:\s*>-?\s*\n((?:[ \t]+.+\n?)+)",
        block,
        re.M,
    )
    if not desc_m:
        # single-line description
        desc_m2 = re.search(r"^description:\s*(.+)$", block, re.M)
        if not desc_m2:
            raise ValueError("missing description")
        desc = desc_m2.group(1).strip().strip("\"'")
    else:
        desc = " ".join(line.strip() for line in desc_m.group(1).splitlines() if line.strip())
    return {"name": name, "description": desc}


def main() -> int:
    errors: list[str] = []
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not dirs:
        print("ERROR: no skills found", file=sys.stderr)
        return 1

    names: set[str] = set()
    for d in dirs:
        skill_md = d / "SKILL.md"
        ref = d / "reference.md"
        if not skill_md.exists():
            errors.append(f"{d.name}: missing SKILL.md")
            continue
        if not ref.exists():
            errors.append(f"{d.name}: missing reference.md")
        text = skill_md.read_text(encoding="utf-8")
        lines = text.count("\n") + 1
        if lines > 500:
            errors.append(f"{d.name}: SKILL.md has {lines} lines (>500)")
        try:
            meta = parse_frontmatter(text)
        except ValueError as e:
            errors.append(f"{d.name}: {e}")
            continue
        name = meta.get("name", "")
        desc = meta.get("description", "")
        if name != d.name:
            errors.append(f"{d.name}: frontmatter name '{name}' != directory")
        if not NAME_RE.match(name or ""):
            errors.append(f"{d.name}: invalid name '{name}'")
        if not desc:
            errors.append(f"{d.name}: empty description")
        elif len(desc) > 1024:
            errors.append(f"{d.name}: description length {len(desc)} > 1024")
        if name in names:
            errors.append(f"{d.name}: duplicate name")
        names.add(name)
        for section in (
            "## When to use",
            "## Principles",
            "## Workflow",
            "## Anti-patterns",
            "## Canonical references",
        ):
            if section not in text:
                errors.append(f"{d.name}: missing section {section}")

    for d in dirs:
        text = (d / "SKILL.md").read_text(encoding="utf-8")
        related_block = re.search(r"## Related skills\n\n(.+?)(?:\n\n|\n## )", text, re.S)
        if related_block:
            for m in re.finditer(r"`([a-z0-9-]+)`", related_block.group(1)):
                rel = m.group(1)
                if rel not in names:
                    errors.append(f"{d.name}: related skill `{rel}` does not exist")

    if errors:
        print(f"FAIL ({len(errors)} issues):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"OK — {len(dirs)} skills validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
