# AI Act mapping

**Status: indicative (kit v0.3.1). Drafted with GPT-6.2, then reviewed and edited by the author.**

> **Nie jest to porada prawna. / This is not legal advice.**
> To zestawienie jest materiałem edukacyjnym o charakterze ogólnym. Nie jest poradą ani opinią prawną i nie tworzy relacji klient–pełnomocnik. Nie przesądza, czy AI Act ma zastosowanie do Twojego systemu, jaką rolę pełni Twoja organizacja ani jakie obowiązki z tego wynikają. Odwołania do artykułów i terminów są orientacyjne, według stanu na listopad 2026 r. Przed podjęciem decyzji sprawdź aktualny tekst skonsolidowany w EUR-Lex i skonsultuj się z prawnikiem w konkretnej sprawie.
> This overview is general educational material, not legal advice or a legal opinion, and creates no client relationship. It does not determine whether the AI Act applies to your system, what role your organisation has or which obligations follow. Article and date references are indicative, as of November 2026. Check the current consolidated text on EUR-Lex and consult a lawyer about your specific case. See [disclaimers](../NOTICE.md#zastrzeżenia--disclaimers).

This mapping connects kit controls to potentially relevant obligations under Regulation (EU) 2024/1689 (AI Act), as amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI). Using the kit does not confirm that the requirements of any legal act are met.

## When the AI Act is relevant

- The AI Act applies to the **AI system or model you build or deploy**, not to ordinary software merely because an AI coding assistant helped write it.
- Assess the coding assistant separately: the organisation using it is normally a **deployer** of that AI system (Art. 26 duties only if the use falls into a regulated category; Art. 4, as amended by Regulation (EU) 2026/1744, requires all providers and deployers to take measures that support AI literacy).
- Assess the product you build: intended purpose, risk class (Art. 6, Annexes I and III), transparency duties (Art. 50), GPAI duties if you provide a general-purpose AI model (Arts. 53, 55).
- For high-risk AI systems that are also products with digital elements, meeting the CRA essential requirements can demonstrate the cybersecurity requirements of AI Act Art. 15 (CRA Art. 12).

## Roles

| Regime | Role | In short |
|---|---|---|
| AI Act | Provider | Develops an AI system or model, or has it developed, and places it on the market or puts it into service under its own name. Modifying or repurposing a system can make you a provider (Art. 25). |
| AI Act | Deployer | Uses an AI system under its authority in a professional context. |
| CRA | Manufacturer | Places a product with digital elements on the market under its own name. |
| GDPR | Controller / processor | Decides purposes and means of processing / processes on the controller's behalf (Art. 4(7)–(8)). |

Record the role per system, product and processing activity. A role under one regime does not determine the role under another.

## Indicative mapping

| Kit component | AI Act (indicative) | Contribution |
|---|---|---|
| `secure-dependencies` | Arts. 9, 15, 25 | Manage component, model and integration risks in the value chain. |
| `secrets-and-sensitive-data` | Arts. 10, 15(5) | Protect data, credentials and model assets; supports data governance. |
| `untrusted-content` | Arts. 9, 15(4)–(5) | Robustness against manipulation through hostile inputs. |
| `agent-permissions` | Arts. 9, 14, 15 | Restrict authority; human oversight and ability to stop the system. |
| `agent-threat-model` | Arts. 9, 15(5) | Identify and evaluate AI-specific threats (poisoning, evasion, confidentiality attacks, model flaws). |
| `ai-change-review` | Arts. 9, 11, 14, 15, 25 | Review changes, risks and shifts of responsibility. |
| `change-evidence` | Arts. 11, 12, 18, 19, 26; Annex IV | Traceability, logs and technical documentation. |
| `sbom-and-provenance` | Arts. 9, 11, 15, 25; Annex IV | Component, model and dataset identity and build origin. |
| `impact-on-people` | Arts. 5, 27 | Screen for practices that may be prohibited and record impact on people; whether Art. 27 applies (certain deployers of high-risk systems) is a human decision. |
| `human-oversight` | Arts. 14, 26 | Make oversight of high-risk systems workable: approval view, competence, authority, tested stop. |
| `agent-transparency` | Arts. 13, 50, 86 | Disclosure, marking of generated content, explanation of individual decisions. |
| `agent-privacy-and-memory` | GDPR Arts. 5, 25, 35 (no specific AI Act article mapped) | Data governance for agent memory and logs. |
| `accountability-and-redress` | Arts. 26, 86; GDPR Art. 22 | Named owner, traceability, human review and appeal for affected people. |
| `candidate-screening` | Annex III point 4(a); Arts. 5(1)(f), 6(3), 14, 25(1)(c), 26, 86 | Analysis records with reasons and empty decision fields for a use listed as high-risk. Classification, the organisation's role and its obligations are human and legal decisions ([guide](candidate-screening.md#english)). |
| `risk-assessment` | Art. 9 | Draft risk ratings and a risk register with empty acceptance fields. Not a risk management system within the meaning of Art. 9; whether Art. 9 applies is a human and legal decision ([guide](risk-management.md)). |
| `AGENTS.md` | Arts. 4, 9, 14, 15, 26 | Operating rules, oversight boundaries, AI literacy support. |

## Application dates

AI Act (as amended by Regulation (EU) 2026/1744, in force 27 July 2026):

- 2 February 2025: general provisions incl. Art. 4 (AI literacy) and prohibited practices. Since Regulation (EU) 2026/1744, Art. 4 requires providers and deployers to take measures that support AI literacy (see above).
- 2 August 2025: obligations for general-purpose AI models.
- 2 December 2027: high-risk obligations for Annex III systems.
- 2 August 2028: high-risk obligations for Annex I systems.
- The Omnibus defers the high-risk obligations; it does not postpone all AI Act duties.

CRA (Regulation (EU) 2024/2847):

- 11 September 2026: reporting obligations (Art. 14).
- 11 December 2027: main obligations.

## Limits of this mapping

- Dates and article numbers reflect the author's reading as of November 2026. Check them against the consolidated text in EUR-Lex before use.
- No legal review of a specific system was performed; the role descriptions are general. See the notice at the top of this page.
