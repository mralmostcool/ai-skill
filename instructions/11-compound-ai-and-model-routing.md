# 11: Compound AI and Model Routing

## 1. Conceptual Definition & Mental Model

A **Compound AI System** combines multiple specialized models, deterministic tools, and retrieval components rather than sending every token to a single monolithic model.

## 2. File Format, Schema & Folder Placement

Configured in `.agents/settings.json` (`modelRouting`) and per-agent frontmatter (`model:`):

```json
{
  "modelRouting": {
    "default": "frontier-reasoning",
    "explorer": "fast-lightweight",
    "auditor": "frontier-reasoning",
    "fastApply": "speculative-diff"
  }
}
```

## 3. Breadth of Capabilities

- **Tiered Routing**:
  - **Frontier Reasoning** (`auditor`, architecture planning): Complex multi-file refactors and security audits.
  - **Fast / Lightweight** (`explorer`, summarization): High-volume read-only search and classification.
  - **Speculative / Fast-Apply**: Applying targeted diffs at high tokens/sec.
- **Fallback Chains**: Automatically fail over across providers or model tiers on rate-limit (`429`) or transient (`5xx`) errors.
- **Cost & Latency Optimization**: Offload 70%+ of exploration tokens to fast-tier models while reserving frontier models for synthesis and verification.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**:
Use `fast-lightweight` in `.agents/agents/codebase-explorer.md` to map a 500-file repo, then pass the 30-line summary to `frontier-reasoning` to design the refactor.

**Anti-Patterns**:
1. **Frontier-Everywhere**: Running a frontier reasoning model for simple grep-and-summarize tasks wastes budget and slows down the user.
2. **Under-Powered Auditors**: Using a tiny model for `security-auditor` misses subtle logic flaws and privilege-escalation paths.
