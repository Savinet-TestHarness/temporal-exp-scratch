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

    def test_truncate_to_minimum_width(self):
        self.assertEqual(truncate("hello", 3), "...")

    def test_truncate_longer_text(self):
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_width_too_small_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", 2)

    def test_width_zero_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", 0)

    def test_width_negative_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", -1)
