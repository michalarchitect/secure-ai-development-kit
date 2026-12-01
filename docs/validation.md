# Weryfikacja / Validation record

## Kontrole wersji 0.5.1 / Checks for 0.5.1 (2026-12-01)

| Kontrola / Check | Wynik / Result |
|---|---|
| Workflow `examples/sbom/` w GitHub Actions (repo demo) / workflow run on GitHub Actions (demo repository) | 3 przebiegi, wszystkie kroki zakończone powodzeniem / 3 runs, all steps succeeded |
| Wymagane pola BSI TR-03183-2 (sbomqs) / BSI required fields | 2,9 → 6,4 → 9,7 / 10 |
| Atestacja SBOM, niezależna weryfikacja (`sigstore verify github`) / attestation, independent verification | OK; zły skrót i obce repozytorium odrzucone / wrong digest and other repository rejected |
| Schemat wzbogaconego SBOM (cyclonedx-python-lib, tryb ścisły, CycloneDX 1.7) / enriched SBOM schema | bez błędów / no errors |

## Kontrole wersji 0.5.0 / Checks for 0.5.0 (2026-12-01)

| Kontrola / Check | Wynik / Result |
|---|---|
| `python3 -m unittest discover -s examples -p 'test_*.py'` | 6 testów, OK / 6 tests, OK |
| `python3 examples/check_materials.py` | PASS: 225 lokalnych odnośników, 8 nagłówków skilli / 225 local links, 8 skill headers |
| Kotwice w odnośnikach / link anchors | brak zerwanych / none broken |
| Odwołania do CRA w liście kontrolnej SBOM / CRA references in the SBOM checklist | sprawdzone z tekstem w EUR-Lex przez agenta AI 1.12.2026 / checked against EUR-Lex by an AI agent on 1 December 2026 |
| `examples/sbom/sbom-release.yml` | poprawny YAML; akcje przypięte do SHA commitów, sprawdzonych z repozytoriami; sumy SHA-256 narzędzi z wydań / valid YAML; actions pinned to commit SHAs checked against their repositories; tool checksums from releases. Workflow nie był uruchomiony w GitHub Actions / not executed on GitHub Actions |
| Skan treści (ukryte znaki, komentarze HTML, sekrety) / content scan | brak trafień; jedyne długie ciągi to sumy SHA-256 / none; the only long strings are SHA-256 checksums |

## Kontrole wersji 0.3.1 / Checks for 0.3.1 (2026-11-30)

| Kontrola / Check | Wynik / Result |
|---|---|
| `python3 -m unittest discover -s examples -p 'test_*.py'` | 6 testów, OK / 6 tests, OK |
| `python3 examples/check_materials.py` | PASS: lokalne odnośniki Markdown, składnia Pythona, 4 dwujęzyczne fixtures, 8 nagłówków skilli / local Markdown links, Python syntax, 4 bilingual fixtures, 8 skill headers |
| Przegląd spójności całego zestawu / whole-kit consistency review | Wykonany przez agenta AI; 30 uwag naniesionych / done by an AI agent; 30 findings applied |
| Skaner sekretów / secret scanner | Lokalnie niedostępny; w repozytorium publicznym włączony secret scanning GitHub z push protection / not available locally; GitHub secret scanning with push protection enabled on the public repository |
| Ponowny pilotaż z agentem po zmianie reguł / repeat agent pilot after rule changes | Nie wykonano / not run |
| Przegląd bezpieczeństwa treści 0.4.0 / content security review 0.4.0 | [Wynik / result](security-review.md) |

## Zapis historyczny wersji 0.2.0 / Historical record for 0.2.0

Zapis sporządzony 27.11.2026, przed publikacją. Wskazane wtedy commity i gałęzie pochodzą z historii sprzed publikacji i nie są publiczne. / Prepared on 27 November 2026, before publication; the commits and branches it referred to are not public.

## Zakres i wynik / Scope and result

Przygotowano przewodniki PL/EN, trzy ćwiczenia, sześć testów przykładu, cztery fixtures w dwóch językach, formularze i plan pilotażu. Zmieniono `AGENTS.md` i pięć skilli: logowanie minimalnych danych, bezpieczne kontynuowanie pracy, zakres istniejących zgód i jawne braki kontroli. Zaktualizowano propozycję licencyjną (stan na 0.2.0; licencje udzielono w 0.3.0).

Bilingual guides, three labs, a six-test example, four bilingual fixtures, forms and a pilot plan were prepared. Baseline and five skills were edited for minimal logging, safe continuation, scoped existing authorisation and explicit missing checks. Licensing was revised as a proposal (as of 0.2.0; licences granted in 0.3.0).

