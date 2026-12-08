#!/usr/bin/env python3
"""fieldnotes: append a timestamped note to notes.txt.

Usage:
    python notes.py "your note here"
"""

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

NOTES_FILE = "notes.txt"


def format_entry(content: str, now: datetime | None = None) -> str:
    """Return a single-line entry: '[YYYY-MM-DDTHH:MM:SSZ] content'."""
    if now is None:
        now = datetime.now(timezone.utc)
    timestamp = now.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    # Keep one entry per line: collapse embedded newlines into spaces.
    flat = " ".join(content.splitlines()).strip()
    return f"[{timestamp}] {flat}"


def append_note(content: str, path: Path | str = NOTES_FILE, now: datetime | None = None) -> str:
    """Append a formatted entry to the notes file and return the entry."""
    entry = format_entry(content, now)
    with open(path, "a", encoding="utf-8") as f:
        f.write(entry + "\n")
    return entry


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Append a UTC-timestamped note to notes.txt in the current directory."
    )
    parser.add_argument("content", help="the note text (quote it if it contains spaces)")
    args = parser.parse_args(argv)

    if not args.content.strip():
        parser.error("note content must not be empty")

    entry = append_note(args.content)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
