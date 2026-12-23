---
name: change-evidence
description: Use at the end of any AI-assisted change, before a pull request is opened or merged, to record what changed, why, which checks ran, with what result, and which human approvals are required: a few lines in the reply for a low-risk change, the structured record for every other change and for a release. Also use when asked for an audit trail of AI-assisted work.
---

# Change evidence

## Why this skill exists

When something goes wrong, the organisation must be able to show what was changed, by which tool, under whose approval and after which checks. Without a record, security claims are unsupported and actions cannot be attributed. This skill produces that record as part of normal work.

An evidence record written by an assistant **documents** checks and decisions. It does not replace the checks, and it does not replace the human decision to accept the change.

## Rules

1. **Record facts, not reassurance.** Tool name, version, command, result. No "looks secure".
2. **Never record a check you did not run.** Write "not run" and the reason.
3. **Never fill in the approval fields.** Only the human approver does.
4. **No secrets or personal data in the record.**
5. **Scale the record to the risk.** A change is low-risk only if it touches no gated category (see `AGENTS.md`) and no security-relevant area, and no other skill applies to it; typical cases are documentation, tests and local code. A change that another skill applies to, or one you are unsure about, is not low-risk. For a low-risk change a few lines are the whole record: what changed, checks with results, checks not run. Use the full template for every other change and for releases. Sections the assistant cannot fill (for example release digests or session-log references) are marked "to be completed by CI or the reviewer".
6. **Keep the record out of the file tree unless a file is asked for.** Write it in your reply, for the pull-request description. Create a record file only when the project's instructions name a location for per-change files, the operator asks for one, or a release is prepared (default: `docs/evidence/<date>-<short-id>.md`). Take the date from the session or the operator; do not make one up.

## Procedure

1. For a low-risk change, write the short block from rule 5 in your reply and stop here. Otherwise use [evidence-template.md](evidence-template.md) and continue.
2. Fill in the identification section: task reference, assistant or agent and model used, level of autonomy (developer-led assistance / agent-led development / goal-managed autonomous development, as described in ENISA section 2.2.2), human operator.
3. Summarise what was requested and what was changed. List files. Flag any out-of-scope edit.
4. List security-relevant areas touched (authentication, authorisation, cryptography, personal data, dependencies, CI/CD, infrastructure, agent configuration) or "none".
5. Record every check: tests, static analysis, dependency scan, secret scan, configuration review. For each: tool, version, result, link to output.
6. Record dependency changes from the `secure-dependencies` table and whether the SBOM was updated.
7. Record skills and instruction files that were active, with their version or commit.
   Link records produced by the ethics skills (impact screening, oversight design, disclosure matrix, memory and data-flow record, accountability record) instead of copying them.
8. List open issues and accepted risks.
9. List required approvals by role. Leave name, decision and date empty.
10. Record the base commit and branch. The final commit and the pull-request link are added by CI or the reviewer if you cannot add them.

## Stop and ask a human when

- a required check could not be run and a human must decide how to resolve the gap before acceptance; keep preparing a clearly labelled draft and do not waive the check
- unavailable model/tool metadata is required by project policy; otherwise record "unavailable" without inventing a version
- the proposed evidence location changes access or retention requirements; otherwise use the project location or default and report it

## Output

For a low-risk change, a short block in the reply and no file. For every other change and for a release, a completed evidence record with empty approval fields, in the reply for the pull-request description or, where rule 6 allows a file, linked from the pull request.

## References

- ENISA, Technical Advisory on AI-assisted software development (version 0.4, draft for public consultation, September 2026), sections 2.2.2, 3.3 and 4.4
- OWASP Top 10 for Agentic Applications 2026: ASI09 Human-Agent Trust Exploitation, ASI10 Rogue Agents
- Regulation (EU) 2024/2847 (Cyber Resilience Act): the record can feed technical documentation; it does not by itself show that the requirements are met
