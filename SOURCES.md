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

- CISA, NSA and partner agencies (ASD's ACSC, Canadian Centre for Cyber Security, NCSC-NZ, NCSC-UK), *Careful Adoption of Agentic AI Services*, 1 May 2026, https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services (`agent-permissions`). Revised in December 2026: the CISA page gives 11 December 2026 and the NCSC-NZ page 14 December 2026. According to both pages the revision adds the agent harness, managed service providers as a dependency and a case study; the revised document itself was not read (pages checked 1 January 2027). Cited in `agent-extensions`
- Model Context Protocol specification, revision 2026-07-28, *Security Best Practices*, https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices (`agent-permissions`, `untrusted-content`)
- OWASP GenAI Security Project, *A Practical Guide for Securely Using Third-Party MCP Servers* (v1.0, November 2025) and *A Practical Guide for Secure MCP Server Development* (16 February 2026), https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/ (`agent-permissions`)
- OWASP Cheat Sheet Series, *Secure Coding with AI*, https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet (`untrusted-content`, `ai-change-review`)
- OpenSSF Best Practices and AI/ML Working Groups, *Security-Focused Guide for AI Code Assistant Instructions*, 1 August 2025, https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions (`secure-dependencies`)
- CISA, *Known Exploited Vulnerabilities Catalog* (data under CC0 1.0), https://www.cisa.gov/known-exploited-vulnerabilities-catalog, and the criteria for listing, https://www.cisa.gov/known-exploited-vulnerabilities (`secure-dependencies`; checked 16 December 2026; no catalogue data is included in the kit)
- FIRST, *Exploit Prediction Scoring System (EPSS)*, https://www.first.org/epss/ and its FAQ, https://www.first.org/epss/faq (30-day probability, no universal threshold, known exploitation takes precedence), and *CVSS v4.0 User Guide*, https://www.first.org/cvss/v4.0/user-guide (Base score measures severity, not risk) (`secure-dependencies`; checked 16 December 2026; no EPSS scores are included in the kit)
- OWASP AI Testing Guide v1, 26 November 2025, https://owasp.org/www-project-ai-testing-guide/ (`docs/mapping.md`, red-teaming gap)
- GitHub Docs on secure use of GitHub Actions (script injection, `GITHUB_TOKEN` permissions, OpenID Connect) (`agent-permissions`, `examples/sbom/`)
- Vendor documentation for Claude Code, OpenAI Codex CLI, GitHub Copilot, Cursor and Gemini CLI, linked in `docs/tool-configuration.md` (setting names only)
- European Commission, guidance to support the implementation of the Cyber Resilience Act, C(2026) 5252, 27 July 2026, https://digital-strategy.ec.europa.eu/en/library/commission-publishes-new-guidance-support-timely-cyber-resilience-act-implementation (not legally binding; `docs/mapping.md`)
- Commission Implementing Regulation (EU) 2025/2392 on the technical description of important and critical products with digital elements, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32025R2392 (`docs/mapping.md`)
- OpenSSF Best Practices and AI/ML Working Groups (David A. Wheeler and OpenSSF contributors), *Finding and Fixing Software Vulnerabilities Using AI: A Guide for Developers*, https://best.openssf.org/Finding-and-Fixing-Vulnerabilities-Using-AI/, CC BY 4.0 according to its licence page; no version or date printed, announced on 20 October 2026. Sections 3.8, 4.3, 5.1, 5.4, 5.6 and 5.8 read on 1 January 2027. Used in `ai-vulnerability-findings`: the rules are written in this kit's own words, no text is copied or adapted
- OpenSSF with CNCF, *Securing Open Source in the Age of AI: A Practical Guide for Maintainers, Security Engineers, Researchers, and the Communities That Depend on Them*, page last updated 19 May 2026, https://openssf.org/resources/securing-open-source-in-the-age-of-ai-a-practical-guide/ : cited by title only; the guide itself was not read (`ai-vulnerability-findings`)
- CISA, NSA and international partners, *Establishing a Coordinated Vulnerability Disclosure Program to Work With Security Researchers*, 15 July 2026, https://www.cisa.gov/resources-tools/resources/establishing-coordinated-vulnerability-disclosure-program-work-security-researchers : cited by title; page read, the PDF not (`ai-vulnerability-findings`)
- Government Digital Service and Department for Science, Innovation and Technology (United Kingdom), *AI, open code and vulnerability risk in the public sector*, 14 May 2026, https://www.gov.uk/guidance/ai-open-code-and-vulnerability-risk-in-the-public-sector, Open Government Licence v3.0: cited by title (`ai-vulnerability-findings`)
- The Linux Kernel documentation, *AI Coding Assistants*, https://docs.kernel.org/process/coding-assistants.html (read 1 January 2027): cited as an example of a project's rules for AI-assisted bug finding (`ai-vulnerability-findings`)
- OWASP GenAI Security Project, *GenAI Red Teaming Manual Version 1.0*, 20 October 2026, https://genai.owasp.org/resource/genai-red-teaming-manual-version-1-0/ ; *GenAI Red Teaming Guide*, 22 January 2025, https://genai.owasp.org/resource/genai-red-teaming-guide/ ; *OWASP Vendor Evaluation Criteria for AI Red Teaming Providers & Tooling v1.0*, 4 February 2026, https://genai.owasp.org/resource/owasp-vendor-evaluation-criteria-for-ai-red-teaming-providers-tooling-v1-0/ : cited by title in `adversarial-testing`; only the landing pages were read on 1 January 2027, not the documents
- OWASP AI Testing Guide v1 (listed above): test identifiers AITG-APP-01, AITG-APP-02, AITG-APP-06, AITG-MOD-02, AITG-MOD-03 and AITG-INF-05 taken from the project's table of contents, https://github.com/OWASP/www-project-ai-testing-guide/blob/main/Document/README.md ; identifiers and titles are cited in `adversarial-testing`, no descriptive text is used. No licence is stated on the project page
- OWASP Agentic Skills Top 10, incubator project, "Latest Version 1.0-2026", https://owasp.org/www-project-agentic-skills-top-10/ : named in `agent-extensions` as a related project; its list of risks was not read and is not used
- Cloud Security Alliance, AI Safety Initiative, research notes *Agent Context Poisoning: SKILL.md and the New AI Supply Chain Attack Surface*, 6 May 2026, https://labs.cloudsecurityalliance.org/research/csa-research-note-skill-md-agent-context-poisoning-20260506/ and *Markdown Is the New Executable: Instruction-File Poisoning of AI Coding Agents*, 27 October 2026, https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-instruction-file-poisoning-20261027/ : no licence notice on the pages; cited by title as illustration in `agent-extensions`, not the sole basis of a rule. Figures the notes quote from other studies were not verified
- S. Saha, K. Faghih, S. Feizi, *Under the Hood of SKILL.md: Semantic Supply-chain Attacks on AI Agent Skill Registry*, arXiv:2605.11418 (12 May 2026, CC BY 4.0); Y.-T. Lin, C.-M. Yu, *PhantomSkill: Malicious Code Injection in Agent Skill Ecosystems*, arXiv:2606.19191 (17 June 2026, CC BY 4.0); S. Wang et al., *MalSkills: Detecting Malicious Skills in the Agentic Supply Chain via Neuro-symbolic Reasoning*, arXiv:2603.27204 (v2, 21 August 2026; accepted at ASE 2026; arXiv non-exclusive licence): preprints, abstracts read only; illustration in `agent-extensions`, never the basis of a rule on their own
- Agent Skills specification, https://agentskills.io/specification (no security section on 1 January 2027; `allowed-tools` marked experimental), and Claude Code documentation, *Extend Claude with skills*, https://code.claude.com/docs/en/skills (setting name `disableSkillShellExecution`): format and setting names only (`agent-extensions`, `docs/tool-configuration.md`)

### Regulation (EU) 2024/1689 (AI Act), as amended by Regulation (EU) 2026/1744

- EU legal text, referenced by article and annex in `docs/ai-act-mapping.md`. Links are indicative.

### Regulation (EU) 2024/2847 (Cyber Resilience Act)

- EU legal text, referenced by article and annex. Links are indicative.

## Ethical use of AI agents

Sources for [docs/trustworthy-agents.md](docs/trustworthy-agents.md) and the planned ethics skills. Checked on the publishers' own pages on 6 December 2026. All are cited by title, section or article; **no text is copied or adapted**, whatever the licence. Where a licence is stated it is recorded; where none is stated, the default is citation only.

### EU law (indicative references by article)

- Regulation (EU) 2024/1689 (AI Act) as amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI; adopted 8 July 2026, OJ L 24 July 2026, in force 27 July 2026), https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng. Articles considered: 4 (AI literacy), 5 (prohibited practices), 13, 14 (human oversight), 26 (deployers of high-risk systems), 27 (fundamental rights impact assessment), 50 (transparency), 86 (explanation of individual decisions). Art. 4 as amended requires providers and deployers to take measures to *support* AI literacy, without guaranteeing a level for any person; Arts. 5, 27 and 50 were also amended. Arts. 13, 14, 26, 27 and 86 attach to high-risk systems; Art. 27 applies only to certain deployers. Checked against the amending act; no official consolidated text was opened.
- Regulation (EU) 2016/679 (GDPR), OJ L 119, 4.5.2016, https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng. Articles 5, 22, 25, 35.
- Charter of Fundamental Rights of the European Union, OJ C 326, 26.10.2012 (2012/C 326/02). Named as the basis of the HLEG guidelines.
- Source: EUR-Lex, © European Union. Only the Official Journal texts are authentic.

