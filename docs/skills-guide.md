# Osiem skilli prostym językiem / Eight skills explained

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

Pierwsze sześć prowadzi przez zmianę w zwykłym projekcie. Dwa ostatnie rozszerzają analizę o konfigurację agenta i architekturę aplikacji AI. Nie musisz budować chatbota, żeby skorzystać z pierwszej ścieżki.

## English

A skill is an instruction, not a permission grant or a guarantee. Machine-facing instructions remain a single English source; user guides, labs and forms are bilingual. Language superiority is not assumed without measurement.

Use secure-dependencies for verified package identity and purpose; secrets-and-sensitive-data for data handling and redacted scan results; untrusted-content for trust boundaries; ai-change-review for the diff and actual checks; change-evidence for records with blank human approval fields; sbom-and-provenance for the component inventory (SBOM, AI-BOM) and build provenance. These support normal coding tasks. Use agent-permissions for tool scopes, approval gates and shutdown procedures; agent-threat-model for a draft security assessment of an AI application. Follow the linked skill files above for detailed procedures.
