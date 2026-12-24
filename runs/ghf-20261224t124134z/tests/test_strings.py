import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_multiple_special_chars(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_already_slugified(self):
        self.assertEqual(slugify("hello-world"), "hello-world")

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_multiple_consecutive_special_chars(self):
        self.assertEqual(slugify("hello!!!world"), "hello-world")

    def test_numbers(self):
        self.assertEqual(slugify("Python 3.11"), "python-3-11")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_special_chars(self):
        self.assertEqual(slugify("!!!"), "")

    def test_uppercase(self):
        self.assertEqual(slugify("HELLO WORLD"), "hello-world")

    def test_mixed_alphanumeric(self):
        self.assertEqual(slugify("Test_Case-Name"), "test-case-name")
