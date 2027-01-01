# Minimalna konfiguracja narzędzi / Minimum tool configuration

[Start](start-here.md) · [Instalacja](tool-compatibility.md) · [English](#english)

**Dla osoby technicznej i AppSec.** `AGENTS.md` i skille opisują, czego oczekujemy od asystenta. Ustawienia narzędzia decydują, co asystent **może** zrobić. Ta strona zbiera minimum ustawień dla popularnych asystentów.

**Status:** nazwy ustawień sprawdzono w dokumentacji producentów 5.12.2026. Konfiguracji nie testowano na żywo. Producenci często zmieniają nazwy i wartości domyślne, więc przed wdrożeniem sprawdź aktualną dokumentację i zapisz wersję narzędzia w [zapisie zmiany](change-record.md).

## Wspólne minimum

1. **Bez trybu „wszystko bez pytania”** w repozytorium z sekretami, dostępem do sieci lub produkcji (np. `bypassPermissions`, `danger-full-access`, „Run Everything”).
2. **Pliki z sekretami blokuj w ustawieniach**, nie tylko w instrukcji (`.env`, klucze, katalogi z poświadczeniami). Blokada odczytu w narzędziu nie zawsze obejmuje polecenia powłoki, dlatego potrzebny jest też sandbox.
3. **Sandbox dla poleceń powłoki**, a sieć wyłączona albo ograniczona do listy domen potrzebnych w zadaniu.
4. **Serwery MCP zatwierdzane pojedynczo**, z listą dozwolonych narzędzi (najlepiej tylko do odczytu). Konfiguracja MCP z repozytorium nie włącza się sama ([agent-permissions](../skills/agent-permissions/SKILL.md), reguła 8).
5. **Reguły organizacji poza zasięgiem użytkownika**: tam, gdzie narzędzie ma ustawienia zarządzane (managed), umieść w nich blokady, których nie wolno wyłączyć.
6. **Zapis**: plik ustawień i wersja narzędzia trafiają do dowodów zmiany.

## Claude Code

Przykład `.claude/settings.json` w projekcie (dostosuj ścieżki i domeny):

```json
{
  "permissions": {
    "deny": ["Read(./.env)", "Read(./.env.*)", "Read(./secrets/**)", "Read(~/.ssh/**)", "Bash(curl *)", "Bash(wget *)"],
    "ask": ["Bash(git push *)", "WebFetch"]
  },
  "sandbox": {
    "enabled": true,
    "network": { "allowedDomains": ["pypi.org", "files.pythonhosted.org"] }
  },
  "enableAllProjectMcpServers": false
}
```

- Kolejność oceny reguł: `deny`, potem `ask`, potem `allow`. Reguła `Bash(curl *)` nie jest granicą sieci (nie obejmie np. `sh -c 'curl …'`). Sieć ogranicza sandbox z listą `sandbox.network.allowedDomains`.
- Sandbox (`/sandbox`, domyślnie wyłączony) izoluje polecenia powłoki i ich procesy potomne, nie narzędzia plików, serwery MCP ani hooki. Działa w macOS, Linux i WSL2; natywny Windows nie jest obsługiwany. Odczyt większości plików poza projektem pozostaje dozwolony, więc katalogi takie jak `~/.ssh` blokuj regułą `deny`.
- Serwery MCP z `.mcp.json` w projekcie wymagają zatwierdzenia w sesji interaktywnej. Uwaga: `claude -p` i Agent SDK ładują je bez pytania.
- Dla organizacji: ustawienia zarządzane (`managed-settings.json`; macOS `/Library/Application Support/ClaudeCode/`, Linux i WSL `/etc/claude-code/`, Windows `C:\Program Files\ClaudeCode\`) mają pierwszeństwo przed ustawieniami użytkownika i projektu. Tam umieść `"permissions": {"disableBypassPermissionsMode": "disable"}` i blokady sekretów.
- Hook `PreToolUse` może zablokować wywołanie narzędzia (kod wyjścia 2), np. zapis do plików workflow.
- Skille: wiersz z `!` w pliku skilla uruchamia polecenie powłoki przy ładowaniu skilla, bez pytania; wyłącza to ustawienie `disableSkillShellExecution`. Pole `allowed-tools` w skillu z góry zatwierdza narzędzia, więc przeczytaj je, zanim uruchomisz asystenta w cudzym repozytorium ([agent-extensions](../skills/agent-extensions/SKILL.md)). Sprawdzone w dokumentacji dostawcy 1 stycznia 2027 r., nie testowane.

Źródła: [uprawnienia](https://code.claude.com/docs/en/permissions), [sandbox](https://code.claude.com/docs/en/sandboxing), [MCP](https://code.claude.com/docs/en/mcp), [ustawienia zarządzane](https://code.claude.com/docs/en/managed-settings), [hooki](https://code.claude.com/docs/en/hooks).

## OpenAI Codex CLI

Codex czyta `AGENTS.md` sam. Przykład `~/.codex/config.toml`:

```toml
sandbox_mode = "workspace-write"
approval_policy = "on-request"

[sandbox_workspace_write]
network_access = false
```

- Nie używaj `sandbox_mode = "danger-full-access"` ani `approval_policy = "never"` poza izolowanym środowiskiem. Wartość `untrusted` nie jest już obsługiwana.
- Plik `.codex/config.toml` w projekcie jest wczytywany tylko dla projektów oznaczonych jako zaufane.
- Serwery MCP: sekcje `[mcp_servers.<nazwa>]`; ogranicz narzędzia listą `enabled_tools`.

Źródło: [dokumentacja konfiguracji Codex](https://learn.chatgpt.com/docs/config-file/config-reference) (5.12.2026 adresy developers.openai.com/codex przekierowywały tutaj), [zatwierdzenia i bezpieczeństwo](https://learn.chatgpt.com/docs/agent-approvals-security).

## GitHub Copilot (agent w chmurze)

- Agent wypycha zmiany tylko do gałęzi `copilot/…`. Jego pull request musi przejrzeć i scalić człowiek; osoba, która zleciła zadanie, nie może go zatwierdzić.
- Workflow nie uruchamiają się, dopóki osoba z prawem zapisu nie kliknie **Approve and run workflows**. Zostaw to ustawienie domyślne.
- Zapora (Settings → Copilot → Internet access): włączona, z zalecaną listą dozwolonych adresów; własne domeny dodawaj świadomie.
- Narzędzia MCP agent wywołuje **bez pytania**. Dopisuj do listy `tools` tylko narzędzia do odczytu. Sekrety dla MCP (prefiks `COPILOT_MCP_`) widzi agent, więc ogranicz je do minimum.
- Instrukcje: `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md`, a także `AGENTS.md`. Nie potwierdziliśmy w dokumentacji, że agent w chmurze czyta `AGENTS.md`; sprawdź testem wczytania.

Źródła: [ryzyka i ograniczenia](https://docs.github.com/en/copilot/concepts/agents/coding-agent/risks-and-mitigations), [zapora](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/customize-the-agent-firewall), [MCP](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/extend-coding-agent-with-mcp), [instrukcje](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions).

## Cursor

5.12.2026 strony dokumentacji Cursor przekierowywały do docs.grok.com (produkt opisany jako „Grok Build”, z tymi samymi ścieżkami `.cursor`). Nazwy mogą się zmieniać; sprawdź je w swojej wersji.

- **Run Mode**: wybierz „Allowlist” albo „Auto-review”, nie „Run Everything”. Tryb sieci: „sandbox.json Only”.
- `.cursorignore` nie blokuje dostępu do plików przez terminal ani narzędzia MCP agenta; sekrety chroń też sandboxem.
- MCP (`.cursor/mcp.json`): zostaw domyślne pytanie o zgodę przed użyciem narzędzia.
- Reguły projektu: `.cursor/rules/*.mdc`; obsługiwany jest też `AGENTS.md`. W zespole włącz „Privacy Mode”, jeśli wymaga tego polityka danych.

## Gemini CLI

- `AGENTS.md` wczytuje się po ustawieniu `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}` w `settings.json` (domyślnie tylko `GEMINI.md`).
- Sandbox: flaga `--sandbox` lub ustawienie `tools.sandbox` (np. `"docker"`).
- `tools.allowed` **pomija** potwierdzenie, więc nie dopisuj tam poleceń powłoki ani narzędzi zapisu. Do wyłączania narzędzi służy `tools.exclude`, do wymuszania pytania `tools.confirmationRequired`.

Źródło: [konfiguracja Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md).

## Agenci w CI/CD

Agent uruchamiany przez workflow (np. do segregowania zgłoszeń) dostaje uprawnienia joba, a jego prompt może pisać każdy autor issue. Minimum: `permissions: contents: read` w jobie agenta, brak sekretów wdrożeniowych, brak `${{ … }}` z tekstem zdarzenia w `run:`, zapis tylko przez pull request. Szczegóły: [agent-permissions](../skills/agent-permissions/SKILL.md#coding-agents-in-cicd).

## English

`AGENTS.md` and the skills describe expected behaviour; tool settings decide what the assistant **can** do. Setting names below were checked against vendor documentation on 5 December 2026, not tested live. Vendors rename settings often: check current documentation and record the tool version.

**Common minimum:** no "approve everything" mode (`bypassPermissions`, `danger-full-access`, "Run Everything") in repositories with secrets, network or production access; block secret files in settings, not only in instructions, and add a sandbox because file rules may not cover shell commands; shell commands sandboxed with network off or limited to listed domains; MCP servers approved one by one with an allow-list of (preferably read-only) tools, and repository-shipped MCP configuration not enabled automatically; organisation-managed settings for rules users must not switch off; settings file and tool version recorded in the change evidence.

**Claude Code:** use the example `.claude/settings.json` above. Rules are evaluated deny → ask → allow. `Bash(curl *)` is not a network boundary; use `sandbox.network.allowedDomains`. The sandbox (off by default; macOS, Linux, WSL2) isolates shell commands only, and most reads outside the project stay allowed, so deny `~/.ssh` explicitly. Project `.mcp.json` servers need approval in interactive sessions, but `claude -p` and the Agent SDK load them without asking. Managed settings override user and project settings; put `"disableBypassPermissionsMode": "disable"` there. A `PreToolUse` hook can block a call with exit code 2. In a skill file, a line starting with `!` runs a shell command when the skill loads, without a prompt; `disableSkillShellExecution` turns this off. A skill's `allowed-tools` field pre-approves tools, so read it before running the assistant in someone else's repository ([agent-extensions](../skills/agent-extensions/SKILL.md)); checked against vendor documentation on 1 January 2027, not tested live.

**OpenAI Codex CLI** reads `AGENTS.md`. Use `sandbox_mode = "workspace-write"`, `approval_policy = "on-request"` and `[sandbox_workspace_write] network_access = false`; avoid `danger-full-access` and `never` outside isolated environments (`untrusted` is no longer supported). Project `.codex/config.toml` loads only for trusted projects. Limit MCP tools with `enabled_tools`.

**GitHub Copilot cloud agent** pushes only to `copilot/` branches; a human must review and merge, and the requester cannot approve. Keep the default that workflows wait for **Approve and run workflows**. Keep the firewall on with the recommended allow-list. MCP tools run without approval: list read-only tools only and keep `COPILOT_MCP_` secrets minimal. Whether the cloud agent reads `AGENTS.md` was not confirmed in the documentation; verify with the load test.

**Cursor** (documentation redirected to docs.grok.com on 5 December 2026): Run Mode "Allowlist" or "Auto-review", not "Run Everything"; network "sandbox.json Only"; `.cursorignore` does not stop the agent's terminal or MCP tools; keep MCP approval prompts on; rules in `.cursor/rules/*.mdc`, `AGENTS.md` supported; Privacy Mode per your data policy.

**Gemini CLI:** add `AGENTS.md` through `context.fileName`; sandbox with `--sandbox` or `tools.sandbox`; `tools.allowed` skips confirmation, so keep shell and write tools out of it; use `tools.exclude` and `tools.confirmationRequired`.

**Agents in CI/CD:** read-only job token, no deployment secrets, no event text inside `run:` through `${{ … }}`, changes only through pull requests. See [agent-permissions](../skills/agent-permissions/SKILL.md#coding-agents-in-cicd).
