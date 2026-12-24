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

    def test_already_slug(self):
        self.assertEqual(slugify('hello-world'), 'hello-world')

    def test_numbers(self):
        self.assertEqual(slugify('Version 2.0'), 'version-2-0')

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify('-hello-world-'), 'hello-world')

    def test_multiple_consecutive_separators(self):
        self.assertEqual(slugify('hello___world'), 'hello-world')

    def test_uppercase(self):
        self.assertEqual(slugify('UPPERCASE'), 'uppercase')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')

    def test_only_separators(self):
        self.assertEqual(slugify('!!!'), '')
