# llmReadme — google-sre-skills

Machine-oriented guide for agents continuing work on this repository.

## Purpose

Cursor Agent skill pack encoding Google SRE practices (Book 1e, Workbook, Book 2e, Building Secure & Reliable Systems) as invocable skills under `.cursor/skills/*/SKILL.md`.

## Architecture

```
scripts/generate_skills.py     # writer: SKILL.md + reference.md from skill dicts
scripts/skills_data_ext.py     # EXT_SKILLS list (majority of skills)
scripts/validate_skills.py     # frontmatter + structure checks
scripts/build_docs.py          # regenerates docs/CATALOG.md from catalog.json
docs/catalog.json              # machine index (name, domain, description, sources)
.cursor/skills/<name>/         # runtime artifacts consumed by Cursor
```

## Skill contract

Every skill directory MUST contain:

- `SKILL.md` with YAML frontmatter:
  - `name`: lowercase hyphenated, ≤64 chars, matches directory
  - `description`: third person, WHAT + WHEN, ≤1024 chars
- `reference.md`: source map + links (one level deep from SKILL.md)

Body sections (stable): When to use, Principles, Workflow, Decision guide, Output template, Anti-patterns, Related skills, Canonical references, Agent notes.

Optional: `extras` HTML/Markdown blocks (tables) injected by generator.

## Domains (taxonomy)

`foundations` | `operations` | `resilience` | `delivery` | `security` | `ai` | `organization`

Note: `cloud-reliability` and `sre-in-diverse-environments` live under domain `ai` in data for “modern” grouping; do not renumber without updating CATALOG builders.

## Regeneration

```bash
python3 scripts/generate_skills.py
python3 scripts/build_docs.py
python3 scripts/validate_skills.py
```

Do not hand-edit generated `SKILL.md` unless also updating the Python definitions — otherwise next generate wipes changes.

## Adding a skill

1. Append a `skill(...)` dict to `SKILLS` in `generate_skills.py` or `EXT_SKILLS` in `skills_data_ext.py`.
2. Run generate + validate + build_docs.
3. Add to learning path docs if foundational.
4. Update `docs/SOURCE-MAP.md` if new Google chapter mapping.

## Quality bar

- Tactical: actionable steps, not chapter abstracts.
- Prefer Google public URLs on sre.google / google.github.io.
- Book 2e content may lack free chapter URLs — link books hub + Cloud blog.
- Cross-link `related` skills by exact directory name.
- Keep `SKILL.md` under ~500 lines.

## Notable skill contracts (agents)

- `sli-slo-design`: **elicit CUJs before inventing SLIs**; good/valid/null semantics; foundational targets.
- `chaos-engineering`: journey steady-state + RoE; basics-before-cleverness; evidence ladder; dry/isolated default.
- `seasonal-peak-readiness`: dependency scorecard; deps-before-callers; GO/CONDITIONAL/NO-GO.
- `safety-engineering-stpa-cast`: collect prep inputs; four UCA types; process-model / feedback blind spots.

## Non-goals

- Not an employer-specific playbook (no hardcoding of private tools or internal wiki IDs).
- Not a verbatim mirror of Google books (copyright).
- Not executable production remediations without human confirmation (see `ai-supports-sre`).

## Key external sources

- https://sre.google/sre-book/table-of-contents/
- https://sre.google/workbook/table-of-contents/
- https://sre.google/books/
- https://google.github.io/building-secure-and-reliable-systems/
- https://cloud.google.com/blog/products/devops-sre/sre-book-second-edition
- https://sre.google/cloud/
