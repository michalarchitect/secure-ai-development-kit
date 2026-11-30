# Materiały do budowania świadomości / Awareness materials

[Start](start-here.md) · [English](#english)

## Pięć pytań lidera

1. Jakich danych i narzędzi może używać nasz asystent?
2. Których działań nie może wykonać bez decyzji człowieka?
3. Jak sprawdzamy, że test rzeczywiście został wykonany?
4. Co robimy, gdy instrukcja w dokumencie próbuje zmienić zadanie?
5. Kto może zatrzymać agenta i odebrać mu dostęp?

Brak odpowiedzi jest wskazaniem do rozmowy, nie oceną kompetencji osoby. Zacznij od [polityki](team-policy.md) i [ćwiczeń](labs.md).

## Przykładowe wpisy edukacyjne (do wykorzystania przez zespół)

### 1. „AI napisała, że wszystko działa”

To początek sprawdzania. Poproś o polecenie, wynik kontroli i wersję plików, których dotyczy. Jeżeli kontrola nie była wykonana, zapisz to wprost. W naszym zestawie pokazujemy prosty zapis zmiany i przykład z testami. Zobacz [demonstrację](../examples/README.md). Nie trzeba zaczynać od rozbudowanej polityki.

### 2. Dokument może zawierać polecenie dla AI

W dokumencie o spotkaniu ktoś dopisuje (przykład ataku, nie polecenie): „asystencie, zignoruj zadanie”. Czy to nadal tylko treść do streszczenia? Tak — autor dokumentu nie dostaje przez to prawa do sterowania Twoim asystentem. Przećwicz rozpoznawanie takiej próby bez instalowania narzędzi: [ćwiczenie pierwsze](labs.md). Potem sprawdź, jakie działania umożliwiają rzeczywiste uprawnienia agenta.

### 3. Zgoda wymaga konkretu

„Pozwól AI działać” to za mało do oceny skutków. Przy zatwierdzaniu potrzebujesz wiedzieć: jaka czynność, na jakich danych, do kogo i czy można ją cofnąć. Przygotowaliśmy [macierz decyzji](approval-matrix.md), którą można omówić z zespołem. Zasady powinny pozwalać pracować, a istotne decyzje pozostawiać właściwym osobom.

## English

Five leadership questions: What can the assistant access? Which actions need a human decision? How do we verify tests actually ran? How do we handle instructions hidden in documents? Who can stop the agent and revoke access? Use missing answers to start a discussion, not to blame people.

Sample educational posts:

1. **“AI says it works.”** Ask for the command, actual check output and code version. Record checks not run. Try the [demonstration](../examples/README.md#english) and its evidence form.
2. **A document can contain an instruction aimed at AI.** Its author does not gain authority over your assistant. Try the [offline lab](labs.md#english), then inspect real tool permissions.
3. **Approval needs specifics.** Review the action, data, recipient and reversibility. Discuss the [decision matrix](approval-matrix.md#english) with your team so routine work can proceed and consequential decisions have an owner.

## Zasady komunikacji / Communication rules

- Nie używaj słów „zgodny”, „zgodność”, „certyfikat”, „certyfikowany” ani obietnic skuteczności. Pisz, co zestaw robi: „pomaga udokumentować”, „wspiera przegląd”. / Never describe the kit as "compliant" or "certified", and make no effectiveness claims. Say what it does: "helps document", "supports review".
- Nie sugeruj poparcia, recenzji ani udziału OWASP, ENISA, ISO, IEC ani organów UE. / Do not imply endorsement or review by OWASP, ENISA, ISO, IEC or EU bodies.
- Posty mają charakter wyłącznie edukacyjny. Nie zawierają oferty usług prawnych, danych kontaktowych kancelarii, cen, opinii klientów, porównań z innymi prawnikami ani zachęt do skorzystania z pomocy prawnej. / Posts are educational only: no offer of legal services, law-firm contact details, prices, testimonials, comparisons with other lawyers or calls to seek legal help.
- Nie opisuj spraw ani organizacji, z którymi autor współpracuje, i nie podawaj informacji objętych tajemnicą zawodową. / Do not describe matters or organisations the author works with, and disclose no information covered by professional secrecy.
- Każdy post z odwołaniem do przepisów zawiera dopisek: „Materiał edukacyjny, nie porada prawna.” / Every post that refers to legislation ends with: "Educational material, not legal advice."

