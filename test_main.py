"""Checks for the one-line out-of-office auto-reply entry."""

import unittest

from main import LINE, MAX_CHARS


class TestLine(unittest.TestCase):
    def test_within_cap(self) -> None:
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), MAX_CHARS)
        self.assertEqual(MAX_CHARS, 200)

    def test_single_nonempty_line(self) -> None:
        self.assertNotIn("\n", LINE)
        self.assertTrue(LINE.strip())

    def test_reads_as_out_of_office(self) -> None:
        self.assertTrue(LINE.startswith("Out of office until Monday."))
        self.assertIn("For urgent matters, please contact Dave", LINE)

    def test_joke_parts(self) -> None:
        self.assertIn("he lost a bet", LINE)
        self.assertTrue(LINE.endswith("legally my entire inbox."))


if __name__ == "__main__":
    unittest.main()
