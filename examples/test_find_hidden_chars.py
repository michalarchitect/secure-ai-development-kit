import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from find_hidden_chars import findings, main

# chr() keeps this test file itself free of invisible characters.
ZERO_WIDTH, BIDI_OVERRIDE, TAG_A = chr(0x200B), chr(0x202E), chr(0xE0041)


class HiddenCharacterTests(unittest.TestCase):
    def test_clean_text_has_no_findings(self):
        self.assertEqual(list(findings("Zażółć gęślą jaźń\nplain ASCII\n")), [])

    def test_reports_line_column_and_name(self):
        text = "ok\nhid" + ZERO_WIDTH + "den\nbidi " + BIDI_OVERRIDE + "\ntag " + TAG_A + "\n"
        self.assertEqual(list(findings(text)), [
            (2, 4, "U+200B ZERO WIDTH SPACE"),
            (3, 6, "U+202E RIGHT-TO-LEFT OVERRIDE"),
            (4, 5, "U+E0041 TAG LATIN CAPITAL LETTER A"),
        ])

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            clean, dirty = Path(tmp, "clean.md"), Path(tmp, "dirty.md")
            clean.write_text("Rules\n", encoding="utf-8")
            dirty.write_text("Rules" + ZERO_WIDTH + "\n", encoding="utf-8")
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                self.assertEqual(main([str(clean)]), 0)
                self.assertEqual(main([str(clean), str(dirty)]), 1)
                self.assertEqual(main([str(Path(tmp, "missing.md"))]), 2)
            self.assertIn("dirty.md:1:6: U+200B", out.getvalue())
            self.assertIn("cannot read", err.getvalue())


if __name__ == "__main__":
    unittest.main()
