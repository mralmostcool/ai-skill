# AGENTS.md

Universal AI engineering entry point for this repository. Read this file first before planning or executing changes.

## Project Overview

This repository is a tool-agnostic AI engineering template and reference architecture. It provides production-ready configurations for autonomous coding agents (`.agents/` and `.claude/`) alongside a 12-chapter engineering handbook (`instructions/`).

## Tech Stack

- **Configuration & Schemas**: JSON (`.agents/settings.json`, `.claude/settings.json`), Markdown + YAML frontmatter (`rules/`, `skills/`, `agents/`, `workflows/`, `commands/`)
- **Guardrail Hooks**: Python 3.10+ (`pre-bash-guard.py`), POSIX Bash (`post-edit-lint.sh`, `validate.sh`)
- **Documentation**: GitHub-Flavored Markdown (`instructions/*.md`)

## Build, Test, and Lint CLI Commands

```bash
# Validate JSON configuration files
python3 -m json.tool .agents/settings.json > /dev/null
python3 -m json.tool .claude/settings.json > /dev/null

# Syntax-check Python guardrail hooks
python3 -m py_compile .agents/hooks/pre-bash-guard.py
python3 -m py_compile .claude/hooks/pre-bash-guard.py

# Syntax-check Bash scripts
bash -n .agents/hooks/post-edit-lint.sh
bash -n .agents/skills/example-migration/scripts/validate.sh

# Test pre-bash-guard hook with a sample payload
echo '{"tool_name":"Bash","tool_input":{"command":"rm -rf /"}}' | python3 .agents/hooks/pre-bash-guard.py
```

## Directory Architecture

```text
.
├── AGENTS.md                 # Universal agent entry point (this file)
├── CLAUDE.md                 # Claude Code entry point (@AGENTS.md + overrides)
├── .agents/                  # Tool-agnostic agent configuration
│   ├── settings.json         # Permissions, MCP servers, model routing, hooks
│   ├── rules/                # Passive declarative constraints (path-scoped)
│   ├── skills/               # Progressive-disclosure capability packages
│   ├── agents/               # Isolated sub-agent personas
│   ├── workflows/            # Deterministic multi-stage SOPs
│   └── hooks/                # Runtime lifecycle enforcement scripts
├── .claude/                  # Claude Code native configuration
│   ├── settings.json         # Claude Code permissions, MCP, and hooks
│   ├── rules/                # Claude-scoped rules
│   ├── skills/               # Claude-scoped skills
│   ├── agents/               # Claude-scoped sub-agents
│   ├── commands/             # Slash commands (/ship-feature)
│   └── hooks/                # Claude-scoped lifecycle hooks
└── instructions/             # 12-chapter AI Systems Engineering handbook
```

## Global Guardrails

1. **No Destructive Commands**: Never run `rm -rf`, `git push --force`, `DROP TABLE`, or `git reset --hard` without explicit human approval.
2. **Secret Hygiene**: Never read, print, or commit `.env`, `.pem`, `.key`, or credential files.
3. **Verify Before Done**: Run syntax checks, linters, and tests after every edit. Never claim a check passed without observing its output.
4. **Minimal Diffs**: Keep changes scoped to the task. Preserve unrelated comments, docstrings, and formatting.
5. **Deterministic Offloading**: Prefer scripts in `skills/*/scripts/` over manual LLM parsing or math.

## Pointers to `.agents/` Resources

- **Rules**: `.agents/rules/global-conventions.md`, `.agents/rules/code-quality.md`
- **Skills**: `.agents/skills/example-migration/SKILL.md`
- **Sub-agents**: `.agents/agents/agent-creator.md`, `.agents/agents/hook-creator.md`, `.agents/agents/rule-creator.md`, `.agents/agents/skill-creator.md`, `.agents/agents/workflow-creator.md`
- **Workflows**: `.agents/workflows/ship-feature.md`
- **Hooks**: `.agents/hooks/pre-bash-guard.py`, `.agents/hooks/post-edit-lint.sh`
- **Handbook**: `instructions/00-architecture-overview.md` through `instructions/11-compound-ai-and-model-routing.md`
