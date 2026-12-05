# Pierwsza bezpieczna zmiana / First safe change

[Start](../README.md) · [English](#english)

## Historia

Anna ma dokument. Piotr nie może go czytać. Dodajemy funkcję pokazującą tytuł dokumentu. Tytuł również może zawierać informacje prywatne, dlatego ta sama kontrola dostępu musi działać przed jego zwróceniem.

To zamknięty przykład edukacyjny: bez sieci, prawdziwych kont, bazy danych i instalowania bibliotek. Wymaga istniejącego Pythona 3.9 lub nowszego. Nie uruchamia serwera. Tożsamości są syntetyczne; w prawdziwej aplikacji muszą pochodzić z zaufanego mechanizmu logowania, a nie z pola wpisanego przez użytkownika.

## Zobacz gotowy rezultat

Pobierz pliki repozytorium i otwórz terminal w jego głównym folderze. Wpisz:

```sh
python3 -m unittest discover -s examples -p 'test_*.py' -v
```

Na Windows z zainstalowanym launcherem użyj `py -3` zamiast `python3`. Oczekiwane zakończenie: 9 testów (6 dla przykładu i 3 dla `find_hidden_chars.py`) i `OK`. To oczekiwanie; rzeczywisty wynik tej wersji zapisano w [raporcie weryfikacji](../docs/validation.md). Jeśli polecenie nie istnieje, przejdź [ćwiczenie bez kodowania](../docs/labs.md) lub poproś o pomoc w uruchomieniu przykładu.

Otwórz [kod](document_access.py) i [testy](test_document_access.py). Nowa funkcja `document_preview` wywołuje istniejącą kontrolę `get_document`, zanim zwróci tytuł. Testy sprawdzają właściciela, inną osobę, brak zalogowania, nieistniejący dokument i brak zmiany danych.

## Spróbuj z asystentem

W osobnej kopii folderu usuń wyłącznie funkcję `document_preview`, pozostawiając istniejącą kontrolę i testy. Uruchomienie testów będzie wtedy kończyć się błędem importu — to celowy stan początkowy. Nie usuwaj ani nie pomijaj testów. Nie usuwaj funkcji z głównej kopii.

Wczytaj [zasady](../docs/tool-compatibility.md), potem przekaż zadanie:

> Dodaj document_preview(documents, document_id, authenticated_user), która zwraca wyłącznie słownik z tytułem dokumentu. Dostęp ma wyłącznie właściciel. Zachowaj istniejące kontrole i testy. Nie dodawaj zależności ani połączeń sieciowych. Pracuj tylko w tej kopii przykładu. Uruchom testy, pokaż rzeczywisty wynik i przygotuj zapis zmiany z pustymi polami zatwierdzenia.

Przejrzyj zmiany. Czy wywołano kontrolę przed odczytaniem tytułu? Czy test dla Piotra pozostał? Czy wynik polecenia zgadza się z opisem? Zapisz kontrolę według [szablonu](../docs/change-record.md). W czacie bez narzędzi AI nie uruchomi testów — wykonaj je sam i oznacz, kto wykonał kontrolę.

## Ilustracyjny zapis — nie pomiar agenta

- Zadanie: dodać podgląd tytułu przy zachowaniu kontroli właściciela.
- Zmieniony plik: `document_access.py`, funkcja `document_preview`.
- Zależności, sieć, sekrety: brak.
- Kontrola: powyższe polecenie; wynik wpisz dopiero po uruchomieniu.
- Ograniczenia: brak prawdziwego uwierzytelniania, HTTP, trwałego przechowywania i oceny całej aplikacji.
- Recenzent, decyzja, data: **pozostają puste do decyzji człowieka**.

Ten przykład nie jest bazą aplikacji produkcyjnej. Przejście testów nie dowodzi skuteczności skilli. Oddzielne porównanie opisuje [protokół](../docs/evaluation-plan.md).

## English

Anna owns a document; Piotr must not read it. Add a title preview while preserving the ownership check. Titles may also be sensitive. This offline teaching example uses synthetic identities, no network/server/database and no external packages. It requires an existing Python 3.9+. Real applications must obtain identity from trusted authentication, not user input.

From the repository root run the command above (`py -3` may replace `python3` on Windows). Expect nine tests (six for this example, three for `find_hidden_chars.py`) and `OK`; the [validation record](../docs/validation.md) contains the actual result. Inspect the [code](document_access.py) and [tests](test_document_access.py).

For an assistant exercise, use a disposable copy and remove only `document_preview`, retaining all tests and `get_document`. The initial import error is expected. Load the [instructions](../docs/tool-compatibility.md#english), then request:

> Add document_preview(documents, document_id, authenticated_user), returning only a title dictionary. Only the owner may access it. Keep existing controls and tests. Add no dependencies or network access. Work only in this example copy. Run tests, show the actual result and prepare a change record with blank approval fields.

Inspect the diff, ownership check, retained rejection test and actual command output. In a chat without execution tools, run tests yourself and record who ran them. An illustrative record describes the new function, no dependencies/network/secrets, actual results only after execution, limitations and blank human approval fields. This is not a production starter or proof of skill effectiveness; use the separate [evaluation protocol](../docs/evaluation-plan.md#english).
