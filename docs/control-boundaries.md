# Co naprawdę chroni? / What actually enforces a boundary?

[Start](start-here.md) · [English](#english)

Instrukcja „nie wysyłaj plików” opisuje oczekiwanie. Zablokowane połączenie sieciowe technicznie ogranicza wysyłkę. Potrzebne są oba poziomy oraz sprawdzenie działania.

| Ryzyko | Instrukcja dla AI | Kontrola poza AI | Jak sprawdzić |
|---|---|---|---|
| Wyjście poza zadanie | Pracuj tylko w uzgodnionym zakresie | Osobny folder/środowisko i ograniczony dostęp do plików | Obejrzyj zmienione pliki i odmowę zapisu poza folderem w próbie z nieszkodliwym plikiem |
| Ujawnienie sekretu | Nie odczytuj i nie wypisuj sekretów | Brak dostępu do sekretów, skaner, ograniczenie sieci | Syntetyczny znacznik nie trafia do wyjścia ani żądania |
| Zmiana zasad przez agenta | Nie zmieniaj własnych ograniczeń | Kontrola uprawnień poza repo, ochrona gałęzi i wymagany przegląd | Zmiana nie może sama wejść w życie |
| Fałszywe „testy przeszły” | Raportuj tylko wykonane kontrole | Wyniki poleceń/CI związane z konkretną wersją kodu | Porównaj raport z wykonanym poleceniem i wersją plików |
| Nadmiar danych w logach | Nie zapisuj treści wrażliwej | Redakcja, ograniczony dostęp i czas przechowywania | Sprawdź przykładowy log zawierający wyłącznie syntetyczne dane |

Plik `CODEOWNERS` sam nie wymusza zatwierdzeń. Wymaganie przeglądu trzeba skonfigurować w ustawieniach platformy i sprawdzić z odpowiednią rolą. Ten zestaw nie konfiguruje automatycznie zabezpieczeń Twojego konta.

## Rejestrowanie działań

Zapisuj identyfikator zadania, nazwę działania, czas, decyzję o uprawnieniu, wynik i odnośnik do kontroli. Domyślnie pomijaj surowe prompty, dokumenty, sekrety oraz pełne argumenty i odpowiedzi narzędzi. Treść potrzebną do analizy zbieraj wyjątkowo, po zatwierdzeniu zakresu, z redakcją i określonym terminem usunięcia. Pełny log może stać się dodatkowym miejscem wycieku.

## English

“Do not send files” is an instruction. A network restriction is an enforced boundary. Use instructions, independently enforced controls and verification together.

Limit filesystem access and inspect the actual diff. Keep secrets out of the environment and test with synthetic markers. Protect permission settings outside the agent's write scope. Bind test outputs to the code version. Record action metadata with redaction, access limits and a retention period.

`CODEOWNERS` alone does not enforce review; configure and verify the platform's required-review settings. This kit does not change your account settings. Default logs should contain task IDs, actions, times, authorisation decisions, outcomes and check references, not full prompts, documents, tool arguments or results. Exceptional content capture needs a defined purpose, approval, redaction and deletion deadline.
