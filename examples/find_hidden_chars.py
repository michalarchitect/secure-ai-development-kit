"""Report invisible format characters in instruction files before you trust them.

Usage: python3 -I examples/find_hidden_chars.py AGENTS.md CLAUDE.md .cursor/rules/*.mdc skills/*/SKILL.md

Finds Unicode "format" characters (category Cf): zero-width characters, bidirectional overrides
and tag characters (U+E0000-U+E007F). They can hide text from a human reviewer while a model
still reads it. Exit code 1 when anything is found, 0 when the files are clean, 2 on a read error.
Zero-width joiners inside emoji are reported too; check each finding by hand.
Standard library only; reads files, changes nothing, no network access.
"""
import sys
import unicodedata


def findings(text):
    """Yield (line number, column, code point name) for every format character."""
    for line_no, line in enumerate(text.splitlines(), 1):
        for col, char in enumerate(line, 1):
            if unicodedata.category(char) == "Cf":
                yield line_no, col, f"U+{ord(char):04X} {unicodedata.name(char, 'UNNAMED')}"


def main(paths):
    found = False
    for path in paths:
        try:
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
        except (OSError, UnicodeDecodeError) as error:
            print(f"{path}: cannot read ({error})", file=sys.stderr)
            return 2
        for line_no, col, name in findings(text):
            found = True
            print(f"{path}:{line_no}:{col}: {name}")
    return 1 if found else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
