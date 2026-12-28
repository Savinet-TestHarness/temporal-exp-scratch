import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_no_truncate_if_fits(self):
        self.assertEqual(truncate("hello", 10), "hello")
        self.assertEqual(truncate("hello", 5), "hello")

    def test_truncate_adds_ellipsis(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_truncate_exactly_at_width(self):
        result = truncate("abcdefghij", 6)
        self.assertEqual(result, "abc...")
        self.assertEqual(len(result), 6)

    def test_truncate_longer_text(self):
        result = truncate("a" * 100, 10)
        self.assertEqual(result, "a" * 7 + "...")
        self.assertEqual(len(result), 10)

    def test_truncate_empty_string(self):
        self.assertEqual(truncate("", 5), "")

    def test_truncate_single_char(self):
        self.assertEqual(truncate("a", 10), "a")

    def test_raises_on_width_less_than_3(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
        with self.assertRaises(ValueError):
            truncate("hello", 1)
        with self.assertRaises(ValueError):
            truncate("hello", 0)

    def test_truncate_exactly_width_3(self):
        result = truncate("hello", 3)
        self.assertEqual(result, "...")
        self.assertEqual(len(result), 3)
