import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_alphanumeric_and_symbols(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_multiple_spaces(self):
        self.assertEqual(slugify("hello   world"), "hello-world")

    def test_leading_trailing_hyphens(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_mixed_chars(self):
        self.assertEqual(slugify("@@@hello@@@world@@@"), "hello-world")

    def test_numbers(self):
        self.assertEqual(slugify("hello123world"), "hello123world")

    def test_all_uppercase(self):
        self.assertEqual(slugify("HELLO WORLD"), "hello-world")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_special_chars(self):
        self.assertEqual(slugify("@#$%^&*()"), "")

    def test_single_word(self):
        self.assertEqual(slugify("hello"), "hello")
