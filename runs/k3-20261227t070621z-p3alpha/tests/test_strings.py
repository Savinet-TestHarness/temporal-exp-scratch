import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_symbols_and_letters(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_multiple_dashes_collapsed(self):
        self.assertEqual(slugify("a---b"), "a-b")

    def test_leading_trailing_stripped(self):
        self.assertEqual(slugify("---hello---"), "hello")

    def test_numbers_preserved(self):
        self.assertEqual(slugify("hello123world"), "hello123world")

    def test_mixed_case(self):
        self.assertEqual(slugify("HeLLo WoRLd"), "hello-world")

    def test_special_chars(self):
        self.assertEqual(slugify("hello@#$%world"), "hello-world")

    def test_only_special_chars(self):
        self.assertEqual(slugify("@#$%"), "")
