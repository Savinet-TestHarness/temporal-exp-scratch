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

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify("---hello---"), "hello")

    def test_multiple_spaces(self):
        self.assertEqual(slugify("hello   world"), "hello-world")

    def test_mixed_symbols(self):
        self.assertEqual(slugify("Hello@@@World###Test"), "hello-world-test")

    def test_numbers_preserved(self):
        self.assertEqual(slugify("Test123Test456"), "test123test456")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_symbols(self):
        self.assertEqual(slugify("!@#$%^&*()"), "")

    def test_unicode_lowercasing(self):
        # Test that ASCII uppercase gets lowercased
        self.assertEqual(slugify("HELLO"), "hello")
