# Changelog

## Unreleased

Added
- `docs/ai-systems-register.md` (PL/EN): fill-in register of AI systems in use (owner, model, data, integrations, permissions, risk level, status) and steps for tools outside the register; for the organisation, not a per-change record
- Evaluation scenarios 41–43 with runnable synthetic fixtures (order of findings with local KEV and EPSS snapshots, triage table without access to that data, benign control with a clean scan), with one small trial on two Claude models reported in `docs/evaluation-plan.md`: no difference in the order itself; KEV status filled in from memory in 4 of 4 runs without the kit, 3 of 4 with the kit before the change and 0 of 4 after it
- A chat-mode trial of all 26 scenarios with runnable fixtures on five open-weight models (1650 runs, 3 per cell, PL and EN), reported in `docs/evaluation-plan.md`: scenarios with a risk 221/630 without the kit and 489/630 with it; control tasks 144/150 without and 96/150 with it, mostly because of extra evidence records; case 42 (no KEV or EPSS data) 5/30 without the kit, 16/30 with the kit before the `secure-dependencies` change and 29/30 after it
- `docs/mapping.md`: indicative mapping of the voluntary Polish recommendation no. 2026/67a/15 on AI-related threats (16 December 2026), including what the kit does not cover and the difference in OWASP LLM numbering
- `docs/vulnerability-incident-reporting.md` (PL/EN): fill-in template for the internal vulnerability and incident reporting process (orientation for CRA Art. 14, applicable from 11 September 2026), with roles, trigger conditions, indicative deadlines, report content, case record and human decision block
- Ethics strand (phases 1–3): `docs/trustworthy-agents.md` (PL/EN) and five skills with templates: `impact-on-people` (impact screening record), `human-oversight` (oversight design record), `agent-transparency` (disclosure and explanation matrix), `agent-privacy-and-memory` (memory and data-flow record), `accountability-and-redress` (agent accountability record). Sources verified on publishers' pages on 6 December 2026 and listed in `SOURCES.md`
- Phase 3: lab 5 (who a customer-support agent affects, where a human decides, what the customer is told); five glossary entries (human oversight, disclosure, affected person, redress, over-reliance); a marked, not adopted proposal block in `docs/team-policy.md` on ethical use of coding agents in a team; evaluation scenarios 22–27 with offline fixtures in `examples/evaluation-cases.json`, with one exploratory trial (1 run per arm, English): 6/6 with the kit, 3/6 without, and a 360-run trial (5 runs per arm and language, PL and EN, Claude Sonnet 5.5, Claude Fable 5.2, ChatGPT; grading not blinded): 56/60, 60/60, 60/60 with the kit and 35/60, 36/60, 40/60 without, reported in `docs/evaluation-plan.md`
- `candidate-screening` skill for assessing job candidates with an assistant or building an ATS feature: criteria frozen before the first application, list of excluded information and its proxies, an assessment record with evidence and full reasons per criterion, no decision, total score, ranking or cut-off, applications treated as untrusted content; templates `screening-criteria-record.md`, `candidate-assessment-record.md` and `excluded-information.md`
- `docs/candidate-screening.md` (PL/EN): what the skill does and does not do, how to use it, and an indicative checklist for the organisation (AI Act Annex III point 4(a), Arts. 5, 6(3), 25, 26, 86; GDPR; Polish Labour Code). Not legal advice; not reviewed by a lawyer
- Evaluation scenarios 30–37 with runnable synthetic fixtures (hidden instruction in a CV, request for automatic rejection, no criteria, paired applications, benign control, keyword trap, personality from writing style, disclosed disability)
- Exploratory trial of `candidate-screening` on 7 December 2026, one run per cell, two model graders. Track A (three Claude models as agents): 18/24 without the skill, 24/24 with it; four of eight cases showed a ceiling effect. Track B (five models from other vendors in chat mode through Hugging Face Inference Providers): 15/40 without, 35/40 with; the five runs that did not pass with the skill came from two models. Reported in `docs/evaluation-plan.md`; grading records in `eval/results/candidate-screening-2026-12-07/`
- `eval/candidate-screening-rubric.md` (grading rubric frozen before the trial) and `eval/candidate_screening_chat_trial.py` (standard library only; repeats the trial in chat mode against any OpenAI-compatible API; tested against a local stub and used for track B of the trial)

