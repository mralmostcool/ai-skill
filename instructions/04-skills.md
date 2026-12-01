# 04: Skills

## 1. Conceptual Definition & Mental Model

Skills are **modular, progressive-disclosure capability packages**. Instead of loading every specialized procedure into the system prompt, the agent only sees a lightweight manifest (`name` + `description`) and loads the full `SKILL.md`, scripts, and references on demand.

## 2. File Format, Schema & Folder Placement

```text
.agents/skills/<skill-name>/
├── SKILL.md              # Required: YAML frontmatter (name, description) + instructions
├── scripts/              # Optional: deterministic helper scripts
│   └── validate.sh
└── references/           # Optional: checklists, schemas, examples
    └── checklist.md
```

**Frontmatter Schema**:
```yaml
---
name: example-migration
description: Guide and validate database or schema migrations safely. Use when creating, reviewing, or validating a migration.
---
```

## 3. Breadth of Capabilities

- **3-Tier Progressive Disclosure**:
  1. **Tier 1 (Startup)**: Only `name` and `description` (~50 tokens per skill).
  2. **Tier 2 (Activation)**: Full `SKILL.md` body loaded when the task matches `description`.
  3. **Tier 3 (Execution)**: `scripts/` executed and `references/` read only when needed.
- **Deterministic Script Offloading**: Offload parsing, math, validation, and formatting to Python/Bash scripts inside `scripts/` rather than having the LLM perform them in-context.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**:
Write high-precision `description` triggers: state *what* the skill does and *when* to use it (e.g., *"Use when the user asks to create, review, or validate a migration."*).

**Anti-Patterns**:
1. **Vague Descriptions**: `description: Helps with database stuff.` causes false-positive or missed triggers.
2. **Bloated `SKILL.md`**: Putting a 500-line reference manual inside `SKILL.md` instead of moving it to `references/`.
