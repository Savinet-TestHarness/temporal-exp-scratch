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


class UniqueSlugTests(unittest.TestCase):
    def test_not_in_existing(self):
        self.assertEqual(unique_slug('Hello World', set()), 'hello-world')

    def test_in_existing(self):
        self.assertEqual(unique_slug('Hello World', {'hello-world'}), 'hello-world-1')

    def test_multiple_collisions(self):
        existing = {'hello-world', 'hello-world-1', 'hello-world-2'}
        self.assertEqual(unique_slug('Hello World', existing), 'hello-world-3')

    def test_non_collision_in_set(self):
        existing = {'hello-world', 'hello-world-1', 'hello-world-3'}
        self.assertEqual(unique_slug('Hello World', existing), 'hello-world-2')

    def test_empty_existing(self):
        self.assertEqual(unique_slug('test', set()), 'test')
