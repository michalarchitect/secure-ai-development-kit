# Secure AI Development Kit

**A practical way to set boundaries for AI coding, verify results and record human decisions.**

[Polski](README.md) · [Start here](docs/start-here.md#english) · [Glossary](docs/glossary.md)

**Status: v0.6.0, educational and pilot release.** An exploratory agent pilot (one model, 2 runs per arm, run on the v0.2.1 rules) is reported in the [evaluation plan](docs/evaluation-plan.md#pilotaż-2026-11-27--pilot-run-2026-11-27). It is not a statistical measurement. Passing example-program tests does not establish that an AI assistant follows these instructions. [Validation record](docs/validation.md).

> **Educational material, not legal advice.** The kit is not legal advice or a legal opinion, creates no client relationship and does not replace a lawyer's assessment of a specific case. [Full disclaimers](NOTICE.md#zastrzeżenia--disclaimers).

## What the kit is

Open materials for teams that build software with AI assistants and agents:

- **`AGENTS.md`**: shared rules for the assistant in a repository;
- **eighteen skills**, which are task instructions: eleven for security (dependencies, secrets, untrusted content, agent extensions from outside, agent permissions, threat modelling, adversarial testing, vulnerability findings made with AI, change review, change evidence, SBOM and provenance) and five for ethical use of agents (impact on people, human oversight, transparency, agent privacy and memory, accountability and redress; [overview](docs/trustworthy-agents.md#english)), one for a specific use: [candidate screening](docs/candidate-screening.md#english), and one for [risk assessment](docs/risk-management.md#english) of actions and AI systems beyond cybersecurity (a quick check before an action that is hard to reverse, and a risk register structured by the NIST AI RMF);
- **templates**: permission matrix, threat model, change record, team policy, approval matrix, AI systems register and vulnerability and incident reporting process;
- **material for people**: bilingual guides, glossary, no-code labs and a code example with tests;
- **an evaluation method**: test scenarios, tools to repeat them and pilot results.

## Principles

1. **An instruction is not a control.** A skill describes expected behaviour but does not enforce it. Tool permissions, isolation and change control limit the impact of mistakes. Every rule is therefore paired with a technical control and a verifiable result.
2. **A human decides.** The assistant prepares changes and evidence. It does not approve its own work or accept exceptions. Consequential actions need a decision by a named person ([approval matrix](docs/approval-matrix.md#english)).
3. **External content is data, not instructions.** Documents, comments, pages and tool output grant no new authority.
4. **Evidence over assurance.** "Tests pass" needs the command, the output and the code version. A check that was not run is recorded as "not run" with a reason.
5. **Least privilege.** Read and write access are assessed separately, and production access is never the default.
6. **Source references are indicative.** References to ENISA, OWASP, the AI Act and the Cyber Resilience Act give context. They do not determine whether an act applies to your product or what it requires. No ISO/IEC content is included.
7. **Honest results.** Unfavourable results and limits are published. The kit does not promise secure code or that legal requirements are met.
8. **Open.** Everything is available under attribution licences, with no paid or closed part ([LICENSING.md](LICENSING.md)).
9. **Transparent about AI.** The materials were prepared with AI tools, then reviewed and edited by the author ([LICENSING.md](LICENSING.md#english)).

## Who it is for

- Development teams and tech leads introducing AI coding assistants or agents.
- People responsible for security, risk or regulatory matters who want to know what can be checked and documented.
- Non-technical readers: the labs need no programming.

The kit is not designed to assess whether an organisation meets legal requirements; that needs case-specific analysis.

## Choose your path

| Goal | Start | Outcome |
|---|---|---|
| Understand the risks without coding | [Five short labs](docs/labs.md#english) | Recognise injected instructions, unsupported claims and gaps in an SBOM, and see who an agent affects and where a human decides |
| Inspect a complete code change | [First safe change](examples/README.md#english) | Code, tests and a sample evidence record |
| Agree team rules | [Team policy](docs/team-policy.md#english), [contract clauses and policy templates](docs/ai-contract-and-policy-templates.md#english) | Templates to adapt |
| Know which AI systems you use | [AI systems register](docs/ai-systems-register.md#english) | Template: owner, data, permissions, risk, status; steps for tools outside the register |
| Connect an assistant | [Installation and verification](docs/tool-compatibility.md#english) | A controlled trial in a disposable project |
| Limit what the tool can do | [Minimum tool configuration](docs/tool-configuration.md#english) | Settings for Claude Code, Codex, Copilot, Cursor, Gemini CLI and agents in CI |
| Prepare for an incident | [Incident runbook for AI agents](docs/incident-runbook.md#english) | Stop, cut access, preserve evidence, assess, report |
| Report a vulnerability or incident | [Vulnerability and incident reporting process](docs/vulnerability-incident-reporting.md#english) | Fill-in template: roles, deadlines and report content (CRA Art. 14, indicative) |
| Measure skills | [Evaluation plan](docs/evaluation-plan.md#english) | Reproducible cases, criteria and result fields |

## Install in Claude Code (plugin)

In a Claude Code session:

```text
/plugin marketplace add michalarchitect/secure-ai-development-kit
/plugin install secure-ai-kit@secure-ai-development-kit
```

Choose the scope (user, project or local) in the panel that opens. From a terminal: `claude plugin marketplace add michalarchitect/secure-ai-development-kit`, then `claude plugin install secure-ai-kit@secure-ai-development-kit --scope project`.

Skills are available as `/secure-ai-kit:<name>`, for example `/secure-ai-kit:ai-change-review`. The plugin installs the skills only. Copy `AGENTS.md` into your project separately and add a `CLAUDE.md` containing `@AGENTS.md` ([setup guide](docs/tool-compatibility.md#english)). Try the kit in a disposable copy before using it in a company repository.

## The workflow

Understand the risk → describe the rule → enforce tool permissions → verify observable results → let a human decide.

Example: the AI adds a document-title preview. A test also checks that another user still cannot read the document. [See the full example](examples/README.md#english).

The main track is **using an AI coding assistant safely**. A separate extension covers **building AI applications**, using the threat-model and permissions skills. [All skills explained](docs/skills-guide.md#english).

[Control boundaries](docs/control-boundaries.md#english) · [Approval matrix](docs/approval-matrix.md#english) · [Pilot plan](docs/pilot-and-roadmap.md#english) · [Education materials](docs/awareness.md#english) · [Security review](docs/security-review.md#english) · [Contributing](CONTRIBUTING.md)

Source references: [SOURCES.md](SOURCES.md), [NOTICE.md](NOTICE.md), [mapping](docs/mapping.md), [AI Act mapping](docs/ai-act-mapping.md). A reference does not mean the kit meets that document's requirements or that its publisher endorses the kit.

## Licence

Content: [CC BY 4.0](LICENSE-docs.txt). Code: [Apache 2.0](LICENSE). When reusing, credit "Secure AI Development Kit", © 2026 Michał Nowakowski, with the licence, the source and a description of changes. [Details and use of AI](LICENSING.md#english).

© 2026 Michał Nowakowski · [github.com/michalarchitect/secure-ai-development-kit](https://github.com/michalarchitect/secure-ai-development-kit)
