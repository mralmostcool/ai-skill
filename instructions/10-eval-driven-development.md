# 10: Eval-Driven Development

## 1. Conceptual Definition & Mental Model

Eval-Driven Development (EDD) applies test-driven rigor to AI systems. Instead of relying on "vibe checks," every prompt, rule, skill, or model change is measured against a repeatable evaluation suite.

## 2. File Format, Schema & Folder Placement

```text
evals/
├── datasets/             # Golden tasks & production failure regressions (JSONL)
├── graders/              # Deterministic scripts + LLM-as-a-Judge rubrics
└── reports/              # Pass@k, token cost, and latency metrics
```

## 3. Breadth of Capabilities

- **Final-State Evals**: Grade the end artifact (did tests pass? did `git diff` compile?).
- **Trajectory Evals**: Grade *how* the agent got there (tool-call count, unnecessary file reads, guardrail triggers).
- **Deterministic Graders**: Compilers, unit tests, linters, and JSON schema validators (fast, zero-variance).
- **LLM-as-a-Judge**: Structured rubrics for subjective criteria (code clarity, adherence to architecture).
- **Regression Datasets**: Convert every production agent failure into a permanent eval case.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**:
Track **Pass@1**, **total tokens**, and **wall-clock latency** side-by-side so a prompt change that improves accuracy by 2% doesn't silently triple token cost.

**Anti-Patterns**:
1. **Evaluating on Training Examples**: Testing only on the 2 happy-path examples used to write the prompt.
2. **Unconstrained LLM Judges**: Asking an LLM "is this good? 1-10" without a binary/rubric checklist produces noisy, uncalibrated scores.
