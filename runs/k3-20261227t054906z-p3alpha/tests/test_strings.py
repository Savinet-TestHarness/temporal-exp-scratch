import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify('Hello, World!'), 'hello-world')

    def test_mixed_case_and_symbols(self):
        self.assertEqual(slugify('C# & .NET'), 'c-net')

    def test_lowercase(self):
        self.assertEqual(slugify('UPPERCASE'), 'uppercase')

    def test_multiple_hyphens_collapse(self):
        self.assertEqual(slugify('a---b'), 'a-b')

    def test_leading_trailing_hyphens_stripped(self):
        self.assertEqual(slugify('-hello-world-'), 'hello-world')

    def test_numbers_preserved(self):
        self.assertEqual(slugify('Version 2.0'), 'version-2-0')

    def test_only_special_chars(self):
        self.assertEqual(slugify('!@#$%'), '')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')
