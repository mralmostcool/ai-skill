# CLAUDE.md

Claude Code entry point. Imports the universal project specification and applies Claude-specific overrides, memory conventions, and `.claude/` resource pointers.

@AGENTS.md

## Claude Code Overrides

- **Command Invocation**: Use `/ship-feature <feature-description>` (defined in `.claude/commands/ship-feature.md`) for end-to-end feature delivery.
- **Sub-agent Delegation**: Delegate read-only security reviews to `.claude/agents/security-auditor.md` using the `Task` tool to keep the main context window clean.
- **Hook Enforcement**: `.claude/settings.json` binds `PreToolUse` (Bash) to `.claude/hooks/pre-bash-guard.py`. Exit code `2` blocks execution and feeds `stderr` back to Claude for self-correction.

## Memory Conventions

- **Project Memory (`CLAUDE.md`)**: Shared team conventions, architecture, and build commands (committed to git).
- **Local Memory (`CLAUDE.local.md`)**: Personal preferences, local environment paths, and sandbox overrides (gitignored).
- **Auto-Memory**: Store recurring debugging discoveries and user corrections concisely; prune stale entries regularly.

## `.claude/` Resource Pointers

- **Settings**: `.claude/settings.json`
- **Rules**: `.claude/rules/global-conventions.md`
- **Skills**: `.claude/skills/example-migration/SKILL.md`
- **Agents**: `.claude/agents/security-auditor.md`
- **Commands**: `.claude/commands/ship-feature.md`
- **Hooks**: `.claude/hooks/pre-bash-guard.py`
