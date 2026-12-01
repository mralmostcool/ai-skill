---
description: Code quality, modularity, and maintainability standards for source and script files.
globs:
  - "**/*.py"
  - "**/*.sh"
  - "**/*.ts"
  - "**/*.js"
---

# Code Quality Rules

1. **No Duplicated Logic**: Extract shared helpers when two or more blocks perform the same operation.
2. **Shallow Nesting & Early Returns**: Keep functions small and single-purpose. Use guard clauses and early returns instead of deep `if/else` trees.
3. **Strict Typing & Validation**:
   - Python: Use type hints on function signatures and validate external JSON/stdin payloads explicitly.
   - Shell: Start scripts with `set -euo pipefail` and quote all variable expansions (`"$VAR"`).
4. **Docstrings & Comments**: Add a concise docstring to every new function or class. Comment the non-obvious *why*, never the obvious *what*.
5. **Zero Placeholders**: Never leave `TODO`, `FIXME`, `pass`, or stubbed implementations in committed code.
