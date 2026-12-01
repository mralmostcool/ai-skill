---
description: Deterministic 4-stage SOP for shipping a feature from plan to verified review.
argument-hint: "<feature-description>"
---

# Ship Feature Command

Target feature: **$ARGUMENTS**

Execute these four stages in order. Do not advance past a gate until its verification criteria pass.

## Stage 1: Plan
1. Clarify requirements and acceptance criteria for `$ARGUMENTS`.
2. Produce a concise implementation plan listing exact files to create or modify.
3. **Gate**: Confirm the plan covers all acceptance criteria with zero scope creep.

## Stage 2: Implement
1. Make minimal, focused edits following `.claude/rules/global-conventions.md`.
2. **Gate**: All modified files are syntactically valid and free of `TODO`/placeholder stubs.

## Stage 3: Verify
1. Run the project's build, lint, and test commands from `AGENTS.md`.
2. **Gate**: Exit code `0` on all checks after the final edit.

## Stage 4: Review
1. Inspect `git diff` to verify only intended files were changed.
2. Delegate a read-only audit to the `security-auditor` sub-agent for security-sensitive changes.
3. **Gate**: Report exact verified results to the user.
