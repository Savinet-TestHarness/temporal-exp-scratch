import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_no_truncate_when_short(self):
        self.assertEqual(truncate("hi", 5), "hi")

    def test_no_truncate_when_exactly_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_truncate_adds_ellipsis(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_truncate_longer_text(self):
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_truncate_exactly_width_plus_one(self):
        self.assertEqual(truncate("abcd", 3), "...")

    def test_raises_on_width_less_than_3(self):
        with self.assertRaises(ValueError):
            truncate("text", 2)

    def test_raises_on_width_zero(self):
        with self.assertRaises(ValueError):
            truncate("text", 0)

    def test_raises_on_negative_width(self):
        with self.assertRaises(ValueError):
            truncate("text", -5)
