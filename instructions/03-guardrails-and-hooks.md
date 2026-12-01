# 03: Guardrails and Hooks

## 1. Conceptual Definition & Mental Model

Hooks are **deterministic runtime interceptors** triggered by agent lifecycle events. They execute external scripts (Python, Bash) outside the LLM's reasoning loop, guaranteeing 100% enforcement of safety, formatting, and compliance invariants.

## 2. File Format, Schema & Folder Placement

Configured in `.agents/settings.json` and `.claude/settings.json` under `"hooks"`, pointing to scripts in `.agents/hooks/` or `.claude/hooks/`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "python3 .agents/hooks/pre-bash-guard.py" }]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "bash .agents/hooks/post-edit-lint.sh" }]
      }
    ]
  }
}
```

### Lifecycle Events & Exit-Code Contract

- **`PreToolUse`**: Runs before a tool executes.
  - Exit `0`: Allow tool execution.
  - Exit `2`: **Block** tool execution and feed `stderr` back to the agent so it can self-correct.
- **`PostToolUse`**: Runs after a tool succeeds (e.g., auto-linting or syntax-checking edited files).
- **`Notification` / `Stop`**: Runs when the agent emits notifications or finishes a turn.

## 3. Breadth of Capabilities

- **Destructive Command Blocking**: Intercept `rm -rf`, `DROP TABLE`, `git push --force`, and `git reset --hard`.
- **Secret & PII Redaction**: Block shell reads of `.env`, `.pem`, or `.key` files.
- **AST & Syntax Gates**: Run `py_compile`, `json.tool`, or `bash -n` automatically after every `Edit` or `Write`.
- **Human-in-the-Loop (HITL) Gates**: Combine `permissions.ask` in `settings.json` with `PreToolUse` hooks for sensitive operations like `git push` or package installs.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern** (`.agents/hooks/pre-bash-guard.py`):
Read JSON from `stdin`, inspect `tool_input.command`, and on violation print a clear remediation message to `stderr` and `sys.exit(2)`.

**Anti-Patterns**:
1. **Silent Blocking**: Exiting with code `2` without printing *why* to `stderr` leaves the agent guessing and retrying the same blocked command.
2. **Slow Hooks**: Running a full 60-second test suite on every `PostToolUse` `Edit` destroys agent velocity. Keep `PostToolUse` hooks fast (<2s).
