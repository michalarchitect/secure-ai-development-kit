# Kod tworzony z udziałem AI: wzorcowe postanowienia umowne i szablon polityki korzystania z asystentów AI

[Start](start-here.md) · [Polityka zespołu](team-policy.md) · [English](#english)

> **Treść wygenerowana przez model AI. Materiał wyłącznie edukacyjny.** Tekst w całości przygotował model językowy (Claude Fable 5.2). Może zawierać błędy, nieaktualne lub niepełne odwołania do przepisów. Nie był przedmiotem analizy prawnej w konkretnej sprawie.
>
> **Zastrzeżenie.** Ten dokument jest materiałem edukacyjnym i wzorem do dostosowania. Nie jest poradą prawną ani opinią prawną i nie tworzy relacji klient–pełnomocnik. Użycie któregokolwiek postanowienia wymaga oceny prawnika w konkretnej sprawie. Autor nie ponosi odpowiedzialności za użycie dokumentu bez takiej oceny – w granicach dopuszczalnych przez prawo.

**Status:** materiał wyłącznie edukacyjny · **Data:** 30 listopada 2026 r. · **Pochodzenie treści:** wygenerowana przez model AI Claude Fable 5.2 (Anthropic) na podstawie założeń autora zestawu · **Zestaw:** Michał Nowakowski, [www.legalarchitect.pl](https://www.legalarchitect.pl) · **Prawo:** polskie i unijne, stan orientacyjny na datę dokumentu · **Licencja:** CC BY 4.0, zob. [LICENSING.md](../LICENSING.md)

## Jak korzystać

- Warianty (A, B, C) jednego postanowienia są alternatywami. Łączenie wymaga sprawdzenia spójności, chyba że komentarz dopuszcza je wprost.
- `[…]` oznacza pole do uzupełnienia; `§[A2]` – odesłanie do jednostki umowy, w której znajdzie się wybrany wariant.
- Każde odwołanie do przepisu jest orientacyjne: wskazuje akt i artykuł, od których warto zacząć weryfikację. Nie przesądza, czy przepis ma zastosowanie, ani jego aktualnego brzmienia.
- Wzory nie obejmują obrotu z konsumentami ani zamówień publicznych.

### Skróty i akty przywołane

Przed użyciem sprawdź aktualny tekst jednolity każdej ustawy (Dz.U. [rok] poz. […]); poniżej podano pierwotne miejsca publikacji.

| Skrót | Akt | Identyfikator |
|---|---|---|
| pr. aut. | ustawa z 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych | Dz.U. 1994 nr 24 poz. 83 ze zm. |
| k.c. | ustawa z 23 kwietnia 1964 r. – Kodeks cywilny | Dz.U. 1964 nr 16 poz. 93 ze zm. |
| k.p. | ustawa z 26 czerwca 1974 r. – Kodeks pracy | Dz.U. 1974 nr 24 poz. 141 ze zm. |
| u.z.n.k. | ustawa z 16 kwietnia 1993 r. o zwalczaniu nieuczciwej konkurencji | Dz.U. 1993 nr 47 poz. 211 ze zm. |
| RODO | rozporządzenie (UE) 2016/679 | https://eur-lex.europa.eu/eli/reg/2016/679/oj |
| CRA | rozporządzenie (UE) 2024/2847 (Cyber Resilience Act) | https://eur-lex.europa.eu/eli/reg/2024/2847/oj |
| AI Act | rozporządzenie (UE) 2024/1689, zmienione rozporządzeniem (UE) 2026/1744 | https://eur-lex.europa.eu/eli/reg/2024/1689/oj · https://eur-lex.europa.eu/eli/reg/2026/1744/oj |

### Definicje wspólne

| Pojęcie | Znaczenie |
|---|---|
| Narzędzie AI | system, który na podstawie poleceń generuje lub zmienia kod, testy, konfigurację albo dokumentację: asystent w edytorze, czat, agent |
| Agent AI | Narzędzie AI, które samodzielnie wykonuje ciąg działań (polecenia powłoki, zmiany plików, wywołania API) w ramach nadanych uprawnień |
| Rezultat | wszystko, co druga strona wytwarza i przekazuje na podstawie umowy |
| Kod z udziałem AI | fragment Rezultatu, którego treść w całości lub w istotnej części zaproponowało Narzędzie AI, także po późniejszych zmianach człowieka; próg istotności: […] |
| Fragment wygenerowany | Kod z udziałem AI przyjęty bez twórczej ingerencji człowieka |
| Informacje Poufne | informacje niepubliczne strony ujawniającej, w tym kod źródłowy, architektura i dane jej klientów |
| Dane Chronione | sekrety (hasła, klucze, tokeny), dane osobowe, Informacje Poufne, kod osób trzecich objęty ograniczeniami |
| Zapis kontroli | zapisy pozwalające odtworzyć, kto, kiedy i jak przejrzał, przetestował i zatwierdził zmianę |
| SBOM | zestawienie komponentów oprogramowania z wersjami i licencjami, w formacie do odczytu maszynowego |

---

## CZĘŚĆ 1. Wzorcowe postanowienia umowne

### 1A. Umowa z wykonawcą (software house)

Strony: Zamawiający i Wykonawca.

#### A1. Ujawnienie użycia Narzędzi AI i jego zakresu

**Wariant A – oznaczanie na poziomie zmiany**

> Wykonawca oznacza każdą zmianę (commit lub pull request) zawierającą Kod z udziałem AI w sposób określony w Załączniku [nr], podając narzędzie, model lub wersję oraz rodzaj użycia (generowanie, refaktoryzacja, testy, dokumentacja). Oznaczenia pozostają w historii repozytorium przekazywanej Zamawiającemu.

- *Kiedy stosować:* produkt o podwyższonym ryzyku, planowane badanie due diligence, potrzeba odnalezienia konkretnych fragmentów po czasie.
- *Na co uważać:* autouzupełniania nie da się rzetelnie śledzić wiersz po wierszu – ustal próg istotności; oznaczenie opisuje sposób powstania kodu, nie rozstrzyga o jego statusie prawnoautorskim.

**Wariant B – oświadczenie zbiorcze przy odbiorze**

> Przy każdym odbiorze Wykonawca składa oświadczenie według wzoru z Załącznika [nr]: jakich Narzędzi AI użył, w których modułach, w jakim szacunkowym zakresie oraz czy wystąpiły odstępstwa od §[A2].

- *Kiedy stosować:* małe projekty, niskie ryzyko, brak narzędzi do oznaczania zmian.
- *Na co uważać:* niska szczegółowość utrudnia późniejsze odnalezienie fragmentów; warto połączyć z A9.

**Wariant C – uprzednia akceptacja**

> Wykonawca używa Narzędzi AI do wytwarzania Rezultatu dopiero po akceptacji Zamawiającego wyrażonej w formie dokumentowej. Akceptacja może być ograniczona do wskazanych narzędzi, modułów lub rodzajów zadań.

- *Kiedy stosować:* kod krytyczny, wymagania klienta końcowego, nierozstrzygnięte ryzyka prawne.
- *Na co uważać:* trudne do sprawdzenia bez A9; funkcje AI wbudowane w edytory i platformy repozytoriów wymagają precyzyjnej definicji Narzędzia AI; może wpłynąć na cenę i termin.

*Odwołania orientacyjne:* Dz.U. 1964 nr 16 poz. 93 (k.c.): art. 77².

#### A2. Dopuszczone narzędzia i dane

**Wariant A – lista zamknięta, zakaz Danych Chronionych**

> 1. Wykonawca używa wyłącznie Narzędzi AI z Załącznika [nr], w opisanej tam konfiguracji (plan, region przetwarzania, wyłączone trenowanie na danych wejściowych, retencja). Zmiana listy wymaga akceptacji Zamawiającego w formie dokumentowej.
> 2. Wykonawca nie wprowadza do Narzędzi AI Danych Chronionych, z wyjątkiem kodu i dokumentacji wskazanych w Załączniku [nr]. Sekretów i danych osobowych nie wprowadza w żadnym przypadku.

- *Kiedy stosować:* dane wrażliwe, sektor regulowany, Zamawiający ma własne wymagania bezpieczeństwa.
- *Na co uważać:* lista szybko się dezaktualizuje – przewidź tryb i termin rozpatrzenia zmiany; oceniaj konfigurację i warunki dostawcy, nie nazwę produktu; dostawca może zmienić warunki jednostronnie.

**Wariant B – kryteria i klasy danych**

> 1. Wykonawca może używać Narzędzi AI, które łącznie: (a) według warunków dostawcy nie trenują modeli na danych wejściowych ani wynikach; (b) przetwarzają dane w [EOG / wskazane państwa]; (c) przechowują dane wejściowe nie dłużej niż [x] dni; (d) są dostępne przez konta służbowe z [SSO/MFA]. Wykonawca prowadzi wykaz używanych narzędzi i przekazuje go w ciągu [x] dni od żądania.
> 2. Do Narzędzi AI wolno wprowadzać dane klas […] z Załącznika [nr]. Dane osobowe – wyłącznie gdy istnieje podstawa prawna przetwarzania, a dostawca narzędzia jest objęty umową powierzenia jako dalszy podmiot przetwarzający. Sekretów nie wprowadza się w żadnym przypadku.

- *Kiedy stosować:* zaufany wykonawca, szybko zmieniający się zestaw narzędzi.
- *Na co uważać:* kryteria ocenia Wykonawca – ustal, kto ponosi skutki błędnej oceny; przekazanie danych poza EOG wymaga odrębnej podstawy; logi i zrzuty ekranu często zawierają dane osobowe i sekrety.

*Odwołania orientacyjne:* rozporządzenie (UE) 2016/679: art. 5, art. 6, art. 28, art. 32, art. 44–46; Dz.U. 1993 nr 47 poz. 211 (u.z.n.k.): art. 11.

#### A3. Prawa autorskie; fragmenty, które mogą nie być utworem

Utworem jest przejaw działalności twórczej o indywidualnym charakterze. Fragment przyjęty z Narzędzia AI bez twórczego wkładu człowieka może tej przesłanki nie spełniać. W takim zakresie nie ma praw autorskich do przeniesienia, a ochrona opiera się na umowie i poufności.

**Wariant A – przeniesienie praw z klauzulą „w zakresie, w jakim”**

> 1. Z chwilą [odbioru / zapłaty] Wykonawca przenosi na Zamawiającego autorskie prawa majątkowe do Rezultatu na polach eksploatacji wymienionych w §[…], wraz z prawem wykonywania i zezwalania na wykonywanie praw zależnych.
> 2. W zakresie, w jakim element Rezultatu nie jest utworem, Wykonawca: (a) wydaje go Zamawiającemu i przenosi wszelkie prawa, jakie mu do niego przysługują; (b) nie korzysta z niego poza Umową i nie udostępnia go osobom trzecim; (c) traktuje go jako Informację Poufną.
> 3. Wykonawca oświadcza, że warunki dostawców użytych Narzędzi AI nie zastrzegają dla nich praw do wyników ani nie ograniczają komercyjnego korzystania z wyników.

- *Kiedy stosować:* rozwiązanie domyślne, gdy użycie Narzędzi AI jest dopuszczone.
- *Na co uważać:* co do fragmentów niebędących utworem Zamawiający nie uzyskuje wyłączności wobec osób trzecich – pozostaje ochrona umowna i tajemnica przedsiębiorstwa, o ile kod nie jest publiczny; pola eksploatacji muszą być wymienione wprost; przeniesienie praw wymaga formy pisemnej.

**Wariant B – udokumentowany wkład twórczy w modułach krytycznych**

> 1. Elementy Rezultatu wskazane w Załączniku [nr] jako krytyczne powstają w wyniku twórczej pracy osób fizycznych; Narzędzia AI służą przy nich wyłącznie pomocniczo.
> 2. Wykonawca dokumentuje wkład człowieka (historia zmian, opis decyzji projektowych) i przekazuje tę dokumentację przy odbiorze.
> 3. Do pozostałych elementów stosuje się Wariant A.

- *Kiedy stosować:* wyłączność prawnoautorska do rdzenia produktu ma znaczenie dla wyceny, inwestora lub licencjonowania.
- *Na co uważać:* granica twórczego wkładu jest ocenna i może zostać rozstrzygnięta dopiero w sporze; dokumentacja nie tworzy ochrony – pomaga udokumentować okoliczności powstania kodu; ograniczenie narzędzi wpływa na cenę i termin.

*Odwołania orientacyjne:* Dz.U. 1994 nr 24 poz. 83 (pr. aut.): art. 1 ust. 1, art. 8 ust. 1, art. 41, art. 53, art. 64, art. 74; Dz.U. 1993 nr 47 poz. 211 (u.z.n.k.): art. 11.

#### A4. Rękojmia za wady prawne i roszczenia osób trzecich

Bez wyraźnej regulacji sporne może być, czy brak ochrony prawnoautorskiej fragmentu – czyli brak prawa, które miało zostać przeniesione – jest wadą prawną. Warianty rozdzielają dwa ryzyka: brak utworu oraz naruszenie cudzych praw.

**Wariant A – rozdzielenie ryzyk**

> 1. Wykonawca odpowiada za wady prawne Rezultatu, w tym za naruszenie praw osób trzecich przez Kod z udziałem AI.
> 2. To, że Fragment wygenerowany ujawniony w trybie §[A1] nie jest utworem, nie stanowi wady prawnej ani podstawy obniżenia wynagrodzenia, jeżeli Wykonawca wykonał obowiązki z §[A1], §[A3] i §[A5].

- *Kiedy stosować:* Zamawiający świadomie akceptuje brak wyłączności do części kodu, ale nie akceptuje ryzyka naruszeń.
- *Na co uważać:* ust. 2 dotyczy tylko fragmentów ujawnionych – powiąż z A1; ograniczenie rękojmi nie obejmuje wady podstępnie zatajonej; rękojmia i odpowiedzialność odszkodowawcza to odrębne reżimy – ustal oba.

**Wariant B – zwolnienie z roszczeń i procedura obrony**

> W razie roszczenia osoby trzeciej opartego na twierdzeniu, że Rezultat narusza jej prawa, Wykonawca na własny koszt: (a) przystępuje do sporu lub przejmuje obronę w zakresie dopuszczalnym przez prawo; (b) zwalnia Zamawiającego z obowiązku zapłaty kwot zasądzonych lub ustalonych w ugodzie zaakceptowanej przez Wykonawcę oraz uzasadnionych kosztów obrony; (c) według wyboru Zamawiającego zastępuje lub modyfikuje sporny fragment albo uzyskuje licencję. Warunkiem jest zawiadomienie Wykonawcy w ciągu [x] dni od otrzymania roszczenia.

- *Kiedy stosować:* produkt szeroko dystrybuowany; Zamawiający nie chce sam prowadzić sporów.
- *Na co uważać:* określ stosunek do limitu z A8 (w limicie czy poza nim); wartość klauzuli zależy od wypłacalności i ubezpieczenia Wykonawcy; ochrona oferowana przez dostawców Narzędzi AI bywa warunkowa (np. włączone filtry, określony plan) i zwykle przysługuje klientowi dostawcy, nie Zamawiającemu.

**Wariant C – prototyp**

> Rezultat jest prototypem. Rękojmia za wady prawne Kodu z udziałem AI jest wyłączona, z wyjątkiem wad, o których Wykonawca wiedział i których nie ujawnił. Zamawiający nie wprowadza Rezultatu do użytku produkcyjnego bez odrębnego przeglądu i ustalenia zasad odpowiedzialności.

- *Kiedy stosować:* dowód koncepcji, kod jednorazowy, eksperyment wewnętrzny.
- *Na co uważać:* prototypy często trafiają na produkcję – przewidź obowiązek ponownej oceny; wyłączenie nie obejmuje szkody wyrządzonej umyślnie.

*Odwołania orientacyjne:* Dz.U. 1964 nr 16 poz. 93 (k.c.): art. 392, art. 473 § 2, art. 556³, art. 558, art. 638; Dz.U. 1994 nr 24 poz. 83 (pr. aut.): art. 55.

#### A5. Licencje open source i ryzyko powielenia kodu

**Wariant A – lista licencji i skan przed odbiorem**

> 1. Wykonawca włącza do Rezultatu komponenty open source wyłącznie na licencjach z Załącznika [nr] i zachowuje wymagane noty.
> 2. Przed odbiorem Wykonawca wykonuje analizę składu oprogramowania oraz porównanie Kodu z udziałem AI z kodem publicznie dostępnym, narzędziem [rodzaj], z progiem dopasowania […], i przekazuje raport.
> 3. Fragment dopasowany do kodu na licencji spoza listy Wykonawca przed odbiorem usuwa lub zastępuje.

- *Kiedy stosować:* oprogramowanie zamknięte, dystrybuowane lub licencjonowane dalej.
- *Na co uważać:* narzędzia porównują tylko ze znanymi zbiorami – brak dopasowania nie dowodzi braku powielenia; licencje permisywne też nakładają obowiązki (noty, atrybucja); ustal postępowanie z krótkimi, typowymi fragmentami.

**Wariant B – filtr po stronie narzędzia i oświadczenie**

> 1. Wykonawca używa Narzędzi AI z włączoną funkcją blokowania lub oznaczania propozycji pokrywających się z kodem publicznym, jeżeli narzędzie ją oferuje, i przechowuje dowód konfiguracji.
> 2. Wykonawca oświadcza, że według jego najlepszej wiedzy Rezultat nie zawiera kodu na licencji, która wymagałaby udostępnienia kodu źródłowego Rezultatu.

- *Kiedy stosować:* niższe ryzyko, usługa bez dystrybucji kodu, brak budżetu na pełny skan.
- *Na co uważać:* działanie filtra zależy od dostawcy i progu; formuła „według najlepszej wiedzy” ogranicza odpowiedzialność Wykonawcy; niektóre licencje wiążą obowiązki z udostępnianiem przez sieć, nie tylko z dystrybucją.

*Odwołania orientacyjne:* Dz.U. 1994 nr 24 poz. 83 (pr. aut.): art. 41, art. 74 ust. 4; poza tym treść danej licencji.

#### A6. Bezpieczeństwo: przegląd człowieka, testy, zapis kontroli, SBOM, podatności

Rozporządzenie (UE) 2024/2847 jest tu wyłącznie kontekstem. To, czy Rezultat jest produktem z elementami cyfrowymi i kto jest jego producentem, wymaga odrębnej oceny; poniższe postanowienia tego nie przesądzają.

**Wariant A – pełny (oprogramowanie udostępniane na rynku)**

> 1. Każdą zmianę zawierającą Kod z udziałem AI przegląda przed scaleniem osoba inna niż autor, mająca kwalifikacje w danym obszarze. Agent AI nie zatwierdza zmian.
> 2. Przed scaleniem zmiana przechodzi testy automatyczne, analizę statyczną, skan sekretów i skan zależności w zakresie z Załącznika [nr].
> 3. Wykonawca prowadzi Zapis kontroli i przechowuje go [x] lat od odbioru.
> 4. Z każdym wydaniem Wykonawca przekazuje SBOM w formacie [np. CycloneDX lub SPDX], obejmujący co najmniej zależności najwyższego poziomu.
> 5. O podatności w Rezultacie Wykonawca zawiadamia Zamawiającego w ciągu [24] godzin od jej stwierdzenia, a o podatności aktywnie wykorzystywanej – niezwłocznie, nie później niż w ciągu [x] godzin. Wykonawca współdziała przy usunięciu podatności i przy zgłoszeniach, do których Zamawiający może być zobowiązany.

- *Kiedy stosować:* Zamawiający udostępnia oprogramowanie na rynku lub przewiduje to w przyszłości.
- *Na co uważać:* jeżeli CRA ma zastosowanie, terminy zgłoszeń biegną dla producenta (wczesne ostrzeżenie w 24 godziny, zgłoszenie w 72 godziny), więc termin umowny dla Wykonawcy powinien być krótszy; obowiązki zgłoszeniowe stosuje się od 11 września 2026 r., zasadniczą część pozostałych – od 11 grudnia 2027 r.; ustal okres wsparcia i wynagrodzenie za usuwanie podatności po odbiorze.

**Wariant B – proporcjonalny (narzędzia wewnętrzne, prototypy)**

> 1. Kod z udziałem AI przegląda człowiek przed scaleniem do gałęzi głównej.
> 2. Zmiana przechodzi testy określone w definicji ukończenia.
> 3. Przy odbiorze Wykonawca przekazuje listę zależności z wersjami i licencjami.
> 4. Podatności o istotności [wysokiej / krytycznej] Wykonawca zgłasza w ciągu [x] dni roboczych.

- *Kiedy stosować:* oprogramowanie używane wyłącznie wewnętrznie, bez udostępniania na rynku.
- *Na co uważać:* zmiana przeznaczenia wymaga przejścia na Wariant A; ograniczony Zapis kontroli utrudni późniejsze wykazanie staranności.

*Odwołania orientacyjne:* rozporządzenie (UE) 2024/2847: art. 2, art. 3, art. 13, art. 14, art. 71, załącznik I.

#### A7. Poufność

**Wariant A – dostawca narzędzia jako odbiorca informacji**

> Wprowadzenie Informacji Poufnych do Narzędzia AI jest ich udostępnieniem dostawcy narzędzia. Jest dopuszczalne wyłącznie w narzędziach z Załącznika [nr] i dla klas informacji tam wskazanych. Za dostawcę narzędzia Wykonawca odpowiada jak za podwykonawcę.

- *Kiedy stosować:* standard przy dopuszczeniu narzędzi chmurowych.
- *Na co uważać:* sprawdź w warunkach dostawcy retencję, dostęp personelu dostawcy i sposób wykorzystania danych; udostępnianie bez zabezpieczeń może podważać argument, że informacja jest tajemnicą przedsiębiorstwa; zobowiązania Zamawiającego wobec jego klientów mogą wykluczać dalsze udostępnianie.

**Wariant B – wyłącznie środowisko kontrolowane**

> Informacje Poufne klasy […] przetwarzają wyłącznie Narzędzia AI uruchomione w infrastrukturze kontrolowanej przez [Zamawiającego / Wykonawcę], bez przesyłania treści do zewnętrznego dostawcy.

- *Kiedy stosować:* kod o wysokiej wartości, dane klienta końcowego objęte zakazem dalszego udostępniania.
- *Na co uważać:* telemetria, wtyczki i konektory mogą przesyłać dane mimo lokalnego modelu; doprecyzuj, co znaczy „kontrolowana”; uwzględnij koszt i jakość narzędzi.

*Odwołania orientacyjne:* Dz.U. 1993 nr 47 poz. 211 (u.z.n.k.): art. 11; Dz.U. 1964 nr 16 poz. 93 (k.c.): art. 474.

#### A8. Odpowiedzialność i jej granice

**Wariant A – limit ogólny z wyłączeniami**

> 1. Użycie Narzędzia AI nie zmienia zakresu odpowiedzialności Wykonawcy. Wykonawca odpowiada za Kod z udziałem AI jak za kod napisany samodzielnie i nie powołuje się na błąd narzędzia ani na warunki jego dostawcy.
> 2. Łączna odpowiedzialność Wykonawcy jest ograniczona do [x]% wynagrodzenia [netto za ostatnie 12 miesięcy]. Limit nie obejmuje: szkody wyrządzonej umyślnie, naruszenia §[A2], naruszenia §[A7] oraz roszczeń osób trzecich z §[A4].

- *Kiedy stosować:* typowa umowa wdrożeniowa lub ramowa.
- *Na co uważać:* wyłączenie odpowiedzialności za szkodę umyślną jest nieważne; ustal traktowanie rażącego niedbalstwa i utraconych korzyści; sprawdź, czy ubezpieczenie Wykonawcy obejmuje szkody związane z użyciem Narzędzi AI.

**Wariant B – kary umowne i podlimit dla ryzyk AI**

> 1. Za każde naruszenie §[A1] lub §[A2] Wykonawca płaci karę umowną [kwota], łącznie nie więcej niż [kwota]. Zamawiający może dochodzić odszkodowania przewyższającego karę.
> 2. Odpowiedzialność za roszczenia osób trzecich dotyczące Kodu z udziałem AI jest ograniczona do [kwota].

- *Kiedy stosować:* szkodę trudno wykazać (np. samo wprowadzenie danych do niedopuszczonego narzędzia).
- *Na co uważać:* sąd może zmniejszyć karę rażąco wygórowaną; bez zastrzeżenia nie można żądać odszkodowania ponad karę; kara za naruszenia trudne do wykrycia ma ograniczone znaczenie bez A9.

*Odwołania orientacyjne:* Dz.U. 1964 nr 16 poz. 93 (k.c.): art. 361, art. 471, art. 473 § 2, art. 474, art. 483, art. 484.

#### A9. Audyt i dowody

**Wariant A – audyt na żądanie**

> Zamawiający może nie częściej niż [x] razy w roku oraz po każdym incydencie sprawdzić wykonanie §[A1]–§[A7], z wyprzedzeniem [x] dni, samodzielnie lub przez audytora związanego poufnością. Wykonawca udostępnia Zapis kontroli, wykaz Narzędzi AI z konfiguracją, raporty skanów i SBOM. Audyt nie obejmuje danych innych klientów Wykonawcy.

- *Kiedy stosować:* wysoka ekspozycja, sektor regulowany, wymagania klienta końcowego.
- *Na co uważać:* ustal podział kosztów; dostęp do logów Narzędzi AI zależy od planu i dostawcy; treść poleceń może zawierać dane osób trzecich i pracowników Wykonawcy.

**Wariant B – pakiet dowodowy przy odbiorze**

> Z każdym odbiorem Wykonawca przekazuje: (a) oświadczenie z §[A1]; (b) eksport Zapisu kontroli dla odbieranych zmian; (c) raporty testów i skanów; (d) SBOM; (e) wykaz odstępstw. Materiały źródłowe Wykonawca przechowuje [x] lat od odbioru.

- *Kiedy stosować:* audyt u Wykonawcy byłby nieproporcjonalny; wielu małych wykonawców.
- *Na co uważać:* pakiet pochodzi od Wykonawcy – jego wartość zależy od integralności zapisów (podpisane commity, logi chronione przed zmianą); ustal format i retencję.

*Odwołania orientacyjne:* Dz.U. 1964 nr 16 poz. 93 (k.c.): art. 6.

---

### 1B. Umowa z członkiem zespołu (umowa o pracę lub B2B)

- **[UoP]** – wariant dla umowy o pracę; **[B2B]** – dla umowy z przedsiębiorcą; brak oznaczenia – oba przypadki. Strony: Organizacja (Pracodawca) oraz Członek zespołu (Pracownik albo Współpracownik). „Polityka” to dokument z Części 2.
- [UoP] Większość zasad lepiej umieścić w Polityce wprowadzonej jak regulacja wewnątrzzakładowa, a w umowie – odesłanie. Postanowienia mniej korzystne dla pracownika niż przepisy prawa pracy są nieważne.
- [B2B] Szczegółowe podporządkowanie co do sposobu, miejsca i czasu pracy bywa argumentem w sporze o charakter umowy. Opisuj wymagania wobec rezultatu i bezpieczeństwa, nie bieżące kierownictwo.

*Odwołania orientacyjne:* Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 18, art. 22 § 1 i § 1¹, art. 104.

#### B1. Ujawnienie użycia Narzędzi AI

**Wariant A – oznaczanie w toku pracy**

> Członek zespołu oznacza zmiany zawierające Kod z udziałem AI w sposób określony w pkt [7] Polityki i na pytanie recenzenta lub przełożonego wskazuje fragmenty pochodzące z Narzędzia AI.

- *Kiedy stosować:* organizacja ma politykę i przyjęty sposób oznaczania.
- *Na co uważać:* [UoP] obowiązek powinien wynikać z regulacji podanej do wiadomości pracownika; jeżeli oznaczenia służą ocenie pracy, uwzględnij zasady monitoringu (B9).

**Wariant B [B2B] – oświadczenie okresowe**

> Z każdym protokołem lub fakturą Współpracownik składa oświadczenie o użytych Narzędziach AI i zakresie ich użycia w rozliczanym okresie.

- *Kiedy stosować:* rozliczenie protokołami; Współpracownik pracuje poza narzędziami Organizacji.
- *Na co uważać:* niska szczegółowość; powiąż z przeniesieniem praw w protokole (B3).

*Odwołania orientacyjne:* Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 100 § 1 i § 2 pkt 2.

#### B2. Dopuszczone narzędzia i dane

**Wariant A – wyłącznie narzędzia i konta Organizacji**

> Do zadań na rzecz Organizacji Członek zespołu używa wyłącznie Narzędzi AI udostępnionych przez Organizację, na kontach służbowych. Nie wprowadza do nich sekretów ani danych klas [C3–C4] poza przypadkami dopuszczonymi w Polityce. Nie używa kont prywatnych do pracy z kodem ani dokumentacją Organizacji.

- *Kiedy stosować:* Organizacja udostępnia narzędzia (typowo [UoP]).
- *Na co uważać:* nieautoryzowane narzędzia pojawiają się, gdy służbowe nie wystarczają – przewidź szybki tryb zgłaszania potrzeb; [B2B] obejmij także sprzęt własny Współpracownika.

**Wariant B [B2B] – narzędzia własne spełniające kryteria**

> Współpracownik może używać własnych Narzędzi AI, jeżeli spełniają kryteria z pkt [4] Polityki i zostały zgłoszone [rola] przed pierwszym użyciem. Współpracownik odpowiada za ich konfigurację i warunki licencyjne, a na żądanie okazuje dowód konfiguracji. Do narzędzi własnych nie wprowadza danych osobowych ani sekretów.

- *Kiedy stosować:* niezależny wykonawca z własnym warsztatem.
- *Na co uważać:* plany indywidualne często różnią się od firmowych co do trenowania i retencji; za dane osobowe nadal odpowiada administrator – stąd zakaz w zdaniu trzecim.

*Odwołania orientacyjne:* rozporządzenie (UE) 2016/679: art. 5, art. 6, art. 28, art. 29, art. 32; Dz.U. 1993 nr 47 poz. 211 (u.z.n.k.): art. 11.

#### B3. Prawa autorskie; fragmenty, które mogą nie być utworem

**Wariant A [UoP]**

> 1. Tworzenie programów komputerowych, testów i dokumentacji, także z użyciem Narzędzi AI, należy do obowiązków Pracownika.
> 2. Pracownik przekazuje Pracodawcy wszystkie rezultaty pracy, również elementy, które nie są utworem, i nie korzysta z nich poza stosunkiem pracy.
> 3. W elementach wskazanych jako krytyczne Pracownik dokumentuje swój wkład twórczy w sposób określony w Polityce.

- *Kiedy stosować:* umowa o pracę.
- *Na co uważać:* prawa do programu stworzonego w ramach obowiązków pracowniczych przysługują pracodawcy z mocy ustawy, chyba że umowa stanowi inaczej; inne utwory (dokumentacja, grafika) pracodawca nabywa z chwilą przyjęcia, w granicach celu umowy – opisz zakres obowiązków precyzyjnie; fragmenty niebędące utworem chroni tylko poufność i obowiązek dbałości o dobro pracodawcy; ureguluj projekty poboczne i wkład do open source.

**Wariant B [B2B]**

> 1. Współpracownik przenosi na Organizację autorskie prawa majątkowe do rezultatów wskazanych w protokole, z chwilą [podpisania protokołu / zapłaty], na polach eksploatacji z §[…], wraz z prawem wykonywania i zezwalania na wykonywanie praw zależnych.
> 2. W zakresie, w jakim rezultat nie jest utworem, Współpracownik wydaje go Organizacji, nie korzysta z niego poza Umową i traktuje go jako Informację Poufną.
> 3. Współpracownik oświadcza, że warunki używanych przez niego Narzędzi AI nie ograniczają przeniesienia praw ani komercyjnego korzystania z wyników.

- *Kiedy stosować:* współpraca B2B.
- *Na co uważać:* forma pisemna pod rygorem nieważności; postanowienie obejmujące wszystkie przyszłe utwory twórcy jest w tej części nieważne – stąd przeniesienie w protokołach lub dla oznaczonego zakresu; jeżeli Współpracownik korzysta z pomocy innych osób, potrzebny jest pełny łańcuch nabycia praw.

*Odwołania orientacyjne:* Dz.U. 1994 nr 24 poz. 83 (pr. aut.): art. 1 ust. 1, art. 12, art. 41, art. 53, art. 74 ust. 3; Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 100 § 2 pkt 4.

#### B4. Wady prawne i roszczenia osób trzecich

**Wariant A [UoP] – obowiązek zgłoszenia zamiast rękojmi**

> Pracownik niezwłocznie zgłasza [rola] podejrzenie, że Kod z udziałem AI powiela cudzy kod lub narusza warunki licencji. Pracownik nie składa osobom trzecim oświadczeń o statusie prawnym kodu Pracodawcy.

- *Kiedy stosować:* umowa o pracę – rękojmia nie ma zastosowania, ryzyko prawne rezultatu ponosi pracodawca.
- *Na co uważać:* nie przenoś do umowy o pracę konstrukcji z B2B (rękojmia, zwolnienie z roszczeń); wobec osób trzecich za szkodę wyrządzoną przez pracownika przy wykonywaniu obowiązków odpowiada pracodawca.

**Wariant B [B2B] – rękojmia z rozdzieleniem ryzyk**

> 1. Współpracownik odpowiada za wady prawne rezultatów. To, że ujawniony Fragment wygenerowany nie jest utworem, nie stanowi wady prawnej, jeżeli Współpracownik wykonał obowiązki z §[B1]–§[B5].
> 2. W razie roszczenia osoby trzeciej Współpracownik współdziała w obronie i przekazuje posiadane dowody pochodzenia kodu.

- *Kiedy stosować:* współpraca B2B.
- *Na co uważać:* pełne zwolnienie z roszczeń przez jednoosobową działalność ma ograniczoną wartość ekonomiczną – rozważ limit (B8) i ubezpieczenie; zachowaj proporcję do wynagrodzenia.

*Odwołania orientacyjne:* Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 120; Dz.U. 1964 nr 16 poz. 93 (k.c.): art. 556³, art. 558, art. 638.

#### B5. Licencje open source i ryzyko powielenia kodu

**Wariant A – proces Organizacji**

> Członek zespołu nie włącza do kodu Organizacji propozycji Narzędzia AI, co do której narzędzie lub skan wskazały dopasowanie do kodu publicznego, bez decyzji [rola]. Nowe zależności dodaje wyłącznie w trybie pkt [7] Polityki.

- *Kiedy stosować:* Organizacja ma skan w potoku CI i osobę decyzyjną.
- *Na co uważać:* bez narzędzi po stronie Organizacji obowiązek jest niewykonalny – nie przenoś na osobę kontroli, której nie może przeprowadzić.

**Wariant B [B2B] – rozdzielenie projektów i oświadczenie**

> 1. Współpracownik nie wprowadza do Narzędzi AI kodu osób trzecich objętego ograniczeniami i nie przenosi do rezultatów kodu z innych projektów, w tym projektów swoich innych klientów.
> 2. Do pracy na rzecz Organizacji Współpracownik używa odrębnej przestrzeni roboczej narzędzia, bez współdzielonej historii ani pamięci.
> 3. Przy każdym rozliczeniu Współpracownik oświadcza, że według jego wiedzy rezultaty nie zawierają kodu na licencjach spoza Załącznika [nr].

- *Kiedy stosować:* Współpracownik pracuje równolegle dla kilku podmiotów.
- *Na co uważać:* funkcje pamięci i historii narzędzi mogą przenosić kontekst między klientami; oświadczenie nie zastępuje skanu po stronie Organizacji.

*Odwołania orientacyjne:* Dz.U. 1994 nr 24 poz. 83 (pr. aut.): art. 74 ust. 4; Dz.U. 1993 nr 47 poz. 211 (u.z.n.k.): art. 11.

#### B6. Bezpieczeństwo

**Wariant A – obowiązki każdego członka zespołu**

> Członek zespołu: (a) przed zgłoszeniem do przeglądu czyta każdą zmianę i potrafi ją wyjaśnić; (b) nie scala własnych zmian zawierających Kod z udziałem AI bez przeglądu innej osoby; (c) nie nadaje Agentowi AI uprawnień szerszych niż w pkt [6] Polityki i nie przekazuje mu własnych poświadczeń; (d) zgłasza podatności i incydenty w trybie pkt [9] Polityki niezwłocznie, nie później niż w ciągu [x] godzin.

- *Kiedy stosować:* domyślnie, dla wszystkich.
- *Na co uważać:* wymagania muszą być wykonalne (dostępni recenzenci, czas na przegląd); zgłoszenie w dobrej wierze nie powinno rodzić negatywnych konsekwencji, inaczej incydenty będą ukrywane.

**Wariant B – role z uprawnieniami scalania i wydawania**

> Osoba w roli [opiekun repozytorium / właściciel wydania] dodatkowo: (a) przed wydaniem potwierdza kompletność Zapisu kontroli i SBOM; (b) nie uruchamia Agentów AI z dostępem do środowiska produkcyjnego ani sekretów produkcyjnych; (c) uczestniczy w obsłudze podatności w trybie pkt [9] Polityki.

- *Kiedy stosować:* osoby z prawem scalania do gałęzi chronionych lub publikowania wydań; łączy się z Wariantem A.
- *Na co uważać:* [UoP] nowe obowiązki mogą wymagać zmiany zakresu czynności, a dostępność poza godzinami pracy podlega przepisom o czasie pracy; [B2B] dyżury wyceń odrębnie.

*Odwołania orientacyjne:* Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 100 § 2 pkt 4, art. 151⁵; rozporządzenie (UE) 2024/2847: art. 13, art. 14 (kontekst, bez przesądzania zastosowania).

#### B7. Poufność

**Wariant A [UoP]**

> Pracownik zachowuje w tajemnicy informacje, których ujawnienie mogłoby narazić Pracodawcę na szkodę. Wprowadzenie takich informacji do Narzędzia AI spoza listy dopuszczonych albo z konta prywatnego jest traktowane jak ujawnienie osobie trzeciej. Obowiązek dotyczący tajemnicy przedsiębiorstwa trwa także po ustaniu zatrudnienia.

- *Kiedy stosować:* umowa o pracę.
- *Na co uważać:* zakaz konkurencji po ustaniu zatrudnienia to odrębna, odpłatna umowa – nie zastępuj jej klauzulą poufności; wskaż pracownikowi listę narzędzi i klasy danych, bo obowiązek musi być możliwy do wykonania.

**Wariant B [B2B]**

> Współpracownik zachowuje poufność Informacji Poufnych w czasie Umowy i [x] lat po jej zakończeniu. Nie wprowadza ich do Narzędzi AI innych niż dopuszczone. Po zakończeniu Umowy usuwa Informacje Poufne z własnych narzędzi i kont oraz potwierdza to w formie dokumentowej.

- *Kiedy stosować:* współpraca B2B.
- *Na co uważać:* możliwość usunięcia danych z narzędzia chmurowego zależy od funkcji dostawcy; karę umowną za naruszenie sąd może zmniejszyć, gdy jest rażąco wygórowana.

*Odwołania orientacyjne:* Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 100 § 2 pkt 4 i 5, art. 101²; Dz.U. 1993 nr 47 poz. 211 (u.z.n.k.): art. 11; Dz.U. 1964 nr 16 poz. 93 (k.c.): art. 484 § 2.

#### B8. Odpowiedzialność i jej granice

**Wariant A [UoP] – zasady Kodeksu pracy**

> Za szkodę wyrządzoną Pracodawcy wskutek naruszenia obowiązków z §[B1]–§[B7] Pracownik odpowiada na zasadach Kodeksu pracy.

- *Kiedy stosować:* umowa o pracę.
- *Na co uważać:* przy winie nieumyślnej odszkodowanie nie przewyższa trzymiesięcznego wynagrodzenia, przy umyślnej obejmuje pełną szkodę; kary umowne za naruszenie obowiązków pracowniczych są co do zasady kwestionowane; katalog kar porządkowych jest zamknięty; to, czy naruszenie jest ciężkim naruszeniem podstawowych obowiązków, zależy od okoliczności, nie od zapisu w umowie.

**Wariant B [B2B] – limit, wyłączenia, kara umowna**

> 1. Odpowiedzialność Współpracownika jest ograniczona do [x-krotności miesięcznego wynagrodzenia / kwoty]. Limit nie obejmuje szkody wyrządzonej umyślnie, naruszenia §[B7] ani wprowadzenia sekretów lub danych klasy [C4] do niedopuszczonego Narzędzia AI.
> 2. Za naruszenie §[B7] albo wprowadzenie sekretów lub danych klasy [C4] do niedopuszczonego Narzędzia AI Współpracownik płaci karę umowną [kwota] za każdy przypadek. Organizacja może dochodzić odszkodowania przewyższającego karę.

- *Kiedy stosować:* współpraca B2B.
- *Na co uważać:* zachowaj proporcję do wynagrodzenia; jeżeli współpraca ma cechy stosunku pracy, może zostać tak zakwalifikowana, a wtedy stosuje się ograniczenia z Wariantu A; sprawdź zakres ubezpieczenia OC Współpracownika.

*Odwołania orientacyjne:* Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 22 § 1¹, art. 52 § 1 pkt 1, art. 108, art. 114–122; Dz.U. 1964 nr 16 poz. 93 (k.c.): art. 473 § 2, art. 483, art. 484.

#### B9. Audyt i dowody

**Wariant A [UoP] – rejestrowanie użycia narzędzi służbowych**

> Pracodawca rejestruje użycie służbowych Narzędzi AI (użytkownik, czas, repozytorium, narzędzie) w celu i zakresie opisanych w [regulaminie pracy / obwieszczeniu]. Treść poleceń i odpowiedzi przegląda wyłącznie [rola], w razie incydentu lub uzasadnionego podejrzenia naruszenia, z udokumentowaniem przyczyny.

- *Kiedy stosować:* umowa o pracę; Organizacja prowadzi logi narzędzi.
- *Na co uważać:* monitoring wymaga określenia celu, zakresu i sposobu w układzie zbiorowym, regulaminie lub obwieszczeniu oraz poinformowania pracowników z wyprzedzeniem; treść poleceń może zawierać informacje prywatne – stosuj minimalizację i ograniczoną retencję.

**Wariant B [B2B] – przechowywanie i udostępnianie dowodów**

> Przez [x] miesięcy od rozliczenia Współpracownik przechowuje: wykaz użytych Narzędzi AI z konfiguracją, historię zmian z oznaczeniami oraz wyniki testów. Udostępnia je Organizacji w ciągu [x] dni od żądania, także na potrzeby sporu z osobą trzecią lub badania due diligence.

- *Kiedy stosować:* współpraca B2B.
- *Na co uważać:* Organizacja nie ma dostępu do logów narzędzi własnych Współpracownika; retencja nie może naruszać poufności wobec jego innych klientów.

*Odwołania orientacyjne:* Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 22², art. 22³; rozporządzenie (UE) 2016/679: art. 5, art. 13; Dz.U. 1964 nr 16 poz. 93 (k.c.): art. 6.

---

## CZĘŚĆ 2. Polityka korzystania z asystentów AI – szablon

Numeracja punktów odpowiada odesłaniom z Części 1B. Pola […] uzupełnia organizacja; wiersze przykładowe w tabelach można usunąć.

### Polityka korzystania z asystentów AI w [nazwa organizacji]

| Wersja | Data wejścia w życie | Właściciel | Zatwierdził | Następny przegląd |
|---|---|---|---|---|
| […] | […] | […] | […] | […] |

#### 1. Cel

Polityka określa zasady użycia Narzędzi AI przy wytwarzaniu oprogramowania w [organizacja], aby:

1. ograniczać ryzyko ujawnienia danych i sekretów;
2. utrzymać odpowiedzialność człowieka za każdą zmianę w kodzie;
3. pomagać udokumentować sposób powstania i kontroli kodu.

Polityka nie zastępuje [polityki bezpieczeństwa informacji / regulaminu pracy / umów z klientami]. W razie rozbieżności stosuje się […].

#### 2. Zakres

- **Osoby:** [pracownicy / współpracownicy B2B / wykonawcy / stażyści].
- **Systemy:** [repozytoria, środowiska, potoki CI/CD].
- **Narzędzia:** asystenci w edytorze, czaty, Agenci AI, narzędzia przeglądu kodu oraz wtyczki i konektory rozszerzające ich uprawnienia.
- **Wyłączenia:** [np. eksperymenty na danych syntetycznych w piaskownicy].

#### 3. Role

| Rola | Osoba / zespół | Odpowiada za |
|---|---|---|
| Właściciel polityki | […] | treść, przegląd, decyzje o wyjątkach |
| Bezpieczeństwo | […] | ocenę narzędzi, uprawnienia agentów, incydenty |
| Ochrona danych [inspektor ochrony danych, jeżeli wyznaczony] | […] | ocenę przetwarzania danych osobowych w narzędziach |
| Opiekun repozytorium | […] | reguły gałęzi, przegląd, Zapis kontroli |
| Przełożony zespołu | […] | stosowanie polityki w zespole, szkolenia |
| Użytkownik | każda osoba objęta polityką | zgłaszane przez siebie zmiany, ujawnienie użycia AI |

#### 4. Dopuszczone narzędzia

| Narzędzie | Plan i konfiguracja | Tryb (uzupełnianie / czat / agent) | Najwyższa klasa danych | Trenowanie na danych wyłączone | Retencja u dostawcy | Region | Właściciel | Data oceny |
|---|---|---|---|---|---|---|---|---|
| […] | […] | […] | […] | [tak / nie] | […] | […] | […] | […] |

- Używa się wyłącznie narzędzi z listy, na kontach służbowych z [SSO / MFA].
- Kryteria wpisu na listę: […].
- Wniosek o nowe narzędzie składa się do [rola]; termin oceny: [x] dni.
- Wtyczki i konektory ocenia się jak odrębne narzędzia.
- Pozostałe systemy AI, także wbudowane w inne programy, można prowadzić w [rejestrze systemów AI](ai-systems-register.md).
- Ocenę powtarza się co [x] miesięcy oraz po zmianie warunków dostawcy.

#### 5. Klasy danych

| Klasa | Przykłady | Narzędzia chmurowe z listy | Narzędzia w środowisku kontrolowanym | Narzędzia spoza listy |
|---|---|---|---|---|
| C1 Publiczne | kod open source, dokumentacja publiczna | tak | tak | [tak / nie] |
| C2 Wewnętrzne | kod własny bez danych klientów | [tak] | tak | nie |
| C3 Poufne | kod i dane klientów, architektura, informacje niepubliczne | [tak, jeżeli umowa z klientem na to pozwala] | [tak] | nie |
| C4 Zastrzeżone | sekrety, dane osobowe, dane produkcyjne | nie [dane osobowe: wyłącznie po decyzji (rola), przy podstawie prawnej i umowie powierzenia] | [decyzja (rola)] | nie |

- Sekretów nie wprowadza się do żadnego Narzędzia AI.
- Przed wklejeniem logów, zrzutów i danych testowych usuwa się z nich dane osobowe i sekrety.
- Pliki wyłączone z kontekstu narzędzi: [np. pliki konfiguracyjne z poświadczeniami, klucze, zrzuty baz].
- W razie wątpliwości stosuje się klasę wyższą.

*Odwołania orientacyjne:* rozporządzenie (UE) 2016/679: art. 5, art. 6, art. 9, art. 28, art. 32.

#### 6. Zasady uprawnień agentów

- **Najmniejsze uprawnienia.** Agent AI działa w [gałęzi roboczej / kontenerze / piaskownicy], bez dostępu do [środowiska produkcyjnego, sekretów produkcyjnych, danych C4].
- **Tożsamość.** Agent używa odrębnej tożsamości technicznej [wzorzec nazwy], nie poświadczeń użytkownika. Tokeny są krótkotrwałe, o zakresie […].
- **Odpowiedzialność.** Za działania agenta odpowiada osoba, która go uruchomiła.

| Działanie | Bez potwierdzenia | Po potwierdzeniu człowieka | Zabronione |
|---|---|---|---|
| odczyt repozytorium, uruchomienie testów lokalnie (testy z gałęzi chronionej; w repozytoriach zewnętrznych i dla zmian w skryptach – po potwierdzeniu) | ✔ | | |
| zapis plików w gałęzi roboczej | ✔ | | |
| instalacja zależności z [zaufanego rejestru] | | ✔ | |
| połączenia sieciowe poza listą dozwolonych domen | | ✔ | |
| zmiana konfiguracji CI/CD, migracje bazy danych | | ✔ | |
| zapis do gałęzi chronionej, scalanie, publikacja wydania | | | ✔ |
| dostęp do produkcji, zmiana uprawnień, wyłączanie zabezpieczeń lub logów | | | ✔ |

- Treści zewnętrzne (strony, zgłoszenia, pliki, wyniki narzędzi) agent traktuje jako dane, nie polecenia.
- Tryby automatycznej akceptacji działań są wyłączone poza [piaskownicą].
- Agent nie zatwierdza zmian i nie jest jedynym recenzentem.
- [rola] może natychmiast cofnąć uprawnienia agenta; procedura: […].

#### 7. Przegląd i zatwierdzanie zmian

- Autorem zmiany jest człowiek: czyta ją w całości i potrafi ją wyjaśnić.
- Użycie AI oznacza się przez [np. znacznik `AI-Assisted: <narzędzie>` w opisie zmiany]; próg istotności: […].
- Zmianę przegląda co najmniej [1 / 2] osoba inna niż autor. Dla ścieżek krytycznych [uwierzytelnianie, kryptografia, płatności, infrastruktura] wymagany jest [właściciel kodu i zespół bezpieczeństwa].
- Kontrole automatyczne przed scaleniem: [testy, analiza statyczna, skan sekretów, skan zależności i licencji, porównanie z kodem publicznym].
- Przegląd wykonany przez AI może uzupełniać przegląd człowieka; nie zastępuje go.
- Nową zależność zaproponowaną przez AI sprawdza się przed dodaniem: czy pakiet istnieje, kto go utrzymuje, na jakiej jest licencji.
- Reguły gałęzi chronionych: […].

#### 8. Zapis dowodowy

| Zapis | Źródło | Retencja | Właściciel |
|---|---|---|---|
| historia zmian z oznaczeniem użycia AI | system kontroli wersji | […] | […] |
| przeglądy i zatwierdzenia | platforma repozytoriów | […] | […] |
| wyniki testów i skanów | potok CI/CD | […] | […] |
| SBOM każdego wydania | potok wydania | […] | […] |
| działania agentów (polecenia, wywołania narzędzi, potwierdzenia) | […] | […] | […] |
| rejestr narzędzi i ich ocen | […] | […] | […] |
| rejestry wyjątków, incydentów i szkoleń | […] | […] | […] |

- Zapisy chroni się przed zmianą przez [mechanizm].
- Treść poleceń i odpowiedzi: [nie jest przechowywana / jest przechowywana przez (x) dni; dostęp: (rola)].
- Zapis pomaga udokumentować, kto i jak skontrolował zmianę. Nie przesądza o jakości kodu.

*Odwołania orientacyjne (rejestrowanie aktywności pracowników):* Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 22², art. 22³; rozporządzenie (UE) 2016/679: art. 5, art. 13.

#### 9. Incydenty

Incydentem jest w szczególności: wprowadzenie sekretu lub danych C3–C4 do niedopuszczonego narzędzia; działanie agenta poza nadanymi uprawnieniami; wykonanie przez agenta poleceń zawartych w treści zewnętrznej; wykrycie w kodzie fragmentu powielonego z kodu objętego licencją; podatność wprowadzona Kodem z udziałem AI; użycie narzędzia spoza listy.

1. **Zgłoszenie:** do [kanał / rola], w ciągu [x] godzin od stwierdzenia.
2. **Działania natychmiastowe:** unieważnienie sekretu, cofnięcie uprawnień agenta, zabezpieczenie logów.
3. **Ocena** przez [rola]: czy doszło do naruszenia ochrony danych osobowych; czy umowa wymaga zawiadomienia klienta; czy zdarzenie dotyczy podatności w produkcie udostępnionym na rynku.
4. **Przegląd po incydencie:** bez przypisywania winy; wnioski trafiają do polityki i szkoleń.
5. Osoba zgłaszająca w dobrej wierze nie ponosi negatywnych konsekwencji z powodu samego zgłoszenia.

*Odwołania orientacyjne:* rozporządzenie (UE) 2016/679: art. 33; rozporządzenie (UE) 2024/2847: art. 14 (kontekst, bez przesądzania zastosowania).

#### 10. Szkolenia

- **Zakres:** [zasady polityki; klasy danych; ograniczenia narzędzi, w tym błędne i zmyślone odpowiedzi; przegląd Kodu z udziałem AI; uprawnienia agentów i wstrzykiwanie poleceń; licencje; zgłaszanie incydentów].
- **Kto i kiedy:** każda osoba przed nadaniem dostępu do narzędzi; odświeżenie co [x] miesięcy; moduł dodatkowy dla [ról].
- **Zapis:** uczestnicy, data, zakres, materiały – w [system].

> **Kontekst prawny (orientacyjnie).** Rozporządzenie (UE) 2024/1689, art. 4, w brzmieniu nadanym rozporządzeniem (UE) 2026/1744, które weszło w życie 27 lipca 2026 r.: dostawcy i podmioty stosujące systemy AI podejmują środki wspierające rozwój kompetencji w zakresie AI u personelu i innych osób, które w ich imieniu zajmują się działaniem i wykorzystaniem systemów AI, z uwzględnieniem wiedzy, doświadczenia i wykształcenia tych osób oraz kontekstu użycia. Przepis zastrzega, że nie chodzi o osiągnięcie określonego poziomu kompetencji przez konkretną osobę. Polityka nie przesądza, czy organizacja ma status dostawcy lub podmiotu stosującego (art. 3 pkt 3 i 4 tego rozporządzenia) ani jakie środki są w jej sytuacji odpowiednie. Zapis szkoleń z tego punktu pomaga udokumentować podjęte środki. Aktualne brzmienie przepisu sprawdź w EUR-Lex.

*Odwołania orientacyjne (szkolenia pracowników):* Dz.U. 1974 nr 24 poz. 141 (k.p.): art. 94¹³.

#### 11. Wyjątki

- Wniosek do [rola] zawiera: zakres, uzasadnienie, ocenę ryzyka, środki kompensujące, termin wygaśnięcia (nie dłużej niż [x] dni).
- Decyzję podejmuje [właściciel polityki wspólnie z zespołem bezpieczeństwa]; decyzje trafiają do rejestru wyjątków.
- Wyjątków nie udziela się dla: sekretów w narzędziach zewnętrznych, [dostępu agentów do produkcji], […].
- Wyjątek wygasa w terminie; przedłużenie wymaga nowego wniosku.

#### 12. Przegląd polityki

- Przegląd odbywa się co [6 / 12] miesięcy oraz po: istotnym incydencie; zmianie warunków dostawcy narzędzia; wprowadzeniu nowego trybu pracy (np. agentów działających bez nadzoru); zmianie przepisów lub umów z klientami.
- Dane do przeglądu: [liczba incydentów i wyjątków, odsetek zmian z kompletnym Zapisem kontroli, wyniki skanów, zgłoszenia zespołów].
- Sposób ogłoszenia zmian i termin ich wejścia w życie: […].

| Wersja | Data | Zmiana | Autor |
|---|---|---|---|
| […] | […] | […] | […] |

---

## English

**The clauses and the policy template are available in Polish only; this section is a summary.**

**Generated by an AI model (Claude Fable 5.2, Anthropic). Educational material only.** It may contain errors or outdated references and has not been reviewed as legal advice for any specific case. Kit author: Michał Nowakowski, [www.legalarchitect.pl](https://www.legalarchitect.pl).

This draft is an educational template for an open set of materials on working safely with AI coding assistants. It is not legal advice or a legal opinion, creates no client–counsel relationship, and needs review by a lawyer for any specific matter.

**Part 1** gives model contract clauses for AI-assisted code, separately for (a) agreements with a contractor or software house and (b) agreements with a team member (employment or B2B). Topics: disclosure of AI tool use; permitted tools and data; copyright, including the risk that AI-generated fragments are not copyright works and what that means for assignment and for warranty against legal defects; open-source licences and reproduced code; security (human review, tests, control records, SBOM, vulnerability reporting, with the Cyber Resilience Act as context only); confidentiality; liability and its limits; audit and evidence. Each clause comes as selectable variants with "when to use" and "watch out for" notes.

**Part 2** is a fill-in policy template: purpose, scope, roles, permitted tools, data classes, agent permissions, review and approval of changes, evidence records, incidents, training (with a cautious reference to Article 4 of the AI Act as amended by Regulation (EU) 2026/1744), exceptions, and policy review.

All references to Polish and EU legislation are indicative and should be checked against the current text.
