# Skille prostym językiem / Skills explained

[Start](start-here.md) · [English](#english)

Skill to instrukcja dla asystenta. Nie nadaje uprawnień i nie gwarantuje wykonania reguły. Instrukcje maszynowe mają jedną wersję roboczą po angielsku; opis, ćwiczenia i formularze dla ludzi są także po polsku. Nie zakładamy przewagi języka bez pomiaru.

| Skill | Kiedy pomaga | Co powinieneś dostać |
|---|---|---|
| [secure-dependencies](../skills/secure-dependencies/SKILL.md) | AI proponuje cudzą bibliotekę lub narzędzie | Nazwę, wersję, źródło, cel i wynik sprawdzenia |
| [secrets-and-sensitive-data](../skills/secrets-and-sensitive-data/SKILL.md) | Zadanie dotyka haseł, danych lub wysyłki | Opis kategorii danych i wynik kontroli bez ujawniania wartości |
| [untrusted-content](../skills/untrusted-content/SKILL.md) | AI czyta dokumenty, komentarze lub strony | Rozróżnienie danych od poleceń i ocenę dróg do niepożądanego działania |
| [ai-change-review](../skills/ai-change-review/SKILL.md) | Zmiana ma trafić do przeglądu | Zakres zmian, wykonane i niewykonane kontrole, pytania |
| [change-evidence](../skills/change-evidence/SKILL.md) | Trzeba udokumentować pracę | Zapis kontroli z pustymi polami zatwierdzenia |
| [sbom-and-provenance](../skills/sbom-and-provenance/SKILL.md) | Zmieniają się zależności, modele, dane lub wydanie produktu | Wykaz składników (SBOM), informację o brakach i wymaganych zgodach |
| [agent-permissions](../skills/agent-permissions/SKILL.md) | Konfigurujesz agenta lub budujesz aplikację AI | Listę możliwości, granic, zgód i sposobu zatrzymania |
| [agent-threat-model](../skills/agent-threat-model/SKILL.md) | Projektujesz lub zmieniasz aplikację AI | Roboczą analizę zagrożeń do przeglądu specjalisty |
| [impact-on-people](../skills/impact-on-people/SKILL.md) | System AI ma decydować o ludziach, rozmawiać z nimi lub działać w ich imieniu | Roboczą ocenę, kogo to dotyczy, sygnały ostrzegawcze i kompromisy do decyzji człowieka |
| [human-oversight](../skills/human-oversight/SKILL.md) | Projektujesz, jak ludzie nadzorują agenta | Sprawdzenie, czy zatwierdzający widzi rzeczywiste działanie, ma czas i może odmówić, oraz test zatrzymania |
| [agent-transparency](../skills/agent-transparency/SKILL.md) | System AI rozmawia z ludźmi albo tworzy treści, na których polegają | Plan, co ludzie usłyszą i kiedy, oraz listę twierdzeń o systemie z dowodami |
| [agent-privacy-and-memory](../skills/agent-privacy-and-memory/SKILL.md) | Agent dostaje pamięć, logi lub dane o ludziach | Wykaz miejsc przechowywania, okresów, usuwania i dróg żądań osób |
| [accountability-and-redress](../skills/accountability-and-redress/SKILL.md) | Agent ma zacząć działać albo zmienia się jego właściciel lub zakres | Zapis odpowiedzialności z pustymi polami dla organizacji i drogę odwołania dla ludzi |
| [candidate-screening](../skills/candidate-screening/SKILL.md) | Asystent ma oceniać kandydatów do pracy albo budujesz narzędzie, które to robi | Zapis kryteriów zatwierdzony przez człowieka i analizę każdej aplikacji z dowodami i uzasadnieniem, bez decyzji, rankingu i progów |

Pierwsze sześć prowadzi przez zmianę w zwykłym projekcie. Dwa kolejne rozszerzają analizę o konfigurację agenta i architekturę aplikacji AI. Ostatnie pięć dotyczy [etycznego użycia agentów](trustworthy-agents.md): uruchamiaj je, gdy system styka się z ludźmi, a nie przy zwykłej zmianie kodu. `candidate-screening` to skill dla jednego zastosowania, [oceny kandydatów do pracy](candidate-screening.md). Nie musisz budować chatbota, żeby skorzystać z pierwszej ścieżki.

## English

A skill is an instruction, not a permission grant or a guarantee. Machine-facing instructions remain a single English source; user guides, labs and forms are bilingual. Language superiority is not assumed without measurement.

Use secure-dependencies for verified package identity and purpose; secrets-and-sensitive-data for data handling and redacted scan results; untrusted-content for trust boundaries; ai-change-review for the diff and actual checks; change-evidence for records with blank human approval fields; sbom-and-provenance for the component inventory (SBOM, AI-BOM) and build provenance. These support normal coding tasks. Use agent-permissions for tool scopes, approval gates and shutdown procedures; agent-threat-model for a draft security assessment of an AI application. The five ethics skills apply when a system meets people, not for routine code changes ([overview](trustworthy-agents.md#english)): impact-on-people for a draft screening of who is affected, red flags and trade-offs left to a human; human-oversight for checking that approvers see the actual action, have time and can refuse, with a tested stop; agent-transparency for what people are told and when, and evidence for capability claims; agent-privacy-and-memory for stores, retention, deletion and request routes; accountability-and-redress for an accountability record with blank organisational fields and a route for affected people to appeal. candidate-screening covers one use, [assessing job candidates](candidate-screening.md#english): written criteria approved by a person and an evidence-based analysis of each application, with no decision, ranking or cut-off. Follow the linked skill files above for detailed procedures.
