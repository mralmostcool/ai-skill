# Migration Safety Checklist

- [ ] **Backward Compatibility**: Can the previous application version run against the new schema during a rolling deploy?
- [ ] **Zero-Downtime Locking**: Are `ADD COLUMN` operations nullable or given a fast metadata-only default? Are indexes created `CONCURRENTLY`?
- [ ] **Rollback Plan**: Is there a tested `down` migration or documented recovery procedure?
- [ ] **Data Backfill Separation**: Are large data backfills separated from DDL schema changes?
- [ ] **Validation Script**: Did `scripts/validate.sh` exit with code `0`?
