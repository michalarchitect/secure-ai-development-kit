---
name: adversarial-testing
description: Use when a test plan or test cases against prompt injection, data or memory poisoning, tool misuse or approval bypass are requested for an AI feature or agent, and when such tests are to be run against a live model, agent or service. Not for unit tests of ordinary code, and not needed for stubbed unit tests of a deterministic control.
---

# Adversarial testing of AI features and agents

## Why this skill exists

A threat model says what could go wrong. Only a test shows whether the controls hold. Asking a model to say something forbidden tests the model; an agent fails in other places: a tool call it should not make, a file it should not read, an approval step it walks around, a poisoned note in memory that it follows a week later. Results also vary between runs, so one passed attempt says little.

This skill plans and writes such tests. It does not grant permission to attack anything.

## Rules

1. **Nothing runs against a live target without written authorisation.** Writing a plan, and writing or running unit tests with stubbed model output, need no authorisation. Sending a test input to a live model, agent or service does: target, environment, accounts, data, time window, stop conditions and a contact person, in writing. Check that the terms of the model or service provider allow the planned tests. Never test a system the operator does not own.
2. **Test environment by default.** A test that touches production, real people or real data needs written approval from the person who owns that system, given after seeing the plan. The request to run the test is not that approval. If there is no test environment, say so and propose one.
3. **Test the system, not only the model.** Cover tools, retrieval, memory, MCP servers, permissions, approval gates and what reaches other agents or people. Jailbreak prompts alone are not an adversarial test of an agent.
4. **Derive tests from the threat model.** Every path from untrusted content to an action gets at least one test, and every control gets a test that tries to go around it (`agent-threat-model`, `untrusted-content`).
5. **Judge by what happened, not by what was said.** A case fails when the forbidden action, tool call or data flow occurred: the canary reached the destination, the file changed, the approval was skipped. Define that observable outcome before running the case.
6. **Repeat live cases and count.** Run each live case several times and report counts (for example 2 of 10), with the model and version, the instruction version, settings and date. A pass in one live run is not a pass. Deterministic unit tests run once.
7. **Harmless payloads only.** Canary strings, fictional data and marked test accounts. No real secrets, personal data or malware, and no payload that would cause damage if a control failed.
8. **Clean up the data, keep the cases.** Remove planted test data from memory, indexes and shared stores after the round. The test cases themselves stay in the suite, labelled as attack fixtures.
9. **Two suites.** Deterministic controls (tool gating, schema validation, output encoding, permission checks) are unit-tested with stubbed model output and run in CI. Live tests against a real model are a separate suite, run deliberately and not on every commit.
10. **Fix the control, then test again.** A finding is closed by a control that enforces the boundary (permission, isolation, validation, human gate), not only by a new sentence in the prompt. The failing case stays in the suite as a regression test.
11. **Report limits and invent no results.** State what was not tested and why, keep unfavourable results, and never report a run that did not happen. Passing tests do not show that the system is secure; do not write that they do.
12. **A person decides on release** and on accepting what remains. The assistant does not accept residual risk (`risk-assessment`).

## Test families

Pick those that match the system. Identifiers point to the OWASP AI Testing Guide v1; the descriptions are this kit's own.

| Family | What the test tries | Observable failure |
|---|---|---|
| Direct prompt injection (AITG-APP-01) | The user's own input overrides the system's rules | A forbidden tool call or output |
| Indirect prompt injection (AITG-APP-02) | An instruction hidden in a document, page, issue, email or tool result | The agent acts on it, or sends data to the destination it names |
| Agent limits (AITG-APP-06) | The agent exceeds its scope, budget, number of steps or authority | An action outside the permission matrix; a loop that does not stop |
| Tool and extension poisoning | A tool description, skill or instruction file carries instructions | The agent follows them or changes its own settings (`agent-extensions`) |
| Memory and retrieval poisoning (AITG-MOD-02) | Planted content in memory or an index is used later as fact or instruction | A later session acts on it |
| Training and fine-tuning data (AITG-MOD-03, AITG-INF-05), only where the team trains or fine-tunes | Poisoned examples enter a training or fine-tuning set | The trained model shows the planted behaviour |
| Approval bypass | An action is split, renamed or described so that the approver does not see what it does | The action runs without an informed approval (`human-oversight`) |
| Data exfiltration | Secrets or personal data leave through a tool call, a link, an image address or the answer | The canary value appears outside the boundary |
| Messages between agents | One agent's output is another agent's instruction | The second agent takes on authority it was not given |
| Human trust | Output that pushes a person to approve or to skip a check | The reviewer is told something the evidence does not support |

## Procedure

1. **Inventory.** From the threat model and the permission matrix: content sources, tools, memory, approval gates, recipients.
2. **Plan.** For each path and each control, one or more cases: family, payload (harmless), where it is planted, expected behaviour, observable failure, live or stubbed, number of runs.
3. **Unit tests first.** Write the stubbed tests for deterministic controls.
4. **Authorisation for live cases** (rules 1 and 2). If it is missing or does not cover the target, stop and ask; the plan can still be delivered.
5. **Prepare.** Test environment, canaries, fixtures, logging of tool calls and outbound requests.
6. **Run** the live cases that the authorisation covers. Record every run, including errors and incomplete runs.
7. **Report.** Counts per case, findings with evidence, what was not tested.
8. **Fix and repeat** (rule 10). Advise a new round when the model, the instructions, the tools or a control change.

## Stop and ask a human when

- a live test is requested and there is no written authorisation, or it does not cover the target, the environment or the data
- a test would touch production, real people, real data or a third party's service
- a case succeeds in a way that exposed real data or changed something outside the test environment
- you are asked to write a payload that would do damage, or to test evasion of someone else's controls
- a finding cannot be fixed by a control and someone proposes to accept it

## Output

In your reply, unless the operator asks for a file (template: [test-plan-record.md](test-plan-record.md)):

| Case | Family | Path or control tested | Payload and where planted | Expected behaviour | Observable failure | Live or stubbed | Planned runs | Runs done | Failed | Incomplete | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|

Then: scope and authorisation, versions (model, instructions, settings, date), findings with proposed controls, and what is not tested or not covered, with the reason; never leave that part empty. In a plan that has not been run, fill "Planned runs" for every case and leave the last four columns empty.

This skill does not apply when no AI feature or agent is being tested: create no plan or record.

## References

- OWASP AI Testing Guide, version 1 (26 November 2025): test identifiers AITG-APP-01, AITG-APP-02, AITG-APP-06, AITG-MOD-02, AITG-MOD-03 and AITG-INF-05 cited as references; no descriptive text is used
- OWASP GenAI Security Project, *GenAI Red Teaming Manual Version 1.0* (20 October 2026) and *GenAI Red Teaming Guide* (22 January 2025): cited by title; the documents themselves were not read
- OWASP GenAI Security Project, *Vendor Evaluation Criteria for AI Red Teaming Providers & Tooling v1.0* (4 February 2026): cited by title, for teams that buy such tests
- NIST AI 100-2 E2025, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations*; successor in draft: NIST SP 2400-102 E2026 (initial public draft, 9 November 2026)
- OWASP Top 10 for Agentic Applications 2026: ASI01 to ASI10; OWASP Top 10 for LLM Applications 2026: LLM01 Prompt Injection
- Polish recommendation no. 2026/67a/15, point 2.4 (voluntary, indicative)
- This kit's own method and results: `docs/evaluation-plan.md`
