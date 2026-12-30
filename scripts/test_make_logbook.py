"""Tests voor de requirements. Draai met: python3 -m unittest discover scripts"""

import re
import unittest

from make_logbook import ROOT, make_logbook, read_message

GOOD_TEXT = "# Hallo\n\nHoe gaat het?\n"


def read_requirement_rows():
    text = (ROOT / "docs" / "requirements.md").read_text(encoding="utf-8")
    return [
        [cell.strip() for cell in line.strip("|").split("|")]
        for line in text.splitlines()
        if line.startswith("| R")
    ]


class TestRequirements(unittest.TestCase):
    def test_table_has_four_columns(self):
        """Test R1.1"""
        rows = read_requirement_rows()
        self.assertTrue(rows)
        for row in rows:
            self.assertEqual(len(row), 4, row)

    def test_status_is_valid(self):
        """Test R1.2"""
        for row in read_requirement_rows():
            self.assertIn(row[2], ["Klaar", "Te doen"])

    def test_numbers_are_successive(self):
        """Test R1.3"""
        text = (ROOT / "docs" / "requirements.md").read_text(encoding="utf-8")
        section = place = 0
        for line in text.splitlines():
            if line.startswith("## "):
                section, place = section + 1, 0
                self.assertTrue(line.startswith(f"## {section}. "), line)
            elif match := re.match(r"\| (R\S+)", line):
                place += 1
                self.assertEqual(match[1], f"R{section}.{place}")


class TestLogbook(unittest.TestCase):
    def test_good_message(self):
        """Test R3.2"""
        message = read_message("2026-12-31_0915_claudia.md", GOOD_TEXT)
        self.assertEqual(message["agent"], "Claudia")
        self.assertEqual(message["title"], "Hallo")
        self.assertEqual(message["body"], "Hoe gaat het?")

    def test_bad_filename(self):
        """Test R3.3"""
        for filename in ["hallo.md", "2026-13-31_0915_piet.md", "2026-12-31_0915_jan.md"]:
            with self.assertRaises(ValueError):
                read_message(filename, GOOD_TEXT)

    def test_bad_text(self):
        """Test R3.4"""
        for text in ["", "Hallo", "# Hallo", "# Hallo\n\n## Nog een kopje\n\nTekst"]:
            with self.assertRaises(ValueError):
                read_message("2026-12-31_0915_piet.md", text)

    def test_newest_message_is_first(self):
        """Test R5.2"""
        old = read_message("2026-12-30_0915_piet.md", "# Oud\n\nTekst")
        new = read_message("2026-12-31_0915_claudia.md", "# Nieuw\n\nTekst")
        logbook = make_logbook([old, new])
        self.assertLess(logbook.index("Claudia: Nieuw"), logbook.index("Piet: Oud"))


if __name__ == "__main__":
    unittest.main()
