# Mapping: skills to source guidance

**Status: kit v0.3.1, indicative.** AI Act: see `docs/ai-act-mapping.md`.

How to read this table: each skill *supports the implementation of* the practices listed. Using a skill does not confirm that the requirements of any standard or legal act are met.

## Sources and versions

| Source | Version used | Status |
|---|---|---|
| OWASP Top 10 for Agentic Applications | 2026 edition (December 2025) | Identifiers ASI01–ASI10 |
| ENISA Technical Advisory on AI-assisted software development | Version 0.4 (draft for public consultation), September 2026 | Still the only published version on 30 Nov 2026; consultation closed in October 2026, final version pending. **Re-check on every ENISA release.** |
| ENISA Technical Advisory for Secure Use of Package Managers | v1.1, March 2026 | Referenced by `secure-dependencies` |
| ENISA Technical Advisory for Software Bill of Materials | October 2026, final (version number appears only in the file name) | Referenced by `sbom-and-provenance` |
| OWASP Top 10 for LLM Applications | 2025 | Identifiers LLM01–LLM10, used as anchors in `agent-threat-model` |
| NIST AI 100-2 | E2025 | Used as an anchor in `agent-threat-model` |
| Regulation (EU) 2024/1689 (AI Act) | as amended by Regulation (EU) 2026/1744 | Indicative, see `docs/ai-act-mapping.md` |
| Regulation (EU) 2024/2847 (CRA) | as published | Indicative links only |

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
| `AGENTS.md` | ASI01, ASI10 | 2.1.4, 4.2, 3.3 (governance and assurance risks: inconsistent security instructions, unclear accountability) | Art. 13 |

## Coverage gaps

| Topic | Why not covered yet |
|---|---|
| Training-data and model-pipeline controls (poisoning, model theft) as executable skills | Only addressed as threat-model rows; needs ML-engineering skills |
| Red teaming and adversarial testing | Planned skill |
| Runtime guardrails and anomaly detection | Operational, outside a coding skill |
| Incident and vulnerability reporting (CRA Art. 14, applicable since 11 September 2026) | Outside the scope of coding skills; planned as a document template. Organisations in CRA scope need a reporting process now. |

## To verify before release

Checked on 30 November 2026 against the primary documents (ENISA PDFs, OWASP PDFs, CRA text on EUR-Lex):

- [x] ENISA AI-assisted SD advisory: v0.4 is still the latest; section references corrected (2.1.1 for models, Figure 2 for secret scanning, Table 5 in Annex A.4, 3.3 named "governance and assurance risks")
- [x] ENISA SBOM advisory: sections 1.2, 2.1.2, 2.1.3, 2.2 and 4 confirmed
- [x] ENISA Package Managers advisory: v1.1, March 2026, still the latest
- [x] OWASP identifiers and titles (Agentic 2026, LLM 2025) and their CC BY-SA 4.0 licence notes
- [x] CRA Annex I part I point 2(d), (e), (f), (g), (j), (l), part II(1), Art. 13(1)–(3), 13(5), 13(13), 14, 31, Annex VII and the dates in Art. 71. The only amending act so far, Regulation (EU) 2025/327, changed Art. 13(4) and 31(3), which the kit does not cite.
- [ ] Re-check after a final ENISA AI-assisted SD advisory is published
