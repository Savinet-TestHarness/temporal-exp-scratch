import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_no_truncation_needed(self):
        self.assertEqual(truncate("abc", 5), "abc")
        self.assertEqual(truncate("abc", 3), "abc")

    def test_truncation(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_exact_width(self):
        self.assertEqual(truncate("abcdefgh", 5), "ab...")

    def test_raises_on_small_width(self):
        with self.assertRaises(ValueError):
            truncate("text", 2)
        with self.assertRaises(ValueError):
            truncate("text", 1)
        with self.assertRaises(ValueError):
            truncate("text", 0)
