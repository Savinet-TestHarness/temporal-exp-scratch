import unittest

from mathkit.report import bullet_list, slug_table, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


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
            title_case_table(["hello world", "foo bar"]),
            "| Title |\n|---|\n| Hello World |\n| Foo Bar |",
        )

    def test_title_casing(self):
        self.assertEqual(
            title_case_table(["all lowercase", "ALL UPPERCASE"]),
            "| Title |\n|---|\n| All Lowercase |\n| All Uppercase |",
        )


class SlugTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(slug_table([]), "| Title | Slug |\n|---|---|")

    def test_single_title(self):
        self.assertEqual(
            slug_table(["hello world"]),
            "| Title | Slug |\n|---|---|\n| hello world | hello-world |",
        )

    def test_multiple_titles(self):
        self.assertEqual(
            slug_table(["hello world", "foo bar"]),
            "| Title | Slug |\n|---|---|\n| hello world | hello-world |\n| foo bar | foo-bar |",
        )

    def test_duplicate_titles(self):
        self.assertEqual(
            slug_table(["hello world", "hello world"]),
            "| Title | Slug |\n|---|---|\n| hello world | hello-world |\n| hello world | hello-world-2 |",
        )

    def test_titles_with_special_characters(self):
        self.assertEqual(
            slug_table(["Hello World!", "HELLO WORLD?"]),
            "| Title | Slug |\n|---|---|\n| Hello World! | hello-world |\n| HELLO WORLD? | hello-world-2 |",
        )
