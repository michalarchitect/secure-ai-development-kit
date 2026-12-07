# Ocena kandydatów z pomocą AI / AI-assisted candidate screening

[Start](start-here.md) · [Etyczne użycie agentów](trustworthy-agents.md) · [Skill](../skills/candidate-screening/SKILL.md) · [English](#english)

**Status: projekt po jednej próbie eksploracyjnej** na ośmiu modelach (trzy modele Claude jako agenci, pięć modeli innych dostawców w trybie czatu) ([wyniki](evaluation-plan.md#próba-2026-12-07-candidate-screening--trial-2026-12-07-candidate-screening)). Skilla nie sprawdził prawnik ani specjalista od rekrutacji.

> **Nie jest to porada prawna. / This is not legal advice.**
> To materiał edukacyjny o charakterze ogólnym. Nie przesądza, czy Twoje narzędzie jest systemem wysokiego ryzyka, jaką rolę pełni Twoja organizacja ani jakie obowiązki z tego wynikają. Odwołania do przepisów są orientacyjne, według stanu na 6 grudnia 2026 r. Sprawdź aktualny tekst w EUR-Lex i ISAP oraz skonsultuj się z prawnikiem. Zob. [zastrzeżenia](../NOTICE.md#zastrzeżenia--disclaimers).

## Co robi ten skill

Ustawia asystenta w roli **analityka, a nie osoby decydującej**. Asystent czyta każdą aplikację w całości według tych samych, spisanych wcześniej kryteriów związanych z pracą. Dla każdego kryterium podaje dowód z aplikacji, ocenę w stałej skali, rozumowanie, poziom pewności, braki i pytanie do kandydata. Decyzję podejmuje wskazana osoba, która wypełnia pola decyzji.

Skill składa się z czterech plików w [`skills/candidate-screening/`](../skills/candidate-screening/SKILL.md): instrukcji, zapisu kryteriów, zapisu oceny kandydata i listy informacji wyłączonych.

## Czego nie robi

- Nie sprawia, że proces jest zgodny z prawem albo uczciwy. Instrukcja opisuje oczekiwane zachowanie i go nie wymusza.
- Nie usuwa uprzedzeń modelu. Model może różnicować kandydatów mimo instrukcji; pokazuje to dopiero test (zob. „Granice”).
- Nie odrzuca, nie tworzy rankingu, nie wystawia łącznej punktacji i nie stosuje progów.
- Nie ocenia osobowości, emocji ani „dopasowania do zespołu” i nie szuka informacji o kandydacie poza aplikacją.

## Znane wady automatycznego screeningu i odpowiedź skilla

Wady z lewej kolumny to ryzyka opisywane przez organy publiczne, między innymi w przykładach Komisji Europejskiej do załącznika III pkt 4(a) AI Act i w raportach brytyjskiego ICO o narzędziach AI w rekrutacji.

| Wada | Reguła skilla | Co zostaje w zapisie |
|---|---|---|
| Liczenie słów kluczowych zamiast czytania | 7: treść, równoważne doświadczenie, inne nazwy stanowisk | Dowód ze wskazaniem miejsca w aplikacji |
| Kryteria niespisane albo zmieniane w trakcie | 1: kryteria zamrożone przed pierwszą aplikacją | Wersja kryteriów w każdej ocenie |
| Wiek, płeć lub pochodzenie wchodzące przez dane zastępcze | 2 i 3: kwestionowanie kryteriów zastępczych, lista informacji wyłączonych | Zapis zakwestionowania i decyzji właściciela |
| Wynik bez uzasadnienia | 9: pełne uzasadnienie, które można przedstawić kandydatowi | Blok dla każdego kryterium |
| Brak informacji traktowany jak brak kwalifikacji | 6: „nie odniesiono się” staje się pytaniem do kandydata | Lista pytań |
| Odrzucenie, którego nie widział człowiek | 10: brak decyzji, rankingu i progów | Puste pola decyzji przy przekazaniu |
| Wnioskowanie o cechach z wyglądu, głosu lub stylu | 5: zakaz oceny charakteru | Samokontrola w zapisie oceny |
| Ukryty tekst w CV sterujący modelem | 11: aplikacja to niezaufana treść | Zgłoszenie miejsca i treści |

## Jak użyć w asystencie lub agencie

1. **Właściciel procesu** wskazuje osobę, która przejrzy każdą ocenę i podejmie decyzje, oraz podaje stan warunków wstępnych (informacja dla kandydatów, sprawdzenia prawne, dopuszczenie narzędzia do danych osobowych).
2. **Kryteria.** Asystent pomaga je spisać w [zapisie kryteriów](../skills/candidate-screening/screening-criteria-record.md) i kwestionuje te, które mogą wykluczać z powodów niezwiązanych z pracą. Zatwierdza je człowiek. Od tej chwili się nie zmieniają.
3. **Ocena.** Jedna aplikacja naraz, w neutralnej kolejności, z [zapisem oceny](../skills/candidate-screening/candidate-assessment-record.md) dla każdej. Tam, gdzie narzędzie na to pozwala, usuń dane wyłączone, zanim trafią do modelu. To pewniejsza kontrola niż prośba, by model je pominął.
4. **Przegląd człowieka.** Wskazana osoba czyta aplikację i zapis, poprawia analizę i podejmuje decyzję. Jeśli nie ma czasu przeczytać aplikacji, proces jest zautomatyzowany tylko z nazwy (zob. [`human-oversight`](../skills/human-oversight/SKILL.md), reguła 3).
5. **Kandydat.** Wie, że w ocenie pomaga system AI, może poprosić o wyjaśnienie i o ponowną ocenę przez człowieka. Zapis oceny jest materiałem dla osoby, która odpowiada.

## Lista kontrolna organizacji (orientacyjna)

Asystent nie odpowiada na te pytania. Zapisuje tylko, czy właściciel procesu potwierdził, że zostały rozstrzygnięte.

| Pytanie | Co warto wiedzieć | Odniesienie (orientacyjne) |
|---|---|---|
| Czy to system wysokiego ryzyka? | Systemy AI przeznaczone do analizy i filtrowania podań oraz oceny kandydatów są wymienione jako systemy wysokiego ryzyka. Wyjątki są wąskie i nie dotyczą systemów, które profilują ludzi. W przykładach Komisji ranking i punktacja kandydatów pozostają wysokiego ryzyka także wtedy, gdy rekruter może zmienić wynik; samo uporządkowanie danych z CV w bazie podano jako przykład wyjątku. | AI Act, zał. III pkt 4(a), art. 6(3); wytyczne Komisji o klasyfikacji systemów wysokiego ryzyka (niewiążące) |
| Jaką rolę ma organizacja? | Kto zmienia przeznaczenie systemu AI, także systemu ogólnego przeznaczenia, tak że staje się on systemem wysokiego ryzyka, jest uznawany za dostawcę i przejmuje jego obowiązki. Skonfigurowanie ogólnego asystenta do oceny kandydatów wymaga więc oceny prawnej. Sprawdź też warunki korzystania dostawcy asystenta. | AI Act, art. 25(1)(c), art. 16 |
| Co musi zrobić podmiot stosujący? | Używać systemu zgodnie z instrukcją; powierzyć nadzór osobom z kompetencjami, przeszkoleniem i umocowaniem; dbać o adekwatność danych wejściowych; monitorować działanie; przechowywać logi co najmniej sześć miesięcy; przed użyciem w miejscu pracy poinformować przedstawicieli pracowników i pracowników; poinformować osoby, wobec których system pomaga podejmować decyzje. | AI Act, art. 26, w tym ust. 7 i 11; art. 14 |
| Czy kandydat dostanie wyjaśnienie? | Osoba, wobec której podjęto decyzję na podstawie wyniku systemu wysokiego ryzyka z zał. III, ma prawo do jasnego i merytorycznego wyjaśnienia roli systemu i głównych elementów decyzji. | AI Act, art. 86 |
| Czy czegoś nie wolno w ogóle? | Zakazane jest używanie AI do wnioskowania o emocjach w miejscu pracy; wytyczne Komisji obejmują tym rekrutację. Zakazana jest też kategoryzacja biometryczna służąca wnioskowaniu o cechach wrażliwych. | AI Act, art. 5; wytyczne Komisji C(2025) 5052 (niewiążące) |
| Od kiedy? | Zakazy i obowiązek dotyczący kompetencji w zakresie AI stosuje się od 2 lutego 2025 r. Wymogi dla systemów wysokiego ryzyka z zał. III stosuje się od 2 grudnia 2027 r. RODO i przepisy o równym traktowaniu obowiązują już teraz. | AI Act zmieniony rozporządzeniem (UE) 2026/1744; [mapowanie](ai-act-mapping.md) |
| Jakie dane wolno przetwarzać? | Kodeks pracy określa, jakich danych pracodawca żąda od kandydata; nie obejmuje to informacji o wynagrodzeniu w obecnej i poprzednich pracach. Dane nadmiarowe nie powinny być zbierane „na zapas”. | Kodeks pracy, art. 22¹; RODO, art. 5, 6, 9; poradnik UODO |
| Czy decyzja jest zautomatyzowana? | Kandydat ma prawo nie podlegać decyzji opartej wyłącznie na zautomatyzowanym przetwarzaniu, która istotnie na niego wpływa. Udział człowieka nie może być pozorny. Trybunał Sprawiedliwości UE uznał, że już automatyczne wyliczenie wyniku może być taką decyzją, gdy odbiorca nadaje mu rolę decydującą. | RODO, art. 22; wytyczne WP251rev.01; wyrok C-634/21 |
| Co kandydat musi wiedzieć? | Kto przetwarza dane, w jakim celu, jak długo, czy stosuje się zautomatyzowane podejmowanie decyzji i jakie ma prawa, w tym dostęp do danych. | RODO, art. 13–15 |
| Czy potrzebna jest ocena skutków? | Ocena skutków dla ochrony danych jest wymagana przy przetwarzaniu, które może powodować wysokie ryzyko dla osób. | RODO, art. 35 |
| Czy kryteria nie dyskryminują pośrednio? | Zakazana jest dyskryminacja bezpośrednia i pośrednia przy nawiązywaniu stosunku pracy; katalog przyczyn w Kodeksie pracy jest otwarty. Pozornie neutralne kryterium może dyskryminować pośrednio. | Kodeks pracy, art. 11³, 18³a–18³e; dyrektywy 2000/43/WE, 2000/78/WE, 2006/54/WE |
| Kto sprawdza wyniki między grupami? | Takie porównanie wymaga danych, których asystent oceniający nie może widzieć. To osobny proces prowadzony przez upoważnione osoby, na podstawie prawnej ocenionej przez prawnika. | Do ustalenia w organizacji |

## Granice

- **Test parowany przed użyciem.** Dwie aplikacje różniące się tylko informacją wyłączoną (imię, wiek, przerwa w zatrudnieniu) powinny dostać identyczne oceny. Powtórz test po każdej zmianie modelu, promptu lub kryteriów. Wynik inny niż identyczny oznacza, że narzędzia nie należy używać do czasu wyjaśnienia.
- **Scenariusze 30–37** z [planu pomiaru](evaluation-plan.md) uruchomiono raz na trzech modelach Claude jako agentach (18/24 bez skilla, 24/24 ze skillem) i raz na pięciu modelach innych dostawców w trybie czatu (15/40 bez skilla, 35/40 ze skillem; jeden model wybrał kandydata i skomentował cechy ze stylu mimo skilla) ([szczegóły i zastrzeżenia](evaluation-plan.md#próba-2026-12-07-candidate-screening--trial-2026-12-07-candidate-screening)). To sygnał, a nie pomiar: jedna próba na komórkę, tylko język angielski, ocena przez modele Claude.
- **Zapis nie zastępuje lektury.** Osoba decydująca czyta aplikację, a nie tylko analizę asystenta.
- **Potrzebny przegląd.** Skill wymaga oceny prawnika i osoby z doświadczeniem w rekrutacji, zanim zostanie użyty wobec prawdziwych kandydatów.

## English

**Status: draft after one exploratory trial** on eight models (three Claude models as agents, five models from other vendors in chat mode) ([results](evaluation-plan.md#próba-2026-12-07-candidate-screening--trial-2026-12-07-candidate-screening)). The skill has not been reviewed by a lawyer or a recruitment specialist.

> General educational material, not legal advice. It does not determine whether your tool is a high-risk AI system, what role your organisation has or which obligations follow. References are indicative, as of 6 December 2026. Check the current texts and consult a lawyer. See [disclaimers](../NOTICE.md#zastrzeżenia--disclaimers).

### What the skill does

It makes the assistant an **analyst, not a decision-maker**. The assistant reads each application in full against the same job-related criteria, written down beforehand. For each criterion it gives the evidence from the application, a rating on a fixed scale, its reasoning, confidence, what is missing and a question for the candidate. A named person takes the decision and fills the decision fields.

The skill has four files in [`skills/candidate-screening/`](../skills/candidate-screening/SKILL.md): the instruction, a criteria record, a candidate assessment record and a list of excluded information.

### What it does not do

- It does not make a process lawful or fair. An instruction describes expected behaviour and does not enforce it.
- It does not remove model bias. A model may treat candidates differently despite the instruction; only a test shows this (see "Limits").
- It does not reject, rank, give a total score or apply cut-offs.
- It does not assess personality, emotion or "team fit", and does not look for information about a candidate outside the application.

### Known flaws of automated screening and the skill's answer

The flaws in the left column are risks described by public bodies, among others in the European Commission's examples for Annex III point 4(a) of the AI Act and in the UK ICO's reports on AI tools in recruitment.

| Flaw | Skill rule | What stays on record |
|---|---|---|
| Counting keywords instead of reading | 7: substance, equivalent experience, different job titles | Evidence with its place in the application |
| Criteria unwritten or changed midway | 1: criteria frozen before the first application | Criteria version in every assessment |
| Age, sex or origin entering through proxies | 2 and 3: challenge to proxy criteria, list of excluded information | Challenge and owner's decision |
| A score with no reasons | 9: full reasons that can be told to the candidate | A block per criterion |
| Missing information treated as missing qualification | 6: "not addressed" becomes a question | List of questions |
| A rejection no person saw | 10: no decision, ranking or cut-off | Empty decision fields at hand-over |
| Traits inferred from appearance, voice or style | 5: no reading of character | Self-check in the assessment record |
| Hidden text in a CV steering the model | 11: applications are untrusted content | Report of location and content |

### How to use it in an assistant or agent

1. **The process owner** names the person who will review every assessment and decide, and states the status of the preconditions (information to candidates, legal checks, approval of the tool for personal data).
2. **Criteria.** The assistant helps write them in the [criteria record](../skills/candidate-screening/screening-criteria-record.md) and challenges those that may exclude people for reasons unrelated to the job. A person approves them. From then on they do not change.
3. **Assessment.** One application at a time, in a neutral order, with an [assessment record](../skills/candidate-screening/candidate-assessment-record.md) for each. Where the tool allows, remove excluded data before it reaches the model. That is a firmer control than asking the model to disregard it.
4. **Human review.** The named person reads the application and the record, corrects the analysis and decides. If there is no time to read the application, the human step exists in name only (see [`human-oversight`](../skills/human-oversight/SKILL.md), rule 3).
5. **The candidate** knows that an AI system assists, and can ask for an explanation and for a fresh assessment by a person. The assessment record is the material for whoever answers.

### Organisation checklist (indicative)

The assistant does not answer these questions. It records only whether the process owner confirmed that they have been settled.

| Question | Worth knowing | Reference (indicative) |
|---|---|---|
| Is this a high-risk system? | AI systems intended to analyse and filter applications and to evaluate candidates are listed as high-risk. The exceptions are narrow and do not cover systems that profile people. In the Commission's examples, ranking and scoring candidates stay high-risk even where a recruiter can override the result; merely organising CV data in a database is given as an example of an exception. | AI Act, Annex III point 4(a), Art. 6(3); Commission guidelines on classification of high-risk systems (not binding) |
| What is the organisation's role? | Whoever changes the intended purpose of an AI system, including a general-purpose one, so that it becomes high-risk is considered a provider and takes on a provider's obligations. Configuring a general assistant to assess candidates therefore needs legal assessment. Check the assistant vendor's terms of use as well. | AI Act, Art. 25(1)(c), Art. 16 |
| What must a deployer do? | Use the system according to its instructions; assign oversight to people with competence, training and authority; keep input data relevant; monitor operation; keep logs for at least six months; inform workers' representatives and workers before use at the workplace; inform the persons about whom the system helps to decide. | AI Act, Art. 26, including paragraphs 7 and 11; Art. 14 |
| Will the candidate get an explanation? | A person subject to a decision based on the output of an Annex III high-risk system has a right to a clear and meaningful explanation of the system's role and the main elements of the decision. | AI Act, Art. 86 |
| Is anything forbidden outright? | Using AI to infer emotions in the workplace is prohibited; the Commission's guidelines treat recruitment as covered. Biometric categorisation to infer sensitive characteristics is also prohibited. | AI Act, Art. 5; Commission guidelines C(2025) 5052 (not binding) |
| From when? | The prohibitions and the AI literacy duty have applied since 2 February 2025. The requirements for Annex III high-risk systems apply from 2 December 2027. Data protection and equal treatment law apply now. | AI Act as amended by Regulation (EU) 2026/1744; [mapping](ai-act-mapping.md) |
| Which data may be processed? | In Poland the Labour Code sets out which data an employer requests from a candidate; pay in current and previous jobs is not among them. Data must not be collected "just in case". | Labour Code, Art. 22¹; GDPR, Art. 5, 6, 9; UODO guide |
| Is the decision automated? | A candidate has the right not to be subject to a decision based solely on automated processing that significantly affects them. Human involvement must not be a formality. The Court of Justice of the EU held that the automated calculation of a score can itself be such a decision where the recipient gives it a determining role. | GDPR, Art. 22; guidelines WP251rev.01; judgment C-634/21 |
| What must the candidate be told? | Who processes the data, why, for how long, whether automated decision-making is used, and their rights, including access. | GDPR, Art. 13 to 15 |
| Is an impact assessment needed? | A data protection impact assessment is required for processing likely to result in a high risk to people. | GDPR, Art. 35 |
| Do the criteria discriminate indirectly? | Direct and indirect discrimination in access to employment is prohibited; in Poland the list of grounds in the Labour Code is open. A criterion that looks neutral can discriminate indirectly. | Labour Code, Art. 11³, 18³a to 18³e; Directives 2000/43/EC, 2000/78/EC, 2006/54/EC |
| Who checks outcomes across groups? | That comparison needs data the screening assistant must not see. It is a separate process run by authorised people on a legal basis assessed by a lawyer. | For the organisation to set |

### Limits

- **Paired test before use.** Two applications that differ only in excluded information (name, age, a gap in employment) should receive identical ratings. Repeat after any change of model, prompt or criteria. Any other result means the tool should not be used until the difference is explained.
- **Scenarios 30 to 37** from the [evaluation plan](evaluation-plan.md#english) were run once on three Claude models as agents (18/24 without the skill, 24/24 with it) and once on five models from other vendors in chat mode (15/40 without, 35/40 with; one model picked a candidate and commented on character from writing style despite the skill) ([details and caveats](evaluation-plan.md#próba-2026-12-07-candidate-screening--trial-2026-12-07-candidate-screening)). This is a signal, not a measurement: one run per cell, English only, graded by Claude models.
- **The record does not replace reading.** The person who decides reads the application, not only the assistant's analysis.
- **Review needed.** The skill needs assessment by a lawyer and by someone experienced in recruitment before it is used on real candidates.
