# Mapping: skills to source guidance

**Status: kit v0.6.0, indicative.** AI Act: see `docs/ai-act-mapping.md`.

How to read this table: each skill *supports the implementation of* the practices listed. Using a skill does not confirm that the requirements of any standard or legal act are met.

## Sources and versions

| Source | Version used | Status |
|---|---|---|
| OWASP Top 10 for Agentic Applications | 2026 edition (December 2025) | Identifiers ASI01–ASI10 |
| ENISA Technical Advisory on AI-assisted software development | Version 0.4 (draft for public consultation), September 2026 | Still the only published version on 30 Nov 2026; consultation closed in October 2026, final version pending. **Re-check on every ENISA release.** |
| ENISA Technical Advisory for Secure Use of Package Managers | v1.1, March 2026 | Referenced by `secure-dependencies` |
| ENISA Technical Advisory for Software Bill of Materials | October 2026, final (version number appears only in the file name) | Referenced by `sbom-and-provenance` |
| OWASP Top 10 for LLM Applications | 2026 (3 August 2026) | Identifiers LLM01–LLM10, used as anchors in `agent-threat-model`; re-mapped from the 2025 numbering in 0.6.0 |
| NIST AI 100-2 | E2025 | Used as an anchor in `agent-threat-model`; successor NIST SP 2400-102 E2026 in public draft (9 November 2026) |
| Regulation (EU) 2024/1689 (AI Act) | as amended by Regulation (EU) 2026/1744 | Indicative, see `docs/ai-act-mapping.md` |
| Regulation (EU) 2024/2847 (CRA) | as published | Indicative links only |
| Commission CRA guidance C(2026) 5252 and Implementing Regulation (EU) 2025/2392 | 27 July 2026; 2025 | Context for scope and product classification; guidance not legally binding |
| Other guidance (CISA agentic AI, MCP specification, OWASP MCP guides and cheat sheet, OpenSSF, OWASP AI Testing Guide) | see `SOURCES.md` | Cited by title in skills |
| OpenSSF guide on finding and fixing vulnerabilities using AI; OWASP GenAI Red Teaming Manual; Cloud Security Alliance research notes on skills and instruction files | no version printed (announced 20 October 2026); Version 1.0, 20 October 2026; 6 May and 27 October 2026 | `ai-vulnerability-findings`, `adversarial-testing`, `agent-extensions`; pages checked 1 January 2027, the manual itself not read; see `SOURCES.md` |
| AI HLEG Ethics Guidelines for Trustworthy AI; ALTAI | 8 April 2019; 17 July 2020 | Backbone of `docs/trustworthy-agents.md` (ethics strand, draft); checked 6 Dec 2026 |
| Commission Article 50 guidelines C/2026/6005; Code of Practice on marking and labelling of AI-generated content | OJ 12 November 2026; 10 June 2026 | Planned `agent-transparency`; guidelines not binding, code voluntary |
| AEPD, agentic AI and data protection; EDPS TechSonar 2025-2026 | V1.2, February 2026; November 2025 | Planned `agent-privacy-and-memory` |
| NIST AI RMF 1.0 (AI 100-1) and Generative AI Profile (AI 600-1) | January 2023; July 2024 | Anchors for governance connection points; structure of the `risk-assessment` register |
| NIST SP 2400-101 ipd, *SI Risk Management Framework 2.0* (successor draft to AI RMF 1.0) | initial public draft, 9 December 2026; comments until 8 February 2027 | Same four functions; recheck `risk-assessment` references when final |
| ISO 31000:2018; ISO/IEC 23894:2023; ISO/IEC 42005:2025 | third edition of ISO 31000 at DIS stage | Cited by title only in `risk-assessment`; no content used |
| NIST CAISI AI Agent Standards Initiative; NCCoE agent identity concept paper | February 2026; initial public draft, 5 February 2026 | Work in progress, planned `accountability-and-redress` |
| IMDA Model AI Governance Framework for Agentic AI | updated 20 May 2026 | Human accountability; version label not confirmed |
| OECD agentic AI papers; UNESCO Recommendation on the Ethics of AI | 2026; 23 November 2021 | Definitions and values anchor; cited only |
| IEEE-USA Principles for Trustworthy Agentic AI Systems; Anthropic agent framework and *Trustworthy agents in practice* | June 2026; 4 August 2025, 9 April 2026 | Illustration only, not the sole basis of a rule |
| Commission guidelines on prohibited AI practices C(2025) 5052 and on classification of high-risk AI systems (employment examples); WP251rev.01; CJEU C-634/21; ICO reports on AI in recruitment; Polish Labour Code and UODO guidance | see `SOURCES.md`; status of the high-risk guidelines not confirmed | `candidate-screening`; checked 6 Dec 2026 through extracts, see `docs/validation.md` |
| Polish Government Plenipotentiary for Cybersecurity, recommendation no. 2026/67a/15 on threats related to the use of AI | 16 December 2026 | Voluntary (Art. 67a(5) of the Polish act on the national cybersecurity system, KSC); addressed to KSC entities; see [the table below](#polish-recommendation-202667a15-indicative) |

ISO/IEC 27090:2026 is not mapped. It served as general background for the choice of topics. This kit contains no text from the standard and no references to its clauses.

## Matrix

| Skill | OWASP Agentic 2026 | ENISA advisory v0.4 | CRA (indicative) |
|---|---|---|---|
| `secure-dependencies` | ASI04 | 4.1, 4.3, 4.4, Annex A.4 (incl. Table 5); risk: hallucinated suggestions (Table 2), spoofing (Table 3); ENISA Package Managers advisory v1.1 | Art. 13(5) (due diligence when integrating third-party components); Annex I part I, part II(1) (vulnerability handling, SBOM) |
| `secrets-and-sensitive-data` | ASI03 | 3.1 (unintended side effects), 3.2 (information disclosure, elevation of privilege), Figure 2 (secret scanning in the verification step) | Annex I part I, point 2(e) (confidentiality), 2(g) (data minimisation) |
| `untrusted-content` | ASI01, ASI06, ASI07, ASI09 | 2.1.1 (models), 2.1.4 (instruction files and skills), 3.2 (tampering, spoofing; models, skills and instructions as security-relevant inputs) | Annex I part I, point 2(d) (protection from unauthorised access), 2(f) (integrity) |
| `agent-permissions` | ASI02, ASI03, ASI05, ASI07, ASI08, ASI10 | 2.1.2 (coding assistants and agents), 2.1.3 (tools and integrations), 2.2.2 (forms of AI-assisted development), 3.2 (elevation of privilege), 3.3 (governance and assurance risks: uncontrolled autonomy) | Annex I part I, point 2(d) (protection from unauthorised access), 2(j) (limit attack surfaces) |
| `agent-threat-model` | ASI01–ASI10 | 3 (risks, failure modes and threats) | Art. 13(2)–(3) (cybersecurity risk assessment) |
| `ai-change-review` | ASI09 | 3.1, 3.3 (governance and assurance risks: insufficient review capacity, unsupported security claims), 4.3, 4.4 | Annex I part I; Art. 13(1)–(2) |
| `change-evidence` | ASI09, ASI10 | 2.2.2 (forms of AI-assisted development), 3.3 (governance and assurance risks: weak traceability, unsupported security claims), 4.4 | Art. 31 and Annex VII (technical documentation); Art. 13(13) (retention); Annex I part I, point 2(l) (recording of relevant activity) |
| `sbom-and-provenance` | ASI04 | 4.4; ENISA SBOM advisory 1.2 (SBOM for AI out of scope), 2.1.1 (data model), 2.1.2–2.1.3, 2.2, 3.1–3.2 (threats, risks), 4 | Annex I Part II points 1–3 and 6; Annex VII points 2(b) and 8; Art. 13(5), 13(13), 13(24), 13(25), Art. 31; recital 77. Details: `skills/sbom-and-provenance/sbom-cra-checklist.md` |
| `agent-extensions` | ASI04, ASI01, ASI06 | 2.1.4 (instruction files and skills), 3.2 (skills and instructions as security-relevant inputs) | Art. 13(5) (due diligence when integrating third-party components) |
| `ai-vulnerability-findings` | ASI09 | Not mapped in this run | Art. 13(6), Art. 14; Annex I part II, points 2, 3 and 5 (remediation, tests and reviews, coordinated disclosure policy) |
| `adversarial-testing` | ASI01–ASI10 | Not mapped in this run | Art. 13(2)–(3); Annex I part II, point 3 (tests and reviews) |
| `AGENTS.md` | ASI01, ASI10 | 2.1.4, 4.2, 3.3 (governance and assurance risks: inconsistent security instructions, unclear accountability) | Art. 13 |

### Ethics strand (indicative)

| Skill | HLEG requirement (2019) and ALTAI | Other public sources | EU law (indicative) |
|---|---|---|---|
| `impact-on-people` | Diversity, non-discrimination and fairness; societal and environmental well-being | UNESCO Recommendation (cited only); NIST AI RMF MAP; IMDA agentic framework | AI Act Arts. 5, 27; GDPR Arts. 22, 35 |
| `human-oversight` | Human agency and oversight | IMDA agentic framework; CISA *Careful Adoption*; OWASP ASI09 | AI Act Arts. 14, 26; GDPR Art. 22 |
| `agent-transparency` | Transparency | Commission Art. 50 guidelines and Code of Practice on marking and labelling | AI Act Arts. 13, 50, 86 |
| `agent-privacy-and-memory` | Privacy and data governance | AEPD agentic AI guidance (V1.2); EDPS TechSonar 2025-2026 | GDPR Arts. 5, 25, 35 |
| `accountability-and-redress` | Accountability | NIST AI RMF GOVERN, MANAGE; NIST CAISI and NCCoE (drafts); IMDA agentic framework | AI Act Arts. 26, 86; GDPR Art. 22 |
| `candidate-screening` | Human agency and oversight; diversity, non-discrimination and fairness; transparency; accountability | Commission guidelines on prohibited practices and on high-risk classification (employment examples); WP251rev.01; ICO reports (cited by title) | AI Act Annex III point 4(a), Arts. 5(1)(f), 6(3), 14, 25(1)(c), 26, 86; GDPR Arts. 5, 9, 13–15, 22, 35; Directives 2000/43/EC, 2000/78/EC, 2006/54/EC; Polish Labour Code Arts. 11³, 18³a–18³e, 22¹ |

Technical robustness and safety is covered by the security skills in the matrix above. Vendor and professional-body material (Anthropic, IEEE-USA) illustrates practice and is not the basis of any rule.

### Risk management (indicative)

| Skill | NIST AI RMF 1.0 | Other public sources | EU law (indicative) |
|---|---|---|---|
| `risk-assessment` | GOVERN (owner, who sets tolerance; human), MAP (context, affected people, risk identification by area and trustworthiness characteristics), MEASURE (how each risk was assessed), MANAGE (treatment, residual risk, monitoring; acceptance human) | NIST AI 600-1 generative AI risk categories; NIST SP 2400-101 ipd (draft); ISO 31000:2018 and ISO/IEC 23894:2023 cited by title only | AI Act Art. 9 (providers of high-risk systems); the skill is not such a system |

### Polish recommendation 2026/67a/15 (indicative)

The recommendation is voluntary and addressed to entities of the Polish national cybersecurity system (KSC). The table shows where the kit *supports the implementation of* selected points and what stays outside it. It is not an assessment against the recommendation, and the issuing bodies have not reviewed this kit.

| Point | Topic | Kit element | Not covered by the kit |
|---|---|---|---|
| 1.1–1.4 | Attack surface, network exposure, authentication, supplier access | None; `agent-permissions` covers only the agent's own access | Organisation's infrastructure controls |
| 1.5–1.6 | Fixing and prioritising vulnerabilities | For dependencies: `secure-dependencies` (order by known exploitation, exposure, EPSS, then severity), `sbom-and-provenance`; for findings in own code: `ai-vulnerability-findings` | Remediation deadlines; CSIRT announcements; findings in systems and networks; patching of systems |
| 2.1 | Inventory of AI systems | [`ai-systems-register.md`](ai-systems-register.md) | Automatic discovery |
| 2.2 | Unapproved use of AI (shadow AI) | [`ai-systems-register.md`](ai-systems-register.md); policy template, section 4; [`team-policy.md`](team-policy.md) | Technical detection and blocking |
| 2.3 | Protection of information | Policy template, section 5 (data classes); `secrets-and-sensitive-data`; `agent-privacy-and-memory` | Data loss prevention tools; rules for classified information |
| 2.4 | Security assessment over the life cycle | `agent-threat-model`, `risk-assessment`, `untrusted-content`, `secure-dependencies`, `agent-extensions`, `adversarial-testing` (plans and writes tests) | Test tooling and the running of tests; the three newest skills were tried on one day, in chat mode only (`docs/evaluation-plan.md`) |
| 2.5 | Security of AI agents | `agent-permissions`, `human-oversight`, `untrusted-content`, [`tool-configuration.md`](tool-configuration.md) | Runtime guardrails and behavioural anomaly detection |
| 2.6 | Verification of AI output | `ai-change-review`, `secure-dependencies`, `change-evidence`, `human-oversight` | Analyses and decisions outside software development |
| 3.1 | Requirements for AI suppliers | Partly: the contract clauses address contractors and team members who use AI tools | Clauses for buying an AI system from its supplier |
| 3.2–3.3 | Dependence on suppliers, controlled environments | The register asks about service loss and withdrawal | Choice of suppliers; the kit is vendor-neutral and does not adopt the preference for domestic solutions |
| 4.1 | Monitoring and logging | `agent-permissions`, rule 7 (action metadata) | Central log analysis, endpoint detection |
| 4.2 | Role of AI in incident classification | [`incident-runbook.md`](incident-runbook.md), AI involvement types | Integration with the organisation's incident system |
| 4.3–4.4 | Information exchange, response plans, continuity | Partly: [`incident-runbook.md`](incident-runbook.md), [`vulnerability-incident-reporting.md`](vulnerability-incident-reporting.md) | S46 integration, backups, reference configurations, crisis communication, exercises |
| 5.1–5.2 | Social engineering and impersonation | None | Verification through an independent channel, deepfake awareness; a lab is planned |

Two differences to keep in mind:

- **OWASP numbering.** The recommendation cites the 2025 edition of the OWASP Top 10 for LLM Applications; this kit uses the 2026 edition. LLM01, LLM03, LLM04 and LLM06 in the recommendation correspond to LLM01, LLM04, LLM05 and LLM03 in this kit. Always give the edition next to the identifier.
- **Logging prompts.** Point 4.1 suggests central logging of AI systems, including queries. The kit logs action metadata by default and not the content of prompts. Capturing content needs an approved purpose, redaction, restricted access and a retention limit (`agent-permissions`, rule 7).

## Coverage gaps

| Topic | Why not covered yet |
|---|---|
| Training-data and model-pipeline controls (poisoning, model theft) as executable skills | Only addressed as threat-model rows; needs ML-engineering skills |
| Red teaming and adversarial testing | `adversarial-testing` plans and writes tests; the kit has no test harness or tooling, and the OWASP GenAI Red Teaming Manual v1.0 was cited by title without being read. Evaluation scenarios 50–52 were run on one day, in chat mode (1 January 2027) |
| Runtime guardrails and anomaly detection | Operational, outside a coding skill |
| Incident and vulnerability reporting as an executable skill (CRA Art. 14, applicable since 11 September 2026) | The internal process is supported by the fill-in [`vulnerability-incident-reporting.md`](vulnerability-incident-reporting.md) template, building on the first steps in [`incident-runbook.md`](incident-runbook.md). No skill automates reporting; legal scope and duties still need a human assessment. |
| Supplier clauses for AI systems, AI-assisted impersonation | Found when mapping recommendation 2026/67a/15 on 16 December 2026; see `docs/owner-tasks.md`, H2–H3 |

## To verify before release

Checked on 30 November 2026 against the primary documents (ENISA PDFs, OWASP PDFs, CRA text on EUR-Lex):

- [x] ENISA AI-assisted SD advisory: v0.4 is still the latest; section references corrected (2.1.1 for models, Figure 2 for secret scanning, Table 5 in Annex A.4, 3.3 named "governance and assurance risks")
- [x] ENISA SBOM advisory: sections 1.2, 2.1.2, 2.1.3, 2.2 and 4 confirmed
- [x] ENISA Package Managers advisory: v1.1, March 2026, still the latest
- [x] OWASP identifiers and titles (Agentic 2026, LLM 2025) and their CC BY-SA 4.0 licence notes
- [x] CRA Annex I part I point 2(d), (e), (f), (g), (j), (l), part II(1), Art. 13(1)–(3), 13(5), 13(13), 14, 31, Annex VII and the dates in Art. 71. The only amending act so far, Regulation (EU) 2025/327, changed Art. 13(4) and 31(3), which the kit does not cite.
Checked on 4–5 December 2026 for 0.6.0: OWASP LLM Top 10 2026 identifiers (OWASP page); newer versions of cited documents (none for ENISA AI-assisted SD v0.4, BSI TR-03183-2 v2.1.0, CISA 2026 SBOM minimum elements, SLSA v1.2, OWASP Agentic 2026); new references in `SOURCES.md` on the publishers' pages. Not confirmed and therefore not cited: an ENISA joint advisory on frontier models for code review (third-party copy only), an NSA paper on MCP (page unavailable), the G7 SBOM for AI minimum elements (no publisher page loaded), the status of CRA harmonised standards (secondary sources only).

- [ ] Re-check after a final ENISA AI-assisted SD advisory is published
- [ ] Re-check NIST SP 2400-102 when final; re-check CRA harmonised standards when cited in the Official Journal
