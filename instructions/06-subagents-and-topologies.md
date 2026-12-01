# 06: Sub-agents and Topologies

## 1. Conceptual Definition & Mental Model

Sub-agents are **ephemeral, isolated agent instances** with their own context window, persona, model tier, and restricted tool allowlist. They prevent **context pollution** in the primary orchestrator by absorbing noisy search outputs, logs, and intermediate diffs.

## 2. File Format, Schema & Folder Placement

- **`.agents/agents/<name>.md`**:
  ```yaml
  ---
  name: codebase-explorer
  description: Fast, read-only sub-agent for mapping repository structure.
  model: fast-lightweight
  tools:
    - Read
    - Grep
    - Glob
  ---
  ```
- **`.claude/agents/<name>.md`**: Uses comma-separated `tools: Read, Grep, Glob` and `model: opus|sonnet|haiku`.

## 3. Breadth of Capabilities

Common multi-agent topologies:
1. **Orchestrator-Worker**: Primary agent plans and delegates bounded subtasks to specialized workers.
2. **Evaluator-Optimizer (Generator-Critic)**: One agent writes code; `security-auditor` critiques the diff in a fresh, unbiased context.
3. **Map-Reduce Exploration**: Fan out `codebase-explorer` across multiple modules in parallel, then synthesize a single architectural summary.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**:
Restrict `codebase-explorer` and `security-auditor` to `Read`, `Grep`, `Glob` (no `Edit`, `Write`, or `Bash`) so they cannot accidentally mutate state.

**Anti-Patterns**:
1. **Leaky Sub-agents**: Returning 10,000 lines of raw grep output to the parent agent defeats context isolation. Always require a concise summary with `file:line` pointers.
2. **Over-Delegation**: Spawning a sub-agent to read a single known 50-line file adds latency with zero benefit.
