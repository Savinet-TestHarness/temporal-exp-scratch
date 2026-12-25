import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_no_truncate_when_text_shorter_than_width(self):
        self.assertEqual(truncate("hello", 10), "hello")

    def test_no_truncate_when_text_equals_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_truncate_basic(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_truncate_longer_text(self):
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_truncate_to_minimum_width(self):
        self.assertEqual(truncate("hello", 3), "...")

    def test_truncate_single_char_at_minimum(self):
        self.assertEqual(truncate("a", 3), "a")

    def test_truncate_multiple_char_minimum(self):
        self.assertEqual(truncate("ab", 3), "ab")

    def test_raises_on_width_less_than_3(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
        with self.assertRaises(ValueError):
            truncate("hello", 1)
        with self.assertRaises(ValueError):
            truncate("hello", 0)
        with self.assertRaises(ValueError):
            truncate("hello", -1)

    def test_truncate_exactly_width(self):
        result = truncate("abcdefghij", 7)
        self.assertEqual(result, "abcd...")
        self.assertEqual(len(result), 7)
