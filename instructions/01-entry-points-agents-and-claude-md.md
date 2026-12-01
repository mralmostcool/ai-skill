# 01: Entry Points (`AGENTS.md` and `CLAUDE.md`)

## 1. Conceptual Definition & Mental Model

`AGENTS.md` and `CLAUDE.md` are the **root system-prompt extensions** for a repository. Unlike rules or skills, they are loaded unconditionally at the start of every session.

- **`AGENTS.md`**: The tool-agnostic industry standard for project overview, build/test commands, directory layout, and global guardrails.
- **`CLAUDE.md`**: The Claude Code-specific entry point that imports `AGENTS.md` via `@AGENTS.md` and layers on Claude-native slash commands, memory conventions, and `.claude/` pointers.

## 2. File Format, Schema & Folder Placement

- **Root Placement**: `./AGENTS.md` and `./CLAUDE.md`.
- **Hierarchical Nesting (Monorepos)**: Subdirectories (e.g., `packages/api/AGENTS.md` or `apps/web/CLAUDE.md`) can define local overrides. Agents working inside a subdirectory inherit the root file plus the nearest ancestor file.
- **Import Syntax (`CLAUDE.md`)**:
  ```markdown
  @AGENTS.md
  ```
  This avoids duplicating build commands or architecture notes between the two files.

## 3. Breadth of Capabilities

- **KV-Cache Prefix Preservation**: Because `AGENTS.md` and `CLAUDE.md` sit at the top of the prompt, keeping them static across turns maximizes prompt-cache hit rates and lowers latency/cost.
- **Token Budget Discipline**: Target **<150 lines (~1,000–1,500 tokens)** for root entry points.
- **Command Grounding**: Providing exact CLI commands (`python3 -m py_compile`, `pytest`, `npm test`) prevents the agent from guessing test runners.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**:
```markdown
@AGENTS.md

## Claude Code Overrides
- Use `/ship-feature <description>` for end-to-end delivery.
- Delegate security reviews to `.claude/agents/security-auditor.md`.
```

**Anti-Patterns**:
1. **Dynamic Content in Root Files**: Never put timestamps, git commit hashes, or frequently changing task lists in `AGENTS.md`—it invalidates the KV-cache prefix on every edit.
2. **Duplicating `AGENTS.md` into `CLAUDE.md`**: Copy-pasting causes drift. Always use `@AGENTS.md`.
