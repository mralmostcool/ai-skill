# 08: MCP and Tool Ergonomics

## 1. Conceptual Definition & Mental Model

The **Model Context Protocol (MCP)** standardizes how agents connect to external data and tools. **Agent-Computer Interface (ACI)** design ensures those tools are ergonomic for an LLM to call accurately.

## 2. File Format, Schema & Folder Placement

Configured in `.agents/settings.json` and `.claude/settings.json` under `"mcpServers"`:

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]
    }
  }
}
```

- **Transports**: `stdio` (local subprocesses) vs. `SSE` / `Streamable HTTP` (remote services).
- **Primitives**: **Tools** (model-controlled actions), **Resources** (application-controlled context), **Prompts** (user-controlled templates).

## 3. Breadth of Capabilities

- **Semantic Tool Consolidation**: Combine `list_issues`, `get_issue`, and `search_issues` into fewer, well-parameterized tools to reduce schema token overhead.
- **Pagination & Truncation**: Always cap list/search responses and return a `next_cursor` so a single call cannot overflow the context window.
- **Self-Correcting Error Payloads**: Return structured errors explaining *what* parameter was invalid and *what* valid values look like.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**:
Return `{"error": "Invalid status 'done'. Valid values: ['open', 'closed']."}` so the agent self-corrects on the next turn.

**Anti-Patterns**:
1. **Tool Sprawl**: Exposing 80+ granular REST endpoints as separate MCP tools degrades tool-selection accuracy.
2. **Opaque Stack Traces**: Returning raw 200-line Java/Python tracebacks without a concise summary.
