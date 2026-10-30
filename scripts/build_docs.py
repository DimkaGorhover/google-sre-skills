#!/usr/bin/env python3
"""Build docs/CATALOG.md from docs/catalog.json."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_JSON = ROOT / "docs" / "catalog.json"
OUT = ROOT / "docs" / "CATALOG.md"

DOMAIN_ORDER = [
    "foundations",
    "operations",
    "resilience",
    "delivery",
    "security",
    "ai",
    "organization",
]

DOMAIN_TITLES = {
    "foundations": "Foundations — SLOs, monitoring, toil",
    "operations": "Operations — on-call, incidents, learning",
    "resilience": "Resilience — load, failure, data, design",
    "delivery": "Delivery — release, config, automation, platforms",
    "security": "Security ∩ reliability",
    "ai": "AI, cloud & modern production",
    "organization": "Organization, culture & learning paths",
}


def main() -> None:
    items = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
    by_domain: dict[str, list] = defaultdict(list)
    for it in items:
        by_domain[it["domain"]].append(it)

    lines = [
        "# Skill catalog",
        "",
        f"**{len(items)} skills** in `.cursor/skills/`. Invoke by asking Cursor to use the skill name, or by describing the task (descriptions are written for discovery).",
        "",
        "| Domain | Count |",
        "|--------|------:|",
    ]
    for d in DOMAIN_ORDER:
        lines.append(f"| {d} | {len(by_domain.get(d, []))} |")
    lines.extend(["", "---", ""])

    for d in DOMAIN_ORDER:
        lines.append(f"## {DOMAIN_TITLES.get(d, d)}")
        lines.append("")
        for it in sorted(by_domain.get(d, []), key=lambda x: x["name"]):
            src = "; ".join(it.get("sources") or [])
            lines.append(f"### `{it['name']}`")
            lines.append("")
            lines.append(it["description"].strip())
            lines.append("")
            lines.append(f"- **Sources:** {src}")
            lines.append(f"- **Path:** `.cursor/skills/{it['name']}/SKILL.md`")
            lines.append("")
        lines.append("---")
        lines.append("")

    OUT.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Wrote {OUT} ({len(items)} skills)")


if __name__ == "__main__":
    main()
