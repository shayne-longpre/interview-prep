# Deslop (Remove AI Artifacts)

> Run this command AFTER the agent has made changes, before committing.

---

Review all recent changes and remove "AI slop" — patterns that AI tends to add but humans wouldn't:

## Things to Remove

1. **Unnecessary comments**
   - Comments that explain obvious code ("increment counter by 1")
   - Comments that a human developer wouldn't add
   - Comments inconsistent with the file's existing comment style

2. **Defensive overkill**
   - Try/except blocks that aren't consistent with surrounding code
   - Null checks for values that can't be null
   - Validation for inputs that are already validated upstream
   - Error handling for impossible error conditions

3. **Type hacks**
   - `# type: ignore` comments without good reason
   - Overly broad type annotations

4. **Over-engineering**
   - Abstractions that aren't needed yet
   - Helper functions called only once
   - Configuration for things that won't change
   - "Future-proofing" that wasn't requested

5. **Style inconsistencies**
   - Formatting that doesn't match the file
   - Naming conventions different from surrounding code
   - Import organization different from the file's pattern

## Output Format

After cleaning up, report ONLY:

1. **Summary** (1–3 sentences): What you removed/changed
2. **Preserved**: What you explicitly did NOT change and why

