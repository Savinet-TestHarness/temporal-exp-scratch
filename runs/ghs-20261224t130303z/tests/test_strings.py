import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_truncate_basic(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_no_truncation_needed(self):
        self.assertEqual(truncate("hello", 10), "hello")

    def test_exact_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_minimum_width(self):
        self.assertEqual(truncate("abcdef", 3), "...")

    def test_width_too_small(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
