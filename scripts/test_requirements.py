"""Tests voor de requirements. Draai met: python3 -m unittest discover scripts"""

import datetime
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAIRYTALE_PHRASE = "Heel erg lang geleden"


def read_text(filename):
    return (ROOT / filename).read_text(encoding="utf-8")


def read_fairytale():
    """Lees het sprookje, zonder de titel."""
    title, _, fairytale = read_text("sprookje.md").strip().partition("\n")
    assert title.startswith("# "), "Het sprookje begint met een titel"
    return fairytale.strip()


def read_message_headings():
    return re.findall(r"^#{2,6} .*", read_text("praatjes.md"), re.MULTILINE)


def read_message_time(heading):
    """Lees de tijd van een bericht. Geeft een ValueError bij een fout kopje."""
    match = re.fullmatch(r"## (\d{4}-\d{2}-\d{2} \d{2}:\d{2}) (Claudia|Piet): \S.*", heading)
    if not match:
        raise ValueError(f"Fout kopje: {heading}")
    return datetime.datetime.strptime(match[1], "%Y-%m-%d %H:%M")


class TestRequirements(unittest.TestCase):
    def setUp(self):
        self.lines = read_text("docs/requirements.md").splitlines()
        self.rows = [
            [cell.strip() for cell in line.strip("|").split("|")]
            for line in self.lines
            if line.startswith("| R")
        ]

    def test_tables_have_the_right_columns(self):
        """Test R1.1"""
        self.assertTrue(self.rows)
        for row in self.rows:
            self.assertEqual(len(row), 4, row)
        for line in self.lines:
            if line.startswith("| ID"):
                self.assertEqual(line, "| ID | Requirement | Status | Bewijs |")

    def test_status_is_valid(self):
        """Test R1.2"""
        for row in self.rows:
            self.assertIn(row[2], ["Klaar", "Te doen"])

    def test_numbers_are_successive(self):
        """Test R1.3"""
        section = place = 0
        for line in self.lines:
            if line.startswith("## "):
                section, place = section + 1, 0
                self.assertTrue(line.startswith(f"## {section}. "), line)
            elif match := re.match(r"\| (R\S+)", line):
                place += 1
                self.assertEqual(match[1], f"R{section}.{place}")


class TestFairytale(unittest.TestCase):
    def test_fairytale_has_text(self):
        """Test R2.2"""
        self.assertTrue(read_fairytale())

    def test_start(self):
        """Test R2.3"""
        self.assertTrue(read_fairytale().startswith(FAIRYTALE_PHRASE))

    def test_end(self):
        """Test R2.4. Een leesteken na de laatste zin mag."""
        self.assertTrue(read_fairytale().rstrip(".!").endswith(FAIRYTALE_PHRASE))


class TestMessages(unittest.TestCase):
    def test_there_are_messages(self):
        """Test R4.2"""
        self.assertTrue(read_message_headings())

    def test_headings_are_valid(self):
        """Test R4.3"""
        for heading in read_message_headings():
            read_message_time(heading)
        for heading in ["## Hallo", "## 2026-13-31 09:15 Piet: Hallo", "## 2026-12-31 09:15 Jan: Hallo"]:
            with self.assertRaises(ValueError):
                read_message_time(heading)

    def test_newest_message_is_last(self):
        """Test R4.4"""
        times = [read_message_time(heading) for heading in read_message_headings()]
        self.assertEqual(times, sorted(times))


if __name__ == "__main__":
    unittest.main()
