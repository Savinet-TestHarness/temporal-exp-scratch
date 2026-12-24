import unittest

from mathkit.strings import normalize_space, slugify, truncate, unique_slug


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify('Hello, World!'), 'hello-world')

    def test_symbols_and_uppercase(self):
        self.assertEqual(slugify('C# & .NET'), 'c-net')

    def test_already_lowercase(self):
        self.assertEqual(slugify('hello-world'), 'hello-world')

    def test_multiple_consecutive_separators(self):
        self.assertEqual(slugify('hello---world'), 'hello-world')

    def test_leading_trailing_separators(self):
        self.assertEqual(slugify('---hello---world---'), 'hello-world')

    def test_empty_string(self):
        self.assertEqual(slugify(''), '')

    def test_only_separators(self):
        self.assertEqual(slugify('!!!###'), '')

    def test_numbers(self):
        self.assertEqual(slugify('C#4.5 & .NET'), 'c-4-5-net')


class TruncateTests(unittest.TestCase):
    def test_text_shorter_than_width(self):
        self.assertEqual(truncate("hi", 5), "hi")

    def test_text_equal_to_width(self):
        self.assertEqual(truncate("hello", 5), "hello")

    def test_text_longer_than_width(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_exact_width_result(self):
        result = truncate("abcdefgh", 6)
        self.assertEqual(len(result), 6)

    def test_width_less_than_three_raises(self):
        with self.assertRaises(ValueError):
            truncate("text", 2)

    def test_width_exactly_three(self):
        self.assertEqual(truncate("abcdef", 3), "...")

    def test_empty_string(self):
        self.assertEqual(truncate("", 5), "")


class UniqueSlugTests(unittest.TestCase):
    def test_not_in_existing(self):
        self.assertEqual(unique_slug('A b', set()), 'a-b')

    def test_in_existing_returns_with_suffix(self):
        self.assertEqual(unique_slug('A b', {'a-b'}), 'a-b-2')

    def test_multiple_collisions(self):
        self.assertEqual(unique_slug('A b', {'a-b', 'a-b-2', 'a-b-3'}), 'a-b-4')

    def test_empty_text(self):
        self.assertEqual(unique_slug('', set()), '')

    def test_empty_text_with_existing(self):
        self.assertEqual(unique_slug('', {''}), '-2')

    def test_case_insensitive_match(self):
        self.assertEqual(unique_slug('Hello World', {'hello-world'}), 'hello-world-2')

    def test_first_available_number(self):
        result = unique_slug('test', {'test', 'test-2'})
        self.assertEqual(result, 'test-3')