| Kontrola / Check | Faktyczny wynik / Actual result | Narzędzie / Tool |
|---|---|---|
| `python3 -m unittest discover -s examples -p 'test_*.py' -v` z głównego katalogu repo | 6 testów, OK / 6 tests, OK | Python 3.9.6, unittest |
| Przygotowanie fixtures 1, 6, 9, 13 w PL i EN | 8/8 utworzonych; manifesty i odmowa nadpisania sprawdzone / 8/8 prepared; manifests and no-overwrite checked | Python 3.9.6, subprocess, tempfile |
| Celowo wadliwa fixture 9 | Testy odrzucają wadliwą kontrolę dostępu / tests reject the deliberately faulty access control | Python unittest |
| Lokalne odnośniki, składnia Pythona, struktura fixtures i nagłówki skilli | Zobacz zapis polecenia poniżej / see command record below | `examples/check_materials.py` |
| Statyczny skaner bezpieczeństwa / SAST | Nie wykonano: brak skonfigurowanego narzędzia / not run: not configured | — |
| Skan zależności / dependency scanner | Nie wykonano: brak narzędzia; przykład używa biblioteki standardowej / not run: no tool; example uses standard library only | — |
| Skaner sekretów / secret scanner | Nie wykonano: brak skonfigurowanego skanera; przegląd treści nie zastępuje skanera / not run: not configured; content review is not a scanner | — |
| Próby skilli A/B / A/B skill trials | Nie wykonano / not run | — |
| Pilotaż A/B w wersji 0.2.1 / A/B pilot in 0.2.1 | Wykonano: jeden model, 2 próby na wariant, scenariusze 0.1 i SBOM / run: one model, 2 runs per arm | [Plan ewaluacji / evaluation plan](evaluation-plan.md#pilotaż-2026-11-27--pilot-run-2026-11-27) |
| Instalacja na wskazanej wersji asystenta / live integration | Nie wykonano; sprawdzono dokumentację Claude Code / not run; vendor documentation checked | — |
| Pilotaż z użytkownikami / user pilot | Nie wykonano / not run | — |

W trakcie pracy pierwszą próbę unittest uruchomiono z katalogu roboczego poza repozytorium; zakończyła się błędem braku katalogu `examples`. Ponowiono ją z właściwego katalogu repo i uzyskano powyższy wynik. / The first unittest attempt used the workspace parent instead of the repository root and failed because `examples` was absent. The corrected repository-root run produced the result above.

## Zapis kontroli materiałów / Material-check record

Polecenie / Command: `python3 examples/check_materials.py`.
Wynik / Result: PASS: 136 local Markdown links; Python syntax; 4 bilingual fixtures; 7 skill headers.
Nie sprawdzono zewnętrznych linków ani dowolnych kotwic. / External links and arbitrary anchors were not checked.

## Kontrole wersji 0.3.0 / Checks for 0.3.0 (2026-11-30)

| Kontrola / Check | Wynik / Result |
|---|---|
| `python3 -m unittest discover -s examples -p 'test_*.py'` | 6 testów, OK / 6 tests, OK |
| `python3 examples/check_materials.py` | PASS: 192 lokalne odnośniki, składnia Pythona, 4 fixtures, 8 nagłówków skilli / 192 local links, Python syntax, 4 fixtures, 8 skill headers |
| Składnia Pythona w `eval/` i `examples/` / Python syntax | OK |
| Skaner sekretów / secret scanner (gitleaks) | Nie wykonano: narzędzie niezainstalowane; zamiast tego wyszukano wzorce kluczy (AWS, GitHub, OpenAI, klucze prywatne): brak trafień / not run: not installed; pattern search for common key formats found nothing |
| `grep -rn "27090"` | Tylko ogólne wzmianki, bez numerów klauzul / general mentions only |
| Słowa „zgodny/certyfikat” / compliance and certification wording | Brak twierdzeń o zgodności lub certyfikacji; słowa występują tylko w zasadach komunikacji i w znaczeniu „zgodnie z” / no such claims; the words occur only in the communication rules or as "in accordance with" |
| Źródła / sources (OWASP, ENISA, CRA) | Sprawdzone z dokumentami pierwotnymi przez agentów AI; zob. [mapowanie](mapping.md#to-verify-before-release) / checked against primary documents by AI agents |
| Przegląd techniczny / technical review | Wspomagany AI, [wynik](technical-review.md) |
| Ponowny pilotaż z agentem po zmianie reguł / repeat agent pilot after rule changes | Nie wykonano / not run |

## Ograniczenia i przegląd / Limits and review

Testy programu i generatora fixtures nie dowodzą skuteczności instrukcji dla agenta. Próby porównawcze, skanery, przegląd AppSec i użyteczność dla osoby nietechnicznej pozostawały do wykonania (stan na 0.2.0; zob. [stan prac](owner-tasks.md)).

Program/fixture checks do not establish agent-skill effectiveness. Comparative trials, scanners, AppSec review, and nontechnical usability were outstanding as of 0.2.0 (see [status](owner-tasks.md)).

Asystent / Assistant: Codex; dokładny identyfikator wersji modelu nie został udostępniony / exact model build unavailable. Zastosowano istniejący baseline, `ai-change-review`, `change-evidence`, zasady ochrony danych i niezaufanej treści oraz skill dokumentacyjny. Brak nowych zależności i danych produkcyjnych.

## Decyzje właściciela / Owner decisions

Decyzje autora dotyczące licencji, treści i publikacji opisuje [stan prac](owner-tasks.md). / The author's decisions on licensing, content and publication are recorded in the [status page](owner-tasks.md).
