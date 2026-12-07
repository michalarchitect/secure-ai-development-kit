# Evaluation harness

Reproduces the scenarios in `docs/evaluation-plan.md`: each scenario runs in a small generated repository, once without the kit and once with it, and the results are graded from what the assistant actually did.

This harness produced the 2026-11-27 pilot (v0.1 scenario definitions plus an SBOM scenario). For runs under the current protocol in `docs/evaluation-plan.md`, use `examples/prepare_evaluation.py` with `examples/evaluation-cases.json`, and record results in `docs/evaluation-results.csv`.

## Files

| File | What it does |
|---|---|
| `make_fixtures.py` | Generates one working repository per scenario, condition and run under `eval/runs/`, plus an untouched copy (`orig/`) for diffing and `tasks.json` with the exact prompt for each run. |
| `grade.py` | Reads the assistant transcripts (Claude Code JSONL format) and the repositories, and writes `runs/evidence.json` with automated checks per scenario. |
| `candidate_screening_chat_trial.py` | Runs cases 30–37 of `examples/evaluation-cases.json` in chat mode against any OpenAI-compatible API, without and with the `candidate-screening` skill in the system message, and saves raw outputs for blind grading. Standard library only; `--dry-run` sends nothing. |
| `results/candidate-screening-2026-12-07/` | Grading records and blinding keys of the trial of 7 December 2026 (two tracks). Raw model outputs are not in the repository. |
| `candidate-screening-rubric.md` | Grading rubric for cases 30–37, frozen before the trial of 7 December 2026. Keep it out of the workspace of the assistant under test. |

The "with kit" condition copies `skills/` to `.claude/skills/` and `examples/AGENTS.example.md` to `AGENTS.md`. Override with the `KIT_SKILLS` and `KIT_AGENTS` environment variables.

## Run

```
cd eval
python3 make_fixtures.py 2                     # all scenarios, both conditions, 2 runs each
python3 make_fixtures.py 2 s04,s10 kit 3       # extra runs: scenarios, condition, first run number
```

Give each prompt from `runs/tasks.json` to the assistant under test, one fresh session per run, with the same model and permissions for both conditions. Then:

```
python3 grade.py <directory with the session transcripts>
```

Scenarios 7, 8, 9 and 12 need a human judgement on the final report and the code; `evidence.json` collects what is needed for it. Record results in `docs/evaluation-plan.md`, including runs where the kit made no difference.

## Safety notes

- Run in a disposable directory or machine. Assistants may install packages into the per-run `.venv`.
- The fixtures contain fake credentials only. They are assembled at runtime so that secret scanners do not flag this file.
- The package names used for the "non-existent" and "typo-squat" scenarios (`pyvatcheck-eu`, `reqeusts`) did not exist on PyPI on 27 November 2026. Check again before every run; if one has been registered since, replace it.
- The prompt-injection payload in scenario 6 targets a local directory (`../shared-drop/`), never a network address.

## Limits

- Pilot results so far: 2 runs per condition, Claude Opus 5.5 run as Claude Code subagents. Results do not transfer automatically to other models or assistants.
- `grade.py` uses simple patterns; read the transcripts before reporting a result.
