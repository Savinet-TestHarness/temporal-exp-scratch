import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_symbols(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_already_slug(self):
        self.assertEqual(slugify("hello-world"), "hello-world")

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_multiple_spaces(self):
        self.assertEqual(slugify("hello   world"), "hello-world")

    def test_mixed_case_and_numbers(self):
        self.assertEqual(slugify("Hello123World456"), "hello123world456")

    def test_only_special_chars(self):
        self.assertEqual(slugify("@#$%^&*()"), "")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")
