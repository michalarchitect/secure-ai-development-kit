# Przegląd techniczny / Technical review

[English](#english)

**Data: 2026-11-30, wersja 0.2.1 → 0.3.0.** Przegląd wykonał agent AI (Claude Opus 5.5, subagent Claude Code) w roli inżyniera AppSec i doświadczonego developera. To przegląd wspomagany AI, a nie przegląd niezależnego praktyka. Ten drugi jest mile widziany jako dalszy krok ([stan prac](owner-tasks.md)).

Pytanie przeglądu: czy reguły da się stosować w zwykłym zespole i gdzie blokują normalną pracę? Przeczytane pliki: `AGENTS.md`, `examples/AGENTS.example.md`, osiem `skills/*/SKILL.md` z szablonami, `docs/tool-compatibility.md`, `docs/approval-matrix.md`, `docs/control-boundaries.md`.

**Ocena ogólna:** cel bezpieczeństwa jest trafny. W poprzednim brzmieniu reguły zatrzymywałyby jednak zwykłą pracę: przy uruchamianiu testów, przy typowych funkcjach korzystających z uwierzytelniania i przy przykładowych kluczach w testach. Integracja z Claude Code nie była w pełni opisana.

## Uwagi i stan

| # | Uwaga | Waga | Stan w 0.3.0 |
|---|---|---|---|
| 1 | Claude Code wczytuje `CLAUDE.md`, nie `AGENTS.md`; skille muszą być w `.claude/skills/<nazwa>/` | wysoka | Poprawione: `AGENTS.md`, przykład, `tool-compatibility.md` |
| 2 | `AGENTS.md` odsyła do `docs/approval-matrix.md`, którego nie kopiuje się do projektu | wysoka | Poprawione: dwie reguły zatwierdzeń wpisane w `AGENTS.md`; kopiowanie macierzy opisane w instalacji |
| 3 | „Pracuj tylko w repozytorium” wyklucza katalogi tymczasowe testów i cache narzędzi | wysoka | Poprawione: dopuszczone cache, katalogi tymczasowe i środowiska menedżerów pakietów |
| 4 | Odtworzenie zablokowanego środowiska (`npm ci`, `uv sync --locked`) wymagało zgody | wysoka | Poprawione: wyjątek dla odtworzenia środowiska z lockfile |
| 5 | Lista zatwierdzonych usług „none” wyklucza dostawcę modelu, rejestr i bazę podatności | wysoka | Poprawione w przykładzie: wymienione usługi i zakres danych |
| 6 | `pip-audit` bez argumentów sprawdza niewłaściwe środowisko | wysoka | Poprawione: `pip-audit -r requirements.txt` lub w venv projektu |
| 7 | `gitleaks detect --no-git` jest przestarzałe i nie sprawdza commitów gałęzi | średnia/wysoka | Poprawione: `gitleaks git --log-opts="origin/main..HEAD"` |
| 8 | Każde użycie istniejącego mechanizmu autoryzacji wymagało zgody | wysoka | Poprawione: zgoda tylko na zmianę mechanizmów, ról, polityk i kryptografii |
| 9 | Przykładowe klucze w testach zatrzymywały każdą sesję | średnia/wysoka | Poprawione: wyniki z allowlisty skanera i udokumentowane placeholdery nie są sekretami |
| 10 | Opisy skilli `untrusted-content`, `secrets-and-sensitive-data`, `sbom-and-provenance` uruchamiają się zbyt często | średnia | Poprawione w 0.3.1: zawężone opisy; zalecany test wczytywania |
| 11 | Pełny zapis dowodowy przy każdej drobnej zmianie | średnia | Poprawione: zapis skrócony dla zmian niskiego ryzyka |
| 12 | Zapis nie może zawierać hasha własnego commita | średnia | Poprawione: zapis bazowego commita; resztę uzupełnia CI lub recenzent |
| 13 | Przypinanie wersji w bibliotekach i GitHub Actions | średnia | Poprawione |
| 14 | Kolejność „skanuj, potem zastosuj” niewykonalna dla `pip-audit`/`npm audit` | średnia | Poprawione: sprawdzenie OSV przed instalacją albo skan lockfile na gałęzi |
| 15 | Sprzeczność: „aktualizuj SBOM” a „SBOM tylko z CI” | średnia | Poprawione: nie edytuj ręcznie wygenerowanego SBOM |
| 16 | Brak nazw narzędzi SBOM i podpisu | średnia | Poprawione: przykłady narzędzi; zapis luki, gdy narzędzie nie obsługuje wersji specyfikacji |
| 17 | Stałe zatrzymanie, gdy brak SBOM, a CRA „może” mieć zastosowanie | średnia | Poprawione: zatrzymanie tylko przy przygotowaniu wydania |
| 18 | Niespójne pojęcia zatwierdzeń | średnia | Poprawione: dwa pojęcia (zgoda przed działaniem, akceptacja przed merge) |
| 19 | Sprzeczna zasada „w razie wątpliwości zatrzymaj się” w przykładzie | średnia | Poprawione |
| 20 | Agent nie zweryfikuje, które pliki instrukcji są „zatwierdzone” | średnia | Poprawione: zaufane są pliki z chronionej gałęzi |
| 21 | Testy injection na żywym modelu są niestabilne | średnia | Poprawione: testy deterministycznych kontroli z atrapą modelu |
| 22 | `agent-permissions` miesza projekt agentów produktu z konfiguracją własnego asystenta | średnia | Poprawione w 0.3.1: sekcja zakresu z lekką ścieżką dla konfiguracji własnego asystenta |
| 23 | Usunięcie testów razem z usuwanym kodem wymagało zgody | średnio-niska | Poprawione w macierzy |
| 24 | Skille „na końcu zmiany” nie uruchamiają się pewnie | średnio-niska | Poprawione: zalecenie wywołania wprost |
| 25 | Drobne: progi „24 miesiące”, „pojedynczy opiekun”, wzorzec `grep` | niska | Poprawione (próg ok. 400 zmienionych linii w 0.3.1) |

Autor zaakceptował treść skilli po tych poprawkach (30.11.2026).

## English

AI-assisted review (Claude Opus 5.5 as a Claude Code subagent, acting as an AppSec engineer and senior developer), 30 November 2026. An independent practitioner review is still outstanding. Verdict: the security intent is sound, but the previous wording would have stalled normal work: running tests, ordinary auth-touching features and example keys in fixtures. The Claude Code wiring was incomplete. 22 findings were fixed in 0.3.0 and the remaining 3 in 0.3.1. An independent practitioner review is still welcome (see the roadmap).
