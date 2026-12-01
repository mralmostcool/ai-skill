---
description: Universal engineering conventions applied across all files in the repository.
globs:
  - "**/*"
---

# Global Conventions

1. **Deterministic Verification**: Always run syntax checks, linters, and tests after modifying code or configuration. Never report a check as passing unless you observed its output after your final edit.
2. **Scoped Changes**: Modify only the files required for the current task. Do not reformat unrelated files or remove existing comments and docstrings.
3. **Secret & Credential Safety**: Never hardcode API keys, tokens, passwords, or private keys. Never read `.env`, `.pem`, or `.key` files.
4. **Explicit Error Handling**: Never swallow exceptions silently. Return actionable error messages that explain what failed and how to recover.
5. **Reproducible Commands**: Document any new build, test, or lint command in `AGENTS.md` if it becomes part of the standard developer workflow.