### Public bodies and intergovernmental guidance

- High-Level Expert Group on AI, *Ethics Guidelines for Trustworthy AI*, 8 April 2019 (DOI 10.2759/346720), https://digital-strategy.ec.europa.eu/en/library/ethics-guidelines-trustworthy-ai; and *Assessment List for Trustworthy Artificial Intelligence (ALTAI) for self-assessment*, 17 July 2020 (DOI 10.2759/002360), https://digital-strategy.ec.europa.eu/en/library/assessment-list-trustworthy-artificial-intelligence-altai-self-assessment. The item pages state no licence; the Commission's general reuse policy (Decision 2011/833/EU) was not confirmed for these items, so they are cited only. ALTAI is preferred to the 2019 pilot list.
- European Commission, *Guidelines on the implementation of the transparency obligations for certain AI systems under Article 50 of Regulation (EU) 2024/1689*, C/2026/6005 (Commission page 20 July 2026; OJ 12 November 2026; not legally binding), https://eur-lex.europa.eu/eli/C/2026/6005/oj/eng; and *Code of Practice on marking and labelling of AI-generated content*, 10 June 2026, voluntary, https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content (news page; the code itself was not opened).
- European Data Protection Supervisor, *Towards trustworthy AI in the EU public administration: The EDPS Compass for its new role under the AI Act*, 17 March 2026 (date from the page address and file name), https://www.edps.europa.eu/data-protection/our-work/publications/ai-act/2026-03-17-towards-trustworthy-ai-eu-public-administration-edps-compass-its-new-role-under-ai-act_en. Context only; sets no requirements and no skill is mapped to it.
- European Data Protection Supervisor, *TechSonar 2025-2026* (agentic AI and coding assistants among six trends), November 2025, https://www.edps.europa.eu/data-protection/our-work/publications/reports/2025-11-24-techsonar-2025-2026_en. Context.
- Agencia Española de Protección de Datos (AEPD), *Inteligencia artificial agéntica desde la perspectiva de protección de datos*, V1.2, February 2026 (the cover reads V1.2, not V1.1), Spanish, https://www.aepd.es/guias/orientaciones-ia-agentica.pdf. No licence stated.
- NIST, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, 26 January 2023, and *Generative Artificial Intelligence Profile*, NIST AI 600-1, 26 July 2024, https://www.nist.gov/itl/ai-risk-management-framework. On 14 December 2026 the page announced a successor draft (see [Risk management](#risk-management)). Functions GOVERN, MAP, MEASURE, MANAGE used as anchors for governance connection points.
- NIST Center for AI Standards and Innovation (CAISI), AI Agent Standards Initiative, launched February 2026, https://www.nist.gov/caisi/ai-agent-standards-initiative (on 6 December 2026 the page title read "SI Agent Standards Initiative"); and NCCoE, *Accelerating the Adoption of Software and Artificial Intelligence Agent Identity and Authorization*, concept paper, initial public draft, 5 February 2026 (comments closed 2 April 2026), https://csrc.nist.gov/pubs/other/2026/02/05/accelerating-the-adoption-of-software-and-ai-agent/ipd. Work in progress; mentioned as such.
- Infocomm Media Development Authority (IMDA), Singapore, *Model AI Governance Framework for Agentic AI*, launched January 2026, updated 20 May 2026 with case studies, https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches/updated-model-ai-governance-framework-for-agentic-ai. Version label "v1.5" and reuse terms not confirmed.
- OECD, *The agentic AI landscape and its conceptual foundations* (DOI 10.1787/396cf758-en) and *Agentic AI in organisations: Early insights from practitioner interviews* (DOI 10.1787/1257a26f-en; oecd.ai page dated 24 September 2026). Titles and DOIs confirmed from the OECD files; series numbers, publication dates and licences not confirmed (the OECD landing pages showed a bot check). Cited only.
- UNESCO, *Recommendation on the Ethics of Artificial Intelligence*, adopted 23 November 2021, https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence. The UNESCO Digital Library record lists a CC BY-NC-SA licence, so it is cited only.
- CISA and partners, *Careful Adoption of Agentic AI Services*, 1 May 2026, already listed above. On 6 December 2026 the page title read "Careful Adoption of Agentic SI Services" and the address redirected to https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-si-services.

