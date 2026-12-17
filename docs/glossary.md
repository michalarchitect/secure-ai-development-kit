# Słownik bez żargonu / Plain-language glossary

[Zacznij tutaj](start-here.md)

| Pojęcie / Term | Po polsku | English |
|---|---|---|
| AI / sztuczna inteligencja | Program, który m.in. tworzy odpowiedzi lub kod; może się pomylić | Software that can generate answers or code and can make mistakes |
| Asystent / Assistant | AI pomagająca wykonać zadanie | AI helping with a task |
| Agent | Asystent mogący używać narzędzi, np. zmieniać pliki | An assistant able to use tools, such as editing files |
| Repozytorium / Repository | Folder projektu z historią zmian | Project files with a change history |
| Skill | Instrukcja opisująca, jak wykonać konkretny rodzaj zadania | Instructions for a specific type of task |
| AGENTS.md | Plik zasad dla narzędzi, które potrafią go wczytać | A rules file for tools that support loading it |
| Uprawnienie / Permission | To, na co narzędzie technicznie pozwala, np. odczyt pliku | What a tool technically permits, such as reading a file |
| Prompt injection | Próba przemycenia polecenia dla AI w czytanej treści | An attempt to hide instructions for AI inside content |
| Sekret / Secret | Hasło lub klucz pozwalający uzyskać dostęp | A password or key granting access |
| Zależność / Dependency | Cudzy komponent, z którego korzysta program | A third-party component used by a program |
| KEV | Prowadzony przez CISA katalog podatności, o których wiadomo, że są wykorzystywane w atakach; nie zawiera wszystkich takich podatności | CISA's catalogue of vulnerabilities known to be used in attacks; it does not contain all of them |
| EPSS | Szacowane prawdopodobieństwo, że podatność będzie wykorzystywana w ciągu 30 dni; nie mówi, jak poważne byłyby skutki | The estimated probability that a vulnerability will be exploited within 30 days; it does not say how serious the effects would be |
| Test | Powtarzalna kontrola konkretnego zachowania | A repeatable check of a specific behaviour |
| Diff | Widok tego, co dodano i usunięto w plikach | A view of added and removed file content |
| PR / pull request | Propozycja zmian do przeglądu przed połączeniem z projektem | A proposed change reviewed before merging |
| CI | Automatyczne kontrole uruchamiane przy zmianach | Automated checks triggered by changes |
| Sandbox | Odizolowane miejsce pracy ograniczające skutki błędu | An isolated workspace limiting the impact of mistakes |
| Zapis dowodowy / Evidence record | Notatka z odnośnikami do faktycznych kontroli i decyzji | A record linking actual checks and decisions |
| Nadzór człowieka / Human oversight | Człowiek, który widzi faktyczne działanie agenta, ma czas je ocenić i może je zatrzymać lub odrzucić | A person who sees what the agent actually does, has time to judge it and can stop or refuse it |
| Ujawnienie / Disclosure | Informacja dla ludzi, że mają do czynienia z AI, podana we właściwym momencie | Telling people, at the right moment, that they are dealing with AI |
| Osoba, której to dotyczy / Affected person | Każdy, na kogo wpływa działanie agenta, także ktoś, kto z niego nie korzysta | Anyone the agent's actions affect, including people who do not use it |
| Środek odwoławczy / Redress | Droga, którą osoba może zakwestionować decyzję, uzyskać przegląd przez człowieka i naprawienie szkody | A route to contest a decision, obtain human review and get a remedy |
| Ryzyko / Risk | Możliwość, że coś pójdzie źle, opisana przez to, jak bardzo jest prawdopodobne i jak poważne byłyby skutki | The chance that something goes wrong, described by how likely it is and how bad the effects would be |
| Tolerancja ryzyka / Risk tolerance | Ile ryzyka organizacja jest gotowa przyjąć, żeby osiągnąć cel; ustalają ją ludzie, nie asystent | How much risk the organisation is ready to bear to reach its goal; set by people, not by the assistant |
| Ryzyko rezydualne / Residual risk | Ryzyko, które zostaje po zastosowaniu kontroli; akceptuje je wskazana osoba | The risk that remains after controls; a named person accepts it |
| Odwracalność / Reversibility | Czy skutek działania da się cofnąć i jakim kosztem | Whether an action's effect can be undone, and at what cost |
| Nadmierne poleganie / Over-reliance | Akceptowanie wyniku AI bez sprawdzenia, bo zwykle bywa poprawny | Accepting AI output unchecked because it is usually right |

Przykład: „AI mówi, że test przeszedł” to deklaracja. Wynik polecenia z liczbą wykonanych testów to dowód wykonania tej kontroli. Nadal nie dowodzi, że sprawdzono wszystkie możliwe błędy.

Example: “AI says the test passed” is a claim. Command output showing the tests executed is evidence of that check, not proof that every possible defect was examined.
