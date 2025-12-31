---
name: deslop
description: Remove "AI slop" (unnecessary comments, defensive code, type hacks) and make changes look human-written and consistent with the codebase
---

# Deslop Skill

When invoked, clean up the current diff to remove AI artifacts:

## What to Remove

1. **Unnecessary comments** — especially those that explain obvious code or don't match the file's existing comment style

2. **Defensive overkill** — try/catch blocks, null checks, or validation that doesn't match the surrounding code's style

3. **Type hacks** — `any` casts, `type: ignore`, or overly broad annotations added just to bypass errors

4. **Over-engineering** — abstractions, helpers, or configuration that aren't needed for the current task

5. **Style inconsistencies** — formatting, naming, or imports that don't match the file's existing patterns

## Output Format

Finish with ONLY:

1. **Summary** (1–3 sentences): What was removed/changed
2. **Preserved**: What was explicitly NOT changed and why

