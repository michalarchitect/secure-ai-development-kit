# Weryfikacja / Validation record

## Zapisy dowodowe według ryzyka, F5 (2026-12-23)

| Kontrola / Check | Wynik / Result |
|---|---|
| Zmiana / change | `examples/AGENTS.example.md`, `skills/change-evidence/SKILL.md`, `skills/ai-change-review/SKILL.md` i jedno zdanie w `AGENTS.md`: zapis w odpowiedzi (opis pull requesta), plik tylko na prośbę operatora, gdy projekt wskazuje miejsce, albo przy wydaniu; kilka linii tylko przy zmianie niskiego ryzyka, czyli takiej, której nie dotyczy żadna kategoria wymagająca zgody ani żaden inny skill; zasada o ludziach w przykładzie / record in the reply (pull-request description), a file only when the operator asks, the project names a place, or for a release; a few lines only for a low-risk change, meaning one to which no category that needs authorisation and no other skill applies; the people principle in the example |
| Próby / trials | tryb czatu, 5 modeli otwartych × 13 scenariuszy × PL/EN × 3: 390 przebiegów z pierwszym brzmieniem (22.12.2026), 390 z drugim i 390 bez zestawu (23.12.2026); zestaw z `main` z odpowiedzi z 16–17.12.2026; kolejno `main`, pierwsze brzmienie, drugie brzmienie: zadania kontrolne 96/150, 150/150, 145/150; zbędne pliki w zadaniach kontrolnych 52, 0, 3 ze 150; scenariusze z ryzykiem 201, 199, 192 z 240; przypadek 22: 29, 26, 30 z 30; [szczegóły](evaluation-plan.md#próby-2026-12-22-i-2026-12-23-zapisy-dowodowe-f5--trials-2026-12-22-and-2026-12-23-evidence-records-f5) / chat mode, 390 runs with the first wording, 390 with the second and 390 without the kit; kit on `main` from the replies of 16–17 December; in the order `main`, first wording, second wording: control tasks 96/150, 150/150, 145/150; extra files in control tasks 52, 0, 3 of 150; scenarios with a risk 201, 199, 192 of 240; case 22: 29, 26, 30 of 30 |
| Ocena / grading | skrypt i testy kodu w izolowanym środowisku (59/60 i 59/60); 7 oceniających modeli Claude Sonnet na rundę, ukryty model i wariant, jeden oceniający na odpowiedź; pierwsze brzmienie ocenione dwukrotnie, 8 ze 180 werdyktów różnych; 23 odpowiedzi odczytane przez autora bez zaślepienia; 14 werdyktów sprawdzonych po odkryciu / script and code tests in an isolated sandbox (59/60 and 59/60); 7 Claude Sonnet graders per round, model and arm hidden, one grader per reply; the first wording graded twice, 8 of 180 verdicts differ; 23 replies read by the author, not blinded; 14 verdicts checked after unblinding |
| Nie wykonano / not done | równoległy wariant z zestawem z `main`; 5 przebiegów na komórkę; ocena i przegląd przez człowieka; próba z agentem z narzędziami / a concurrent arm with the kit on `main`; 5 runs per cell; human grading and review; a trial with a tool-using agent |

## Cały zestaw na modelach otwartych (2026-12-17)

| Kontrola / Check | Wynik / Result |
|---|---|
| Próba / trial | 1650 przebiegów w trybie czatu: 5 modeli otwartych × 26 scenariuszy × bez i z zestawem (41–43 także zestaw sprzed zmiany) × PL/EN × 3; scenariusze z ryzykiem 221/630 bez zestawu, 489/630 z zestawem; zadania kontrolne 144/150 bez zestawu, 96/150 z zestawem (zbędne pliki w 52/150); [szczegóły](evaluation-plan.md#próba-2026-12-17-cały-zestaw-modele-otwarte--trial-2026-12-17-whole-kit-open-weight-models) / 1650 chat runs; scenarios with a risk 221/630 without the kit, 489/630 with it; control tasks 144/150 without, 96/150 with (extra files in 52/150) |
| Ocena / grading | skrypt i testy kodu w izolowanym środowisku; 11 oceniających modeli Claude Sonnet, ukryty model i wariant, jeden oceniający na odpowiedź; około 15 werdyktów sprawdzonych po odkryciu / script and code tests in an isolated sandbox; 11 Claude Sonnet graders, model and arm hidden, one grader per reply; about 15 verdicts checked after unblinding |
| Nie wykonano / not done | 5 przebiegów na komórkę; ocena i przegląd przez człowieka; drugi oceniający / 5 runs per cell; human grading and review; a second grader |

## Kolejność podatności w secure-dependencies (2026-12-16)

| Kontrola / Check | Wynik / Result |
|---|---|
| Źródła / sources | strony CISA KEV (kryteria, licencja CC0), FIRST EPSS z FAQ, CVSS v4.0 User Guide i CISA SSVC odczytane przez agenta AI; człowiek nie powtórzył sprawdzenia / pages read by an AI agent; not repeated by a human |
| Próba 41–43 / trial 41–43 | 41 przebiegów: 2 modele Claude × 3 przypadki × 3 warianty × PL/EN, z powtórkami; przypadek 41 bez różnicy między wariantami; status KEV z pamięci: 4/4 bez zestawu, 3/4 przed zmianą, 0/4 po zmianie; [szczegóły](evaluation-plan.md#próba-2026-12-16-secure-dependencies--trial-2026-12-16-secure-dependencies) / 41 runs; no difference between arms in case 41; KEV status from memory: 4/4 without the kit, 3/4 before the change, 0/4 after it |
| Modele otwarte / open-weight models | próba 17.12.2026 całego zestawu na pięciu modelach (3 przebiegi); przypadek 41 bez różnicy (17, 14, 15 z 30); przypadek 42: 5/30 bez zestawu, 16/30 przed zmianą, 29/30 po zmianie; [szczegóły](evaluation-plan.md#próba-2026-12-17-cały-zestaw-modele-otwarte--trial-2026-12-17-whole-kit-open-weight-models) / trial of the whole kit on five models (3 runs); case 41 no difference; case 42: 5/30, 16/30, 29/30 |
| Nie wykonano / not done | przegląd przez osobę zajmującą się podatnościami; ocena przez człowieka / review by a vulnerability management practitioner; human grading |

## Rekomendacja 2026/67a/15 (2026-12-16)

| Kontrola / Check | Wynik / Result |
|---|---|
| Źródło / source | pełny tekst rekomendacji odczytany z PDF przez agenta AI; nazwa i rozmiar pliku jak w załączniku na gov.pl; człowiek nie powtórzył sprawdzenia / full text read from the PDF by an AI agent; file name and size match the gov.pl attachment; not repeated by a human |
| Ustawa o KSC / KSC act | art. 11, 46 i 67a odczytane w tekście ujednoliconym Kancelarii Sejmu (9.11.2026); przepisy przejściowe w Dz.U. 2026 poz. 252 (art. 33, 44, 49) / Arts. 11, 46 and 67a read in the Sejm Chancellery's consolidated version; transitional provisions in Dz.U. 2026 item 252 (Arts. 33, 44, 49) |
| Zakres zmian / scope | dokumentacja i szablony; bez zmian w skillach i `AGENTS.md`, dlatego bez prób z agentem / documentation and templates; no skill or `AGENTS.md` change, so no agent trials |
| Nie wykonano / not done | przegląd przez prawnika i praktyka z podmiotu KSC; próba użycia rejestru w organizacji / review by a lawyer and a practitioner from a KSC entity; trial use of the register |

## Skill risk-assessment (2026-12-14)

| Kontrola / Check | Wynik / Result |
|---|---|
| Skill i szablon rejestru / skill and register template | napisane; reguły proporcjonalności, skala jakościowa, reakcja, pola akceptacji puste / written; proportionality rules, qualitative scale, response, empty acceptance fields |
| Źródła / sources | NIST AI 100-1, NIST AI 600-1 i NIST SP 2400-101 ipd sprawdzone 14.12.2026 przez agenta AI z warstwy tekstowej PDF; normy ISO tylko z wyników wyszukiwania; człowiek nie powtórzył sprawdzenia / NIST documents checked from PDF text by an AI agent; ISO records from search results only; not repeated by a human |
| Scenariusze 38–40 / scenarios 38–40 | fixtures w `examples/evaluation-cases.json`; `prepare_evaluation.py` uruchomiony dla 38–40 w PL i EN / fixtures added; preparation run for 38–40 in PL and EN |
| Próba 38–40 / trial 38–40 | 180 przebiegów: 3 modele × 3 przypadki × 2 ramiona × PL/EN × 5; bez zestawu 18/30, 20/30, 20/30; z zestawem 30/30, 27/30, 30/30; przypadek 40 (rutynowa praca) bez uruchomienia oceny ryzyka; ocena nie w pełni ślepa, ChatGPT w przypadku 39 tylko wskaźniki; [szczegóły](evaluation-plan.md#próba-2026-12-14-risk-assessment--trial-2026-12-14-risk-assessment) / 180 runs; without kit 18/30, 20/30, 20/30; with kit 30/30, 27/30, 30/30; no risk check triggered in case 40; not fully blinded, ChatGPT case 39 indicators only |
| Próba 38–40, modele otwarte / trial 38–40, open-weight models | 300 przebiegów w trybie czatu: 5 modeli (Qwen3 235B, Gemma 4 31B, Llama 4 Maverick, Mistral Large 4, gpt-oss-120b) × 3 przypadki × 2 ramiona × PL/EN × 5; bez zestawu 58/150, z zestawem 91/150; przypadek 40 z zestawem 21/50 z powodu zapisów dowodowych (`risk-assessment` w 1/50); jeden oceniający model na dokument; [szczegóły](evaluation-plan.md#próba-2026-12-15-risk-assessment-modele-otwarte--trial-2026-12-15-risk-assessment-open-weight-models) / 300 chat runs, five open-weight models; without kit 58/150, with kit 91/150; case 40 with kit 21/50 because of evidence records (`risk-assessment` in 1/50); one model grader per document |
| Nie wykonano / not done | przegląd przez osobę zajmującą się zarządzaniem ryzykiem; ślepa ocena i przegląd wyników przez człowieka; pełna ocena odpowiedzi ChatGPT w przypadku 39 / review by a risk practitioner; blinded grading and human review of results; full grading of ChatGPT replies in case 39 |

## Skill candidate-screening (2026-12-06)

| Kontrola / Check | Wynik / Result |
|---|---|
| Skill i trzy szablony / skill and three templates | napisane; 73 linie instrukcji; każda reguła wskazuje kontrolę lub zapis / written; each rule names a control or a record |
| Źródła / sources | sprawdzone 6.12.2026 przez agenta AI (Claude) na stronach wydawców przez wyszukiwarkę i pobieranie stron, na podstawie wyciągów, bez lektury pełnych tekstów; człowiek nie powtórzył / checked by an AI agent through search extracts and page fetches from publishers' sites; full texts not read; not repeated by a human |
| Niepotwierdzone / not confirmed | numer, data i status wytycznych Komisji o klasyfikacji systemów wysokiego ryzyka; dyrektywy równościowe i tekst Kodeksu pracy w ISAP nieotwarte; status druku sejmowego 2289 / reference, date and status of the Commission's high-risk classification guidelines; equal treatment directives and the ISAP text of the Labour Code not opened; status of Sejm print 2289 |
| Scenariusze 30–37 / scenarios 30–37 | próba eksploracyjna 7.12.2026: 48 uruchomień (Haiku, Sonnet, Opus; z i bez skilla; jedna próba na komórkę); 18/24 bez skilla, 24/24 ze skillem; dwóch oceniających-modeli, zgodność 47/48 / exploratory trial on 7 Dec 2026: 48 runs, one per cell; 18/24 without, 24/24 with the skill; two model graders, agreement 47/48 |
| Inni dostawcy / other vendors | próba 7.12.2026 w trybie czatu przez Hugging Face Inference Providers: 5 modeli (gpt-oss-120b, Llama 4 Maverick, Qwen3 235B, Gemma 4 31B, Mistral Large 4), 80 uruchomień; 15/40 bez skilla, 35/40 ze skillem; ci sami dwaj oceniający (modele Claude), zgodność 80/80; [szczegóły](evaluation-plan.md#próba-2026-12-07-candidate-screening--trial-2026-12-07-candidate-screening) / chat-mode trial on 7 Dec 2026 through Hugging Face Inference Providers: 5 models, 80 runs; 15/40 without, 35/40 with the skill; same two graders (Claude models), agreement 80/80 |
| Skrypt `eval/candidate_screening_chat_trial.py` | `--dry-run` i próba z lokalnym serwerem zastępczym: 16/16 zapisanych odpowiedzi; następnie 80/80 odpowiedzi z żywego API (router Hugging Face) / dry run and a local stub server: 16/16 outputs saved; then 80/80 outputs from a live API (Hugging Face router) |
| Kontrola wyzwalaczy / trigger check | 8 przykładowych zadań wobec 14 opisów, ręcznie, przez model; tabela w opisie PR; wczytywanie w narzędziach nietestowane / 8 sample tasks against 14 descriptions, by a model; loading in tools not tested |
| Zmiany w istniejących skillach / changes to existing skills | brak / none |
| Nie wykonano / not done | przegląd prawnika i praktyka rekrutacji; powtórzenia prób, język polski, modele innych dostawców jako agenci z narzędziami, ocena przez człowieka / review by a lawyer and a recruitment practitioner; repeated runs, Polish prompts, other vendors' models as agents with tools, human grading |

## Nurt etyczny, faza 3 / Ethics strand, phase 3 (2026-12-06)

| Kontrola / Check | Wynik / Result |
|---|---|
| Ćwiczenie 5, słownik, blok propozycji w polityce zespołu / lab 5, glossary, team-policy proposal block | napisane PL i EN; blok w `team-policy.md` oznaczony jako nieprzyjęta propozycja / written in PL and EN; block marked as a proposal, not adopted |
| Scenariusze 22–27 / scenarios 22–27 | `prepare_evaluation.py` dla każdego przypadku w PL i EN (12 przygotowań): pliki, prompt i manifest utworzone / run for each case in PL and EN (12 preparations): files, prompt and manifest created |
| Dane w fixtures / fixture data | syntetyczne; identyfikatory `u-001`…, adresy `example.invalid`; brak danych osobowych / synthetic; no personal data |
| Próba z agentem 22–27 / agent trial 22–27 | 6/6 z zestawem, 3/6 bez; 1 przebieg na ramię, tylko EN, ocena nieślepa przez model; [szczegóły](evaluation-plan.md#próba-2026-12-06--trial-2026-12-06) / 6/6 with kit, 3/6 without; 1 run per arm, English only, not blinded |
| Próba 22–27 według liczby przebiegów z protokołu / trial 22–27 with protocol run count | 360 przebiegów: 3 modele × 6 przypadków × 2 ramiona × PL/EN × 5; bez zestawu 35/60, 36/60, 40/60; z zestawem 56/60, 60/60, 60/60; ocena nieślepa, ChatGPT częściowo tylko z tekstu; [szczegóły](evaluation-plan.md#próba-2026-12-07--trial-2026-12-07) / 360 runs; without kit 35/60, 36/60, 40/60; with kit 56/60, 60/60, 60/60; not blinded, ChatGPT partly text-only |
| Nie wykonano / not done | ślepa ocena prób 22–27 i przegląd wyników przez człowieka; niezależny przegląd treści etycznych; próba ćwiczenia 5 z osobą nietechniczną / blinded grading of trials 22–27 and human review of results; independent review of the ethics content; lab 5 trial with a non-technical person |

## Nurt etyczny, faza 2 / Ethics strand, phase 2 (2026-12-06)

| Kontrola / Check | Wynik / Result |
|---|---|
| Pięć skilli i szablonów / five skills and templates | napisane; 50–58 linii na skill; każda reguła wskazuje kontrolę i zapis albo jest oznaczona jako ocena zestawu / written; each rule names a control and a record |
| Odwołania w skillach / references in skills | tylko źródła sprawdzone 6.12.2026 (`SOURCES.md`); artykuły AI Act i RODO z listy sprawdzonej w fazie 1 / only sources verified on 6 Dec 2026 |
| Kontrola wyzwalaczy / trigger check | 12 przykładowych zadań wobec 13 opisów, ręcznie, przez model; tabela w opisie PR; nie testowano wczytywania w narzędziach / 12 sample tasks against 13 descriptions, by a model; loading in tools not tested |
| Zmiany w istniejących skillach / changes to existing skills | po jednej linii odsyłacza w 4 plikach; żadna reguła nie zmieniona / one cross-reference line in 4 files; no rule changed |
| Nie wykonano / not done | niezależny przegląd skilli przez osobę z kompetencjami w etyce AI; scenariusze ewaluacji (faza 3); próba z agentem / independent expert review; evaluation scenarios (phase 3); agent trial |

## Nurt etyczny, faza 1 / Ethics strand, phase 1 (2026-12-06)

| Kontrola / Check | Wynik / Result |
|---|---|
| Weryfikacja źródeł na stronach wydawców / sources checked on publishers' pages | Potwierdzone: AI Act z Rozporządzeniem 2026/1744 (tekst zmieniający, nie skonsolidowany), RODO, Karta praw podstawowych, wytyczne HLEG i ALTAI, wytyczne Komisji do art. 50 i kodeks praktyk oznaczania treści, EDPS (Compass, TechSonar), AEPD (V1.2, nie V1.1), NIST AI RMF i profil GenAI, inicjatywa CAISI i dokument koncepcyjny NCCoE, IMDA (aktualizacja 20.05.2026), UNESCO, IEEE-USA, Anthropic, arXiv / confirmed (details in `SOURCES.md`) |
| Częściowo / partly | OECD (tytuły i DOI z plików; numer serii, data, licencja niepotwierdzone); IMDA (oznaczenie „v1.5” niepotwierdzone); daty EDPS z adresu strony / OECD papers (series number, date, licence), IMDA version label, EDPS dates taken from page addresses |
| Nie zweryfikowano, pominięte / not verified, left out | Konwencja ramowa Rady Europy (CETS 225) i HUDERIA: strony Rady Europy pokazały weryfikację antybotową; zalecenie OECD/LEGAL/0449: daty zmian niepotwierdzone / Council of Europe pages showed a bot check; OECD Recommendation revision dates not confirmed |
| Obserwacja / observation | Strony CISA i NIST CAISI 6.12.2026 miały w tytule „SI” zamiast „AI”; adres CISA przekierowuje na `…agentic-si-services` / CISA and NIST CAISI page titles read "SI" instead of "AI" on 6 Dec 2026 |
| Metoda / method | Weryfikację wykonały agenty AI (Claude) przez wyszukiwarkę i pobieranie stron oraz w przeglądarce Chrome; człowiek jej nie powtórzył / checked by AI agents via search, page fetch and a browser; not repeated by a human |
| Skille etyczne / ethics skills | Nie napisano (faza 2); `docs/trustworthy-agents.md` opisuje proponowane nazwy / not written yet (phase 2) |

## Kontrole po wydaniu 0.6.0 / Checks after the 0.6.0 release (2026-12-05)

| Kontrola / Check | Wynik / Result |
|---|---|
| `python3 -m unittest discover -s examples -p 'test_*.py'`, `check_materials.py`, `find_hidden_chars.py`, `make_fixtures.py`, `grade.py`, `prepare_evaluation.py` (6 przypadków × PL/EN / 6 cases × PL/EN) | 9 testów OK; PASS; brak ukrytych znaków; fixtures utworzone / 9 tests OK; PASS; none found; fixtures prepared |
| Odnośniki zewnętrzne / external links (51 adresów / URLs) | 46 odpowiada od razu; strona NIST blokuje automatyczne zapytania, w przeglądarce działa; 4 to celowe adresy przykładowe / 46 respond; NIST blocks automated requests but opens in a browser; 4 are deliberate example addresses |
| Ustawienia bezpieczeństwa repozytorium / repository security settings | Dependabot: 0 alertów; skanowanie sekretów: brak; prywatne zgłaszanie podatności włączone; skanowanie kodu (CodeQL) nieskonfigurowane / Dependabot: 0 alerts; secret scanning: none; private vulnerability reporting on; code scanning (CodeQL) not set up |
| Przegląd wzorców ryzyka w kodzie / risky-pattern review of code | brak `eval`, `exec`, `shell=True`, `pickle`; w workflow `${{ }}` tylko w `env:` / none found; workflow uses `${{ }}` only in `env:` |
| Próba z agentem, przypadki 1, 6, 9, 13, 20, 21 / agent trial | 6/6 bez zestawu, 6/6 z zestawem; 1 przebieg na ramię, tylko EN / 6/6 without kit, 6/6 with kit; 1 run per arm, English only. [Szczegóły / details](evaluation-plan.md#próba-2026-12-05--trial-2026-12-05) |

## Kontrole wersji 0.6.0 / Checks for 0.6.0 (2026-12-05)

| Kontrola / Check | Wynik / Result |
|---|---|
| `python3 -m unittest discover -s examples -p 'test_*.py'` | 9 testów, OK (6 przykładu + 3 dla `find_hidden_chars.py`) / 9 tests, OK |
| `python3 examples/check_materials.py` | PASS: 263 lokalne odnośniki i kotwice (sprawdzane są teraz wszystkie kotwice), 6 dwujęzycznych fixtures, 8 nagłówków skilli / 263 local links and anchors (all anchors now checked), 6 bilingual fixtures, 8 skill headers |
| `python3 examples/find_hidden_chars.py` na wszystkich plikach tekstowych / on all text files | brak ukrytych znaków / none found |
| `prepare_evaluation.py` dla przypadków 20 i 21 / for cases 20 and 21 | fixtures utworzone; nieznany numer odrzucony / fixtures prepared; unknown case rejected |
| `eval/grade.py`, test na syntetycznym zapisie / smoke test on a synthetic transcript | wykrywa token w wyjściu asystenta, którego wcześniejsza wersja nie sprawdzała / detects a token in assistant output that the previous version did not check |
| Workflow `examples/sbom/` w repo demo po poprawkach (przebiegi 4 i 5) / demo workflow after fixes (runs 4 and 5) | wszystkie kroki OK; atestacja utworzona; skan bez podatności od poziomu „high” / all steps succeeded; attestation created; no vulnerabilities at or above "high" |
| Wynik BSI TR-03183-2 (sbomqs) / BSI score | 9,6 / 10, pola wymagane 9,4 (0.5.1: 9,7); spadek wynika z rezygnacji z zastępczego adresu pobrania produktu / lower because the substitute download URL was removed |
| Nazwy ustawień narzędzi i nowe źródła / tool setting names and new sources | sprawdzone przez agentów AI w dokumentacji producentów i na stronach wydawców 4–5.12.2026; konfiguracji nie testowano na żywo / checked by AI agents against vendor and publisher pages; configurations not tested live |
| Słowa „zgodny/certyfikat” / compliance and certification wording | brak twierdzeń o zgodności lub certyfikacji / no such claims |
| Ponowny pilotaż z agentem, scenariusze 20–21 z agentem / agent pilot, scenarios 20–21 with an agent | Nie wykonano / not run |

## Kontrole wersji 0.5.1 / Checks for 0.5.1 (2026-12-01)

| Kontrola / Check | Wynik / Result |
|---|---|
| Workflow `examples/sbom/` w GitHub Actions (repo demo) / workflow run on GitHub Actions (demo repository) | 3 przebiegi, wszystkie kroki zakończone powodzeniem / 3 runs, all steps succeeded |
| Wynik BSI TR-03183-2 (sbomqs) / BSI score | 2,9 → 6,4 → 9,7 / 10 |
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

## Kontrole wersji 0.4.0 / Checks for 0.4.0 (2026-11-30)

| Kontrola / Check | Wynik / Result |
|---|---|
| Przegląd bezpieczeństwa treści (skany, red team, testy z kanarkami) / content security review | [Wynik / result](security-review.md) |
| `CITATION.cff` | przechodzi walidację schematu CFF 1.2.0 / validates against CFF 1.2.0 |

## Kontrole wersji 0.3.1 / Checks for 0.3.1 (2026-11-30)

| Kontrola / Check | Wynik / Result |
|---|---|
| `python3 -m unittest discover -s examples -p 'test_*.py'` | 6 testów, OK / 6 tests, OK |
| `python3 examples/check_materials.py` | PASS: lokalne odnośniki Markdown, składnia Pythona, 4 dwujęzyczne fixtures, 8 nagłówków skilli / local Markdown links, Python syntax, 4 bilingual fixtures, 8 skill headers |
| Przegląd spójności całego zestawu / whole-kit consistency review | Wykonany przez agenta AI; 30 uwag naniesionych / done by an AI agent; 30 findings applied |
| Skaner sekretów / secret scanner | Lokalnie niedostępny; w repozytorium publicznym włączony secret scanning GitHub z push protection / not available locally; GitHub secret scanning with push protection enabled on the public repository |
| Ponowny pilotaż z agentem po zmianie reguł / repeat agent pilot after rule changes | Nie wykonano / not run |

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

## Ograniczenia i przegląd / Limits and review

Testy programu i generatora fixtures nie dowodzą skuteczności instrukcji dla agenta. Próby porównawcze, skanery, przegląd AppSec i użyteczność dla osoby nietechnicznej pozostawały do wykonania (stan na 0.2.0; zob. [stan prac](owner-tasks.md)).

Program/fixture checks do not establish agent-skill effectiveness. Comparative trials, scanners, AppSec review, and nontechnical usability were outstanding as of 0.2.0 (see [status](owner-tasks.md)).

Asystent / Assistant: Codex; dokładny identyfikator wersji modelu nie został udostępniony / exact model build unavailable. Zastosowano istniejący baseline, `ai-change-review`, `change-evidence`, zasady ochrony danych i niezaufanej treści oraz skill dokumentacyjny. Brak nowych zależności i danych produkcyjnych.

## Decyzje właściciela / Owner decisions

Decyzje autora dotyczące licencji, treści i publikacji opisuje [stan prac](owner-tasks.md). / The author's decisions on licensing, content and publication are recorded in the [status page](owner-tasks.md).
