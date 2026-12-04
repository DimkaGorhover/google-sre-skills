# Contributing

Thanks for interest in improving this skill pack.

## Rules

1. **Pull requests only.** Direct pushes to `main` are blocked. Open a PR from a fork (or a branch) and wait for maintainer review/merge.
2. **Do not paste employer-internal material**, customer data, secrets, or verbatim Google book text.
3. This repository is a **skill pack** (Markdown / YAML / JSON contracts only). **Do not add executable code** (no Python, shells, or apps) to PRs.
4. Edit skills under `skills/<name>/SKILL.md` (and `reference.md`, `agents/openai.yaml` as needed); bump the skill's `metadata.version`. Keep descriptions third-person with clear WHAT + WHEN triggers.
5. For chaos planning contracts, prefer extending `skills/chaos-engineering/` (`contracts/`, `foundations/`, `schemas/`, `templates/`) rather than inventing new runtime tooling in-repo.

## Review bar

- No secrets / private org references
- Related skill names exist
- Prefer small, focused PRs
- No code / scripts in the published tree
