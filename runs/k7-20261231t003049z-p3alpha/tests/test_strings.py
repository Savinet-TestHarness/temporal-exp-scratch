import unittest

from mathkit.strings import normalize_space, title_case


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TitleCaseTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(title_case("hello world"), "Hello World")

    def test_mixed_case(self):
        self.assertEqual(title_case("hELLO wORLD"), "Hello World")

    def test_single_word(self):
        self.assertEqual(title_case("hello"), "Hello")

    def test_multiple_spaces(self):
        self.assertEqual(title_case("hello   world"), "Hello World")

    def test_leading_trailing_spaces(self):
        self.assertEqual(title_case("  hello world  "), "Hello World")

    def test_empty_string(self):
        self.assertEqual(title_case(""), "")

    def test_all_caps(self):
        self.assertEqual(title_case("HELLO WORLD"), "Hello World")

    def test_all_lowercase(self):
        self.assertEqual(title_case("hello world"), "Hello World")
