import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_truncate_basic(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_no_truncate_when_equal(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_no_truncate_when_shorter(self):
        self.assertEqual(truncate("hi", 5), "hi")

    def test_truncate_longer_text(self):
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_truncate_exactly_width(self):
        result = truncate("abcdefghij", 6)
        self.assertEqual(result, "abc...")
        self.assertEqual(len(result), 6)

    def test_truncate_one_char_over(self):
        result = truncate("abcd", 3)
        self.assertEqual(result, "...")
        self.assertEqual(len(result), 3)

    def test_width_less_than_3_raises(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)

    def test_width_zero_raises(self):
        with self.assertRaises(ValueError):
            truncate("hello", 0)

    def test_width_negative_raises(self):
        with self.assertRaises(ValueError):
            truncate("hello", -1)
