import unittest

from mathkit.strings import normalize_space, slugify, truncate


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


class TruncateTests(unittest.TestCase):
    def test_truncate_basic(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_no_truncation_needed(self):
        self.assertEqual(truncate("hello", 10), "hello")

    def test_exact_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_minimum_width(self):
        self.assertEqual(truncate("abcdef", 3), "...")

    def test_width_too_small(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)