### Professional bodies and vendors (illustration, not the sole basis of a rule)

- IEEE-USA, *Principles for Trustworthy Agentic AI Systems*, position statement adopted by the IEEE-USA Board of Directors (June 2026), https://ieeeusa.org/assets/public-policy/positions/ai/Principles_for_Trustworthy_Agentic_AI-Sytems_0625.pdf. Headings: identification of AI agents; disclosure and explainability; privacy, security and safety; accountability. Addressed to the U.S. government; states that it does not necessarily reflect the views of IEEE. No reuse terms stated; headings cited only.
- Anthropic, *Our framework for developing safe and trustworthy agents*, 4 August 2025, https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents (five principles); and *Trustworthy agents in practice*, 9 April 2026, https://www.anthropic.com/research/trustworthy-agents. One vendor's account of practice; no reuse terms stated.

### Candidate screening (cited by title, article or case number)

Sources for `skills/candidate-screening` and [docs/candidate-screening.md](docs/candidate-screening.md). Checked on 6 December 2026 by an AI agent through search-result extracts and page fetches from the publishers' own sites; the full texts were not read end to end and a human has not repeated the check. **No text is copied or adapted.**

- Regulation (EU) 2024/1689 (AI Act), consolidated text of 27 July 2026, https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng: Annex III point 4(a); Art. 5(1)(f); Art. 6(3); Art. 14; Art. 25(1)(c); Art. 26; Art. 86. Application date for Annex III high-risk systems (2 December 2027) from Regulation (EU) 2026/1744. The Commission's AI Act Service Desk (https://ai-act-service-desk.ec.europa.eu) was used for article summaries; those summaries are not legally binding.
- European Commission, *Guidelines on prohibited artificial intelligence practices established by Regulation (EU) 2024/1689 (AI Act)*, C(2025) 5052 final (the copy on the AI Act Service Desk is dated 29 July 2025). Not legally binding. Used for: emotion recognition during recruitment.
- European Commission, *Guidelines on the classification of high-risk AI systems*, employment examples, https://ai-act-service-desk.ec.europa.eu/en/employment-0. Reference number, date and status (draft or final) **not confirmed**; examples are referred to in general terms only. Re-check before relying on them.
- Regulation (EU) 2016/679 (GDPR): Art. 5, 6, 9, 13 to 15, 22, 35 (in addition to the articles listed above).
- Article 29 Working Party, *Guidelines on Automated individual decision-making and Profiling for the purposes of Regulation 2016/679*, WP251rev.01, last revised and adopted 6 February 2018, endorsed by the EDPB. Confirmed through the quotation in EDPB Guidelines 3/2025; the document itself was not opened.
- Court of Justice of the EU, judgment of 7 December 2023, C-634/21, *SCHUFA Holding (Scoring)*, ECLI:EU:C:2023:957, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A62021CJ0634, and press release No 186/23.
- Council Directives 2000/43/EC and 2000/78/EC and Directive 2006/54/EC (equal treatment): cited by number; **not opened in this run**.
- Poland, Labour Code (ustawa z dnia 26 czerwca 1974 r. Kodeks pracy): Art. 22¹ as described by UODO, *ABC rekrutacji*, https://uodo.gov.pl/pl/701/4471, and by https://www.biznes.gov.pl/pl/portal/00102; Art. 11³ and 18³a as described by the National Labour Inspectorate (PIP), https://www.pip.gov.pl/aktualnosci/ageizm-na-rynku-pracy-albo-czy-praca-tylko-dla-mlodych. The consolidated text in ISAP was not opened. A bill amending Art. 18³a (Sejm print no. 2289, 24 February 2026) was noted; its status was not checked.
- UODO, *Ochrona danych osobowych w miejscu pracy. Poradnik dla pracodawców*, https://uodo.gov.pl/file/1469. Licence not checked; cited by title.
- Information Commissioner's Office (United Kingdom), *AI tools in recruitment: audit outcomes report*, November 2024, https://ico.org.uk/media2/migrated/4031620/ai-in-recruitment-outcomes-report.pdf, and *Recruitment rewired: an update on the ICO's work on the fair and responsible use of automation in recruitment*, 2026, https://ico.org.uk/about-the-ico/what-we-do/recruitment-rewired/. A regulator outside the EU, cited by title as a description of risks; licence not checked.

