#!/usr/bin/env bash
set -euo pipefail

# PostToolUse hook for Edit/Write operations.
# Reads JSON payload from stdin and runs lightweight syntax validation
# on the modified file if applicable.

PAYLOAD="$(cat)"

if [[ -z "$PAYLOAD" ]]; then
  exit 0
fi

FILE_PATH="$(python3 -c '
import json, sys
try:
    data = json.loads(sys.argv[1])
    print((data.get("tool_input") or {}).get("file_path", ""))
except Exception:
    print("")
' "$PAYLOAD")"

if [[ -z "$FILE_PATH" || ! -f "$FILE_PATH" ]]; then
  exit 0
fi

case "$FILE_PATH" in
  *.json)
    python3 -m json.tool "$FILE_PATH" > /dev/null
    ;;
  *.py)
    python3 -m py_compile "$FILE_PATH"
    ;;
  *.sh)
    bash -n "$FILE_PATH"
    ;;
esac

exit 0
