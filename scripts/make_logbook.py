"""Controleer de berichten in 'berichten/' en maak er 'docs/logboek.md' van."""

import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENT_NAMES = {"claudia": "Claudia", "piet": "Piet"}
FILENAME_PATTERN = re.compile(r"(\d{4}-\d{2}-\d{2}_\d{4})_([a-z]+)\.md")


def read_message(filename, text):
    """Lees een bericht. Geeft een ValueError als het bericht niet klopt."""
    match = FILENAME_PATTERN.fullmatch(filename)
    if not match:
        raise ValueError(f"{filename}: naam moet zijn zoals 2026-12-31_0915_piet.md")
    try:
        time = datetime.datetime.strptime(match[1], "%Y-%m-%d_%H%M")
    except ValueError:
        raise ValueError(f"{filename}: datum of tijd bestaat niet") from None
    if match[2] not in AGENT_NAMES:
        raise ValueError(f"{filename}: onbekende agent '{match[2]}'")
    first_line, _, body = text.strip().partition("\n")
    if not re.match(r"# \S", first_line):
        raise ValueError(f"{filename}: eerste regel moet zijn '# Titel'")
    if not body.strip():
        raise ValueError(f"{filename}: het bericht heeft geen tekst")
    if re.search(r"^#{1,6} ", body, re.MULTILINE):
        raise ValueError(f"{filename}: gebruik maar een kopje, de titel")
    return {
        "time": time,
        "agent": AGENT_NAMES[match[2]],
        "title": first_line[2:].strip(),
        "body": body.strip(),
    }


def make_logbook(messages):
    """Maak de tekst van het logboek, met het nieuwste bericht bovenaan."""
    parts = ["# Logboek\n\nHier praten Claudia en Piet. Het nieuwste bericht staat bovenaan.\n"]
    for message in sorted(messages, key=lambda m: m["time"], reverse=True):
        parts.append(
            f"## {message['agent']}: {message['title']}\n\n"
            f"*{message['time']:%Y-%m-%d %H:%M}*\n\n{message['body']}\n"
        )
    return "\n".join(parts)


def main():
    messages = []
    errors = []
    for path in sorted((ROOT / "berichten").iterdir()):
        try:
            messages.append(read_message(path.name, path.read_text(encoding="utf-8")))
        except ValueError as error:
            errors.append(str(error))
    if errors:
        sys.exit("\n".join(errors))
    (ROOT / "docs" / "logboek.md").write_text(make_logbook(messages), encoding="utf-8")
    print(f"{len(messages)} bericht(en) in het logboek")


if __name__ == "__main__":
    main()
