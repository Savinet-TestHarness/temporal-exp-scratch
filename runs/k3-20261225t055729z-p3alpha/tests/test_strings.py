import unittest

from mathkit.strings import normalize_space, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_no_truncation_when_text_fits(self):
        self.assertEqual(truncate("hello", 10), "hello")

    def test_no_truncation_when_exact_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_truncation_basic(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_truncation_minimum_width(self):
        self.assertEqual(truncate("abcdef", 3), "...")

    def test_truncation_long_text(self):
        self.assertEqual(truncate("The quick brown fox", 10), "The qui...")

    def test_width_too_small_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", 2)

    def test_width_zero_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", 0)

    def test_width_negative_raises_error(self):
        with self.assertRaises(ValueError):
            truncate("text", -1)


class TruncateContractExample(unittest.TestCase):
    def test_contract_example(self):
        from mathkit.strings import truncate
        self.assertEqual(truncate('abcdefgh', 6), 'abc...')
