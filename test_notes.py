import os
import re
import subprocess
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

import notes

SCRIPT = Path(__file__).resolve().parent / "notes.py"
LINE_RE = re.compile(r"^\[\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z\] .+$")


class FormatTests(unittest.TestCase):
    def test_format_fixed_time(self):
        now = datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc)
        self.assertEqual(notes.format_entry("hello", now), "[2026-01-02T03:04:05Z] hello")

    def test_newlines_collapsed(self):
        now = datetime(2026, 1, 2, tzinfo=timezone.utc)
        self.assertEqual(notes.format_entry("a\nb", now), "[2026-01-02T00:00:00Z] a b")

    def test_append_accumulates(self):
        with TemporaryDirectory() as d:
            p = Path(d) / "notes.txt"
            notes.append_note("one", p)
            notes.append_note("two", p)
            lines = p.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), 2)
            self.assertTrue(lines[0].endswith(" one"))
            self.assertTrue(lines[1].endswith(" two"))


class CliTests(unittest.TestCase):
    def run_cli(self, cwd, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            cwd=cwd, capture_output=True, text=True,
        )

    def test_cli_output_matches_file(self):
        with TemporaryDirectory() as d:
            r = self.run_cli(d, "test note")
            self.assertEqual(r.returncode, 0, r.stderr)
            printed = r.stdout.strip()
            self.assertRegex(printed, LINE_RE)
            self.assertTrue(printed.endswith("] test note"))
            content = (Path(d) / "notes.txt").read_text(encoding="utf-8")
            self.assertEqual(content, printed + "\n")

    def test_cli_requires_argument(self):
        with TemporaryDirectory() as d:
            r = self.run_cli(d)
            self.assertNotEqual(r.returncode, 0)
            self.assertFalse(os.path.exists(Path(d) / "notes.txt"))

    def test_cli_rejects_empty(self):
        with TemporaryDirectory() as d:
            r = self.run_cli(d, "   ")
            self.assertNotEqual(r.returncode, 0)
            self.assertFalse(os.path.exists(Path(d) / "notes.txt"))


if __name__ == "__main__":
    unittest.main()
