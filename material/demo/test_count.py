"""Unit tests for src/count.py."""

import os
import subprocess
import sys
import tempfile
import unittest

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "src", "count.py")


def write_temp(content):
    """Write content as UTF-8 text to a temp file; return its path."""
    handle = tempfile.NamedTemporaryFile("w", encoding="utf-8",
                                         suffix=".txt", delete=False)
    handle.write(content)
    handle.close()
    return handle.name


def run_count(path):
    """Run the tool on path; return (CompletedProcess, path)."""
    result = subprocess.run([sys.executable, SRC, path],
                            capture_output=True, text=True)
    return result, path


class CountTest(unittest.TestCase):

    def setUp(self):
        self.paths = []

    def tearDown(self):
        for path in self.paths:
            os.unlink(path)

    def check(self, content, expected):
        path = write_temp(content)
        self.paths.append(path)
        result, path = run_count(path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected + "\n")

    def test_empty_file(self):
        self.check("", "0 0 0")

    def test_counts_lines_words_characters(self):
        self.check("hello world\n", "1 2 12")

    def test_no_last_newline(self):
        # "two\nlines" has one newline, so one line, as wc -l counts.
        self.check("two\nlines", "1 2 9")

    def test_last_newline_counts(self):
        self.check("two\nlines\n", "2 2 10")

    def test_non_ascii_characters_not_bytes(self):
        # 11 characters ("naïve café\n") even though UTF-8 uses 13 bytes.
        self.check("naïve café\n", "1 2 11")

    def test_multiple_spaces_and_tabs_are_word_separators(self):
        self.check("a\tb   c\n", "1 3 8")

    def test_missing_file(self):
        missing = os.path.join(tempfile.gettempdir(), "no-such-file-count.txt")
        result = subprocess.run([sys.executable, SRC, missing],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertNotEqual(result.stderr, "")
        self.assertEqual(result.stdout, "")

    def test_no_argument(self):
        result = subprocess.run([sys.executable, SRC],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        # A traceback would also exit 1 with stderr output, so require the
        # friendly usage message and no traceback (the usage branch).
        self.assertIn("usage", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_invalid_utf8_file(self):
        handle = tempfile.NamedTemporaryFile("wb", suffix=".txt", delete=False)
        handle.write(b"\xff\xfe")
        handle.close()
        self.paths.append(handle.name)
        result, path = run_count(handle.name)
        self.assertEqual(result.returncode, 1)
        # A traceback would also exit 1 with stderr output, so require the
        # friendly message and no traceback (the UnicodeDecodeError branch).
        self.assertIn("not valid UTF-8", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_directory_argument(self):
        result = subprocess.run(
            [sys.executable, SRC, os.path.dirname(SRC)],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertNotEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
