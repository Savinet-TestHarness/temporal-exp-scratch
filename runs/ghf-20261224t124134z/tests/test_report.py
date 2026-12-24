import unittest

from mathkit.report import bullet_list, slug_table, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class SlugTableTests(unittest.TestCase):
    def test_single_title(self):
        result = slug_table(["Hello"])
        expected = "| Title | Slug |\n|---|---|\n| Hello | hello |"
        self.assertEqual(result, expected)

    def test_multiple_different_titles(self):
        result = slug_table(["Hello", "World"])
        expected = "| Title | Slug |\n|---|---|\n| Hello | hello |\n| World | world |"
        self.assertEqual(result, expected)

    def test_duplicate_titles_get_unique_slugs(self):
        result = slug_table(["Hello", "Hello"])
        expected = "| Title | Slug |\n|---|---|\n| Hello | hello |\n| Hello | hello-2 |"
        self.assertEqual(result, expected)

    def test_multiple_duplicates(self):
        result = slug_table(["Hello", "Hello", "Hello"])
        expected = "| Title | Slug |\n|---|---|\n| Hello | hello |\n| Hello | hello-2 |\n| Hello | hello-3 |"
        self.assertEqual(result, expected)


class TitleCaseTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(title_case_table([]), "| Title |\n|---|")

    def test_single(self):
        self.assertEqual(
            title_case_table(["hello"]),
            "| Title |\n|---|\n| Hello |",
        )

    def test_multiple(self):
        self.assertEqual(
            title_case_table(["hello world", "test", "UPPERCASE"]),
            "| Title |\n|---|\n| Hello World |\n| Test |\n| Uppercase |",
        )