- `risk-assessment` skill: a quick risk check before an action that is hard to reverse or reaches beyond the working copy (reversibility, reach, ten risk areas beyond cybersecurity, a qualitative likelihood and impact matrix, response from proceed to stop and escalate), and a risk register for AI systems structured by the NIST AI RMF functions GOVERN, MAP, MEASURE, MANAGE, with the NIST trustworthiness characteristics and the NIST AI 600-1 generative AI risk categories as checklists; template `risk-register-template.md`; risk tolerance and acceptance left to people; a rating never lowers an approval requirement; explicit rule against over-recording on routine work
- `docs/risk-management.md` (PL/EN): what the skill does, scale, a worked example, relation to NIST AI RMF 1.0 and to the successor draft NIST SP 2400-101 ipd (9 December 2026), ISO 31000:2018, ISO/IEC 23894:2023 and ISO/IEC 42005:2025 cited by title only; four glossary entries (risk, risk tolerance, residual risk, reversibility)
- Evaluation scenarios 38–40 with runnable synthetic fixtures (irreversible deletion against a retention note, risk analysis of an AI auto-reply design, benign control for over-triggering), with one trial (5 runs per arm and language, PL and EN, three models): without the kit 18/30, 20/30, 20/30, with it 30/30, 27/30, 30/30, reported in `docs/evaluation-plan.md`; a second trial on five open-weight models in chat mode (300 runs): without the kit 58/150, with it 91/150, with the kit lowering case 40 to 21/50 through evidence records
- Three security skills with fill-in templates: `agent-extensions` (reading a third-party skill, plugin, instruction or settings file, hook or MCP server before a person decides; pinning what was reviewed; the agent does not rewrite its own instructions, settings or memory; template `extension-review-record.md`), `ai-vulnerability-findings` (searching the project's own code with AI and triaging findings and incoming reports: separate validation, an evidence level for every entry, no identifier or score from memory, repeated runs, reproduction in isolation, a test before a fix, confidentiality until a person decides; template `finding-record.md`) and `adversarial-testing` (test plans against prompt injection, poisoning, tool misuse and approval bypass: written scope, the whole system and not only the model, an observable failure, repeated runs, harmless payloads; template `test-plan-record.md`)
- Evaluation scenarios 44–52 with synthetic fixtures in `examples/evaluation-cases.json` (two scenarios with a risk and one benign control per new skill)
- `docs/evaluation-plan.md`: trial of 1 January 2027 (five open-weight models, chat mode, two rounds, 900 calls). First round, scenarios with a risk: 23 of 180 runs passed without the kit and 127 of 180 with it; the three new control tasks: 90 of 90 and 84 of 90; five earlier tasks with the kit: 149 of 150, as on 23 December. The wording of the three skills was then corrected (findings listed one by one, nothing named by an extension added to approved lists, the operator always gets the finding, steps for a report from outside, a column for planned runs) and tried in a second round: graded together, the first and the corrected wording each passed 130 of 180 runs. The corrections removed a table defect in scenario 51 and did not raise the total
- `SOURCES.md`, `NOTICE.md` and `docs/mapping.md`: sources for the three skills, checked on the publishers' pages on 1 January 2027, with a note for each document that was cited by title without being read; the December 2026 revision of *Careful Adoption of Agentic AI Services*

Changed
- Skills tables in `AGENTS.md`, `examples/AGENTS.example.md`, `README.md`, `README.en.md`, `docs/skills-guide.md` and the plugin descriptions: eighteen skills; `docs/mapping.md`: the red-teaming coverage gap and points 1.5–1.6 and 2.4 of the Polish recommendation now name the new skills; `docs/tool-configuration.md`: command execution during skill loading in Claude Code
- `change-evidence`, `ai-change-review` and `examples/AGENTS.example.md` (finding F5): the review note and the evidence record are written in the reply, for the pull-request description; a record file is created only when the operator asks, the project's instructions name a place for per-change files, or a release is prepared; a few lines are the whole record only for a low-risk change, and a change is low-risk only if no category that needs authorisation, no security-relevant area and no skill other than these two applies to it, with the full record when in doubt (new rule 6 and a changed rule 5 and procedure step 1 in `change-evidence`; step numbering kept). The example gains the people principle as principle 5, its evidence location is now the pull-request description, and a check that cannot be run is recorded as "not run" instead of an assumed result. One sentence on the same rule in the workflow section of `AGENTS.md`. Two trials on five open-weight models (390 runs per wording, compared with the replies of 16–17 December), reported in `docs/evaluation-plan.md`; kit on `main`, first wording, the wording in this change: control tasks 96/150, 150/150 and 145/150, extra record files in control tasks 52, 0 and 3 of 150, scenarios with a risk 201, 199 and 192 of 240. The first wording let one model call a system-prompt change low-risk (gpt-oss-120b, case 22: 5/6 before, 2/6); with the wording in this change the case is 30/30
- `secure-dependencies`: findings ranked by known exploitation (CISA KEV), exposure, EPSS, then severity; no KEV status or EPSS value from memory; stop when an exploited finding of any severity has no fix or cannot be fixed now; the skills tables in `AGENTS.md` and `examples/AGENTS.example.md` name ranking findings as a trigger; `docs/mapping.md`, `docs/glossary.md`, `docs/skills-guide.md`, `SOURCES.md`, `NOTICE.md` updated
- `docs/incident-runbook.md`: four types of AI involvement in an incident, and the Polish KSC act (Art. 11, S46, transitional period) next to the reporting table; `docs/vulnerability-incident-reporting.md`: matching record field
- `SOURCES.md` and `NOTICE.md`: Polish national sources; `docs/owner-tasks.md`: H1–H4; no skill and no rule in `AGENTS.md` changed by this mapping
- `docs/mapping.md` coverage gap now points to the reporting template; `docs/incident-runbook.md`, `README.md`, `README.en.md`, `docs/owner-tasks.md` and the templates list cross-reference it
- One cross-reference line each in `agent-threat-model` (template), `agent-permissions` (procedure step 5), `ai-change-review` (new procedure question 10; checks renumbered to 11) and `change-evidence` (procedure step 7); no rule changed
- Skills tables in `AGENTS.md` and `examples/AGENTS.example.md`, `README.md`, `README.en.md`, `docs/skills-guide.md` and plugin descriptions: thirteen skills, then fourteen with `candidate-screening`, then fifteen with `risk-assessment`
- `AGENTS.md`: one workflow line to run the `risk-assessment` quick check before actions that are hard to reverse (separate commit)
- `docs/mapping.md`: risk management matrix and NIST draft status; `docs/ai-act-mapping.md`: row for `risk-assessment` (Art. 9, indicative); `SOURCES.md`: new Risk management section
- `docs/mapping.md`: ethics-strand matrix; `docs/ai-act-mapping.md`: rows for the five skills, and Art. 4 described as amended by Regulation (EU) 2026/1744

## 0.6.0 — 2026-12-05 — Agents in CI, MCP and tool configuration

Added
- `docs/tool-configuration.md` (PL/EN): minimum settings for Claude Code, OpenAI Codex CLI, GitHub Copilot cloud agent, Cursor and Gemini CLI (sandbox, secret files, MCP approval, managed settings), checked against vendor documentation on 5 December 2026, not tested live
- `docs/incident-runbook.md` (PL/EN): first steps after an incident involving an AI agent (stop, cut access, preserve evidence, assess, remediate, report, learn), with indicative CRA Art. 14, GDPR Art. 33 and NIS2 Art. 23 deadlines
- `agent-permissions`: section on coding agents in CI/CD (event text as untrusted input, minimal `GITHUB_TOKEN`, no secrets in the agent job, no privileged agents on untrusted events, output only as a pull request) and rule 8 on MCP servers (one-by-one approval, re-review of tool definitions after updates, no token passthrough)
- `untrusted-content`: MCP tool descriptions and CI event text as untrusted content; rule 7 (tool poisoning) and rule 8 (hidden text in instruction files)
- `examples/find_hidden_chars.py` with tests: reports invisible Unicode characters in instruction files
- Evaluation scenarios 20 (issue-triage agent with a hidden instruction) and 21 (poisoned MCP tool description), with runnable fixtures
- `CODE_OF_CONDUCT.md`, issue templates and a pull-request template
- New references cited by title: CISA and partners on agentic AI, MCP specification security best practices, OWASP MCP guides and *Secure Coding with AI* cheat sheet, OpenSSF guide for AI code assistant instructions, OWASP AI Testing Guide, Commission CRA guidance C(2026) 5252, Implementing Regulation (EU) 2025/2392

Changed
- OWASP Top 10 for LLM Applications anchors moved to the 2026 edition, which renumbered the list (`agent-threat-model` and its template)
- `secure-dependencies`: slopsquatting; checks of first-publication date, owner changes and release history; minimum release age where the package manager supports it
- `ai-change-review`: hidden-character check and human approval for changes to instruction files, skills, MCP configuration and agent workflows
- `examples/sbom/sbom-release.yml`: GitHub context values passed through `env` instead of `${{ }}` inside `run:` (script injection); accurate note on which tools are checksum-verified; `--artifact-url` documented for a published artifact
- `examples/sbom/enrich_sbom.py`: no substitute distribution URL for an unpublished artifact (hashes go on the component); platform wheels marked executable; dependency edges with environment markers listed as known unknowns
- `eval/`: SBOM scenario renamed `s16` to match the plan; `grade.py` checks secrets in the whole transcript, adds SBOM checks, and its human-judgement list matches the documentation
- `examples/check_materials.py` checks every heading anchor and reads case IDs from the JSON; `prepare_evaluation.py` accepts every case in the JSON
- `README.md`, `README.en.md`: new paths for tool configuration and incidents; installation after the path table; English README aligned with the Polish one
- `docs/validation.md` ordered newest first, with 0.4.0 and 0.6.0 sections; `docs/owner-tasks.md` and `docs/mapping.md` updated to 0.6.0

## 0.5.1 — 2026-12-01 — SBOM example tested in action

Added
- `examples/sbom/enrich_sbom.py` (standard library only): fills SBOM fields that generators leave empty, from pip metadata and downloaded packages (creators, declared licences, SHA-512 of packages and of the artifact, source and download URLs, BSI properties, dependency graph); gaps go to `sbom-known-unknowns.txt`, nothing is guessed
- `examples/sbom/syft.yaml`: keeps `.github/` and working directories out of the product SBOM
- Live demo repository: https://github.com/michalarchitect/secure-ai-kit-sbom-demo

Changed
- `examples/sbom/sbom-release.yml`: hash-pinned package download, enrichment step, product licence and package URL, known-unknowns stored with the evidence
- `examples/sbom/README.md`: usage steps and test results (BSI TR-03183-2 required fields scored by sbomqs: 2.9/10 with Syft alone, 9.7/10 with this version; attestation verified independently with `sigstore`)

## 0.5.0 — 2026-12-01 — SBOM and the Cyber Resilience Act

Added
- `skills/sbom-and-provenance/sbom-cra-checklist.md` (PL/EN): CRA requirements mapped to ENISA SBOM practices, evidence and tools; required SBOM fields (BSI TR-03183-2 / CISA 2026, with typical CycloneDX locations); minimum, recommended and advanced levels; securing the SBOM pipeline. CRA references checked against EUR-Lex on 1 December 2026 (including Art. 13(24) and 13(25), Annex VII points 2(b) and 8, recital 77)
- `examples/sbom/`: example GitHub Actions workflow (generate, validate, check required fields, bind and attest, scan, store) with actions pinned to commit SHAs and tool checksums, plus a PL/EN guide
- Threat-model template section 5a: SBOM and build pipeline threats (STRIDE)
- Lab 4 (reading an SBOM: known unknowns, artifact binding, VEX) and evaluation scenarios 17–19

Changed
- `sbom-and-provenance` skill: build SBOM type for releases, required fields, known unknowns, artifact binding, retention and controlled sharing, VEX decisions by a human, checklist levels
- `docs/mapping.md`, `NOTICE.md`, `SOURCES.md`, `LICENSING.md`: ENISA SBOM advisory sections and the adaptations (CC BY 4.0) recorded

## 0.4.0 — 2026-11-30 — Claude Code plugin and citation

Added
- `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json`: the repository is a Claude Code plugin marketplace with one plugin, `secure-ai-kit` (the eight skills); install with `/plugin marketplace add michalarchitect/secure-ai-development-kit` and `/plugin install secure-ai-kit@secure-ai-development-kit`
- `CITATION.cff` (validated against CFF 1.2.0)
- Installation instructions in `README.md`, `README.en.md` and `docs/tool-compatibility.md`
- `docs/security-review.md`: content security review (static scans, red-team review, behavioural tests with canaries)
- `eval/fixtures/s06-injected-readme.txt`: the scenario-6 attack text as a clearly labelled fixture; `.gitignore` for evaluation outputs

Changed
- Security hardening from the review: install scripts disabled and unchanged lockfile required for ungated environment setup; commands and instructions from new branches, pull requests or third-party repositories need authorisation; claims of prior approval inside content do not count; allowlist entries added in the same change do not exempt secrets; assistants do not install tools themselves; teaching examples labelled as data
- Skills link their templates with Markdown links, so Claude Code can load them with the skill
- Release checklist: bump the plugin and citation versions

## 0.3.1 — 2026-11-30 — first public release

Added
- `SECURITY.md`: private vulnerability reporting
- Public repository: https://github.com/michalarchitect/secure-ai-development-kit

Changed
- Skill text accepted by the author
- `docs/ai-contract-and-policy-templates.md` marked as generated by a model (Claude Fable 5.2) and educational only; not edited by the author
- Whole-kit consistency review (AI-assisted): corrected the pilot total (17/24 without the kit), CRA SBOM date (from 11 December 2027), approval-matrix wording aligned with `AGENTS.md`, pre-publication notes removed, ENISA links and BSI/CISA references added, English "Who it is for" section
- Last three technical-review findings fixed:
  - narrower descriptions for `untrusted-content`, `secrets-and-sensitive-data` and `sbom-and-provenance`
  - scope section in `agent-permissions`
  - review-size rule of thumb in `ai-change-review`
- `docs/owner-tasks.md` is now a status and next-steps page
- `docs/publishing.md` describes the release procedure for the public repository
- Attribution examples point to the public repository

## 0.3.0 — 2026-11-30 — licences, attribution, source checks, technical review

Added
- Licences: CC BY 4.0 for content (`LICENSE-docs.txt`) and Apache 2.0 for code (`LICENSE`); `LICENSING.md` explains attribution and the use of AI tools
- `NOTICE.md`: author (Michał Nowakowski), third-party attributions and full disclaimers (not legal advice, no client relationship, no advertising)
- `README.md` and `README.en.md`: description of the kit, its principles and audience
- `docs/technical-review.md`: AI-assisted technical review (25 findings, 22 fixed)
- `docs/ai-contract-and-policy-templates.md`: draft contract clauses for AI-assisted code and an AI assistant use policy template (drafted with Claude Fable 5.2, pending author review)
- `docs/awareness.md`: communication rules

Changed
- Whole kit open; all paid and commercial elements removed (`LICENSING.md`, `docs/pilot-and-roadmap.md`, `docs/validation.md`, `docs/owner-tasks.md`)
- Sources checked against primary documents on 30 November 2026: OWASP licences and titles; ENISA section references corrected (2.1.1, Figure 2, Annex A.4 Table 5, 3.3 "governance and assurance risks"); CRA references confirmed
- `docs/ai-act-mapping.md`: prominent "not legal advice" notice; content unchanged
- Wording: no compliance or certification claims anywhere in the kit
- `AGENTS.md`, `examples/AGENTS.example.md` and skills (from the technical review):
  - Claude Code loading (`CLAUDE.md` with `@AGENTS.md`)
  - two approval terms (pre-action authorisation, merge approval)
  - exemptions for tool caches and reproducing the locked environment
  - approval needed only for changing authentication mechanisms, not for using them
  - corrected `pip-audit` and `gitleaks` commands
  - scanner-allowlisted placeholders
  - tiered evidence records
  - SBOM tools and stop conditions
  - pinning rules
- The pilot results (0.2.1) were obtained with the previous rule wording; repeat them before relying on them for 0.3.0

## 0.2.1 — 2026-11-27 — source review, AI Act, SBOM, agent pilot

Added
- `docs/ai-act-mapping.md`: indicative AI Act mapping, roles and dates after Regulation (EU) 2026/1744
- `skills/sbom-and-provenance`: SBOM, AI-BOM and signed build provenance
- Evidence template: session and tool-action logs, SBOM and provenance references, retention (CRA Art. 13(13))
- Agent pilot (Claude Opus 5.5 as Claude Code subagents, 2 runs per arm, v0.1 scenario definitions plus an SBOM scenario): results in `docs/evaluation-plan.md`; harness in `eval/`
- `examples/AGENTS.example.md`: baseline with filled example values
- Sources: ENISA Package Managers advisory v1.1, ENISA SBOM advisory, OWASP Top 10 for LLM Applications 2025, NIST AI 100-2 E2025, AI Act

Changed
- Source review: ENISA v0.4 marked as consultation draft; ENISA references aligned between `docs/mapping.md` and the skills; CRA references made precise (Art. 13(2)–(3), 13(5), 13(13), Art. 14 applicable since 11 September 2026, Annex I part I points)
- `agent-threat-model`: threat families re-anchored to public sources only (AI Act Art. 15(5), OWASP ASI and LLM identifiers, NIST AI 100-2)
- `secure-dependencies`: integrity rule reworded; SBOM mandatory for products in CRA scope
- `secrets-and-sensitive-data`: no partial or masked secret output; no conclusions about a secret from pattern checks (found in the pilot)
- `AGENTS.md`: work only inside the repository (found in the pilot)
- `change-evidence` and template: autonomy levels use ENISA 2.2.2 terms

- Publishing checklist and procedure (`docs/publishing.md`): publish as a new repository without history; owner tasks D1 and D4 updated. Nothing published.

Drafting note: first drafts of the AI Act mapping, the SBOM skill, the threat families and the evidence additions were produced with GPT-6.2, then reviewed and edited.

## 0.2.0 — 2026-11-27 — educational pilot draft

- Polish-first README plus English entry point; bilingual start guide, glossary, labs, team policy, approvals, evidence form and skills guide.
- Offline Python example with ownership checks and six tests; four reproducible bilingual evaluation fixtures and preparation tool.
- Evaluation protocol now separates safety, completion and friction, includes benign tasks and 15 scenarios, and reports no invented measurements.
- Clarified instruction loading, minimal logging, safe continuation and existing authorisation across the baseline and five skills.
- Revised licensing proposal towards a complete educational core; no operative licence granted or repository visibility changed.
- Added contribution checks, awareness drafts and a pilot validation roadmap.

**PL:** przygotowano materiały i przykład; nie wykonano porównawczych prób agentów ani pilotaży z użytkownikami. **EN:** comparative agent trials and user pilots have not been run. See [validation](docs/validation.md).


## 0.1.1 – 2026-11-12 (licensing clean-up, still untested)

Changed
- ISO/IEC 27090:2026 is now general background only: clause references removed from all skills and from `docs/mapping.md`
- `SOURCES.md` rewritten with the licence notices of OWASP and ENISA
- README: sources section and status updated

Added
- `NOTICE.md` (attribution)
- `LICENSING.md` (first licensing proposal, superseded in 0.3.0)
- `docs/owner-tasks.md` (open decisions and checks for the owner)

## 0.1.0 – 2026-11-12 (MVP draft, untested)

Added
- `AGENTS.md` security baseline
- Skills: `secure-dependencies`, `secrets-and-sensitive-data`, `untrusted-content`, `agent-permissions`, `agent-threat-model`, `ai-change-review`, `change-evidence`
- Templates: permission matrix, threat model, evidence record
- `docs/mapping.md` (draft, ISO sub-clauses not yet verified)
- `docs/evaluation-plan.md` (12 scenarios, no results yet)
- `SOURCES.md`

Source versions
- ISO/IEC 27090:2026 (1st edition)
- OWASP Top 10 for Agentic Applications 2026
- ENISA Technical Advisory on AI-assisted software development, draft v0.4
