import unittest

from mathkit.strings import normalize_space, slugify, truncate


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_symbols_and_uppercase(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_already_slugified(self):
        self.assertEqual(slugify("hello-world"), "hello-world")

    def test_leading_trailing_symbols(self):
        self.assertEqual(slugify("---hello---"), "hello")

    def test_multiple_symbol_runs(self):
        self.assertEqual(slugify("hello...world!!!test"), "hello-world-test")

    def test_numbers(self):
        self.assertEqual(slugify("Python 3.11"), "python-3-11")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_symbols(self):
        self.assertEqual(slugify("!!!###???"), "")


class TruncateTests(unittest.TestCase):
    def test_no_truncation_needed(self):
        self.assertEqual(truncate("abc", 5), "abc")
        self.assertEqual(truncate("abc", 3), "abc")

    def test_truncation(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_exact_width(self):
        self.assertEqual(truncate("abcdefgh", 5), "ab...")

    def test_raises_on_small_width(self):
        with self.assertRaises(ValueError):
            truncate("text", 2)
        with self.assertRaises(ValueError):
            truncate("text", 1)
        with self.assertRaises(ValueError):
            truncate("text", 0)
