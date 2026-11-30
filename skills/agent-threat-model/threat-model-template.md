# AI system threat model

**Status: DRAFT – requires review by `<security role>`**

System: `<name>`  Version: `<x>`  Date: `<YYYY-MM-DD>`  Author: `<human>`  Drafted with: `<assistant, model>`

## 1. System description

Purpose and users:

| AI component | Model (own / fine-tuned / third-party) | Provider | Runs where | Our role (provider / deployer) |
|---|---|---|---|---|

## 2. Assets

| Asset | Location | Owner | Sensitivity |
|---|---|---|---|

## 3. Data flows and trust boundaries

| # | From | To | Content | Crosses trust boundary? | Untrusted content? |
|---|---|---|---|---|---|

## 4. Capabilities

Link to permission matrix:

## 5. Threats

Impact: C = confidentiality, I = integrity, A = availability, P = people.

| Threat family | Public anchor | Applies? | Attack path | Impact (C/I/A/P) | Controls in place (where implemented) | Planned controls | Decision (mitigated / accepted by / open) |
|---|---|---|---|---|---|---|---|
| Goal manipulation / instruction injection (direct and indirect) | ASI01; LLM01 | | | | | | |
| Tool misuse / unsafe execution | ASI02, ASI05; LLM05, LLM06 | | | | | | |
| Identity and privilege abuse | ASI03; LLM06 | | | | | | |
| Supply chain (components, models, data, tools, skills) | ASI04; LLM03 | | | | | | |
| Poisoning of data, models or memory | AI Act 15(5); ASI06; LLM04; NIST | | | | | | |
| Adversarial inputs / evasion | AI Act 15(5); NIST | | | | | | |
| Confidentiality attacks / sensitive information exposure | AI Act 15(5); LLM02, LLM07; NIST | | | | | | |
| Retrieval, embedding and context manipulation | ASI06; LLM08 | | | | | | |
| Insecure inter-agent communication | ASI07 | | | | | | |
| Cascading failures / resource exhaustion | ASI08; LLM10 | | | | | | |
| Human over-trust / oversight manipulation | ASI09; LLM09 | | | | | | |
| Unauthorised autonomy / rogue agent | ASI10; LLM06 | | | | | | |
| Model flaws / unreliable behaviour | AI Act 15(5); LLM09 | | | | | | |

Anchors: AI Act = Regulation (EU) 2024/1689; ASI = OWASP Top 10 for Agentic Applications 2026; LLM = OWASP Top 10 for LLM Applications 2025; NIST = NIST AI 100-2 E2025.

## 6. Mitigation interactions

| Mitigation | Side effect or interaction | How it is re-validated over time |
|---|---|---|

## 7. Monitoring and response

Logged:

Alerts:

Responder:

Rollback / disable procedure:

## 8. Lifecycle

Model update process:

Does operational data feed retraining? If yes, controls:

Provider change process:

## 9. Residual risk

| Item | Owner | Due |
|---|---|---|

## 10. Review

| Reviewer role | Name | Decision | Date |
|---|---|---|---|
