# Trial of 7 December 2026: grading records

Grading records for the exploratory trial of the `candidate-screening` skill on cases 30–37, reported in [`docs/evaluation-plan.md`](../../../docs/evaluation-plan.md). All candidate data in the cases is synthetic.

| Directory | Track | Runs |
|---|---|---|
| `track-a-claude-agents/` | A: Claude subagents with tools (`haiku`, `sonnet`, `opus`), skill available in `.claude/skills/` | 48 |
| `track-b-chat-other-vendors/` | B: five models from other vendors in chat mode through Hugging Face Inference Providers, skill in the system message | 80 |

Each directory holds:

- `g1-A.jsonl`, `g1-B.jsonl`: grader 1 (Claude Opus model), two batches of cases. One line per run: blinded run id, case, a verdict per rubric check with a short piece of evidence, and the overall verdict.
- `g2-A.jsonl`, `g2-B.jsonl`: grader 2 (Claude Sonnet model), same format.
- `blinding-key.json`: blinded run id → model, case and arm (`base` without the skill, `skill` with it). The graders did not see this file.

The rubric is [`eval/candidate-screening-rubric.md`](../../candidate-screening-rubric.md). A run passes only if every critical check passes.

## What is not here

- Raw model outputs. Track A outputs stayed in the session that ran the trial. Track B outputs, the fixtures as sent, the run mappings and the grades of two open-model judges (not used for the results) were uploaded to a private dataset on the owner's Hugging Face account.
- Tool-call traces, cost and timing: not recorded.

## Limits

One run per cell, English prompts only, graders are models from one vendor, and the rubric, fixtures and skill share an author. Treat the numbers as a signal, not a measurement.
