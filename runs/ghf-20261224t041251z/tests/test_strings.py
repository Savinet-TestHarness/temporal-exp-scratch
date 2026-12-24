import unittest

from mathkit.strings import normalize_space, slugify, unique_slug


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_hello_world(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_csharp_net(self):
        self.assertEqual(slugify("C# & .NET"), "c-net")

    def test_already_lowercase(self):
        self.assertEqual(slugify("hello-world"), "hello-world")

    def test_numbers(self):
        self.assertEqual(slugify("Test 123 Case"), "test-123-case")

    def test_multiple_special_chars(self):
        self.assertEqual(slugify("hello...world"), "hello-world")

    def test_leading_trailing_special_chars(self):
        self.assertEqual(slugify("---hello-world---"), "hello-world")

    def test_only_special_chars(self):
        self.assertEqual(slugify("@#$%^&*()"), "")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")


class UniqueSlugTests(unittest.TestCase):
    def test_not_in_existing(self):
        self.assertEqual(unique_slug("Hello World", set()), "hello-world")

    def test_in_existing(self):
        self.assertEqual(unique_slug("test", {"test"}), "test-2")

    def test_multiple_collisions(self):
        existing = {"hello-world", "hello-world-1"}
        self.assertEqual(unique_slug("Hello World", existing), "hello-world-2")

    def test_empty_existing(self):
        self.assertEqual(unique_slug("Foo Bar", set()), "foo-bar")

    def test_find_first_available(self):
        existing = {"test", "test-1", "test-2"}
        self.assertEqual(unique_slug("test", existing), "test-3")
