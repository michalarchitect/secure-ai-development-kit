# Jak pomóc / Contributing

[Polski](README.md) · [English](README.en.md) · [Zasady współpracy / Code of conduct](CODE_OF_CONDUCT.md)

Najbardziej pomagają zgłoszenia: „utknąłem na kroku…”, wynik powtórzonego ćwiczenia, niejasne słowo lub błąd w kontroli. Podaj plik, krok, oczekiwany i rzeczywisty rezultat oraz wersję narzędzia. Używaj danych syntetycznych; nie publikuj sekretów ani danych klienta.

Zmiany proponuj w osobnej gałęzi i PR. Aktualizuj równocześnie treść polską i angielską albo jawnie oznacz brak tłumaczenia. Nie przedstawiaj przykładowego wyniku jako przeprowadzonego testu. Powtarzalne wyniki skilli wymagają wersji modelu, ustawień, instrukcji, kryterium i dowodu działania.

Przed PR: uruchom `python3 -m unittest discover -s examples -p 'test_*.py' -v`, `python3 examples/check_materials.py` oraz `python3 -I examples/find_hidden_chars.py` na zmienionych plikach. Szablon PR przypomina o tych krokach. Przejrzyj zmienione pliki i uzupełnij zapis zmiany. Te kontrole nie zastępują skanera sekretów ani oceny eksperta. Zgłaszając zmianę, zgadzasz się na jej udostępnienie na licencjach zestawu: CC BY 4.0 dla treści, Apache 2.0 dla kodu ([LICENSING.md](LICENSING.md)). Zgłaszaj tylko materiały, do których masz prawa. Jeśli korzystałeś z narzędzi AI, napisz w opisie PR, z których i do czego. Nie kopiuj treści norm ISO ani opisów z publikacji OWASP (licencja CC BY-SA 4.0 wymagałaby innej licencji dla takiego fragmentu).

## English

Report the file, exact step, expected/actual outcome and tool version. Synthetic examples, confusing terms and reproducible failures are useful. Do not publish secrets or customer data. Submit a branch and PR; update both languages or explicitly mark a translation gap. Never present illustrative outputs as measured results.

Run the three commands above, review the diff and complete a change record. These checks are not a secret scanner or expert assessment. Record model/settings/instructions/criteria/action evidence for skill results. By contributing you agree to license your contribution under CC BY 4.0 (content) and Apache 2.0 (code), see [LICENSING.md](LICENSING.md). Contribute only material you have rights to. If you used AI tools, say which and for what in the PR description. Do not copy ISO standard text or descriptive text from OWASP publications.
