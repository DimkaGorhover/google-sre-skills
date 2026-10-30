# Agent contribution guide — google-sre-skills

## Mission

Keep this the most complete, tactical Google-SRE-aligned Cursor skill pack. Prefer depth and actionability over fluff.

## Rules

1. **Generate, don’t drift** — edit `scripts/generate_skills.py` / `skills_data_ext.py`, then regenerate.
2. **Validate** — `python3 scripts/validate_skills.py` must pass before commit.
3. **Cite sources** — map skills to Book 1e / Workbook / Book 2e / BSRS.
4. **No secrets** — no API keys, no customer data in examples.
5. **No verbatim book dumps** — original tactical instructions; link to Google pages.
6. **Descriptions are discovery UX** — third person, WHAT + WHEN, trigger terms.
7. **Related skills** must use real directory names.
8. After structural changes, update `llmReadme.md` and `docs/SOURCE-MAP.md` if needed.

## When user asks for new coverage

1. Check `docs/catalog.json` for overlap.
2. Prefer extending an existing skill’s workflow over spawning near-duplicates.
3. If genuinely new, add skill + learning-path pointer + source map row.

## Commit style

Imperative, ≤72 chars, e.g. `Add capacity-planning skill from SRE Book 2e`.
