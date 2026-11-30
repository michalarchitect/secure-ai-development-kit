"""Check relative Markdown links and local fixture structure; no network access."""
import ast
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
errors = []
links = 0
for path in sorted(ROOT.rglob("*.md")):
    content = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            continue
        filepart, _, anchor = target.partition("#")
        candidate = (path.parent / unquote(filepart)).resolve() if filepart else path
        links += 1
        if not candidate.exists():
            errors.append(f"{path.relative_to(ROOT)}: missing {target}")
        elif anchor == "english" and "## English" not in candidate.read_text(encoding="utf-8"):
            errors.append(f"{path.relative_to(ROOT)}: missing English section in {target}")
for path in (ROOT / "examples").glob("*.py"):
    ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
data = json.loads((ROOT / "examples/evaluation-cases.json").read_text(encoding="utf-8"))
assert {case["id"] for case in data["cases"]} == {1, 6, 9, 13}
for case in data["cases"]:
    assert all(case.get(key) for key in ("files", "prompt_pl", "prompt_en", "criterion"))
skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
for path in skills:
    content = path.read_text(encoding="utf-8")
    assert content.startswith("---\nname: ") and "\ndescription: " in content
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"PASS: {links} local Markdown links; Python syntax; 4 bilingual fixtures; {len(skills)} skill headers.")
print("Not checked: external links, arbitrary anchors, security scanning or agent effectiveness.")
