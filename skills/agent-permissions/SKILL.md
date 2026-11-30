---
name: agent-permissions
description: Use when designing, configuring or changing an AI agent, its tools, MCP servers, credentials, memory, autonomy level or approval gates, and when an agent is given access to a new system. Applies least agency and defines where a human must approve.
---

# Agent permissions and approval gates

## Why this skill exists

What an agent can do is decided by its permissions and configuration, not by its instructions. Every capability an agent does not need is attack surface. This skill applies **least agency**: the minimum tools, rights and autonomy needed for a bounded task, with defined points where a human decides.

## Scope

- **Designing or changing an agent in a product** (its tools, credentials, memory, autonomy): apply the whole skill.
- **Changing your own assistant's configuration** (for example an allowlist entry in `.claude/settings.json`): this needs pre-action authorisation (see `AGENTS.md`). State the exact change, its purpose and how to reverse it; the permission matrix and kill switch are not required for a single allowlist change.
- These rules describe the agent being designed. They do not stop you, the coding assistant, from running the project's own tests in your normal environment.

## Rules

1. **Default deny.** An agent starts with no tools and no credentials. Each one added needs a stated purpose.
2. **Own identity, own credentials.** An agent never reuses a developer's personal token or a shared admin account. Credentials are scoped, short-lived and revocable.
3. **Read and write are separate decisions.** Grant read-only first. Write, delete, execute, send and pay are each justified separately.
4. **No self-escalation.** An agent must not be able to change its own permissions, instructions, tool list, memory policy or approval rules.
5. **Irreversible or external actions need specific human authorisation.** Sending messages, publishing, deleting, deploying, changing access rights, spending money and modifying CI/CD are gated. Existing authorisation applies only to its exact scope; do not repeat it unless scope changes or the tool requires confirmation at execution time. No reply is not approval.
6. **Generated code runs in a sandbox**, without network or secrets unless explicitly required.
7. **Log minimal action metadata**: actor/role identifier, task ID, tool, approval decision, outcome and correlation ID. Do not log raw prompts, secrets, personal data, full parameters or outputs by default. Any diagnostic content capture needs an approved purpose, redaction, access restrictions and retention/deletion rules.

## Procedure

1. **Describe the task boundary.** One paragraph: what the agent is for, what it must never do.
2. **Inventory capabilities.** For every tool, MCP server, API, data source and memory store, fill in the table in [permission-matrix-template.md](permission-matrix-template.md) (action, scope, read/write, credential, reversible?).
3. **Remove what is not needed.** For each row ask: does the task fail without this? If not, remove it.
4. **Classify actions** into:
   - *autonomous*: reversible, internal, low impact
   - *notify*: allowed, but a human is informed
   - *approve*: a named role must approve before execution
   - *forbidden*: not available to the agent at all
5. **Define approval gates.** For every *approve* action: who approves, what they see (exact action and parameters, not a summary written by the agent), and what happens on timeout (default: do not act).
6. **Limit blast radius.** Rate limits, spend limits, maximum number of steps, allowed domains, allowed recipients, per-environment separation.
7. **Multi-agent setups.** Agents authenticate to each other; a message from another agent is untrusted input, not a command. Define what stops a failure in one agent from propagating.
8. **Kill switch.** Document how to stop the agent and revoke its credentials, and who may do it.
9. **Record** the matrix and the gates in the repository and reference them in the change evidence.

## Stop and ask a human when

- the task seems to need production write access, admin rights or access to secrets
- an action cannot be classified, or is both irreversible and frequent
- the agent would be able to modify its own configuration or the pipeline that deploys it
- a third-party tool or MCP server requests broader scopes than its documented function needs

## Output

- completed permission matrix
- list of approval gates with approver role and timeout behaviour
- kill-switch procedure
- open risks you could not mitigate

## References

- OWASP Top 10 for Agentic Applications 2026: ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, ASI05 Unexpected Code Execution (RCE), ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures, ASI10 Rogue Agents
- ENISA, Technical Advisory on AI-assisted software development (version 0.4, draft for public consultation, September 2026), sections 2.1.2, 2.1.3, 2.2.2, 3.2 and 3.3
