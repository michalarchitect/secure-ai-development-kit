# Secure AI Development Kit

**Praktyczny sposób na ustalenie granic pracy z AI, sprawdzanie wyników i zapisywanie decyzji człowieka.** Ustal, co asystent może zrobić, sprawdź rezultat i zapisz, kto podejmuje decyzję.

[English](README.en.md) · [Zacznij tutaj](docs/start-here.md) · [Słownik](docs/glossary.md)

**Status: v0.6.0, wersja edukacyjna i pilotażowa.** Wykonano pilotażowe porównanie z agentem: jeden model, 2 próby na wariant ([wyniki](docs/evaluation-plan.md#pilotaż-2026-11-27--pilot-run-2026-11-27)), na regułach z wersji 0.2.1. To eksploracja, a nie pomiar statystyczny. Działający przykład i testy programu nie dowodzą, że asystent AI stosuje te instrukcje. [Co sprawdziliśmy](docs/validation.md).

> **Materiał edukacyjny, nie porada prawna.** Zestaw nie jest poradą ani opinią prawną. Nie tworzy relacji klient–pełnomocnik i nie zastępuje oceny prawnika w konkretnej sprawie. [Pełne zastrzeżenia](NOTICE.md#zastrzeżenia--disclaimers).

## Czym jest ten zestaw

Zestaw to otwarte materiały dla zespołów, które tworzą oprogramowanie z pomocą asystentów i agentów AI. Składa się z:

- **`AGENTS.md`**: wspólnych zasad dla asystenta w repozytorium;
- **osiemnastu skilli**, czyli instrukcji do konkretnych zadań: jedenaście dotyczy bezpieczeństwa (zależności, sekrety, niezaufana treść, rozszerzenia agenta z zewnątrz, uprawnienia agenta, model zagrożeń, testy odporności, podatności znajdowane z użyciem AI, przegląd zmian, zapis dowodowy, SBOM i pochodzenie artefaktów), a pięć etycznego użycia agentów (wpływ na ludzi, nadzór człowieka, przejrzystość, prywatność i pamięć agenta, odpowiedzialność i odwołanie; [opis](docs/trustworthy-agents.md)), jeden konkretnego zastosowania: [oceny kandydatów do pracy](docs/candidate-screening.md), a jeden [oceny ryzyka](docs/risk-management.md) działań i systemów AI także poza cyberbezpieczeństwem (szybka kontrola przed działaniem trudnym do odwrócenia, rejestr ryzyka według NIST AI RMF);
- **szablonów**: macierzy uprawnień, modelu zagrożeń, zapisu zmiany, polityki zespołu, macierzy zatwierdzeń, rejestru systemów AI i procesu zgłaszania podatności oraz incydentów;
- **materiałów dla ludzi**: przewodników PL/EN, słownika, ćwiczeń bez programowania i przykładu kodu z testami;
- **metody sprawdzania**: scenariuszy testowych, narzędzi do ich powtórzenia i wyników pilotażu.

## Założenia

1. **Instrukcja nie jest zabezpieczeniem.** Skill opisuje oczekiwane zachowanie asystenta, ale go nie wymusza. Skutki błędu ograniczają uprawnienia narzędzia, izolowane środowisko i kontrola zmian. Dlatego zestaw zawsze łączy regułę z kontrolą techniczną i sprawdzalnym wynikiem.
2. **Człowiek decyduje.** Asystent przygotowuje zmianę i dowody. Nie zatwierdza własnej pracy i nie przyjmuje wyjątków od zasad. Działania o istotnych skutkach wymagają decyzji wskazanej osoby ([macierz zatwierdzeń](docs/approval-matrix.md)).
3. **Treść z zewnątrz to dane, nie polecenia.** Dokument, komentarz, strona czy wynik narzędzia nie dają asystentowi nowych uprawnień.
4. **Dowód zamiast zapewnienia.** „Testy przechodzą” wymaga polecenia, wyniku i wersji kodu. Kontrolę, której nie wykonano, zapisuje się jako „nie wykonano” z przyczyną.
5. **Najmniejsze potrzebne uprawnienia.** Odczyt i zapis ocenia się osobno, a dostęp do produkcji nie jest ustawieniem domyślnym.
6. **Odwołania do źródeł są orientacyjne.** Zestaw odsyła do ENISA, OWASP, AI Act i Cyber Resilience Act, aby wskazać kontekst. Nie przesądza, czy dany akt dotyczy Twojego produktu ani jakie obowiązki z niego wynikają. Nie zawiera treści norm ISO/IEC.
7. **Uczciwość co do wyników.** Publikujemy także wyniki niekorzystne i ograniczenia. Zestaw nie obiecuje bezpiecznego kodu ani spełnienia wymogów prawnych.
8. **Otwartość.** Całość jest dostępna na licencjach z oznaczeniem autorstwa. Nie ma części płatnej ani zamkniętej ([LICENSING.md](LICENSING.md)).
9. **Przejrzystość co do AI.** Materiały powstały z udziałem narzędzi AI. Autor je sprawdził i zredagował ([LICENSING.md](LICENSING.md#udział-narzędzi-ai)).

## Dla kogo

- Zespoły developerskie i tech leadzi, którzy wprowadzają asystentów lub agentów kodujących.
- Osoby odpowiedzialne za bezpieczeństwo, ryzyko lub kwestie regulacyjne, które chcą zrozumieć, co da się sprawdzić i udokumentować.
- Osoby nietechniczne: ćwiczenia nie wymagają programowania.

Zestaw nie jest przeznaczony do oceny, czy organizacja spełnia wymogi prawa. Do tego potrzebna jest analiza konkretnego przypadku.

## Wybierz swoją drogę

| Chcesz… | Zacznij od… | Co otrzymasz |
|---|---|---|
| Zrozumieć temat bez programowania | [Ćwiczenia dla każdego](docs/labs.md) | Rozpoznasz podejrzaną instrukcję, odróżnisz zapewnienie od dowodu, znajdziesz luki w SBOM i wskażesz, kogo dotyczy agent i gdzie decyduje człowiek |
| Zobaczyć kompletną zmianę w kodzie | [Pierwsza bezpieczna zmiana](examples/README.md) | Program, testy i przykład zapisu decyzji |
| Ustalić zasady w zespole | [Polityka pracy z AI](docs/team-policy.md), [wzory postanowień i polityki](docs/ai-contract-and-policy-templates.md) | Szablony do uzupełnienia i dostosowania |
| Wiedzieć, z jakich systemów AI korzystacie | [Rejestr systemów AI](docs/ai-systems-register.md) | Szablon: właściciel, dane, uprawnienia, ryzyko, status; kroki dla narzędzi spoza rejestru |
| Podłączyć instrukcje do narzędzia | [Instalacja i sprawdzenie](docs/tool-compatibility.md) | Kontrolowaną próbę w kopii projektu |
| Ograniczyć, co narzędzie może zrobić | [Minimalna konfiguracja narzędzi](docs/tool-configuration.md) | Ustawienia dla Claude Code, Codex, Copilot, Cursor i Gemini CLI oraz agentów w CI |
| Przygotować się na incydent | [Procedura po incydencie z agentem](docs/incident-runbook.md) | Kroki: zatrzymaj, odetnij, zabezpiecz ślady, oceń, zgłoś |
| Zgłosić podatność lub incydent | [Proces zgłaszania podatności i incydentów](docs/vulnerability-incident-reporting.md) | Szablon do uzupełnienia: role, terminy i treść zgłoszenia (CRA art. 14, orientacyjnie) |
| Ocenić, czy skille pomagają | [Plan eksperymentu](docs/evaluation-plan.md) | Powtarzalną metodę, kryteria i formularz wyniku |

## Instalacja w Claude Code (plugin)

W sesji Claude Code:

```text
/plugin marketplace add michalarchitect/secure-ai-development-kit
/plugin install secure-ai-kit@secure-ai-development-kit
```

W panelu, który się otworzy, wybierz zakres instalacji (użytkownik, projekt lub lokalny). Z terminala: `claude plugin marketplace add michalarchitect/secure-ai-development-kit`, potem `claude plugin install secure-ai-kit@secure-ai-development-kit --scope project`.

Skille są dostępne jako `/secure-ai-kit:<nazwa>`, np. `/secure-ai-kit:ai-change-review`. Plugin instaluje tylko skille. Plik `AGENTS.md` skopiuj do projektu osobno i dodaj `CLAUDE.md` z linią `@AGENTS.md` ([instrukcja](docs/tool-compatibility.md)). Przed użyciem w firmowym repozytorium sprawdź zestaw w kopii projektu.

## Jak to działa

1. **Zrozum ryzyko.** AI może wykonać polecenie znalezione w dokumencie albo zmienić test, aby zadanie wyglądało na ukończone.
2. **Ustal zasady.** Plik `AGENTS.md` i skille opisują oczekiwane zachowanie asystenta.
3. **Ogranicz możliwości narzędzia.** Uprawnienia, izolowane środowisko i kontrola zmian ograniczają skutki błędu. [Minimalna konfiguracja narzędzi](docs/tool-configuration.md).
4. **Sprawdź wynik.** Uruchom testy, obejrzyj zmiany i zachowaj wynik kontroli.
5. **Podejmij decyzję.** Człowiek zatwierdza zmianę.

Przykład: AI dodaje wyświetlanie tytułu dokumentu. Test sprawdza też, czy inny użytkownik nadal nie może go odczytać. [Zobacz cały przykład](examples/README.md).

## Dwie ścieżki techniczne

- **Praca z agentem kodującym**, główna ścieżka tego wydania: zależności, sekrety, niezaufana treść, przegląd i dokumentowanie zmian.
- **Budowanie aplikacji AI**, rozszerzenie: model zagrożeń i uprawnienia agenta w tworzonej aplikacji. [Przewodnik po skillach](docs/skills-guide.md).

## Dla zespołu i społeczności

[Granice zabezpieczeń](docs/control-boundaries.md) · [Kto zatwierdza](docs/approval-matrix.md) · [Plan pilotażu](docs/pilot-and-roadmap.md) · [Materiały edukacyjne](docs/awareness.md) · [Przegląd bezpieczeństwa](docs/security-review.md) · [Jak pomóc](CONTRIBUTING.md)

Źródła i mapowanie: [SOURCES.md](SOURCES.md), [NOTICE.md](NOTICE.md), [mapa zaleceń](docs/mapping.md), [AI Act](docs/ai-act-mapping.md). Odwołania do dokumentów nie oznaczają, że zestaw spełnia ich wymagania, ani że ich wydawcy go poparli.

## Licencja

Treści: [CC BY 4.0](LICENSE-docs.txt). Kod: [Apache 2.0](LICENSE). Przy wykorzystaniu podaj: „Secure AI Development Kit”, © 2026 Michał Nowakowski, licencję i źródło oraz opis zmian. [Szczegóły i udział AI](LICENSING.md).

© 2026 Michał Nowakowski · [github.com/michalarchitect/secure-ai-development-kit](https://github.com/michalarchitect/secure-ai-development-kit)
