# Zacznij tutaj / Start here

[Powrót](../README.md) · [English](#english)

## Nie programuję. Czy to dla mnie?

Tak. Jeśli zlecasz pracę z AI, oceniasz jej wynik albo kierujesz zespołem, potrzebujesz wiedzieć, o co zapytać. Nie musisz instalować programu, zakładać nowego konta ani podłączać firmowych danych.

1. Przeczytaj [słownik](glossary.md): agent, uprawnienie, test i zatwierdzenie.
2. Zrób [pierwsze ćwiczenie](labs.md). Możesz odpowiedzieć na kartce, bez AI.
3. Przy kolejnym zadaniu zapytaj: **Co zmieniono? Jak to sprawdzono? Czego nie sprawdzono? Kto podejmuje decyzję?**

Pierwszy sukces: umiesz wskazać, dlaczego zdanie „wszystko jest bezpieczne” nie jest wynikiem testu. Odpowiedź powinna wskazywać konkretną kontrolę i jej rezultat.

## Korzystam z asystenta do kodowania

1. Otwórz [przykład](../examples/README.md) w osobnym folderze, bez firmowych danych i kont produkcyjnych.
2. Uruchom podane testy. Zapisz rzeczywisty wynik.
3. Przeczytaj instrukcje instalacji i [test wczytania zasad](tool-compatibility.md). Nie nadpisuj istniejącego `AGENTS.md` bez porównania treści. Ustawienia narzędzia skonfiguruj według [minimalnej konfiguracji](tool-configuration.md): to one, a nie instrukcje, ograniczają skutki błędu.
4. Zleć tylko opisaną zmianę. Obejrzyj różnice w plikach, wyniki testów i podsumowanie asystenta.
5. Uzupełnij [krótki zapis zmiany](change-record.md). Pola zatwierdzenia pozostają puste, aż człowiek podejmie decyzję.

Nie wiesz, czym jest terminal? Wykonaj ścieżkę bez kodowania albo poproś techniczną osobę o wspólne przejście przykładu. Terminal to okno do wpisywania poleceń; nie jest wymagany do części edukacyjnej.

## Prowadzę zespół

Zacznij od jednego projektu i jednego narzędzia. Wspólnie wypełnijcie [politykę](team-policy.md) i [macierz decyzji](approval-matrix.md). Wybierzcie osobę zatwierdzającą. Spiszcie używane narzędzia w [rejestrze systemów AI](ai-systems-register.md). Zróbcie [pilotaż](pilot-and-roadmap.md), zanim rozszerzycie zasady na całą organizację.

Agent rozmawia z ludźmi, przygotowuje decyzje o nich albo przetwarza ich dane? Zobacz [etyczne użycie agentów AI](trustworthy-agents.md) (projekt).

## English

You can use this kit without programming or installing anything. Read the [glossary](glossary.md), complete the [paper-based labs](labs.md#english), then ask four questions about the next AI-assisted task: **What changed? What was checked? What was not checked? Who decides?** Your first success is distinguishing a reassuring sentence from an actual check result.

For coding: open the [example](../examples/README.md#english) in an isolated folder without company data; run its tests; follow the [loading check](tool-compatibility.md#english); apply the [minimum tool configuration](tool-configuration.md#english); request only the specified change; inspect the diff and test output; complete a [change record](change-record.md#english). Compare existing instructions before installing new ones. Leave approval fields blank until a human decides.

Team leads: start with one project and one assistant, agree a [policy](team-policy.md#english) and [approval matrix](approval-matrix.md#english), name a reviewer, list the tools in use in the [AI systems register](ai-systems-register.md#english) and run a [pilot](pilot-and-roadmap.md#english). If an agent talks to people, prepares decisions about them or handles their data, see [ethical use of AI agents](trustworthy-agents.md#english) (draft). Nontechnical readers may do the paper exercise or work through the code example with a technical colleague.
