# 02: Rules

## 1. Conceptual Definition & Mental Model

Rules are **passive, declarative constraints** injected into the agent's context when specific files or paths are touched. They shape *how* the agent writes code without requiring manual invocation.

- **Rules vs. Entry Points**: Entry points (`AGENTS.md`) are always loaded; rules are **conditionally loaded** based on file globs.
- **Rules vs. Hooks**: Rules are *soft* guidance (probabilistic compliance); hooks are *hard* runtime enforcement (deterministic blocking).

## 2. File Format, Schema & Folder Placement

- **`.agents/rules/*.md`**: Uses `globs` frontmatter.
  ```yaml
  ---
  description: Code quality standards for Python and Shell scripts.
  globs:
    - "**/*.py"
    - "**/*.sh"
  ---
  ```
- **`.claude/rules/*.md`**: Uses `paths` frontmatter.
  ```yaml
  ---
  description: Global conventions for Claude Code.
  paths:
    - "**/*"
  ---
  ```

## 3. Breadth of Capabilities

- **Path-Scoped Injection**: Load React/TypeScript rules only when editing `src/components/**`, and SQL migration rules only when editing `migrations/**`.
- **Precedence**: More specific path rules override general `**/*` rules; explicit user instructions override rules.
- **Mitigating "Lost in the Middle"**: Keep each rule file focused on 3–7 crisp, actionable bullets so critical constraints are not buried in prose.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**:
- `.agents/rules/global-conventions.md` (`**/*`): 5 universal rules.
- `.agents/rules/code-quality.md` (`**/*.py`, `**/*.sh`): language-specific hygiene.

**Anti-Patterns**:
1. **Rule Dilution**: Having 20+ rules active simultaneously causes the model to ignore edge-case constraints.
2. **Enforcing Security via Rules Alone**: Never rely on a rule saying "don't run `rm -rf`." Enforce it deterministically with a `PreToolUse` hook.
