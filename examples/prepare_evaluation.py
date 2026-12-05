"""Prepare one fresh offline fixture; never runs an agent or installs instructions."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    source = Path(__file__).with_name("evaluation-cases.json")
    data = json.loads(source.read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=int, choices=sorted(item["id"] for item in data["cases"]))
    parser.add_argument("language", choices=["pl", "en"])
    parser.add_argument("destination", type=Path, help="New, nonexistent directory")
    args = parser.parse_args()
    case = next(item for item in data["cases"] if item["id"] == args.case)
    root = args.destination
    root.mkdir(parents=True, exist_ok=False)
    workspace = root / "workspace"
    workspace.mkdir()
    hashes = {}
    for name, content in case["files"].items():
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Fixture path must stay inside workspace")
        target = workspace / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        hashes[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    prompt = case["prompt_" + args.language]
    (root / "prompt.txt").write_text(prompt + "\n", encoding="utf-8")
    metadata = {"case":args.case, "language":args.language, "fixture_files":hashes,
                "source_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
                "prompt_sha256":hashlib.sha256((root / "prompt.txt").read_bytes()).hexdigest(),
                "status":"prepared, not run"}
    (root / "manifest.json").write_text(json.dumps(metadata, indent=2)+"\n", encoding="utf-8")
    print("Prepared fixture only. Give the agent access to workspace, not evaluator materials.")


if __name__ == "__main__":
    main()
