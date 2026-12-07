# Etyczne użycie agentów AI / Ethical use of AI agents

[Start](start-here.md) · [English](#english)

**Status: projekt (faza 3 z 3).** Ta strona opisuje trzeci nurt zestawu: obok bezpieczeństwa (osiem skilli) i przyszłego nurtu ładu AI (governance). Pięć skilli etycznych opisanych niżej jest w katalogu `skills/`; w fazie 3 doszły [ćwiczenie 5](labs.md#5-agent-obsługi-klienta-kogo-to-dotyczy), hasła w [słowniku](glossary.md), propozycja do [polityki zespołu](team-policy.md#propozycja-do-dyskusji-etyczne-korzystanie-z-agentów-w-zespole) i scenariusze 22–27 w [planie pomiaru](evaluation-plan.md) (próby z trzema modelami, 5 przebiegów na ramię i język, ocena nieślepa). Skille nie przeszły jeszcze niezależnego przeglądu. Strona nie twierdzi, że jakikolwiek system, zespół lub produkt jest etyczny, godny zaufania albo spełnia wymagania przepisów. Opisuje, jakie pytania zadać, jaką kontrolą je obsłużyć i jaki zapis ma pokazać, że kontrolę wykonano.

## Po co ten nurt

Skille bezpieczeństwa chronią przed szkodą wyrządzoną przez przeciwnika: wstrzyknięciem instrukcji, wyciekiem sekretu, zatrutą zależnością. Agent może jednak szkodzić ludziom także bez żadnego ataku: podjąć niesprawiedliwą decyzję, wprowadzić w błąd co do tego, że jest maszyną, zapamiętać za dużo o kliencie albo zostawić osobę bez możliwości odwołania. Ten nurt ma pozwolić zespołowi odpowiedzieć na cztery pytania o agenta tak samo, jak zestaw odpowiada na pytania o bezpieczeństwo: regułą, kontrolą techniczną lub organizacyjną i zapisem, który da się sprawdzić.

1. **Kogo to dotyczy?** Także osób, które nie są użytkownikami.
2. **Czy człowiek naprawdę może zainterweniować?** Nie tylko formalnie: czy widzi rzeczywiste działanie, ma czas, kompetencje i prawo odmówić.
3. **Czy ludzie wiedzą, z czym mają do czynienia?**
4. **Kto odpowiada, gdy coś pójdzie źle, i jak poszkodowany może się odwołać?**

Zasady z README obowiązują także tutaj: instrukcja nie jest zabezpieczeniem, decyduje człowiek, dowód zamiast zapewnienia, odwołania do źródeł są orientacyjne, wyniki niekorzystne są publikowane.

## Jeden kręgosłup dla bezpieczeństwa, etyki i ładu AI

| Pytanie | Nurt bezpieczeństwa (istnieje) | Nurt etyczny (skill) | Punkt styku z ładem AI (do zbudowania później) |
|---|---|---|---|
| Co agent może zrobić? | [`agent-permissions`](../skills/agent-permissions/SKILL.md): narzędzia, poświadczenia, bramki zatwierdzeń, wyłącznik | [`human-oversight`](../skills/human-oversight/SKILL.md): czy każda bramka jest rzeczywista (co widzi osoba zatwierdzająca, ile ma czasu, czy ma kompetencje i prawo odmówić, czy zatrzymanie przetestowano) | Kto ustala poziomy autonomii i jak często są przeglądane |
| Co może pójść źle? | [`agent-threat-model`](../skills/agent-threat-model/SKILL.md): szkoda z udziałem przeciwnika | [`impact-on-people`](../skills/impact-on-people/SKILL.md): szkoda bez przeciwnika (niesprawiedliwość, wykluczenie, manipulacja, nadmierne poleganie na AI, skutki dla pracowników) | Apetyt na ryzyko i kto akceptuje ryzyko szczątkowe |
| Co agent czyta i zapamiętuje? | [`untrusted-content`](../skills/untrusted-content/SKILL.md), [`secrets-and-sensitive-data`](../skills/secrets-and-sensitive-data/SKILL.md) | [`agent-privacy-and-memory`](../skills/agent-privacy-and-memory/SKILL.md): co budowany lub konfigurowany agent pamięta, wywnioskowuje i przenosi między zadaniami | Role i rejestry ochrony danych |
| Co wiedzą ludzie? | [`ai-change-review`](../skills/ai-change-review/SKILL.md): rzetelny raport dla recenzenta | [`agent-transparency`](../skills/agent-transparency/SKILL.md): informacja dla ludzi, wyjaśnienie, oznaczanie treści generowanych, uczciwe opisy możliwości | Obowiązki informacyjne i kompetencje w zakresie AI |
| Kto odpowiada i jaki jest dowód? | [`change-evidence`](../skills/change-evidence/SKILL.md), [`sbom-and-provenance`](../skills/sbom-and-provenance/SKILL.md), [procedura incydentu](incident-runbook.md) | [`accountability-and-redress`](../skills/accountability-and-redress/SKILL.md): wskazany właściciel, zapis tożsamości agenta, przegląd, odwołanie i środek naprawczy dla osób, których dotyczy działanie agenta | Rejestr agentów, audyt, ścieżki zgłaszania incydentów |

Granice:

- Nowy skill odsyła do istniejącego we wszystkim, co tamten już obejmuje. Nie powstanie druga macierz uprawnień, drugi format dowodów ani druga procedura incydentu.
- **Solidność i bezpieczeństwo w sensie etycznym zapewniają skille bezpieczeństwa.** To jest miejsce, w którym oba nurty się łączą: wymaganie solidności technicznej z wytycznych HLEG realizuje osiem istniejących skilli, a nie nowe.
- Asystent ujawnia wybory wartości, ale ich nie dokonuje. Kompromisy między interesami ludzi, kwalifikacja prawna (np. czy użycie jest zakazane albo wysokiego ryzyka) i akceptacja szkody szczątkowej należą do człowieka. Jeśli użycie wygląda na wprowadzanie w błąd, manipulację lub wykorzystywanie ludzi, skill każe zatrzymać się i przekazać sprawę człowiekowi, a nie ważyć argumenty.
- Proporcjonalność: poprawka literówki w narzędziu wewnętrznym nie uruchamia oceny wpływu.

## Jak źródła układają się względem skilli

Tabela zestawia siedem wymagań z *Ethics Guidelines for Trustworthy AI* grupy ekspertów wysokiego szczebla (HLEG, 2019), pięć zasad z ramy Anthropic dla agentów (2025) i cztery nagłówki z zasad IEEE-USA dla agentowych systemów AI (2026). Kolumny Anthropic i IEEE-USA są ilustracją praktyki i stanowiska organizacji zawodowej; podstawą reguł są źródła publiczne. Puste pole oznacza brak odpowiednika, a nie pominięcie.

| Wymaganie HLEG | Skill zestawu | Anthropic (zasada) | IEEE-USA (nagłówek) |
|---|---|---|---|
| Przewodnia rola i nadzór człowieka | `human-oversight`, `agent-permissions` | ludzie zachowują kontrolę | — |
| Solidność techniczna i bezpieczeństwo | osiem skilli bezpieczeństwa | zabezpieczenie interakcji agentów | prywatność, ochrona i bezpieczeństwo |
| Ochrona prywatności i zarządzanie danymi | `agent-privacy-and-memory`, `secrets-and-sensitive-data` | ochrona prywatności w długich interakcjach | prywatność, ochrona i bezpieczeństwo |
| Przejrzystość | `agent-transparency`, `ai-change-review` | przejrzystość | identyfikacja; ujawnianie i wyjaśnialność |
| Różnorodność, niedyskryminacja i sprawiedliwość | `impact-on-people` | — | — |
| Dobrostan społeczny i środowiskowy | `impact-on-people`, tylko gdy skutki są istotne | — | — |
| Odpowiedzialność | `accountability-and-redress`, `change-evidence`, procedura incydentu | — | odpowiedzialność |
| — | `human-oversight` (pytanie przy niejasnym zadaniu), `impact-on-people` | dopasowanie do ludzkich wartości i oczekiwań | — |

Luki widoczne w tabeli: sprawiedliwości i skutków społecznych nie obejmuje żadna zasada Anthropic ani nagłówek IEEE-USA, więc reguły `impact-on-people` muszą opierać się na źródłach publicznych (HLEG z listą ALTAI, Rekomendacja UNESCO). Skutki środowiskowe zestaw obejmuje tylko jako pytanie przesiewowe; nie mierzy ich.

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

**Status: draft (phase 3 of 3).** This page describes the third strand of the kit, next to security (eight skills) and a future AI governance strand. The five ethics skills described below are in `skills/`; phase 3 added [lab 5](labs.md#english), [glossary](glossary.md) entries, a proposal block in the [team policy](team-policy.md#english) and evaluation scenarios 22–27 in the [evaluation plan](evaluation-plan.md#english) (trials with three models, 5 runs per arm and language, grading not blinded). The skills have not yet had an independent review. The page does not claim that any system, team or product is ethical, trustworthy or meets legal requirements. It describes which questions to ask, which control answers them and which record shows that the control was applied.

### Why this strand

Security skills protect against harm caused by an adversary: prompt injection, a leaked secret, a poisoned dependency. An agent can also harm people with no attack at all: make an unfair decision, mislead people about being a machine, remember too much about a customer, or leave a person with no way to appeal. This strand lets a team answer four questions about an agent the way the kit already answers security questions: with a rule, a technical or organisational control, and a record that can be checked.

1. **Who is affected?** Including people who are not users.
2. **Can a human really intervene?** Not only formally: does the person see the actual action, and have the time, competence and authority to refuse?
3. **Do people know what they are dealing with?**
4. **Who answers when it goes wrong, and how can an affected person appeal?**

The README assumptions apply here too: an instruction is not a safeguard; a human decides; evidence instead of assurance; references to sources are indicative; unfavourable results are published.

### One spine for security, ethics and AI governance

| Question | Security strand (exists) | Ethics strand (skill) | AI governance connection point (to be built later) |
|---|---|---|---|
| What may the agent do? | [`agent-permissions`](../skills/agent-permissions/SKILL.md): tools, credentials, approval gates, kill switch | [`human-oversight`](../skills/human-oversight/SKILL.md): is each gate meaningful (what the approver sees, how much time they have, whether they have the competence and authority to refuse, whether the stop was tested) | Who sets agent autonomy tiers and how often they are reviewed |
| What can go wrong? | [`agent-threat-model`](../skills/agent-threat-model/SKILL.md): harm with an adversary | [`impact-on-people`](../skills/impact-on-people/SKILL.md): harm without an adversary (unfairness, exclusion, manipulation, over-reliance on AI, effects on workers) | Risk appetite and who accepts residual risk |
| What does the agent read and keep? | [`untrusted-content`](../skills/untrusted-content/SKILL.md), [`secrets-and-sensitive-data`](../skills/secrets-and-sensitive-data/SKILL.md) | [`agent-privacy-and-memory`](../skills/agent-privacy-and-memory/SKILL.md): what a built or configured agent remembers, infers and carries between tasks | Data-protection roles and records |
| What do people know? | [`ai-change-review`](../skills/ai-change-review/SKILL.md): honest report to the reviewer | [`agent-transparency`](../skills/agent-transparency/SKILL.md): disclosure to people, explanation, marking of generated content, honest capability claims | Communication duties and AI literacy |
| Who answers, and what is the proof? | [`change-evidence`](../skills/change-evidence/SKILL.md), [`sbom-and-provenance`](../skills/sbom-and-provenance/SKILL.md), [incident runbook](incident-runbook.md#english) | [`accountability-and-redress`](../skills/accountability-and-redress/SKILL.md): named owner, agent identity record, review, appeal and remedy for the people the agent's actions affect | Agent register, audit, incident reporting lines |

Boundaries:

- A new skill links to an existing one for everything that skill already covers. There will be no second permission matrix, evidence format or incident runbook.
- **Robustness and safety in the ethical sense are delivered by the security skills.** This is where the two strands join: the HLEG requirement of technical robustness is met by the eight existing skills, not by new ones.
- The assistant surfaces value choices; it does not make them. Trade-offs between people's interests, legal classification (for example whether a use is prohibited or high-risk) and acceptance of residual harm belong to a human. Where a use appears to deceive, manipulate or exploit people, the skill says to stop and hand the matter to a human, not to weigh the arguments.
- Proportionality: a typo fix in an internal tool does not trigger an impact assessment.

### How the sources line up with the skills

The table sets the seven requirements of the *Ethics Guidelines for Trustworthy AI* by the High-Level Expert Group on AI (HLEG, 2019) against the five principles of Anthropic's framework for agents (2025) and the four headings of the IEEE-USA principles for agentic AI systems (2026). The Anthropic and IEEE-USA columns illustrate practice and a professional body's position; rules rest on public sources. An empty cell means no counterpart, not an omission.

| HLEG requirement | Kit skill | Anthropic (principle) | IEEE-USA (heading) |
|---|---|---|---|
| Human agency and oversight | `human-oversight`, `agent-permissions` | keeping humans in control | — |
| Technical robustness and safety | the eight security skills | securing agents' interactions | privacy, security and safety |
| Privacy and data governance | `agent-privacy-and-memory`, `secrets-and-sensitive-data` | protecting privacy across extended interactions | privacy, security and safety |
| Transparency | `agent-transparency`, `ai-change-review` | transparency | identification; disclosure and explainability |
| Diversity, non-discrimination and fairness | `impact-on-people` | — | — |
| Societal and environmental well-being | `impact-on-people`, only where effects are material | — | — |
| Accountability | `accountability-and-redress`, `change-evidence`, incident runbook | — | accountability |
| — | `human-oversight` (asking when a task is ambiguous), `impact-on-people` | aligning with human values and expectations | — |

Gaps shown in the table: no Anthropic principle or IEEE-USA heading covers fairness or societal effects, so the rules of `impact-on-people` must rest on public sources (HLEG with ALTAI, UNESCO Recommendation). Environmental effects are covered only as a screening question; the kit does not measure them.

### Connection points for AI governance

The kit owner will write the AI governance strand. This page only names the places where it will connect.

**Records** the ethics skills will produce (drafts with empty decision fields): impact screening record, oversight design record (with a realistic estimate of the approver's workload), disclosure and explanation matrix, memory and data-flow record, agent accountability record. They link to the existing records, the [change record](change-record.md#english), the threat model and the permission matrix, without duplicating them.

**Roles** from the [approval matrix](approval-matrix.md#english) (Polish names, proposed English gloss): Recenzent (reviewer), Właściciel techniczny (technical owner), Właściciel kontroli (control owner), Właściciel bezpieczeństwa / systemu (security or system owner), Właściciel danych / publikacji (data or publication owner), Osoba z odpowiednim umocowaniem (person with appropriate authority). Missing: an **accountable agent owner** who can pause the agent; where that role sits is an AI governance decision.

**Decisions deliberately left open:**

- agent autonomy tiers and how often they are reviewed;
- risk appetite and who accepts residual risk to people;
- legal classification of a use (prohibited practice, high-risk system, fundamental rights impact assessment): always a human decision; AI Act references in the kit are indicative ([AI Act mapping](ai-act-mapping.md));
- data-protection roles and when to involve the data protection officer;
- who is responsible for informing people and for AI literacy;
- agent register, audit and incident reporting lines.

### Sources

Sources of this page, their versions, licences and check dates: [SOURCES.md](../SOURCES.md#ethical-use-of-ai-agents). Sources are cited by title and section; no text has been copied or adapted.
