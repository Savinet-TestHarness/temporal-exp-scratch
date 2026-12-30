import unittest

from mathkit.strings import normalize_space, title_case


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TitleCaseTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(title_case("hello world"), "Hello World")

    def test_multiple_words(self):
        self.assertEqual(title_case("the quick brown fox"), "The Quick Brown Fox")

    def test_already_titled(self):
        self.assertEqual(title_case("Hello World"), "Hello World")

    def test_lowercase_multiple_chars(self):
        self.assertEqual(title_case("hELLO wORLD"), "Hello World")

    def test_multiple_spaces(self):
        self.assertEqual(title_case("hello    world"), "Hello World")

    def test_leading_trailing_spaces(self):
        self.assertEqual(title_case("  hello world  "), "Hello World")

    def test_tabs_and_newlines(self):
        self.assertEqual(title_case("hello\tworld\nfoo"), "Hello World Foo")

    def test_single_word(self):
        self.assertEqual(title_case("hello"), "Hello")

    def test_single_letter_words(self):
        self.assertEqual(title_case("a b c"), "A B C")
