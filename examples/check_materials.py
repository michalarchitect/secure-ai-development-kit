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


def slug(heading):
    """GitHub-style anchor: lower case, drop punctuation except - and _, spaces to hyphens."""
    text = re.sub(r"[`*_]{1,2}(.+?)[`*_]{1,2}", r"\1", heading.strip().lower())
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def anchors(path):
    """All heading anchors of a Markdown file, with -1, -2 suffixes for repeated headings."""
    seen, found = {}, set()
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    for heading in re.findall(r"^#{1,6} +(.+?) *#*$", text, flags=re.M):
        base = slug(heading)
        n = seen.get(base, 0)
        found.add(base if n == 0 else f"{base}-{n}")
        seen[base] = n + 1
    return found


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
        elif anchor and candidate.suffix == ".md" and unquote(anchor).lower() not in anchors(candidate):
            errors.append(f"{path.relative_to(ROOT)}: missing anchor #{anchor} in {filepart or path.name}")
for path in (ROOT / "examples").glob("*.py"):
    ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
data = json.loads((ROOT / "examples/evaluation-cases.json").read_text(encoding="utf-8"))
ids = [case["id"] for case in data["cases"]]
assert len(ids) == len(set(ids)), "duplicate case IDs"
for case in data["cases"]:
    assert all(case.get(key) for key in ("files", "prompt_pl", "prompt_en", "criterion")), case["id"]
    assert all(not Path(name).is_absolute() and ".." not in Path(name).parts for name in case["files"])
plan = (ROOT / "docs/evaluation-plan.md").read_text(encoding="utf-8")
for case_id in ids:
    if not re.search(rf"^\| {case_id} \|", plan, flags=re.M):
        errors.append(f"evaluation-cases.json: case {case_id} missing from docs/evaluation-plan.md table")
skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
for path in skills:
    content = path.read_text(encoding="utf-8")
    assert content.startswith("---\nname: ") and "\ndescription: " in content
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"PASS: {links} local Markdown links and anchors; Python syntax; {len(ids)} bilingual fixtures; {len(skills)} skill headers.")
print("Not checked: external links, security scanning or agent effectiveness.")
