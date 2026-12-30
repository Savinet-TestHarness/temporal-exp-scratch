import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_no_truncation_needed(self):
        self.assertEqual(truncate("hello", 10), "hello")
        self.assertEqual(truncate("hello", 5), "hello")

    def test_truncation_needed(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_exact_width_minus_one(self):
        self.assertEqual(truncate("abcdefgh", 7), "abcd...")

    def test_minimum_width(self):
        self.assertEqual(truncate("abcdefgh", 3), "...")

    def test_width_less_than_3_raises(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
        with self.assertRaises(ValueError):
            truncate("hello", 1)
        with self.assertRaises(ValueError):
            truncate("hello", 0)

    def test_empty_string(self):
        self.assertEqual(truncate("", 5), "")

    def test_single_char(self):
        self.assertEqual(truncate("a", 5), "a")

    def test_very_long_text(self):
        long_text = "a" * 1000
        self.assertEqual(truncate(long_text, 10), "a" * 7 + "...")
        self.assertEqual(len(truncate(long_text, 10)), 10)
