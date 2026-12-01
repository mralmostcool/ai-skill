# 00: Architecture Overview

## 1. Conceptual Definition & Mental Model

Modern AI engineering separates **what the agent knows** (passive context), **what the agent can do** (tools & skills), **how the agent is constrained** (rules & hooks), and **how work is orchestrated** (workflows & sub-agents).

The core design axis is the **Determinism-vs-Autonomy Spectrum**:

```text
Deterministic Code                                              Autonomous Loops
|<----------------------------------------------------------------------------->|
Hooks (PreToolUse) -> Scripts (validate.sh) -> Workflows -> Rules -> Sub-agents
```

- **Deterministic primitives** (Hooks, Scripts) enforce invariants with 100% reliability and zero token cost.
- **Structured primitives** (Workflows, Skills) guide multi-step reasoning with progressive disclosure.
- **Autonomous primitives** (Sub-agents, Open Loops) handle ambiguous exploration and synthesis.

### Dual-Directory Architecture (`.agents/` vs `.claude/`)

```text
Repository Root
├── AGENTS.md                  # Universal entry point
├── CLAUDE.md                  # Claude Code entry point (@AGENTS.md + overrides)
│
├── .agents/                   # Tool-agnostic standard
│   ├── settings.json          # Permissions, MCP, routing, hooks
│   ├── rules/                 # Conditional path-scoped rules (globs)
│   ├── skills/                # Progressive-disclosure packages
│   ├── agents/                # Isolated sub-agent personas
│   ├── workflows/             # Multi-stage SOPs
│   └── hooks/                 # Runtime lifecycle scripts
│
└── .claude/                   # Claude Code native equivalent
    ├── settings.json          # Claude permissions, MCP, hooks
    ├── rules/                 # Path-scoped rules (paths)
    ├── skills/                # Claude-scoped skills
    ├── agents/                # Claude sub-agents
    ├── commands/              # Slash commands (/ship-feature)
    └── hooks/                 # Claude lifecycle hooks
```

## 2. File Format, Schema & Folder Placement

| Primitive | `.agents/` Path | `.claude/` Path | Trigger Mechanism |
| :--- | :--- | :--- | :--- |
| Entry Point | `AGENTS.md` | `CLAUDE.md` | Always loaded at session start |
| Settings | `.agents/settings.json` | `.claude/settings.json` | Runtime config & permissions |
| Rules | `.agents/rules/*.md` | `.claude/rules/*.md` | Glob/path match on active files |
| Skills | `.agents/skills/<name>/SKILL.md` | `.claude/skills/<name>/SKILL.md` | Metadata match -> lazy load |
| Sub-agents | `.agents/agents/<name>.md` | `.claude/agents/<name>.md` | Explicit delegation |
| Workflows | `.agents/workflows/<name>.md` | `.claude/commands/<name>.md` | Explicit `/command` or SOP |
| Hooks | `.agents/hooks/*` | `.claude/hooks/*` | `PreToolUse` / `PostToolUse` / `Stop` |

## 3. Breadth of Capabilities

- **Zero-Lock-In Portability**: Maintain universal conventions in `AGENTS.md` and `.agents/` while supporting tool-native features in `CLAUDE.md` and `.claude/`.
- **Defense in Depth**: Combine passive rules (soft guidance) with active hooks (hard exit-code `2` blocks).
- **Context Budget Protection**: Offload heavy exploration to `codebase-explorer` and heavy validation to `scripts/`.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**: Keep `AGENTS.md` under 150 lines, link to `.agents/skills/` for specialized tasks, and enforce destructive command blocks in `.agents/hooks/pre-bash-guard.py`.

**Anti-Pattern — The Monolithic Prompt**: Dumping 2,000 lines of coding standards, migration checklists, and API docs into `AGENTS.md`. This wastes KV-cache tokens on every turn and triggers "lost in the middle" attention decay.
