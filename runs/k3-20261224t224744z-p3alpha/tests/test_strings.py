import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_hello_world(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_c_sharp_net(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_lowercase(self):
        self.assertEqual(slugify("UPPERCASE"), "uppercase")

    def test_numbers_preserved(self):
        self.assertEqual(slugify("Test 123"), "test-123")

    def test_multiple_dashes(self):
        self.assertEqual(slugify("Hello---World"), "hello-world")

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_only_special_chars(self):
        self.assertEqual(slugify("!@#$%"), "")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")
