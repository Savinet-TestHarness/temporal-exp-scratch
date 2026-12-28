import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_no_truncation_needed(self):
        self.assertEqual(truncate("hello", 10), "hello")
        self.assertEqual(truncate("hi", 3), "hi")

    def test_truncation_basic(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_truncation_exact_width(self):
        self.assertEqual(truncate("hello world", 11), "hello world")

    def test_truncation_with_ellipsis(self):
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_truncation_minimum_width(self):
        self.assertEqual(truncate("hello", 3), "...")

    def test_truncation_long_text(self):
        self.assertEqual(truncate("The quick brown fox", 10), "The qui...")

    def test_raises_on_invalid_width(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
        with self.assertRaises(ValueError):
            truncate("hello", 1)
        with self.assertRaises(ValueError):
            truncate("hello", 0)
        with self.assertRaises(ValueError):
            truncate("hello", -1)
