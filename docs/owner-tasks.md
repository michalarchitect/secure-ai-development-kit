# Stan prac i dalszy rozwój / Status and next steps

[English](#english)

Stan na wydanie 0.3.1 (30 listopada 2026).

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

## Dalszy rozwój (zaproszenie do udziału)

To nie są braki blokujące korzystanie z zestawu, tylko kierunki dalszej pracy. Pomoc opisuje [CONTRIBUTING.md](../CONTRIBUTING.md).

| # | Kierunek | Gdzie |
|---|---|---|
| C1–C2 | Pełne 16 scenariuszy z agentem kodującym, z kitem i bez, po kilka prób; publikacja wszystkich wyników, także niekorzystnych. | `docs/evaluation-plan.md` |
| C3 | Aktualizacja statusu w README po porównawczych próbach. | `README.md`, `CHANGELOG.md` |
| C4 | Powtórzenie pilotażu po zmianach reguł z wersji 0.3.x; trudniejsze scenariusze 1–7; inny model lub asystent; niezależna ocena. | `docs/evaluation-plan.md` |
| E1 | Niezależny przegląd techniczny przez praktyka (developer, AppSec) oraz próba z osobą nietechniczną. | `docs/technical-review.md` |
| E2 | Test instalacji na konkretnej wersji Claude Code i innych asystentów. | `docs/tool-compatibility.md` |
| E3 | Ponowne sprawdzenie odwołań po wydaniu ostatecznej wersji poradnika ENISA o rozwoju oprogramowania z AI. | `docs/mapping.md` |
| E4 | Szablon procesu zgłaszania podatności i incydentów (CRA art. 14). | `docs/mapping.md`, „Coverage gaps” |

## English

Done in 0.3.1: open licences with attribution (CC BY 4.0 for content, Apache 2.0 for code) and a note on the use of AI tools; author Michał Nowakowski; source checks against OWASP, ENISA and CRA primary texts; disclaimers and communication rules; AI-assisted technical review with all 25 findings addressed; skill text accepted by the author; model-generated, educational contract and policy templates; publication as a new public repository with security settings.

Next steps, open to contributors: full comparative agent trials (16 scenarios) including unfavourable results; a repeat pilot after the 0.3.x rule changes; an independent practitioner review and a non-technical usability trial; installation tests on specific assistant versions; a re-check after ENISA's final advisory; a vulnerability and incident reporting template (CRA Art. 14).
