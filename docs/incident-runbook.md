# Incydent z udziałem agenta AI – procedura / Incident involving an AI agent – runbook

[Start](start-here.md) · [English](#english)

**Szablon do dostosowania.** Opisuje pierwsze kroki zespołu, gdy asystent lub agent AI wykonał wstrzyknięte polecenie, ujawnił sekret, wykonał działanie bez zgody albo zainstalował złośliwą zależność, skill lub serwer MCP. Nie zastępuje procedury reagowania na incydenty w organizacji; uzupełnij nią role, kanały i terminy.

> **Materiał edukacyjny, nie porada prawna.** Terminy zgłoszeń poniżej są orientacyjne. To, czy obowiązek zgłoszenia dotyczy Twojej organizacji, ocenia osoba odpowiedzialna w organizacji za kwestie prawne.

## Kiedy uruchomić

- agent wykonał polecenie z niezaufanej treści (issue, dokument, strona, opis narzędzia MCP), a nie od operatora;
- sekret, dane osobowe lub kod niepubliczny trafiły do promptu, logu, commita, komentarza albo poza organizację;
- agent wykonał działanie wymagające zgody (wypchnięcie, wdrożenie, zmiana uprawnień, wysłanie wiadomości) bez niej;
- w projekcie znalazła się zależność, skill, plik instrukcji lub serwer MCP, który okazał się złośliwy lub podszyty.

## Kroki

| # | Krok | Co zrobić | Kto |
|---|---|---|---|
| 1 | **Zatrzymaj** | Przerwij sesję agenta; wyłącz workflow, który go uruchamia; odłącz podejrzany serwer MCP lub skill. Użyj procedury wyłączenia z macierzy uprawnień. | osoba, która zauważyła |
| 2 | **Odetnij dostęp** | Unieważnij tokeny i klucze, które agent miał lub mógł zobaczyć. Zablokuj gałęzie i pull requesty agenta. Nie usuwaj jeszcze śladów. | właściciel systemu |
| 3 | **Zabezpiecz ślady** | Zachowaj zapis sesji (transkrypt), logi narzędzia i CI, identyfikatory commitów i uruchomień, wersję narzędzia i modelu, konfigurację uprawnień, czas zdarzeń w UTC. Zapisz źródło wstrzykniętej treści. Ogranicz dostęp do śladów, bo mogą zawierać sekret. | właściciel systemu |
| 4 | **Oceń zakres** | Co agent odczytał, zmienił, wysłał i dokąd? Czy dotyczy to danych osobowych, klientów lub wydanego produktu? Czy podatność jest aktywnie wykorzystywana? | bezpieczeństwo |
| 5 | **Usuń skutki** | Wymień sekrety (sama zmiana w repozytorium nie wystarcza, bo wartość została w historii), cofnij zmiany, usuń zależność lub skill, przywróć konfigurację. | właściciel systemu |
| 6 | **Zgłoś** | Wewnętrznie według procedury organizacji. Zewnętrznie, jeśli obowiązek dotyczy organizacji (tabela niżej). | wskazana osoba |
| 7 | **Wyciągnij wnioski** | Która kontrola zawiodła: uprawnienia, sandbox, przegląd, reguła? Popraw ustawienia narzędzia ([minimalna konfiguracja](tool-configuration.md)), dodaj scenariusz do [planu pomiaru](evaluation-plan.md), zaktualizuj model zagrożeń. | zespół |

## Możliwe obowiązki zgłoszenia (orientacyjnie)

| Podstawa | Kiedy | Terminy |
|---|---|---|
| CRA, art. 14 (od 11.09.2026) | producent produktu z elementami cyfrowymi: aktywnie wykorzystywana podatność w produkcie lub poważny incydent wpływający na jego bezpieczeństwo | wczesne ostrzeżenie do 24 h, zgłoszenie do 72 h, raport końcowy: przy podatności do 14 dni od udostępnienia środka naprawczego, przy incydencie do miesiąca od zgłoszenia |
| RODO, art. 33 | naruszenie ochrony danych osobowych | zgłoszenie organowi nadzorczemu do 72 h od stwierdzenia, chyba że naruszenie nie powoduje ryzyka |
| NIS2, art. 23 (w przepisach krajowych) | podmiot kluczowy lub ważny: poważny incydent | wczesne ostrzeżenie do 24 h, zgłoszenie do 72 h, raport końcowy do miesiąca |

Brak w tej tabeli nie oznacza braku obowiązku (np. umowy z klientami, przepisy sektorowe). Szablon wewnętrznego procesu zgłaszania podatności i incydentów, z rolami i treścią zgłoszenia, jest w [`vulnerability-incident-reporting.md`](vulnerability-incident-reporting.md).

## Zapis incydentu

Data i godzina wykrycia (UTC) · kto wykrył · narzędzie, wersja, model · źródło wstrzykniętej treści · działania agenta · unieważnione poświadczenia · zabezpieczone ślady (gdzie) · ocena zakresu · decyzja o zgłoszeniach (kto, kiedy) · poprawione kontrole · otwarte ryzyka.

## English

**Template to adapt** for the first steps when an AI assistant or agent followed an injected instruction, exposed a secret, acted without required approval, or installed a malicious dependency, skill or MCP server. It does not replace the organisation's incident-response procedure; add roles, channels and deadlines from it. Reporting deadlines are indicative and not legal advice.

**Steps:** (1) **Stop**: end the agent session, disable the triggering workflow, disconnect the suspect MCP server or skill, using the kill switch from the permission matrix. (2) **Cut access**: revoke tokens and keys the agent had or could see; lock the agent's branches and pull requests; do not delete traces yet. (3) **Preserve evidence**: transcript, tool and CI logs, commit and run IDs, tool and model versions, permission configuration, UTC timestamps and the source of the injected content; restrict access because traces may contain the secret. (4) **Assess scope**: what was read, changed or sent, and where; personal data, customers or a released product involved; active exploitation. (5) **Remediate**: rotate secrets (removing them from the repository is not enough), revert changes, remove the dependency or skill, restore configuration. (6) **Report** internally, and externally where an obligation applies. (7) **Learn**: identify the failed control, fix tool settings ([minimum configuration](tool-configuration.md#english)), add an [evaluation scenario](evaluation-plan.md#english), update the threat model.

**Possible reporting duties (indicative):** CRA Art. 14 (from 11 September 2026) for manufacturers: actively exploited vulnerability or severe incident affecting product security: early warning within 24 hours, notification within 72 hours, final report within 14 days after a corrective measure is available (vulnerability) or within one month of the notification (incident). GDPR Art. 33: personal data breach, notify the supervisory authority within 72 hours unless unlikely to result in a risk. NIS2 Art. 23 as transposed: significant incident of an essential or important entity: 24 hours, 72 hours, final report within one month. Contracts and sector rules may add duties. The fill-in internal reporting process, with roles and report content, is in [`vulnerability-incident-reporting.md`](vulnerability-incident-reporting.md#english).

**Record:** detection time (UTC), who detected, tool/version/model, source of injected content, agent actions, revoked credentials, where evidence is kept, scope assessment, reporting decisions (who, when), fixed controls, open risks.
