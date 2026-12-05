# Przykład: SBOM w procesie wydania / Example: SBOM in the release pipeline

[English](#english)

[`sbom-release.yml`](sbom-release.yml) to przykładowy workflow GitHub Actions dla projektu w Pythonie. Przeprowadza SBOM przez cykl życia opisany przez ENISA: generowanie, uzupełnienie wymaganych pól, walidację, kontrolę pól, podpis (atestację), skan podatności i przechowanie dowodów. Workflow nie działa w tym repozytorium. **Działający przykład:** [michalarchitect/secure-ai-kit-sbom-demo](https://github.com/michalarchitect/secure-ai-kit-sbom-demo).

Lista kontrolna, z którą ten przykład współpracuje: [`sbom-cra-checklist.md`](../../skills/sbom-and-provenance/sbom-cra-checklist.md).

## Jak użyć

1. Skopiuj `sbom-release.yml` do `.github/workflows/`, [`syft.yaml`](syft.yaml) do katalogu głównego, a [`enrich_sbom.py`](enrich_sbom.py) do `scripts/`.
2. Przypnij zależności z hashami w `requirements.txt` (np. `pip-compile --generate-hashes`). Workflow pobiera pakiety tylko z `--require-hashes`.
3. Podmień krok „Build” i ustaw `PRODUCT_LICENSE` na licencję swojego produktu (identyfikator SPDX). Jeśli publikujesz artefakt (np. jako załącznik wydania), dodaj w kroku wzbogacenia `--artifact-url` z adresem pobrania.
4. Uruchom z zakładki Actions („Run workflow”) albo publikując wydanie.

Dla innych ekosystemów (npm, Maven, Go, kontenery) zamień dwa kroki specyficzne dla Pythona (zbieranie danych pip, wzbogacanie) na odpowiednie opcje generatora lub własny skrypt.

## Co robi każdy krok

| Krok | Narzędzie | Faza wg ENISA (2.2.1) | Po co |
|---|---|---|---|
| Build | Twój proces budowania | — | SBOM ma opisywać dokładnie ten artefakt |
| Generowanie | Syft (`anchore/sbom-action`), CycloneDX JSON; `syft.yaml` wyklucza `.github/` | Generation | SBOM z danych budowania; akcje CI nie są komponentami produktu |
| Dane pakietów | `pip download` i `pip install --dry-run --report`, z wymaganymi hashami | Generation | metadane i pliki pakietów do uzupełnienia pól |
| Wzbogacenie | `enrich_sbom.py` (biblioteka standardowa) | Generation | twórcy, licencje deklarowane, SHA-512 pakietów i artefaktu, adresy źródła i pobrania, właściwości BSI, graf zależności; luki w `sbom-known-unknowns.txt` |
| Walidacja | CycloneDX CLI `validate --fail-on-errors` | Validation | poprawność względem schematu; błąd zatrzymuje wydanie |
| Wymagane pola | `sbomqs compliance --bsi-v2`, `sbomqs score` | Validation (quality) | luki względem BSI TR-03183-2; raport, nie blokada |
| Skrót i atestacja | `sha256sum`, `actions/attest` (Sigstore, bez kluczy) | Signing | powiązanie SBOM z artefaktem, autentyczność i integralność |
| Skan podatności | Grype (`anchore/scan-action`) | Consumption | blokada przy podatnościach od poziomu „high” |
| Przechowanie | `actions/upload-artifact` | Store | SBOM, raporty, skrót i „known unknowns” jako dowody wydania |

## Wyniki testu (1.12.2026 i 5.12.2026)

Test w repozytorium demonstracyjnym, projekt z dwiema zależnościami (`python-dateutil`, `six`):

| Przebieg | Wynik BSI TR-03183-2 (sbomqs, „Score”) | Uwagi |
|---|---|---|
| 1: sam Syft, bez wzbogacenia | 2,9 / 10 | brak autora SBOM, twórców, licencji, skrótów SHA-512, adresów i grafu zależności; akcje GitHub wpisane jako komponenty |
| 2: wzbogacenie zależności | 6,4 / 10 | brakowały pola samego produktu; plik `requirements.txt` liczony jako komponent |
| 3: wersja 0.5.1 | 9,7 / 10 | zostały: podpis osadzony w pliku (jest atestacja Sigstore poza plikiem), licencje „concluded” (wymagają przeglądu człowieka), niejednoznaczna licencja `python-dateutil` („Dual License”), opcjonalne skróty kodu źródłowego |
| 4–5: wersja w tym katalogu (0.6.0) | **9,6 / 10** (pola wymagane 9,4) | jak wyżej, a ponadto brak adresu pobrania produktu: wersja 0.5.1 wpisywała tam adres repozytorium, choć artefakt nie był pod nim opublikowany. Skróty produktu są zapisane w komponencie. Z `--artifact-url` wraca pełna punktacja tych pól |

We wszystkich przebiegach walidacja schematu, atestacja i skan (0 podatności) zakończyły się powodzeniem. Atestację zweryfikowano niezależnie narzędziem `sigstore` (właściwy skrót i repozytorium: OK; zły skrót lub inne repozytorium: odrzucone). Wynik zależy od metadanych pakietów: SBOM nie zawiera wartości, których nie da się ustalić, tylko listę luk.

## Zanim użyjesz

1. **Hashe commitów akcji i sumy SHA-256 narzędzi** sprawdzono 1.12.2026. Aktualizuj je świadomie: sprawdź nowe wydanie i jego sumę, nie używaj `latest`.
2. **Atestacje** działają w repozytoriach publicznych; w prywatnych zależą od planu GitHub.
3. **Retencja:** artefakty workflow wygasają (tu po 90 dniach). Jeśli produkt podlega CRA, przechowuj SBOM i dowody tak długo, jak wymaga dokumentacja techniczna (zob. listę kontrolną).
4. **Udostępnianie:** SBOM ujawnia komponenty i wersje. Zdecyduj, komu go udostępniasz (ENISA 3.1). Repozytorium demo jest publiczne celowo, jako przykład.
5. **Licencje** w SBOM to licencje deklarowane w metadanych pakietów. Licencję „concluded” ustala człowiek po przeglądzie.
6. **Próg skanu** (`severity-cutoff: high`) i decyzje o podatnościach ustal w polityce; wyjątki dokumentuj, np. w formacie VEX.

## Weryfikacja po wydaniu

```bash
gh attestation verify dist/app.tar.gz --repo OWNER/REPO --predicate-type https://cyclonedx.org/bom
```

## English

[`sbom-release.yml`](sbom-release.yml) is an example GitHub Actions workflow for a Python project. It takes an SBOM through the ENISA lifecycle: generate (Syft, CycloneDX JSON, with [`syft.yaml`](syft.yaml) excluding `.github/`), collect package data from hash-pinned requirements (`pip download`, `pip install --dry-run --report`), fill required fields with [`enrich_sbom.py`](enrich_sbom.py) (standard library only: creators, declared licences, SHA-512 of packages and of the artifact, source and download URLs, BSI properties, dependency graph; gaps listed in `sbom-known-unknowns.txt`), validate the schema, check BSI TR-03183-2 fields with `sbomqs`, bind and attest (Sigstore via `actions/attest`), scan (Grype), and store the evidence. It does not run in this repository; a working copy is in [michalarchitect/secure-ai-kit-sbom-demo](https://github.com/michalarchitect/secure-ai-kit-sbom-demo).

To use it: copy the workflow to `.github/workflows/`, `syft.yaml` to the repository root and `enrich_sbom.py` to `scripts/`; pin requirements with hashes; replace the Build step and set `PRODUCT_LICENSE`; add `--artifact-url` if you publish the artifact. For other ecosystems replace the two Python-specific steps.

Test results (1 and 5 December 2026), BSI TR-03183-2 score by sbomqs: Syft alone 2.9/10; with dependency enrichment 6.4/10; version 0.5.1 9.7/10; this version (0.6.0) **9.6/10** (required fields 9.4), because it no longer substitutes the repository URL as the download location of an unpublished artifact (the artifact hashes stay on the component; pass `--artifact-url` when you publish it). Remaining gaps are deliberate: no signature embedded in the file (a Sigstore attestation is attached instead), no concluded licences (a human decides), an ambiguous upstream licence declaration, and optional source-code hashes. Schema validation, attestation and scanning passed in every run, and the attestation was verified independently with `sigstore` (correct digest and repository accepted; wrong digest or repository rejected). Keep action SHAs and tool checksums up to date deliberately, check attestation availability for private repositories, keep evidence as long as your technical documentation requires, decide who may receive the SBOM, and document vulnerability decisions, for example as VEX.
