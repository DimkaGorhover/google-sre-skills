# Agent contribution guide — google-sre-skills

## Mission

Keep this the most complete, tactical Google-SRE-aligned Agent Skills pack (Claude Code, Codex, Grok Build, OpenCode, Pi). Prefer depth and actionability over fluff.

## Rules

1. **Skills + docs only** — the published tree is Markdown / YAML / JSON. Do **not** add or commit Python, shells, or other executables.
2. **Edit skills in place** — `skills/<name>/SKILL.md`, `reference.md` and `agents/openai.yaml` are the source of truth. Bundled templates/contracts live inside the owning skill and are linked relatively, so a single-skill install stays self-contained.
3. **Keep indexes in sync** — update `docs/catalog.json`, `docs/CATALOG.md`, and `docs/SOURCE-MAP.md` when adding/renaming skills.
4. **Cite sources** — map skills to Book 1e / Workbook / Book 2e / BSRS.
5. **No secrets** — no API keys, no customer data in examples.
6. **No verbatim book dumps** — original tactical instructions; link to Google pages.
7. **Descriptions are discovery UX** — third person, WHAT + WHEN, trigger terms.
8. **Related skills** must use real directory names.
9. After structural changes, update `llmReadme.md` if needed.
10. **Ask, don’t invent** — skills must elicit missing RoE/CUJ/SLO/topology evidence and label `MISSING`/`UNKNOWN`.
11. **Portable capabilities** — describe semantic capabilities, not hard-coded vendor tools (model: `skills/chaos-engineering/foundations/capability-discovery.md`). Do not link to it from other skills; a single-skill install would break the link.
12. **Chaos is planning-only** — never claim live execution authority from the skill alone.
13. **Frontmatter** — every `SKILL.md` keeps `name` (= directory), `description`, `license: MIT` and `metadata` (`author: mawero83`, `version`, `repository` = upstream, `adapted-by`). Bump the skill's `metadata.version` when its content changes.
14. **Multi-agent manifests** — `.claude-plugin/`, `.codex-plugin/`, `.agents/plugins/`, `.cursor-plugin/` (Grok Build, formerly Cursor) and `package.json` (Pi) carry one pack version; bump all together on release, tag `vX.Y.Z`, and add a `CHANGELOG.md` entry.

## Local maintainer tooling (optional, never publish)

Generators/linters may exist only in a **gitignored** local `scripts/` / `tests/` tree for the maintainer. They must not be added to git or pushed.

## When user asks for new coverage

1. Check `docs/catalog.json` for overlap.
2. Prefer extending an existing skill’s workflow over spawning near-duplicates.
3. If genuinely new, add skill + learning-path pointer + source map row.

## Commit style

Imperative, ≤72 chars, e.g. `Add capacity-planning skill from SRE Book 2e`.
