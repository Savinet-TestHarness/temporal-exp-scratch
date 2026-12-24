import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify('Hello, World!'), 'hello-world')

    def test_symbols_and_uppercase(self):
        self.assertEqual(slugify('C# & .NET'), 'c-net')

    def test_already_lowercase(self):
        self.assertEqual(slugify('hello-world'), 'hello-world')

    def test_multiple_consecutive_separators(self):
        self.assertEqual(slugify('hello---world'), 'hello-world')

    def test_leading_trailing_separators(self):
        self.assertEqual(slugify('---hello---world---'), 'hello-world')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')

    def test_only_separators(self):
        self.assertEqual(slugify('!!!###'), '')

    def test_numbers(self):
        self.assertEqual(slugify('C#4.5 & .NET'), 'c-4-5-net')
