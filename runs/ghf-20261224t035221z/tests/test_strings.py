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

    def test_multiple_special_chars(self):
        self.assertEqual(slugify("hello...world"), "hello-world")

    def test_leading_trailing_hyphens(self):
        self.assertEqual(slugify("-hello-world-"), "hello-world")

    def test_leading_special_chars(self):
        self.assertEqual(slugify("@@@hello"), "hello")

    def test_trailing_special_chars(self):
        self.assertEqual(slugify("hello!!!"), "hello")

    def test_numbers_preserved(self):
        self.assertEqual(slugify("hello123world"), "hello123world")

    def test_mixed_numbers_and_special(self):
        self.assertEqual(slugify("test-123-abc"), "test-123-abc")


class UniqueSlugTests(unittest.TestCase):
    def test_not_in_existing(self):
        self.assertEqual(unique_slug("Hello World", set()), "hello-world")

    def test_exact_conflict_appends_two(self):
        self.assertEqual(unique_slug("Hello World", {"hello-world"}), "hello-world-2")

    def test_conflict_with_hyphenated_suffix(self):
        self.assertEqual(
            unique_slug("Hello World", {"hello-world", "hello-world-1"}),
            "hello-world-2",
        )

    def test_multiple_conflicts(self):
        existing = {"test", "test-1", "test-2"}
        self.assertEqual(unique_slug("test", existing), "test-3")

    def test_empty_existing_set(self):
        self.assertEqual(unique_slug("Unique Text", set()), "unique-text")

    def test_case_insensitive_matching(self):
        self.assertEqual(
            unique_slug("HELLO WORLD", {"hello-world"}), "hello-world-2"
        )
