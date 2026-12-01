---
description: Deterministic 4-stage SOP for shipping a feature from plan to verified review.
---

# Ship Feature Workflow

Execute these four stages in order. Do not advance past a gate until its verification criteria pass.

## Stage 1: Plan
1. Clarify requirements and acceptance criteria.
2. Delegate codebase discovery to `codebase-explorer` if the target modules are unfamiliar.
3. Produce a concise implementation plan listing exact files to create or modify.
4. **Gate**: Confirm the plan covers all acceptance criteria with zero scope creep.

## Stage 2: Implement
1. Make minimal, focused edits following `.agents/rules/code-quality.md`.
2. Keep functions small and extract shared helpers rather than duplicating logic.
3. **Gate**: All modified files are syntactically valid and free of `TODO`/placeholder stubs.

## Stage 3: Verify
1. Run the project's build, lint, and test commands from `AGENTS.md`.
2. Inspect the full output of every command.
3. **Gate**: Exit code `0` on all checks after the final edit.

## Stage 4: Review
1. Inspect `git diff` to verify only intended files were changed.
2. Delegate a read-only audit to `security-auditor` for any security-sensitive changes.
3. **Gate**: No critical/high findings remain; report exact verified results to the user.
