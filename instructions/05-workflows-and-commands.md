# 05: Workflows and Commands

## 1. Conceptual Definition & Mental Model

Workflows (`.agents/workflows/`) and Slash Commands (`.claude/commands/`) are **deterministic multi-stage Standard Operating Procedures (SOPs)**. They turn repeatable engineering processes into explicit state machines with verification gates between stages.

## 2. File Format, Schema & Folder Placement

- **`.agents/workflows/<name>.md`**: Tool-agnostic SOP markdown with YAML `description`.
- **`.claude/commands/<name>.md`**: Claude Code slash command invoked via `/<name> <arguments>`.
  - Supports `argument-hint` in frontmatter and `$ARGUMENTS` placeholder in the body.

```yaml
---
description: Deterministic 4-stage SOP for shipping a feature.
argument-hint: "<feature-description>"
---
```

## 3. Breadth of Capabilities

- **Staged Pipelines (DAGs)**: Enforce `Plan -> Implement -> Verify -> Review` with explicit exit criteria at each gate.
- **Parameterized Commands**: Pass `$ARGUMENTS` (e.g., `/ship-feature add rate limiting`) directly into the SOP template.
- **Human Approval Checkpoints**: Pause after the `Plan` stage for user sign-off before modifying files.
- **CI/CD Headless Automation**: Invoke the same workflow SOPs in headless CI runners for automated PR reviews or release checks.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern** (`.claude/commands/ship-feature.md`):
Define explicit **Gates** at the end of every stage (e.g., *"Gate: Exit code 0 on all checks after the final edit."*).

**Anti-Patterns**:
1. **Open-Ended Workflows**: A workflow without verification gates degrades into an unconstrained loop.
2. **Hardcoding Paths**: Use `$ARGUMENTS` or discovery steps rather than hardcoding a single module path.
