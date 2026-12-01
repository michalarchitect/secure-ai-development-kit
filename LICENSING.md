# Licencjonowanie / Licensing

[English](#english)

Secure AI Development Kit
© 2026 Michał Nowakowski

Cały zestaw jest udostępniany otwarcie, na licencjach wymagających oznaczenia autorstwa. Nie ma części zamkniętej ani dodatkowych warunków.

## Która licencja do czego

| Część zestawu | Licencja | Pełny tekst |
|---|---|---|
| Dokumentacja i treści: `README*.md`, `AGENTS.md`, `skills/` (instrukcje i szablony), `docs/` (także `evaluation-results.csv`), `examples/AGENTS.example.md`, `examples/README.md`, `eval/README.md`, pozostałe pliki `.md` | Creative Commons Uznanie autorstwa 4.0 Międzynarodowe (CC BY 4.0) | [LICENSE-docs.txt](LICENSE-docs.txt), https://creativecommons.org/licenses/by/4.0/legalcode.pl |
| Kod i dane testowe: `examples/**/*.py`, `examples/evaluation-cases.json`, `examples/sbom/*.yml`, `examples/sbom/*.yaml`, `eval/*.py` | Apache License 2.0 | [LICENSE](LICENSE), https://www.apache.org/licenses/LICENSE-2.0 |

Wiążący jest tekst licencji. Ten plik go streszcza i nie zmienia jej warunków.

## Jak oznaczyć autorstwo

Przy kopiowaniu, udostępnianiu lub tworzeniu opracowań (np. tłumaczeń, skrótów, wersji dopasowanych do organizacji):

1. Podaj autora i tytuł: **„Secure AI Development Kit”, © 2026 Michał Nowakowski**.
2. Podaj licencję z odnośnikiem: CC BY 4.0 dla treści, Apache 2.0 dla kodu.
3. Podaj źródło: https://github.com/michalarchitect/secure-ai-development-kit.
4. Zaznacz, czy wprowadzono zmiany, i krótko je opisz. W kodzie oznacz zmienione pliki, zgodnie z pkt 4(b) licencji Apache.
5. Zachowaj informacje o prawach autorskich, licencji i wyłączeniu odpowiedzialności. Przy kodzie dołącz treść pliku [NOTICE.md](NOTICE.md).
6. Nie sugeruj, że autor popiera Twoją wersję, Twoją organizację lub sposób użycia.

Przykład: *Na podstawie „Secure AI Development Kit”, © 2026 Michał Nowakowski, CC BY 4.0, https://github.com/michalarchitect/secure-ai-development-kit. Zmiany: tłumaczenie i skrócenie rozdziału 2.*

Jeśli materiał jest w środowisku pracy (np. skille w `.claude/skills/`), oznaczenie może znajdować się w pliku `NOTICE` lub `README` tego katalogu.

## Udział narzędzi AI

Materiały przygotował autor z wykorzystaniem narzędzi opartych na dużych modelach językowych (LLM). Były to modele Claude (Anthropic) oraz narzędzia OpenAI: Codex przy wersji 0.2.0 i GPT-6.2 przy wybranych pierwszych szkicach; szczegóły zawiera [CHANGELOG](CHANGELOG.md). Wyjątek: [wzory postanowień umownych i polityki](docs/ai-contract-and-policy-templates.md) w całości wygenerował model Claude Fable 5.2; autor ich nie redagował i udostępnia je wyłącznie jako materiał edukacyjny, co oznaczono w pliku. Autor określił zakres, strukturę i założenia, wybrał i uporządkował treść, sprawdził ją i zredagował. Za ostateczną postać odpowiada autor.

Skutki dla licencji:

- Licencje obejmują materiały **w zakresie, w jakim autorowi przysługują do nich prawa**. Autor nie przypisuje sobie wyłącznych praw do elementów, które nie są chronione. Mogą to być na przykład fragmenty bez twórczego wkładu człowieka, idee, fakty, nazwy, identyfikatory i odesłania do przepisów.
- Prośba o oznaczenie autorstwa dotyczy całego zestawu jako całości, w tym doboru i układu treści.
- Wyniki pracy narzędzi AI mogą zawierać błędy. Sprawdź treść przed użyciem we własnym projekcie, zwłaszcza odwołania do przepisów i dokumentów źródłowych.
- Jeśli dodajesz treści przygotowane z pomocą AI, opisz to w zgłoszeniu zmiany ([CONTRIBUTING.md](CONTRIBUTING.md)).

## Materiały osób trzecich

Zestaw odsyła do publikacji OWASP i ENISA oraz do aktów prawnych UE. Przytacza identyfikatory i krótkie tytuły kategorii ryzyka. Nie kopiuje ani nie opracowuje opisów z publikacji OWASP. Wybrane tabele i opisy z poradnika ENISA o SBOM (licencja CC BY 4.0) zostały zaadaptowane, ze wskazaniem źródła i zmian w [NOTICE.md](NOTICE.md). Licencje tych publikacji i wymagane oznaczenia opisują [NOTICE.md](NOTICE.md) i [SOURCES.md](SOURCES.md). Licencje tego zestawu nie obejmują materiałów osób trzecich. Zestaw nie zawiera treści norm ISO/IEC.

## Prawa autora i wyłączenie odpowiedzialności

- Autorskie prawa osobiste autora, w tym prawo do oznaczenia autorstwa, pozostają nienaruszone.
- Licencje nie dają prawa do używania imienia i nazwiska autora w sposób sugerujący poparcie, współpracę lub udział w Twoim projekcie.
- Materiały udostępniane są „tak jak są”, bez gwarancji i w granicach dopuszczalnych przez prawo bez odpowiedzialności autora (sekcje 5 CC BY 4.0 oraz 7–8 Apache 2.0).
- Zestaw ma charakter edukacyjny. Nie jest poradą prawną ani opinią prawną i nie tworzy relacji klient–pełnomocnik. Szczegóły: [NOTICE.md](NOTICE.md#zastrzeżenia--disclaimers).

## English

Secure AI Development Kit, © 2026 Michał Nowakowski. The whole kit is open and licensed with attribution. There is no closed part and there are no additional terms.

| Part | Licence | Full text |
|---|---|---|
| Documentation and content (`README*.md`, `AGENTS.md`, `skills/`, `docs/`, `examples/AGENTS.example.md`, `examples/README.md`, `eval/README.md`, other `.md` files) | Creative Commons Attribution 4.0 International (CC BY 4.0) | [LICENSE-docs.txt](LICENSE-docs.txt) |
| Code and test data (`examples/**/*.py`, `examples/evaluation-cases.json`, `examples/sbom/*.yml`, `examples/sbom/*.yaml`, `eval/*.py`) | Apache License 2.0 | [LICENSE](LICENSE) |

The licence texts govern; this file only summarises them.

**Attribution:** name the work and author: "Secure AI Development Kit", © 2026 Michał Nowakowski. Name the licence with a link and give the source (https://github.com/michalarchitect/secure-ai-development-kit). Indicate and briefly describe changes, and mark modified code files. Keep the copyright, licence and disclaimer notices, and for code the contents of [NOTICE.md](NOTICE.md). Do not imply endorsement by the author.

**Use of AI tools:** the author prepared the materials with large language model tools: Claude models (Anthropic) and OpenAI tools (Codex for version 0.2.0, GPT-6.2 for selected first drafts), as recorded in the [changelog](CHANGELOG.md). Exception: the [contract and policy templates](docs/ai-contract-and-policy-templates.md) were generated entirely by Claude Fable 5.2, were not edited by the author and are provided as educational material only, as marked in the file. The author defined the scope, structure and approach, and selected, arranged, reviewed and edited the content. The licences apply to the extent the author holds rights. No exclusive rights are claimed in unprotected elements, such as passages without creative human contribution, ideas, facts, names, identifiers and legal references. The attribution request covers the kit as a whole, including its selection and arrangement. Verify the content before use.

**Third-party material:** OWASP and ENISA publications and EU legal acts are referenced. Identifiers and short titles of risk categories are cited; no OWASP text is copied or adapted. Selected tables and descriptions from ENISA's SBOM advisory (CC BY 4.0) are adapted, with source and changes stated in NOTICE.md. See [NOTICE.md](NOTICE.md) and [SOURCES.md](SOURCES.md). No ISO/IEC content is included.

**Author's rights and disclaimer:** the author's moral rights remain. No endorsement may be implied. The materials are provided "as is", without warranties and, to the extent permitted by law, without liability. They are educational, not legal advice or a legal opinion, and create no client relationship.
