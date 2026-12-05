# Sources and how they are used

This kit is original work. It refers to the documents below by title, identifier and section number. It does not reproduce their text; the only adaptations are of ENISA's SBOM advisory (CC BY 4.0), described in its entry below.

## Mapped sources

### OWASP Top 10 for Agentic Applications 2026

- Publisher: OWASP GenAI Security Project (OWASP Foundation), released December 2025
- Licence: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0), confirmed in the document's "License and Usage" note (checked 30 November 2026), https://creativecommons.org/licenses/by-sa/4.0/legalcode
- Source: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- Use here: risk identifiers and titles (ASI01–ASI10) are cited as references. No descriptive text is copied or adapted.
- Consequence: any future text adapted from OWASP material must be released under CC BY-SA 4.0 (ShareAlike), not CC BY 4.0, and marked as such. Attribution must name the project (OWASP GenAI Security Project) and the asset (OWASP Top 10 for Agentic Applications 2026), as the document's licence note asks.

### ENISA Technical Advisory on AI-assisted software development

- Publisher: European Union Agency for Cybersecurity (ENISA), version 0.4, September 2026
- Licence: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/, unless otherwise noted in the document. Reuse requires appropriate credit and an indication of changes. References must name ENISA as the source.
- Use here: referenced by section number. No text is copied or adapted. Source: ENISA, https://www.enisa.europa.eu/sites/default/files/2026-09/ENISA%20Technical%20Advisory-AI-assisted-software-development-draft.pdf
- Status: version 0.4, draft for public consultation (September 2026). The consultation closed in October 2026; on 30 November 2026 no final version had been published. Section numbers may change. Secret scanning appears in Figure 2 (verification step), not in the text of 4.3.

### ENISA Technical Advisory for Secure Use of Package Managers

- Publisher: European Union Agency for Cybersecurity (ENISA), version 1.1, March 2026
- Licence: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/, unless otherwise noted in the document. References must name ENISA as the source.
- Use here: referenced by title in `skills/secure-dependencies`. No text is copied or adapted. Source: ENISA, https://www.enisa.europa.eu/publications/enisa-technical-advisory-for-secure-use-of-package-managers

### ENISA Technical Advisory for Software Bill of Materials

- Publisher: European Union Agency for Cybersecurity (ENISA), October 2026 (final version)
- Licence: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/, unless otherwise noted in the document. References must name ENISA as the source.
- Use here: referenced by section number in `skills/sbom-and-provenance`; Tables 1, 3, 5, 6 and 7 and sections 2.2.1–2.2.3 and 4.1 adapted (shortened, translated, extended with CRA references) in `skills/sbom-and-provenance/sbom-cra-checklist.md`, the threat-model template (section 5a) and `examples/sbom/`, as CC BY 4.0 allows with attribution and indication of changes. Source: ENISA, https://www.enisa.europa.eu/publications/enisa-technical-advisory-for-software-bill-of-materials

### OWASP Top 10 for LLM Applications 2026

- Publisher: OWASP GenAI Security Project (OWASP Foundation), published 3 August 2026
- Licence: CC BY-SA 4.0 according to the OWASP GenAI site notice ("unless otherwise specified"), checked 5 December 2026; the licence note in the PDF itself was not checked. https://creativecommons.org/licenses/by-sa/4.0/legalcode
- Source: https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/ (list: https://genai.owasp.org/top-10-for-llm-applications-2026/)
- Use here: identifiers LLM01–LLM10 cited as anchors in `skills/agent-threat-model`. No descriptive text is copied or adapted.
- Note: the 2026 edition renumbered the list. Anchors were re-mapped from the 2025 edition (released 18 November 2024) in kit version 0.6.0; for example Excessive Agency moved from LLM06 to LLM03.

### NIST AI 100-2 E2025, Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations

- Publisher: U.S. National Institute of Standards and Technology
- Use here: cited by title as an anchor for attack families in `skills/agent-threat-model`. No text is copied or adapted.
- Successor in draft: NIST SP 2400-102 E2026, initial public draft of 9 November 2026 (comments until 18 December 2026), https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd. Re-check when final.

### Other SBOM references

- BSI TR-03183-2 v2.1.0 (German Federal Office for Information Security) and CISA, 2026 Minimum Elements for a Software Bill of Materials: cited by title in `skills/sbom-and-provenance`. No text is copied or adapted.

### Other guidance cited by title

Cited by title in skills and documents; no text is copied or adapted. OWASP material (CC BY-SA 4.0) is cited only. Checked on the publishers' pages on 4–5 December 2026.

- CISA, NSA and partner agencies (ASD's ACSC, Canadian Centre for Cyber Security, NCSC-NZ, NCSC-UK), *Careful Adoption of Agentic AI Services*, 1 May 2026, https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services (`agent-permissions`)
- Model Context Protocol specification, revision 2026-07-28, *Security Best Practices*, https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices (`agent-permissions`, `untrusted-content`)
- OWASP GenAI Security Project, *A Practical Guide for Securely Using Third-Party MCP Servers* (v1.0, November 2025) and *A Practical Guide for Secure MCP Server Development* (16 February 2026), https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/ (`agent-permissions`)
- OWASP Cheat Sheet Series, *Secure Coding with AI*, https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet (`untrusted-content`, `ai-change-review`)
- OpenSSF Best Practices and AI/ML Working Groups, *Security-Focused Guide for AI Code Assistant Instructions*, 1 August 2025, https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions (`secure-dependencies`)
- OWASP AI Testing Guide v1, 26 November 2025, https://owasp.org/www-project-ai-testing-guide/ (`docs/mapping.md`, red-teaming gap)
- GitHub Docs on secure use of GitHub Actions (script injection, `GITHUB_TOKEN` permissions, OpenID Connect) (`agent-permissions`, `examples/sbom/`)
- Vendor documentation for Claude Code, OpenAI Codex CLI, GitHub Copilot, Cursor and Gemini CLI, linked in `docs/tool-configuration.md` (setting names only)
- European Commission, guidance to support the implementation of the Cyber Resilience Act, C(2026) 5252, 27 July 2026, https://digital-strategy.ec.europa.eu/en/library/commission-publishes-new-guidance-support-timely-cyber-resilience-act-implementation (not legally binding; `docs/mapping.md`)
- Commission Implementing Regulation (EU) 2025/2392 on the technical description of important and critical products with digital elements, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32025R2392 (`docs/mapping.md`)

### Regulation (EU) 2024/1689 (AI Act), as amended by Regulation (EU) 2026/1744

- EU legal text, referenced by article and annex in `docs/ai-act-mapping.md`. Links are indicative.

### Regulation (EU) 2024/2847 (Cyber Resilience Act)

- EU legal text, referenced by article and annex. Links are indicative.

## Background only (not mapped, not reproduced)

### ISO/IEC 27090:2026

- Copyright ISO/IEC. All rights reserved. Any use of the content requires written permission from ISO or a national member body.
- Use here: none of its content. The standard informed the general choice of topics. This kit contains no text, tables, figures or clause references from it.
- Rule for contributors: do not paste text from the standard into this repository or into any AI tool used to work on it.

## Names and endorsement

"OWASP", "ENISA", "ISO" and "IEC" are names or marks of their owners. They are used descriptively. None of them has endorsed, reviewed or approved this kit.

## Disclaimer

The kit supports the implementation of security practices. It does not guarantee secure output, does not replace human review, and does not confirm that the requirements of any standard or legal act are met. It is not legal advice. Full disclaimers: [NOTICE.md](NOTICE.md#zastrzeżenia--disclaimers).
