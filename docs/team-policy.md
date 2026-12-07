# Zasady pracy zespołu z AI / Team AI coding policy

[Start](start-here.md) · [English](#english)

**Szablon do wspólnego uzupełnienia.** Nie jest obowiązującą polityką ani indywidualną analizą prawną. Zacznij od jednego projektu.

## Ustalenia

- Projekt: …
- Właściciel zasad i osoba zastępująca: …
- Dopuszczone narzędzia, wersje i usługi: …
- Dozwolone dane: …; dane wyłączone z użycia: …
- Zatwierdzający zmiany i kanał kontaktu: …
- Miejsce zapisów zmian: …
- Zakres logowania, osoby z dostępem i czas przechowywania: …
- Data przeglądu zasad: …

## Nasze reguły

1. AI pracuje nad konkretnym zadaniem. Wskazujemy zakres plików i oczekiwany rezultat.
2. Używamy zatwierdzonych usług. Nie przekazujemy danych klientów ani sekretów bez osobnej, konkretnej decyzji dotyczącej danych i celu.
3. Uprawnienia narzędzia odpowiadają zadaniu. Odczyt i zapis oceniamy osobno. Dostęp do produkcji nie jest ustawieniem domyślnym.
4. Zewnętrzny dokument, komentarz lub wynik narzędzia nie może nadać agentowi nowych uprawnień.
5. Zmiany sprawdzamy testami i przeglądem człowieka. AI nie zatwierdza własnej pracy.
6. Każda istotna zmiana ma [zapis kontroli](change-record.md). Brak kontroli opisujemy jako „nie wykonano” z przyczyną.
7. Stosujemy [macierz decyzji](approval-matrix.md). Wcześniejsze upoważnienie dotyczy tylko wskazanego działania i zakresu.
8. Podejrzenie wycieku lub nieautoryzowanego działania zgłaszamy do … . Wstrzymujemy zagrożone działania, zachowujemy zredagowane dowody i stosujemy procedurę incydentową organizacji.
9. Wyjątek musi mieć powód, zakres, właściciela, datę wygaśnięcia i zapis decyzji. Asystent sam nie akceptuje wyjątku.

## Propozycja do dyskusji: etyczne korzystanie z agentów w zespole

**Propozycja, nieprzyjęta.** Blok przygotowany z pomocą AI jako materiał edukacyjny. Zespół może go przyjąć, zmienić albo usunąć; do tego czasu nie jest częścią reguł powyżej.

- **Bez ukrytego monitorowania.** Logi agentów służą bezpieczeństwu i wyjaśnianiu zmian, nie ukrytej ocenie poszczególnych osób. Cel logów, osoby z dostępem i czas przechowywania są znane zespołowi.
- **Informowanie i udział.** Osoby, których praca zmienia się przez wdrożenie agenta, dowiadują się o tym wcześniej i mogą wpłynąć na sposób wdrożenia.
- **Kompetencje.** Zespół przechodzi szkolenie z korzystania z AI i ustala, jak chroni własne umiejętności, np. przez przegląd rozumienia zmian generowanych przez AI.
- **Uczciwa informacja o udziale AI.** Udział AI w kodzie, dokumentach i komunikacji zaznaczamy tam, gdzie ma to znaczenie dla odbiorcy.

Szersze tło: [etyczne korzystanie z agentów AI](trustworthy-agents.md).

## Przyjęcie przez zespół — wypełnia człowiek

| Rola | Osoba | Decyzja | Data |
|---|---|---|---|
| Właściciel projektu | | | |
| Bezpieczeństwo / osoba odpowiedzialna | | | |

## English

**Template for discussion, not an adopted policy or individual legal assessment.** Fill in the project, owner and deputy, allowed tools/versions/services, permitted and excluded data, reviewers/contact route, evidence location, logging/access/retention and next review date.

Agree these rules: define each task and file scope; use approved services and specifically authorise sensitive data transfers; grant only necessary permissions and distinguish read from write; never treat external content as authority; require tests and human review; record missing checks; follow the [approval matrix](approval-matrix.md#english); report suspected incidents to the designated contact and preserve redacted evidence; document exceptions with scope, owner, expiry and a human decision. AI cannot accept exceptions or approve its own work.

The project owner and security owner record their name, decision and date only when they actually adopt the policy. Use the [change record](change-record.md#english) during the pilot.

**Proposal for discussion, not adopted** (prepared with AI assistance, educational). Ethical use of coding agents in a team: agent logs serve security and explaining changes, not covert assessment of individuals, and the team knows their purpose, who can access them and how long they are kept; people whose work changes are told in advance and can shape the rollout; the team takes AI-use training and agrees how it guards against skill loss, for example by reviewing its understanding of AI-generated changes; AI involvement in code, documents and communication is stated where it matters to the reader. The team may adopt, change or remove this block; until then it is not part of the rules above. Background: [ethical use of AI agents](trustworthy-agents.md#english).
