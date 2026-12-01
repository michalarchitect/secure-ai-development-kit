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

### OWASP Top 10 for LLM Applications 2025

- Publisher: OWASP GenAI Security Project (OWASP Foundation)
- Version 2025, released 18 November 2024
- Licence: CC BY-SA 4.0, confirmed in the document's "License and Usage" note (checked 30 November 2026), https://creativecommons.org/licenses/by-sa/4.0/legalcode
- Source: https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/
- Use here: identifiers LLM01–LLM10 cited as anchors in `skills/agent-threat-model`. No descriptive text is copied or adapted.

### NIST AI 100-2 E2025, Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations

- Publisher: U.S. National Institute of Standards and Technology
- Use here: cited by title as an anchor for attack families in `skills/agent-threat-model`. No text is copied or adapted.

### Other SBOM references

- BSI TR-03183-2 v2.1.0 (German Federal Office for Information Security) and CISA, 2026 Minimum Elements for a Software Bill of Materials: cited by title in `skills/sbom-and-provenance`. No text is copied or adapted.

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
