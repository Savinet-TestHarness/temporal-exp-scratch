import unittest

from mathkit.strings import normalize_space, truncate, slugify


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class TruncateTests(unittest.TestCase):
    def test_exact_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_shorter_than_width(self):
        self.assertEqual(truncate("hi", 5), "hi")

    def test_truncates_with_ellipsis(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_truncates_long_text(self):
        self.assertEqual(truncate("hello world", 8), "hello...")

    def test_width_exactly_three(self):
        self.assertEqual(truncate("hello", 3), "...")

    def test_single_character(self):
        self.assertEqual(truncate("a", 3), "a")

    def test_empty_string(self):
        self.assertEqual(truncate("", 3), "")

    def test_raises_on_width_less_than_three(self):
        with self.assertRaises(ValueError):
            truncate("hello", 2)

    def test_raises_on_width_zero(self):
        with self.assertRaises(ValueError):
            truncate("hello", 0)

    def test_raises_on_negative_width(self):
        with self.assertRaises(ValueError):
            truncate("hello", -1)


class SlugifyTests(unittest.TestCase):
    def test_basic_example_1(self):
        self.assertEqual(slugify('Hello, World!'), 'hello-world')

    def test_basic_example_2(self):
        self.assertEqual(slugify('C# & .NET'), 'c-net')

    def test_lowercase_conversion(self):
        self.assertEqual(slugify('UPPERCASE'), 'uppercase')

    def test_numbers_preserved(self):
        self.assertEqual(slugify('Test123'), 'test123')

    def test_multiple_special_chars_to_single_dash(self):
        self.assertEqual(slugify('Hello---World'), 'hello-world')
        self.assertEqual(slugify('a...b'), 'a-b')

    def test_leading_trailing_dashes_stripped(self):
        self.assertEqual(slugify('-hello-world-'), 'hello-world')
        self.assertEqual(slugify('---test---'), 'test')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')

    def test_only_special_chars(self):
        self.assertEqual(slugify('!!!'), '')

    def test_spaces_and_mixed_chars(self):
        self.assertEqual(slugify('The Quick Brown Fox'), 'the-quick-brown-fox')
