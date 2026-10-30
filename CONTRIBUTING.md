# Contributing

Thanks for interest in improving this skill pack.

## Rules

1. **Pull requests only.** Direct pushes to `main` are blocked. Open a PR from a fork (or a branch) and wait for maintainer review/merge.
2. **Do not paste employer-internal material**, customer data, secrets, or verbatim Google book text.
3. Edit skill **definitions** in `scripts/generate_skills.py` / `scripts/skills_data_ext.py`, then regenerate:

```bash
python3 scripts/generate_skills.py
python3 scripts/build_docs.py
python3 scripts/validate_skills.py
```

4. Keep skill descriptions third-person with clear WHAT + WHEN triggers.

## Review bar

- Validator passes
- No secrets / private org references
- Related skill names exist
- Prefer small, focused PRs
