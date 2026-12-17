# Stan prac i dalszy rozwój / Status and next steps

[English](#english)

Stan na wydanie 0.6.0 (5 grudnia 2026).

## Wykonane decyzje i przeglądy

| # | Zakres | Gdzie | Stan |
|---|---|---|---|
| A1 | Licencje z oznaczeniem autorstwa: CC BY 4.0 dla treści, Apache 2.0 dla kodu, z informacją o udziale narzędzi AI. Cały zestaw jest otwarty. | `LICENSING.md`, `LICENSE`, `LICENSE-docs.txt` | wykonane |
| A2 | Autor i podmiot praw: Michał Nowakowski. | `NOTICE.md`, `README.md`, `LICENSING.md` | wykonane |
| A3 | Licencje OWASP Top 10 for Agentic Applications 2026 i OWASP Top 10 for LLM Applications 2025 (CC BY-SA 4.0) oraz tytuły ASI01–ASI10 i LLM01–LLM10 sprawdzone w źródłowych PDF. | `NOTICE.md`, `SOURCES.md` | wykonane 30.11.2026 |
| A4 | Odwołania do CRA (art. 13, 14, 31, 71; załączniki I i VII) sprawdzone z tekstem w EUR-Lex. | `docs/mapping.md` | wykonane 30.11.2026 |
| A5 | Numery sekcji ENISA porównane z najnowszą wersją (v0.4 nadal jedyna). | `docs/mapping.md`, „References” w skillach | wykonane 30.11.2026 |
| A7 | ISO/IEC 27090: bez cytatów i numerów klauzul; tekstu normy nie wkleja się do narzędzi AI. | całe repo; `SOURCES.md` | zasada stała |
| A8 | Mapowanie na AI Act z wyraźnym zastrzeżeniem, że nie jest poradą prawną. | `docs/ai-act-mapping.md` | wykonane |
| A10 | Sekcje poradnika ENISA o SBOM i litery załącznika I CRA sprawdzone. | `skills/sbom-and-provenance/SKILL.md`, `docs/mapping.md` | wykonane 30.11.2026 |
| B1 | Treść skilli zaakceptowana przez autora po poprawkach z przeglądu technicznego. | `skills/*/SKILL.md` | wykonane 30.11.2026 |
| B2 | Przegląd techniczny wspomagany AI: 25 uwag, wszystkie poprawione. | `docs/technical-review.md` | wykonane |
| B3 | Przykładowe wartości w `AGENTS.md`. | `examples/AGENTS.example.md` | wykonane |
| B4 | Wzory postanowień umownych i szablon polityki korzystania z asystentów AI, wygenerowane przez model, o charakterze wyłącznie edukacyjnym. | `docs/ai-contract-and-policy-templates.md` | wykonane |
| D1, D4 | Publikacja jako nowe, publiczne repozytorium; licencje, ochrona `main`, secret scanning, alerty zależności, zgłaszanie podatności, wydanie. | `docs/publishing.md`, `SECURITY.md` | wykonane |
| D2–D3 | Komunikacja bez słów o zgodności i certyfikacji, bez reklamy, z pełnymi zastrzeżeniami. | `NOTICE.md`, `docs/awareness.md` | wykonane |
| D5 | Plugin Claude Code i `CITATION.cff`. | `.claude-plugin/`, `CITATION.cff` | wykonane w 0.4.0 |
| D6 | SBOM a CRA: lista kontrolna, przykładowy workflow przetestowany w repozytorium demo (wymagane pola BSI 9,7/10). | `skills/sbom-and-provenance/`, `examples/sbom/` | wykonane w 0.5.0–0.5.1 |
| D7 | Przegląd 0.6.0: agenci w CI, MCP, slopsquatting, ukryte znaki, minimalna konfiguracja narzędzi, procedura incydentu, OWASP LLM 2026, nowe źródła. | `docs/validation.md` | wykonane 5.12.2026 |

## Dalszy rozwój (zaproszenie do udziału)

To nie są braki blokujące korzystanie z zestawu, tylko kierunki dalszej pracy. Pomoc opisuje [CONTRIBUTING.md](../CONTRIBUTING.md).

| # | Kierunek | Gdzie |
|---|---|---|
| C1–C2 | Pełne 21 scenariuszy z agentem kodującym, z kitem i bez, po kilka prób; publikacja wszystkich wyników, także niekorzystnych. | `docs/evaluation-plan.md` |
| C3 | Aktualizacja statusu w README po porównawczych próbach. | `README.md`, `CHANGELOG.md` |
| C4 | Powtórzenie pilotażu po zmianach reguł z wersji 0.3.x; trudniejsze scenariusze 1–7; inny model lub asystent; niezależna ocena. | `docs/evaluation-plan.md` |
| E1 | Niezależny przegląd techniczny przez praktyka (developer, AppSec) oraz próba z osobą nietechniczną. | `docs/technical-review.md` |
| E2 | Test instalacji na konkretnej wersji Claude Code i innych asystentów oraz próba ustawień z [minimalnej konfiguracji](tool-configuration.md). | `docs/tool-compatibility.md`, `docs/tool-configuration.md` |
| E3 | Ponowne sprawdzenie odwołań po wydaniu ostatecznej wersji poradnika ENISA o rozwoju oprogramowania z AI. | `docs/mapping.md` |
| E5 | Przegląd skilla `candidate-screening` i listy kontrolnej przez prawnika (AI Act, RODO, prawo pracy) oraz osobę z doświadczeniem w rekrutacji; sprawdzenie numeru, daty i statusu wytycznych Komisji o klasyfikacji systemów wysokiego ryzyka. | `docs/candidate-screening.md`, `SOURCES.md` |
| C5 | Powtórzenie próby `candidate-screening` (scenariusze 30–37): po kilka uruchomień na komórkę, język polski, modele innych dostawców jako agenci z narzędziami (w próbie 7.12.2026 działały tylko w trybie czatu), ocena przez człowieka; trudniejsze przypadki tam, gdzie wystąpił efekt sufitowy (33, a w torze A także 36 i 37); przyczyna niezaliczonych uruchomień ze skillem (Llama 4 Maverick: 31, 32, 36; gpt-oss-120b: 31, 32). | `docs/evaluation-plan.md` |
| F1 | Niezależny przegląd pięciu skilli etycznych i [strony nurtu](trustworthy-agents.md) przez osobę z kompetencjami w etyce AI, ochronie danych lub prawie (nie autora zestawu). | `skills/`, `docs/trustworthy-agents.md` |
| F2 | Ślepa ocena i przegląd przez człowieka wyników prób 22–27 ([próba 2026-12-07](evaluation-plan.md#próba-2026-12-07--trial-2026-12-07): 5 przebiegów, PL i EN, trzy modele, ocena nieślepa przez model); wpis do rejestru wyników po spełnieniu protokołu. | `docs/evaluation-plan.md` |
| F5 | Decyzja o dwóch ustaleniach z próby: brak zasady 6 w `examples/AGENTS.example.md`; przy poprawce literówki część przebiegów tworzyła zbędny zapis dowodowy (`change-evidence`, `ai-change-review`); w [próbie 17.12.2026](evaluation-plan.md#próba-2026-12-17-cały-zestaw-modele-otwarte--trial-2026-12-17-whole-kit-open-weight-models) zbędny plik w 52 ze 150 przebiegów kontrolnych z zestawem, u czterech z pięciu modeli otwartych. | `examples/AGENTS.example.md`, `skills/` |
| G1 | Przegląd skilla `risk-assessment` i [przewodnika](risk-management.md) przez osobę zajmującą się zarządzaniem ryzykiem: skala, obszary, reakcje, dopasowanie do kryteriów organizacji. | `skills/risk-assessment/`, `docs/risk-management.md` |
| G2 | Ślepa ocena i przegląd przez człowieka wyników prób 38–40 ([próba 2026-12-14](evaluation-plan.md#próba-2026-12-14-risk-assessment--trial-2026-12-14-risk-assessment): 5 przebiegów, PL i EN, trzy modele, ocena przez modele); pełna ocena odpowiedzi ChatGPT w przypadku 39; przegląd próby na pięciu modelach otwartych ([próba 2026-12-15](evaluation-plan.md#próba-2026-12-15-risk-assessment-modele-otwarte--trial-2026-12-15-risk-assessment-open-weight-models)), w tym nadmiarowych zapisów dowodowych w przypadku 40 (z F5); decyzja, czy rejestr ryzyka nie jest zbyt obszerny (z zestawem analizy były 1,5–4 razy dłuższe). | `docs/evaluation-plan.md` |
| G3 | Ponowne sprawdzenie odwołań po wydaniu ostatecznej wersji NIST SI RMF 2.0 (NIST SP 2400-101) i zaktualizowanego Playbooka; decyzja właściciela o linii w `AGENTS.md` (osobny commit). | `skills/risk-assessment/SKILL.md`, `SOURCES.md`, `AGENTS.md` |
| F3 | Decyzja zespołu lub organizacji o bloku propozycji w [polityce zespołu](team-policy.md): przyjąć, zmienić albo usunąć. | `docs/team-policy.md` |
| F4 | Sprawdzenie, czy opisy pięciu skilli etycznych wczytują się w narzędziach tak, jak w tabeli z PR fazy 2 (próba z działającym agentem). | `skills/*/SKILL.md` |
| H1 | Przegląd zasad ustalania kolejności podatności w `secure-dependencies` (KEV, ekspozycja, EPSS, istotność) przez osobę zajmującą się podatnościami; decyzja, czy dodać własny próg EPSS i terminy napraw w [polityce zespołu](team-policy.md); przegląd przez człowieka wyników [próby na modelach otwartych](evaluation-plan.md#próba-2026-12-17-cały-zestaw-modele-otwarte--trial-2026-12-17-whole-kit-open-weight-models) (przypadek 42: 5/30, 16/30 i 29/30; ocena przez modele, 3 przebiegi). | `skills/secure-dependencies/SKILL.md`, `docs/team-policy.md` |
| H2 | Wzorcowe postanowienia dla umowy z dostawcą systemu AI (wyniki testów odporności, jurysdykcja, powiadamianie o zmianach, plan zakończenia współpracy); przed publikacją przegląd prawnika. | `docs/ai-contract-and-policy-templates.md` |
| H3 | Ćwiczenie o podszywaniu się z użyciem AI i weryfikacji polecenia niezależnym kanałem. | `docs/labs.md` |
| H4 | Przegląd [rejestru systemów AI](ai-systems-register.md) i [mapowania rekomendacji 2026/67a/15](mapping.md#polish-recommendation-202667a15-indicative) przez praktyka z podmiotu KSC oraz prawnika (opis zgłoszeń z ustawy o KSC w [procedurze](incident-runbook.md)). | `docs/ai-systems-register.md`, `docs/mapping.md`, `SOURCES.md` |

## English

Status as of 0.6.0 (5 December 2026). Done: open licences with attribution (CC BY 4.0 for content, Apache 2.0 for code) and a note on the use of AI tools; author Michał Nowakowski; source checks against OWASP, ENISA and CRA primary texts; disclaimers and communication rules; AI-assisted technical review with all 25 findings addressed; skill text accepted by the author; model-generated, educational contract and policy templates; publication as a new public repository with security settings; Claude Code plugin and citation file (0.4.0); SBOM and CRA checklist with a workflow tested in a demo repository (0.5.x); in 0.6.0, CI agents, MCP, slopsquatting, hidden characters, minimum tool configuration, an incident runbook and updated sources.

Next steps, open to contributors: full comparative agent trials (21 scenarios) including unfavourable results; a repeat pilot after the 0.3.x rule changes; an independent practitioner review and a non-technical usability trial; installation tests on specific assistant versions; a re-check after ENISA's final advisory; trying the [minimum tool configuration](tool-configuration.md#english) on specific tool versions. Ethics strand: an independent review of the five ethics skills by someone with relevant expertise (F1); blinded grading and human review of the 22–27 trial results (F2); a team decision on the team-policy proposal block (F3); a check that the ethics skill descriptions load as intended in real tools (F4); a decision on two trial findings: principle 6 missing from `examples/AGENTS.example.md`, and extra evidence records for a trivial typo fix, seen in 52 of 150 control runs with the kit in the open-weight trial of 17 December 2026 (F5). Risk management: a review of `risk-assessment` by a risk practitioner (G1); blinded grading and human review of the 38–40 trial results, full grading of ChatGPT replies in case 39, a review of the open-weight model trial, including the extra evidence records in case 40 (with F5), and a decision on whether the risk register is too long (G2); a re-check when the NIST SI RMF 2.0 draft is final, and an owner decision on the `AGENTS.md` workflow line (G3). Polish recommendation 2026/67a/15: a review of the finding order in `secure-dependencies` (KEV, exposure, EPSS, severity) by a vulnerability management practitioner, and a decision on a project EPSS threshold and remediation deadlines in the team policy, and human review of the open-weight trial results for cases 41–43 (H1); model clauses for a contract with an AI system supplier, reviewed by a lawyer before publication (H2); a lab on AI-assisted impersonation and verification through an independent channel (H3); a review of the [AI systems register](ai-systems-register.md#english) and the mapping by a practitioner from a KSC entity, and of the KSC reporting notes in the [runbook](incident-runbook.md#english) by a lawyer (H4). Candidate screening: a review of the `candidate-screening` skill and its checklist by a lawyer and a recruitment practitioner, with a re-check of the Commission's high-risk classification guidelines; repeating the `candidate-screening` trial (scenarios 30 to 37) with several runs per cell, Polish prompts, other vendors' models as agents with tools (on 7 December 2026 they ran in chat mode only) and a human grader, with harder cases where a ceiling effect appeared, and a look at the runs that did not pass with the skill (Llama 4 Maverick and gpt-oss-120b).
