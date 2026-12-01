---
description: Claude Code global conventions using Claude-specific `paths` frontmatter.
paths:
  - "**/*"
---

# Global Conventions (Claude Code)

1. **Deterministic Verification**: Run syntax checks, linters, and tests after modifying code or configuration. Never report a check as passing unless you observed its output after your final edit.
2. **Scoped Changes**: Modify only the files required for the current task. Preserve existing comments and docstrings.
3. **Secret & Credential Safety**: Never hardcode API keys, tokens, or private keys. Never read `.env`, `.pem`, or `.key` files.
4. **Explicit Error Handling**: Return actionable error messages that explain what failed and how to recover.
