import unittest

from mathkit.strings import normalize_space, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_hello_world(self):
        self.assertEqual(slugify('Hello, World!'), 'hello-world')

    def test_csharp_and_dotnet(self):
        self.assertEqual(slugify('C# & .NET'), 'c-net')

    def test_already_slugified(self):
        self.assertEqual(slugify('already-slugified'), 'already-slugified')

    def test_multiple_runs(self):
        self.assertEqual(slugify('one___two   three!!!'), 'one-two-three')

    def test_leading_trailing_special(self):
        self.assertEqual(slugify('---hello---'), 'hello')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')

    def test_only_special_chars(self):
        self.assertEqual(slugify('!@#$%'), '')
