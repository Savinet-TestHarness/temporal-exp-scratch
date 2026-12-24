import unittest

from mathkit.strings import normalize_space, slugify, unique_slug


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


class UniqueSlugTests(unittest.TestCase):
    def test_unique_when_empty(self):
        self.assertEqual(unique_slug('hello', set()), 'hello')

    def test_unique_when_not_in_existing(self):
        self.assertEqual(unique_slug('hello', {'other'}), 'hello')

    def test_appends_2_when_exists(self):
        self.assertEqual(unique_slug('A b', {'a-b'}), 'a-b-2')

    def test_appends_3_when_2_exists(self):
        self.assertEqual(unique_slug('A b', {'a-b', 'a-b-2'}), 'a-b-3')

    def test_skips_to_first_available(self):
        self.assertEqual(unique_slug('test', {'test', 'test-2', 'test-3'}), 'test-4')

    def test_case_insensitive_comparison(self):
        self.assertEqual(unique_slug('Hello World', {'hello-world'}), 'hello-world-2')

    def test_with_symbols(self):
        self.assertEqual(unique_slug('Hello, World!', {'hello-world', 'hello-world-2'}), 'hello-world-3')

    def test_empty_string_base(self):
        self.assertEqual(unique_slug('!!!', set()), '')

    def test_empty_string_with_existing(self):
        self.assertEqual(unique_slug('!!!', {''}), '-2')
