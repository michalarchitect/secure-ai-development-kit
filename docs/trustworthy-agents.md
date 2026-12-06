# Etyczne użycie agentów AI / Ethical use of AI agents

[Start](start-here.md) · [English](#english)

**Status: projekt (faza 1 z 3).** Ta strona opisuje nowy, trzeci nurt zestawu: obok bezpieczeństwa (osiem istniejących skilli) i przyszłego nurtu ładu AI (governance). Pięć skilli wymienionych niżej to **propozycje nazw**; jeszcze nie istnieją. Strona nie twierdzi, że jakikolwiek system, zespół lub produkt jest etyczny, godny zaufania albo spełnia wymagania przepisów. Opisuje, jakie pytania zadać, jaką kontrolą je obsłużyć i jaki zapis ma pokazać, że kontrolę wykonano.

## Po co ten nurt

Skille bezpieczeństwa chronią przed szkodą wyrządzoną przez przeciwnika: wstrzyknięciem instrukcji, wyciekiem sekretu, zatrutą zależnością. Agent może jednak szkodzić ludziom także bez żadnego ataku: podjąć niesprawiedliwą decyzję, wprowadzić w błąd co do tego, że jest maszyną, zapamiętać za dużo o kliencie albo zostawić osobę bez możliwości odwołania. Ten nurt ma pozwolić zespołowi odpowiedzieć na cztery pytania o agenta tak samo, jak zestaw odpowiada na pytania o bezpieczeństwo: regułą, kontrolą techniczną lub organizacyjną i zapisem, który da się sprawdzić.

1. **Kogo to dotyczy?** Także osób, które nie są użytkownikami.
2. **Czy człowiek naprawdę może zainterweniować?** Nie tylko formalnie: czy widzi rzeczywiste działanie, ma czas, kompetencje i prawo odmówić.
3. **Czy ludzie wiedzą, z czym mają do czynienia?**
4. **Kto odpowiada, gdy coś pójdzie źle, i jak poszkodowany może się odwołać?**

Zasady z README obowiązują także tutaj: instrukcja nie jest zabezpieczeniem, decyduje człowiek, dowód zamiast zapewnienia, odwołania do źródeł są orientacyjne, wyniki niekorzystne są publikowane.

## Jeden kręgosłup dla bezpieczeństwa, etyki i ładu AI

| Pytanie | Nurt bezpieczeństwa (istnieje) | Nurt etyczny (proponowany skill) | Punkt styku z ładem AI (do zbudowania później) |
|---|---|---|---|
| Co agent może zrobić? | [`agent-permissions`](../skills/agent-permissions/SKILL.md): narzędzia, poświadczenia, bramki zatwierdzeń, wyłącznik | `human-oversight`: czy każda bramka jest rzeczywista (co widzi osoba zatwierdzająca, ile ma czasu, czy ma kompetencje i prawo odmówić, czy zatrzymanie przetestowano) | Kto ustala poziomy autonomii i jak często są przeglądane |
| Co może pójść źle? | [`agent-threat-model`](../skills/agent-threat-model/SKILL.md): szkoda z udziałem przeciwnika | `impact-on-people`: szkoda bez przeciwnika (niesprawiedliwość, wykluczenie, manipulacja, nadmierne poleganie na AI, skutki dla pracowników) | Apetyt na ryzyko i kto akceptuje ryzyko szczątkowe |
| Co agent czyta i zapamiętuje? | [`untrusted-content`](../skills/untrusted-content/SKILL.md), [`secrets-and-sensitive-data`](../skills/secrets-and-sensitive-data/SKILL.md) | `agent-privacy-and-memory`: co budowany lub konfigurowany agent pamięta, wywnioskowuje i przenosi między zadaniami | Role i rejestry ochrony danych |
| Co wiedzą ludzie? | [`ai-change-review`](../skills/ai-change-review/SKILL.md): rzetelny raport dla recenzenta | `agent-transparency`: informacja dla ludzi, wyjaśnienie, oznaczanie treści generowanych, uczciwe opisy możliwości | Obowiązki informacyjne i kompetencje w zakresie AI |
| Kto odpowiada i jaki jest dowód? | [`change-evidence`](../skills/change-evidence/SKILL.md), [`sbom-and-provenance`](../skills/sbom-and-provenance/SKILL.md), [procedura incydentu](incident-runbook.md) | `accountability-and-redress`: wskazany właściciel, zapis tożsamości agenta, przegląd, odwołanie i środek naprawczy dla osób, których dotyczy działanie agenta | Rejestr agentów, audyt, ścieżki zgłaszania incydentów |

Granice:

- Nowy skill odsyła do istniejącego we wszystkim, co tamten już obejmuje. Nie powstanie druga macierz uprawnień, drugi format dowodów ani druga procedura incydentu.
- **Solidność i bezpieczeństwo w sensie etycznym zapewniają skille bezpieczeństwa.** To jest miejsce, w którym oba nurty się łączą: wymaganie solidności technicznej z wytycznych HLEG realizuje osiem istniejących skilli, a nie nowe.
- Asystent ujawnia wybory wartości, ale ich nie dokonuje. Kompromisy między interesami ludzi, kwalifikacja prawna (np. czy użycie jest zakazane albo wysokiego ryzyka) i akceptacja szkody szczątkowej należą do człowieka. Jeśli użycie wygląda na wprowadzanie w błąd, manipulację lub wykorzystywanie ludzi, skill każe zatrzymać się i przekazać sprawę człowiekowi, a nie ważyć argumenty.
- Proporcjonalność: poprawka literówki w narzędziu wewnętrznym nie uruchamia oceny wpływu.

## Jak źródła układają się względem skilli

Tabela zestawia siedem wymagań z *Ethics Guidelines for Trustworthy AI* grupy ekspertów wysokiego szczebla (HLEG, 2019), pięć zasad z ramy Anthropic dla agentów (2025) i cztery nagłówki z zasad IEEE-USA dla agentowych systemów AI (2026). Kolumny Anthropic i IEEE-USA są ilustracją praktyki i stanowiska organizacji zawodowej; podstawą reguł są źródła publiczne. Puste pole oznacza brak odpowiednika, a nie pominięcie.

| Wymaganie HLEG | Skill zestawu | Anthropic (zasada) | IEEE-USA (nagłówek) |
|---|---|---|---|
| Przewodnia rola i nadzór człowieka | `human-oversight` (proponowany), `agent-permissions` | ludzie zachowują kontrolę | — |
| Solidność techniczna i bezpieczeństwo | osiem skilli bezpieczeństwa | zabezpieczenie interakcji agentów | prywatność, ochrona i bezpieczeństwo |
| Ochrona prywatności i zarządzanie danymi | `agent-privacy-and-memory` (proponowany), `secrets-and-sensitive-data` | ochrona prywatności w długich interakcjach | prywatność, ochrona i bezpieczeństwo |
| Przejrzystość | `agent-transparency` (proponowany), `ai-change-review` | przejrzystość | identyfikacja; ujawnianie i wyjaśnialność |
| Różnorodność, niedyskryminacja i sprawiedliwość | `impact-on-people` (proponowany) | — | — |
| Dobrostan społeczny i środowiskowy | `impact-on-people` (proponowany), tylko gdy skutki są istotne | — | — |
| Odpowiedzialność | `accountability-and-redress` (proponowany), `change-evidence`, procedura incydentu | — | odpowiedzialność |
| — | `human-oversight` (pytanie przy niejasnym zadaniu), `impact-on-people` | dopasowanie do ludzkich wartości i oczekiwań | — |

Luki widoczne w tabeli: sprawiedliwości i skutków społecznych nie obejmuje żadna zasada Anthropic ani nagłówek IEEE-USA, więc reguły `impact-on-people` muszą opierać się na źródłach publicznych (HLEG z listą ALTAI, Rekomendacja UNESCO; metodykę HUDERIA Rady Europy dodamy po weryfikacji, której w tej fazie nie udało się wykonać). Skutki środowiskowe zestaw obejmuje tylko jako pytanie przesiewowe; nie mierzy ich.

## Punkty styku z ładem AI

Nurt ładu AI napisze właściciel zestawu. Ta strona tylko nazywa miejsca, w których się z nim połączy.

**Zapisy**, które wytworzą skille etyczne (szkice z pustymi polami decyzji): zapis przesiewowej oceny wpływu na ludzi, zapis projektu nadzoru (z realistycznym szacunkiem obciążenia osoby zatwierdzającej), macierz informowania i wyjaśniania, zapis pamięci i przepływu danych, zapis odpowiedzialności za agenta. Łączą się z istniejącymi zapisami: [zapisem zmiany](change-record.md), modelem zagrożeń i macierzą uprawnień, bez ich powielania.

**Role** z [macierzy decyzji](approval-matrix.md): Recenzent, Właściciel techniczny, Właściciel kontroli, Właściciel bezpieczeństwa / systemu, Właściciel danych / publikacji, Osoba z odpowiednim umocowaniem. Brakuje roli **właściciela odpowiedzialnego za agenta**, który może wstrzymać jego działanie; jej umiejscowienie to decyzja ładu AI.

**Decyzje celowo pozostawione otwarte:**

- poziomy autonomii agentów i częstotliwość ich przeglądu;
- apetyt na ryzyko i to, kto akceptuje ryzyko szczątkowe dla ludzi;
- kwalifikacja prawna użycia (praktyka zakazana, system wysokiego ryzyka, ocena skutków dla praw podstawowych) – zawsze decyzja człowieka, odwołania do AI Act w zestawie są orientacyjne ([mapowanie AI Act](ai-act-mapping.md));
- role ochrony danych i moment zaangażowania inspektora ochrony danych;
- kto odpowiada za informowanie ludzi i za kompetencje w zakresie AI;
- rejestr agentów, audyt i ścieżki zgłaszania incydentów.

## Źródła

Źródła tej strony, ich wersje, licencje i daty weryfikacji: [SOURCES.md](../SOURCES.md#ethical-use-of-ai-agents). Źródła są przywoływane z tytułu i sekcji; żaden tekst nie został skopiowany ani zaadaptowany.

## English

**Status: draft (phase 1 of 3).** This page describes a third strand of the kit, next to security (the eight existing skills) and a future AI governance strand. The five skills named below are **proposed names** and do not exist yet. The page does not claim that any system, team or product is ethical, trustworthy or meets legal requirements. It describes which questions to ask, which control answers them and which record shows the control was applied.

**Why.** Security skills protect against harm caused by an adversary. An agent can also harm people with no attack at all: an unfair decision, hiding that it is a machine, remembering too much about a customer, leaving a person with no way to appeal. The strand answers four questions with a rule, a technical or organisational control and a checkable record: *Who is affected* (including non-users)? *Can a human really intervene* (sees the actual action, has time, competence and authority to refuse)? *Do people know what they are dealing with? Who answers when it goes wrong, and how can an affected person appeal?* The README assumptions apply: an instruction is not a safeguard; a human decides; evidence instead of assurance; references are indicative; unfavourable results are published.

**One spine.** The table above links each question to the existing security skill, the proposed ethics skill and the governance connection point:

- *What may the agent do?* `agent-permissions` → `human-oversight` (is each gate meaningful) → who sets autonomy tiers and review cadence.
- *What can go wrong?* `agent-threat-model` (harm with an adversary) → `impact-on-people` (harm without one: unfairness, exclusion, manipulation, over-reliance, effects on workers) → risk appetite and acceptance of residual risk.
- *What does the agent read and keep?* `untrusted-content`, `secrets-and-sensitive-data` → `agent-privacy-and-memory` → data-protection roles and records.
- *What do people know?* `ai-change-review` → `agent-transparency` (disclosure, explanation, marking of generated content, honest capability claims) → communication and AI-literacy duties.
- *Who answers, and what is the proof?* `change-evidence`, `sbom-and-provenance`, the incident runbook → `accountability-and-redress` (named owner, agent identity record, review, appeal and remedy) → agent register, audit, incident reporting lines.

Boundaries: new skills link to existing ones instead of repeating them. **Robustness and safety in the ethical sense are delivered by the security skills**; this is the join between the strands. The assistant surfaces value choices and does not make them: trade-offs, legal classification and acceptance of residual harm are human decisions. Where a use appears to deceive, manipulate or exploit people, the skill stops and escalates instead of balancing. A typo fix in an internal tool does not trigger an impact assessment.

**How the sources line up.** The seven requirements of the HLEG *Ethics Guidelines for Trustworthy AI* (2019) against kit skills, Anthropic's five principles for agents (2025) and the four IEEE-USA headings (2026). The Anthropic and IEEE-USA columns illustrate practice and a professional body's position; rules rest on public sources. An empty cell means no counterpart.

| HLEG requirement | Kit skill | Anthropic (principle) | IEEE-USA (heading) |
|---|---|---|---|
| Human agency and oversight | `human-oversight` (proposed), `agent-permissions` | keeping humans in control | — |
| Technical robustness and safety | the eight security skills | securing agents' interactions | privacy, security and safety |
| Privacy and data governance | `agent-privacy-and-memory` (proposed), `secrets-and-sensitive-data` | protecting privacy across extended interactions | privacy, security and safety |
| Transparency | `agent-transparency` (proposed), `ai-change-review` | transparency | identification; disclosure and explainability |
| Diversity, non-discrimination and fairness | `impact-on-people` (proposed) | — | — |
| Societal and environmental well-being | `impact-on-people` (proposed), where material | — | — |
| Accountability | `accountability-and-redress` (proposed), `change-evidence`, incident runbook | — | accountability |
| — | `human-oversight` (asking when a task is ambiguous), `impact-on-people` | aligning with human values and expectations | — |
 Gaps: no Anthropic principle or IEEE-USA heading covers fairness or societal effects, so `impact-on-people` must rest on public sources (HLEG with ALTAI, UNESCO Recommendation; the Council of Europe HUDERIA methodology will be added once verified, which was not possible in this phase). Environmental effects are covered only as a screening question, not measured.

**Connection points for AI governance.** *Records* the ethics skills will produce, as drafts with empty decision fields: impact screening record, oversight design record (with a realistic reviewer-workload estimate), disclosure and explanation matrix, memory and data-flow record, agent accountability record. They link to the existing change record, threat model and permission matrix. *Roles* from the [approval matrix](approval-matrix.md) (Polish names, English gloss proposed): Recenzent (reviewer), Właściciel techniczny (technical owner), Właściciel kontroli (control owner), Właściciel bezpieczeństwa / systemu (security or system owner), Właściciel danych / publikacji (data or publication owner), Osoba z odpowiednim umocowaniem (person with appropriate authority). Missing: an **accountable agent owner** with authority to pause the agent. *Decisions left open:* autonomy tiers and review cadence; risk appetite and who accepts residual risk to people; legal classification (prohibited practice, high-risk system, fundamental rights impact assessment), always a human decision, with indicative AI Act references in the [AI Act mapping](ai-act-mapping.md); data-protection roles and when to involve the data protection officer; who owns communication and AI literacy; agent register, audit and incident reporting lines.

**Sources:** versions, licences and check dates in [SOURCES.md](../SOURCES.md#ethical-use-of-ai-agents). Cited by title and section; no text copied or adapted.
