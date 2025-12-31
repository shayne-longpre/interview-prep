---
name: test
description: Generate comprehensive test cases for a function or class
---

# Test Skill

Generate comprehensive test cases for the selected code (or most recently discussed code).

## Test Categories to Include

### 1. Happy Path
- Normal, expected inputs
- Typical use cases

### 2. Edge Cases
- Empty inputs (empty string, empty list, None)
- Boundary values (0, -1, MAX_INT)
- Single element vs multiple elements

### 3. Error Cases
- Invalid input types
- Out of range values
- Missing required fields

### 4. Integration Points (if applicable)
- How it interacts with dependencies
- Mock what needs mocking

## Guidelines

- Match the existing test style in the codebase
- Use descriptive test names that explain what's being tested
- One assertion per test when possible
- Include arrange/act/assert comments if helpful
- Don't over-test obvious things

## Output Format

Provide:

1. The test code, ready to paste into the test file
2. A brief note about any mocking or setup required
3. Which test file these should go in

## Constraints

- Don't modify the original code
- Don't add new testing dependencies without asking
- If the function is hard to test, suggest refactoring (but don't do it)
