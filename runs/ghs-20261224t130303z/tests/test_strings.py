import unittest

from mathkit.strings import normalize_space, slugify, truncate, unique_slug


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


class UniqueSlugTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(unique_slug('A b', {'a-b'}), 'a-b-2')

    def test_no_collision(self):
        self.assertEqual(unique_slug('Hello World', set()), 'hello-world')

    def test_available_slug(self):
        self.assertEqual(unique_slug('Hello World', {'other-slug'}), 'hello-world')

    def test_multiple_increments(self):
        existing = {'my-slug', 'my-slug-2', 'my-slug-3'}
        self.assertEqual(unique_slug('My Slug', existing), 'my-slug-4')

    def test_empty_set(self):
        self.assertEqual(unique_slug('test', set()), 'test')

    def test_collision_at_base_slug(self):
        self.assertEqual(unique_slug('test', {'test'}), 'test-2')

    def test_special_characters(self):
        self.assertEqual(unique_slug('C# & .NET', {'c-net'}), 'c-net-2')
