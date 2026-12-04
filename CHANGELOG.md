# Changelog

## [1.0.0] - 2026-12-04

### Changed

- **Breaking:** skills moved from `.cursor/skills/` to `skills/` (the shared Agent Skills layout).
- Templates, chaos contracts, schemas, examples, skill foundations and learning paths moved from `docs/` into the skill that owns them, with relative links, so every skill is self-contained when installed alone.
- Docs are agent-neutral; Cursor is now Grok Build.

### Added

- Install manifests for Claude Code (`.claude-plugin/`), OpenAI Codex (`.codex-plugin/`, `.agents/plugins/`), Grok Build (`.cursor-plugin/`) and Pi (`package.json`). OpenCode and `npx skills` read `skills/` directly.
- `license` and `metadata` (author, version, repository, adapted-by) in every `SKILL.md`.
- `agents/openai.yaml` (Codex display name and short description) in every skill.
