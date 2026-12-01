#!/usr/bin/env python3
"""PreToolUse guardrail hook for Bash commands.

Reads JSON tool input from stdin, checks for destructive or secret-exposing
commands, and exits with code 2 + actionable stderr feedback when blocked.
"""

import json
import re
import sys

BLOCKED_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (
        re.compile(r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f|\brm\s+-[a-zA-Z]*f[a-zA-Z]*r"),
        "Destructive recursive force-delete ('rm -rf') is blocked. Remove specific files or ask for explicit approval.",
    ),
    (
        re.compile(r"\bDROP\s+TABLE\b|\bTRUNCATE\s+TABLE\b", re.IGNORECASE),
        "Destructive SQL DDL ('DROP TABLE' / 'TRUNCATE TABLE') is blocked. Use a reviewed migration script.",
    ),
    (
        re.compile(r"\bgit\s+push\s+.*--force\b|\bgit\s+push\s+-f\b"),
        "Force-pushing ('git push --force') is blocked. Use '--force-with-lease' only with explicit approval.",
    ),
    (
        re.compile(r"\bgit\s+reset\s+--hard\b"),
        "Hard reset ('git reset --hard') is blocked to prevent losing uncommitted work.",
    ),
    (
        re.compile(r"(?:cat|head|tail|less|more|grep|rg|sed|awk)\s+[^\n]*\.env\b"),
        "Reading '.env' files via shell commands is blocked to prevent secret leakage.",
    ),
]


def main() -> int:
    """Validate the incoming Bash tool payload from stdin."""
    raw = sys.stdin.read().strip()
    if not raw:
        return 0

    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"pre-bash-guard: invalid JSON input: {exc}", file=sys.stderr)
        return 2

    tool_input = payload.get("tool_input") or {}
    command = tool_input.get("command", "")
    if not isinstance(command, str) or not command:
        return 0

    for pattern, reason in BLOCKED_PATTERNS:
        if pattern.search(command):
            print(f"BLOCKED by pre-bash-guard: {reason}", file=sys.stderr)
            return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
