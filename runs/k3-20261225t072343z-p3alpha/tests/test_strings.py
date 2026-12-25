import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_text_shorter_than_width(self):
        self.assertEqual(truncate("hi", 5), "hi")

    def test_text_equal_to_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_text_longer_than_width(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_text_much_longer_than_width(self):
        self.assertEqual(truncate("abcdefghijklmnop", 7), "abcd...")

    def test_width_exactly_three(self):
        self.assertEqual(truncate("abcdef", 3), "...")

    def test_width_four(self):
        self.assertEqual(truncate("abcdef", 4), "a...")

    def test_width_less_than_three(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)

    def test_width_zero(self):
        with self.assertRaises(ValueError):
            truncate("hello", 0)

    def test_width_negative(self):
        with self.assertRaises(ValueError):
            truncate("hello", -1)

    def test_empty_string(self):
        self.assertEqual(truncate("", 5), "")

    def test_single_character(self):
        self.assertEqual(truncate("a", 10), "a")

    def test_unicode_text(self):
        self.assertEqual(truncate("hello🌟world", 7), "hell...")
