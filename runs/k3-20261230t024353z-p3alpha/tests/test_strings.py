import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_exact_width_unchanged(self):
        self.assertEqual(truncate("abc", 3), "abc")

    def test_shorter_than_width_unchanged(self):
        self.assertEqual(truncate("ab", 5), "ab")

    def test_truncates_with_ellipsis(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_truncates_long_text(self):
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_width_zero_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", 0)

    def test_width_one_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", 1)

    def test_width_two_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", 2)

    def test_width_three_exact(self):
        self.assertEqual(truncate("hello", 3), "...")

    def test_empty_string(self):
        self.assertEqual(truncate("", 5), "")