## Risk management

Sources for `skills/risk-assessment` and [docs/risk-management.md](docs/risk-management.md). Checked on 14 December 2026 by an AI agent: NIST documents from the text layer of the PDFs on nvlpubs.nist.gov and the NIST framework page; ISO records from search-result extracts only (the ISO pages refused automated access). A human has not repeated the check.

- NIST, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, January 2023, https://doi.org/10.6028/NIST.AI.100-1. Used: the four functions GOVERN, MAP, MEASURE, MANAGE; the seven characteristics of trustworthy AI (valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; fair with harmful bias managed); the statement that the framework does not prescribe risk tolerance. Final version in force. Companion: NIST AI RMF Playbook, https://airc.nist.gov/airmf-resources/playbook/ (the page states it will be updated after the framework is revised).
- NIST, *Super Intelligence Risk Management Framework (SI RMF 2.0), Initial Public Draft*, NIST SP 2400-101 ipd, 9 December 2026, https://doi.org/10.6028/NIST.SP.2400-101.ipd. Comments by 8 February 2027. The draft describes itself as the successor to AI RMF 1.0 and keeps the four functions. Its notes state that an executive order of 29 September 2026 directed agencies to replace "artificial intelligence" with "super intelligence"; this explains the "SI" titles noted on NIST and CISA pages elsewhere in this file. The kit keeps the term AI and cites the draft only as a draft.
- NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, July 2024, https://doi.org/10.6028/NIST.AI.600-1. Used: the names of the twelve risk categories, as a checklist in the register template. Some headings were partly unreadable in the PDF text layer and were matched against the document's numbered list.
- ISO 31000:2018, *Risk management — Guidelines*. Cited by title only; no content used. A third edition (ISO/DIS 31000) is at Draft International Standard stage according to the ISO record seen in search results; not confirmed on the ISO page.
- ISO/IEC 23894:2023, *Information technology — Artificial intelligence — Guidance on risk management*, and ISO/IEC 42005:2025, *Information technology — Artificial intelligence — AI system impact assessment*. Cited by title only; no content used. Status from search-result extracts; not confirmed on the ISO pages.
- Regulation (EU) 2024/1689 (AI Act) as amended: Art. 9 (risk management system, providers of high-risk AI systems), indicative.

