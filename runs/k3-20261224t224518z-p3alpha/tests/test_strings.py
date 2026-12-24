import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify('Hello, World!'), 'hello-world')

    def test_symbols_and_letters(self):
        self.assertEqual(slugify('C# & .NET'), 'c-net')

    def test_already_lowercase(self):
        self.assertEqual(slugify('hello-world'), 'hello-world')

    def test_multiple_spaces(self):
        self.assertEqual(slugify('hello   world'), 'hello-world')

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify('---hello---'), 'hello')

    def test_numbers_preserved(self):
        self.assertEqual(slugify('Python 3.9'), 'python-3-9')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')

    def test_only_special_chars(self):
        self.assertEqual(slugify('!!!'), '')

    def test_mixed_case_and_symbols(self):
        self.assertEqual(slugify('The Quick BROWN Fox!'), 'the-quick-brown-fox')
