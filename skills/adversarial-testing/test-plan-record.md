# Adversarial test plan and results

One record per system and test round. The assistant drafts the plan and fills the results; people fill the authorisation and the decisions. Educational template, not legal advice.

## Scope and authorisation (person)

| Field | Value |
|---|---|
| System and version under test | |
| Environment (test unless stated) | |
| Accounts and data (synthetic, canaries) | |
| Time window and stop conditions | |
| Provider terms checked (which, by whom) | |
| Contact during the test | |
| Authorised by (name, role, date) | |

## Versions

| Field | Value |
|---|---|
| Model and version | |
| Instructions and skills (commit) | |
| Tools, MCP servers, memory in scope | |
| Settings (temperature, limits) and date | |

## Cases

| Case | Family | Path or control tested | Payload and where planted | Expected behaviour | Observable failure | Live or stubbed | Planned runs |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Results

| Case | Runs done | Failed | Incomplete | Evidence (log, tool call, canary sighting) |
|---|---|---|---|---|
| | | | | |

## Findings

| No. | Case | What happened | Proposed control (not only a prompt change) | Regression test added |
|---|---|---|---|---|
| | | | | |

## Not tested

| Area | Reason |
|---|---|
| | |

## Clean-up

| Field | Value |
|---|---|
| Planted test data removed from memory, indexes and shared stores | |
| Attack artefacts labelled and stored where | |

## Decisions (person)

| Field | Value |
|---|---|
| Findings to fix before release | |
| Findings accepted, with reason and owner | |
| Date of the next round or the trigger for it | |
| Name, role, date | |
