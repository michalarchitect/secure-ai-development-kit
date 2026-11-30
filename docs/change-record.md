# Krótki zapis zmiany / Short change record

[Start](start-here.md) · [Pełny szablon](../skills/change-evidence/evidence-template.md) · [English](#english)

Skopiuj poniższy formularz do opisu propozycji zmiany. Wpisuj fakty. „Nie wykonano” jest uczciwym wynikiem, ale nie oznacza zgody na pominięcie wymaganej kontroli.

- Zadanie i oczekiwany rezultat: …
- Co zmieniono i w jakich plikach: …
- Wersja kodu / identyfikator propozycji: …
- Narzędzie AI i wersja modelu (lub „niedostępna”): …
- Wersja zasad i skilli: …
- Dane i uprawnienia objęte zmianą: …

| Kontrola | Polecenie / narzędzie i wersja | Faktyczny wynik | Odnośnik do wyniku | Jeśli niewykonana: przyczyna |
|---|---|---|---|---|
| Testy | | | | |
| Skan sekretów | | | | |
| Przegląd zmienionych plików | | | | |
| Inne kontrole wymagane w projekcie | | | | |

- Otwarte problemy: …
- Ryzyka proponowane do akceptacji (nie zaakceptowane przez AI): …
- Czy użyto nowej usługi lub zależności: …
- Co musi sprawdzić recenzent: …

**Wypełnia człowiek:**

| Zakres zatwierdzenia | Rola | Osoba | Decyzja | Data |
|---|---|---|---|---|
| | | | | |

Nie wklejaj sekretów, pełnych dokumentów klientów ani całych rozmów. Dowód powinien mieć ograniczony dostęp, jeśli zawiera informacje wewnętrzne.

## English

Copy the form into the proposed change. Record task, expected outcome, changed files, code version/change ID, assistant/model version (or unavailable), instruction version, affected data and permissions.

For each test, secret scan, diff review and project-required check record command/tool/version, actual result, output reference and reason if not run. List open issues, risks proposed for acceptance, new services/dependencies and reviewer questions. A missing check is not permission to waive it. Humans alone fill approval scope, role, name, decision and date. Exclude secrets, customer documents and full conversations. Restrict access to internal evidence. [Full template](../skills/change-evidence/evidence-template.md).
