import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_symbols_and_uppercase(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_multiple_hyphens_collapse(self):
        self.assertEqual(slugify("hello---world"), "hello-world")

    def test_leading_trailing_dashes_stripped(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_spaces_become_dashes(self):
        self.assertEqual(slugify("hello world"), "hello-world")

    def test_mixed_special_chars(self):
        self.assertEqual(slugify("hello@#$world"), "hello-world")

    def test_numbers_preserved(self):
        self.assertEqual(slugify("hello 123 world"), "hello-123-world")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_special_chars(self):
        self.assertEqual(slugify("!@#$%^&*()"), "")
