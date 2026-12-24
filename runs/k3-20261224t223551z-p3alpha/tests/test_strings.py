import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_text_shorter_than_width(self):
        self.assertEqual(truncate("abc", 10), "abc")

    def test_text_equal_to_width(self):
        self.assertEqual(truncate("abcdef", 6), "abcdef")

    def test_text_needs_truncation(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_text_needs_truncation_long(self):
        self.assertEqual(truncate("abcdefghijklmnop", 10), "abcdefg...")

    def test_width_exactly_three(self):
        self.assertEqual(truncate("abcd", 3), "...")

    def test_width_exactly_three_short_text(self):
        self.assertEqual(truncate("ab", 3), "ab")

    def test_width_less_than_three_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("abcdef", 2)

    def test_width_zero_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("abcdef", 0)

    def test_width_negative_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("abcdef", -1)

    def test_empty_string(self):
        self.assertEqual(truncate("", 10), "")

    def test_single_character(self):
        self.assertEqual(truncate("a", 5), "a")

    def test_exact_example_from_spec(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc..."
        )
