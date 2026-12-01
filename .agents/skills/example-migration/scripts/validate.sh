#!/usr/bin/env bash
set -euo pipefail

# Deterministic pre-flight validator for migration files.
# Usage: bash validate.sh <migration-file>

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <migration-file>" >&2
  exit 1
fi

MIGRATION_FILE="$1"

if [[ ! -f "$MIGRATION_FILE" ]]; then
  echo "Error: Migration file not found: $MIGRATION_FILE" >&2
  exit 1
fi

if [[ ! -s "$MIGRATION_FILE" ]]; then
  echo "Error: Migration file is empty: $MIGRATION_FILE" >&2
  exit 1
fi

# Check for dangerous unguarded operations
if grep -qiE '\b(DROP\s+TABLE|TRUNCATE\s+TABLE)\b' "$MIGRATION_FILE"; then
  echo "Warning: Destructive DDL detected (DROP TABLE / TRUNCATE TABLE) in $MIGRATION_FILE" >&2
  echo "Ensure a backup and rollback plan are documented before applying." >&2
  exit 2
fi

echo "OK: $MIGRATION_FILE passed pre-flight migration checks."
