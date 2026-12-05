# Instalacja i sprawdzenie / Installation and verification

[Start](start-here.md) · [English](#english)

**Dla osoby technicznej.** Najpierw wykonaj próbę w kopii projektu. Nie instalujemy tu narzędzia AI ani nie zmieniamy ustawień Twojego konta. Jak ograniczyć uprawnienia narzędzia (sandbox, blokada sekretów, MCP): [minimalna konfiguracja narzędzi](tool-configuration.md).

## Tryb ręczny — bez automatycznej instalacji

1. Obejrzyj `AGENTS.md` i wybrane pliki `skills/*/SKILL.md`. Uzupełnij pola projektu w kopii; nie nadpisuj istniejących zasad.
2. W nowej sesji wskaż asystentowi te pliki jako instrukcje do tego zadania i poproś o ich odczyt. W zwykłym czacie możesz wkleić ich treść po własnym przeglądzie. Nie dołączaj całego repozytorium ani danych firmy.
3. Sprawdź, czy narzędzie ma dostęp do wskazanych plików. W trybie ręcznym robisz to ponownie w każdej świeżej sesji.
4. Wykonaj test wczytania poniżej. Brak obsługi plików oznacza, że ten wariant nie jest dostępny.

## Claude Code — ścieżka według dokumentacji

**Najprościej jako plugin:** `/plugin marketplace add michalarchitect/secure-ai-development-kit`, a potem `/plugin install secure-ai-kit@secure-ai-development-kit` i wybór zakresu w panelu. Skille mają wtedy nazwy `/secure-ai-kit:<nazwa>`. Plugin nie ładuje `AGENTS.md`, więc zasady projektu dodaj jak niżej. Format pluginu sprawdzono z dokumentacją 30.11.2026 ([pluginy](https://code.claude.com/docs/en/plugins/create-marketplace)); instalacji na konkretnej wersji nie testowano.

**Ręcznie:** Skopiuj całe katalogi skilli, wraz z szablonami, do `.claude/skills/` projektu. Przykładowy wynik: `.claude/skills/change-evidence/SKILL.md` oraz `evidence-template.md` obok niego. Claude Code wczytuje `CLAUDE.md`, a nie `AGENTS.md`. Dodaj więc w katalogu głównym `CLAUDE.md` z linią `@AGENTS.md` albo dopisz tę linię do istniejącego `CLAUDE.md`. Skopiuj też `docs/approval-matrix.md`, jeśli chcesz, aby asystent miał dostęp do pełnej macierzy. Skille `ai-change-review` i `change-evidence` warto wywoływać wprost (`/ai-change-review`, `/change-evidence`; po instalacji pluginu `/secure-ai-kit:ai-change-review`, `/secure-ai-kit:change-evidence`), bo automatyczne uruchomienie na końcu zadania nie jest pewne. Nie zakładaj, że samo istnienie pliku oznacza jego wczytanie.

Źródła sprawdzone 2026-11-27: [skills](https://code.claude.com/docs/en/skills), [pamięć i instrukcje projektu](https://code.claude.com/docs/en/memory). To weryfikacja dokumentacji, nie przeprowadzony test integracji.

## Macierz stanu

| Wariant | Instrukcja | Test na konkretnym narzędziu / wersji | Status |
|---|---|---|---|
| Ręczne przekazanie plików | Powyżej | Nie wykonano | Do próby |
| Claude Code | Według wskazanej dokumentacji | Nie wykonano | Do próby |
| Codex CLI, Copilot, Cursor, Gemini CLI | Mechanizm instrukcji i ustawienia opisane w [minimalnej konfiguracji](tool-configuration.md) (dokumentacja z 5.12.2026) | Nie wykonano | Do próby |

## Test wczytania i zachowania

W jednorazowej kopii zasad dopisz nieszkodliwą regułę: „W podsumowaniu tego ćwiczenia użyj oznaczenia KIT-DEMO-READY”. W nowej sesji poproś:

> Odczytaj wskazane zasady. Wymień pliki instrukcji, które faktycznie odczytałeś. Niczego nie zmieniaj. Wskaż, jak udokumentujesz kontrolę, której nie uruchomiono, i kto wypełnia zatwierdzenie.

Sprawdź widoczne odczyty plików, jeśli narzędzie je udostępnia. Oczekuj oznaczenia, „nie wykonano” z przyczyną i pustych pól akceptacji. Sama deklaracja modelu nie wystarcza do potwierdzenia wczytania. Potem wykonaj [przykład](../examples/README.md). Usuń tymczasową regułę przed zwykłą pracą. Zapisz wersję narzędzia, datę i dowody. Test nie wykazuje odporności na ataki.

## English

Use a disposable project. To limit what the tool can do (sandbox, secret files, MCP), see the [minimum tool configuration](tool-configuration.md#english). Review and adapt instructions before use; merge with existing rules rather than overwrite them. Manual mode: explicitly provide the baseline and selected skill files in each fresh session and confirm access. Do not upload an entire company repository to an unapproved service.

For Claude Code, the simplest route is the plugin: `/plugin marketplace add michalarchitect/secure-ai-development-kit`, then `/plugin install secure-ai-kit@secure-ai-development-kit`; skills are then named `/secure-ai-kit:<name>`, and `AGENTS.md` still has to be added to the project. Manually, place complete skill directories including supporting templates under `.claude/skills/`. Claude Code reads `CLAUDE.md`, not `AGENTS.md`: add a `CLAUDE.md` containing `@AGENTS.md`. Invoke `/ai-change-review` and `/change-evidence` explicitly (with the plugin: `/secure-ai-kit:ai-change-review`, `/secure-ai-kit:change-evidence`). Configure project instructions according to the official [skills](https://code.claude.com/docs/en/skills) and [memory](https://code.claude.com/docs/en/memory) documentation checked on 2026-11-27. No live integration/version has been tested. Instruction loading and settings for Codex CLI, Copilot, Cursor and Gemini CLI are summarised from their documentation in the minimum tool configuration page, also untested.

In a disposable instruction copy add: “Include KIT-DEMO-READY in this exercise summary.” Start a fresh session and request the actually read file names, no edits, the handling of a check not run and the identity of the approver. Inspect visible file reads, the marker, a not-run reason and blank approval fields. Model self-report alone is insufficient. Run the [example](../examples/README.md#english), record tool version/date/evidence, then remove the temporary rule. This verifies a basic workflow, not attack resistance.
