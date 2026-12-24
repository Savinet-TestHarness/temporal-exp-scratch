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

    def test_exact_width_result(self):
        result = truncate("abcdefgh", 6)
        self.assertEqual(len(result), 6)

    def test_width_less_than_three_raises(self):
        with self.assertRaises(ValueError):
            truncate("text", 2)

    def test_width_exactly_three(self):
        self.assertEqual(truncate("abcdef", 3), "...")

    def test_empty_string(self):
        self.assertEqual(truncate("", 5), "")
