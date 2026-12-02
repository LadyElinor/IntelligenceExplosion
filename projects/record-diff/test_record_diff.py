import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT = Path(__file__).resolve().parent
EXAMPLES = PROJECT / "examples"


def compare(before, after):
    return subprocess.run(
        [sys.executable, str(PROJECT / "record_diff.py"), str(before), str(after)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        encoding="utf-8",
    )


class RecordDiffTests(unittest.TestCase):
    def test_notice_matches_published_output(self):
        result = compare(EXAMPLES / "before.txt", EXAMPLES / "after.txt")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, (EXAMPLES / "expected.txt").read_text(encoding="utf-8"))

    def test_identical_records_are_quiet(self):
        result = compare(EXAMPLES / "before.txt", EXAMPLES / "before.txt")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))

    def test_line_endings_and_bom_are_ignored_but_blank_lines_count(self):
        with tempfile.TemporaryDirectory() as directory:
            before, after = (Path(directory) / name for name in ("before.txt", "after.txt"))
            before.write_bytes("Café\r\n\r\nOpen\r\n".encode("utf-8-sig"))
            after.write_bytes("Café\nOpen".encode("utf-8"))
            result = compare(before, after)
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "- \n", ""))

    def test_invalid_input_returns_an_error_without_a_partial_report(self):
        with tempfile.TemporaryDirectory() as directory:
            invalid = Path(directory) / "invalid.txt"
            invalid.write_bytes(b"valid line\n\xff")
            result = compare(EXAMPLES / "before.txt", invalid)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr)
