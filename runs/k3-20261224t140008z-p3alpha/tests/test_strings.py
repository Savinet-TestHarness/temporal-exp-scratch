import unittest

from mathkit.strings import normalize_space, slugify, unique_slug


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify('Hello, World!'), 'hello-world')

    def test_symbols_and_case(self):
        self.assertEqual(slugify('C# & .NET'), 'c-net')

    def test_lowercase(self):
        self.assertEqual(slugify('HELLO'), 'hello')

    def test_numbers(self):
        self.assertEqual(slugify('Test123'), 'test123')

    def test_numbers_with_special_chars(self):
        self.assertEqual(slugify('Version 2.0.1'), 'version-2-0-1')

    def test_leading_trailing_hyphens_stripped(self):
        self.assertEqual(slugify('---hello-world---'), 'hello-world')

    def test_multiple_special_chars_become_single_hyphen(self):
        self.assertEqual(slugify('hello!!!world'), 'hello-world')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')

    def test_only_special_chars(self):
        self.assertEqual(slugify('!!!'), '')


class UniqueSlugTests(unittest.TestCase):
    def test_unique_when_not_existing(self):
        self.assertEqual(unique_slug('Hello World', set()), 'hello-world')

    def test_appends_2_when_existing(self):
        self.assertEqual(unique_slug('A b', {'a-b'}), 'a-b-2')

    def test_appends_3_when_2_exists(self):
        self.assertEqual(unique_slug('A b', {'a-b', 'a-b-2'}), 'a-b-3')

    def test_appends_number_with_multiple_conflicts(self):
        existing = {'hello-world', 'hello-world-2', 'hello-world-3'}
        self.assertEqual(unique_slug('Hello World', existing), 'hello-world-4')

    def test_empty_set_returns_original_slug(self):
        self.assertEqual(unique_slug('Test', set()), 'test')

    def test_different_text_same_slug(self):
        self.assertEqual(unique_slug('C# Version', {'c-version'}), 'c-version-2')

    def test_case_insensitive_matching(self):
        # 'TEST' and 'test' both become 'test' slug
        self.assertEqual(unique_slug('TEST', {'test'}), 'test-2')
