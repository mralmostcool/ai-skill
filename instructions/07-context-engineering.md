# 07: Context Engineering

## 1. Conceptual Definition & Mental Model

Context engineering is the discipline of **maximizing signal-to-noise ratio** inside a finite context window while preserving **KV-cache prefix stability** across turns.

## 2. File Format, Schema & Folder Placement

Prompt prefix ordering (most static -> most dynamic):
1. System prompt & `AGENTS.md` / `CLAUDE.md` (static, cached)
2. Tool definitions & MCP schemas (static, cached)
3. Active `rules/` & loaded `skills/` (semi-static)
4. Conversation history, file reads, and tool outputs (dynamic)

## 3. Breadth of Capabilities

- **Trajectory Compaction / Summarization**: Summarize resolved exploration steps into a compact state block before the window saturates.
- **Repo Mapping & AST Indexing**: Use Tree-sitter or LSP symbol outlines (`class`, `def`, signatures) instead of naive vector-RAG chunks that sever function boundaries.
- **Targeted File Reading**: Search with `Grep`/`rg` first, then read only the relevant line range (`StartLine`–`EndLine`).

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**:
Locate a symbol with `rg -n "def main"`, then read lines 1–60 instead of dumping a 1,500-line file.

**Anti-Patterns**:
1. **Cache-Busting Prefix Edits**: Mutating `AGENTS.md` or tool lists mid-session invalidates the entire KV-cache.
2. **Naive RAG on Code**: Chunking code by fixed 500-token windows breaks imports, types, and call sites.
