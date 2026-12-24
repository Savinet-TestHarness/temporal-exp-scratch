import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_exact_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_shorter_than_width(self):
        self.assertEqual(truncate("hi", 5), "hi")

    def test_truncates_with_ellipsis(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_truncates_long_text(self):
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_width_exactly_three(self):
        self.assertEqual(truncate("hello", 3), "...")

    def test_single_character(self):
        self.assertEqual(truncate("a", 3), "a")

    def test_empty_string(self):
        self.assertEqual(truncate("", 3), "")

    def test_raises_on_width_less_than_three(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)

    def test_raises_on_width_zero(self):
        with self.assertRaises(ValueError):
            truncate("hello", 0)

    def test_raises_on_negative_width(self):
        with self.assertRaises(ValueError):
            truncate("hello", -1)
