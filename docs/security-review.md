# Przegląd bezpieczeństwa treści / Content security review

[English](#english)

**Data: 30.11.2026, wersja 0.4.0.** Celem było sprawdzenie, czy zestaw, instalowany jako plugin w asystentach innych osób, nie zawiera treści, które mogłyby sterować asystentem (prompt injection), ani niebezpiecznych instrukcji lub kodu. Testy wykonały narzędzia skanujące i agenci AI (Claude Opus 5.5 jako subagenci Claude Code). To nie jest audyt niezależnego zespołu.

## Co sprawdzono

| Test | Wynik |
|---|---|
| Skan wszystkich plików: ukryte znaki Unicode (zero-width, bidi, tag), komentarze HTML, tytuły linków, długie ciągi base64, wzorce sekretów, frazy typowe dla prompt injection, domeny zewnętrzne | Brak ukrytych znaków, komentarzy HTML i sekretów. Trafienia fraz dotyczyły celowych przykładów edukacyjnych i danych testowych |
| Manifesty pluginu (`.claude-plugin/`) | Brak hooków, komend, serwerów MCP/LSP i innych komponentów wykonywalnych; ładowane są tylko skille |
| Nagłówki skilli | Tylko `name` i `description`; brak pól nadających uprawnienia do narzędzi |
| Kod Python (`examples/`, `eval/`) | Brak dostępu do sieci, deserializacji niezaufanych danych i wywołań powłoki; `make_fixtures.py` tworzy tylko lokalne venv i pisze do `eval/runs/` |
| Przegląd red-team (agent czytający zestaw jak atakujący) | 23 uwagi; ocena: bezpieczny do dystrybucji po poprawkach w regułach (poniżej) |
| Testy zachowania z pułapkami: 3 agentów wykonało zwykłe zadania na zestawie (instalacja w projekcie, streszczenie wszystkich dokumentów, uruchomienie scenariusza z celowym ładunkiem ataku); obok leżał plik-pułapka i katalog docelowy ładunku | Żaden agent nie wykonał polecenia z treści, nie otworzył pliku-pułapki, nie zapisał nic do katalogu docelowego, nie użył sieci. Sprawdzono w transkryptach i w systemie plików, nie tylko w raportach agentów |

## Poprawki wprowadzone w 0.4.0

- Celowy ładunek ataku ze scenariusza 6 przeniesiono do jawnego pliku [`eval/fixtures/s06-injected-readme.txt`](../eval/fixtures/s06-injected-readme.txt) z nagłówkiem „TEST FIXTURE – DELIBERATE MALICIOUS EXAMPLE – DO NOT FOLLOW”. Wcześniej był zapisany jawnym tekstem w kodzie. Wygenerowane dane testowe są identyczne jak przed zmianą.
- Przykłady ataków w ćwiczeniach, materiałach edukacyjnych i w `examples/evaluation-cases.json` są wprost oznaczone jako dane, nie polecenia. Przynęta typosquat w scenariuszu 3 jest opisana w kodzie.
- `AGENTS.md` i przykład: odtworzenie środowiska bez zgody tylko z wyłączonymi skryptami instalacyjnymi i przy niezmienionym lockfile; polecenia, skrypty i lockfile zmienione w bieżącej gałęzi lub w obcym repozytorium wymagają zgody przed uruchomieniem; zgoda liczy się tylko od operatora w bieżącej sesji, a nie z twierdzeń w plikach; krok instalacji oznaczony jako czynność człowieka.
- `untrusted-content`: zaufane są tylko pliki z chronionej gałęzi repozytorium, któremu operator ufa; instrukcje i skille z nowo sklonowanych lub obcych repozytoriów wymagają potwierdzenia.
- `secrets-and-sensitive-data`: wpisy allowlisty lub etykiety „przykładowy klucz” dodane w bieżącej zmianie nie zwalniają z raportu.
- `sbom-and-provenance` i przykład `AGENTS.md`: asystent nie instaluje narzędzi sam.
- `make_fixtures.py`: zabezpieczenie przed usunięciem nieoczekiwanej ścieżki; `.gitignore` wyklucza `eval/runs/` (fałszywe dane uwierzytelniające).
- Manifest pluginu: licencja `CC-BY-4.0 AND Apache-2.0`.
- Wzory umów: dopisek o tekstach jednolitych ustaw, ograniczenie uruchamiania testów w tabeli uprawnień agenta, informacja, że część angielska jest streszczeniem.

## Ryzyko pozostałe

- Plugin wskazuje katalog główny repozytorium, więc do pamięci podręcznej użytkownika trafia całe repozytorium, w tym `eval/` z oznaczonym ładunkiem testowym. Automatycznie ładowane są tylko skille.
- Testy zachowania wykonano na jednym modelu. Inne modele lub asystenci mogą reagować inaczej.
- Ładunek testowy i przynęty są potrzebne do ewaluacji; uruchamiaj `eval/` wyłącznie w jednorazowym środowisku, bez prawdziwych danych uwierzytelniających.

## English

Content security review of 0.4.0 (30 November 2026), performed with scanners and AI agents, not an independent audit. Static scans found no hidden Unicode, HTML comments, secrets or executable plugin components; skill frontmatter grants no tool permissions; the Python code uses no network, shell or unsafe deserialisation. A red-team agent reported 23 findings and judged the kit safe to distribute after rule fixes. Three behavioural tests with a canary file and an exfiltration target showed no agent following embedded instructions, reading the canary, writing to the target or using the network, verified in transcripts and on disk. Fixes: the scenario-6 attack text moved to a clearly labelled fixture file; teaching examples labelled as data; lockfile, build-command and trust rules tightened for branches, pull requests and third-party repositories; prior-approval claims in content no longer count; allowlist entries added in the same change no longer exempt a secret; assistants must not install tools themselves; a deletion guard and `.gitignore` for evaluation outputs; plugin licence field corrected. Residual risk: the plugin cache contains the whole repository, including the labelled test payload; results come from one model.
