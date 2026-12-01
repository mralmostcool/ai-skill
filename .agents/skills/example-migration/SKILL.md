---
name: example-migration
description: Guide and validate database or schema migrations safely using deterministic pre-flight checks and rollback verification. Use when the user asks to create, review, or validate a migration.
---

# Example Migration Skill

This skill demonstrates **progressive disclosure**:
1. **Metadata** (`name`, `description`) is loaded at startup for routing.
2. **Instructions** (this `SKILL.md` body) are loaded only when a migration task is triggered.
3. **Scripts & References** (`scripts/validate.sh`, `references/checklist.md`) are invoked on demand.

## Workflow

1. **Review the Checklist**: Read `references/checklist.md` before writing any migration SQL or schema change.
2. **Draft Up & Down Migrations**: Every forward migration must have a tested rollback path or an explicit non-reversible justification.
3. **Run Deterministic Validation**: Execute the validation script instead of manually checking syntax:
   ```bash
   bash .agents/skills/example-migration/scripts/validate.sh <path-to-migration-file>
   ```
4. **Verify Idempotency & Locks**: Confirm no unguarded `DROP TABLE`, `TRUNCATE`, or full-table lock operations exist without a maintenance window note.
