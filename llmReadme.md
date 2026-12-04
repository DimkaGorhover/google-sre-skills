# llmReadme — google-sre-skills

Machine-oriented guide for agents continuing work on this repository.

## Purpose

Agent Skills pack (agentskills.io format; installable in Claude Code, Codex, Grok Build, OpenCode, Pi) encoding Google SRE practices (Book 1e, Workbook, Book 2e, Building Secure & Reliable Systems) as invocable skills under `skills/*/SKILL.md`.

## Architecture (published)

```
skills/<name>/SKILL.md           # agent playbooks (source of truth)
skills/<name>/reference.md
skills/<name>/agents/openai.yaml # Codex UI metadata
skills/<name>/templates/         # bundled artifacts (where the skill owns one)
skills/chaos-engineering/{contracts,foundations,schemas,templates,examples}/
skills/learning-path-sre/paths/  # aspiring / practitioner / leader
.claude-plugin/ .codex-plugin/ .agents/plugins/ .cursor-plugin/ package.json  # per-agent manifests
docs/catalog.json                # machine index
docs/CATALOG.md                  # human catalog
docs/SOURCE-MAP.md               # literature → skill
```

**No executable code in the published pack.** Do not add `.py`, shells, or apps to commits.

## Skill contract

Every skill directory MUST contain:

- `SKILL.md` with YAML frontmatter:
  - `name`: lowercase hyphenated, ≤64 chars, matches directory
  - `description`: third person, WHAT + WHEN, ≤1024 chars
  - `license: MIT` and `metadata` (`author`, `version`, `repository`, `adapted-by`)
- `agents/openai.yaml`: `interface.display_name` (Title Case) + `short_description` (25–64 chars)
- Links to bundled files are relative to the skill directory; never link into `docs/`
- `reference.md`: source map + links (one level deep from SKILL.md)

Body sections (stable): When to use, Principles, Workflow, Decision guide, Output template, Anti-patterns, Related skills, Canonical references, Agent notes.

## Domains (taxonomy)

`foundations` | `operations` | `resilience` | `delivery` | `security` | `ai` | `organization`

Note: `cloud-reliability` and `sre-in-diverse-environments` may be grouped under domain `ai` in the catalog for “modern” grouping.

## Adding a skill

1. Create `skills/<name>/SKILL.md` + `reference.md` + `agents/openai.yaml`.
2. Update `docs/catalog.json` and `docs/CATALOG.md`.
3. Update `docs/SOURCE-MAP.md` if mapping a Google chapter.
4. Optionally add to `skills/learning-path-sre/paths/`.

## Quality bar

- Tactical: actionable steps, not chapter abstracts.
- Prefer Google public URLs on sre.google / google.github.io.
- Book 2e content may lack free chapter URLs — link books hub + Cloud blog.
- Cross-link `related` skills by exact directory name.
- Keep `SKILL.md` under ~500 lines.
- Ask for missing inputs; label `MISSING` / `UNKNOWN`; never invent evidence.

## Notable skill contracts (agents)

- `sli-slo-design`: **elicit CUJs before inventing SLIs**; good/valid/null semantics; foundational targets.
- `chaos-engineering`: **planning-only** (`DRY_ANALYSIS` default). Ask for missing RoE/ROI; never invent topology/SLOs; never emit `EXECUTION_AUTHORIZED`. Details in `skills/chaos-engineering/contracts/` + `foundations/`.
- `seasonal-peak-readiness`: dependency scorecard; deps-before-callers; GO/CONDITIONAL/NO-GO.
- `safety-engineering-stpa-cast`: collect prep inputs; four UCA types; process-model / feedback blind spots.

## Shared foundations

| Doc | Role |
|-----|------|
| `skills/chaos-engineering/foundations/capability-discovery.md` | Semantic capabilities + binding states |
| `skills/chaos-engineering/foundations/telemetry-semantics.md` | Signal-aware metrics/logs/traces rules |
| `skills/chaos-engineering/foundations/evidence-contract.md` | Portable evidence envelope |
| `docs/skill-foundations/PORTABILITY_AUDIT.md` | Alias/telemetry audit log (maintainer-only, not shipped) |

## Non-goals

- Not an employer-specific playbook (no hardcoding of private tools or internal wiki IDs).
- Not a verbatim mirror of Google books (copyright).
- Not executable production remediations without human confirmation (see `ai-supports-sre`).
- Not a chaos execution platform (planning contracts only).

## Key external sources

- https://sre.google/sre-book/table-of-contents/
- https://sre.google/workbook/table-of-contents/
- https://sre.google/books/
- https://google.github.io/building-secure-and-reliable-systems/
- https://cloud.google.com/blog/products/devops-sre/sre-book-second-edition
- https://sre.google/cloud/
