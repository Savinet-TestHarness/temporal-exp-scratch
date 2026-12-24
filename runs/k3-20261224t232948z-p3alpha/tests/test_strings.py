import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_hello_world(self):
        self.assertEqual(slugify('Hello, World!'), 'hello-world')

    def test_csharp_net(self):
        self.assertEqual(slugify('C# & .NET'), 'c-net')

    def test_already_lowercase(self):
        self.assertEqual(slugify('hello-world'), 'hello-world')

    def test_numbers(self):
        self.assertEqual(slugify('test123'), 'test123')

    def test_mixed_numbers_and_symbols(self):
        self.assertEqual(slugify('Version 2.0 (Beta)'), 'version-2-0-beta')

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify('---hello---'), 'hello')

    def test_multiple_symbol_runs(self):
        self.assertEqual(slugify('one, two; three!'), 'one-two-three')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')

    def test_only_symbols(self):
        self.assertEqual(slugify('!@#$%^&*'), '')

    def test_spaces_replaced_with_dashes(self):
        self.assertEqual(slugify('hello   world'), 'hello-world')
