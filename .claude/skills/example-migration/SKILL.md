---
name: example-migration
description: Guide and validate database or schema migrations safely using deterministic pre-flight checks and rollback verification. Use when creating, reviewing, or validating a migration.
---

# Example Migration Skill (Claude Code)

1. **Review the Checklist**: Read `.agents/skills/example-migration/references/checklist.md` before writing any migration.
2. **Draft Up & Down Migrations**: Ensure every forward migration has a tested rollback path.
3. **Run Deterministic Validation**:
   ```bash
   bash .agents/skills/example-migration/scripts/validate.sh <path-to-migration-file>
   ```
4. **Verify Idempotency**: Confirm no unguarded `DROP TABLE` or `TRUNCATE TABLE` operations exist.
