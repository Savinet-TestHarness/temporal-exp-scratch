import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_symbols_example(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_already_lowercase(self):
        self.assertEqual(slugify("hello-world"), "hello-world")

    def test_multiple_special_chars(self):
        self.assertEqual(slugify("hello...world"), "hello-world")

    def test_leading_trailing_hyphens(self):
        self.assertEqual(slugify("-hello-world-"), "hello-world")

    def test_leading_special_chars(self):
        self.assertEqual(slugify("@@@hello"), "hello")

    def test_trailing_special_chars(self):
        self.assertEqual(slugify("hello!!!"), "hello")

    def test_numbers_preserved(self):
        self.assertEqual(slugify("hello123world"), "hello123world")

    def test_mixed_numbers_and_special(self):
        self.assertEqual(slugify("test-123-abc"), "test-123-abc")
