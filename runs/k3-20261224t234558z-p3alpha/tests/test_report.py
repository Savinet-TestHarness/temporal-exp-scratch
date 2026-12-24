import unittest

from mathkit.report import bullet_list, slug_table, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class SlugTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(slug_table([]), "| Title | Slug |\n|---|---|")

    def test_single_title(self):
        self.assertEqual(
            slug_table(["Hello"]),
            "| Title | Slug |\n|---|---|\n| Hello | hello |"
        )

    def test_multiple_titles(self):
        result = slug_table(["First", "Second"])
        expected = "| Title | Slug |\n|---|---|\n| First | first |\n| Second | second |"
        self.assertEqual(result, expected)

    def test_duplicate_titles_get_unique_slugs(self):
        result = slug_table(["Same", "Same"])
        expected = "| Title | Slug |\n|---|---|\n| Same | same |\n| Same | same-2 |"
        self.assertEqual(result, expected)

    def test_special_characters_in_titles(self):
        result = slug_table(["Hello World!", "Hello-World"])
        expected = "| Title | Slug |\n|---|---|\n| Hello World! | hello-world |\n| Hello-World | hello-world-2 |"
        self.assertEqual(result, expected)

    def test_no_trailing_newline(self):
        result = slug_table(["Test"])
        self.assertFalse(result.endswith("\n"))


class TitleCaseTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(title_case_table([]), "| Title |\n|---|")

    def test_single_title(self):
        self.assertEqual(
            title_case_table(["hello world"]),
            "| Title |\n|---|\n| Hello World |",
        )

    def test_multiple_titles(self):
        self.assertEqual(
            title_case_table(["hello world", "foo bar", "one"]),
            "| Title |\n|---|\n| Hello World |\n| Foo Bar |\n| One |",
        )

    def test_no_trailing_newline(self):
        result = title_case_table(["test"])
        self.assertFalse(result.endswith("\n"))
