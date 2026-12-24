import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_special_chars(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_lowercase(self):
        self.assertEqual(slugify("HELLO"), "hello")

    def test_multiple_dashes(self):
        self.assertEqual(slugify("hello---world"), "hello-world")

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify("-hello-world-"), "hello-world")

    def test_numbers(self):
        self.assertEqual(slugify("test123"), "test123")

    def test_numbers_with_special_chars(self):
        self.assertEqual(slugify("test-123-abc"), "test-123-abc")

    def test_only_special_chars(self):
        self.assertEqual(slugify("!!!"), "")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")
