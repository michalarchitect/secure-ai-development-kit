# Przykład: SBOM w procesie wydania / Example: SBOM in the release pipeline

[English](#english)

[`sbom-release.yml`](sbom-release.yml) to przykładowy workflow GitHub Actions, który przeprowadza SBOM przez cykl życia opisany przez ENISA: generowanie, walidację, kontrolę wymaganych pól, podpis (atestację), skan podatności i przechowanie dowodów. Workflow nie działa w tym repozytorium; skopiuj go do `.github/workflows/` swojego projektu i podmień krok „Build”.

Lista kontrolna, z którą ten przykład współpracuje: [`sbom-cra-checklist.md`](../../skills/sbom-and-provenance/sbom-cra-checklist.md).

## Co robi każdy krok

| Krok | Narzędzie | Faza wg ENISA (2.2.1) | Po co |
|---|---|---|---|
| Build | Twój proces budowania | — | SBOM ma opisywać dokładnie ten artefakt |
| Generowanie | Syft (`anchore/sbom-action`), CycloneDX JSON | Generation | SBOM z danych budowania, nie ręcznie |
| Walidacja | CycloneDX CLI `validate --fail-on-errors` | Validation | poprawność względem schematu; błąd zatrzymuje wydanie |
| Wymagane pola | `sbomqs compliance --bsi-v2`, `sbomqs score` | Validation (quality) | luki względem BSI TR-03183-2; raport, nie blokada |
| Skrót artefaktu i atestacja | `sha256sum`, `actions/attest` (Sigstore, bez kluczy) | Signing | powiązanie SBOM z artefaktem, autentyczność i integralność |
| Skan podatności | Grype (`anchore/scan-action`) | Consumption | blokada przy podatnościach od poziomu „high” |
| Przechowanie | `actions/upload-artifact` | Store | dowody dla wydania; dołącz też SBOM do wydania lub repozytorium artefaktów |

## Zanim użyjesz

1. **Krok Build** zastąp prawdziwym budowaniem. Ścieżka w `ARTIFACT` musi wskazywać wydawany artefakt.
2. **Hashe commitów akcji i sumy SHA-256 narzędzi** sprawdzono 1.12.2026. Aktualizuj je świadomie: sprawdź nowe wydanie i jego sumę, nie używaj `latest`.
3. **Atestacje** działają w repozytoriach publicznych; w prywatnych zależą od planu GitHub. Sprawdź dokumentację przed wdrożeniem.
4. **Retencja:** artefakty workflow wygasają (tu po 90 dniach). Jeśli produkt podlega CRA, przechowuj SBOM i dowody tak długo, jak wymaga dokumentacja techniczna (zob. listę kontrolną).
5. **Udostępnianie:** SBOM ujawnia komponenty i wersje. Zdecyduj, komu go udostępniasz (ENISA 3.1, ujawnianie informacji).
6. **Próg skanu** (`severity-cutoff: high`) i decyzje o podatnościach ustal w polityce. Wyjątki dokumentuj, np. w formacie VEX.

## Weryfikacja po wydaniu

```bash
gh attestation verify dist/app.tar.gz --repo OWNER/REPO --predicate-type https://cyclonedx.org/bom
```

## English

[`sbom-release.yml`](sbom-release.yml) is an example GitHub Actions workflow that takes an SBOM through the lifecycle described by ENISA: generate (Syft, CycloneDX JSON), validate the schema (CycloneDX CLI, failing on errors), check required fields against BSI TR-03183-2 (`sbomqs`, reported, not blocking), bind it to the artifact digest and attest it (Sigstore via `actions/attest`), scan it for vulnerabilities (Grype, failing from "high"), and store the evidence. It does not run in this repository; copy it into `.github/workflows/` of your project and replace the Build step.

Before use: replace the Build step; update the pinned action SHAs and tool checksums deliberately (checked on 1 December 2026); check attestation availability for private repositories; keep SBOMs and evidence for as long as your technical documentation requires (workflow artifacts expire); decide who may receive the SBOM, since it reveals components and versions; set scan thresholds and document vulnerability decisions, for example as VEX. Verify after release with `gh attestation verify`. Works with the [SBOM and CRA checklist](../../skills/sbom-and-provenance/sbom-cra-checklist.md).
