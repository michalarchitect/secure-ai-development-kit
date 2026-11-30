# Wydania / Releases

[English](#english)

Zestaw jest publicznym repozytorium: https://github.com/michalarchitect/secure-ai-development-kit. Pierwsze publiczne wydanie to `v0.3.1` (30 listopada 2026).

## Przed każdym wydaniem

1. Uruchom testy i kontrole:
   - `python3 -m unittest discover -s examples -p 'test_*.py' -v`
   - `python3 examples/check_materials.py`
   - skaner sekretów (np. `gitleaks dir .`), jeśli jest dostępny; w przeciwnym razie zapisz, że nie był dostępny
   - `grep -rn "27090" .`: dozwolone są tylko ogólne wzmianki, bez numerów klauzul i cytatów
2. Sprawdź, że w repozytorium są `LICENSE`, `LICENSE-docs.txt`, `LICENSING.md`, `NOTICE.md` i `SECURITY.md`.
3. Sprawdź komunikację według [zasad](awareness.md#zasady-komunikacji--communication-rules): bez słów o zgodności i certyfikacji, bez sugestii poparcia wydawców źródeł, bez treści reklamowych.
4. Sprawdź odwołania do źródeł, jeśli ENISA, OWASP lub ustawodawca UE wydali nowe wersje dokumentów ([mapowanie](mapping.md#to-verify-before-release)).
5. Podnieś wersję w `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` i `CITATION.cff` (bez tego użytkownicy pluginu nie dostaną aktualizacji). Zaktualizuj [CHANGELOG](../CHANGELOG.md), oznacz wydanie tagiem `vX.Y.Z` i opisz je na podstawie CHANGELOG.
6. Nie publikuj wyników uruchomień z `eval/runs/`, transkryptów sesji ani plików z danymi osobowymi.

## Ustawienia repozytorium

- ochrona gałęzi `main`: zmiany przez pull request, zakaz force-push i usuwania gałęzi
- secret scanning z push protection
- alerty zależności (Dependabot)
- prywatne zgłaszanie podatności ([SECURITY.md](../SECURITY.md))

## English

The kit is published at https://github.com/michalarchitect/secure-ai-development-kit; the first public release is `v0.3.1` (30 November 2026). Before each release: run the unit tests, `examples/check_materials.py`, a secret scanner if available and `grep -rn "27090" .`; check that the licence, notice and security files are present; check wording against the [communication rules](awareness.md#zasady-komunikacji--communication-rules); re-check source references when ENISA, OWASP or the EU legislator publish new versions; bump the version in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` and `CITATION.cff` (plugin users only receive updates when it changes); update the changelog and tag the release. Do not publish `eval/runs/` outputs, session transcripts or personal data. Repository settings: protected `main` (pull requests, no force-push or deletion), secret scanning with push protection, Dependabot alerts, private vulnerability reporting.
