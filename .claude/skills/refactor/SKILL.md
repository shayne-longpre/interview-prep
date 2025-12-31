---
name: refactor
description: Safely refactor code without changing behavior
---

# Refactor Skill

Refactor the selected code (or most recently discussed code) to improve quality WITHOUT changing behavior.

## Before Refactoring

### 1. Current State Analysis
- What does this code do?
- What are its inputs/outputs?
- What tests cover it?

### 2. Proposed Changes
List what you want to change:
- [ ] Specific improvement 1
- [ ] Specific improvement 2
- [ ] Specific improvement 3

**Wait for approval before proceeding.**

## Types of Improvements to Consider

- **Naming:** More descriptive variable/function names
- **Extraction:** Pull out repeated logic into functions
- **Simplification:** Reduce complexity, remove dead code
- **Clarity:** Restructure for readability
- **Performance:** Only if there's a clear problem

## Types of Changes to AVOID

- Adding new features
- Changing public APIs
- Modifying behavior (even "improvements")
- Adding dependencies
- "Future-proofing" abstractions

## Verification

After refactoring:
1. Run existing tests - they MUST all pass
2. If any test fails, the refactor changed behavior - revert
3. The code should do EXACTLY what it did before

## Output

After implementation, provide:
1. Summary of changes (1-3 sentences)
2. Confirmation all tests pass
3. List of what was explicitly NOT changed
