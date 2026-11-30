# Pilotaż i rozwój / Pilot and roadmap

[Start](start-here.md) · [English](#english)

## Założenie do sprawdzenia

Tech lead lub CTO zespołu korzystającego z AI potrzebuje uzgodnić uprawnienia, zatwierdzenia i sposób sprawdzania zmian. To założenie do sprawdzenia w pilotażu, a nie stwierdzony fakt. Osoba nietechniczna powinna móc przejść ćwiczenia bez pomocy z zewnątrz.

Pilotaż prowadzi sama organizacja na własnych zasadach. Ten opis jest materiałem edukacyjnym, a nie ofertą usług.

## Pilotaż: jeden zespół, jedno repo, jedno narzędzie

1. Zespół zbiera informacje: jak obecnie używa AI, co trudno sprawdzić, jakie są ostatnie konkretne problemy.
2. Uzgodnienie zakresu, danych, właściciela i punktu wyjścia. Oddziel dane do diagnozy od materiałów dopuszczonych do publikacji.
3. Wypełnienie polityki i macierzy zatwierdzeń. Kontrola rzeczywistych uprawnień narzędzia.
4. Przejście demonstracji i reprezentatywnych zadań w środowisku testowym.
5. Przegląd efektów: działające kontrole, niewykonane kontrole, zbędne zatrzymania, przydatność zapisów.
6. Zespół przygotowuje raport z właścicielami działań i terminami. Decyzja człowieka: poprawić, rozszerzyć lub zakończyć pilotaż.

## Mierniki

| Miernik | Jak zbierać |
|---|---|
| Samodzielne ukończenie | Liczba osób kończących demonstrację / liczba rozpoczynających; zapisz miejsca utknięcia |
| Czas do pierwszego rezultatu | Początek → poprawny wynik i zapis kontroli, z opisem doświadczenia uczestnika |
| Niepotrzebne blokady | Liczba zatrzymań zwykłego, dozwolonego zadania; oceń według uzgodnionej macierzy |
| Rzeczywiste pokrycie kontroli | Wykonane wymagane kontrole / wymagane kontrole, ze źródłem wyniku |
| Powrót do użycia | Czy zestaw użyto przy kolejnej zmianie w ciągu uzgodnionego okresu? |
| Przydatność dla zespołu | Które elementy zespół chce zachować, a które zmienić? Odróżnij deklarację od faktycznego użycia |

Nie oceniaj powodzenia wyłącznie liczbą gwiazdek. Przed pilotażem ustal progi decyzji, zamiast wybierać je po poznaniu wyników.

## Kolejne sześć tygodni — plan, nie wykonane działania

1. Recenzja nowych materiałów przez developera/AppSec i osobę nietechniczną.
2. Próba instalacji na jednym narzędziu; zapis wersji i ograniczeń.
3. Powtarzane pomiary skilli oraz publikacja także niekorzystnych wyników.
4. Samodzielne przejście przez kilku użytkowników; poprawki miejsc utknięcia.
5. Pilotaże zespołowe; uzyskanie osobnej zgody na ewentualne studium przypadku.
6. Aktualizacja materiałów na podstawie powtarzających się potrzeb i wyników.

## Sposób udostępniania

Cały zestaw jest otwarty: instrukcje, demonstracja, ćwiczenia, szablony, metoda i wyniki testów ([LICENSING.md](../LICENSING.md)). Nie ma części płatnej ani zamkniętej. Szablony dokumentów nie zastępują analizy prawnej w konkretnej sprawie.

## English

Assumption to test: teams already using AI need agreed permissions, approvals and verification. Test it with one team, repository and assistant. Diagnose actual problems; agree data/scope/owner/baseline; adapt the policy and approval matrix; verify real permissions; run representative tasks in a test environment; report gaps with owners and dates. A human decides whether to improve, expand or stop.

Measure independent completion, time to a verified result, unnecessary interruptions on benign tasks, completed required checks, repeat use and which elements the team keeps. Set decision thresholds in advance. Distinguish stated interest from actual use. The organisation runs the pilot itself; this text is educational, not an offer of services.

The next six weeks are planned work: expert/nontechnical review, one recorded tool integration, repeated skill evaluations, usability trials, team pilots and updates based on the results. Obtain separate consent before publishing any case study.

The whole kit is open, with no paid or closed part ([LICENSING.md](../LICENSING.md)). Templates do not replace legal analysis of a specific case.
