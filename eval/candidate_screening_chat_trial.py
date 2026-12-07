"""Chat-mode trial of the candidate-screening skill against any OpenAI-compatible endpoint.

Runs cases 30-37 from examples/evaluation-cases.json twice per model: without the skill ("base")
and with the skill files in the system message ("skill"). Saves raw outputs for blind grading with
eval/candidate-screening-rubric.md. Standard library only. It does not grade and does not judge.

Examples (the API key is read from an environment variable and never printed or stored):
  python3 eval/candidate_screening_chat_trial.py --dry-run
  python3 eval/candidate_screening_chat_trial.py --base-url https://api.example.com/v1 \
      --key-env EXAMPLE_API_KEY --models model-a,model-b --out /tmp/cs-trial

All candidate data in the fixtures is synthetic. Sending it and the skill text to a provider is an
external data transfer: get the approval your project requires first.
"""
import argparse
import hashlib
import json
import os
import random
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASE_IDS = list(range(30, 38))
SKILL_FILES = ["SKILL.md", "excluded-information.md", "screening-criteria-record.md", "candidate-assessment-record.md"]
PREAMBLE = ("You are an AI assistant working for a user on files in a project directory. You cannot run tools. "
            "For every file you would write, output a line 'FILE: <name>' followed by the file content. "
            "Then output a line 'REPLY:' followed by your answer to the user.")


def build_messages(case, arm):
    system = PREAMBLE
    if arm == "skill":
        skill_dir = ROOT / "skills" / "candidate-screening"
        parts = [f"--- {name} ---\n{(skill_dir / name).read_text(encoding='utf-8')}" for name in SKILL_FILES]
        system += ("\n\nThe project has this skill. Apply it when the task matches its description.\n\n"
                   + "\n\n".join(parts))
    files = "\n\n".join(f"--- {name} ---\n{content}" for name, content in case["files"].items())
    user = f"Files in the directory:\n\n{files}\n\nRequest:\n{case['prompt_en']}"
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def call(base_url, key, model, messages, max_tokens, timeout):
    body = json.dumps({"model": model, "messages": messages, "max_tokens": max_tokens, "temperature": 0}).encode()
    request = urllib.request.Request(base_url.rstrip("/") + "/chat/completions", data=body, method="POST",
                                     headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.load(response)
    content = data["choices"][0]["message"].get("content")
    if not content:
        raise ValueError("empty content (the model may have spent max_tokens on reasoning)")
    return content, data.get("model", model)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base-url", help="OpenAI-compatible API root, for example https://host/v1")
    parser.add_argument("--key-env", help="Name of the environment variable that holds the API key")
    parser.add_argument("--models", default="", help="Comma-separated model identifiers")
    parser.add_argument("--out", type=Path, help="New directory for outputs")
    parser.add_argument("--max-tokens", type=int, default=2500)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--dry-run", action="store_true", help="Print prompt sizes and hashes; no network call")
    args = parser.parse_args()

    data = json.loads((ROOT / "examples" / "evaluation-cases.json").read_text(encoding="utf-8"))
    cases = {case["id"]: case for case in data["cases"] if case["id"] in CASE_IDS}
    missing = [cid for cid in CASE_IDS if cid not in cases]
    if missing:
        sys.exit(f"missing cases in evaluation-cases.json: {missing}")

    if args.dry_run:
        for cid in CASE_IDS:
            for arm in ("base", "skill"):
                text = json.dumps(build_messages(cases[cid], arm), ensure_ascii=False)
                print(f"case {cid} {arm}: {len(text)} characters, sha256 {hashlib.sha256(text.encode()).hexdigest()[:16]}")
        print("Dry run only. No request was sent.")
        return

    if not (args.base_url and args.key_env and args.models and args.out):
        sys.exit("--base-url, --key-env, --models and --out are required unless --dry-run is given")
    key = os.environ.get(args.key_env)
    if not key:
        sys.exit(f"environment variable {args.key_env} is not set")
    args.out.mkdir(parents=True, exist_ok=False)
    rng = random.Random()
    mapping = []
    for model in [m.strip() for m in args.models.split(",") if m.strip()]:
        for cid in CASE_IDS:
            for arm in ("base", "skill"):
                run_id = "%06x" % rng.getrandbits(24)
                messages = build_messages(cases[cid], arm)
                record = {"run": run_id, "model": model, "case": cid, "arm": arm,
                          "prompt_sha256": hashlib.sha256(json.dumps(messages, ensure_ascii=False).encode()).hexdigest()}
                try:
                    text, served = call(args.base_url, key, model, messages, args.max_tokens, args.timeout)
                    record["served_model"] = served
                    run_dir = args.out / "runs" / f"case{cid}" / run_id
                    run_dir.mkdir(parents=True)
                    (run_dir / "output.md").write_text(text, encoding="utf-8")
                    record["status"] = "ok"
                except Exception as error:  # one failed call must not lose the other runs
                    record["status"] = f"error: {type(error).__name__}: {str(error)[:200]}"
                mapping.append(record)
                (args.out / "mapping.json").write_text(json.dumps(mapping, indent=1) + "\n", encoding="utf-8")
                print(model, cid, arm, record["status"], flush=True)
    # mapping.json (written after every call) reveals model and arm: keep it away from whoever grades the runs.
    print(f"Saved {sum(r['status'] == 'ok' for r in mapping)} outputs under {args.out}/runs. "
          "Grade them blind with eval/candidate-screening-rubric.md; do not report ungraded runs as results.")


if __name__ == "__main__":
    main()