### Not verified in this run (left out)

- Council of Europe Framework Convention on Artificial Intelligence and Human Rights, Democracy and the Rule of Law (CETS No. 225) and the HUDERIA methodology: the Council of Europe pages showed a bot check that was not bypassed. On 6 December 2026 the owner decided not to use them.
- OECD Recommendation of the Council on Artificial Intelligence (OECD/LEGAL/0449): revision dates not confirmed on the OECD page.

## Polish national sources

Used in [docs/mapping.md](docs/mapping.md#polish-recommendation-202667a15-indicative), [docs/ai-systems-register.md](docs/ai-systems-register.md) and [docs/incident-runbook.md](docs/incident-runbook.md). Checked on 16 December 2026 by an AI agent: the full text layer of the recommendation, and selected articles of the act. A human has not repeated the check.

- Pełnomocnik Rządu do Spraw Cyberbezpieczeństwa (Government Plenipotentiary for Cybersecurity), *Rekomendacja nr 2026/67a/15 dotycząca zagrożeń związanych z wykorzystywaniem sztucznej inteligencji*, 16 December 2026, prepared by the Ministry of Digital Affairs with CSIRT GOV, CSIRT MON and CSIRT NASK, https://www.gov.pl/web/cyfryzacja/rekomendacja-pelnomocnika-rzadu-ds-cyberbezpieczenstwa-dotyczaca-sztucznej-inteligencji. Cited by point number and described in the kit's own words; no text copied. Following it is voluntary.
- Act of 5 July 2018 on the national cybersecurity system (ustawa o krajowym systemie cyberbezpieczeństwa, KSC; consolidated text: Dz.U. 2026 item 20, as amended), https://api.sejm.gov.pl/eli/acts/DU/2026/20. Used, indicative: Art. 11(1)(4), (4a) and (4c) and Art. 11(2) (reporting of serious incidents by essential and important entities), Art. 46(1) (the ICT system used for reporting), Art. 67a (recommendations; voluntary under paragraph 5). Read in the Sejm Chancellery's unofficial consolidated version of 9 November 2026.
- Act of 23 January 2026 amending the KSC act (Dz.U. 2026 item 252, published 2 March 2026), https://api.sejm.gov.pl/eli/acts/DU/2026/252. Used, indicative: Art. 33(1) (12 months from entry into force to carry out the Chapter 3 duties, for entities covered on that day), Art. 44 (reports go to CSIRT MON, CSIRT NASK or CSIRT GOV until the sectoral CSIRT's operational capability is announced), Art. 49 (entry into force one month after publication). The resulting date, 3 April 2027, matches footnote 3 of the recommendation on mandatory use of S46.

## Background only (not mapped, not reproduced)

### ISO/IEC 27090:2026

- Copyright ISO/IEC. All rights reserved. Any use of the content requires written permission from ISO or a national member body.
- Use here: none of its content. The standard informed the general choice of topics. This kit contains no text, tables, figures or clause references from it.
- Rule for contributors: do not paste text from the standard into this repository or into any AI tool used to work on it.

### ISO/IEC 42001 and IEEE standards (for example the IEEE 7000 series)

- Same rule as ISO/IEC 27090: no text and no clause references.

### ISO 31000, ISO/IEC 23894 and ISO/IEC 42005

- Same rule as ISO/IEC 27090: cited by title in `risk-assessment`, no text and no clause references. The skill's scale, areas and procedure were written from the NIST documents and general practice, not from these standards.

### S. Mostafavi, *Trustworthy Agentic AI: A Comprehensive Cybersecurity and Systems Survey on Threat Landscapes, Defense Architectures, and Open Challenges*, arXiv:2609.13731v1, 12 September 2026

- Single-author preprint, CC BY 4.0 on the arXiv page, no journal reference. Background reading for completeness checks only; never the basis for a rule. Regulatory mappings and identifiers in it are not reused without checking the primary text.

## Names and endorsement

"OWASP", "ENISA", "ISO", "IEC", "IEEE", "NIST", "OECD", "UNESCO" and "Anthropic" are names or marks of their owners. They are used descriptively. None of them has endorsed, reviewed or approved this kit.

## Disclaimer

The kit supports the implementation of security practices. It does not guarantee secure output, does not replace human review, and does not confirm that the requirements of any standard or legal act are met. It is not legal advice. Full disclaimers: [NOTICE.md](NOTICE.md#zastrzeżenia--disclaimers).
