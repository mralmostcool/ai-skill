# 09: Sandboxing and Execution

## 1. Conceptual Definition & Mental Model

Autonomous coding agents execute arbitrary shell commands and untrusted code. **Sandboxing** enforces OS-level and network-level boundaries so a misbehaving or prompt-injected agent cannot compromise the host machine or exfiltrate secrets.

## 2. File Format, Schema & Folder Placement

Sandboxing operates at two layers:
1. **Policy Layer** (`.agents/settings.json`): `permissions.allow`, `permissions.ask`, `permissions.deny`.
2. **Isolation Layer** (Runtime): Containers, microVMs, or OS sandboxes wrapping `Bash` execution.

## 3. Breadth of Capabilities

- **Isolation Technologies**:
  - **Docker Containers**: Fast, reproducible filesystem/process isolation.
  - **gVisor**: User-space kernel intercepting syscalls for stronger multi-tenant isolation.
  - **Firecracker microVMs**: Hardware-virtualized isolation with sub-second boot times.
- **Network Egress Filtering**: Default-deny outbound internet; allowlist only package registries (`pypi.org`, `registry.npmjs.org`) when explicitly needed.
- **Credential Injection Proxies**: Never place raw API keys inside the sandbox environment; inject auth headers at an external proxy boundary.
- **Ephemeral Filesystem Snapshots**: Copy-on-write workspaces allow instant rollback if a task fails.

## 4. Concrete Examples & Anti-Patterns

**Good Pattern**:
Run tests inside an offline sandbox (`BypassSandbox: false`) and only elevate network access for explicit package installation.

**Anti-Patterns**:
1. **Mounting `~/.ssh` or `~/.aws` into the Sandbox**: Grants the agent full cloud/git identity.
2. **Disabling Sandboxing Permanently**: Convenience overrides become permanent security holes.
