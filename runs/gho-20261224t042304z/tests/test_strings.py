import unittest

from mathkit.strings import normalize_space, slugify, unique_slug


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_symbols_example(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_already_lowercase(self):
        self.assertEqual(slugify("hello-world"), "hello-world")

    def test_multiple_dashes(self):
        self.assertEqual(slugify("hello---world"), "hello-world")

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_only_special_chars(self):
        self.assertEqual(slugify("@#$%"), "")

    def test_numbers(self):
        self.assertEqual(slugify("test123abc"), "test123abc")

    def test_mixed_numbers_and_symbols(self):
        self.assertEqual(slugify("test-123@abc"), "test-123-abc")


class UniqueSlugTests(unittest.TestCase):
    def test_not_in_existing(self):
        self.assertEqual(unique_slug("Hello World", set()), "hello-world")

    def test_first_collision(self):
        self.assertEqual(unique_slug("Hello World", {"hello-world"}), "hello-world-1")

    def test_multiple_collisions(self):
        existing = {"hello-world", "hello-world-1", "hello-world-2"}
        self.assertEqual(unique_slug("Hello World", existing), "hello-world-3")

    def test_empty_slug(self):
        self.assertEqual(unique_slug("@#$%", set()), "")

    def test_empty_slug_with_existing(self):
        self.assertEqual(unique_slug("@#$%", {""}), "-1")

    def test_collision_with_different_text(self):
        # Different text that slugifies to same value
        existing = {"hello-world"}
        self.assertEqual(unique_slug("HELLO-WORLD!", existing), "hello-world-1")
