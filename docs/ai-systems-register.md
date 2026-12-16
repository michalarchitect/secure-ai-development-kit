# Rejestr systemów AI / AI systems register

[Start](start-here.md) · [English](#english)

**Szablon do uzupełnienia przez organizację.** Pomaga odpowiedzieć na proste pytanie: z jakich systemów AI korzystamy, kto za nie odpowiada i na co im pozwalamy. Obejmuje też funkcje AI wbudowane w inne programy. Zakres pól przygotowano z uwzględnieniem punktów 2.1 i 2.2 rekomendacji Pełnomocnika Rządu do Spraw Cyberbezpieczeństwa nr 2026/67a/15 ([źródło](../SOURCES.md#polish-national-sources)), której stosowanie jest dobrowolne.

> **Materiał edukacyjny, nie porada prawna.** Wpis w rejestrze nie oznacza, że system jest bezpieczny ani że spełnia wymagania prawa.

## Jak korzystać

1. Prowadź jeden rejestr dla organizacji lub zespołu. Wskaż osobę, która go utrzymuje.
2. Zacznij od systemów, które mają dostęp do danych niepublicznych albo mogą wykonywać działania. Resztę dopisuj stopniowo.
3. Wypełnij kartę raz dla systemu, nie dla każdej zmiany w kodzie. Asystent kodujący nie dopisuje do rejestru sam z siebie.
4. Nieznane pole oznacz „nieustalone”. Nie zgaduj wersji modelu ani miejsca przetwarzania.
5. Aktualizuj kartę po zmianie modelu, dostawcy, danych, integracji lub uprawnień oraz w dniu przeglądu.
6. Ogranicz dostęp do rejestru, bo pokazuje integracje i uprawnienia. Nie wpisuj sekretów.

## Zestawienie

Wiersz AI-00 jest fikcyjnym przykładem. Usuń go przed użyciem.

| ID | System | Właściciel | Najwyższa klasa danych | Poziom ryzyka | Status | Następny przegląd |
|---|---|---|---|---|---|---|
| AI-00 (przykład) | asystent kodujący w edytorze | kierownik zespołu A | C2 wewnętrzne | średni | dopuszczony z ograniczeniami | 2027-03-01 |
| … | … | … | … | … | … | … |

**Statusy:** zgłoszony · dopuszczony · dopuszczony z ograniczeniami · niedopuszczony · wycofany. Klasy danych możesz wziąć z [szablonu polityki](ai-contract-and-policy-templates.md#5-klasy-danych).

## Karta systemu

| Pole | Wartość do uzupełnienia |
|---|---|
| ID, nazwa i przeznaczenie | … |
| Samodzielny system czy funkcja wbudowana w inny program (jaki) | … |
| Właściciel i osoba zastępująca | … |
| Dostawca, plan lub umowa | … |
| Model i wersja (jeśli dostępne) | … |
| Gdzie i jak przetwarzane są dane (region, infrastruktura własna lub dostawcy) | … |
| Kategorie danych dozwolone i wyłączone | … |
| Przechowywanie danych u dostawcy; użycie danych do trenowania | … |
| Integracje: wtyczki, serwery MCP, konektory, API | … |
| Uprawnienia: odczyt, zapis, działania na zewnątrz ([macierz uprawnień](../skills/agent-permissions/permission-matrix-template.md)) | … |
| Kto może zatrzymać system i odebrać mu dostęp, w jaki sposób | … |
| Osoby, na które system wpływa | … |
| Poziom ryzyka i odnośnik do oceny ([ocena ryzyka](risk-management.md)) | … |
| Co zrobimy, gdy usługa przestanie działać lub zmieni warunki | … |
| Plan wycofania: dane, konta, integracje | … |

## Narzędzie spoza rejestru

Niezatwierdzone użycie AI (tzw. shadow AI) często oznacza, że ktoś miał potrzebę, której nie obsłużono. Zacznij od rozmowy, nie od kary.

1. Wstrzymaj przekazywanie danych organizacji do tego narzędzia.
2. Ustal, jakie dane już tam trafiły. Jeśli były to dane niepubliczne, osobowe lub sekrety, uruchom [procedurę incydentową](incident-runbook.md).
3. Dodaj narzędzie do rejestru ze statusem „zgłoszony”.
4. Oceń je i dopuść, dopuść z ograniczeniami albo nie dopuszczaj. Wskaż zatwierdzone narzędzie, które odpowiada na tę samą potrzebę.

Rejestr nie wykrywa takich narzędzi. Techniczne wykrywanie i blokowanie należy do zabezpieczeń organizacji.

## Wypełnia człowiek

| ID systemu | Decyzja o dopuszczeniu i ograniczenia | Rola | Osoba | Data |
|---|---|---|---|---|
| | | | | |

Asystent AI może przygotować projekt karty. Nie ustala statusu, nie przyjmuje ryzyka i nie wypełnia tej tabeli.

## English

**Template for the organisation to complete.** It answers a simple question: which AI systems do we use, who is responsible for them and what are they allowed to do? It includes AI features built into other software. The fields take into account points 2.1 and 2.2 of recommendation 2026/67a/15 of the Polish Government Plenipotentiary for Cybersecurity ([source](../SOURCES.md#polish-national-sources)), which is voluntary.

> **Educational material, not legal advice.** An entry in the register does not mean that a system is secure or meets legal requirements.

**How to use it.** Keep one register per organisation or team, with a named maintainer. Start with systems that can reach non-public data or take actions. Fill in a card once per system, not per code change; a coding assistant does not add entries on its own initiative. Mark unknown fields "not established" instead of guessing a model version or processing location. Update the card when the model, provider, data, integrations or permissions change, and on the review date. Restrict access, because the register shows integrations and permissions, and never enter secrets.

**Overview table:** ID, system, owner, highest data class, risk level, status, next review. Statuses: requested, approved, approved with limits, not approved, withdrawn. Row AI-00 in the Polish table is a fictional example; remove it before use.

**System card:**

| Field | Value |
|---|---|
| ID, name and purpose | … |
| Stand-alone system or feature built into other software (which) | … |
| Owner and deputy | … |
| Provider, plan or contract | … |
| Model and version (if available) | … |
| Where and how data is processed (region, own or provider infrastructure) | … |
| Permitted and excluded data categories | … |
| Retention by the provider; use of data for training | … |
| Integrations: plugins, MCP servers, connectors, APIs | … |
| Permissions: read, write, external actions ([permission matrix](../skills/agent-permissions/permission-matrix-template.md)) | … |
| Who can stop the system and revoke its access, and how | … |
| People affected by the system | … |
| Risk level and link to the assessment ([risk assessment](risk-management.md#english)) | … |
| What we do if the service stops or its terms change | … |
| Withdrawal plan: data, accounts, integrations | … |

**A tool that is not in the register** (shadow AI) often points to an unmet need, so start with a conversation, not a penalty. Pause sending the organisation's data to it; establish what data has already gone there and start the [incident runbook](incident-runbook.md#english) if it was non-public data, personal data or secrets; add the tool as "requested"; then approve it, approve it with limits or do not approve it, and point to an approved tool that meets the same need. The register does not detect such tools; technical detection and blocking belong to the organisation's security controls.

**Human decision only.** A named person records the approval decision and its limits, with role, name and date. An AI assistant may draft a card. It does not set the status, accept risk or fill in the decision table.
