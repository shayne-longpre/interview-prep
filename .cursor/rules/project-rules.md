# Project Rules for Cursor

> These rules are automatically loaded by Cursor for every session.
> Keep them short — they're ALWAYS ON for every task.

---

## How to Work

- **Ask clarifying questions** if anything is ambiguous before starting
- **Propose a short plan** (3–6 steps) before making edits
- **Prefer minimal diffs** — change only what's necessary
- **Do not change public APIs** without explicit approval
- **Match existing code style** — look at surrounding code before writing

## How to Verify

Before declaring done, run:
```bash
pytest
ruff check .
yapf --diff --recursive .
```

## Done Means

A task is complete when:
1. ✅ Tests pass
2. ✅ Linting passes  
3. ✅ Changes match existing style
4. ✅ You've provided a 1–3 sentence summary

## What NOT to Do

- Don't add extra comments explaining obvious code
- Don't add defensive try/except blocks unless the codebase uses them
- Don't add `# type: ignore` just to silence type errors
- Don't refactor unrelated code while fixing a bug
- Don't add features that weren't requested

## Project-Specific Notes

### Tech Stack
- Language: Python 3.11
- Framework: None (pure Python)
- Testing: pytest

### Key Conventions
- Type hints on public functions
- Docstrings on public APIs only; keep them concise
- Prefer `pathlib` over `os.path`
- Use ruff/yapf defaults (per repo config)

### Files to Never Edit
- `.pylintrc`
- `.style.yapf`
- `.gitignore`
- Any `third_party/` or `vendor/` directories (if added later)

