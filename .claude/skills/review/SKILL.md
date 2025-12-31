---
name: review
description: Review changes before committing like a senior code reviewer
---

# Review Skill

Act as a senior code reviewer. Review the recent changes with these criteria:

## Review Checklist

### 1. Correctness
- [ ] Does the code do what was intended?
- [ ] Are there logic errors or off-by-one mistakes?
- [ ] Are edge cases handled?

### 2. Scope
- [ ] Did we ONLY change what was requested?
- [ ] Are there unrelated changes that should be reverted?
- [ ] Did we accidentally change public APIs?

### 3. Style
- [ ] Does the code match the existing style of the file?
- [ ] Are naming conventions consistent?
- [ ] Is formatting consistent?

### 4. Maintainability
- [ ] Is the code easy to understand?
- [ ] Are there any "clever" solutions that should be simplified?
- [ ] Would a new team member understand this?

### 5. Testing
- [ ] Are there tests for the new behavior?
- [ ] Do existing tests still pass?
- [ ] Are there untested edge cases?

### 6. AI Artifacts (Slop)
- [ ] Any unnecessary comments?
- [ ] Any defensive code that doesn't match the codebase?
- [ ] Any type hacks (`Any`, `# type: ignore`)?

## Output Format

Provide:

1. **Verdict**: APPROVE / REQUEST CHANGES / NEEDS DISCUSSION
2. **Summary**: 1-2 sentences on the overall change
3. **Issues** (if any): Numbered list of specific problems
4. **Suggestions** (optional): Improvements that aren't blocking
