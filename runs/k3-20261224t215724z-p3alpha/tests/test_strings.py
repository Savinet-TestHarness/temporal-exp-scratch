import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_simple_text(self):
        self.assertEqual(slugify("hello"), "hello")

    def test_uppercase(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_special_characters(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_multiple_dashes(self):
        self.assertEqual(slugify("hello---world"), "hello-world")

    def test_leading_dashes(self):
        self.assertEqual(slugify("---hello"), "hello")

    def test_trailing_dashes(self):
        self.assertEqual(slugify("hello---"), "hello")

    def test_mixed_whitespace_and_special(self):
        self.assertEqual(slugify("Hello  , World!"), "hello-world")

    def test_numbers(self):
        self.assertEqual(slugify("Python 3.9"), "python-3-9")

    def test_only_special_characters(self):
        self.assertEqual(slugify("!@#$%"), "")
