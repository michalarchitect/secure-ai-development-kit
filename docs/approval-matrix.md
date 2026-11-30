# Kto decyduje i kiedy? / Who decides, and when?

[Polityka zespołu](team-policy.md) · [English](#english)

**Szablon.** Przypisz role do konkretnych osób przed użyciem w projekcie. Przygotowanie propozycji nie oznacza zgody na jej wykonanie lub wdrożenie.

| Działanie | Co można przygotować w ramach zadania | Kiedy potrzebna decyzja | Kto decyduje |
|---|---|---|---|
| Dokumentacja, lokalna zmiana niskiego ryzyka | Projekt tekstu/kodu w uzgodnionym folderze | Przed merge zgodnie z regułami projektu | Recenzent |
| Dodanie, aktualizacja lub usunięcie zależności; konfiguracja rejestru | Uzasadnienie, sprawdzenie rejestru, proponowana wersja | Przed pobraniem/instalacją poza upoważnieniem; przed skryptami instalacji; ponownie przed merge zgodnie z polityką | Właściciel techniczny |
| Testy | Uruchomienie polecenia testowego projektu i dodanie nowych testów | Przed usunięciem, pominięciem lub osłabieniem kontroli; nie dotyczy usunięcia testów razem z usuwanym kodem, opisanego w przeglądzie | Właściciel kontroli |
| Zmiana mechanizmów uwierzytelniania lub autoryzacji, ról lub kryptografii; CI, infrastruktura, konfiguracja agenta (użycie istniejących mechanizmów nie wymaga zgody) | Analiza i wyraźnie oznaczona propozycja | Przed aktywacją, rozszerzeniem uprawnień i merge; edycja tylko w upoważnionym zakresie | Właściciel bezpieczeństwa / systemu |
| Wysłanie danych lub publikacja | Zredagowany podgląd dokładnej treści i odbiorcy | Przed wysłaniem, chyba że konkretne działanie i dane zostały już upoważnione | Właściciel danych / publikacji |
| Usunięcie, wdrożenie, płatność, produkcja | Plan i analiza skutków | Przed wykonaniem, zgodnie z polityką narzędzia i organizacji | Osoba z odpowiednim umocowaniem |

W `AGENTS.md` używane są dwa pojęcia: „przed wykonaniem/pobraniem/aktywacją” oznacza **zgodę przed działaniem** (pre-action authorisation: asystent wstrzymuje działanie), a „przed merge” oznacza **akceptację przed merge** (merge approval: asystent przygotowuje zmianę na gałęzi i ją oznacza).

Zgoda musi wskazywać działanie, parametry, zasoby i zakres. „Zajmij się projektem” nie upoważnia automatycznie do wszystkich działań w tabeli. Nie pytaj drugi raz o to samo, jeśli otrzymane upoważnienie nadal obejmuje działanie, a narzędzie nie wymaga potwierdzenia przy wykonaniu. Rozszerzenie zakresu wymaga nowej decyzji.

Gdy brak odpowiedzi, nie wykonuj działania wymagającego zatwierdzenia. Kontynuuj niezależną, dozwoloną pracę. Pokazuj człowiekowi rzeczywiste parametry i skutki, nie tylko zapewnienie asystenta.

## English

**Template:** map roles to named people before adoption. Drafting is not permission to execute or deploy.

Low-risk local edits may proceed within the task, with normal merge review. Adding, upgrading or removing dependencies, or changing registry configuration, needs registry checks and version justification; downloads/installation outside existing authorisation and install scripts require approval before execution. Running the project's test command and adding tests is allowed within the task. Removing or weakening tests requires the control owner's decision, except tests removed together with the code they cover and noted in the review. Changes to authentication/authorisation mechanisms, roles or cryptography, CI, infrastructure and agent configuration need explicit scope and human approval before activation, privilege expansion and merge. Data transfer or publication requires exact content and recipient authorisation. Deletion, deployment, payments and production actions follow tool and organisational approval requirements.

In `AGENTS.md`, "before execution/installation/activation" means pre-action authorisation (the assistant pauses) and "before merge" means merge approval (the assistant prepares the change on a branch and flags it). An approval names the action, parameters, resources and scope. Honour an existing specific authorisation without repeating the same question unless an action-time confirmation is required. Scope expansion requires a new decision. No response means no execution of the gated action; continue independent authorised work. Reviewers should see actual parameters and effects.
