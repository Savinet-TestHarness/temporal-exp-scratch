import unittest

from mathkit.strings import normalize_space, slugify, unique_slug


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_symbols_and_uppercase(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_multiple_hyphens_collapse(self):
        self.assertEqual(slugify("hello---world"), "hello-world")

    def test_leading_trailing_dashes_stripped(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_spaces_become_dashes(self):
        self.assertEqual(slugify("hello world"), "hello-world")

    def test_mixed_special_chars(self):
        self.assertEqual(slugify("hello@#$world"), "hello-world")

    def test_numbers_preserved(self):
        self.assertEqual(slugify("hello 123 world"), "hello-123-world")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_special_chars(self):
        self.assertEqual(slugify("!@#$%^&*()"), "")


class UniqueSlugTests(unittest.TestCase):
    def test_no_collision_empty_existing(self):
        self.assertEqual(unique_slug("A b", set()), "a-b")

    def test_no_collision_different_slug(self):
        self.assertEqual(unique_slug("Hello", {"world"}), "hello")

    def test_single_collision(self):
        self.assertEqual(unique_slug("A b", {"a-b"}), "a-b-2")

    def test_multiple_collisions(self):
        self.assertEqual(unique_slug("A b", {"a-b", "a-b-2"}), "a-b-3")

    def test_many_collisions(self):
        existing = {"a-b", "a-b-2", "a-b-3", "a-b-4"}
        self.assertEqual(unique_slug("A b", existing), "a-b-5")

    def test_gaps_in_numbers(self):
        # Even if there's a gap in the numbering, we fill the first available slot
        existing = {"a-b", "a-b-2", "a-b-4"}
        self.assertEqual(unique_slug("A b", existing), "a-b-3")

    def test_special_characters(self):
        self.assertEqual(unique_slug("Hello, World!", {"hello-world"}), "hello-world-2")

    def test_empty_slug_no_existing(self):
        self.assertEqual(unique_slug("!@#$", set()), "")

    def test_empty_slug_with_collision(self):
        # Empty slug collides with empty string
        self.assertEqual(unique_slug("!@#$", {""}), "-2")

    def test_case_insensitive(self):
        # Slugify lowercases, so "A b" and "a B" should both slugify to "a-b"
        self.assertEqual(unique_slug("A b", {"a-b"}), "a-b-2")
        self.assertEqual(unique_slug("a B", {"a-b"}), "a-b-2")
