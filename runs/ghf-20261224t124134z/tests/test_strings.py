import unittest

from mathkit.strings import normalize_space, slugify, unique_slug


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic_example(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_multiple_special_chars(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_already_slugified(self):
        self.assertEqual(slugify("hello-world"), "hello-world")

    def test_leading_trailing_dashes(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_multiple_consecutive_special_chars(self):
        self.assertEqual(slugify("hello!!!world"), "hello-world")

    def test_numbers(self):
        self.assertEqual(slugify("Python 3.11"), "python-3-11")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_special_chars(self):
        self.assertEqual(slugify("!!!"), "")

    def test_uppercase(self):
        self.assertEqual(slugify("HELLO WORLD"), "hello-world")

    def test_mixed_alphanumeric(self):
        self.assertEqual(slugify("Test_Case-Name"), "test-case-name")


class UniqueSlugTests(unittest.TestCase):
    def test_not_in_existing(self):
        self.assertEqual(unique_slug("Hello World", set()), "hello-world")

    def test_already_exists_adds_suffix(self):
        self.assertEqual(unique_slug("Hello World", {"hello-world"}), "hello-world-1")

    def test_multiple_collisions(self):
        existing = {"hello-world", "hello-world-1"}
        self.assertEqual(unique_slug("Hello World", existing), "hello-world-2")

    def test_empty_text(self):
        self.assertEqual(unique_slug("", set()), "")

    def test_empty_text_with_existing(self):
        self.assertEqual(unique_slug("", {""}) , "-1")

    def test_single_collision(self):
        self.assertEqual(unique_slug("test", {"test"}), "test-1")
