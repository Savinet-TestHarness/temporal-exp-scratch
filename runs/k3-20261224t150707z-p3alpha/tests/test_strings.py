import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example_1(self):
        self.assertEqual(slugify('Hello, World!'), 'hello-world')

    def test_basic_example_2(self):
        self.assertEqual(slugify('C# & .NET'), 'c-net')

    def test_lowercase_conversion(self):
        self.assertEqual(slugify('UPPERCASE'), 'uppercase')

    def test_numbers_preserved(self):
        self.assertEqual(slugify('Test123'), 'test123')

    def test_multiple_special_chars_to_single_dash(self):
        self.assertEqual(slugify('Hello---World'), 'hello-world')
        self.assertEqual(slugify('a...b'), 'a-b')

    def test_leading_trailing_dashes_stripped(self):
        self.assertEqual(slugify('-hello-world-'), 'hello-world')
        self.assertEqual(slugify('---test---'), 'test')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')

    def test_only_special_chars(self):
        self.assertEqual(slugify('!!!'), '')

    def test_spaces_and_mixed_chars(self):
        self.assertEqual(slugify('The Quick Brown Fox'), 'the-quick-brown-fox')
