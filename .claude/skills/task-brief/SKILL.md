---
name: task-brief
description: Create a structured task brief at the start of every task
---

# Task Brief Skill

Run this at the START of every task. Fill in each section.

## Goal
(1 sentence - what should be different when you're done?)

## Context
- **Repo area / files involved:**
- **Current behavior:**
- **Desired behavior:**

## Constraints
- Don't change public APIs unless explicitly necessary
- Follow existing code style and lint rules
- Prefer minimal diff - change only what's needed
- Don't add features beyond what's requested

## Definition of Done
- **Tests:** (what test should pass? e.g., "test_login_with_invalid_password")
- **Acceptance:** (how do we verify it works? e.g., "returns 401 instead of 500")
- **Output:** (what are you producing? plan / patch / PR / etc.)

## Process
1. Ask clarifying questions if anything is ambiguous
2. Propose a short plan (3-6 steps) before writing code
3. Implement in small, logical steps
4. Run tests before declaring done
5. Summarize what changed in 1-3 sentences
