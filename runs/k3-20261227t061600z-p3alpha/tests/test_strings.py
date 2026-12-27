import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_csharp_net_example(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_lowercase(self):
        self.assertEqual(slugify("HELLO"), "hello")

    def test_multiple_special_chars(self):
        self.assertEqual(slugify("hello!!!world"), "hello-world")

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify("---hello---"), "hello")

    def test_alphanumeric_with_numbers(self):
        self.assertEqual(slugify("Test 123 String"), "test-123-string")

    def test_all_special_chars(self):
        self.assertEqual(slugify("@#$%^&*()"), "")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_numbers(self):
        self.assertEqual(slugify("12345"), "12345")

    def test_mixed_whitespace_and_special(self):
        self.assertEqual(slugify("hello  \t\n  world"), "hello-world")
